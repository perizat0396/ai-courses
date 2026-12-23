'use server';
import { cookies } from 'next/headers';
import { revalidatePath } from 'next/cache';
import { redirect } from 'next/navigation';
import { createClient } from '@/lib/supabase/server';
import { hasResult, splitTasks } from '@/lib/tasks';

export async function setLang(lang: 'ru' | 'kk') {
  (await cookies()).set('lang', lang, { path: '/', maxAge: 60 * 60 * 24 * 365 });
  revalidatePath('/', 'layout');
}

export async function signOut() {
  const supabase = await createClient();
  await supabase.auth.signOut();
  redirect('/login');
}

export async function toggleLessonDone(lessonId: string, done: boolean) {
  const supabase = await createClient();
  const { data: { user } } = await supabase.auth.getUser();
  if (!user) return;
  if (done) {
    // несколько заданий в уроке: результат каждого обязателен
    const [{ data: lesson }, { data: subs }] = await Promise.all([
      supabase.from('lessons').select('assignment_ru').eq('id', lessonId).maybeSingle(),
      supabase.from('submissions').select('*').eq('lesson_id', lessonId).eq('user_id', user.id),
    ]);
    const tasks = splitTasks(lesson?.assignment_ru ?? '');
    if (tasks.length > 1 && tasks.some((x) => !(subs ?? []).some((s) => s.task === x.n && hasResult(s)))) return;
    await supabase.from('lesson_progress').upsert({ user_id: user.id, lesson_id: lessonId });
  } else {
    await supabase.from('lesson_progress').delete().eq('user_id', user.id).eq('lesson_id', lessonId);
  }
  revalidatePath('/', 'layout');
}

export async function updateMyName(formData: FormData) {
  const supabase = await createClient();
  const { data: { user } } = await supabase.auth.getUser();
  if (!user) return;
  await supabase.from('profiles').update({ full_name: String(formData.get('full_name') ?? '').trim() }).eq('id', user.id);
  revalidatePath('/', 'layout');
}

export async function saveSurvey(courseId: string, answers: unknown): Promise<{ ok: boolean; error?: string }> {
  const { surveyForCourse, cleanAnswers } = await import('@/lib/survey');
  const supabase = await createClient();
  const { data: { user } } = await supabase.auth.getUser();
  if (!user) return { ok: false, error: 'auth' };
  const { data: course } = await supabase.from('courses').select('id,title_ru').eq('id', courseId).maybeSingle();
  const survey = course ? surveyForCourse(course.title_ru as string) : null;
  if (!survey) return { ok: false, error: 'no survey' };
  const clean = cleanAnswers(survey, answers);
  if (!Object.keys(clean).length) return { ok: false, error: 'empty' };
  const { error } = await supabase.from('survey_responses').upsert(
    { user_id: user.id, course_id: courseId, answers: { ...clean, _survey: survey.id }, updated_at: new Date().toISOString() },
    { onConflict: 'user_id,course_id' },
  );
  if (error) return { ok: false, error: error.message };
  revalidatePath(`/courses/${courseId}`);
  revalidatePath('/admin/surveys');
  return { ok: true };
}
