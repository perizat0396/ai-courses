"""Генератор игр-микрокурсов для курса «Графический дизайн, SMM-дизайн и ИИ».

Берёт движок (CSS + JS) из готовой игры press-claude-game.html и подставляет
свои данные. Запуск из корня репозитория:  python3 supabase/design/build.py
Результат: public/slides/design-*.html и supabase/design-course-games.sql
"""
import json, re, sys, os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).parent))

TPL = (ROOT / 'public/slides/press-claude-game.html').read_text(encoding='utf-8')
_m = re.search(r'(<script id="data" type="application/json">)(.*?)(</script>)', TPL, re.S)
PREFIX, SUFFIX = TPL[:_m.start(2)], TPL[_m.end(2):]

# Кадрирование исходных скриншотов (x0, y0, x1, y1) — для пересчёта точек-подсказок в проценты.
CROP = {
    'figma-login': (560, 140, 1010, 600),
    'photopea-start': (0, 0, 1310, 698), 'photopea-editor': (0, 0, 1310, 698), 'photopea-select-menu': (0, 0, 1310, 698),
    'coolors': (0, 0, 1568, 698), 'gfonts': (0, 0, 1568, 698),
    'contrast-fail': (380, 30, 1180, 698), 'contrast-pass': (380, 30, 1180, 698),
    'ideogram-home': (0, 0, 1568, 610), 'recraft-home': (0, 96, 1568, 698),
    'canva-bgremover': (100, 0, 1460, 620), 'behance-search': (0, 0, 1568, 720),
    'meta-adlib': (0, 0, 1568, 744), 'hh-search': (180, 0, 1380, 744),
    'templatemaker-home': (0, 0, 1290, 744), 'capcut-home': (0, 40, 1568, 698),
    'mockups-home': (200, 0, 1340, 698), 'canva-home': (0, 42, 1568, 365),
    'canva-editor': (0, 0, 1568, 698), 'canva-resize': (0, 0, 1568, 698), 'canva-animate': (0, 0, 1568, 698),
    'canva-text': (0, 0, 1568, 698), 'canva-share': (0, 0, 1568, 698), 'canva-download': (0, 0, 1568, 698),
}


# ---------- блоки ----------
def H(t): return {'t': 'h', 'h': t}
def P(t): return {'t': 'p', 'h': t}
def INFO(t, i='bulb'): return {'t': 'info', 'h': t, 'i': i}
def WARN(t): return {'t': 'warn', 'h': t}
def STEPS(*items): return {'t': 'steps', 'items': list(items)}
def TILES(*items): return {'t': 'tiles', 'items': [list(x) for x in items]}
def FLIPS(*items): return {'t': 'flips', 'items': [list(x) for x in items]}
def PROMPT(text): return {'t': 'prompt', 'text': text}
def TASK(id, label): return {'t': 'task', 'id': id, 'label': label}
def DL(href, label): return {'t': 'dl', 'href': href, 'label': label, 'dl': False}
def IMG(name, cap=''): return {'t': 'img', 'src': f'/lessons/design/{name}.jpg', 'cap': cap}


def SHOT(name, cap, *spots, max=980):
    """Скриншот с точками-подсказками. Координаты точек — в пикселях исходного скриншота."""
    x0, y0, x1, y1 = CROP[name]
    w, h = x1 - x0, y1 - y0
    sp = [[round((x - x0) / w * 100, 1), round((y - y0) / h * 100, 1), t] for x, y, t in spots]
    return {'t': 'shot', 'src': f'/lessons/design/{name}.jpg', 'max': max, 'pc': True, 'cap': cap, 'spots': sp}


def L(id, part, icon, title, *blocks):
    return {'id': id, 'part': part, 'icon': icon, 'title': title, 'blocks': list(blocks)}


UI = {
    'finish': 'Финиш', 'done': 'Пройдено', 'start': 'Начать', 'locked': 'Сначала пройди предыдущий уровень',
    'level': 'Уровень', 'map': 'Карта', 'next': 'Следующий уровень', 'toFinal': 'К финишу', 'copy': 'Копировать',
    'copied': 'Скопировано', 'flip': 'Нажми — что внутри?', 'great': 'Отлично!', 'tryAgain': 'Попробуй ещё раз!',
    'needQuiz': '', 'needTasks': 'Чтобы идти дальше, отметь задание.', 'finalLocked': 'Откроется после всех уровней',
    'reset': 'Начать заново', 'resetQ': 'Все звёзды сбросятся. Начать заново?', 'step': 'Шаг', 'further': 'Далее', 'back': 'Назад',
}


def game(slug, title, eyebrow, hero, final_title, final_text, homework, levels):
    data = {'lang': 'ru', 'key': f'design-{slug}', 'ui': dict(UI, title=title, eyebrow=eyebrow, hero=hero,
            finalTitle=final_title, finalText=final_text, homework=homework), 'levels': levels}
    js = json.dumps(data, ensure_ascii=False).replace('</', '<\\/')
    html = PREFIX + js + SUFFIX
    html = re.sub(r'<title>.*?</title>', f'<title>{title}</title>', html, count=1)
    (ROOT / f'public/slides/design-{slug}.html').write_text(html, encoding='utf-8')
    for l in levels:
        for b in l['blocks']:
            if b['t'] in ('img', 'shot'):
                assert (ROOT / 'public' / b['src'].lstrip('/')).exists(), b['src']
    return f'/slides/design-{slug}.html'


MODULES = [('Старт', 'Бастау'), ('Месяц 1. Основы дизайна и инструменты', '1-ай. Дизайн негіздері және құралдар'),
           ('Месяц 2. SMM-дизайн, ИИ и реклама', '2-ай. SMM-дизайн, ЖИ және жарнама'),
           ('Месяц 3. Упаковка, motion и выход на рынок', '3-ай. Қаптама, motion және нарыққа шығу'),
           ('Портфолио и работа', 'Портфолио және жұмыс')]


def sql(lessons):
    q = lambda s: ('$t$' + s + '$t$') if s else "''"
    out = ['-- Сгенерировано supabase/design/build.py. Курс остаётся скрытым черновиком.',
           'do $$', 'declare c uuid; m uuid;', 'begin',
           "  select id into c from public.courses where title_ru = 'Графический дизайн, SMM-дизайн и ИИ';",
           "  if c is null then raise exception 'Сначала запустите design-course.sql'; end if;",
           '  update public.courses set is_published = false where id = c;',
           '  delete from public.modules where course_id = c;']
    for mi, (ru, kk) in enumerate(MODULES):
        out.append(f"  insert into public.modules (course_id, title_ru, title_kk, position) values (c, {q(ru)}, {q(kk)}, {mi}) returning id into m;")
        for mod, pos, title, path, intro, asg, mins in lessons:
            if mod != mi:
                continue
            body = intro + '\n\n::game ' + path + ('\n\nКогда сделаешь мини-проект недели, отправь его в форме ниже.' if asg else '')
            out.append('  insert into public.lessons (module_id, course_id, position, duration_min, title_ru, content_ru, assignment_ru) values '
                       f'(m, c, {pos}, {mins}, {q(title)}, {q(body)}, {q(asg)});')
    out += ['end $$;', '']
    (ROOT / 'supabase/design-course-games.sql').write_text('\n'.join(out), encoding='utf-8')


if __name__ == '__main__':
    import content
    lessons = content.build(game)
    sql(lessons)
    print('ok', len(lessons), 'games')
