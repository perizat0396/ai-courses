'use client';
import { useTransition } from 'react';
import { toggleLessonDone } from '@/app/actions';
import { IconCheck } from './Icons';

export function DoneButton({ lessonId, done, blocked, labels }: { lessonId: string; done: boolean; /** почему ещё нельзя отметить */ blocked?: string; labels: { mark: string; done: string } }) {
  const [pending, start] = useTransition();
  return (
    <div className="flex flex-col items-center gap-2">
      <button disabled={pending || (!done && !!blocked)} onClick={() => start(() => toggleLessonDone(lessonId, !done))}
        className={`${done ? 'btn-brand' : 'btn-dark'} disabled:cursor-not-allowed disabled:opacity-40`}>
        <IconCheck className="h-4 w-4" /> {done ? labels.done : labels.mark}
      </button>
      {!done && blocked && <span className="max-w-60 text-center text-xs text-ink-soft">{blocked}</span>}
    </div>
  );
}
