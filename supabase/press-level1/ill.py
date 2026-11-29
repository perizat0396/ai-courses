"""Иллюстрации для игр «AI для пресс-службы» — плоская векторная графика без текста
(подходит и для русской, и для казахской версии). Пишет public/lessons/press/*.svg.
Запуск: python3 supabase/press-level1/ill.py
"""
import pathlib
OUT = pathlib.Path(__file__).resolve().parents[2] / 'public' / 'lessons' / 'press'
OUT.mkdir(parents=True, exist_ok=True)

W, H = 640, 300
NAVY, BLUE, VIO, TEAL, AMB, PINK = '#1E2453', '#004AAD', '#6C5CE7', '#14B8A6', '#F5B301', '#EC4899'
RED, GREEN, WHITE, LINE, SOFT, BG = '#EF4444', '#22C55E', '#FFFFFF', '#C9D2F2', '#DFE6FF', '#EEF2FF'

DEFS = f'''<defs>
<filter id="sh" x="-20%" y="-20%" width="140%" height="160%"><feDropShadow dx="0" dy="6" stdDeviation="8" flood-color="#1E2453" flood-opacity=".14"/></filter>
<linearGradient id="gb" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3B6FE0"/><stop offset="1" stop-color="{VIO}"/></linearGradient>
<linearGradient id="gt" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{TEAL}"/><stop offset="1" stop-color="#3B82F6"/></linearGradient>
<linearGradient id="gp" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{VIO}"/><stop offset="1" stop-color="{PINK}"/></linearGradient>
</defs>'''

def svg(body, bg=True):
    back = f'<rect width="{W}" height="{H}" rx="22" fill="{BG}"/>' \
           f'<circle cx="590" cy="40" r="90" fill="{SOFT}" opacity=".7"/><circle cx="40" cy="270" r="70" fill="{SOFT}" opacity=".7"/>' if bg else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{DEFS}{back}{body}</svg>'

# ---------------------------------------------------------------- примитивы
def card(x, y, w, h, fill=WHITE, r=14, sh=True, stroke=None):
    s = f' stroke="{stroke}" stroke-width="2"' if stroke else ''
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}"{s}{" filter=\"url(#sh)\"" if sh else ""}/>'

def bars(x, y, w, n=3, gap=14, color=LINE, h=7, pattern=(1, .86, .62, .93, .7)):
    return ''.join(f'<rect x="{x}" y="{y + i * gap}" width="{w * pattern[i % len(pattern)]:.0f}" height="{h}" rx="{h/2}" fill="{color}"/>' for i in range(n))

def circle(cx, cy, r, fill):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}"/>'

def bubble(x, y, w, h, fill=WHITE, tail='left', stroke=None):
    tx = x + 22 if tail == 'left' else x + w - 22
    d = 10 if tail == 'left' else -10
    s = f' stroke="{stroke}" stroke-width="2"' if stroke else ''
    return (f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="{fill}"{s}/>'
            f'<path d="M{tx} {y + h - 2} l{-d} 16 l{d * 2.2:.0f} -16z" fill="{fill}"/></g>')

def check(cx, cy, r=16, fill=GREEN, mark=None):
    mark = mark or ('#0E9F8E' if fill in ('#fff', WHITE) else '#fff')
    return circle(cx, cy, r, fill) + f'<path d="M{cx - r*.45:.1f} {cy} l{r*.32:.1f} {r*.34:.1f} l{r*.6:.1f} {-r*.68:.1f}" fill="none" stroke="{mark}" stroke-width="{r*.22:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'

def cross(cx, cy, r=16, fill=RED):
    k = r * .38
    return circle(cx, cy, r, fill) + f'<path d="M{cx-k} {cy-k}L{cx+k} {cy+k}M{cx+k} {cy-k}L{cx-k} {cy+k}" stroke="#fff" stroke-width="{r*.22:.1f}" stroke-linecap="round"/>'

def spark(cx, cy, s=16, fill=WHITE):
    return f'<path d="M{cx} {cy-s} C{cx+s*.15} {cy-s*.15} {cx+s*.15} {cy-s*.15} {cx+s} {cy} C{cx+s*.15} {cy+s*.15} {cx+s*.15} {cy+s*.15} {cx} {cy+s} C{cx-s*.15} {cy+s*.15} {cx-s*.15} {cy+s*.15} {cx-s} {cy} C{cx-s*.15} {cy-s*.15} {cx-s*.15} {cy-s*.15} {cx} {cy-s}z" fill="{fill}"/>'

def ai(cx, cy, r=30, grad='gb'):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#{grad})" filter="url(#sh)"/>' + spark(cx, cy, r * .5) + spark(cx + r*.42, cy - r*.4, r*.16)

def person(cx, cy, s=1.0, fill=NAVY, skin='#F2C9A8'):
    return (f'<circle cx="{cx}" cy="{cy}" r="{34*s}" fill="{WHITE}" filter="url(#sh)"/>'
            f'<circle cx="{cx}" cy="{cy-8*s}" r="{11*s}" fill="{skin}"/>'
            f'<path d="M{cx-20*s} {cy+22*s} q{20*s} {-26*s} {40*s} 0z" fill="{fill}"/>')

def img_icon(x, y, w, h, c1=TEAL, c2=BLUE):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#DCF3F1"/>'
            f'<circle cx="{x+w*.72}" cy="{y+h*.3}" r="{min(w,h)*.1}" fill="{AMB}"/>'
            f'<path d="M{x} {y+h} L{x+w*.35} {y+h*.45} L{x+w*.6} {y+h*.78} L{x+w*.75} {y+h*.6} L{x+w} {y+h}z" fill="{c1}"/>'
            f'<path d="M{x} {y+h} L{x+w*.35} {y+h*.45} L{x+w*.55} {y+h} z" fill="{c2}" opacity=".55"/>')

def play(cx, cy, r=18, fill=PINK):
    return circle(cx, cy, r, fill) + f'<path d="M{cx-r*.3} {cy-r*.45} L{cx+r*.5} {cy} L{cx-r*.3} {cy+r*.45}z" fill="#fff"/>'

def phone(x, y, w=120, h=220, inner=''):
    return (f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="20" fill="{NAVY}"/>'
            f'<rect x="{x+7}" y="{y+7}" width="{w-14}" height="{h-14}" rx="14" fill="{WHITE}"/></g>'
            f'<rect x="{x+w/2-16}" y="{y+12}" width="32" height="6" rx="3" fill="{NAVY}"/>{inner}')

def browser(x, y, w, h, inner='', bar=NAVY):
    return (f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{WHITE}"/>'
            f'<path d="M{x} {y+14} a14 14 0 0 1 14 -14 h{w-28} a14 14 0 0 1 14 14 v14 h{-w}z" fill="{bar}"/></g>'
            + ''.join(circle(x + 16 + i * 13, y + 14, 4, c) for i, c in enumerate([RED, AMB, GREEN])) + inner)

def laptop(x, y, w=300, inner=''):
    h = w * .6
    return (f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{NAVY}"/>'
            f'<rect x="{x+10}" y="{y+10}" width="{w-20}" height="{h-20}" rx="6" fill="{WHITE}"/>'
            f'<path d="M{x-24} {y+h} h{w+48} l-14 14 h{-w-20}z" fill="#AEB8DE"/></g>{inner}')

def folder(x, y, w=150, h=110, fill=AMB):
    return (f'<g filter="url(#sh)"><path d="M{x} {y+14} a10 10 0 0 1 10 -10 h{w*.32} l12 12 h{w*.68-22} a10 10 0 0 1 10 10 v{h-16} a10 10 0 0 1 -10 10 h{-w+20} a10 10 0 0 1 -10 -10z" fill="{fill}"/>'
            f'<rect x="{x}" y="{y+28}" width="{w}" height="{h-24}" rx="10" fill="#FFD54A"/></g>')

def doc(x, y, w=90, h=115, fill=WHITE, accent=BLUE, n=4):
    return card(x, y, w, h, fill, 10) + f'<rect x="{x+12}" y="{y+14}" width="{w*.5}" height="9" rx="4.5" fill="{accent}"/>' + bars(x + 12, y + 34, w - 24, n, 14)

def zipbox(x, y, s=1.0):
    w, h = 96 * s, 112 * s
    return (card(x, y, w, h, '#FFF7E0', 12) +
            ''.join(f'<rect x="{x+w/2-6*s}" y="{y+10*s+i*12*s}" width="{12*s}" height="{7*s}" rx="2" fill="{AMB if i%2 else NAVY}"/>' for i in range(5)) +
            f'<rect x="{x+w/2-11*s}" y="{y+72*s}" width="{22*s}" height="{24*s}" rx="5" fill="{NAVY}"/><rect x="{x+w/2-5*s}" y="{y+80*s}" width="{10*s}" height="{8*s}" rx="2" fill="{AMB}"/>')

def toggle(x, y, on=True, w=64, h=34):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="{BLUE if on else "#C3CAE3"}"/>'
            f'<circle cx="{x + (w - h/2) if on else x + h/2}" cy="{y + h/2}" r="{h/2 - 4}" fill="#fff"/>')

def lock(cx, cy, s=1.0, fill=NAVY):
    return (f'<path d="M{cx-14*s} {cy-6*s} v{-10*s} a{14*s} {14*s} 0 0 1 {28*s} 0 v{10*s}" fill="none" stroke="{fill}" stroke-width="{6*s}"/>'
            f'<rect x="{cx-22*s}" y="{cy-8*s}" width="{44*s}" height="{36*s}" rx="{8*s}" fill="{fill}"/><circle cx="{cx}" cy="{cy+8*s}" r="{5*s}" fill="{AMB}"/>')

def shield(cx, cy, s=1.0, fill='url(#gt)', inner=''):
    return (f'<path d="M{cx} {cy-60*s} l{50*s} {18*s} v{34*s} c0 {40*s} {-26*s} {62*s} {-50*s} {72*s} c{-24*s} {-10*s} {-50*s} {-32*s} {-50*s} {-72*s} v{-34*s}z" fill="{fill}" filter="url(#sh)"/>{inner}')

def mail(x, y, w=150, h=100, fill=WHITE):
    return card(x, y, w, h, fill, 12) + f'<path d="M{x+6} {y+8} L{x+w/2} {y+h*.55} L{x+w-6} {y+8}" fill="none" stroke="{BLUE}" stroke-width="5" stroke-linejoin="round"/>'

def cal(x, y, s=1.0):
    w = 110 * s
    out = card(x, y, w, w, WHITE, 12) + f'<path d="M{x} {y+12*s} a12 12 0 0 1 12 -12 h{w-24} a12 12 0 0 1 12 12 v{18*s} h{-w}z" fill="{RED}"/>'
    for r in range(3):
        for c in range(4):
            out += f'<rect x="{x+12*s+c*24*s}" y="{y+42*s+r*20*s}" width="{16*s}" height="{12*s}" rx="3" fill="{BLUE if (r, c) == (1, 2) else SOFT}"/>'
    return out

def mic(cx, cy, s=1.0, fill=PINK):
    return (f'<rect x="{cx-18*s}" y="{cy-46*s}" width="{36*s}" height="{64*s}" rx="{18*s}" fill="{fill}" filter="url(#sh)"/>'
            f'<path d="M{cx-32*s} {cy} a{32*s} {32*s} 0 0 0 {64*s} 0" fill="none" stroke="{NAVY}" stroke-width="{6*s}"/>'
            f'<path d="M{cx} {cy+32*s} v{18*s} M{cx-18*s} {cy+52*s} h{36*s}" stroke="{NAVY}" stroke-width="{6*s}" stroke-linecap="round"/>')

def wave(x, y, n=14, color=VIO):
    hs = [10, 22, 36, 18, 44, 28, 14, 38, 24, 46, 20, 30, 12, 26]
    return ''.join(f'<rect x="{x+i*12}" y="{y-hs[i%14]/2}" width="7" height="{hs[i%14]}" rx="3.5" fill="{color}"/>' for i in range(n))

def arrow(x1, y1, x2, y2, color=NAVY, w=5, dash=False):
    import math
    a = math.atan2(y2 - y1, x2 - x1); L = 14
    p1 = (x2 - L * math.cos(a - .5), y2 - L * math.sin(a - .5)); p2 = (x2 - L * math.cos(a + .5), y2 - L * math.sin(a + .5))
    d = ' stroke-dasharray="2 12"' if dash else ''
    return (f'<path d="M{x1} {y1} L{x2 - 6*math.cos(a):.1f} {y2 - 6*math.sin(a):.1f}" stroke="{color}" stroke-width="{w}" stroke-linecap="round"{d}/>'
            f'<path d="M{x2} {y2} L{p1[0]:.1f} {p1[1]:.1f} L{p2[0]:.1f} {p2[1]:.1f}z" fill="{color}"/>')

def bulb(cx, cy, s=1.0):
    return (f'<circle cx="{cx}" cy="{cy}" r="{40*s}" fill="{AMB}" filter="url(#sh)"/>'
            f'<rect x="{cx-18*s}" y="{cy+34*s}" width="{36*s}" height="{22*s}" rx="{6*s}" fill="{NAVY}"/>'
            f'<path d="M{cx-12*s} {cy+12*s} l{8*s} {-16*s} l{8*s} {12*s} l{8*s} {-12*s} l{8*s} {16*s}" fill="none" stroke="#fff" stroke-width="{4*s}" stroke-linejoin="round"/>')

def magnifier(cx, cy, s=1.0, fill=NAVY):
    return f'<circle cx="{cx}" cy="{cy}" r="{30*s}" fill="#fff" fill-opacity=".6" stroke="{fill}" stroke-width="{9*s}"/><path d="M{cx+22*s} {cy+22*s} l{30*s} {30*s}" stroke="{fill}" stroke-width="{12*s}" stroke-linecap="round"/>'

import re as _re
_LOGO = {}
def logo_img(x, y, w, color='blue'):
    # логотип встраиваем внутрь SVG: в <img> внешние файлы не подгружаются
    if color not in _LOGO:
        t = (OUT.parent.parent / 'brand' / f'vku-logo-{color}.svg').read_text()
        t = t[t.index('<svg'):]
        inner = t[t.index('>') + 1:t.rindex('</svg>')]
        inner = _re.sub(r'<defs>.*?</defs>', '', inner, flags=_re.S).replace('clip-path="url(#clip0_1_4)"', '')
        _LOGO[color] = inner
    return f'<svg x="{x}" y="{y}" width="{w}" height="{w*122/114:.0f}" viewBox="0 0 114 122">{_LOGO[color]}</svg>'

def post(x, y, w=170, accent=BLUE, logo=False):
    h = w * 1.25
    out = card(x, y, w, h, WHITE, 14) + img_icon(x + 10, y + 10, w - 20, h * .55)
    out += bars(x + 12, y + h * .55 + 24, w - 24, 3, 14)
    out += circle(x + 20, y + h - 18, 6, PINK) + circle(x + 40, y + h - 18, 6, SOFT) + circle(x + 60, y + h - 18, 6, SOFT)
    if logo:
        out += f'<rect x="{x+w-46}" y="{y+16}" width="30" height="32" rx="6" fill="{BLUE}"/>' + logo_img(x + w - 43, y + 18, 24, 'white')
    return out

# ---------------------------------------------------------------- формула промта: 6 блоков
F6 = [(BLUE, 'users'), (VIO, 'target'), (TEAL, 'info'), (PINK, 'image'), (AMB, 'list'), (RED, 'ban')]
def formula(hi=None, chip=None):
    out = card(170, 26, 300, 248, WHITE, 18)
    for i, (c, _) in enumerate(F6):
        yy = 44 + i * 37
        on = hi is None or hi == i
        op = '1' if on else '.25'
        out += f'<g opacity="{op}"><rect x="188" y="{yy}" width="264" height="29" rx="9" fill="{c}" fill-opacity="{1 if hi == i else .16}"/>'
        out += f'<rect x="198" y="{yy+8}" width="13" height="13" rx="4" fill="{WHITE if hi == i else c}"/>'
        out += bars(222, yy + 11, 200 - (i * 17) % 60, 1, 0, WHITE if hi == i else c, 7) + '</g>'
    if hi is not None:
        c = F6[hi][0]
        out += f'<path d="M470 {58 + hi*37} h40" stroke="{c}" stroke-width="4" stroke-dasharray="2 9" stroke-linecap="round"/>'
        out += circle(540, 58 + hi * 37, 30, c) + f'<g transform="translate(540 {58+hi*37})">{chip or ""}</g>'
    return svg(out)

GL = {  # маленькие глифы для чипов формулы (рисуются в точке 0,0)
 'role': f'<circle cx="0" cy="-6" r="8" fill="#fff"/><path d="M-14 14 q14 -18 28 0z" fill="#fff"/>',
 'task': f'<circle cx="0" cy="0" r="14" fill="none" stroke="#fff" stroke-width="4"/><circle cx="0" cy="0" r="5" fill="#fff"/>',
 'ctx': f'<rect x="-12" y="-15" width="24" height="30" rx="4" fill="#fff"/><path d="M-6 -6 h12 M-6 1 h12 M-6 8 h8" stroke="{TEAL}" stroke-width="3" stroke-linecap="round"/>',
 'ref': f'<rect x="-15" y="-12" width="30" height="24" rx="4" fill="#fff"/><path d="M-15 12 L-4 -1 L4 7 L9 2 L15 12z" fill="{PINK}"/>',
 'fmt': f'<path d="M-12 -10 h24 M-12 0 h24 M-12 10 h16" stroke="#fff" stroke-width="4" stroke-linecap="round"/>',
 'ban': f'<circle cx="0" cy="0" r="13" fill="none" stroke="#fff" stroke-width="4"/><path d="M-9 9 L9 -9" stroke="#fff" stroke-width="4"/>',
}

ILL = {}
def add(name, body): ILL[name] = body

# ---------------------------------------------------------------- занятие 1
add('welcome', svg(laptop(170, 46, 300, bubble(200, 74, 150, 44, SOFT, 'left') + bubble(290, 132, 150, 40, '#E4F7F5', 'right') + bars(212, 88, 110, 2, 12, '#9BA8D8'))
    + card(40, 70, 110, 90, WHITE) + bars(54, 88, 80, 4, 14)
    + card(500, 50, 104, 84, WHITE) + img_icon(510, 60, 84, 64)
    + card(492, 160, 112, 78, WHITE) + play(548, 199, 22)))
add('logo-rule', svg(card(90, 50, 210, 200, BLUE, 18) + logo_img(150, 90, 90, 'white')
    + card(340, 50, 210, 200, WHITE, 18) + logo_img(400, 90, 90, 'blue') + check(290, 60) + check(540, 60)))
add('logo-no-ai', svg(card(70, 60, 220, 180, WHITE, 18) + logo_img(135, 90, 90, 'blue') + check(280, 70, 20)
    + card(350, 60, 220, 180, WHITE, 18)
    + f'<g transform="translate(470 150) skewX(-18) scale(1.25 .7) translate(-45 -48)" opacity=".85">{logo_img(0, 0, 90, "blue").replace("#004AAD", "#8B5CF6")}</g>'
    + cross(560, 70, 20)))
add('prompt-what', svg(person(110, 150, 1.4) + bubble(190, 80, 230, 90, WHITE, 'left') + bars(212, 104, 180, 3, 16)
    + arrow(430, 150, 470, 150, BLUE) + ai(530, 150, 44)))
add('weak-strong', svg(bubble(50, 70, 200, 60, WHITE, 'left') + bars(70, 94, 140, 1) + cross(250, 70, 18)
    + ai(150, 220, 26, 'gp') + bars(185, 212, 70, 2, 12, '#B9C1E3')
    + bubble(320, 40, 270, 150, WHITE, 'left')
    + ''.join(f'<rect x="338" y="{60+i*20}" width="12" height="12" rx="4" fill="{F6[i][0]}"/>' for i in range(6))
    + bars(358, 63, 200, 6, 20) + check(590, 40, 18) + ai(430, 245, 26) + post(480, 210, 70)))
add('last-line', svg(bubble(60, 60, 260, 120, WHITE, 'left') + bars(84, 84, 210, 4, 18)
    + f'<rect x="84" y="140" width="200" height="16" rx="8" fill="{AMB}"/>'
    + ai(420, 110, 34) + bubble(360, 170, 220, 80, '#F1EDFF', 'right')
    + ''.join(f'<text x="{392+i*58}" y="226" font-family="Arial,sans-serif" font-weight="800" font-size="40" fill="{VIO}">?</text>' for i in range(3))))
add('template', svg(card(170, 30, 300, 240, WHITE, 18)
    + ''.join(f'<rect x="190" y="{52+i*34}" width="14" height="14" rx="4" fill="{F6[i][0]}"/>'
              f'<rect x="214" y="{52+i*34}" width="{70+(i*23)%40}" height="10" rx="5" fill="{LINE}"/>'
              f'<rect x="{300+(i*23)%40}" y="{47+i*34}" width="{110-(i*23)%40}" height="20" rx="6" fill="none" stroke="{F6[i][0]}" stroke-width="2.5" stroke-dasharray="5 4"/>' for i in range(6))
    + f'<g filter="url(#sh)"><rect x="470" y="200" width="110" height="46" rx="14" fill="{NAVY}"/></g>'
    + f'<rect x="490" y="213" width="16" height="20" rx="3" fill="none" stroke="#fff" stroke-width="3"/><rect x="497" y="219" width="16" height="20" rx="3" fill="{NAVY}" stroke="#fff" stroke-width="3"/>'
    + bars(524, 220, 40, 1, 0, '#fff', 7)))
for i, k in enumerate(['role', 'task', 'ctx', 'ref', 'fmt', 'ban']):
    add('f-' + k, formula(i, GL[k]))
add('ref-what', svg(post(70, 40, 150) + arrow(240, 150, 290, 150, BLUE) + card(310, 40, 260, 220, WHITE, 18)
    + img_icon(326, 56, 110, 80) + img_icon(446, 56, 108, 80, PINK, VIO) + img_icon(326, 146, 228, 98, TEAL, BLUE)))
add('ref-tech', svg(post(90, 40, 170)
    + ''.join(f'<path d="M262 {y} h70" stroke="{c}" stroke-width="3" stroke-dasharray="2 8" stroke-linecap="round"/>'
              f'<rect x="340" y="{y-16}" width="220" height="32" rx="10" fill="{c}" fill-opacity=".14"/><rect x="352" y="{y-6}" width="12" height="12" rx="4" fill="{c}"/>' + bars(374, y - 3, 150, 1, 0, c, 6)
              for y, c in [(70, BLUE), (130, VIO), (190, TEAL), (250, PINK)])))
add('reverse1', svg(post(60, 40, 160) + arrow(240, 150, 290, 150, BLUE) + ai(330, 150, 32)
    + arrow(370, 150, 410, 150, BLUE) + card(430, 50, 160, 200, WHITE, 16)
    + ''.join(f'<rect x="448" y="{72+i*36}" width="18" height="18" rx="5" fill="{c}"/>' + bars(476, 78 + i * 36, 96, 1) for i, c in enumerate([BLUE, VIO, TEAL, PINK, AMB]))))
add('reverse2', svg(card(60, 60, 150, 180, WHITE, 16)
    + ''.join(f'<rect x="76" y="{80+i*30}" width="14" height="14" rx="4" fill="{c}"/>' + bars(98, 84 + i * 30, 96, 1) for i, c in enumerate([BLUE, VIO, TEAL, PINK, AMB]))
    + arrow(230, 150, 280, 150, BLUE) + ai(320, 150, 32) + arrow(360, 150, 410, 150, BLUE) + post(430, 30, 160, logo=True) + check(590, 40, 18)))

# ---------------------------------------------------------------- занятие 2: Claude
add('devices', svg(browser(40, 60, 200, 150, bars(60, 100, 160, 4, 18)) + laptop(270, 70, 190, bars(290, 100, 140, 3, 16))
    + phone(500, 40, 110, 210, bars(520, 80, 70, 5, 16))))
_unused_plans = (svg(card(110, 40, 190, 220, WHITE, 18) + f'<rect x="130" y="62" width="70" height="14" rx="7" fill="{TEAL}"/>'
    + ''.join(check(146, 110 + i * 34, 10) + bars(166, 106 + i * 34, 100, 1) for i in range(4))
    + card(340, 30, 200, 240, 'url(#gb)', 18) + f'<rect x="362" y="54" width="70" height="14" rx="7" fill="{AMB}"/>'
    + ''.join(check(378, 102 + i * 34, 10, '#fff') + bars(398, 98 + i * 34, 110, 1, 0, '#C9D4FF') for i in range(5))))
add('signup', svg(browser(40, 50, 260, 200, f'<rect x="70" y="100" width="200" height="34" rx="10" fill="{WHITE}" stroke="{LINE}" stroke-width="2"/>'
    + f'<circle cx="92" cy="117" r="9" fill="none" stroke="{BLUE}" stroke-width="4"/>' + bars(110, 113, 130, 1)
    + f'<rect x="70" y="148" width="200" height="34" rx="10" fill="{NAVY}"/>' + bars(120, 162, 100, 1, 0, '#fff'))
    + arrow(320, 150, 370, 150, BLUE) + phone(390, 40, 130, 220, bubble(405, 90, 100, 60, SOFT, 'left')
    + ''.join(f'<rect x="{413+i*15}" y="{110}" width="11" height="16" rx="3" fill="{BLUE}"/>' for i in range(6))) + lock(565, 150, 1.0, TEAL)))
add('phone-verify', svg(phone(250, 40, 140, 230, ''.join(f'<rect x="{268+i*18}" y="140" width="14" height="22" rx="4" fill="{BLUE}"/>' for i in range(6))
    + bars(272, 100, 96, 1)) + shield(500, 150, 1.0, 'url(#gt)', check(500, 145, 20, '#fff')) + person(130, 150, 1.3)))
add('mail-spam', svg(mail(90, 80, 200, 140) + arrow(310, 150, 360, 150, BLUE) + folder(380, 70, 190, 150, '#F59E0B')
    + card(410, 120, 130, 70, WHITE, 10) + bars(424, 136, 100, 3, 14) + magnifier(560, 110, .7, NAVY)))
add('desktop-app', svg(laptop(160, 40, 320, f'<rect x="180" y="60" width="64" height="152" rx="6" fill="{SOFT}"/>' + bars(190, 76, 44, 6, 18, '#AFBBEA')
    + bubble(260, 70, 170, 50, '#F1EDFF', 'right') + bubble(260, 140, 190, 54, WHITE, 'left', LINE) + spark(300, 166, 10, VIO))))
add('install', svg(card(50, 90, 120, 120, WHITE, 18) + f'<path d="M110 120 v50 M90 152 l20 20 l20 -20" stroke="{BLUE}" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    + arrow(190, 150, 240, 150, NAVY) + card(260, 80, 130, 140, WHITE, 18) + f'<rect x="280" y="170" width="90" height="14" rx="7" fill="{SOFT}"/><rect x="280" y="170" width="62" height="14" rx="7" fill="{TEAL}"/>' + bars(282, 110, 86, 2, 16)
    + arrow(410, 150, 460, 150, NAVY) + f'<rect x="480" y="90" width="120" height="120" rx="30" fill="url(#gb)" filter="url(#sh)"/>' + spark(540, 150, 30)))
add('mobile', svg(phone(250, 30, 140, 240, bubble(266, 70, 90, 40, SOFT, 'left') + bubble(286, 126, 90, 40, '#F1EDFF', 'right') + bubble(266, 182, 96, 40, SOFT, 'left'))
    + mic(130, 150, 1.0) + img_icon(450, 100, 120, 100)))
add('open-claude', svg(browser(90, 40, 460, 220, f'<rect x="140" y="56" width="300" height="0"/>' + ai(320, 120, 30)
    + f'<rect x="170" y="170" width="300" height="46" rx="14" fill="{WHITE}" stroke="{LINE}" stroke-width="2"/>' + bars(190, 189, 200, 1)
    + circle(448, 193, 13, BLUE))))
add('send', svg(card(70, 80, 360, 140, WHITE, 18) + bars(96, 110, 300, 3, 22)
    + f'<g filter="url(#sh)"><rect x="460" y="100" width="130" height="100" rx="20" fill="{NAVY}"/></g>'
    + f'<path d="M560 130 v28 h-56 M516 146 l-14 12 l14 12" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'))
add('fix', svg(card(110, 40, 300, 220, WHITE, 18) + bars(134, 66, 250, 3, 18)
    + f'<rect x="126" y="118" width="268" height="58" rx="10" fill="{AMB}" fill-opacity=".22" stroke="{AMB}" stroke-width="2.5"/>' + bars(140, 132, 230, 2, 18)
    + bars(134, 196, 250, 3, 18) + f'<path d="M430 150 h40" stroke="{AMB}" stroke-width="4" stroke-dasharray="2 9" stroke-linecap="round"/>'
    + circle(520, 150, 44, AMB) + f'<path d="M500 168 l6 -20 l28 -28 l14 14 l-28 28z" fill="#fff"/>'))
add('files', svg(doc(40, 60, 90, 115, WHITE, RED) + doc(140, 90, 90, 115, WHITE, BLUE) + card(240, 60, 100, 115, WHITE, 10) + img_icon(250, 70, 80, 95)
    + arrow(360, 150, 410, 150, BLUE) + browser(430, 50, 180, 200, bubble(448, 96, 140, 50, SOFT, 'right') + bars(460, 112, 100, 1) + ai(472, 200, 18))))
add('screenshot', svg(post(70, 40, 160) + f'<rect x="64" y="34" width="172" height="212" rx="16" fill="none" stroke="{PINK}" stroke-width="3" stroke-dasharray="8 6"/>'
    + arrow(260, 150, 310, 150, BLUE) + ai(350, 150, 30) + arrow(390, 150, 430, 150, BLUE) + post(450, 40, 150, logo=True)))
add('privacy', svg(shield(320, 155, 1.6, 'url(#gt)', lock(320, 145, 1.1, '#fff'))
    + doc(90, 90, 90, 115) + f'<path d="M80 80 L190 215" stroke="{RED}" stroke-width="8" stroke-linecap="round"/>' + person(520, 150, 1.3)))
add('project', svg(folder(220, 70, 200, 160) + doc(240, 40, 70, 90, WHITE, BLUE, 3) + card(320, 46, 70, 84, WHITE, 10) + logo_img(332, 56, 46, 'blue')
    + img_icon(395, 52, 60, 70) + bubble(470, 160, 130, 50, WHITE, 'left') + bars(486, 176, 90, 1) + spark(120, 120, 18, AMB) + spark(150, 190, 10, VIO)))
add('in-project', svg(folder(60, 80, 180, 140) + ''.join(arrow(250, 150, 320, 70 + i * 80, BLUE, 4) for i in range(3))
    + ''.join(bubble(340, 44 + i * 80, 230, 52, WHITE, 'left') + bars(358, 62 + i * 80, 150, 1) + check(570, 50 + i * 80, 12) for i in range(3))))
add('file-create', svg(toggle(110, 133, True, 90, 46) + arrow(220, 156, 280, 156, BLUE)
    + doc(300, 70, 90, 120, WHITE, BLUE) + doc(400, 90, 90, 120, WHITE, '#D24726') + doc(500, 70, 90, 120, WHITE, GREEN)))
add('skill-what', svg(zipbox(120, 80, 1.1) + arrow(250, 150, 300, 150, BLUE) + doc(320, 60, 110, 140, WHITE, VIO, 5)
    + ai(520, 150, 40) + arrow(440, 150, 470, 150, BLUE)))
add('builtin', svg(ai(110, 150, 40) + ''.join(arrow(160, 150, 230, 60 + i * 60, BLUE, 4) for i in range(4))
    + ''.join(card(250, 36 + i * 60, 330, 48, WHITE, 12) + f'<rect x="264" y="{48+i*60}" width="26" height="26" rx="6" fill="{c}"/>' + bars(304, 56 + i * 60, 220, 1) + check(560, 60 + i * 60, 11)
              for i, c in enumerate([BLUE, '#D24726', GREEN, RED]))))
add('skills-official', svg(''.join(zipbox(70 + i * 120, 70 + (i % 2) * 30, .95) for i in range(4)) + spark(560, 70, 22, AMB) + spark(590, 120, 12, VIO)))
add('skills-course', svg(zipbox(110, 80, 1.1) + f'<rect x="150" y="96" width="34" height="36" rx="8" fill="{BLUE}"/>' + logo_img(154, 99, 26, 'white')
    + arrow(240, 150, 290, 150, BLUE) + post(310, 40, 140, logo=True) + phone(480, 40, 110, 210, play(535, 145, 24))))
add('skill-danger', svg(shield(320, 155, 1.6, 'url(#gt)', check(320, 140, 26, '#fff')) + zipbox(90, 90, 1.0) + check(186, 92, 16)
    + zipbox(460, 90, 1.0) + cross(556, 92, 16) + f'<path d="M470 100 L550 195" stroke="{RED}" stroke-width="7" stroke-linecap="round" opacity=".8"/>'))
add('skill-before', svg(card(140, 90, 360, 120, WHITE, 18) + f'<rect x="166" y="120" width="40" height="40" rx="10" fill="{SOFT}"/>' + doc(170, 116, 32, 44, WHITE, BLUE, 1)
    + bars(222, 128, 150, 2, 18) + toggle(420, 128, True, 60, 34)))
add('skill-upload', svg(zipbox(70, 90, 1.0) + arrow(180, 150, 230, 150, BLUE) + browser(250, 60, 220, 180,
    f'<rect x="280" y="110" width="160" height="100" rx="14" fill="none" stroke="{BLUE}" stroke-width="3" stroke-dasharray="8 6"/>'
    + f'<path d="M360 180 v-44 M342 152 l18 -18 l18 18" stroke="{BLUE}" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    + arrow(490, 150, 520, 150, BLUE) + toggle(530, 133, True, 70, 36)))
add('skill-use', svg(bubble(60, 80, 220, 90, WHITE, 'left') + bars(82, 104, 170, 3, 18) + arrow(300, 150, 350, 150, BLUE) + ai(380, 150, 24)
    + card(430, 30, 180, 240, BLUE, 16) + logo_img(570, 44, 26, 'white') + bars(450, 190, 120, 3, 18, '#9EB8FF')
    + f'<circle cx="520" cy="110" r="44" fill="{AMB}" opacity=".95"/><circle cx="500" cy="95" r="20" fill="{PINK}" opacity=".9"/>'))
def hub(center, items):
    out = ''
    import math
    for i, (glyph, c) in enumerate(items):
        a = -math.pi / 2 + i * 2 * math.pi / len(items)
        x, y = 320 + 210 * math.cos(a) * 1.0, 150 + 105 * math.sin(a)
        out += f'<path d="M320 150 L{x:.0f} {y:.0f}" stroke="{LINE}" stroke-width="4" stroke-dasharray="3 9" stroke-linecap="round"/>'
    for i, (glyph, c) in enumerate(items):
        a = -math.pi / 2 + i * 2 * math.pi / len(items)
        x, y = 320 + 210 * math.cos(a), 150 + 105 * math.sin(a)
        out += f'<g filter="url(#sh)"><rect x="{x-34:.0f}" y="{y-34:.0f}" width="68" height="68" rx="18" fill="{WHITE}"/></g><g transform="translate({x:.0f} {y:.0f})">{glyph(c)}</g>'
    return out + center
G_FOLDER = lambda c: f'<path d="M-20 -12 h14 l5 5 h21 v24 h-40z" fill="{c}"/>'
G_MAIL = lambda c: f'<rect x="-20" y="-14" width="40" height="28" rx="5" fill="{c}"/><path d="M-17 -10 L0 3 L17 -10" fill="none" stroke="#fff" stroke-width="3.5"/>'
G_CAL = lambda c: f'<rect x="-18" y="-16" width="36" height="34" rx="6" fill="{c}"/><rect x="-18" y="-16" width="36" height="10" rx="4" fill="{NAVY}"/><rect x="-10" y="0" width="8" height="7" rx="2" fill="#fff"/><rect x="2" y="0" width="8" height="7" rx="2" fill="#fff"/>'
G_PAL = lambda c: f'<circle cx="0" cy="0" r="19" fill="{c}"/><circle cx="-7" cy="-6" r="4" fill="#fff"/><circle cx="6" cy="-8" r="4" fill="{AMB}"/><circle cx="8" cy="5" r="4" fill="{TEAL}"/>'
G_IMG = lambda c: f'<rect x="-20" y="-15" width="40" height="30" rx="5" fill="{c}"/><path d="M-20 15 L-6 -1 L4 9 L10 3 L20 15z" fill="#fff"/>'
G_DOC = lambda c: f'<rect x="-14" y="-18" width="28" height="36" rx="5" fill="{c}"/><path d="M-7 -8 h14 M-7 0 h14 M-7 8 h9" stroke="#fff" stroke-width="3" stroke-linecap="round"/>'
SERV = [(G_FOLDER, '#1FA463'), (G_MAIL, RED), (G_CAL, BLUE), (G_PAL, VIO), (G_IMG, PINK), (G_DOC, TEAL)]
add('connector', svg(hub(ai(320, 150, 40), SERV)))
add('conn-security', svg(shield(320, 155, 1.6, 'url(#gt)', lock(320, 145, 1.1, '#fff')) + ai(130, 150, 36) + arrow(180, 150, 240, 150, TEAL, 4, True)
    + f'<g filter="url(#sh)"><rect x="460" y="110" width="80" height="80" rx="20" fill="{WHITE}"/></g><g transform="translate(500 150)">{G_FOLDER("#1FA463")}</g>' + arrow(400, 150, 452, 150, TEAL, 4, True)))
add('try-drive', svg(f'<g filter="url(#sh)"><rect x="60" y="100" width="100" height="100" rx="24" fill="{WHITE}"/></g><g transform="translate(110 150) scale(1.6)">{G_FOLDER("#1FA463")}</g>'
    + doc(190, 80, 90, 120, WHITE, '#1FA463') + arrow(300, 150, 340, 150, BLUE) + ai(380, 150, 28) + arrow(416, 150, 450, 150, BLUE) + post(460, 40, 150)))
add('try-canva', svg(f'<g filter="url(#sh)"><rect x="60" y="100" width="100" height="100" rx="24" fill="{WHITE}"/></g><g transform="translate(110 150) scale(1.6)">{G_PAL(VIO)}</g>'
    + arrow(180, 150, 230, 150, BLUE) + card(250, 30, 190, 240, BLUE, 18) + f'<circle cx="345" cy="120" r="50" fill="{AMB}"/><circle cx="315" cy="100" r="24" fill="{PINK}"/>' + bars(275, 200, 140, 3, 16, '#9EB8FF')
    + f'<rect x="392" y="44" width="36" height="38" rx="8" fill="none" stroke="#fff" stroke-width="2.5" stroke-dasharray="5 4"/>'
    + arrow(460, 150, 500, 150, BLUE) + f'<rect x="520" y="110" width="76" height="80" rx="16" fill="{BLUE}" filter="url(#sh)"/>' + logo_img(534, 120, 48, 'white')))
add('first-prompt', svg(folder(50, 80, 170, 130) + arrow(240, 150, 290, 150, BLUE) + bubble(310, 50, 270, 80, WHITE, 'right') + bars(330, 72, 220, 2, 18)
    + ai(340, 210, 24) + bubble(380, 170, 200, 70, '#F1EDFF', 'left')
    + ''.join(f'<text x="{410+i*50}" y="218" font-family="Arial,sans-serif" font-weight="800" font-size="34" fill="{VIO}">?</text>' for i in range(3))))
add('variants-pick', svg(''.join(card(40 + i * 150, 70 + (0 if i == 1 else 20), 130, 170, WHITE, 14, True, BLUE if i == 1 else None) + bars(56 + i * 150, 96 + (0 if i == 1 else 20), 100, 6, 18) for i in range(4))
    + check(310, 70, 18)))

# ---------------------------------------------------------------- занятие 3
add('duo', svg(ai(160, 150, 56, 'gt') + ai(480, 150, 56, 'gb')
    + f'<path d="M230 120 C 290 70, 350 70, 410 120" fill="none" stroke="{NAVY}" stroke-width="5" stroke-dasharray="2 12" stroke-linecap="round"/>' + arrow(395, 108, 412, 122, NAVY)
    + f'<path d="M410 185 C 350 235, 290 235, 230 185" fill="none" stroke="{NAVY}" stroke-width="5" stroke-dasharray="2 12" stroke-linecap="round"/>' + arrow(246, 196, 228, 182, NAVY)
    + card(290, 50, 60, 44, WHITE, 10) + bars(300, 62, 40, 2, 12) + card(290, 206, 60, 44, WHITE, 10) + bars(300, 218, 40, 2, 12)))
add('duo-prompt', svg(ai(100, 150, 44, 'gt') + arrow(155, 150, 205, 150, BLUE) + card(220, 50, 200, 200, WHITE, 16)
    + ''.join(f'<rect x="238" y="{70+i*28}" width="12" height="12" rx="4" fill="{F6[i][0]}"/>' + bars(258, 72 + i * 28, 140, 1) for i in range(6))
    + arrow(436, 150, 486, 150, BLUE) + ai(540, 150, 44, 'gb')))
add('duo-editor', svg(ai(100, 150, 44, 'gb') + arrow(155, 150, 205, 150, BLUE) + card(220, 50, 200, 200, WHITE, 16) + bars(240, 74, 160, 8, 20)
    + ''.join(f'<rect x="234" y="{y}" width="172" height="22" rx="6" fill="none" stroke="{RED}" stroke-width="2.5"/>' for y in (88, 148, 208))
    + arrow(436, 150, 486, 150, BLUE) + ai(540, 150, 44, 'gt') + magnifier(540, 150, .7, '#fff')))
add('check-facts', svg(doc(90, 50, 160, 200, WHITE, BLUE, 8) + magnifier(250, 150, 1.4) + person(470, 150, 1.6) + check(510, 110, 18)))
add('questions', svg(ai(150, 150, 44) + bubble(220, 60, 340, 150, WHITE, 'left')
    + ''.join(f'<circle cx="262" cy="{100+i*36}" r="13" fill="{c}"/><text x="257" y="{106+i*36}" font-family="Arial,sans-serif" font-weight="800" font-size="17" fill="#fff">?</text>' + bars(286, 96 + i * 36, 240, 1) for i, c in enumerate([BLUE, VIO, TEAL]))))
add('one-to-many', svg(doc(60, 90, 100, 130, WHITE, BLUE, 5) + ''.join(arrow(175, 155, 250, 50 + i * 70, BLUE, 4) for i in range(4))
    + browser(270, 20, 150, 90, bars(284, 50, 120, 3, 14)) + post(440, 18, 76) + phone(530, 18, 70, 130, play(565, 83, 16))
    + card(270, 160, 150, 100, WHITE, 12) + f'<rect x="284" y="176" width="40" height="10" rx="5" fill="{TEAL}"/>' + bars(284, 196, 120, 3, 16)
    + card(440, 160, 160, 100, WHITE, 12) + f'<rect x="454" y="176" width="40" height="10" rx="5" fill="{BLUE}"/>' + bars(454, 196, 130, 3, 16)))
add('voice', svg(mic(150, 150, 1.4) + wave(250, 150, 14) + arrow(430, 150, 470, 150, BLUE) + doc(490, 70, 110, 150, WHITE, PINK, 6)))
add('critic', svg(doc(90, 50, 170, 200, WHITE, BLUE, 8) + magnifier(250, 140, 1.3, VIO) + person(470, 140, 1.6, PINK)
    + bubble(400, 210, 170, 50, '#F1EDFF', 'left') + bars(418, 228, 120, 1, 0, VIO)))
add('carousel', svg(''.join(f'<g opacity="{1 if i == 2 else .55}">' + card(70 + i * 104, 50 + abs(2 - i) * 18, 96 if i != 2 else 120, 190 - abs(2 - i) * 36, BLUE, 14) + '</g>' for i in [0, 4, 1, 3])
    + card(258, 40, 124, 200, BLUE, 16) + logo_img(344, 52, 28, 'white') + f'<circle cx="320" cy="130" r="38" fill="{AMB}"/><circle cx="300" cy="114" r="18" fill="{PINK}"/>' + bars(276, 192, 90, 2, 16, '#9EB8FF')
    + ''.join(circle(300 + i * 14, 268, 5, NAVY if i == 2 else LINE) for i in range(5))))
add('library', svg(''.join(f'<g filter="url(#sh)"><rect x="{120+i*66}" y="{60 + (i%3)*8}" width="54" height="{180 - (i%3)*8}" rx="8" fill="{c}"/></g>'
    f'<rect x="{132+i*66}" y="{90 + (i%3)*8}" width="30" height="8" rx="4" fill="#fff" opacity=".8"/>'
    for i, c in enumerate([BLUE, VIO, TEAL, PINK, AMB, NAVY])) + f'<rect x="100" y="240" width="440" height="12" rx="6" fill="#AEB8DE"/>' + zipbox(520, 120, .9)))
add('pyramid', svg(f'<path d="M160 50 H480 L400 130 H240z" fill="{BLUE}" filter="url(#sh)"/><path d="M240 140 H400 L360 190 H280z" fill="{VIO}"/>'
    f'<path d="M280 200 H360 L335 235 H305z" fill="{TEAL}"/><path d="M305 245 H335 L320 262z" fill="{AMB}"/>' + bars(220, 80, 200, 2, 18, '#C9D4FF')))
add('post-ig', svg(phone(250, 20, 150, 260, post(262, 44, 126, logo=True) + bars(268, 214, 110, 3, 14)) + spark(470, 90, 18, AMB) + spark(180, 200, 12, VIO)))
add('news-site', svg(browser(110, 30, 420, 240, f'<rect x="130" y="62" width="250" height="16" rx="8" fill="{NAVY}"/>' + img_icon(130, 90, 180, 110)
    + bars(326, 96, 180, 6, 18) + bars(130, 214, 380, 2, 18) + f'<rect x="460" y="56" width="50" height="22" rx="6" fill="{BLUE}"/>')))
add('three-platforms', svg(phone(60, 40, 140, 230, bubble(76, 80, 100, 60, '#DFF1FF', 'left') + bars(90, 98, 70, 2, 14))
    + phone(250, 30, 140, 240, post(262, 52, 116)) + phone(440, 40, 140, 230, card(456, 70, 108, 150, '#EEF2FF', 10, False) + bars(466, 84, 88, 7, 18))))
add('img-prompt', svg(ai(110, 150, 40) + arrow(160, 150, 210, 150, BLUE) + card(230, 60, 180, 180, WHITE, 16)
    + ''.join(f'<rect x="248" y="{82+i*30}" width="14" height="14" rx="4" fill="{c}"/>' + bars(270, 85 + i * 30, 120, 1) for i, c in enumerate([BLUE, TEAL, AMB, PINK, VIO]))
    + arrow(426, 150, 476, 150, BLUE) + card(490, 70, 120, 150, WHITE, 14) + img_icon(500, 80, 100, 130)))
add('img-logo', svg(card(80, 40, 180, 225, WHITE, 16) + img_icon(92, 52, 156, 200) + f'<rect x="200" y="58" width="40" height="40" rx="8" fill="none" stroke="{BLUE}" stroke-width="2.5" stroke-dasharray="5 4"/>'
    + f'<text x="290" y="168" font-family="Arial,sans-serif" font-weight="800" font-size="56" fill="{NAVY}">+</text>'
    + f'<rect x="350" y="100" width="90" height="96" rx="16" fill="{BLUE}" filter="url(#sh)"/>' + logo_img(368, 112, 54, 'white')
    + f'<text x="462" y="168" font-family="Arial,sans-serif" font-weight="800" font-size="56" fill="{NAVY}">=</text>' + post(510, 70, 110, logo=True)))
add('reels-ideas', svg(ai(110, 150, 40, 'gt') + ''.join(card(190 + (i % 5) * 84, 50 + (i // 5) * 110, 72, 96, WHITE, 12) + bulb(226 + (i % 5) * 84, 92 + (i // 5) * 110, .38) for i in range(10))))
add('reels-script', svg(phone(70, 30, 130, 240, img_icon(84, 46, 102, 206, PINK, VIO) + play(135, 150, 20)) + card(240, 50, 360, 200, WHITE, 16)
    + ''.join(f'<rect x="258" y="{70+i*44}" width="{[40,120,60,30][i]+40}" height="28" rx="8" fill="{c}" fill-opacity=".18"/><rect x="258" y="{70+i*44}" width="10" height="28" rx="4" fill="{c}"/>' + bars(400, 80 + i * 44, 180, 1)
              for i, c in enumerate([PINK, BLUE, VIO, TEAL]))))
add('brand-skill', svg(''.join(post(50 + i * 34, 60 + i * 8, 110) for i in range(3)) + arrow(250, 150, 300, 150, BLUE) + zipbox(320, 90, 1.1)
    + f'<rect x="360" y="106" width="34" height="36" rx="8" fill="{BLUE}"/>' + logo_img(364, 109, 26, 'white') + arrow(440, 150, 490, 150, BLUE) + ai(545, 150, 40)))
add('brand-test', svg(bubble(60, 90, 200, 70, WHITE, 'left') + bars(80, 112, 150, 2, 16) + arrow(280, 150, 330, 150, BLUE) + post(350, 30, 140, logo=True)
    + check(490, 40, 20) + spark(560, 140, 22, AMB) + spark(590, 200, 12, VIO)))

for k, v in ILL.items():
    (OUT / f'{k}.svg').write_text(v, encoding='utf-8')
print(len(ILL), 'illustrations ->', OUT)

# ---------------------------------------------------------------- тарифы (с текстом — отдельно RU и KZ)
# Цены: claude.com/pricing, ноябрь 2026, без налогов.
def plans_table(lang):
    T = {'ru': dict(m='/мес', y='17 $ при оплате за год', f=['Чат, файлы, скиллы', 'До 5 проектов', 'Коннекторы', 'Лимит обновляется каждые 5 ч'],
                    p=['В 5+ раз больше сообщений', 'Проекты без ограничений', 'Claude в Chrome', 'Больше моделей'],
                    mx=['В 5 раз больше сообщений, чем Pro', 'Приоритет в часы пик'], u=['В 10 раз больше Pro за неделю', 'Без 5-часового лимита'],
                    free='Бесплатно', rec='Хватит для курса', src='Источник: claude.com/pricing · цены без налогов · ноябрь 2026'),
         'kk': dict(m='/ай', y='жылдық төлемде 17 $', f=['Чат, файлдар, скиллдер', '5 жобаға дейін', 'Коннекторлар', 'Лимит әр 5 сағатта жаңарады'],
                    p=['5+ есе көп хабарлама', 'Жобалар шектеусіз', 'Chrome-дағы Claude', 'Көбірек модель'],
                    mx=['Pro-дан 5 есе көп', 'Қарбалас уақытта басымдық'], u=['Аптасына Pro-дан 10 есе көп', '5 сағаттық лимитсіз'],
                    free='Тегін', rec='Курсқа жеткілікті', src='Дереккөз: claude.com/pricing · салықсыз бағалар · 2026 ж. қараша')}[lang]
    F = 'font-family="Inter,Segoe UI,Arial,sans-serif"'
    def col(x, y, w, h, name, price, per, sub, items, fill, txt, accent, badge=None):
        o = card(x, y, w, h, fill, 18)
        o += f'<text x="{x+20}" y="{y+34}" {F} font-size="18" font-weight="800" fill="{txt}">{name}</text>'
        if badge:
            o += f'<rect x="{x+w-150}" y="{y+16}" width="134" height="24" rx="12" fill="{accent}"/><text x="{x+w-83}" y="{y+32.5}" text-anchor="middle" {F} font-size="11.5" font-weight="700" fill="#fff">{badge}</text>'
        o += f'<text x="{x+20}" y="{y+72}" {F} font-size="32" font-weight="800" fill="{txt}">{price}<tspan font-size="15" font-weight="600" dx="4">{per}</tspan></text>'
        if sub:
            o += f'<text x="{x+20}" y="{y+92}" {F} font-size="11.5" fill="{txt}" opacity=".8">{sub}</text>'
        for k, it in enumerate(items):
            yy = y + 116 + k * 21
            o += check(x + 28, yy - 4, 7.5, accent if fill == WHITE else '#fff', '#fff' if fill == WHITE else accent)
            o += f'<text x="{x+44}" y="{yy}" {F} font-size="12.5" fill="{txt}">{it}</text>'
        return o
    b = col(20, 20, 292, 196, 'Free', '0 $', '', T['free'], T['f'], WHITE, NAVY, TEAL, T['rec'])
    b += col(328, 20, 292, 196, 'Pro', '20 $', T['m'], T['y'], T['p'], 'url(#gb)', '#fff', AMB)
    b += col(20, 232, 292, 150, 'Max', '100 $', T['m'], '', T['mx'], WHITE, NAVY, VIO)
    b += col(328, 232, 292, 150, 'Ultra', '200 $', T['m'], '', T['u'], WHITE, NAVY, PINK)
    b += f'<text x="320" y="408" text-anchor="middle" {F} font-size="11.5" fill="#6B76A8">{T["src"]}</text>'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 424" width="640" height="424">{DEFS}'
            f'<rect width="640" height="424" rx="22" fill="{BG}"/>{b}</svg>')
for lang in ('ru', 'kk'):
    (OUT / f'plans-{lang}.svg').write_text(plans_table(lang), encoding='utf-8')
