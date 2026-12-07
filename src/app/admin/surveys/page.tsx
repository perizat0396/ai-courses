import { requireAdmin } from '@/lib/auth';
import { adminLang } from '@/lib/admin-lang';
import { surveyForCourse, type SurveyAnswers, type SurveyQuestion } from '@/lib/survey';

type Row = { user_id: string; answers: SurveyAnswers; updated_at: string; profiles: { full_name: string; email: string } | null };

export default async function AdminSurveys() {
  const { supabase } = await requireAdmin();
  const { kk, L, T } = await adminLang();
  const { data: courses } = await supabase.from('courses').select('id,title_ru,title_kk').order('position');
  const withSurvey = (courses ?? []).map((c) => ({ c, s: surveyForCourse(c.title_ru as string) })).filter((x) => x.s);

  const blocks = await Promise.all(withSurvey.map(async ({ c, s }) => {
    const { data, error } = await supabase
      .from('survey_responses')
      .select('user_id, answers, updated_at, profiles(full_name,email)')
      .eq('course_id', c.id)
      .order('updated_at', { ascending: false });
    return { c, s: s!, rows: (data ?? []) as unknown as Row[], error };
  }));

  const opt = (q: SurveyQuestion, id: string) => {
    const o = q.options?.find((x) => x.id === id);
    return o ? (kk ? o.kk : o.ru) : id;
  };
  const fmt = (d: string) => new Date(d).toLocaleString(kk ? 'kk-KZ' : 'ru-RU', { dateStyle: 'short', timeStyle: 'short' });

  return (
    <div className="space-y-10">
      <h1 className="h1">{L('Опросы', 'Сауалнамалар')}</h1>
      {blocks.length === 0 && <p className="card p-6 text-sm text-ink-mute">{L('Опросов пока нет.', 'Әзірге сауалнама жоқ.')}</p>}

      {blocks.map(({ c, s, rows, error }) => (
        <section key={c.id as string} className="space-y-6">
          <div>
            <h2 className="text-xl font-bold">{T(c as { title_ru: string; title_kk: string })}</h2>
            <p className="text-sm text-ink-mute">{L('Ответили', 'Жауап бергендер')}: {rows.length}</p>
          </div>

          {error && (
            <div className="card p-6 text-sm">
              <b>{L('Таблица для ответов ещё не создана.', 'Жауаптарға арналған кесте әлі жасалмаған.')}</b>{' '}
              {L('Откройте Supabase → SQL Editor, вставьте файл supabase/survey.sql и нажмите Run. До этого студенты опрос не видят.',
                'Supabase → SQL Editor ашып, supabase/survey.sql файлын қойып, Run басыңыз. Оған дейін студенттер сауалнаманы көрмейді.')}
            </div>
          )}

          {!error && rows.length > 0 && (
            <div className="grid gap-6 xl:grid-cols-2">
              {s.questions.filter((q) => q.options).map((q) => {
                const counts = new Map<string, number>();
                for (const r of rows) {
                  const v = r.answers?.[q.id];
                  for (const id of Array.isArray(v) ? v : v ? [v] : []) counts.set(id, (counts.get(id) ?? 0) + 1);
                }
                const others = rows.map((r) => r.answers?.[`${q.id}_other`]).filter((x): x is string => typeof x === 'string' && !!x);
                const list = [...q.options!].sort((x, y) => (counts.get(y.id) ?? 0) - (counts.get(x.id) ?? 0));
                return (
                  <div key={q.id} className="card p-6">
                    <div className="font-bold">{kk ? q.kk : q.ru}</div>
                    <ul className="mt-4 space-y-2">
                      {list.map((o) => {
                        const n = counts.get(o.id) ?? 0;
                        const pct = rows.length ? Math.round((n / rows.length) * 100) : 0;
                        return (
                          <li key={o.id} className="text-sm">
                            <div className="flex justify-between gap-3"><span>{kk ? o.kk : o.ru}</span><span className="font-semibold">{n}</span></div>
                            <div className="mt-1 h-1.5 rounded-full bg-canvas"><div className="h-1.5 rounded-full bg-brand" style={{ width: `${pct}%` }} /></div>
                          </li>
                        );
                      })}
                    </ul>
                    {others.length > 0 && (
                      <div className="mt-4 border-t border-line pt-3 text-sm">
                        <div className="text-xs font-bold text-ink-soft">{L('Другое', 'Басқа')}</div>
                        <ul className="mt-1 list-disc space-y-1 pl-5">{others.map((t, i) => <li key={i}>{t}</li>)}</ul>
                      </div>
                    )}
                  </div>
                );
              })}
            </div>
          )}

          {!error && rows.length > 0 && (
            <div className="space-y-4">
              <h3 className="text-lg font-bold">{L('Ответы каждого студента', 'Әр студенттің жауабы')}</h3>
              {rows.map((r) => (
                <div key={r.user_id} className="card p-6">
                  <div className="flex items-start justify-between gap-3">
                    <div className="text-sm font-bold">{r.profiles?.full_name || r.profiles?.email}</div>
                    <span className="text-xs text-ink-mute">{fmt(r.updated_at)}</span>
                  </div>
                  <dl className="mt-3 space-y-2 text-sm">
                    {s.questions.map((q) => {
                      const v = r.answers?.[q.id];
                      const other = r.answers?.[`${q.id}_other`];
                      const parts = q.type === 'text'
                        ? (typeof v === 'string' && v ? [v] : [])
                        : (Array.isArray(v) ? v : v ? [v] : []).map((id) => opt(q, id));
                      if (typeof other === 'string' && other) parts.push(`${L('Другое', 'Басқа')}: ${other}`);
                      if (!parts.length) return null;
                      return (
                        <div key={q.id}>
                          <dt className="text-xs font-semibold text-ink-soft">{kk ? q.kk : q.ru}</dt>
                          <dd className={q.type === 'text' ? 'whitespace-pre-wrap rounded-lg bg-canvas p-3' : ''}>{parts.join(' · ')}</dd>
                        </div>
                      );
                    })}
                  </dl>
                </div>
              ))}
            </div>
          )}

          {!error && rows.length === 0 && <p className="card p-6 text-sm text-ink-mute">{L('Пока никто не ответил.', 'Әзірге ешкім жауап бермеді.')}</p>}
        </section>
      ))}
    </div>
  );
}
