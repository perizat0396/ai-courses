import { redirect } from 'next/navigation';
import { getDict } from '@/lib/i18n';
import { createClient } from '@/lib/supabase/server';
import { ResetForm } from './ResetForm';

// Сюда ведёт ссылка из письма «Восстановление пароля» (через /auth/callback).
export default async function ResetPasswordPage() {
  const supabase = await createClient();
  const { data: { user } } = await supabase.auth.getUser();
  if (!user) redirect('/forgot-password?expired=1');
  const { t } = await getDict();
  return (
    <ResetForm
      email={user.email ?? ''}
      t={{ newPasswordTitle: t.newPasswordTitle, newPassword: t.newPassword, repeatPassword: t.repeatPassword, pwMismatch: t.pwMismatch, pwShort: t.pwShort, pwChanged: t.pwChanged, changePassword: t.changePassword, tooManyRequests: t.tooManyRequests, dashboard: t.dashboard }}
    />
  );
}
