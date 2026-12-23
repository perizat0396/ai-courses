"""Медиа-курс, модуль 0 «Генерация изображений с ИИ»: практика с двумя заданиями.
Собирает public/slides/press-m0-game{,-kk}.html из шаблона press-l3-game.html.
Три уровня = три страницы: пример, поздравление, афиша. Открывается сразу на первой, без карты.
Запуск: python3 supabase/press-module0/build.py
"""
import json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[2]
SL = ROOT / 'public' / 'slides'
P = '/lessons/press0/'

def h(x): return {"t": "h", "h": x}
def p(x): return {"t": "p", "h": x}
def info(x, i='bulb'): return {"t": "info", "h": x, "i": i}
def warn(x): return {"t": "warn", "h": x}
def steps(*x): return {"t": "steps", "items": list(x)}
def tiles(*x): return {"t": "tiles", "items": [list(t) for t in x]}
def pr(x): return {"t": "prompt", "text": x}
def img(src, cap='', dl=None): return {"t": "img", "src": src, "cap": cap, **({"dl": dl} if dl else {})}
def gal(dl, *x): return {"t": "gal", "dl": dl, "items": [list(t) for t in x]}
def link(href, label): return {"t": "dl", "href": href, "label": label, "dl": False}
def dl(href, label): return {"t": "dl", "href": href, "label": label, "dl": True}
def task(i, label): return {"t": "task", "id": i, "label": label}
# hw — номер задания: под этой страницей урок показывает форму для загрузки результата.
def lv(id, part, icon, title, *blocks, hw=0): return {"id": id, "part": part, "icon": icon, "title": title, "hw": hw, "blocks": list(blocks)}

# ------------------------------------------------------------------ RU
# Короткий урок: три страницы, минимум текста (пожелание автора курса).
CHAT = '<a href="https://chatgpt.com" target="_blank" rel="noopener"><b>ChatGPT</b></a>'
RU_UI = dict(title="Модуль 0. Генерация изображений с ИИ", hero="Картинки с ИИ по референсу",
  eyebrow="Модуль 0 · практика", finalTitle="Готово!",
  finalText="Две картинки сделаны.", level="Страница", next="Дальше",
  homework="Проверьте, что обе картинки загружены: формы ниже.")
RU = [
 lv('example', 'Практика', 'sparkle', 'Пример: афиша курса',
  gal('', [P + 'ref-afisha-3.jpg', 'Референс'], [P + 'afisha-gotovo.jpg', 'Результат']),
  h('Промт'),
  pr('Сделай афишу курса 4:5 в стиле референса.\nЗаголовок: «ИИ для PR и медиа». Ниже: «Практический курс».\nСписок «Чему вы научитесь»: «Тексты и посты», «Картинки и афиши», «Видео и Reels», «Подкасты». Внизу списка: «72 часа».\nСправа оставь пустое место под моё фото, внизу место под QR-код.\nЛюдей, логотипы и тексты с референса не копируй.'),
  p('Фото, логотипы и QR-код добавлены поверх готовой картинки.')),
 lv('greet', 'Практика', 'gift', 'Задание 1. Поздравление',
  gal('Скачать', [P + 'ref-pozdr-1.jpg', 'Референс А'], [P + 'ref-pozdr-2.jpg', 'Референс Б']),
  steps('Скачайте один референс.',
        'Загрузите его и фото человека в ' + CHAT + '.',
        'Напишите свой промт: кого и с чем поздравляем. Например, победа студента или защита докторанта.'),
  info('Нет фото? Возьмите фото известного актёра.'),
  info('Загрузите картинку и промт в форму под этой страницей.', 'pen'),
  task('g1', 'Поздравление готово'), hw=1),
 lv('poster', 'Практика', 'cal', 'Задание 2. Афиша',
  gal('Скачать', [P + 'ref-afisha-1.jpg', 'Референс А'], [P + 'ref-afisha-2.jpg', 'Референс Б'], [P + 'ref-afisha-3.jpg', 'Референс В']),
  steps('Скачайте один референс.',
        'Загрузите его в ' + CHAT + '.',
        'Напишите свой промт: событие, дата, место, спикер.',
        'Добавьте логотип университета.'),
  dl('/brand/vku-logo-white.png', 'Белый логотип'),
  dl('/brand/vku-logo-blue.png', 'Синий логотип'),
  info('Загрузите картинку и промт в форму под этой страницей.', 'pen'),
  task('p1', 'Афиша готова'), hw=2),
]

# ------------------------------------------------------------------ KK
KK_UI = dict(title="0-модуль. ЖИ көмегімен сурет жасау", hero="Референс бойынша ЖИ суреттері",
  eyebrow="0-модуль · практика", finalTitle="Дайын!",
  finalText="Екі сурет жасалды.", level="Бет", next="Келесі",
  homework="Екі суреттің де жүктелгенін тексеріңіз: формалар төменде.")
KK = [
 lv('example', 'Практика', 'sparkle', 'Мысал: курс афишасы',
  gal('', [P + 'ref-afisha-3.jpg', 'Референс'], [P + 'afisha-gotovo.jpg', 'Нәтиже']),
  h('Промт'),
  pr('Референс стилінде 4:5 форматындағы курс афишасын жаса.\nТақырып: «PR және медиаға арналған ЖИ». Астында: «Практикалық курс».\n«Нені үйренесіз» тізімі: «Мәтіндер мен посттар», «Суреттер мен афишалар», «Бейне және Reels», «Подкасттар». Тізімнің соңында: «72 сағат».\nОң жақта менің фотома бос орын, төменде QR-кодқа орын қалдыр.\nРеференстегі адамдарды, логотиптерді және мәтіндерді көшірме.'),
  p('Фото, логотиптер және QR-код дайын суреттің үстіне қойылды.')),
 lv('greet', 'Практика', 'gift', '1-тапсырма. Құттықтау',
  gal('Жүктеу', [P + 'ref-pozdr-1.jpg', 'А референсі'], [P + 'ref-pozdr-2.jpg', 'Ә референсі']),
  steps('Бір референсті жүктеп алыңыз.',
        'Оны және адамның фотосын ' + CHAT + ' құралына салыңыз.',
        'Өз промтыңызды жазыңыз: кімді және немен құттықтаймыз. Мысалы, студенттің жеңісі немесе докторанттың қорғауы.'),
  info('Фото жоқ па? Белгілі актёрдің фотосын алыңыз.'),
  info('Сурет пен промтты осы беттің астындағы формаға жүктеңіз.', 'pen'),
  task('g1', 'Құттықтау дайын'), hw=1),
 lv('poster', 'Практика', 'cal', '2-тапсырма. Афиша',
  gal('Жүктеу', [P + 'ref-afisha-1.jpg', 'А референсі'], [P + 'ref-afisha-2.jpg', 'Ә референсі'], [P + 'ref-afisha-3.jpg', 'Б референсі']),
  steps('Бір референсті жүктеп алыңыз.',
        'Оны ' + CHAT + ' құралына салыңыз.',
        'Өз промтыңызды жазыңыз: іс-шара, күні, орны, спикер.',
        'Университет логотипін қосыңыз.'),
  dl('/brand/vku-logo-white.png', 'Ақ логотип'),
  dl('/brand/vku-logo-blue.png', 'Көк логотип'),
  info('Сурет пен промтты осы беттің астындағы формаға жүктеңіз.', 'pen'),
  task('p1', 'Афиша дайын'), hw=2),
]

CSS = ('.gal:has(img[src*="/press0/"]){grid-template-columns:repeat(auto-fit,minmax(220px,300px));justify-content:center}'
       '.gal img[src*="/press0/"]{aspect-ratio:4/5;object-fit:contain;background:#fff}'
       '.refimg img[src*="/press0/"]{max-width:min(480px,100%)}.refimg img[src*="/press0/flow-"]{max-width:min(620px,100%)}'
       '.refimg img[src*="/press0/flow-prompt"]{max-width:min(400px,100%)}'
       '.stepn,.dots{display:none}'
       '@media(max-width:560px){.gal:has(img[src*="/press0/"]){grid-template-columns:1fr 1fr;gap:10px}}')

# Каждый уровень на одном экране; галерея без подписи кнопки не показывает «Скачать»; старт сразу с первой страницы.
PATCH = [
    ("function screens(l){const out=[];let cur=null;l.blocks.forEach(b=>{if(!cur||b.t==='h'){cur=[b];out.push(cur)}else cur.push(b)});", "function screens(l){const out=[l.blocks];"),
    ('<a class="dl" href="${g[0]}" download target="_blank" rel="noopener">${ic(\'down\')} ${esc(b.dl)}</a></figure>', '${b.dl?`<a class="dl" href="${g[0]}" download target="_blank" rel="noopener">${ic(\'down\')} ${esc(b.dl)}</a>`:\'\'}</figure>'),
    # Урок показывает под страницей форму её задания (см. src/components/Assignments.tsx).
    ("function go(i,st){if(!open(i))return;", "let HW='all';const hw=n=>{HW=n;try{parent.postMessage({aiGameTask:n},location.origin)}catch(e){}};addEventListener('message',e=>{if(e.source===parent&&e.data&&e.data.aiGameAsk)hw(HW)});\nfunction go(i,st){if(!open(i))return;hw(L[i].hw||0);"),
    ("function map(){", "function map(){hw('all');"),
    ("function final(){if(!L.every((_,i)=>done(i)))return map();", "function final(){if(!L.every((_,i)=>done(i)))return map();hw('all');"),
    ("go(S.cur,S.step||0);else map();ready=true", "go(S.cur,S.step||0);else go(0);ready=true"),
]

def build(lang, ui, levels, out):
    tpl = (SL / ('press-l3-game.html' if lang == 'ru' else 'press-l3-game-kk.html')).read_text()
    pat = r'(<script id="data" type="application/json">)(.*?)(</script>)'
    base = json.loads(re.search(pat, tpl, re.S).group(2))['ui']
    js = json.dumps({"lang": lang, "key": "press-m0-v2", "ui": {**base, **ui}, "levels": levels}, ensure_ascii=False).replace('</', '<\\/')
    html = re.sub(pat, lambda m: m.group(1) + js + m.group(3), tpl, count=1, flags=re.S)
    html = re.sub(r'<title>.*?</title>', '<title>' + ui['title'] + '</title>', html, count=1)
    html = html.replace('</style>', CSS + '</style>', 1)
    for old, new in PATCH:
        assert html.count(old) == 1, old
        html = html.replace(old, new)
    (SL / out).write_text(html)
    print(out, len(levels), 'страницы')

shape = lambda ls: [(l['id'], l['icon'], [b['t'] for b in l['blocks']]) for l in ls]
assert shape(RU) == shape(KK), 'RU и KK различаются по структуре'
build('ru', RU_UI, RU, 'press-m0-game.html')
build('kk', KK_UI, KK, 'press-m0-game-kk.html')
