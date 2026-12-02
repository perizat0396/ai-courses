-- Сгенерировано supabase/design/build.py. Курс остаётся скрытым черновиком.
do $$
declare c uuid; m uuid;
begin
  select id into c from public.courses where title_ru = 'Графический дизайн, SMM-дизайн и ИИ';
  if c is null then raise exception 'Сначала запустите design-course.sql'; end if;
  update public.courses set is_published = false where id = c;
  delete from public.modules where course_id = c;
  insert into public.modules (course_id, title_ru, title_kk, position) values (c, $t$Старт$t$, $t$Бастау$t$, 0) returning id into m;
  insert into public.lessons (module_id, course_id, position, duration_min, title_ru, content_ru, assignment_ru) values (m, c, 0, 30, $t$Старт: как устроен курс и инструменты$t$, $t$Привет! Начинаем с короткой подготовки: как устроен курс, какие инструменты понадобятся, и регистрация в них.

::game /slides/design-start.html$t$, $t$$t$);
  insert into public.modules (course_id, title_ru, title_kk, position) values (c, $t$Месяц 1. Основы дизайна и инструменты$t$, $t$1-ай. Дизайн негіздері және құралдар$t$, 1) returning id into m;
  insert into public.lessons (module_id, course_id, position, duration_min, title_ru, content_ru, assignment_ru) values (m, c, 0, 360, $t$Неделя 1. Как смотреть на дизайн и первые шаги в Figma$t$, $t$Сначала обучение на скриншотах, потом практика по дням — каждый уровень открывается кнопкой «Далее». В субботу — мини-проект недели: отправь его в форме под игрой.

::game /slides/design-w1.html

Когда сделаешь мини-проект недели, отправь его в форме ниже.$t$, $t$Сделай анонс-пост для кофейни «Скоро открытие» в формате 1080×1350. Приложи PNG и в тексте ответа опиши: какой главный элемент, какие шрифты и цвета выбрала и почему.$t$);
  insert into public.lessons (module_id, course_id, position, duration_min, title_ru, content_ru, assignment_ru) values (m, c, 1, 360, $t$Неделя 2. Композиция, сетки и иерархия$t$, $t$Сначала обучение на скриншотах, потом практика по дням — каждый уровень открывается кнопкой «Далее». В субботу — мини-проект недели: отправь его в форме под игрой.

::game /slides/design-w2.html

Когда сделаешь мини-проект недели, отправь его в форме ниже.$t$, $t$Серия из 3 постов для фитнес-студии (расписание, акция, отзыв) в едином стиле, по одной сетке. Приложи PNG и опиши, какую сетку использовала и что объединяет посты.$t$);
  insert into public.lessons (module_id, course_id, position, duration_min, title_ru, content_ru, assignment_ru) values (m, c, 2, 360, $t$Неделя 3. Цвет$t$, $t$Сначала обучение на скриншотах, потом практика по дням — каждый уровень открывается кнопкой «Далее». В субботу — мини-проект недели: отправь его в форме под игрой.

::game /slides/design-w3.html

Когда сделаешь мини-проект недели, отправь его в форме ниже.$t$, $t$Обложки для 5 вечных сторис (Highlights) и 1 пост для салона красоты в единой палитре. Приложи файлы и выпиши HEX-коды палитры с ролью каждого цвета (60/30/10).$t$);
  insert into public.lessons (module_id, course_id, position, duration_min, title_ru, content_ru, assignment_ru) values (m, c, 3, 360, $t$Неделя 4. Типографика и первый «настоящий» пост$t$, $t$Сначала обучение на скриншотах, потом практика по дням — каждый уровень открывается кнопкой «Далее». В субботу — мини-проект недели: отправь его в форме под игрой.

::game /slides/design-w4.html

Когда сделаешь мини-проект недели, отправь его в форме ниже.$t$, $t$Карусель из 6 слайдов «5 ошибок при выборе…» для любой ниши. Первый слайд — цепляющая обложка. Приложи слайды и напиши, какие шрифты и почему.$t$);
  insert into public.modules (course_id, title_ru, title_kk, position) values (c, $t$Месяц 2. SMM-дизайн, ИИ и реклама$t$, $t$2-ай. SMM-дизайн, ЖИ және жарнама$t$, 2) returning id into m;
  insert into public.lessons (module_id, course_id, position, duration_min, title_ru, content_ru, assignment_ru) values (m, c, 0, 360, $t$Неделя 5. Визуальная концепция аккаунта$t$, $t$Сначала обучение на скриншотах, потом практика по дням — каждый уровень открывается кнопкой «Далее». В субботу — мини-проект недели: отправь его в форме под игрой.

::game /slides/design-w5.html

Когда сделаешь мини-проект недели, отправь его в форме ниже.$t$, $t$Гайдлайн аккаунта на 2–3 слайда: цвета, шрифты, рубрики, примеры. Приложи файл и в ответе коротко опиши бренд и его аудиторию.$t$);
  insert into public.lessons (module_id, course_id, position, duration_min, title_ru, content_ru, assignment_ru) values (m, c, 1, 360, $t$Неделя 6. Генерация и обработка изображений с ИИ$t$, $t$Сначала обучение на скриншотах, потом практика по дням — каждый уровень открывается кнопкой «Далее». В субботу — мини-проект недели: отправь его в форме под игрой.

::game /slides/design-w6.html

Когда сделаешь мини-проект недели, отправь его в форме ниже.$t$, $t$3 поста для бренда из недели 5, где все визуалы созданы ИИ и доработаны тобой. Приложи посты и вставь в ответ промпты, которыми пользовалась.$t$);
  insert into public.lessons (module_id, course_id, position, duration_min, title_ru, content_ru, assignment_ru) values (m, c, 2, 360, $t$Неделя 7. Рекламные баннеры и карточки маркетплейсов$t$, $t$Сначала обучение на скриншотах, потом практика по дням — каждый уровень открывается кнопкой «Далее». В субботу — мини-проект недели: отправь его в форме под игрой.

::game /slides/design-w7.html

Когда сделаешь мини-проект недели, отправь его в форме ниже.$t$, $t$Рекламная кампания «Чёрная пятница» для бренда: 3 поста, 3 сторис, 1 карточка маркетплейса, 1 баннер. Приложи файлы и опиши оффер и целевую аудиторию.$t$);
  insert into public.lessons (module_id, course_id, position, duration_min, title_ru, content_ru, assignment_ru) values (m, c, 3, 360, $t$Неделя 8. Логотип и фирменный стиль$t$, $t$Сначала обучение на скриншотах, потом практика по дням — каждый уровень открывается кнопкой «Далее». В субботу — мини-проект недели: отправь его в форме под игрой.

::game /slides/design-w8.html

Когда сделаешь мини-проект недели, отправь его в форме ниже.$t$, $t$Визитка, аватарка, обложка соцсетей и шаблон поста в новом фирменном стиле. Приложи файлы и в ответе опиши идею логотипа в 2–3 предложениях.$t$);
  insert into public.modules (course_id, title_ru, title_kk, position) values (c, $t$Месяц 3. Упаковка, motion и выход на рынок$t$, $t$3-ай. Қаптама, motion және нарыққа шығу$t$, 3) returning id into m;
  insert into public.lessons (module_id, course_id, position, duration_min, title_ru, content_ru, assignment_ru) values (m, c, 0, 360, $t$Неделя 9. Упаковка, этикетка и подготовка к печати$t$, $t$Сначала обучение на скриншотах, потом практика по дням — каждый уровень открывается кнопкой «Далее». В субботу — мини-проект недели: отправь его в форме под игрой.

::game /slides/design-w9.html

Когда сделаешь мини-проект недели, отправь его в форме ниже.$t$, $t$Линейка упаковки из 3 вкусов + мокапы + 1 пост-анонс новинки. Приложи файлы и перечисли, что сделала для подготовки к печати.$t$);
  insert into public.lessons (module_id, course_id, position, duration_min, title_ru, content_ru, assignment_ru) values (m, c, 1, 360, $t$Неделя 10. Motion-дизайн и видео для соцсетей$t$, $t$Сначала обучение на скриншотах, потом практика по дням — каждый уровень открывается кнопкой «Далее». В субботу — мини-проект недели: отправь его в форме под игрой.

::game /slides/design-w10.html

Когда сделаешь мини-проект недели, отправь его в форме ниже.$t$, $t$Motion-пакет для бренда: 2 Reels, 2 анимированные сторис, 1 анимированный логотип. Приложи ссылку на папку с видео и опиши, какими инструментами пользовалась.$t$);
  insert into public.lessons (module_id, course_id, position, duration_min, title_ru, content_ru, assignment_ru) values (m, c, 2, 360, $t$Неделя 11. Сборка портфолио$t$, $t$Сначала обучение на скриншотах, потом практика по дням — каждый уровень открывается кнопкой «Далее». В субботу — мини-проект недели: отправь его в форме под игрой.

::game /slides/design-w11.html

Когда сделаешь мини-проект недели, отправь его в форме ниже.$t$, $t$Найди знакомый бизнес и предложи бесплатно или за символическую плату оформить 3 поста или сторис. В ответе: ссылка на Behance, кто клиент и о чём договорились.$t$);
  insert into public.lessons (module_id, course_id, position, duration_min, title_ru, content_ru, assignment_ru) values (m, c, 3, 360, $t$Неделя 12. Выход на рынок$t$, $t$Сначала обучение на скриншотах, потом практика по дням — каждый уровень открывается кнопкой «Далее». В субботу — мини-проект недели: отправь его в форме под игрой.

::game /slides/design-w12.html

Когда сделаешь мини-проект недели, отправь его в форме ниже.$t$, $t$Сдай реальный заказ клиенту, попроси отзыв, добавь кейс в портфолио. В ответе: ссылка на портфолио, отзыв клиента и итоги 12 недель — что получается лучше всего, что подтянуть.$t$);
  insert into public.modules (course_id, title_ru, title_kk, position) values (c, $t$Портфолио и работа$t$, $t$Портфолио және жұмыс$t$, 4) returning id into m;
  insert into public.lessons (module_id, course_id, position, duration_min, title_ru, content_ru, assignment_ru) values (m, c, 0, 30, $t$Портфолио, чек-лист навыков и первые заказы$t$, $t$Финальный урок: собираем портфолио, оцениваем свою работу и проверяем навыки по чек-листу.

::game /slides/design-end.html$t$, $t$$t$);
end $$;
