import { NextResponse } from 'next/server';
import { revalidatePath } from 'next/cache';
import { createClient } from '@/lib/supabase/server';
import { createAdminClient } from '@/lib/supabase/admin';
import { aiAutoEnabled, aiLimits, autoReviewPrompt, gemini, type GeminiFile } from '@/lib/gemini';
import { getLang, pick } from '@/lib/i18n';
import { splitTasks, taskText } from '@/lib/tasks';

export const maxDuration = 60;

const MAX_FILE = 7 * 1024 * 1024;
const MIME: Record<string, string> = { jpg: 'image/jpeg', jpeg: 'image/jpeg', png: 'image/png', webp: 'image/webp', heic: 'image/heic', heif: 'image/heif', pdf: 'application/pdf' };
const NOTE = {
  ru: '\n\n— Отзыв подготовлен ИИ-помощником. Преподаватель может его дополнить.',
  kk: '\n\n— Пікірді ЖИ-көмекші дайындады. Оқытушы оны толықтыра алады.',
};

/** Автоматическая проверка только что сданной работы: ИИ ставит статус и пишет отзыв студенту. */
export async function POST(req: Request) {
  if (!aiAutoEnabled()) return NextResponse.json({ skipped: 'off' });
  const supabase = await createClient();
  const { data: { user } } = await supabase.auth.getUser();
  if (!user) return NextResponse.json({ error: 'unauthorized' }, { status: 401 });

  const body = await req.json().catch(() => null) as { lessonId?: string; task?: number } | null;
  if (!body?.lessonId) return NextResponse.json({ error: 'bad request' }, { status: 400 });

  // Только своя, только что сданная работа
  const { data: sub } = await supabase.from('submissions')
    .select('id,user_id,body,lesson_id,task,status,file_path,profiles(full_name)')
    .eq('lesson_id', body.lessonId).eq('user_id', user.id).eq('task', Number(body.task) || 1).maybeSingle();
  if (!sub) return NextResponse.json({ error: 'not found' }, { status: 404 });
  if (sub.status !== 'submitted') return NextResponse.json({ skipped: 'not pending', status: sub.status });

  const { data: allowed } = await supabase.rpc('ai_take', { p_kind: 'auto', p_limit: aiLimits.auto });
  if (!allowed) return NextResponse.json({ skipped: 'limit' });

  const admin = createAdminClient();
  const { data: lesson } = await admin.from('lessons').select('*, courses(title_ru,title_kk)').eq('id', sub.lesson_id).single();
  if (!lesson) return NextResponse.json({ error: 'lesson not found' }, { status: 404 });

  // Видео и ссылки на Диск ИИ открыть не может: такую работу смотрит преподаватель
  const multi = splitTasks(lesson.assignment_ru ?? '').length > 1;
  if (/\.(mp4|mov|webm|m4v|avi|mkv)$/i.test(sub.file_path || '') || (multi && !sub.file_path && /https?:\/\//.test(sub.body || ''))) {
    return NextResponse.json({ skipped: 'for teacher' });
  }

  const files: GeminiFile[] = [];
  let fileUnreadable = false;
  if (sub.file_path) {
    const ext = String(sub.file_path).split('.').pop()?.toLowerCase() ?? '';
    const { data: blob } = await admin.storage.from('submissions').download(sub.file_path);
    const mime = blob?.type && (blob.type.startsWith('image/') && blob.type !== 'image/svg+xml' || blob.type === 'application/pdf') ? blob.type : MIME[ext];
    if (blob && mime && blob.size <= MAX_FILE) files.push({ mime, data: Buffer.from(await blob.arrayBuffer()).toString('base64') });
    else fileUnreadable = true;
  }
  // Файл есть, но ИИ его не видит, и текста нет — оставляем преподавателю, не наказываем студента
  if (fileUnreadable && !(sub.body || '').trim() && !/\.enc$/i.test(sub.file_path || '')) {
    return NextResponse.json({ skipped: 'file not viewable' });
  }

  const lang = await getLang();
  const prof = Array.isArray(sub.profiles) ? sub.profiles[0] : sub.profiles;
  const name = (prof?.full_name || '').trim().split(/\s+/)[0] || '';

  try {
    const raw = await gemini(
      autoReviewPrompt({
        lang, name, hasFile: files.length > 0, fileUnreadable,
        course: pick(lesson.courses ?? {}, 'title', lang),
        lesson: pick(lesson, 'title', lang),
        content: pick(lesson, 'content', lang),
        assignment: taskText(pick(lesson, 'assignment', lang), sub.task),
      }),
      [{ role: 'user', text: `Ответ студента:\n\n${(sub.body || '(текста нет)').slice(0, 8000)}` }],
      { kind: 'review', files, json: true },
    );
    const json = JSON.parse(raw.replace(/^```(?:json)?\s*|\s*```$/g, '')) as { status?: string; feedback?: string; improve_prompt?: string; reason?: string };
    const status = json.status === 'accepted' ? 'accepted' : json.status === 'needs_work' ? 'needs_work' : null;
    const feedback = (json.feedback || '').trim();
    if (!status || !feedback) throw new Error('bad AI answer');
    const improve = (json.improve_prompt || '').trim();
    const PROMPT_HEAD = { ru: 'Промпт для улучшения (скопируйте в ChatGPT):', kk: 'Жақсартуға арналған промпт (ChatGPT-ке көшіріңіз):' };
    const full = feedback + (improve ? `\n\n${PROMPT_HEAD[lang]}\n${improve}` : '') + NOTE[lang];

    // Обновляем, только если работа всё ещё ждёт проверки (преподаватель мог успеть сам)
    const { data: upd } = await admin.from('submissions').update({
      status, feedback: full, reviewed_at: new Date().toISOString(),
      ai_feedback: `**Автопроверка ИИ:** ${status === 'accepted' ? 'принято' : 'на доработку'}. ${json.reason ?? ''}${improve ? ' Дан промпт для улучшения.' : ''}`.trim(),
      ai_at: new Date().toISOString(),
    }).eq('id', sub.id).eq('status', 'submitted').select('id');
    revalidatePath('/', 'layout');
    return NextResponse.json({ status: upd?.length ? status : 'skipped' });
  } catch (e) {
    console.error('auto review failed', (e as Error).message);
    // Работа остаётся «На проверке» — её проверит преподаватель
    return NextResponse.json({ skipped: 'ai error' });
  }
}
