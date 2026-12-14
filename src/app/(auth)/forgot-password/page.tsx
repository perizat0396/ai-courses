import { getDict } from '@/lib/i18n';
import { ForgotForm } from './ForgotForm';

export default async function ForgotPasswordPage({ searchParams }: { searchParams: Promise<{ expired?: string }> }) {
  const { expired } = await searchParams;
  const { t } = await getDict();
  return (
    <ForgotForm
      expired={expired === '1'}
      t={{ forgotTitle: t.forgotTitle, forgotHint: t.forgotHint, forgotSend: t.forgotSend, forgotSent: t.forgotSent, forgotNoMail: t.forgotNoMail, backToLogin: t.backToLogin, email: t.email, resetExpired: t.resetExpired, tooManyRequests: t.tooManyRequests }}
    />
  );
}
