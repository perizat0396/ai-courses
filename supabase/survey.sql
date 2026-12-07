-- Опрос студентов на странице курса.
-- Запустить один раз: Supabase → SQL Editor → New query → вставить этот файл → Run.
-- Повторный запуск безопасен.

create table if not exists public.survey_responses (
  user_id     uuid not null references public.profiles(id) on delete cascade,
  course_id   uuid not null references public.courses(id) on delete cascade,
  answers     jsonb not null default '{}'::jsonb,
  created_at  timestamptz not null default now(),
  updated_at  timestamptz not null default now(),
  primary key (user_id, course_id)
);

create index if not exists survey_course_idx on public.survey_responses(course_id, updated_at desc);

alter table public.survey_responses enable row level security;

drop policy if exists p_survey_sel on public.survey_responses;
create policy p_survey_sel on public.survey_responses for select
  using (user_id = auth.uid() or public.is_admin());

drop policy if exists p_survey_ins on public.survey_responses;
create policy p_survey_ins on public.survey_responses for insert
  with check (user_id = auth.uid() and public.has_course(course_id));

drop policy if exists p_survey_upd on public.survey_responses;
create policy p_survey_upd on public.survey_responses for update
  using (user_id = auth.uid() and public.has_course(course_id))
  with check (user_id = auth.uid() and public.has_course(course_id));

drop policy if exists p_survey_del on public.survey_responses;
create policy p_survey_del on public.survey_responses for delete
  using (public.is_admin());
