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
def up(n): return {"t": "up", "n": n}  # обязательная загрузка результата задания n
def lv(id, part, icon, title, *blocks): return {"id": id, "part": part, "icon": icon, "title": title, "blocks": list(blocks)}

# ------------------------------------------------------------------ RU
# Короткий урок: три страницы, минимум текста (пожелание автора курса).
CHAT = '<a href="https://chatgpt.com" target="_blank" rel="noopener"><b>ChatGPT</b></a>'
UP_RU = dict(needTasks="Чтобы перейти дальше, загрузите результат.", upTitle="Загрузите результат", upMust="Обязательно", upPrompt="Ваш промт", upWait="Загрузка работает на странице урока после входа.")
UP_KK = dict(needTasks="Әрі қарай өту үшін нәтижені жүктеңіз.", upTitle="Нәтижені жүктеңіз", upMust="Міндетті", upPrompt="Сіздің промтыңыз", upWait="Жүктеу сабақ бетінде, кіргеннен кейін жұмыс істейді.")
RU_UI = dict(title="Модуль 0. Генерация изображений с ИИ", hero="Картинки с ИИ по референсу",
  eyebrow="Модуль 0 · практика", finalTitle="Готово!",
  finalText="Две картинки сделаны.", level="Страница", next="Дальше",
  homework="Обе картинки отправлены. Отзыв появится на страницах заданий.", **UP_RU)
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
  up(1)),
 lv('poster', 'Практика', 'cal', 'Задание 2. Афиша',
  gal('Скачать', [P + 'ref-afisha-1.jpg', 'Референс А'], [P + 'ref-afisha-2.jpg', 'Референс Б'], [P + 'ref-afisha-3.jpg', 'Референс В']),
  steps('Скачайте один референс.',
        'Загрузите его в ' + CHAT + '.',
        'Напишите свой промт: событие, дата, место, спикер.',
        'Добавьте логотип университета.'),
  dl('/brand/vku-logo-white.png', 'Белый логотип'),
  dl('/brand/vku-logo-blue.png', 'Синий логотип'),
  up(2)),
]

# ------------------------------------------------------------------ KK
KK_UI = dict(title="0-модуль. ЖИ көмегімен сурет жасау", hero="Референс бойынша ЖИ суреттері",
  eyebrow="0-модуль · практика", finalTitle="Дайын!",
  finalText="Екі сурет жасалды.", level="Бет", next="Келесі",
  homework="Екі сурет те жіберілді. Пікір тапсырма беттерінде шығады.", **UP_KK)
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
  up(1)),
 lv('poster', 'Практика', 'cal', '2-тапсырма. Афиша',
  gal('Жүктеу', [P + 'ref-afisha-1.jpg', 'А референсі'], [P + 'ref-afisha-2.jpg', 'Ә референсі'], [P + 'ref-afisha-3.jpg', 'Б референсі']),
  steps('Бір референсті жүктеп алыңыз.',
        'Оны ' + CHAT + ' құралына салыңыз.',
        'Өз промтыңызды жазыңыз: іс-шара, күні, орны, спикер.',
        'Университет логотипін қосыңыз.'),
  dl('/brand/vku-logo-white.png', 'Ақ логотип'),
  dl('/brand/vku-logo-blue.png', 'Көк логотип'),
  up(2)),
]

CSS = ('.gal:has(img[src*="/press0/"]){grid-template-columns:repeat(auto-fit,minmax(220px,300px));justify-content:center}'
       '.gal img[src*="/press0/"]{aspect-ratio:4/5;object-fit:contain;background:#fff}'
       '.refimg img[src*="/press0/"]{max-width:min(480px,100%)}.refimg img[src*="/press0/flow-"]{max-width:min(620px,100%)}'
       '.refimg img[src*="/press0/flow-prompt"]{max-width:min(400px,100%)}'
       '.up{background:#fff;border:2px solid #C9D1E3;border-radius:18px;padding:18px;display:grid;gap:12px}.up p{margin:0}'
       '.uh{display:flex;flex-wrap:wrap;gap:10px;align-items:center;justify-content:space-between;font-size:20px}'
       '.us{font-size:14px;font-weight:800;border-radius:99px;padding:5px 12px;background:#E9EDFB}.us.must{background:var(--goldl)}.us.accepted{background:#DDF5E8;color:#0B6B3E}.us.needs_work{background:var(--ink);color:#fff}'
       '.uz{position:relative;display:grid;gap:4px;justify-items:center;text-align:center;border:2px dashed #7F8DB5;border-radius:16px;padding:26px 14px;background:#F5F7FF;cursor:pointer;font-weight:800;overflow-wrap:anywhere}'
       '.uz small{font-weight:500;color:var(--soft);font-size:14px}.uz input{position:absolute;inset:0;width:100%;opacity:0;cursor:pointer}.uz:hover,.uz:focus-within{border-color:var(--blue)}.uz.has{border-style:solid;border-color:var(--ok);background:#EAF8F1}'
       '.ul{display:grid;gap:6px;font-size:15px;font-weight:700}.ul textarea{font:inherit;font-weight:500;width:100%;box-sizing:border-box;border:1.5px solid #D5DDF8;border-radius:14px;padding:10px 14px;resize:vertical}'
       '.up .act{justify-self:start;margin:0}.up .act:disabled{opacity:.4;cursor:not-allowed}.uf{font-weight:700;overflow-wrap:anywhere}.uw{color:var(--soft);font-size:15px}.ue{color:var(--bad);font-weight:700;font-size:15px}'
       '.ufb{background:#F5F7FF;border-radius:14px;padding:14px;display:grid;gap:8px;font-size:16px}.ufb p{white-space:pre-wrap}.ufb small{color:var(--soft)}'
       '.stepn,.dots{display:none}'
       '@media(max-width:560px){.gal:has(img[src*="/press0/"]){grid-template-columns:1fr 1fr;gap:10px}}')

# Каждый уровень на одном экране; галерея без подписи кнопки не показывает «Скачать»; старт сразу с первой страницы.
# Место для загрузки. Файл отправляет сам урок (src/components/Assignments.tsx), здесь только форма и состояние.
UP_JS = r"""function upDone(n){const s=UP&&UP.tasks[n]&&UP.tasks[n].sub;return !!s&&(!!s.file_name||/https?:\/\//.test(s.body))}
function upOk(l){return l.blocks.every(b=>b.t!=='up'||upDone(b.n))}
function upH(n){if(!UP)return `<p class="uw">${esc(T.upWait)}</p>`;const t=UP.tasks[n]||{},s=t.sub,g=UP.labels,d=UD[n]=UD[n]||{file:null,body:s?s.body:''},lock=s&&s.status==='accepted',f=s&&s.feedback;
 let h=`<div class="uh"><b>${esc(T.upTitle)}</b>${s?`<span class="us ${esc(s.status)}">${esc(s.label)}</span>`:`<span class="us must">${esc(T.upMust)}</span>`}</div>`;
 if(!lock)h+=`<label class="uz${d.file?' has':''}" ondragover="event.preventDefault()" ondrop="event.preventDefault();upF(${n},event.dataTransfer.files[0])"><span>${d.file?ic('check'):'📎'} ${esc(d.file?d.file.name:upDone(n)?g.replaceFile:g.upload)}</span><small>${esc(g.uploadHint)}</small><input type="file" accept="image/*,video/*,application/pdf" onchange="upF(${n},this.files[0])"></label>`;
 if(s&&s.file_url)h+=`<a class="uf" href="${esc(s.file_url)}" target="_blank" rel="noopener">📎 ${esc(s.file_name)}</a>`;
 h+=`<label class="ul">${esc(T.upPrompt)}<textarea rows="3" ${lock?'disabled':''} oninput="UD[${n}].body=this.value;upB(${n})">${esc(d.body)}</textarea></label>`;
 if(!lock)h+=`<button class="act" data-send ${upCan(n)?'':'disabled'} onclick="upS(${n})">${esc(t.busy==='send'?g.uploading:g.send)}</button>`;
 if(t.busy==='check')h+=`<p class="uw">${esc(g.aiAutoChecking)}</p>`;
 if(d.err||t.error)h+=`<p class="ue" role="alert">${esc(d.err||t.error)}</p>`;
 if(f&&f.text)h+=`<div class="ufb"><b>${esc(g.feedback)}</b><p>${esc(f.text)}</p>${f.prompt?`<div class="prompt">${esc(f.prompt)}</div><button class="act" onclick="cp(this)" data-t="${esc(f.prompt)}">${ic('copy')} ${esc(T.copy)}</button>`:''}${f.note?`<small>${esc(f.note)}</small>`:''}</div>`;
 return h}
const upCan=n=>!(UP.tasks[n]||{}).busy&&!!(UD[n].file||upDone(n)||/https?:\/\//.test(UD[n].body));
function upB(n){const e=document.querySelector('#up'+n+' [data-send]');if(e)e.disabled=!upCan(n)}
function upR(){document.querySelectorAll('.up').forEach(e=>{const n=+e.dataset.n,a=document.activeElement,ta=a&&a.tagName==='TEXTAREA'&&e.contains(a)?[a.selectionStart,a.selectionEnd]:null;e.innerHTML=upH(n);if(ta){const x=e.querySelector('textarea');x.focus();x.setSelectionRange(...ta)}});
 const x=$('#nx');if(x&&S.cur!=null&&L[S.cur].blocks.some(b=>b.t==='up')){const ok=upOk(L[S.cur]);x.disabled=!ok;$('#need').textContent=ok?'':T.needTasks}setPill();sendH()}
function upF(n,f){if(!f)return;const big=f.size>50*1048576;UD[n].file=big?null:f;UD[n].err=big?UP.labels.tooBig:'';upR()}
function upS(n){const d=UD[n];d.err='';d.sent=1;parent.postMessage({aiGameSubmit:{task:n,body:d.body,file:d.file}},location.origin)}
const upHi=()=>{if(parent!==window)parent.postMessage({aiGameUploads:1},location.origin)};
addEventListener('message',e=>{if(e.source!==parent||e.origin!==location.origin||!e.data)return;if(e.data.aiGameAsk)upHi();
 if(e.data.aiGameState){const first=!UP;UP=e.data.aiGameState;for(const n in UD){const t=UP.tasks[n];if(!UD[n].sent||!t)continue;if(t.busy==='send')UD[n].sent=2;else if(t.error)UD[n].sent=0;else if(UD[n].sent===2){UD[n].sent=0;UD[n].file=null}}
  const bad=S.cur!=null&&!open(S.cur);if(first&&bad)go(L.findIndex((_,i)=>!done(i)));else if(first&&S.cur==null)L.every((_,i)=>done(i))&&document.querySelector('.final')?0:map();else upR()}});
upHi();
"""

PATCH = [
    ("function screens(l){const out=[];let cur=null;l.blocks.forEach(b=>{if(!cur||b.t==='h'){cur=[b];out.push(cur)}else cur.push(b)});", "function screens(l){const out=[l.blocks];"),
    ('<a class="dl" href="${g[0]}" download target="_blank" rel="noopener">${ic(\'down\')} ${esc(b.dl)}</a></figure>', '${b.dl?`<a class="dl" href="${g[0]}" download target="_blank" rel="noopener">${ic(\'down\')} ${esc(b.dl)}</a>`:\'\'}</figure>'),
    (" case 'task':", " case 'up':return `<div class=\"blk up\" id=\"up${b.n}\" data-n=\"${b.n}\">${upH(b.n)}</div>`;\n case 'task':"),
    ("function go(i,st){", UP_JS + "function go(i,st){"),
    ("const done=i=>!!L[i]&&S.stars[L[i].id]!=null,", "let UP=null;const UD={}; // UP: состояние загрузок от урока, UD: черновики\nconst done=i=>!!L[i]&&S.stars[L[i].id]!=null&&(!UP||upOk(L[i])),"),
    ("need=tids.some(x=>!S.tasks[x]);", "need=tids.some(x=>!S.tasks[x])||(sc!=='quiz'&&!upOk({blocks:sc}));"),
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
