'use client';
import { useCallback, useEffect, useRef, useState } from 'react';
import { useRouter } from 'next/navigation';
import { autoReview, submitWork, tooBig } from '@/lib/submit';
import { Assignment, parseFeedback, type AssignmentProps } from './Assignment';

type Item = AssignmentProps & { taskNo: number };
type Phase = { busy?: 'send' | 'check'; error?: string };

/**
 * Несколько заданий урока, у каждого своя загрузка.
 * Если в уроке есть игра с местами для загрузки (блок «up»), студент сдаёт работу прямо в ней:
 * игра присылает файл (aiGameSubmit), мы загружаем его и возвращаем состояние (aiGameState).
 * Без такой игры показываем обычные формы под уроком.
 */
export function Assignments({ items, hasGame }: { items: Item[]; hasGame: boolean }) {
  const router = useRouter();
  const game = useRef<Window | null>(null);
  const [mode, setMode] = useState<'wait' | 'game' | 'forms'>(hasGame ? 'wait' : 'forms');
  const [phase, setPhase] = useState<Record<number, Phase>>({});

  const post = useCallback(() => {
    game.current?.postMessage({
      aiGameState: {
        labels: items[0].labels,
        tasks: Object.fromEntries(items.map((it) => [it.taskNo, {
          ...phase[it.taskNo],
          sub: it.sub && { body: it.sub.body, status: it.sub.status, label: it.labels.status, file_url: it.sub.file_url, file_name: it.sub.file_name, feedback: parseFeedback(it.sub.feedback) },
        }])),
      },
    }, window.location.origin);
  }, [items, phase]);

  const submit = useCallback(async (n: number, body: string, file: File | null) => {
    const it = items.find((x) => x.taskNo === n);
    if (!it) return;
    const set = (p: Phase) => setPhase((s) => ({ ...s, [n]: p }));
    if (file && tooBig(file)) return set({ error: it.labels.tooBig });
    set({ busy: 'send' });
    const error = await submitWork({ lessonId: it.lessonId, userId: it.userId, body, file, task: n }).catch((e: Error) => e.message);
    if (error) return set({ error });
    router.refresh();
    if (it.auto) {
      set({ busy: 'check' });
      await autoReview(it.lessonId, n).catch(() => null); // не вышло — работа остаётся преподавателю
      router.refresh();
    }
    set({});
  }, [items, router]);

  useEffect(() => {
    const on = (e: MessageEvent) => {
      if (e.origin !== window.location.origin || typeof e.data !== 'object' || !e.data) return;
      if (e.data.aiGameUploads) { game.current = e.source as Window; setMode('game'); post(); }
      const s = e.data.aiGameSubmit as { task?: unknown; body?: unknown; file?: unknown } | undefined;
      if (s && e.source === game.current) void submit(Number(s.task), String(s.body ?? ''), s.file instanceof Blob ? (s.file as File) : null);
    };
    window.addEventListener('message', on);
    post();
    return () => window.removeEventListener('message', on);
  }, [post, submit]);

  useEffect(() => {
    // игра могла загрузиться раньше нас — спрашиваем; если мест для загрузки в ней нет, показываем формы
    document.querySelectorAll('iframe').forEach((f) => f.contentWindow?.postMessage({ aiGameAsk: 1 }, window.location.origin));
    const id = setTimeout(() => setMode((m) => (m === 'wait' ? 'forms' : m)), 6000);
    return () => clearTimeout(id);
  }, []);

  if (mode !== 'forms') return null;
  return <>{items.map((it) => <Assignment key={it.taskNo} {...it} />)}</>;
}
