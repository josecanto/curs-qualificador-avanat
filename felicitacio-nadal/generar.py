# Genera index.html (SVG estàtic + animació CSS). Ús: python3 generar.py index.html
import sys
OUT = sys.argv[1]
GROUND = 545
START_X = 1120
SPEED = 380        # unitats/s
STEP = 0.5         # durada d'un pas (s)
FIRST_ARRIVAL, GAP = 2.6, 1.0

SKIN = ['#f1c7a5', '#f3cdb0', '#efc2a0', '#e8b896', '#f2c9a8', '#f4cfb3', '#efc4a3', '#f2cbab']

# x final, escala, roba
P = [
 dict(x=165, s=1.00, hair='short', hc='#3a2a20', beard=True, glasses=True,
      top='#1f8a55', jacket='url(#plaid)', arm='url(#plaid)', legs='#a8977f', shoes='#2a2a2a'),
 dict(x=270, s=.88, hair='bun', hc='#6b4a32',
      top='#7a1f3a', arm='#7a1f3a', legs='#a9c3dc', wide=True, shoes='#e9e9e9'),
 dict(x=368, s=.935, hair='curly', hc='#7a4e2d',
      top='url(#stripes)', arm='url(#stripes)', legs='#26262a', shoes='#f2f2f2'),
 dict(x=452, s=.967, hair='short', hc='#2b2420',
      top='#1b1b1d', arm='#1b1b1d', legs='#23314a', shoes='#5b5f5c', hood=True),
 dict(x=530, s=.952, hair='long', hc='#5a3a28',
      top='#f3efe6', arm='#f3efe6', legs='#2f4a73', shoes='#b08a6a', boots=True),
 dict(x=610, s=.946, hair='mid', hc='#d8b56a', glasses=True,
      top='#1f2740', arm='#1f2740', legs='#1f2740', wide=True, shoes='#f2f2f2'),
 dict(x=710, s=1.00, hair='short', hc='#2a211c', glasses=True,
      top='url(#shirt)', arm='url(#shirt)', legs='#9a6a45', shoes='#1d1d1d', belt=True),
 dict(x=820, s=.97, hair='long', hc='#cdbf9f', glasses=True,
      top='#f7f7f7', arm='#f7f7f7', vest=True, legs='#6f93bd', wide=True, shoes='#7a1e2a'),
]

def hair_back(p):
    c = p['hc']
    if p['hair'] == 'long':
        return f'<path d="M-29,-312 Q-31,-250 -36,-238 L36,-238 Q31,-250 29,-312 Z" fill="{c}"/>'
    if p['hair'] == 'mid':
        return f'<path d="M-29,-312 Q-31,-268 -34,-258 L34,-258 Q31,-268 29,-312 Z" fill="{c}"/>'
    if p['hair'] == 'curly':
        cs = [(-30,-300,12),(-33,-280,12),(-34,-260,12),(30,-300,12),(33,-280,12),(34,-260,12),(-25,-245,10),(25,-245,10)]
        return ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' for x,y,r in cs)
    if p['hair'] == 'bun':
        return f'<circle cx="14" cy="-336" r="10" fill="{c}"/>'
    return ''

def hair_front(p):
    c = p['hc']
    cap = f'<path d="M-27,-303 Q-28,-334 0,-335 Q28,-334 27,-303 Q24,-320 6,-322 Q-14,-318 -27,-303 Z" fill="{c}"/>'
    if p['hair'] == 'curly':
        cs = [(-18,-328,10),(-4,-333,10),(10,-331,10),(22,-322,9),(-26,-316,8)]
        cap += ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' for x,y,r in cs)
    if p.get('beard'):
        cap += f'<path d="M-24,-304 Q-24,-278 0,-276 Q24,-278 24,-304 Q18,-290 0,-291 Q-18,-290 -24,-304 Z" fill="{c}"/>'
    return cap

def face(p):
    f = ('<circle cx="-9" cy="-307" r="2.6" fill="#2a1d17"/><circle cx="9" cy="-307" r="2.6" fill="#2a1d17"/>'
         '<circle cx="-15" cy="-297" r="4" fill="#e89a8c" opacity=".45"/><circle cx="15" cy="-297" r="4" fill="#e89a8c" opacity=".45"/>'
         '<path d="M-8,-294 Q0,-287 8,-294" fill="none" stroke="#7a3328" stroke-width="2.4" stroke-linecap="round"/>')
    if p.get('beard'):
        f = f.replace('#7a3328', '#f5e6dc')
    if p.get('glasses'):
        f += ('<g fill="none" stroke="#2b2b2b" stroke-width="2"><circle cx="-10" cy="-307" r="7"/>'
              '<circle cx="10" cy="-307" r="7"/><path d="M-3,-308 L3,-308"/></g>')
    return f

def leg(p, side):
    x = -17 if side < 0 else 17
    w = 30 if p.get('wide') else 25
    f = 3 if p.get('wide') else 0
    shoe = (f'<rect x="-13" y="92" width="26" height="58" rx="6" fill="{p["shoes"]}"/>' if p.get('boots')
            else f'<ellipse cx="{side*3}" cy="148" rx="17" ry="8" fill="{p["shoes"]}"/>')
    cls = 'l1' if side < 0 else 'l2'
    return (f'<g transform="translate({x},-150)"><g class="{cls}">'
            f'<path d="M{-w/2},0 L{-w/2 - f},144 L{w/2 + f},144 L{w/2},0 Z" fill="{p["legs"]}"/>'
            f'{shoe}</g></g>')

def arm(p, side, skin):
    cls = 'a1' if side < 0 else 'a2'
    return (f'<g transform="translate({side*44},-266) rotate({-side*7})"><g class="{cls}">'
            f'<rect x="-8" y="-4" width="16" height="108" rx="8" fill="{p["arm"]}"/>'
            f'<circle cx="0" cy="108" r="8.5" fill="{skin}"/></g></g>')

def person(i, p):
    skin = SKIN[i]
    dist = START_X - p['x']
    dur = dist / SPEED
    arrive = FIRST_ARRIVAL + i * GAP
    delay = arrive - dur
    steps = dur / STEP
    torso = 'M-36,-274 Q-46,-270 -46,-252 L-40,-146 L40,-146 L46,-252 Q46,-270 36,-274 Z'
    extra = ''
    if p.get('jacket'):
        extra += (f'<path d="M-36,-274 Q-46,-270 -46,-252 L-40,-146 L-16,-146 L-14,-274 Z" fill="{p["jacket"]}"/>'
                  f'<path d="M36,-274 Q46,-270 46,-252 L40,-146 L16,-146 L14,-274 Z" fill="{p["jacket"]}"/>')
    if p.get('hood'):
        extra += ('<path d="M-22,-274 Q0,-258 22,-274" fill="none" stroke="#333" stroke-width="6"/>'
                  '<text x="0" y="-232" text-anchor="middle" font-family="Georgia,serif" font-weight="700" font-size="11" fill="#fff">UTRECHT</text>'
                  '<text x="0" y="-219" text-anchor="middle" font-family="Georgia,serif" font-weight="700" font-size="9" fill="#fff">UNIVERSITY</text>'
                  '<circle cx="0" cy="-203" r="5" fill="#fff"/>'
                  '<rect x="-24" y="-186" width="48" height="26" rx="5" fill="#111"/>')
    if p.get('vest'):
        extra += ('<path d="M-36,-270 Q-44,-266 -44,-250 L-40,-176 L40,-176 L44,-250 Q44,-266 36,-270 L6,-212 L0,-206 L-6,-212 Z" fill="url(#knit)"/>'
                  '<path d="M-28,-268 L-2,-210 M28,-268 L2,-210" stroke="#c9343c" stroke-width="5"/>'
                  '<path d="M-40,-178 L40,-178" stroke="#c9343c" stroke-width="5"/>'
                  '<circle cx="-4" cy="-196" r="3" fill="#c9343c"/><circle cx="-4" cy="-186" r="3" fill="#c9343c"/>'
                  '<path d="M-10,-280 L10,-280 L10,-268 L-10,-268 Z" fill="#f7f7f7"/>')
    if p.get('belt'):
        extra += '<rect x="-40" y="-156" width="80" height="9" fill="#1c1c1c"/><rect x="-5" y="-157" width="10" height="11" fill="#9a9a9a"/>'
    return f'''
<g class="p" style="--x:{p["x"]}px;--dur:{dur:.2f}s;--d:{delay:.2f}s;--n:{steps:.2f}">
 <ellipse class="sh" cx="0" cy="0" rx="{38*p["s"]:.0f}" ry="7" fill="#000" opacity=".16"/>
 <g class="hop"><g transform="scale({p["s"]})"><g class="bob">
  {leg(p,-1)}{leg(p,1)}
  {hair_back(p)}
  {arm(p,-1,skin)}{arm(p,1,skin)}
  <path d="{torso}" fill="{p["top"]}"/>{extra}
  <rect x="-8" y="-286" width="16" height="16" fill="{skin}"/>
  <circle cx="0" cy="-305" r="25" fill="{skin}"/>
  {hair_front(p)}{face(p)}
 </g></g></g>
</g>'''

people = ''.join(person(i, p) for i, p in enumerate(P))
ALL = FIRST_ARRIVAL + 7 * GAP
HOP = ALL + 0.4
TXT = ALL + 1.0

# Neu: flocs amb posicions i retards fixos
import random
random.seed(7)
snow = ''.join(
    f'<circle class="f" cx="{random.uniform(0,1000):.0f}" cy="-10" r="{random.uniform(2,5):.1f}" '
    f'style="--fd:{random.uniform(5,10):.1f}s;--fdl:-{random.uniform(0,10):.1f}s;--fx:{random.uniform(-40,40):.0f}px"/>'
    for _ in range(46))

# Llums
bulbs = ''.join(
    f'<circle class="b" cx="{x}" cy="{22 + 10*((x//50)%2)}" r="6" fill="{c}" style="--bd:-{(k%4)*0.4:.1f}s"/>'
    for k, (x, c) in enumerate((x, ['#ffcf4a', '#e8364f', '#3fbf7f', '#59b7ff'][(x//50) % 4]) for x in range(25, 1000, 50)))

# Blocs de la paret
wall = ''
for r, y in enumerate(range(0, 330, 82)):
    off = 0 if r % 2 == 0 else 170
    wall += f'<line x1="0" y1="{y}" x2="1000" y2="{y}" />'
    for x in range(off, 1000, 340):
        wall += f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y+82}" />'

tiles = ''.join(f'<line x1="0" y1="{y}" x2="1000" y2="{y}"/>' for y in range(560, 620, 16)) + \
        ''.join(f'<line x1="{x}" y1="545" x2="{x - 30}" y2="620"/>' for x in range(0, 1060, 26))

html = f'''<!DOCTYPE html>
<html lang="ca">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Bon Nadal! Bones festes!</title>
<meta name="claude:search" content="Felicitació de Nadal animada feta amb HTML, SVG i CSS. Vuit personatges il·lustrats entren caminant un a un davant d'una paret fins a quedar junts en fila, fan un saltet i apareix el missatge Bon Nadal! Bones festes! mentre neva. Postal nadalenca, christmas card.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Pacifico&display=swap" rel="stylesheet">
<style>
:root{{color-scheme:light dark}}
html,body{{margin:0;background:#7d1d2c}}
body{{min-height:100vh;display:grid;place-items:center;padding:16px;box-sizing:border-box}}
body>div{{width:min(100%,1000px)}}
.card{{border-radius:14px;overflow:hidden;box-shadow:0 18px 50px rgba(0,0,0,.35)}}
svg{{display:block;width:100%;height:auto}}
.replay{{display:block;margin:14px auto 0;font:600 16px/1 system-ui,sans-serif;color:#fff;background:none;border:2px solid #fff;border-radius:999px;padding:12px 22px;cursor:pointer}}
.replay:focus-visible{{outline:3px solid #ffcf4a;outline-offset:3px}}

.p{{transform:translate(var(--x),{GROUND}px);animation:walk var(--dur) linear var(--d) both}}
@keyframes walk{{from{{transform:translate({START_X}px,{GROUND}px)}}to{{transform:translate(var(--x),{GROUND}px)}}}}
.p .bob{{animation:bob {STEP/2}s ease-in-out var(--d) calc(var(--n) * 2) alternate}}
@keyframes bob{{to{{transform:translateY(-5px)}}}}
.p .l1,.p .l2,.p .a1,.p .a2{{animation:step {STEP}s ease-in-out var(--d) var(--n)}}
.p .l2,.p .a2{{animation-name:step2}}
@keyframes step{{25%{{transform:scaleY(.8)}}50%{{transform:none}}}}
@keyframes step2{{75%{{transform:scaleY(.8)}}}}
.p .a1,.p .a2{{animation-name:swing}}
.p .a2{{animation-name:swing2}}
@keyframes swing{{25%{{transform:rotate(16deg)}}75%{{transform:rotate(-16deg)}}}}
@keyframes swing2{{25%{{transform:rotate(-16deg)}}75%{{transform:rotate(16deg)}}}}
.p .hop{{animation:hop .55s cubic-bezier(.3,0,.4,1) {HOP:.2f}s 2}}
.p:nth-of-type(even) .hop{{animation-delay:{HOP+0.12:.2f}s}}
@keyframes hop{{40%{{transform:translateY(-22px)}}}}

.msg{{animation:pop 1.1s cubic-bezier(.2,1.4,.4,1) {TXT:.2f}s both;transform-origin:500px 120px}}
.msg2{{animation-delay:{TXT+0.5:.2f}s}}
@keyframes pop{{from{{opacity:0;transform:scale(.4) translateY(30px)}}}}
.f{{fill:#fff;opacity:.85;animation:fall var(--fd) linear var(--fdl) infinite}}
@keyframes fall{{to{{transform:translate(var(--fx),640px)}}}}
.b{{animation:tw 1.6s ease-in-out var(--bd) infinite alternate}}
@keyframes tw{{to{{opacity:.35}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}.f{{display:none}}}}
</style>
</head>
<body>
<div>
<div class="card" id="card">
<svg viewBox="0 0 1000 620" role="img" aria-labelledby="t">
<title id="t">Vuit persones arriben caminant una a una, es queden juntes i apareix: Bon Nadal! Bones festes!</title>
<defs>
 <pattern id="plaid" width="16" height="16" patternUnits="userSpaceOnUse">
  <rect width="16" height="16" fill="#2c3a55"/><rect width="16" height="5" y="5" fill="#8a7a62" opacity=".8"/>
  <rect width="5" height="16" x="5" fill="#8a7a62" opacity=".6"/><rect width="16" height="1.5" y="12" fill="#d9d2c3" opacity=".7"/>
  <rect width="1.5" height="16" x="12" fill="#d9d2c3" opacity=".6"/>
 </pattern>
 <pattern id="stripes" width="20" height="26" patternUnits="userSpaceOnUse">
  <rect width="20" height="13" fill="#ec4d87"/><rect width="20" height="13" y="13" fill="#2f9a62"/>
 </pattern>
 <pattern id="shirt" width="6" height="10" patternUnits="userSpaceOnUse">
  <rect width="6" height="10" fill="#e4ecf6"/><rect width="2" height="10" fill="#7f9cc6"/>
 </pattern>
 <pattern id="knit" width="10" height="10" patternUnits="userSpaceOnUse">
  <rect width="10" height="10" fill="#a8c3dc"/><path d="M0,0 L5,6 L10,0" fill="none" stroke="#8eaecb" stroke-width="2"/>
 </pattern>
 <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f1dcc8"/><stop offset="1" stop-color="#e6cdb5"/></linearGradient>
</defs>

<rect width="1000" height="620" fill="url(#sky)"/>
<g stroke="#c9ad93" stroke-width="3" opacity=".7">{wall}</g>
<rect y="330" width="1000" height="215" fill="#dcc4a2"/>
<rect y="330" width="1000" height="10" fill="#cdb18d"/>
<g fill="#c3a57e" opacity=".35"><circle cx="90" cy="420" r="3"/><circle cx="300" cy="470" r="2"/><circle cx="640" cy="400" r="3"/><circle cx="880" cy="490" r="2"/><circle cx="470" cy="510" r="2"/></g>
<rect y="545" width="1000" height="75" fill="#d8ccb6"/>
<g stroke="#bfb29a" stroke-width="2">{tiles}</g>

<path d="M0,20 Q125,50 250,22 T500,22 T750,22 T1000,22" fill="none" stroke="#3b3b3b" stroke-width="2"/>
{bulbs}

{people}

<g class="msg" font-family="Pacifico, 'Brush Script MT', cursive" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-linejoin="round">
 <text x="500" y="128" font-size="84" fill="#b3122e" stroke-width="12">Bon Nadal!</text>
</g>
<g class="msg msg2" font-family="Pacifico, 'Brush Script MT', cursive" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-linejoin="round">
 <text x="500" y="196" font-size="50" fill="#1f6b45" stroke-width="10">Bones festes!</text>
</g>
<g>{snow}</g>
</svg>
</div>
<button class="replay" id="replay" type="button">Torna a veure-la</button>
</div>
<script>
{{const b=document.getElementById('replay');b.addEventListener('click',()=>{{const c=document.getElementById('card');const n=c.cloneNode(true);c.replaceWith(n)}})}}
</script>
</body>
</html>
'''
open(OUT, 'w').write(html)
print('ok', ALL, TXT)
