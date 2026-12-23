import { createClient } from './supabase/client';

export const MAX_MB = 50;
export const tooBig = (f: File) => f.size > MAX_MB * 1024 * 1024;

/** Загрузить файл студента и сдать задание. Возвращает текст ошибки или null. */
export async function submitWork(o: { lessonId: string; userId: string; body: string; file: File | null; task?: number }): Promise<string | null> {
  const supabase = createClient();
  let path: string | null = null;
  if (o.file) {
    const safe = o.file.name.replace(/[^\w.\-]+/g, '_');
    path = `${o.userId}/${o.lessonId}/${Date.now()}_${safe}`;
    const { error } = await supabase.storage.from('submissions').upload(path, o.file);
    if (error) return error.message;
  }
  const { error } = await supabase.rpc('submit_assignment', { p_lesson: o.lessonId, p_body: o.body, p_file: path, ...(o.task ? { p_task: o.task } : {}) });
  return error ? error.message : null;
}

export const autoReview = (lessonId: string, task?: number) =>
  fetch('/api/ai/auto', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ lessonId, task }) });
