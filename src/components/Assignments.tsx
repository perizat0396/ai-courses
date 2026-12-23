'use client';
import { useEffect, useState } from 'react';
import { Assignment, type AssignmentProps } from './Assignment';

/**
 * Несколько заданий урока, у каждого своя форма.
 * Урок-игра сообщает, какая страница открыта (aiGameTask: номер задания, 0 — задания нет, 'all' — финал),
 * и под ней остаётся форма этого задания. Без игры видны все формы.
 */
export function Assignments({ items }: { items: (AssignmentProps & { taskNo: number })[] }) {
  const [cur, setCur] = useState<number | 'all'>('all');
  useEffect(() => {
    const on = (e: MessageEvent) => {
      if (e.origin !== window.location.origin) return;
      const v = (e.data as { aiGameTask?: unknown } | null)?.aiGameTask;
      if (v === 'all' || typeof v === 'number') setCur(v);
    };
    window.addEventListener('message', on);
    // игра могла загрузиться раньше этой формы — спрашиваем страницу ещё раз
    document.querySelectorAll('iframe').forEach((f) => f.contentWindow?.postMessage({ aiGameAsk: 1 }, window.location.origin));
    return () => window.removeEventListener('message', on);
  }, []);
  return (
    <>
      {items.map((it) => (
        <div key={it.taskNo} hidden={cur !== 'all' && cur !== it.taskNo}><Assignment {...it} /></div>
      ))}
    </>
  );
}
