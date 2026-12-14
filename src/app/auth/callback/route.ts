import { NextResponse } from 'next/server';
import { createClient } from '@/lib/supabase/server';

// Ссылка из письма (подтверждение email или восстановление пароля).
// ?next=/reset-password — куда отправить после входа по ссылке (только внутренние пути).
export async function GET(request: Request) {
  const url = new URL(request.url);
  const code = url.searchParams.get('code');
  const nextRaw = url.searchParams.get('next') ?? '';
  const next = nextRaw.startsWith('/') && !nextRaw.startsWith('//') ? nextRaw : '/dashboard';
  if (code) {
    const supabase = await createClient();
    const { error } = await supabase.auth.exchangeCodeForSession(code);
    if (error && next === '/reset-password') {
      return NextResponse.redirect(new URL('/forgot-password?expired=1', url.origin));
    }
  }
  return NextResponse.redirect(new URL(next, url.origin));
}
