'use client';
import { useState } from 'react';
import { createClient } from '@/lib/supabase/client';
import type { Dict } from '@/lib/i18n';

type T = Pick<Dict, 'newPassword' | 'repeatPassword' | 'pwMismatch' | 'pwShort' | 'pwChanged' | 'changePassword' | 'tooManyRequests'>;

/** Форма смены пароля для вошедшего пользователя (профиль и страница после ссылки из письма). */
export function ChangePasswordForm({ t, onDone, className = '' }: { t: T; onDone?: () => void; className?: string }) {
  const [error, setError] = useState('');
  const [ok, setOk] = useState(false);
  const [busy, setBusy] = useState(false);

  async function onSubmit(e: React.FormEvent<HTMLFormElement>) {
    e.preventDefault();
    const form = e.currentTarget;
    const f = new FormData(form);
    const pw = String(f.get('password') ?? '');
    const pw2 = String(f.get('password2') ?? '');
    setError(''); setOk(false);
    if (pw.length < 6) { setError(t.pwShort); return; }
    if (pw !== pw2) { setError(t.pwMismatch); return; }
    setBusy(true);
    const { error } = await createClient().auth.updateUser({ password: pw });
    setBusy(false);
    if (error) {
      const m = error.message || '';
      setError(/should be different|same/i.test(m) ? m : /rate|too many/i.test(m) ? t.tooManyRequests : /least|short|weak/i.test(m) ? t.pwShort : m);
      return;
    }
    form.reset();
    setOk(true);
    onDone?.();
  }

  return (
    <form onSubmit={onSubmit} className={`space-y-4 ${className}`}>
      <div><label className="label">{t.newPassword}</label><input name="password" type="password" required minLength={6} className="input" autoComplete="new-password" /></div>
      <div><label className="label">{t.repeatPassword}</label><input name="password2" type="password" required minLength={6} className="input" autoComplete="new-password" /></div>
      {error && <p className="rounded-xl bg-red-50 px-4 py-3 text-sm text-red-700">{error}</p>}
      {ok && <p className="rounded-xl bg-green-50 px-4 py-3 text-sm font-semibold text-green-800">{t.pwChanged}</p>}
      <button disabled={busy} className="btn-dark">{busy ? '…' : t.changePassword}</button>
    </form>
  );
}
