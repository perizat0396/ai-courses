-- =====================================================================
--  Своё место для загрузки под каждым заданием урока.
--  Добавляет номер задания в submissions; старые работы становятся заданием 1.
--  Повторный запуск безопасен, данные не удаляются.
-- =====================================================================
begin;

alter table public.submissions add column if not exists task smallint not null default 1;
alter table public.submissions drop constraint if exists submissions_user_id_lesson_id_key;
alter table public.submissions drop constraint if exists submissions_user_lesson_task_key;
alter table public.submissions add constraint submissions_user_lesson_task_key unique (user_id, lesson_id, task);

-- Старая версия с тремя параметрами мешала бы вызову: p_task по умолчанию 1, поэтому прежний сайт продолжает работать.
drop function if exists public.submit_assignment(uuid, text, text);
create or replace function public.submit_assignment(p_lesson uuid, p_body text, p_file text, p_task int default 1)
returns void language plpgsql security definer set search_path = public as $$
begin
  if auth.uid() is null or not public.has_lesson(p_lesson) then
    raise exception 'no access';
  end if;
  if p_task is null or p_task not between 1 and 9 then
    raise exception 'bad task';
  end if;
  if p_file is not null and p_file not like auth.uid()::text || '/%' then
    raise exception 'bad file path';
  end if;
  insert into public.submissions (user_id, lesson_id, task, body, file_path)
  values (auth.uid(), p_lesson, p_task, coalesce(p_body, ''), p_file)
  on conflict (user_id, lesson_id, task) do update
    set body = excluded.body,
        file_path = coalesce(excluded.file_path, public.submissions.file_path),
        status = 'submitted',
        updated_at = now()
    where public.submissions.status <> 'accepted';
end $$;
grant execute on function public.submit_assignment(uuid, text, text, int) to authenticated;

notify pgrst, 'reload schema';
commit;
