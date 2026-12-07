'use client';
import { useState } from 'react';
import { useRouter } from 'next/navigation';
import { saveSurvey } from '@/app/actions';
import type { Survey, SurveyAnswers } from '@/lib/survey';

export function SurveyCard({ courseId, survey, initial, kk }: {
  courseId: string; survey: Survey; initial: SurveyAnswers | null; kk: boolean;
}) {
  const router = useRouter();
  const L = (ru: string, kz: string) => (kk ? kz : ru);
  const [open, setOpen] = useState(false);
  const [a, setA] = useState<SurveyAnswers>(initial ?? {});
  const [busy, setBusy] = useState(false);
  const [msg, setMsg] = useState('');
  const [done, setDone] = useState(!!initial);

  const one = (q: string, id: string) => setA((s) => ({ ...s, [q]: s[q] === id ? '' : id }));
  const many = (q: string, id: string) => setA((s) => {
    const cur = Array.isArray(s[q]) ? (s[q] as string[]) : [];
    return { ...s, [q]: cur.includes(id) ? cur.filter((x) => x !== id) : [...cur, id] };
  });
  const text = (k: string, v: string) => setA((s) => ({ ...s, [k]: v }));
  const str = (k: string) => (typeof a[k] === 'string' ? (a[k] as string) : '');
  const has = (q: string, id: string) => (Array.isArray(a[q]) ? (a[q] as string[]).includes(id) : a[q] === id);
  const answered = survey.questions.filter((q) => {
    const v = a[q.id];
    return (Array.isArray(v) ? v.length > 0 : !!(v && String(v).trim())) || !!str(`${q.id}_other`).trim();
  }).length;

  async function submit(e: React.FormEvent) {
    e.preventDefault();
    setBusy(true); setMsg('');
    const res = await saveSurvey(courseId, a);
    setBusy(false);
    if (!res.ok) { setMsg(L('Не получилось сохранить. Попробуйте ещё раз.', 'Сақталмады. Қайта байқап көріңіз.')); return; }
    setDone(true); setOpen(false);
    window.scrollTo({ top: 0, behavior: 'smooth' });
    router.refresh();
  }

  if (!open) {
    return (
      <div className="mt-6 flex flex-col items-start gap-4 rounded-2xl bg-brand-soft p-6 sm:flex-row sm:items-center">
        <div className="text-4xl">{done ? '💛' : '📝'}</div>
        <div className="flex-1">
          <h2 className="text-xl font-bold">{kk ? survey.title_kk : survey.title_ru}</h2>
          <p className="mt-1 text-base text-ink-soft">
            {done
              ? L('Спасибо! Ваши ответы сохранены. Их можно изменить в любой момент.', 'Рақмет! Жауаптарыңыз сақталды. Оларды кез келген уақытта өзгертуге болады.')
              : L('Впереди 2 занятия и ваш мини-проект. Расскажите, чему хотите научиться — 3–5 минут.', 'Алда 2 сабақ және шағын жобаңыз бар. Неге үйренгіңіз келетінін айтыңыз — 3–5 минут.')}
          </p>
        </div>
        <button type="button" onClick={() => setOpen(true)} className={done ? 'btn-ghost bg-white' : 'btn-dark text-base'}>
          {done ? L('Изменить ответы', 'Жауаптарды өзгерту') : L('Пройти опрос', 'Сауалнамадан өту')}
        </button>
      </div>
    );
  }

  return (
    <form onSubmit={submit} className="mt-6 rounded-2xl bg-brand-soft p-6 md:p-8">
      <h2 className="text-2xl font-bold">{kk ? survey.title_kk : survey.title_ru}</h2>
      <p className="mt-2 text-base text-ink-soft">{kk ? survey.intro_kk : survey.intro_ru}</p>

      <ol className="mt-6 space-y-6">
        {survey.questions.map((q, i) => (
          <li key={q.id} className="rounded-xl bg-white p-5">
            <div className="text-lg font-bold leading-snug">{i + 1}. {kk ? q.kk : q.ru}</div>
            {(q.hint_ru || q.hint_kk) && <p className="mt-1 text-sm text-ink-soft">{kk ? q.hint_kk : q.hint_ru}</p>}

            {q.options && (
              <div className="mt-4 grid gap-2 sm:grid-cols-2">
                {q.options.map((o) => {
                  const on = has(q.id, o.id);
                  return (
                    <button
                      key={o.id} type="button" aria-pressed={on}
                      onClick={() => (q.type === 'one' ? one(q.id, o.id) : many(q.id, o.id))}
                      className={`flex items-center gap-3 rounded-xl border-2 px-4 py-3 text-left text-base transition ${on ? 'border-ink bg-brand font-semibold' : 'border-line bg-canvas hover:border-ink/40'}`}
                    >
                      <span className={`grid h-6 w-6 shrink-0 place-items-center border-2 border-ink text-sm font-bold ${q.type === 'one' ? 'rounded-full' : 'rounded-md'} ${on ? 'bg-ink text-brand' : 'bg-white'}`}>{on ? '✓' : ''}</span>
                      <span>{kk ? o.kk : o.ru}</span>
                    </button>
                  );
                })}
              </div>
            )}

            {q.other && (
              <input
                value={str(`${q.id}_other`)} onChange={(e) => text(`${q.id}_other`, e.target.value)}
                placeholder={L('Другое — напишите своими словами', 'Басқа — өз сөзіңізбен жазыңыз')}
                className="input mt-3 text-base" maxLength={2000}
              />
            )}

            {q.type === 'text' && (
              <textarea
                value={str(q.id)} onChange={(e) => text(q.id, e.target.value)} rows={3} maxLength={2000}
                placeholder={kk ? q.ph_kk : q.ph_ru} className="input mt-3 text-base"
              />
            )}
          </li>
        ))}
      </ol>

      <div className="mt-6 flex flex-wrap items-center gap-3">
        <button disabled={busy || answered === 0} className="btn-dark text-base">
          {busy ? L('Сохраняю…', 'Сақтап жатырмын…') : L('Отправить ответы', 'Жауаптарды жіберу')}
        </button>
        <button type="button" onClick={() => setOpen(false)} className="btn-ghost bg-white">{L('Закрыть', 'Жабу')}</button>
        <span className="text-sm text-ink-soft">{L(`Отвечено: ${answered} из ${survey.questions.length}`, `Жауап берілді: ${answered} / ${survey.questions.length}`)}</span>
        {msg && <span className="w-full text-sm font-semibold text-red-700">{msg}</span>}
      </div>
    </form>
  );
}
