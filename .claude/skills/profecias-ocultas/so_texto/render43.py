# Video 43 (Obolari Teorias): Musk "Deus digital" x Habacuque 2:19.
# Voz do Maxwell (voz_t.wav), cenas sincronizadas por tempos.json/words_t.json,
# clipes reais do Musk (recortados do Reel de referencia, sem o audio dublado),
# fotos reais do Wikimedia Commons (com credito), imagens IA e encerramento simples "Siga".
# Uso: python3 render43.py            -> v44/base.mp4
#      python3 render43.py test 0 5.2 -> quadros em v44/chk/
import os, sys, subprocess, math, json
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'v44')
W, H, FPS = 1080, 1920, 30
XF = 0.20
FI = '/usr/share/fonts/opentype/inter/'
FM = '/usr/share/fonts/truetype/jetbrains-mono/'
FONTS = {}
def F(name, size):
    k = (name, size)
    if k not in FONTS: FONTS[k] = ImageFont.truetype(name, size)
    return FONTS[k]
BLK = FI + 'Inter-Black.otf'; XB = FI + 'Inter-ExtraBold.otf'; SB = FI + 'Inter-SemiBold.otf'
SBI = FI + 'Inter-SemiBoldItalic.otf'; MONO = FM + 'JetBrainsMono-ExtraBold.ttf'
RED = (255, 45, 45, 255); RED_BOX = (214, 24, 24, 255); WHITE = (255, 255, 255, 255); BLACK = (0, 0, 0, 255)

def ease_out(x): x = min(max(x, 0), 1); return 1 - (1 - x) ** 3
def ease_back(x):
    x = min(max(x, 0), 1); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2
def ease_io(x): x = min(max(x, 0), 1); return x * x * (3 - 2 * x)

# ---------------- tempos da voz ----------------
T = json.load(open(f'{D}/tempos.json'))
WD = json.load(open(f'{D}/words_t.json'))
END = T['vend'] + 2.4            # cartao "Siga" curto depois da ultima fala
def ws(i): return WD[i]['s']

# texto exibido (corrige a transcricao)
DISP = [w['w'] for w in WD]
def merge(i, txt):  # junta a palavra i com a i+1
    DISP[i] = txt; DISP[i + 1] = None; WD[i]['e'] = WD[i + 1]['e']
merge(20, '2.600'); merge(56, 'superinteligência.')
FIX = {9: 'Deus', 45: 'Deus', 61: 'Deus.', 51: 'pra', 115: 'achar', 131: 'confessionário.', 136: 'Deus', 137: 'in',
       138: 'Machina.', 145: 'Habacuque.', 211: 'Habacuque,', 146: 'Ai,', 193: 'deus', 220: 'pra', 227: 'pra', 60: 'palavra:',
       17: 'há', 79: 'confessa:'}
for i, v in FIX.items(): DISP[i] = v
KW = {'deus', 'digital', 'profeta', 'demônio', 'pesadelos', 'frearia', 'terapia', 'companhia', 'propósito', 'jesus', 'machina',
      'máquina', 'habacuque', 'pedra', 'espírito', 'silício', 'ouro', 'dono', 'tomada', '2.600', 'superinteligência', 'confessionário',
      'consigo', 'invocar', 'nº'}
def is_kw(w): return w.lower().strip('.,!?:;“”"') in KW

# ---------------- cenas ----------------
def L(t, size, at=None, strike=None): return dict(t=t, size=size, at=at, strike=strike)
SPEC = [
    dict(kind='clip', clip='c0', pill='NEW YORK TIMES • DEALBOOK • 29/11/2023',
         head=[L('ELON MUSK:', 64), L('“VAMOS TER UM', 84), L('*DEUS DIGITAL*”', 96)]),
    dict(kind='img', img='profeta', pill='HÁ MAIS DE 2.600 ANOS', head=[L('UM *PROFETA*', 84), L('DESCREVEU ESSE DEUS', 66)]),
    dict(kind='clip', clip='c2', pill='A PERGUNTA', head=[L('E OS PROCESSOS', 78), L('CONTRA A *IA*?', 78)]),
    dict(kind='clip', clip='c3', pill='A RESPOSTA DE MUSK', head=[L('“JÁ VAMOS TER', 78, at=40), L('UM *DEUS DIGITAL*”', 78, at=44)]),
    dict(kind='img', img='idolo', fx='glitch', pill='A PALAVRA QUE ELE ESCOLHEU',
         head=[L('SUPERINTELIGÊNCIA', 74, strike=58), L('*DEUS*', 170, at=61)]),
    dict(kind='clip', clip='c5', pill='ELON MUSK • 2014', head=[L('“COM A IA, ESTAMOS', 70, at=69), L('INVOCANDO O *DEMÔNIO*”', 70, at=69)]),
    dict(kind='img', img='insonia', pill='PODCAST KATIE MILLER • DEZ/2025', head=[L('*PESADELOS* COM IA', 80, at=80), L('VÁRIOS DIAS SEGUIDOS', 58, at=84)]),
    dict(kind='photo', src='real/ElonMusk54817940189.jpg', caps=False, head_y=1130, pill='ELON MUSK • DEZ/2025',
         head=[L('“SE EU PUDESSE,', 76, at=87), L('EU *FREARIA*.', 76, at=90), L('MAS *NÃO CONSIGO*.”', 76, at=92)],
         chip='Foto real: Gage Skidmore, CC BY-SA 4.0', focus=(0.5, 0.30)),
    dict(kind='chart', img='celular', pill='HARVARD BUSINESS REVIEW • 2025', head=[L('O USO Nº 1 DA *IA*', 78)]),
    dict(kind='photo', src='real/LuzernPeterskapelle20130829RM104922.jpg', pill='SUÍÇA • 2024',
         head=[L('UM *JESUS DE IA*', 82, at=124), L('NO CONFESSIONÁRIO', 64, at=128)],
         chip='Foto real: Capela de São Pedro, Lucerna • Reinhold Möller, CC BY-SA 4.0', focus=(0.5, 0.5)),
    dict(kind='img', img='confessionario', fx='glitch', pill='O NOME DO PROJETO',
         head=[L('*DEUS IN MACHINA*', 84, at=136), L('= DEUS NA MÁQUINA', 64, at=139)]),
    dict(kind='photo', src='real/DonatellosZucconeMuseodellOperadelDuomoF', caps=False, head_y=1150, pill='SÉCULO VII a.C.',
         head=[L('O PROFETA', 72), L('*HABACUQUE*', 118)],
         chip='Donatello, “Habacuque” (Zuccone) • Foto: Yair Haklai, CC BY-SA 4.0', focus=(0.5, 0.14), zoom=(1.08, 1.22)),
    dict(kind='verse', img='pedra', fx='flash', caps=False),
    dict(kind='photocard', src='real/07R01croppedballwedgebonding.jpg', pill='DENTRO DE UM CHIP',
         head=[L('SILÍCIO = *PEDRA*', 84, at=178), L('+ FIOS DE *OURO*', 74, at=181)],
         chip='Foto real: fios de ouro num chip • Mister rf, CC BY-SA 4.0'),
    dict(kind='img', img='catedral', head=[L('FALA. ENSINA.', 84), L('*SEM ESPÍRITO*', 100, at=188)]),
    dict(kind='img', img='tomada', fx='glitch', head=[L('TEM BOTÃO DE DESLIGAR?', 64), L('*TEM DONO*', 128, at=199)]),
    dict(kind='img', img='biblia', head=[L('O MEU NÃO TEM', 80), L('*TOMADA*', 128, at=205)]),
    dict(kind='title', img='pedra'),
    dict(kind='img', img='celular', caps=False,
         head=[L('E *VOCÊ*?', 120), L('JÁ PERGUNTOU PRA MÁQUINA', 58, at=219), L('O QUE DEVIA PERGUNTAR', 58, at=223), L('PRA *DEUS*?', 84, at=226)]),
    dict(kind='outro', caps=False),
]
SC = []
for k, sp in enumerate(SPEC):
    sc = dict(sp); sc['t0'] = T['t0'][k]; sc['t1'] = T['t1'][k] if k < len(SPEC) - 1 else END
    sc['w0'] = T['idx'][k]; sc['w1'] = T['idx'][k + 1] if k + 1 < len(T['idx']) else len(WD)
    SC.append(sc)
SC[-1]['t1'] = END

# ---------------- fundos ----------------
IMG = {}
def load_rgb(path):
    if path in IMG: return IMG[path]
    im = np.array(Image.open(path).convert('RGB'))
    IMG[path] = im; return im

PRE = {}
def prescaled(key, path, cover_zoom=1.0, sharpen=True, blur=0, dark=1.0):
    k = (key, blur, dark)
    if k in PRE: return PRE[k]
    im = load_rgb(path)
    s = max(W / im.shape[1], H / im.shape[0]) * cover_zoom
    im = cv2.resize(im, (round(im.shape[1] * s), round(im.shape[0] * s)), interpolation=cv2.INTER_LANCZOS4)
    if sharpen and not blur:
        g = cv2.GaussianBlur(im, (0, 0), 1.2); im = cv2.addWeighted(im, 1.3, g, -0.3, 0)
    if blur: im = cv2.GaussianBlur(im, (0, 0), blur)
    if dark != 1.0: im = (im.astype(np.float32) * dark).astype(np.uint8)
    PRE[k] = im; return im

def kb(im, p, z0, z1, focus=(0.5, 0.5), dx=0.0):
    """Ken Burns: zoom z0->z1 ancorado no ponto de foco (fracao da imagem)."""
    z = z0 + (z1 - z0) * ease_io(p)
    ih, iw = im.shape[:2]
    fx, fy = focus[0] * iw, focus[1] * ih
    # foco vai para a posicao que ele teria com zoom 1 e imagem centralizada, limitada a cobrir o quadro
    ox = W / 2 - iw / 2; oy = H / 2 - ih / 2
    sx, sy = fx + ox, fy + oy
    tx = sx - z * fx + dx; ty = sy - z * fy
    tx = min(0, max(W - z * iw, tx)); ty = min(0, max(H - z * ih, ty))
    M = np.float32([[z, 0, tx], [0, z, ty]])
    return cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)

class Clip:
    def __init__(self, name):
        self.path = f'{D}/clips/{name}.mp4'; self.cap = None; self.pos = -1; self.last = None
        c = cv2.VideoCapture(self.path); self.n = int(c.get(cv2.CAP_PROP_FRAME_COUNT)); c.release()
    def get(self, idx):
        idx = min(max(idx, 0), self.n - 1)
        if self.cap is None or idx < self.pos or idx > self.pos + 8:
            if self.cap: self.cap.release()
            self.cap = cv2.VideoCapture(self.path); self.cap.set(cv2.CAP_PROP_POS_FRAMES, idx); self.pos = idx - 1
        while self.pos < idx:
            ok, fr = self.cap.read()
            if not ok: break
            self.pos += 1; self.last = cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)
        return self.last
CLIPS = {}

def clip_frame(sc, t):
    name = sc['clip']
    if name not in CLIPS: CLIPS[name] = Clip(name)
    fr = CLIPS[name].get(int((t - sc['t0']) * FPS))
    p = (t - sc['t0']) / (sc['t1'] - sc['t0'])
    # fundo: o proprio clipe, muito desfocado e escuro
    small = cv2.resize(fr, (54, 30), interpolation=cv2.INTER_AREA)
    small = cv2.GaussianBlur(small, (0, 0), 1.5)
    s = max(W / 54, H / 30)
    bg = cv2.resize(small, (round(54 * s), round(30 * s)), interpolation=cv2.INTER_CUBIC)
    y0 = (bg.shape[0] - H) // 2; x0 = (bg.shape[1] - W) // 2
    bg = (bg[y0:y0 + H, x0:x0 + W].astype(np.float32) * 0.38).astype(np.uint8)
    # frente: quadro com zoom lento
    z = 1.04 + 0.08 * ease_io(p)
    fw, fh = round(W * z), round(fr.shape[0] * W / fr.shape[1] * z)
    big = cv2.resize(fr, (fw, fh), interpolation=cv2.INTER_CUBIC)
    g = cv2.GaussianBlur(big, (0, 0), 1.0); big = cv2.addWeighted(big, 1.25, g, -0.25, 0)
    cx0 = (fw - W) // 2
    big = big[:, cx0:cx0 + W]
    cy = 1000; top = cy - fh // 2
    bg[top:top + fh] = big
    # filetes vermelhos acima e abaixo do quadro
    bg[top - 6:top] = (214, 24, 24); bg[top + fh:top + fh + 6] = (214, 24, 24)
    return bg

def bg_frame(k, t):
    sc = SC[k]; kind = sc['kind']
    p = (t - sc['t0']) / max(sc['t1'] - sc['t0'], 0.01)
    if kind == 'outro':
        return np.full((H, W, 3), (198, 40, 40), np.uint8)
    if kind == 'clip':
        return clip_frame(sc, t)
    if kind in ('img', 'chart', 'verse', 'title'):
        dark = {'chart': 0.45, 'verse': 0.55, 'title': 0.42}.get(kind, 1.0)
        blur = {'chart': 10, 'title': 6}.get(kind, 0)
        im = prescaled(sc['img'], f'{D}/img/{sc["img"]}.webp', 1.0, blur=blur, dark=dark)
        z0, z1 = sc.get('zoom', (1.0, 1.08) if k % 2 == 0 else (1.08, 1.0))
        return kb(im, p, z0, z1, dx=(14 if k % 3 == 0 else -14) * p)
    if kind == 'photo':
        im = prescaled(sc['src'], f'{D}/{sc["src"]}', 1.0)
        z0, z1 = sc.get('zoom', (1.0, 1.08))
        return kb(im, p, z0, z1, focus=sc.get('focus', (0.5, 0.5)))
    if kind == 'photocard':
        im = prescaled(sc['src'] + 'bg', f'{D}/{sc["src"]}', 1.0, blur=26, dark=0.4)
        bg = kb(im, p, 1.0, 1.05)
        fg = PRE.get(('card', sc['src']))
        if fg is None:
            src = load_rgb(f'{D}/{sc["src"]}'); cw = 1000; ch = round(src.shape[0] * cw / src.shape[1])
            fg = cv2.resize(src, (cw, ch), interpolation=cv2.INTER_AREA); PRE[('card', sc['src'])] = fg
        z = 1.0 + 0.05 * ease_io(p)
        fw, fh = round(fg.shape[1] * z), round(fg.shape[0] * z)
        f2 = cv2.resize(fg, (fw, fh), interpolation=cv2.INTER_LINEAR)
        x0 = (W - fw) // 2; y0 = 905 - fh // 2
        mask = np.zeros((fh, fw), np.uint8); cv2.rectangle(mask, (0, 0), (fw - 1, fh - 1), 255, -1)
        r = 30
        for (cx, cy) in [(r, r), (fw - r - 1, r), (r, fh - r - 1), (fw - r - 1, fh - r - 1)]:
            pass
        m = Image.new('L', (fw, fh), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, fw - 1, fh - 1], r, fill=255)
        m = np.array(m)[..., None].astype(np.float32) / 255
        reg = bg[y0:y0 + fh, x0:x0 + fw].astype(np.float32)
        bg[y0:y0 + fh, x0:x0 + fw] = (f2 * m + reg * (1 - m)).astype(np.uint8)
        return bg
    return np.zeros((H, W, 3), np.uint8)

# degradês para leitura (topo e base)
GRAD = Image.new('RGBA', (W, H), (0, 0, 0, 0))
_g = np.zeros((H, W, 4), np.uint8)
for y in range(H):
    a = 0
    if y < 700: a = 0.70 * (1 - y / 700) ** 1.3
    if y > 1100: a = max(a, 0.72 * ((y - 1100) / 820) ** 1.2)
    _g[y, :, 3] = int(255 * a)
GRAD = Image.fromarray(_g, 'RGBA')

# ---------------- textos ----------------
def parse(txt):
    out = []; red = False
    for w in txt.split(' '):
        if w.startswith('*') or w.startswith('“*'): red = True
        w2 = w.replace('*', '')
        out.append((w2, red))
        if w.rstrip('.?!,:”"').endswith('*'): red = False
    return out

HEADS = {}
def head_img(text, size, maxw=980):
    k = (text, size)
    if k in HEADS: return HEADS[k]
    words = parse(text)
    font = F(BLK, size)
    sp = font.getlength(' ')
    tw = sum(font.getlength(w) for w, _ in words) + sp * (len(words) - 1)
    if tw > maxw:
        size = int(size * maxw / tw); font = F(BLK, size)
        sp = font.getlength(' '); tw = sum(font.getlength(w) for w, _ in words) + sp * (len(words) - 1)
    pad = 40; hh = int(size * 1.35)
    im = Image.new('RGBA', (int(tw) + 2 * pad, hh + 2 * pad), (0, 0, 0, 0))
    glow = Image.new('RGBA', im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(im); dg = ImageDraw.Draw(glow)
    x = pad; y = pad + hh / 2; sw = max(3, size // 16)
    for w, red in words:
        if red: dg.text((x, y), w, font=font, fill=(255, 20, 20, 210), anchor='lm')
        d.text((x, y), w, font=font, fill=RED if red else WHITE, anchor='lm', stroke_width=sw, stroke_fill=(0, 0, 0, 255))
        x += font.getlength(w) + sp
    glow = glow.filter(ImageFilter.GaussianBlur(size / 6))
    out = Image.alpha_composite(glow, im)
    HEADS[k] = (out, size); return HEADS[k]

def chip_img(text, font, bg, fg=WHITE, padx=22, h=50):
    w = int(font.getlength(text) + 2 * padx)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im); d.rounded_rectangle([0, 0, w - 1, h - 1], h // 2, fill=bg)
    d.text((w / 2, h / 2 + 1), text, font=font, fill=fg, anchor='mm')
    return im
CHIPS = {}
def chip(text, kind='pill'):
    k = (text, kind)
    if k not in CHIPS:
        if kind == 'pill': CHIPS[k] = chip_img(text, F(MONO, 27), (214, 24, 24, 255), h=54, padx=24)
        else: CHIPS[k] = chip_img(text, F(SB, 23), (10, 10, 12, 190), (235, 235, 235, 255), h=44, padx=18)
    return CHIPS[k]

def paste_c(fr, im, cx, cy, alpha=1.0, scale=1.0):
    if scale != 1.0:
        im = im.resize((max(1, int(im.width * scale)), max(1, int(im.height * scale))), Image.LANCZOS)
    if alpha < 1.0:
        a = np.array(im); a[..., 3] = (a[..., 3].astype(np.float32) * alpha).astype(np.uint8); im = Image.fromarray(a)
    fr.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))

def draw_head(fr, k, t):
    sc = SC[k]; tl = t - sc['t0']
    hy = sc.get('head_y', 300)
    if sc.get('pill'):
        a = 1.0 if k == 0 else ease_out(tl / 0.25)
        paste_c(fr, chip(sc['pill']), 540, hy - 10 + 16 * (1 - a), a)
    y = hy + 40
    for ln in sc.get('head', []):
        im, size = head_img(ln['t'], ln['size'])
        lh = size * 1.16
        t_in = sc['t0'] if ln['at'] is None else ws(ln['at']) - 0.04
        u = (t - t_in)
        if u >= 0 or (k == 0 and ln['at'] is None):
            if k == 0 and ln['at'] is None: a, sc_ = 1.0, 1.0
            elif size >= 110: a = ease_out(u / 0.12); sc_ = 0.6 + 0.4 * ease_back(u / 0.28)
            else: a = ease_out(u / 0.22); sc_ = 1.0
            dy = 0 if size >= 110 else 20 * (1 - ease_out(u / 0.22))
            paste_c(fr, im, 540, y + lh / 2 + dy, a, sc_)
            if ln['strike'] is not None:
                sp = ease_out((t - ws(ln['strike'])) / 0.35)
                if sp > 0:
                    d = ImageDraw.Draw(fr); w = im.width - 80
                    x0 = 540 - w / 2; yy = y + lh / 2 + 2
                    d.line([(x0 - 10, yy), (x0 - 10 + (w + 20) * sp, yy)], fill=(255, 30, 30, 255), width=max(8, size // 9))
        y += lh
    if sc.get('chip'):
        a = ease_out((tl - 0.3) / 0.3)
        if a > 0:
            c = chip(sc['chip'], 'credit'); fr.alpha_composite(Image.fromarray(np.dstack([np.array(c)[..., :3], (np.array(c)[..., 3] * a).astype(np.uint8)]), 'RGBA'), (40, 1545))

# ---------------- legenda palavra a palavra ----------------
def build_chunks(sc):
    items = [(i, DISP[i]) for i in range(sc['w0'], sc['w1']) if DISP[i]]
    chunks = []; cur = []
    for i, w in items:
        cur.append((i, w))
        chars = sum(len(x) for _, x in cur)
        if len(cur) >= 3 or chars >= 15 or w[-1] in '.,?!:':
            chunks.append(cur); cur = []
    if cur: chunks.append(cur)
    out = []
    for j, ch in enumerate(chunks):
        t0 = ws(ch[0][0]); t1 = ws(chunks[j + 1][0][0]) if j + 1 < len(chunks) else sc['t1']
        out.append((t0, t1, ch))
    return out
for sc in SC: sc['chunks'] = build_chunks(sc) if sc.get('caps', True) else []

CAPS = {}
def cap_img(ch, active):
    k = (tuple(i for i, _ in ch), active)
    if k in CAPS: return CAPS[k]
    size = 74; font = F(BLK, size)
    words = [w for _, w in ch]
    sp = font.getlength(' '); tw = sum(font.getlength(w) for w in words) + sp * (len(words) - 1)
    if tw > 900:
        size = int(size * 900 / tw); font = F(BLK, size); sp = font.getlength(' ')
        tw = sum(font.getlength(w) for w in words) + sp * (len(words) - 1)
    pad = 30; hh = int(size * 1.4)
    im = Image.new('RGBA', (int(tw) + 2 * pad, hh + 2 * pad), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    x = pad; y = pad + hh / 2
    for (i, w) in ch:
        ww = font.getlength(w)
        if i == active:
            d.rounded_rectangle([x - 12, y - size * 0.62, x + ww + 12, y + size * 0.62], 16, fill=RED_BOX)
            d.text((x, y), w, font=font, fill=WHITE, anchor='lm')
        else:
            d.text((x, y), w, font=font, fill=RED if is_kw(w) else WHITE, anchor='lm', stroke_width=7, stroke_fill=BLACK)
        x += ww + sp
    CAPS[k] = im; return im

def draw_caps(fr, k, t, cy=1390):
    for (t0, t1, ch) in SC[k]['chunks']:
        if t0 <= t < t1:
            active = None
            for i, _ in ch:
                if ws(i) <= t: active = i
            im = cap_img(ch, active)
            u = t - t0
            paste_c(fr, im, 540, cy, 1.0, 0.86 + 0.14 * ease_back(u / 0.16))
            return

# ---------------- grafico HBR ----------------
ROWS = [('1', 'Terapia e companhia', True, 109), ('2', 'Organizar a vida', False, 112), ('3', 'Encontrar um propósito', True, 117)]
def draw_chart(fr, k, t):
    sc = SC[k]; tl = t - sc['t0']
    a = ease_out(tl / 0.3)
    card = Image.new('RGBA', (940, 700), (0, 0, 0, 0)); d = ImageDraw.Draw(card)
    d.rounded_rectangle([0, 0, 939, 699], 36, fill=(14, 14, 16, 235), outline=(214, 24, 24, 255), width=3)
    d.text((470, 66), 'COMO AS PESSOAS USAM A IA', font=F(XB, 40), fill=WHITE, anchor='mm')
    d.text((470, 112), 'ranking de 2025', font=F(SB, 28), fill=(190, 190, 195, 255), anchor='mm')
    for j, (n, txt, red, wi) in enumerate(ROWS):
        u = t - ws(wi) + 0.05
        if u < 0: continue
        b = ease_out(u / 0.25); yy = 210 + j * 135
        col = (214, 24, 24, int(255 * b)) if red else (90, 90, 96, int(255 * b))
        x0 = 60 + int(40 * (1 - b))
        d.ellipse([x0, yy - 48, x0 + 96, yy + 48], fill=col)
        d.text((x0 + 48, yy + 2), n, font=F(BLK, 56), fill=(255, 255, 255, int(255 * b)), anchor='mm')
        d.text((x0 + 130, yy + 2), txt, font=F(XB, 50), fill=(255, 255, 255, int(255 * b)) if red else (200, 200, 205, int(255 * b)), anchor='lm')
    d.text((470, 640), 'Fonte: Harvard Business Review, abr/2025 (Marc Zao-Sanders),', font=F(SB, 22), fill=(170, 170, 176, 255), anchor='mm')
    d.text((470, 670), 'análise de relatos de uso publicados na internet', font=F(SB, 22), fill=(170, 170, 176, 255), anchor='mm')
    paste_c(fr, card, 540, 900 + 30 * (1 - a), a)

# ---------------- versiculo (Hab 2:19) ----------------
VERSE = ['“Ai', 'daquele', 'que', 'diz (…)', 'à', '*pedra*', 'muda:', 'Desperta!', 'Pode', 'isso', 'ensinar?', 'Eis', 'que', 'está',
         'coberto', 'de', '*ouro*', 'e', 'de', '*prata*,', 'mas', 'no', 'meio', 'dele', 'não', 'há', '*espírito*', 'algum.”']
VW0 = 146
VLAY = None
def verse_layout():
    font = F(SBI, 56); maxw = 820; lines = []; cur = []; cw = 0; sp = font.getlength(' ')
    for j, w in enumerate(VERSE):
        ww = font.getlength(w.replace('*', ''))
        if cur and cw + sp + ww > maxw: lines.append(cur); cur = []; cw = 0
        cur.append(j); cw += (sp if len(cur) > 1 else 0) + ww
    lines.append(cur)
    pos = {}
    lh = 78; y0 = 960 - len(lines) * lh / 2 + 40
    for li, ln in enumerate(lines):
        tw = sum(font.getlength(VERSE[j].replace('*', '')) for j in ln) + sp * (len(ln) - 1)
        x = 540 - tw / 2
        for j in ln:
            pos[j] = (x, y0 + li * lh); x += font.getlength(VERSE[j].replace('*', '')) + sp
    return font, pos, y0, y0 + len(lines) * lh
def draw_verse(fr, k, t):
    global VLAY
    if VLAY is None: VLAY = verse_layout()
    font, pos, ya, yb = VLAY
    tl = t - SC[k]['t0']
    a = ease_out(tl / 0.3)
    ov = Image.new('RGBA', fr.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    d.rounded_rectangle([70, ya - 150, 1010, yb + 70], 40, fill=(8, 8, 10, int(205 * a)), outline=(214, 24, 24, int(255 * a)), width=3)
    fr.alpha_composite(ov)
    paste_c(fr, chip('HABACUQUE 2:19'), 540, ya - 80, a)
    d = ImageDraw.Draw(fr)
    for j, w in enumerate(VERSE):
        u = t - ws(VW0 + j) + 0.03
        if u < 0: continue
        b = ease_out(u / 0.15); red = '*' in w; x, y = pos[j]
        col = (255, 60, 60, int(255 * b)) if red else (255, 255, 255, int(255 * b))
        d.text((x, y + 10 * (1 - b)), w.replace('*', ''), font=font, fill=col, anchor='lm')

# ---------------- referencia final ----------------
def draw_title(fr, k, t):
    tl = t - SC[k]['t0']
    paste_c(fr, chip('NÃO ACREDITE EM MIM'), 540, 560, ease_out(tl / 0.25))
    u = t - ws(210) + 0.05
    if u >= 0:
        im, _ = head_img('LEIA', 70); paste_c(fr, im, 540, 680, ease_out(u / 0.2))
        im, _ = head_img('HABACUQUE', 128); paste_c(fr, im, 540, 820, ease_out(u / 0.15), 0.7 + 0.3 * ease_back(u / 0.3))
    u2 = t - ws(212) + 0.05
    if u2 >= 0:
        im, _ = head_img('*2:19*', 230); paste_c(fr, im, 540, 1040, ease_out(u2 / 0.12), 0.6 + 0.4 * ease_back(u2 / 0.3))

# ---------------- encerramento simples ----------------
F_O1 = F(XB, 64); F_O2 = F(FI + 'Inter-Bold.otf', 46); F_O0 = F(SB, 38)
TAP = 2.35
def draw_outro(fr, tl, dur):
    d = ImageDraw.Draw(fr)
    a = ease_out(tl / 0.3); dy = 30 * (1 - a)
    d.text((540, 800 + dy), 'Gostou? Então', font=F_O0, fill=(255, 255, 255, int(220 * a)), anchor='mm')
    d.text((540, 880 + dy), 'Siga @obolari_teorias', font=F_O1, fill=(255, 255, 255, int(255 * a)), anchor='mm')
    ab = ease_out((tl - 0.25) / 0.3)
    if ab <= 0: return
    press = 1 - 0.07 * math.sin(math.pi * min(max((tl - TAP + 0.08) / 0.2, 0), 1))
    bw, bh = int(380 * press), int(104 * press); cx, cy = 540, 1040 + 20 * (1 - ab)
    done = tl >= TAP + 0.05
    box = [cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2]
    if not done:
        d.rounded_rectangle(box, bh // 2, fill=(255, 255, 255, int(255 * ab)))
        d.text((cx, cy + 2), 'Seguir', font=F_O2, fill=(198, 40, 40, int(255 * ab)), anchor='mm')
    else:
        d.rounded_rectangle(box, bh // 2, outline=(255, 255, 255, 255), width=5)
        d.text((cx, cy + 2), 'Seguindo ✓', font=F_O2, fill=WHITE, anchor='mm')
    rt = (tl - TAP) / 0.45
    if 0 <= rt <= 1:
        r = 30 + 110 * ease_out(rt)
        ov = Image.new('RGBA', fr.size, (0, 0, 0, 0))
        ImageDraw.Draw(ov).ellipse([cx + 90 - r, cy - r, cx + 90 + r, cy + r], fill=(255, 255, 255, int(110 * (1 - rt))))
        fr.alpha_composite(ov)

# ---------------- montagem ----------------
def scene_at(t):
    for k, sc in enumerate(SC):
        if sc['t0'] <= t < sc['t1']: return k
    return len(SC) - 1

def fx(bg, k, t):
    sc = SC[k]; tl = t - sc['t0']
    if sc.get('fx') == 'glitch' and tl < 0.2:
        s = int(18 * (1 - tl / 0.2))
        bg = bg.copy(); bg[..., 0] = np.roll(bg[..., 0], s, axis=1); bg[..., 2] = np.roll(bg[..., 2], -s, axis=1)
        if tl < 0.08: bg[700:760] = np.roll(bg[700:760], 40, axis=1)
    if sc.get('fx') == 'flash' and tl < 0.3:
        a = 0.55 * (1 - tl / 0.3)
        bg = (bg.astype(np.float32) * (1 - a) + np.array([255, 40, 40], np.float32) * a).astype(np.uint8)
    return bg

def frame(t):
    k = scene_at(t); sc = SC[k]
    bg = bg_frame(k, t)
    if k > 0 and t - sc['t0'] < XF and sc['kind'] != 'outro':
        a = ease_io((t - sc['t0']) / XF)
        bg = cv2.addWeighted(bg_frame(k - 1, t), 1 - a, bg, a, 0)
    bg = fx(bg, k, t)
    fr = Image.fromarray(bg).convert('RGBA')
    kind = sc['kind']
    if kind == 'outro':
        draw_outro(fr, t - sc['t0'], sc['t1'] - sc['t0']); return fr
    fr.alpha_composite(GRAD)
    if kind == 'chart': draw_chart(fr, k, t)
    if kind == 'verse': draw_verse(fr, k, t)
    if kind == 'title': draw_title(fr, k, t)
    draw_head(fr, k, t)
    draw_caps(fr, k, t, 1475 if kind == 'clip' else 1390)
    return fr

def render(path, t_list=None):
    if t_list is not None:
        os.makedirs(f'{D}/chk', exist_ok=True)
        for t in t_list:
            frame(t).convert('RGB').save(f'{D}/chk/f_{t:05.2f}.jpg', quality=88)
        return
    n = int(round(END * FPS))
    p = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
                          '-i', '-', '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', path], stdin=subprocess.PIPE)
    for i in range(n):
        p.stdin.write(frame(i / FPS).convert('RGB').tobytes())
        if i % 300 == 0: print('frame', i, '/', n, flush=True)
    p.stdin.close(); p.wait(); print('ok', path, 'END', END)

if __name__ == '__main__':
    if 'test' in sys.argv:
        render(None, [float(x) for x in sys.argv[2:]])
    elif 'info' in sys.argv:
        for k, sc in enumerate(SC): print(k, sc['kind'], round(sc['t0'], 2), round(sc['t1'], 2), [' '.join(w for _, w in c[2]) for c in sc['chunks']])
    else:
        render(f'{D}/base.mp4')
