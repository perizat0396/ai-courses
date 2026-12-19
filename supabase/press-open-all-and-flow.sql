-- =====================================================================
--  Медиа-курс («Применение генеративного ИИ в PR и медиакоммуникациях»):
--  1) открыть студентам ВСЕ уроки (снять отметку «скрыт» ::draft);
--  2) добавить «Дополнительный урок. Google Flow: делаем мультфильм» —
--     копия урока из курса для начинающих, в отдельном модуле в конце.
--  Запускать в Supabase → SQL Editor → Run. Повторный запуск безопасен.
-- =====================================================================
do $$
declare
  c   uuid;   -- медиа-курс
  src uuid;   -- урок Google Flow в курсе для начинающих
  m   uuid;   -- модуль «Дополнительные уроки»
  l   uuid;
begin
  select id into c from public.courses
   where title_ru ilike '%медиа%' or title_ru ilike '%пресс-служб%'
   order by (title_ru ilike '%медиа%') desc, position limit 1;
  if c is null then raise exception 'Медиа-курс не найден'; end if;

  -- 1) открыть все уроки
  update public.lessons
     set content_ru = regexp_replace(content_ru, '^::draft[ \t]*\r?\n?', '', 'gn')
   where course_id = c and content_ru ~ '(?n)^::draft';

  -- 2) урок Google Flow
  select id into src from public.lessons
   where id = '32625854-e6ac-40f1-80a5-62a5bfc165e4';
  if src is null then
    select id into src from public.lessons
     where title_ru ilike '%Google Flow%' and course_id <> c
     order by created_at limit 1;
  end if;
  if src is null then raise exception 'Урок Google Flow не найден'; end if;

  if exists (select 1 from public.lessons where course_id = c and title_ru ilike '%Google Flow%') then
    raise notice 'Урок Google Flow уже есть в медиа-курсе — пропускаю';
    return;
  end if;

  select id into m from public.modules
   where course_id = c and title_ru = 'Дополнительные уроки' limit 1;
  if m is null then
    insert into public.modules (course_id, title_ru, title_kk, position)
    select c, 'Дополнительные уроки', 'Қосымша сабақтар', coalesce(max(position), 0) + 1
      from public.modules where course_id = c
    returning id into m;
  end if;

  insert into public.lessons (module_id, course_id, position, title_ru, title_kk, video_url, video_path,
                              content_ru, content_kk, assignment_ru, assignment_kk, duration_min)
  select m, c, 1, s.title_ru, s.title_kk, s.video_url, s.video_path,
         regexp_replace(s.content_ru, '^::draft[ \t]*\r?\n?', '', 'gn'), s.content_kk,
         s.assignment_ru, s.assignment_kk, s.duration_min
    from public.lessons s where s.id = src
  returning id into l;

  insert into public.lesson_files (lesson_id, name, path, size)
  select l, name, path, size from public.lesson_files where lesson_id = src;
end $$;

-- Проверка: все уроки медиа-курса и скрыт ли какой-то из них
select mo.position as модуль, mo.title_ru as модуль_название, le.position, le.title_ru as урок,
       (le.content_ru ~ '(?n)^::draft') as скрыт
  from public.lessons le join public.modules mo on mo.id = le.module_id
 where le.course_id = (select id from public.courses
                        where title_ru ilike '%медиа%' or title_ru ilike '%пресс-служб%'
                        order by (title_ru ilike '%медиа%') desc, position limit 1)
 order by mo.position, le.position;
