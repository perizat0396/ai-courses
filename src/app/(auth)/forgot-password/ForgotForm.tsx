'use client';
import { useState } from 'react';
import Link from 'next/link';
import { createClient } from '@/lib/supabase/client';
import type { Dict } from '@/lib/i18n';

type T = Pick<Dict, 'forgotTitle' | 'forgotHint' | 'forgotSend' | 'forgotSent' | 'forgotNoMail' | 'backToLogin' | 'email' | 'resetExpired' | 'tooManyRequests'>;

export function ForgotForm({ t, expired }: { t: T; expired: boolean }) {
  const [error, setError] = useState('');
  const [sent, setSent] = useState(false);
  const [busy, setBusy] = useState(false);

  async function onSubmit(e: React.FormEvent<HTMLFormElement>) {
    e.preventDefault();
    const email = String(new FormData(e.currentTarget).get('email') ?? '').trim();
    setBusy(true); setError('');
    const { error } = await createClient().auth.resetPasswordForEmail(email, {
      redirectTo: `${window.location.origin}/auth/callback?next=/reset-password`,
    });
    setBusy(false);
    if (error) { setError(/rate|too many|seconds/i.test(error.message) ? t.tooManyRequests : error.message); return; }
    setSent(true);
  }

  return (
    <div>
      <h2 className="h1">{t.forgotTitle}</h2>
      {expired && !sent && <p className="mt-4 rounded-xl bg-red-50 px-4 py-3 text-sm text-red-700">{t.resetExpired}</p>}
      {sent ? (
        <p className="mt-6 rounded-xl bg-brand-soft px-4 py-3 text-sm">{t.forgotSent}</p>
      ) : (
        <>
          <p className="mt-3 text-sm text-ink-soft">{t.forgotHint}</p>
          <form onSubmit={onSubmit} className="mt-6 space-y-4">
            <div><label className="label">{t.email}</label><input name="email" type="email" required className="input" autoComplete="email" /></div>
            {error && <p className="rounded-xl bg-red-50 px-4 py-3 text-sm text-red-700">{error}</p>}
            <button disabled={busy} className="btn-dark w-full">{busy ? '…' : t.forgotSend}</button>
          </form>
        </>
      )}
      <p className="mt-6 text-sm text-ink-soft">{t.forgotNoMail}</p>
      <p className="mt-4 text-sm">
        <Link href="/login" className="font-semibold text-ink underline decoration-brand decoration-2 underline-offset-4">{t.backToLogin}</Link>
      </p>
    </div>
  );
}
