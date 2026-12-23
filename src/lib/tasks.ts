// Несколько заданий в одном уроке: в тексте задания строка «::task Название» начинает новое задание.
// У каждого своё место для загрузки, свой статус и отзыв (submissions.task = номер задания, с единицы).
// Без «::task» в уроке одно задание, как раньше.
export type LessonTask = { n: number; title: string; text: string };

export function splitTasks(md: string): LessonTask[] {
  const parts = md.split(/^::task[ \t]+(.+?)[ \t]*$/m);
  if (parts.length < 3) return md.trim() ? [{ n: 1, title: '', text: md }] : [];
  const out: LessonTask[] = [];
  for (let i = 1; i < parts.length; i += 2) out.push({ n: out.length + 1, title: parts[i], text: parts[i + 1].trim() });
  return out;
}

/** Текст одного задания для проверки ИИ: студент сдаёт задания по отдельности. */
export function taskText(md: string, n: number): string {
  const t = splitTasks(md).find((x) => x.n === n);
  return t ? [t.title, t.text].filter(Boolean).join('\n\n') : md;
}

/** Результат сдан: есть файл или ссылка на него (для файлов больше 50 МБ). */
export const hasResult = (s: { body: string; file_path: string | null }) => !!s.file_path || /https?:\/\//.test(s.body);

/** Название задания; пусто, если задание в уроке одно. */
export const taskTitle = (md: string, n: number) => splitTasks(md).find((x) => x.n === n)?.title ?? '';
