'use client';
import { useState } from 'react';
import Link from 'next/link';
import { ChangePasswordForm } from '@/components/ChangePasswordForm';
import type { Dict } from '@/lib/i18n';

type T = Pick<Dict, 'newPasswordTitle' | 'newPassword' | 'repeatPassword' | 'pwMismatch' | 'pwShort' | 'pwChanged' | 'changePassword' | 'tooManyRequests' | 'dashboard'>;

export function ResetForm({ t, email }: { t: T; email: string }) {
  const [done, setDone] = useState(false);
  return (
    <div>
      <h2 className="h1">{t.newPasswordTitle}</h2>
      {email && <p className="mt-3 text-sm text-ink-soft">{email}</p>}
      <ChangePasswordForm t={t} onDone={() => setDone(true)} className="mt-6" />
      {done && (
        <Link href="/dashboard" className="btn-dark mt-4 inline-flex w-full justify-center">{t.dashboard} →</Link>
      )}
    </div>
  );
}
