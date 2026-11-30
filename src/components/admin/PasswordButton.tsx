'use client';
import { useState } from 'react';
import { setStudentPassword } from '@/app/admin/actions';
import { tr } from '@/lib/tr';

const gen = () => {
  const a = 'abcdefghjkmnpqrstuvwxyz23456789';
  const r = crypto.getRandomValues(new Uint32Array(8));
  return Array.from(r, (x) => a[x % a.length]).join('');
};

/** Кнопка «Пароль»: админ задаёт студенту новый пароль и сразу видит его, чтобы передать студенту. */
export function PasswordButton({ userId, name, email, kk }: { userId: string; name: string; email: string; kk?: boolean }) {
  const L = tr(kk);
  const [open, setOpen] = useState(false);
  const [pw, setPw] = useState('');
  const [busy, setBusy] = useState(false);
  const [msg, setMsg] = useState<{ ok: boolean; text: string } | null>(null);
  const [copied, setCopied] = useState(false);

  async function save() {
    setBusy(true); setMsg(null);
    const r = await setStudentPassword(userId, pw);
    setBusy(false);
    if (r.ok) setMsg({ ok: true, text: L('Пароль изменён. Передайте его студенту.', 'Құпиясөз өзгертілді. Оны студентке беріңіз.') });
    else setMsg({ ok: false, text: r.error === 'short' ? L('Минимум 6 символов', 'Кемінде 6 таңба') : L('Не удалось изменить пароль', 'Құпиясөзді өзгерту мүмкін болмады') + (r.error && r.error !== 'forbidden' ? `: ${r.error}` : '') });
  }

  const share = L(`Вход на курс: https://ai-courses-one.vercel.app/login\nEmail: ${email}\nПароль: ${pw}`, `Курсқа кіру: https://ai-courses-one.vercel.app/login\nEmail: ${email}\nҚұпиясөз: ${pw}`);

  if (!open) return (
    <button type="button" onClick={() => { setOpen(true); setPw(gen()); setMsg(null); }} className="btn-ghost btn-sm" title={L('Изменить пароль', 'Құпиясөзді өзгерту')}>
      🔑 {L('Пароль', 'Құпиясөз')}
    </button>
  );

  return (
    <div className="w-full rounded-xl border border-line bg-brand-soft/40 p-3">
      <div className="text-xs font-bold">{L('Новый пароль для', 'Жаңа құпиясөз:')} {name || email}</div>
      <div className="mt-2 flex flex-wrap items-center gap-2">
        <input value={pw} onChange={(e) => { setPw(e.target.value); setMsg(null); }} className="input w-48 bg-white font-mono" minLength={6} disabled={msg?.ok} />
        {!msg?.ok && <button type="button" onClick={() => setPw(gen())} className="btn-ghost btn-sm">{L('Сгенерировать', 'Жасау')}</button>}
        {!msg?.ok && <button type="button" onClick={save} disabled={busy || pw.trim().length < 6} className="btn-dark btn-sm">{busy ? '…' : L('Сохранить', 'Сақтау')}</button>}
        {msg?.ok && (
          <button type="button" className="btn-dark btn-sm"
            onClick={() => { navigator.clipboard?.writeText(share); setCopied(true); setTimeout(() => setCopied(false), 1500); }}>
            {copied ? L('Скопировано', 'Көшірілді') : L('Копировать для студента', 'Студентке көшіру')}
          </button>
        )}
        <button type="button" onClick={() => setOpen(false)} className="btn-ghost btn-sm">{msg?.ok ? L('Готово', 'Дайын') : L('Отмена', 'Болдырмау')}</button>
      </div>
      {msg && <p className={`mt-2 text-xs font-semibold ${msg.ok ? 'text-green-700' : 'text-red-600'}`}>{msg.text}</p>}
    </div>
  );
}
