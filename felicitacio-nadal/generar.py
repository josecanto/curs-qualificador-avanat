# Genera index.html: felicitació animada (SVG estàtic + animació CSS).
# Ús: python3 generar.py index.html
import sys, random, math
OUT = sys.argv[1]
HEADS = ''

G = 548                      # línia de terra (peus)

SKIN = ['#eec3a1', '#f2cbb0', '#edc09d', '#e4b391', '#f0c6a6', '#f3ceb4', '#ecc1a0', '#f0c9aa']
SKIN_D = ['#cf9a78', '#d7a387', '#cf9876', '#c48c6a', '#d29d7d', '#d8a78c', '#cd9878', '#d3a083']

# Ordre a la foto (esquerra → dreta). side: per on entren. mode: personalitat en caminar.
P = [
 dict(x=162, s=1.00, side='L', mode='walk', hair='short', hc='#3a2a20', beard=True, glasses=True,
      top='#1f8a55', shirt='url(#plaid)', arm='url(#plaid)', legs='#a8977f', shoes='#262626', shoe='sneak'),
 dict(x=268, s=.885, side='L', mode='skip', hair='bun', hc='#6b4a32',
      top='#7a1f3a', arm='#7a1f3a', legs='#b3cbe2', wide=True, shoes='#ececec', shoe='sneak', neck='round'),
 dict(x=366, s=.935, side='L', mode='skip', hair='curly', hc='#7a4e2d',
      top='url(#stripes)', arm='url(#stripes)', legs='#26262a', shoes='#f4f4f4', shoe='sneak', neck='round'),
 dict(x=452, s=.965, side='L', mode='walk', hair='short', hc='#2b2420', wave=True,
      top='#1c1c1e', arm='#1c1c1e', legs='#26344d', shoes='#5d625e', shoe='sneak', hood=True),
 dict(x=532, s=.95, side='R', mode='run', hair='long', hc='#5a3a28',
      top='#f4f0e7', arm='#f4f0e7', legs='#2f4a73', shoes='#b58e6c', shoe='boot', collar=True),
 dict(x=612, s=.945, side='R', mode='walk', hair='mid', hc='#d6b066', glasses=True,
      top='#1f2740', arm='#1f2740', legs='#1f2740', wide=True, shoes='#f4f4f4', shoe='sneak', bow=True),
 dict(x=712, s=1.00, side='R', mode='moon', hair='short', hc='#2a211c', glasses=True,
      top='url(#shirt)', arm='url(#shirt)', legs='#9a6a45', shoes='#161616', shoe='dress', belt=True, collar=True),
 dict(x=822, s=.97, side='R', mode='trip', hair='long', hc='#cdbf9f', glasses=True,
      top='#f7f7f7', arm='#f7f7f7', vest=True, legs='#7296bf', wide=True, shoes='#7a1e2a', shoe='dress'),
]
ORDER = [3, 4, 2, 5, 1, 6, 0, 7]          # qui entra primer
SPEED = dict(walk=255, skip=255, run=560, moon=175, trip=255)
PERIOD = dict(walk=.9, skip=.9, run=.5, moon=1.1, trip=.9)
FIRST, GAP = 2.7, .95

def d(*a): return ' '.join(str(x) for x in a)

# ---------- FRONT (de cara) ----------
def f_hair_back(p):
    c = p['hc']; h = p['hair']
    if h == 'long':  return f'<path d="M-23,-312 C-29,-270 -31,-250 -33,-226 L33,-226 C31,-250 29,-270 23,-312Z" fill="{c}"/>'
    if h == 'mid':   return f'<path d="M-23,-312 C-28,-282 -30,-266 -33,-254 L33,-254 C30,-266 28,-282 23,-312Z" fill="{c}"/>'
    if h == 'curly':
        return ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' for x, y, r in
            [(-26,-304,11),(-30,-286,11),(-31,-266,11),(-27,-248,10),(26,-304,11),(30,-286,11),(31,-266,11),(27,-248,10),(0,-322,16)])
    return ''

def f_hair_front(p):
    c = p['hc']; h = p['hair']
    if h == 'short':
        s = f'<path d="M-22,-298 C-25,-327 -12,-337 2,-336 C17,-336 25,-326 22,-298 C21,-311 15,-318 7,-318 C-3,-323 -15,-317 -22,-298Z" fill="{c}"/>'
    elif h == 'bun':
        s = f'<path d="M-22,-302 C-24,-328 -10,-334 0,-334 C10,-334 24,-328 22,-302 C19,-317 10,-324 0,-324 C-10,-324 -19,-317 -22,-302Z" fill="{c}"/>'
    elif h == 'curly':
        s = ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' for x, y, r in
            [(-17,-326,10),(-4,-332,10),(9,-331,10),(20,-322,9),(-23,-314,8),(23,-310,7)])
    else:   # long / mid: ratlla
        s = (f'<path d="M-23,-296 C-25,-326 -10,-336 0,-334 C10,-336 25,-326 23,-296 C21,-313 10,-322 3,-327 C-6,-320 -19,-314 -23,-296Z" fill="{c}"/>'
             f'<path d="M-22,-300 C-26,-284 -25,-270 -28,-258 L-21,-262 C-20,-276 -20,-290 -19,-300Z" fill="{c}"/>'
             f'<path d="M22,-300 C26,-284 25,-270 28,-258 L21,-262 C20,-276 20,-290 19,-300Z" fill="{c}"/>')
    s += f'<ellipse cx="-6" cy="-326" rx="9" ry="3.5" fill="#fff" opacity=".13"/>'
    if p.get('beard'):
        s += (f'<path d="M-21,-306 C-21,-281 -12,-272 0,-271 C12,-272 21,-281 21,-306 C18,-294 13,-292 8,-295 '
              f'C4,-290 -4,-290 -8,-295 C-13,-292 -18,-294 -21,-306Z" fill="{c}"/>'
              f'<path d="M-9,-294 Q0,-299 9,-294 Q0,-296 -9,-294Z" fill="{c}"/>')
    return s

def f_face(i, p):
    hc, sk, skd = p['hc'], SKIN[i], SKIN_D[i]
    s = (f'<ellipse cx="-21" cy="-304" rx="4" ry="7" fill="{sk}"/><ellipse cx="21" cy="-304" rx="4" ry="7" fill="{sk}"/>'
         f'<rect x="-8" y="-286" width="16" height="18" fill="{skd}"/>'
         f'<ellipse cx="0" cy="-305" rx="21" ry="25" fill="{sk}"/>'
         f'<ellipse cx="0" cy="-305" rx="21" ry="25" fill="url(#faceSh)"/>'
         f'<ellipse cx="-8" cy="-307" rx="2.2" ry="2.8" fill="#2a1d17"/><ellipse cx="8" cy="-307" rx="2.2" ry="2.8" fill="#2a1d17"/>'
         f'<circle cx="-7.3" cy="-308" r=".8" fill="#fff"/><circle cx="8.7" cy="-308" r=".8" fill="#fff"/>'
         f'<path d="M-12,-314 Q-8,-316.5 -4,-314.5 M4,-314.5 Q8,-316.5 12,-314" stroke="{hc}" stroke-width="2" fill="none" stroke-linecap="round"/>'
         f'<path d="M-1,-306 Q-3.5,-299 -1,-297.5 Q1.5,-296.5 3,-298" stroke="{skd}" stroke-width="1.6" fill="none" stroke-linecap="round"/>'
         f'<ellipse cx="-13" cy="-298" rx="4.5" ry="2.6" fill="#e58c86" opacity=".3"/><ellipse cx="13" cy="-298" rx="4.5" ry="2.6" fill="#e58c86" opacity=".3"/>'
         f'<path d="M-8,-292 Q0,-283 8,-292 Q0,-289.5 -8,-292Z" fill="#8a2f2f"/><path d="M-6.5,-291.3 Q0,-289.4 6.5,-291.3 L6,-289.8 Q0,-288.2 -6,-289.8Z" fill="#fff"/>')
    if p.get('glasses'):
        s += ('<g fill="none" stroke="#262626" stroke-width="1.8"><rect x="-15.5" y="-313" width="12" height="10" rx="4"/>'
              '<rect x="3.5" y="-313" width="12" height="10" rx="4"/><path d="M-3.5,-309 Q0,-311 3.5,-309 M-15.5,-310 L-20,-311 M15.5,-310 L20,-311"/></g>')
    return s

def f_leg(p, sd):
    w = 15 if not p.get('wide') else 16
    fl = 4 if p.get('wide') else 0
    x = 16 * sd
    s = f'<path d="M{x-w},-152 L{x-w+2-fl},-12 L{x+w-2+fl},-12 L{x+w},-152Z" fill="{p["legs"]}"/>'
    s += f'<path d="M{x-w},-152 L{x-w+2-fl},-12 L{x+w-2+fl},-12 L{x+w},-152Z" fill="url(#sh)"/>'
    sh = p['shoes']
    if p['shoe'] == 'boot':
        s += f'<path d="M{x-12},-66 L{x+12},-66 L{x+12},-8 Q{x+13},2 {x+sd*4+14},2 L{x+sd*4-14},2 Q{x-13},2 {x-12},-8Z" fill="{sh}"/>'
        s += f'<path d="M{x-12},-66 L{x+12},-66 L{x+12},-8 L{x-12},-8Z" fill="url(#sh)"/>'
    else:
        s += f'<path d="M{x-12},-13 L{x+12},-13 Q{x+16+sd*2},-6 {x+15+sd*2},1 L{x-15+sd*2},1 Q{x-16+sd*2},-6 {x-12},-13Z" fill="{sh}"/>'
        if p['shoe'] == 'sneak':
            s += f'<rect x="{x-15+sd*2}" y="-2" width="30" height="3.5" rx="1.5" fill="#fff" opacity=".85"/>'
        else:
            s += f'<ellipse cx="{x+sd*2}" cy="-9" rx="6" ry="2" fill="#fff" opacity=".25"/>'
    return s

def f_arm(i, p, sd, wave=False):
    cls = ' class="wave"' if wave else ''
    return (f'<g transform="translate({43*sd},-262) rotate({-7*sd})"><g{cls}>'
            f'<path d="M-8,-3 Q0,-7 8,-3 L6.5,100 L-6.5,100Z" fill="{p["arm"]}"/>'
            f'<path d="M-8,-3 Q0,-7 8,-3 L6.5,100 L-6.5,100Z" fill="url(#sh)"/>'
            f'<ellipse cx="0" cy="108" rx="7" ry="10" fill="{SKIN[i]}"/></g></g>')

TORSO = 'M-26,-274 C-38,-273 -45,-268 -45,-252 L-40,-200 L-39,-148 L39,-148 L40,-200 L45,-252 C45,-268 38,-273 26,-274Z'

def f_torso(p):
    s = f'<path d="{TORSO}" fill="{p["top"]}"/>'
    if p.get('shirt'):   # camisa oberta de quadres
        s += (f'<path d="M-26,-274 C-38,-273 -45,-268 -45,-252 L-40,-200 L-39,-148 L-15,-148 L-12,-262 L-20,-274Z" fill="{p["shirt"]}"/>'
              f'<path d="M26,-274 C38,-273 45,-268 45,-252 L40,-200 L39,-148 L15,-148 L12,-262 L20,-274Z" fill="{p["shirt"]}"/>'
              '<path d="M-20,-274 L-8,-262 L-14,-250Z M20,-274 L8,-262 L14,-250Z" fill="#2c3a55"/>')
    if p.get('neck') == 'round':
        s += '<path d="M-13,-273 Q0,-262 13,-273" fill="none" stroke="#000" stroke-opacity=".18" stroke-width="4"/>'
    if p.get('hood'):
        s += ('<path d="M-24,-274 Q0,-254 24,-274" fill="none" stroke="#2c2c2e" stroke-width="7"/>'
              '<path d="M-6,-266 L-7,-236 M6,-266 L7,-236" stroke="#d8d8d8" stroke-width="1.6"/>'
              '<text x="0" y="-222" text-anchor="middle" font-family="Georgia,serif" font-weight="700" font-size="11" fill="#fff">UTRECHT</text>'
              '<text x="0" y="-210" text-anchor="middle" font-family="Georgia,serif" font-weight="700" font-size="8.5" fill="#fff">UNIVERSITY</text>'
              '<circle cx="0" cy="-197" r="4.5" fill="#fff"/>'
              '<path d="M-26,-182 L26,-182 L30,-158 L-30,-158Z" fill="#111"/>')
    if p.get('collar'):
        s += ('<path d="M-12,-275 L0,-258 L-3,-252 L-16,-266Z M12,-275 L0,-258 L3,-252 L16,-266Z" fill="#fff" opacity=".9"/>'
              '<path d="M0,-256 L0,-150" stroke="#000" stroke-opacity=".12" stroke-width="1.4"/>'
              '<circle cx="0" cy="-236" r="1.6" fill="#bbb"/><circle cx="0" cy="-214" r="1.6" fill="#bbb"/><circle cx="0" cy="-192" r="1.6" fill="#bbb"/>')
    if p.get('bow'):
        s += '<path d="M-14,-275 Q0,-262 14,-275" fill="none" stroke="#2b3550" stroke-width="5"/><path d="M-1,-266 L-6,-236 M1,-266 L5,-238" stroke="#2b3550" stroke-width="3.5" stroke-linecap="round"/>'
    if p.get('vest'):
        s += ('<path d="M-9,-282 L9,-282 L11,-268 L-11,-268Z" fill="#f7f7f7"/>'
              '<path d="M-26,-272 C-38,-271 -43,-266 -43,-250 L-40,-172 L40,-172 L43,-250 C43,-266 38,-271 26,-272 L5,-214 L0,-208 L-5,-214Z" fill="url(#knit)"/>'
              '<path d="M-24,-270 L-3,-212 M24,-270 L3,-212" stroke="#c9343c" stroke-width="5"/>'
              '<path d="M-21,-270 L-1,-215" stroke="#fff" stroke-width="1.5"/>'
              '<path d="M-40,-175 L40,-175" stroke="#c9343c" stroke-width="5"/>'
              '<circle cx="-3" cy="-198" r="2.6" fill="#c9343c"/><circle cx="-3" cy="-186" r="2.6" fill="#c9343c"/>')
    if p.get('belt'):
        s += '<rect x="-39" y="-158" width="78" height="9" fill="#1c1c1c"/><rect x="-5" y="-159" width="10" height="11" rx="1" fill="none" stroke="#a8a8a8" stroke-width="2"/>'
    s += f'<path d="{TORSO}" fill="url(#sh)"/>'
    return s

HAT = ('<g transform="translate(0,-22) scale(1.12) translate(0,40)"><g class="hat"><path d="M-25,-322 C-20,-352 6,-366 30,-350 C24,-346 20,-342 22,-330Z" fill="#d1232f"/>'
       '<path d="M-25,-322 C-20,-352 6,-366 30,-350" fill="none" stroke="#a5141f" stroke-width="2" opacity=".5"/>'
       '<circle cx="32" cy="-349" r="7" fill="#fff"/><rect x="-28" y="-332" width="56" height="13" rx="6.5" fill="#fff"/></g></g>')

def front(i, p):
    return (f'<g class="front">{f_hair_back(p)}{f_leg(p,-1)}{f_leg(p,1)}'
            f'{f_arm(i,p,-1, p.get("wave"))}{f_arm(i,p,1)}{f_torso(p)}'
            f'<rect x="-8" y="-292" width="16" height="24" fill="{SKIN_D[i]}"/><use href="#hd{i}"/>{HAT}</g>')

# ---------- SIDE (de perfil, mirant a l'esquerra) ----------
def s_leg(p, far):
    dark = ''
    w = 14 if not p.get('wide') else 15
    sh = p['shoes']
    if p['shoe'] == 'boot':
        foot = f'<path d="M-11,-62 L11,-62 L11,2 L-24,2 Q-26,-6 -14,-10Z" fill="{sh}" transform="translate(0,0)"/>'
        shinpants = ''
    else:
        foot = f'<path d="M-11,-8 L11,-8 L12,2 L-22,2 Q-25,-6 -14,-9Z" fill="{sh}"/>'
        if p['shoe'] == 'sneak':
            foot += '<rect x="-23" y="0" width="35" height="3" rx="1.5" fill="#fff" opacity=".85"/>'
    cls = 'far' if far else 'near'
    return (f'<g transform="translate(0,-152)" class="{cls}"><g class="th">'
            f'<path d="M-{w},-4 L{w},-4 L{w-1},78 L-{w-1},78Z" fill="{p["legs"]}"/>'
            f'<g transform="translate(0,76)"><g class="kn">'
            f'<path d="M-{w-1},-2 L{w-1},-2 L{w-3+(3 if p.get("wide") else 0)},66 L-{w-3+(3 if p.get("wide") else 0)},66Z" fill="{p["legs"]}"/>'
            f'<g transform="translate(0,68)"><g class="ft">{foot}</g></g>'
            f'</g></g>{dark}</g></g>')

def s_arm(i, p, far):
    dark = ''
    cls = 'far' if far else 'near'
    return (f'<g transform="translate(0,-264)" class="{cls}"><g class="ar">'
            f'<path d="M-8.5,-4 Q0,-9 8.5,-4 L6.5,100 L-6.5,100Z" fill="{p["arm"]}"/>'
            f'<ellipse cx="-1" cy="108" rx="6.5" ry="10" fill="{SKIN[i]}"/>{dark}</g></g>')

def s_head(i, p, flip=False):
    fl = ' transform="scale(-1,1)"' if flip else ''
    c = p['hc']
    back = ''
    if p['hair'] in ('long','mid','curly'):
        L = -232 if p['hair'] != 'mid' else -256
        back = f'<path d="M-4,-330 C22,-326 30,-300 28,-262 L26,{L} L4,{L+4} C10,-270 10,-300 -4,-306Z" fill="{c}"/>'
    return back + f'<rect x="-7" y="-292" width="15" height="24" fill="{SKIN_D[i]}"/><g{fl}><use href="#hd{i}"/></g>'

def s_head_old(i, p):
    c, sk, skd = p['hc'], SKIN[i], SKIN_D[i]
    h = p['hair']
    back = ''
    if h == 'long':  back = f'<path d="M4,-326 C24,-322 30,-300 28,-262 L26,-228 L8,-232 C12,-260 12,-290 4,-300Z" fill="{c}"/>'
    if h == 'mid':   back = f'<path d="M4,-326 C24,-322 30,-300 28,-272 L26,-254 L8,-258 C12,-275 12,-290 4,-300Z" fill="{c}"/>'
    if h == 'curly': back = ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' for x, y, r in
                                    [(14,-324,12),(22,-306,12),(24,-286,12),(22,-266,11),(16,-250,10),(-2,-330,12)])
    if h == 'bun':   back = f'<circle cx="21" cy="-325" r="9.5" fill="{c}"/>'
    s = back + (f'<rect x="-6" y="-286" width="14" height="18" fill="{skd}"/>'
         f'<circle cx="0" cy="-306" r="23" fill="{sk}"/>'
         f'<path d="M-21,-314 L-28,-300 L-21,-297Z" fill="{sk}"/>'
         f'<ellipse cx="3" cy="-304" rx="4.5" ry="7" fill="{skd}"/>'
         f'<ellipse cx="-13" cy="-309" rx="2" ry="2.7" fill="#2a1d17"/>'
         f'<path d="M-17,-316 Q-13,-318 -9,-316" stroke="{c}" stroke-width="2" fill="none" stroke-linecap="round"/>'
         f'<path d="M-21,-292 Q-16,-288 -12,-292" stroke="#8a2f2f" stroke-width="2" fill="none" stroke-linecap="round"/>'
         f'<ellipse cx="-12" cy="-298" rx="4" ry="2.4" fill="#e58c86" opacity=".3"/>')
    cap = (f'<path d="M-22,-312 C-18,-334 8,-338 20,-326 C26,-318 26,-304 22,-292 L16,-290 C14,-300 10,-308 4,-312 '
           f'C-4,-316 -14,-318 -22,-312Z" fill="{c}"/>')
    if h == 'curly':
        cap += ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' for x, y, r in [(-15,-326,9),(-3,-331,10),(10,-328,10)])
    if h in ('long', 'mid'):
        cap = (f'<path d="M-23,-306 C-22,-334 8,-338 20,-326 C26,-318 26,-304 24,-292 L10,-292 C10,-302 8,-312 2,-316 '
               f'C-8,-318 -16,-316 -23,-306Z" fill="{c}"/>')
    s += cap
    if p.get('beard'):
        s += f'<path d="M-24,-298 Q-22,-282 -10,-276 Q4,-274 12,-290 L10,-302 Q4,-292 -6,-294 Q-12,-292 -14,-296 Q-18,-292 -24,-298Z" fill="{c}"/>'
    if p.get('glasses'):
        s += '<g fill="none" stroke="#262626" stroke-width="1.8"><rect x="-20" y="-314" width="10" height="9.5" rx="3.5"/><path d="M-10,-310 L4,-308"/></g>'
    return s

def s_torso(p):
    t = 'M-14,-276 C-26,-270 -27,-246 -24,-220 L-21,-148 L22,-148 L22,-230 C23,-262 20,-276 8,-277Z'
    s = f'<path d="{t}" fill="{p["top"]}"/>'
    if p.get('shirt'): s += '<path d="M-14,-276 C-26,-270 -27,-246 -24,-220 L-21,-148 L-12,-148 L-14,-270Z" fill="#1f8a55"/>'
    if p.get('hood'):  s += '<path d="M2,-280 Q20,-282 18,-262 L8,-262Z" fill="#2c2c2e"/>'
    if p.get('vest'):  s += ('<path d="M-12,-268 C-24,-262 -25,-246 -23,-220 L-21,-172 L22,-172 L22,-230 C23,-258 18,-270 8,-272Z" fill="url(#knit)"/>'
                             '<path d="M-12,-268 L-22,-200 M-21,-174 L22,-174" stroke="#c9343c" stroke-width="5"/>')
    if p.get('belt'):  s += '<rect x="-21" y="-158" width="43" height="9" fill="#1c1c1c"/>'
    if p.get('bow'):   s += '<path d="M-14,-272 L-18,-240" stroke="#2b3550" stroke-width="3.5" stroke-linecap="round"/>'
    s += f'<path d="{t}" fill="url(#sh)"/>'
    return s

def side(i, p):
    face_right = (p['side'] == 'L') != (p['mode'] == 'moon')
    inner = (f'<g class="bob">{s_arm(i,p,True)}{s_leg(p,True)}{s_leg(p,False)}'
             f'{s_torso(p)}{s_head(i,p,face_right)}{s_arm(i,p,False)}</g>')
    if face_right:
        inner = f'<g transform="scale(-1,1)">{inner}</g>'
    return f'<g class="sidev">{inner}</g>'


# ================= ESTIL CARTOON (cara groga, ulls grans, traç gruixut) =================
YEL, MUZ, INK = '#ffd521', '#d9b35c', '#2a1d16'
SKIN = [YEL]*8; SKIN_D = [YEL]*8
LOOK = [dict(h='side', beard=True), dict(h='bun', lash=True), dict(h='curly', lash=True),
        dict(h='short', muzzle=True), dict(h='long', lash=True), dict(h='mid', lash=True),
        dict(h='neat', muzzle=True), dict(h='long', lash=True)]

def scallop(cx, cy, rx, ry, a0, a1, n, closed=True):
    pts = [(cx + rx*math.cos(math.radians(a0 + (a1-a0)*k/n)), cy + ry*math.sin(math.radians(a0 + (a1-a0)*k/n))) for k in range(n+1)]
    dpath = f'M{pts[0][0]:.1f},{pts[0][1]:.1f}'
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        r = math.hypot(x1-x0, y1-y0) * .62
        dpath += f' A{r:.1f},{r:.1f} 0 0 1 {x1:.1f},{y1:.1f}'
    return dpath + ('Z' if closed else '')

def P_(d, c, extra=''): return f'<path d="{d}" fill="{c}"{extra}/>'

HEAD_F = 'M-20,-280 C-23,-296 -23,-322 -19,-331 C-12,-339 12,-339 19,-331 C23,-322 23,-296 20,-280 C13,-273 -13,-273 -20,-280Z'
LONG_B = 'M-23,-318 C-30,-286 -30,-256 -35,-230 C-20,-225 20,-225 35,-230 C30,-256 30,-286 23,-318Z'
MID_B  = 'M-23,-318 C-29,-292 -30,-270 -34,-254 C-20,-249 20,-249 34,-254 C30,-270 29,-292 23,-318Z'

def cf_back(i, p):
    L, c = LOOK[i], p['hc']; h = L['h']
    s = ''
    if h == 'long':  s += P_(LONG_B, c)
    if h == 'mid':   s += P_(MID_B, c)
    if h == 'bun':   s += f'<circle cx="0" cy="-344" r="10" fill="{c}"/>'
    if h == 'curly': s += P_(scallop(0, -292, 40, 50, 0, 360, 18), c)
    return s

def cf_head(i, p):
    L, c = LOOK[i], p['hc']; h = L['h']
    s = ''
    s += f'<rect x="-8" y="-286" width="16" height="18" fill="{YEL}"/>'
    s += f'<ellipse cx="-21" cy="-303" rx="4.5" ry="6.5" fill="{YEL}"/><ellipse cx="21" cy="-303" rx="4.5" ry="6.5" fill="{YEL}"/>'
    s += P_(HEAD_F, YEL)
    if L.get('muzzle'):
        s += P_('M-17,-300 C-22,-283 -12,-274 0,-274 C12,-274 22,-283 17,-300 C10,-295 -10,-295 -17,-300Z', MUZ, ' class="ns"')
    if L.get('beard'):
        s += P_('M-21,-306 C-22,-284 -12,-270 0,-269 C12,-270 22,-284 21,-306 C17,-296 12,-292 7,-295 C3,-291 -3,-291 -7,-295 C-12,-292 -17,-296 -21,-306Z', c)
    # boca, nas, ulls
    s += P_('M-10,-291 Q0,-279 10,-291 Q0,-287 -10,-291Z', '#7b2020')
    s += P_('M-6.5,-289.6 Q0,-287.6 6.5,-289.6 L6,-288 Q0,-286.6 -6,-288Z', '#fff', ' class="ns"')
    s += f'<circle cx="-8.5" cy="-311" r="8" fill="#fff"/><circle cx="8.5" cy="-311" r="8" fill="#fff"/>'
    s += f'<circle cx="-7" cy="-310" r="2" fill="{INK}" class="ns"/><circle cx="7" cy="-310" r="2" fill="{INK}" class="ns"/>'
    s += P_('M-3.5,-306 C-5,-297 5,-297 3.5,-306', YEL)
    if L.get('lash'):
        s += f'<path d="M-15,-317 L-19,-320 M-13,-319 L-16,-323 M15,-317 L19,-320 M13,-319 L16,-323" stroke="{INK}" stroke-width="2" stroke-linecap="round"/>'
    if p.get('glasses'):
        s += (f'<g stroke="#111" stroke-width="4.2"><rect x="-21" y="-319" width="20" height="15" rx="3.5" fill="#9fc7e8" fill-opacity=".35"/>'
              f'<rect x="1" y="-319" width="20" height="15" rx="3.5" fill="#9fc7e8" fill-opacity=".35"/><path d="M-1,-314 L1,-314 M-21,-314 L-25,-312 M21,-314 L25,-312" fill="none"/></g>')
    # cabell davant
    if h == 'side':  s += P_('M-21,-310 C-23,-332 -12,-342 4,-341 C17,-340 24,-331 21,-310 C19,-322 13,-326 6,-326 C-4,-330 -15,-324 -21,-310Z', c)
    if h == 'neat':  s += P_('M-21,-310 C-23,-336 -8,-347 8,-344 C19,-342 24,-332 21,-310 C18,-325 12,-329 4,-328 C-6,-332 -16,-325 -21,-310Z', c)
    if h == 'short': s += P_('M-21,-310 L-22,-330 L-16,-338 L-10,-334 L-4,-342 L3,-336 L10,-342 L14,-335 L21,-333 L21,-310 C16,-324 -16,-324 -21,-310Z', c)
    if h == 'bun':   s += P_('M-21,-310 C-22,-334 -8,-340 0,-340 C8,-340 22,-334 21,-310 C18,-326 8,-330 0,-330 C-8,-330 -18,-326 -21,-310Z', c)
    if h == 'curly': s += P_(scallop(0, -326, 25, 13, 180, 360, 7, False) + ' C14,-322 -14,-322 -25,-326Z', c)
    if h == 'long':  s += P_('M-22,-304 C-24,-332 -10,-342 0,-338 C10,-342 24,-332 22,-304 C20,-322 10,-330 2,-332 C-6,-330 -18,-322 -22,-304Z', c)
    if h == 'mid':   s += P_('M-22,-304 C-24,-334 -4,-344 10,-338 C20,-334 24,-322 22,-304 C16,-320 6,-326 -6,-326 C-14,-324 -20,-316 -22,-304Z', c)
    return s

HEAD_S = 'M-18,-282 C-22,-296 -22,-326 -14,-334 C-4,-340 14,-338 19,-328 C23,-318 22,-292 16,-280 C6,-274 -10,-276 -18,-282Z'

def cs_head(i, p):
    L, c = LOOK[i], p['hc']; h = L['h']
    s = ''
    if h in ('long', 'mid'):
        end = -232 if h == 'long' else -256
        s += P_(f'M-4,-336 C14,-342 26,-326 27,-306 C29,-286 29,-262 28,{end} L6,{end-4} C10,-262 10,-292 6,-304Z', c)
    if h == 'bun':   s += f'<circle cx="16" cy="-334" r="9.5" fill="{c}"/>'
    if h == 'curly': s += P_(scallop(8, -296, 26, 44, 0, 360, 15), c)
    s += f'<rect x="-6" y="-286" width="14" height="18" fill="{YEL}"/>'
    s += P_(HEAD_S, YEL)
    if L.get('muzzle'): s += P_('M-20,-300 C-27,-292 -24,-278 -10,-276 C2,-276 8,-284 8,-292 C0,-290 -10,-292 -20,-300Z', MUZ, ' class="ns"')
    else:               s += P_('M-19,-300 C-26,-294 -24,-280 -12,-277', YEL)
    if L.get('beard'):  s += P_('M-23,-298 C-24,-282 -14,-272 -2,-272 C10,-272 16,-282 17,-296 L10,-300 C6,-290 -4,-288 -12,-292 L-18,-297Z', c)
    s += f'<ellipse cx="6" cy="-305" rx="4.5" ry="6.5" fill="{YEL}"/><path d="M7,-308 C4,-306 4,-303 7,-301" fill="none" stroke="{INK}" stroke-width="1.6"/>'
    s += f'<path d="M-22,-289 Q-17,-284 -11,-288" fill="none" stroke="{INK}" stroke-width="2.2" stroke-linecap="round"/>'
    s += P_('M-20,-306 C-28,-306 -33,-303 -31,-298.5 C-29,-296 -22,-297 -19,-299Z', YEL)
    s += f'<circle cx="-17" cy="-314" r="8" fill="#fff"/><circle cx="-21" cy="-313" r="2" fill="{INK}" class="ns"/>'
    if L.get('lash'): s += f'<path d="M-21,-321 L-24,-325 M-17,-322 L-18,-326" stroke="{INK}" stroke-width="2" stroke-linecap="round"/>'
    if p.get('glasses'):
        s += f'<g stroke="#111" stroke-width="4.2"><rect x="-29" y="-321" width="20" height="15" rx="3.5" fill="#9fc7e8" fill-opacity=".35"/><path d="M-9,-315 L6,-311"/></g>'
    if h in ('side', 'neat', 'bun'):
        s += P_('M-18,-326 C-14,-343 10,-345 19,-330 C23,-320 22,-306 19,-296 L12,-300 C12,-314 0,-324 -18,-326Z', c)
    if h == 'short':
        s += P_('M-16,-330 L-12,-340 L-4,-336 L2,-344 L8,-337 L16,-340 L18,-330 C23,-320 22,-306 19,-296 L12,-298 C12,-310 4,-322 -16,-330Z', c)
    if h in ('long', 'mid'):
        s += P_('M-20,-322 C-14,-342 12,-344 20,-328 L12,-306 C10,-318 0,-326 -20,-322Z', c)
    if h == 'curly':
        s += P_(scallop(-4, -328, 20, 10, 180, 360, 6, False) + ' C6,-322 -10,-322 -24,-328Z', c)
    return s

def front(i, p):
    return (f'<g class="front">{cf_back(i,p)}{f_leg(p,-1)}{f_leg(p,1)}'
            f'{f_arm(i,p,-1, p.get("wave"))}{f_arm(i,p,1)}{f_torso(p)}{cf_head(i,p)}{HAT}</g>')

def side(i, p):
    face_right = (p['side'] == 'L') != (p['mode'] == 'moon')
    inner = (f'<g class="bob">{s_arm(i,p,True)}{s_leg(p,True)}{s_leg(p,False)}'
             f'{s_torso(p)}{cs_head(i,p)}{s_arm(i,p,False)}</g>')
    if face_right:
        inner = f'<g transform="scale(-1,1)">{inner}</g>'
    return f'<g class="sidev">{inner}</g>'

# ---------- PERSONA ----------
def person(i, p, k):
    sx = -130 if p['side'] == 'L' else 1130
    mode = p['mode']
    dur = abs(p['x'] - sx) / SPEED[mode]
    arr = FIRST + k * GAP
    dl = arr - dur
    T = PERIOD[mode]
    st = (f'--x:{p["x"]}px;--sx:{sx}px;--dur:{dur:.2f}s;--d:{dl:.2f}s;--a:{arr:.2f}s;'
          f'--T:{T}s;--T2:{T/2}s;--h:{-T/2:.2f}s;--hd:{FIRST + 7*GAP + .45 + k*.09:.2f}s')
    return (f'<g class="p {mode}" style="{st}">'
            f'<ellipse class="ns" cx="0" cy="0" rx="{40*p["s"]:.0f}" ry="7" fill="#3a2510" opacity=".22"/>'
            f'<g transform="scale({p["s"]})"><g class="trip">{side(i,p)}</g>'
            f'<g class="hop">{front(i,p)}</g></g></g>')

people = ''.join(person(i, P[i], k) for k, i in enumerate(ORDER))
ALL = FIRST + 7 * GAP
HOP, FLASH, TXT = ALL + 1.4, ALL + 2.1, ALL + 2.3

random.seed(7)
snow = ''.join(
    f'<circle class="f" cx="{random.uniform(0,1000):.0f}" cy="-10" r="{random.uniform(2,5):.1f}" '
    f'style="--fd:{random.uniform(6,11):.1f}s;--fdl:-{random.uniform(0,11):.1f}s;--fx:{random.uniform(-50,50):.0f}px"/>'
    for _ in range(50))
cols = ['#ffcf4a', '#e8364f', '#3fbf7f', '#59b7ff']
bulbs = ''.join(f'<circle class="b" cx="{x}" cy="{24 + 9*((x//50)%2)}" r="6" fill="{cols[(x//50)%4]}" style="--bd:-{((x//50)%4)*.4:.1f}s"/>'
                for x in range(25, 1000, 50))
wall = ''
for r, y in enumerate(range(0, 330, 82)):
    wall += f'<line x1="0" y1="{y}" x2="1000" y2="{y}"/>'
    for x in range(0 if r % 2 == 0 else 170, 1000, 340):
        wall += f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y+82}"/>'
tiles = ''.join(f'<line x1="0" y1="{y}" x2="1000" y2="{y}"/>' for y in range(562, 620, 16)) + \
        ''.join(f'<line x1="{x}" y1="548" x2="{x-30}" y2="620"/>' for x in range(0, 1060, 26))

CSS = '''
:root{color-scheme:light dark}
html,body{margin:0;background:#7d1d2c}
body{min-height:100vh;display:grid;place-items:center;padding:16px;box-sizing:border-box}
body>div{width:min(100%,1000px)}
.card{border-radius:14px;overflow:hidden;box-shadow:0 18px 50px rgba(0,0,0,.35)}
svg{display:block;width:100%;height:auto}
.replay{display:block;margin:14px auto 0;font:600 16px/1 system-ui,sans-serif;color:#fff;background:none;border:2px solid #fff;border-radius:999px;padding:12px 22px;cursor:pointer}
.replay:focus-visible{outline:3px solid #ffcf4a;outline-offset:3px}

/* desplaçament */
.p{transform:translate(var(--x),GGpx);animation:move var(--dur) linear var(--d) both}
.run{animation-timing-function:cubic-bezier(.3,.2,.5,1)}
@keyframes move{from{transform:translate(var(--sx),GGpx)}}

/* perfil mentre camina -> gir -> de cara */
.sidev{transform:scaleX(0);animation:out .16s ease-in var(--a) backwards}
@keyframes out{from{transform:none}}
.front{animation:in .2s ease-out calc(var(--a) + .16s) backwards}
@keyframes in{from{transform:scaleX(0)}}

/* cicle de caminar */
.bob{animation:bob var(--T2) ease-in-out var(--d) infinite}
@keyframes bob{0%,100%{transform:translateY(10px)}50%{transform:translateY(0)}}
.th,.kn,.ft{animation:th var(--T) linear var(--d) infinite}
.far{filter:brightness(.78)}
.p :is(path,rect,ellipse,circle):not([stroke]):not(.ns){stroke:#2a1d16;stroke-width:2.6;stroke-linejoin:round}
.boil{animation:boil .36s steps(1) infinite}
@keyframes boil{0%{filter:url(#r1)}33%{filter:url(#r2)}66%{filter:url(#r3)}}
.kn{animation-name:kn}.ft{animation-name:ft}
.far .th,.far .kn,.far .ft{animation-delay:calc(var(--d) + var(--h))}
@keyframes th{0%,100%{transform:rotate(24deg)}15%{transform:rotate(16deg)}35%{transform:rotate(-6deg)}50%{transform:rotate(-22deg)}65%{transform:rotate(-10deg)}82%{transform:rotate(18deg)}}
@keyframes kn{0%,100%{transform:rotate(0)}15%{transform:rotate(-14deg)}35%{transform:rotate(-4deg)}50%{transform:rotate(-12deg)}65%{transform:rotate(-60deg)}82%{transform:rotate(-22deg)}}
@keyframes ft{0%,100%{transform:rotate(-16deg)}15%{transform:rotate(-2deg)}35%{transform:rotate(10deg)}50%{transform:rotate(26deg)}65%{transform:rotate(36deg)}82%{transform:rotate(0)}}
.ar{animation:ar var(--T) ease-in-out var(--d) infinite}
.far .ar{animation-name:ar2}
@keyframes ar{0%,100%{transform:rotate(-24deg)}50%{transform:rotate(24deg)}}
@keyframes ar2{0%,100%{transform:rotate(24deg)}50%{transform:rotate(-24deg)}}

/* personalitats */
.skip .bob{animation-name:skip}
@keyframes skip{0%,100%{transform:translateY(10px)}50%{transform:translateY(-16px)}}
.run .trip{transform:rotate(-9deg);animation:brake .5s ease-out calc(var(--a) - .45s) both}
@keyframes brake{from{transform:rotate(-9deg)}55%{transform:rotate(12deg)}to{transform:rotate(0)}}
.run .ar{animation-name:runar}.run .far .ar{animation-name:runar2}
@keyframes runar{0%,100%{transform:rotate(-50deg)}50%{transform:rotate(45deg)}}
@keyframes runar2{0%,100%{transform:rotate(45deg)}50%{transform:rotate(-50deg)}}
.moon .th,.moon .kn,.moon .ft{animation-direction:reverse}
.moon .ar{animation:none;transform:rotate(-8deg)}
.moon .trip{transform:rotate(4deg)}
.trip.trip{}
.p.trip .trip{animation:stumble 1s ease-in-out calc(var(--a) - 1.2s) both}
@keyframes stumble{0%{transform:none}25%{transform:rotate(-26deg) translateY(6px)}45%{transform:rotate(10deg)}62%{transform:rotate(-6deg)}80%,100%{transform:none}}
.wave{animation:wave .5s ease-in-out calc(var(--a) + .5s) 4 alternate}
@keyframes wave{0%{transform:rotate(130deg)}100%{transform:rotate(165deg)}}

/* final: barrets, salt, flaix, text */
.hat{animation:hat .7s cubic-bezier(.35,1.6,.6,1) var(--hd) backwards}
@keyframes hat{from{transform:translateY(-420px) rotate(-30deg);opacity:1}}
.hop{animation:hop .5s cubic-bezier(.3,0,.4,1) HOPs 2}
.p:nth-of-type(even) .hop{animation-delay:HOP2s}
@keyframes hop{45%{transform:translateY(-24px)}}
.flash{opacity:0;animation:flash .7s ease-out FLASHs backwards}
@keyframes flash{0%{opacity:0}8%{opacity:.95}100%{opacity:0}}
.msg{animation:pop 1.1s cubic-bezier(.2,1.4,.4,1) TXTs both;transform-origin:500px 110px}
.msg2{animation-delay:TXT2s}
@keyframes pop{from{opacity:0;transform:scale(.4) translateY(30px)}}
.f{fill:#fff;opacity:.85;animation:fall var(--fd) linear var(--fdl) infinite}
@keyframes fall{to{transform:translate(var(--fx),640px)}}
.b{animation:tw 1.6s ease-in-out var(--bd) infinite alternate}
@keyframes tw{to{opacity:.35}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}.boil{filter:url(#r1)}.f{display:none}}
'''
CSS = (CSS.replace('GG', str(G)).replace('HOP2', f'{HOP+.12:.2f}').replace('HOP', f'{HOP:.2f}')
          .replace('FLASH', f'{FLASH:.2f}').replace('TXT2', f'{TXT+.5:.2f}').replace('TXT', f'{TXT:.2f}'))

html = f'''<!DOCTYPE html>
<html lang="ca">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Bon Nadal! Bones festes!</title>
<meta name="claude:search" content="Felicitació de Nadal animada feta amb HTML, SVG i CSS. Vuit personatges il·lustrats entren caminant de perfil pels dos costats, cadascun amb la seva gràcia (un corre i frena, una salta, un fa el moonwalk, una ensopega), es giren cap a la càmera, els cauen barrets de Pare Noel, salten, hi ha un flaix de foto i apareix Bon Nadal! Bones festes! mentre neva. Postal nadalenca, christmas card.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Luckiest+Guy&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head>
<body>
<div>
<div class="card" id="card">
<svg viewBox="0 0 1000 620" role="img" aria-labelledby="t">
<title id="t">Vuit persones arriben caminant, es giren cap a la càmera, es posen barrets de Pare Noel i apareix: Bon Nadal! Bones festes!</title>
<defs>
 {HEADS}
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

 <filter id="r1" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="2" seed="1"/><feDisplacementMap in="SourceGraphic" scale="3.2"/></filter>
 <filter id="r2" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="2" seed="7"/><feDisplacementMap in="SourceGraphic" scale="3.2"/></filter>
 <filter id="r3" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="2" seed="13"/><feDisplacementMap in="SourceGraphic" scale="3.2"/></filter>
 <filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="3"/><feColorMatrix values="0 0 0 0 .35  0 0 0 0 .25  0 0 0 0 .15  0 0 0 .55 0"/></filter>
 <filter id="paper" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".012 .03" numOctaves="3" seed="5"/><feColorMatrix values="0 0 0 0 .5  0 0 0 0 .35  0 0 0 0 .2  0 0 0 .35 0"/></filter>
 <linearGradient id="sh" x1="0" x2="1">
  <stop offset="0" stop-color="#000" stop-opacity=".22"/><stop offset=".3" stop-color="#000" stop-opacity="0"/>
  <stop offset=".62" stop-color="#fff" stop-opacity=".06"/><stop offset="1" stop-color="#000" stop-opacity=".26"/>
 </linearGradient>
 <radialGradient id="faceSh" cx=".42" cy=".38" r=".7">
  <stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#7a3d20" stop-opacity=".22"/>
 </radialGradient>
 <linearGradient id="wallG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f2dfcc"/><stop offset="1" stop-color="#e6cdb5"/></linearGradient>
 <radialGradient id="vig" cx=".5" cy=".55" r=".75"><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#3a1a0a" stop-opacity=".28"/></radialGradient>
</defs>

<rect width="1000" height="620" fill="url(#wallG)"/>
<g stroke="#a98b6e" stroke-width="3" stroke-linecap="round" filter="url(#r2)">{wall}</g>
<rect y="330" width="1000" height="218" fill="#dcc4a2"/>
<rect y="330" width="1000" height="10" fill="#cdb18d"/><path d="M0,330 H1000 M0,340 H1000 M0,548 H1000" stroke="#2a1d16" stroke-width="3" filter="url(#r1)"/>
<g fill="#b89a72" opacity=".35"><circle cx="90" cy="420" r="3"/><circle cx="300" cy="470" r="2"/><circle cx="640" cy="400" r="3"/><circle cx="880" cy="490" r="2"/><circle cx="470" cy="510" r="2"/><circle cx="760" cy="440" r="2.5"/></g>
<rect y="548" width="1000" height="72" fill="#d8ccb6"/>
<g stroke="#a99c84" stroke-width="2.2" filter="url(#r3)">{tiles}</g>
<path d="M0,22 Q125,52 250,24 T500,24 T750,24 T1000,24" fill="none" stroke="#3b3b3b" stroke-width="2"/>
{bulbs}

<g class="boil"><g transform="translate(50,55) scale(.9)">{people}</g></g>

<rect width="1000" height="620" filter="url(#paper)" opacity=".5"/><rect width="1000" height="620" filter="url(#grain)" opacity=".28"/>
<g class="msg" font-family="'Luckiest Guy', Impact, sans-serif" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-linejoin="round">
 <text x="500" y="106" font-size="80" fill="#ffd521" stroke="#2a1d16" stroke-width="14">Bon Nadal!</text>
</g>
<g class="msg msg2 boil2" font-family="'Luckiest Guy', Impact, sans-serif" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-linejoin="round">
 <text x="500" y="164" font-size="46" fill="#fff" stroke="#c3202f" stroke-width="11">Bones festes!</text>
</g>
<g>{snow}</g>
<rect class="flash" width="1000" height="620" fill="#fff"/>
</svg>
</div>
<button class="replay" id="replay" type="button">Torna a veure-la</button>
</div>
<script>
{{const b=document.getElementById('replay');b.addEventListener('click',()=>{{const c=document.getElementById('card');c.replaceWith(c.cloneNode(true))}})}}
</script>
</body>
</html>
'''
import re
html = re.sub(r'<(path|ellipse)[^>]*fill="url\(#(sh|faceSh)\)"/>', '', html)
open(OUT, 'w').write(html)
print('ok', round(ALL,2), round(TXT,2))
