# Video 44 (Obolari Teorias): arquivos do Epstein x Bill Gates x "pandemia planejada" (Lc 12:2-3, Pv 14:31).
# So fatos documentados; a alegacao falsa do viral aparece carimbada como FALSO.
# Voz do Maxwell (voz_t.wav), cenas por tempos.json/words_t.json, fotos reais do Wikimedia Commons (com credito),
# trecho curto do video viral (para checagem, sem a linha com nomes), imagens IA e encerramento simples "Siga".
# Uso: python3 render44.py            -> v45/base.mp4
#      python3 render44.py test 0 5.2 -> quadros em v45/chk/
import os, sys, subprocess, math, json
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'v45')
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
merge(17, 'e-mail,'); merge(153, 'e-mails'); merge(162, 'e-mail'); merge(184, 'encoberto')
FIX = {24: 'Gates.', 25: 'Fevereiro', 102: 'americano,', 105: 'admitiu:', 120: 'J.P.', 170: 'a mentira...', 181: 'disse:',
       224: 'Provérbios:', 235: 'Abra', 237: 'Provérbios,', 248: 'você?', 253: 'mais:'}
for i, v in FIX.items(): DISP[i] = v
KW = {'pobres', 'pobre', 'epstein', 'gates', 'condenado', 'menor', 'nunca', '290', 'culpa', 'ninguém', 'planejada', 'nenhum',
      'mentira', 'verdade', 'protege', 'fechada', 'milhões', 'várias', 'vezes', 'vítimas'}
def is_kw(w): return w.lower().strip('.,!?:;“”"') in KW

# ---------------- cenas ----------------
def L(t, size, at=None, strike=None): return dict(t=t, size=size, at=at, strike=strike)
CR_EP = 'Foto: Estado da Flórida, domínio público'
CR_GA = 'Foto: Mueller / MSC, CC BY 3.0 DE'
SPEC = [
    # 0 gancho: a frase inteira ja no quadro 0, Epstein e Gates lado a lado
    dict(kind='hook', caps=False, pill='ARQUIVOS DO EPSTEIN • E-MAIL DE FEV/2011',
         head=[L('“COMO A GENTE SE LIVRA', 80), L('DOS *POBRES*?”', 136)],
         chip='Fotos: Estado da Flórida, dom. público • Mueller/MSC, CC BY 3.0 DE'),
    dict(kind='img', img='arquivos', pill='DEP. DE JUSTIÇA DOS EUA • JAN/2026', head=[L('ESTÁ NOS *ARQUIVOS*', 82), L('DO EPSTEIN', 82)]),
    dict(kind='photo', src='real/gates.jpg', focus=(0.5, 0.32), pill='SEGUNDO UM E-MAIL',
         head=[L('A PERGUNTA FOI FEITA', 66), L('AO *BILL GATES*', 96, at=23)], chip=CR_GA),
    dict(kind='email', img='gabinete', caps=False, pill='ARQUIVOS DO EPSTEIN • FEV/2011', head=[L('O *E-MAIL*', 84)]),
    dict(kind='email', img='gabinete', caps=False, reply=True, pill='A RESPOSTA DO EPSTEIN', head=[L('E ELE *RESPONDE*', 84)]),
    dict(kind='photocard', src='real/epstein.jpg', pill='FLÓRIDA • 2008',
         head=[L('TRÊS ANOS ANTES:', 62), L('*CONDENADO*', 112, at=77), L('POR ALICIAR UMA MENOR', 58, at=79)], chip=CR_EP),
    dict(kind='photo', src='real/casa.jpg', focus=(0.5, 0.55), pill='CASA DO EPSTEIN • NOVA YORK',
         head=[L('UM DOS MAIS RICOS', 70), L('DO PLANETA FOI LÁ', 70, at=90), L('*VÁRIAS VEZES*', 104, at=96)],
         chip='Foto real: Jim.henderson, CC BY-SA 4.0'),
    dict(kind='photocard', src='real/capitol.jpg', pill='CONGRESSO DOS EUA • JUN/2026',
         head=[L('BILL GATES:', 62), L('“EU *NUNCA* DEVIA', 84, at=106), L('TER ME ENCONTRADO', 70, at=110), L('COM ELE.”', 70, at=112)],
         chip='Capitólio dos EUA • Foto: Architect of the Capitol, dom. público'),
    dict(kind='photo', src='real/jpm.jpg', focus=(0.5, 0.42), pill='O BANCO DO EPSTEIN',
         head=[L('*J.P. MORGAN*', 104), L('CLIENTE ATÉ 2013', 72, at=125)],
         chip='Sede do JPMorgan Chase, Nova York • Foto: Wobbanight, CC0'),
    dict(kind='img', img='cofre', pill='ACORDO COM AS VÍTIMAS • JUN/2023',
         head=[L('*US$ 290 MILHÕES*', 104, at=130), L('ÀS VÍTIMAS', 72, at=134)], stamp=('SEM ADMITIR CULPA', 74, 136)),
    dict(kind='img', img='viral', fx='glitch', head=[L('AGORA, A PARTE QUE', 64), L('*NINGUÉM* QUER OUVIR', 86, at=143)]),
    dict(kind='reel', head_y=280, pill='O VÍDEO QUE VIRALIZOU', head=[L('O VIRAL DIZ:', 60), L('“PANDEMIA *PLANEJADA*”', 84, at=158)],
         chip='Trecho do vídeo viral, mostrado para checagem'),
    dict(kind='reel', head_y=280, pill='CHECAGEM', head=[L('*NENHUM* E-MAIL', 80), L('*DIZ ISSO*', 96, at=164)],
         chip='Checagem: Tempo, Fact Crescendo, Inquisitr'),
    dict(kind='reel', sink=171, head_y=280, pill='O EFEITO', head=[L('A CHECAGEM DERRUBA A MENTIRA', 50), L('E A *VERDADE*', 84, at=171), L('*AFUNDA JUNTO*', 84, at=174)],
         chip='Checagem: Tempo, Fact Crescendo, Inquisitr'),
    dict(kind='title2', img='gabinete', fx='flash', caps=False),
    dict(kind='verse', img='telhados', caps=False),
    dict(kind='img', img='arquivos', zoom=(1.12, 1.0), pill='DEP. DE JUSTIÇA DOS EUA',
         head=[L('FALARAM EM *SALA FECHADA*', 66), L('HOJE:', 60, at=208), L('*3 MILHÕES*', 136, at=210), L('DE PÁGINAS NA INTERNET', 56, at=212)]),
    dict(kind='verse2', img='pobres', caps=False, head_y=230, head=[L('E SOBRE OS *POBRES*?', 80), L('A RESPOSTA ESTÁ EM PROVÉRBIOS', 48, at=220)]),
    dict(kind='title', img='biblia', caps=False),
    dict(kind='img', img='silencio', caps=False, head_y=470,
         head=[L('E *VOCÊ*?', 124), L('O QUE TE CHOCA MAIS:', 62, at=249), L('A *PERGUNTA*...', 100, at=254), L('OU O *SILÊNCIO*', 100, at=256),
               L('DEPOIS DELA?', 66, at=259)]),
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


# ================= video 44: fundos novos =================
def crop_to(src, cw, ch, focus=(0.5, 0.3)):
    h, w = src.shape[:2]; ar = ch / cw
    if h / w > ar:
        nh = int(w * ar); y0 = int(min(max(focus[1] * h - nh / 2, 0), h - nh)); src = src[y0:y0 + nh]
    else:
        nw = int(h / ar); x0 = int(min(max(focus[0] * w - nw / 2, 0), w - nw)); src = src[:, x0:x0 + nw]
    interp = cv2.INTER_AREA if src.shape[1] > cw else cv2.INTER_CUBIC
    out = cv2.resize(src, (cw, ch), interpolation=interp)
    g = cv2.GaussianBlur(out, (0, 0), 1.1); return cv2.addWeighted(out, 1.25, g, -0.25, 0)

MASKS = {}
def round_mask(w, h, r=28):
    k = (w, h, r)
    if k not in MASKS:
        m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], r, fill=255)
        MASKS[k] = np.array(m)[..., None].astype(np.float32) / 255
    return MASKS[k]

def paste_card(bg, img, cx, cy, border=(214, 24, 24), bw=5, r=28, alpha=1.0):
    fh, fw = img.shape[:2]
    x0 = int(cx - fw / 2); y0 = int(cy - fh / 2)
    if border is not None:
        ob = np.zeros((fh + 2 * bw, fw + 2 * bw, 3), np.uint8); ob[:] = border
        paste_card(bg, ob, cx, cy, None, 0, r + bw, alpha)
    ya, yb = max(0, y0), min(H, y0 + fh); xa, xb = max(0, x0), min(W, x0 + fw)
    if ya >= yb or xa >= xb: return
    m = round_mask(fw, fh, r)[ya - y0:yb - y0, xa - x0:xb - x0] * alpha
    reg = bg[ya:yb, xa:xb].astype(np.float32)
    bg[ya:yb, xa:xb] = (img[ya - y0:yb - y0, xa - x0:xb - x0] * m + reg * (1 - m)).astype(np.uint8)

HOOKBG = None
def hook_bg(p):
    global HOOKBG
    if HOOKBG is None:
        yy, xx = np.mgrid[0:H, 0:W]
        d = np.sqrt(((xx - 540) / 700.0) ** 2 + ((yy - 1010) / 900.0) ** 2)
        glow = np.clip(1 - d, 0, 1) ** 2
        b = np.zeros((H, W, 3), np.float32); b[:] = (12, 10, 12)
        b += glow[..., None] * np.array([120, 8, 8], np.float32)
        HOOKBG = b.astype(np.uint8)
    bg = HOOKBG.copy()
    z = 1.0 + 0.035 * ease_io(p)
    cw, ch = int(476 * z), int(636 * z)
    ep = PRE.get(('hook', 'ep', cw)); ga = PRE.get(('hook', 'ga', cw))
    if ep is None:
        ep = crop_to(load_rgb(f'{D}/real/epstein.jpg'), cw, ch, (0.5, 0.4)); PRE[('hook', 'ep', cw)] = ep
        ga = crop_to(load_rgb(f'{D}/real/gates.jpg'), cw, ch, (0.5, 0.3)); PRE[('hook', 'ga', cw)] = ga
    paste_card(bg, ep, 282, 1010, r=24); paste_card(bg, ga, 798, 1010, r=24)
    return bg

REEL = None
def reel_comp(t):
    global REEL
    if REEL is None: REEL = Clip('reel')
    fr = REEL.get(min(int((t - SC[11]['t0']) * FPS), 214))   # so o trecho do jornal (sem fotos de agencia)
    comp = np.vstack([fr[40:181], np.zeros((12, fr.shape[1], 3), np.uint8), fr[212:412]])
    return comp

def reel_bg(k, t):
    sc = SC[k]
    comp = reel_comp(t)
    small = cv2.GaussianBlur(cv2.resize(comp, (44, 44), interpolation=cv2.INTER_AREA), (0, 0), 1.2)
    bg = cv2.resize(small, (W, W), interpolation=cv2.INTER_CUBIC)
    bg = cv2.resize(bg, (H, H), interpolation=cv2.INTER_LINEAR)[:, (H - W) // 2:(H - W) // 2 + W]
    bg = (bg.astype(np.float32) * 0.30).astype(np.uint8)
    s = 2.30; fw, fh = int(comp.shape[1] * s), int(comp.shape[0] * s)
    card = cv2.resize(comp, (fw, fh), interpolation=cv2.INTER_CUBIC)
    g = cv2.GaussianBlur(card, (0, 0), 1.4); card = cv2.addWeighted(card, 1.35, g, -0.35, 0)
    cy = 1000; alpha = 1.0
    if k >= 12:  # depois do carimbo: sem cor
        gray = cv2.cvtColor(card, cv2.COLOR_RGB2GRAY); card = np.dstack([gray] * 3)
        card = (card.astype(np.float32) * 0.8).astype(np.uint8)
    if sc.get('sink') is not None:
        u = min(max((t - ws(sc['sink'])) / max(sc['t1'] - ws(sc['sink']), 0.1), 0), 1)
        cy += int(900 * u ** 2); alpha = 1 - 0.75 * u
        card = (card.astype(np.float32) * (1 - 0.5 * u)).astype(np.uint8)
    paste_card(bg, card, 540, cy, r=20, alpha=alpha)
    return bg

def bg_frame(k, t):
    sc = SC[k]; kind = sc['kind']
    p = (t - sc['t0']) / max(sc['t1'] - sc['t0'], 0.01)
    if kind == 'outro':
        return np.full((H, W, 3), (198, 40, 40), np.uint8)
    if kind == 'hook': return hook_bg(p)
    if kind == 'reel': return reel_bg(k, t)
    if kind in ('img', 'verse', 'verse2', 'title', 'title2', 'email'):
        dark = {'verse': 0.5, 'verse2': 0.55, 'title': 0.42, 'title2': 0.26, 'email': 0.42}.get(kind, 1.0)
        blur = {'title': 6, 'title2': 9, 'email': 7}.get(kind, 0)
        im = prescaled(sc['img'], f'{D}/img/{sc["img"]}.webp', 1.0, blur=blur, dark=dark)
        z0, z1 = sc.get('zoom', (1.0, 1.08) if k % 2 == 0 else (1.08, 1.0))
        if kind == 'email': z0, z1 = 1.04, 1.04 + 0.04 * (k - 2)
        return kb(im, p, z0, z1, dx=(14 if k % 3 == 0 else -14) * p)
    if kind == 'photo':
        im = prescaled(sc['src'], f'{D}/{sc["src"]}', 1.0)
        z0, z1 = sc.get('zoom', (1.0, 1.08))
        return kb(im, p, z0, z1, focus=sc.get('focus', (0.5, 0.5)))
    if kind == 'photocard':
        im = prescaled(sc['src'] + 'bg', f'{D}/{sc["src"]}', 1.0, blur=26, dark=0.4)
        bg = kb(im, p, 1.0, 1.05)
        src = load_rgb(f'{D}/{sc["src"]}')
        ch = min(700, round(src.shape[0] * 1000 / src.shape[1])); cw = min(1000, round(src.shape[1] * ch / src.shape[0]))
        z = 1.0 + 0.05 * ease_io(p)
        key = ('card', sc['src'], round(z, 3))
        fg = PRE.get(key)
        if fg is None:
            fg = crop_to(src, int(cw * z), int(ch * z), (0.5, 0.4)); PRE[key] = fg
        paste_card(bg, fg, 540, 1005, r=30)
        return bg
    return np.zeros((H, W, 3), np.uint8)

# ================= carimbo =================
STAMPS = {}
def stamp_img(text, size):
    k = (text, size)
    if k in STAMPS: return STAMPS[k]
    font = F(BLK, size); tw = font.getlength(text); padx, pady = 34, 18
    w = int(tw + 2 * padx); h = int(size * 1.15 + 2 * pady)
    im = Image.new('RGBA', (w + 24, h + 24), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([12, 12, w + 12, h + 12], 16, fill=(10, 0, 0, 150), outline=(240, 34, 34, 255), width=max(8, size // 10))
    d.text((w / 2 + 12, h / 2 + 14), text, font=font, fill=(240, 34, 34, 255), anchor='mm')
    # textura de tinta falhada
    a = np.array(im); rng = np.random.default_rng(7)
    holes = rng.random(a.shape[:2]) < 0.06
    a[..., 3] = np.where(holes & (a[..., 0] > 200), (a[..., 3] * 0.35).astype(np.uint8), a[..., 3])
    im = Image.fromarray(a).rotate(8, expand=True, resample=Image.BICUBIC)
    STAMPS[k] = im; return im

def draw_stamp(fr, text, size, t_in, t, cx, cy):
    u = t - t_in
    if u < 0: return
    sc_ = 1.0 + 0.9 * (1 - ease_out(u / 0.13)); a = ease_out(u / 0.07)
    paste_c(fr, stamp_img(text, size), cx, cy, a, sc_)

# ================= e-mail =================
EM_HDR = [('Data:', '4 de fevereiro de 2011', 25), ('De:', 'produtor de Hollywood', 28), ('Para:', 'Jeffrey Epstein', 33)]
EM_BODY = [('Pensei', 35), ('muito', 36), ('naquela', 37), ('pergunta', 38), ('que', 39), ('você', 40), ('fez', 41), ('ao', 42),
           ('Bill', 43), ('Gates:', 44), ('*“como', 45), ('*a', 46), ('*gente', 47), ('*se', 48), ('*livra', 49), ('*dos', 50),
           ('*pobres,', 51), ('*como', 52), ('*um', 53), ('*todo?”', 54), ('Tenho', 55), ('uma', 56), ('resposta.', 57)]
EM_REPLY = [('Leva', 62), ('isso', 63), ('pro', 64), ('Gates,', 65), ('na', 66), ('próxima', 67), ('reunião.', 68)]

def wrap_words(words, font, maxw):
    sp = font.getlength(' '); lines = [[]]; cw = 0
    for w, i in words:
        ww = font.getlength(w.lstrip('*'))
        if lines[-1] and cw + sp + ww > maxw: lines.append([]); cw = 0
        lines[-1].append((w, i)); cw += (sp if len(lines[-1]) > 1 else 0) + ww
    return lines

def draw_email(fr, k, t, top=500, dim=1.0, reveal_all=False):
    # 3 camadas (cartao, marca-texto, texto): desenhar com alfa por cima do cartao abria "buracos" pretos no fade
    x0, x1 = 70, 1010; fb = F(SB, 51); fh_ = F(SB, 34); fl = F(XB, 34)
    lines = wrap_words(EM_BODY, fb, 860)
    hgt = 100 + 3 * 54 + 30 + len(lines) * 70 + 90
    tl = t - SC[k]['t0']; a = 1.0 if reveal_all else ease_out(tl / 0.3)
    card = Image.new('RGBA', fr.size, (0, 0, 0, 0)); d = ImageDraw.Draw(card)
    hl = Image.new('RGBA', fr.size, (0, 0, 0, 0)); dh = ImageDraw.Draw(hl)
    tx = Image.new('RGBA', fr.size, (0, 0, 0, 0)); dt = ImageDraw.Draw(tx)
    yy = top + 30 * (1 - a)
    d.rounded_rectangle([x0, yy, x1, yy + hgt], 30, fill=(246, 246, 244, int(250 * a * dim)))
    d.rounded_rectangle([x0, yy, x1, yy + 74], 30, fill=(214, 24, 24, int(255 * a * dim)))
    d.rectangle([x0, yy + 44, x1, yy + 74], fill=(214, 24, 24, int(255 * a * dim)))
    d.line([(x0 + 40, yy + 120 + 3 * 54), (x1 - 40, yy + 120 + 3 * 54)], fill=(200, 200, 204, int(255 * a * dim)), width=2)
    dt.text((x0 + 36, yy + 38), 'ARQUIVOS DO EPSTEIN  •  E-MAIL', font=F(MONO, 28), fill=(255, 255, 255, int(255 * a * dim)), anchor='lm')
    y = yy + 120
    for lab, val, wi in EM_HDR:
        u = 1.0 if reveal_all else ease_out((t - ws(wi) + 0.05) / 0.2)
        if u > 0:
            dt.text((x0 + 40, y), lab, font=fl, fill=(120, 120, 126, int(255 * u * dim)), anchor='lm')
            dt.text((x0 + 150, y), val, font=fh_, fill=(30, 30, 34, int(255 * u * dim)), anchor='lm')
        y += 54
    y += 52; sp = fb.getlength(' ')
    for ln in lines:
        x = x0 + 40
        for w, wi in ln:
            red = w.startswith('*'); txt = w.lstrip('*')
            u = 1.0 if reveal_all else ease_out((t - ws(wi) + 0.04) / 0.15)
            if u > 0:
                col = (205, 20, 20) if red else (24, 24, 28)
                if red:
                    dh.rectangle([x - 4, y - 33, x + fb.getlength(txt) + 4, y + 35], fill=(255, 214, 214, int(255 * u * dim)))
                dt.text((x, y), txt, font=fb, fill=col + (int(255 * u * dim),), anchor='lm')
            x += fb.getlength(txt) + sp
        y += 70
    dt.text((x0 + 40, yy + hgt - 40), 'Tradução livre do trecho • Dep. de Justiça dos EUA, jan/2026', font=F(SB, 24),
            fill=(120, 120, 126, int(255 * a * dim)), anchor='lm')
    fr.alpha_composite(card); fr.alpha_composite(hl); fr.alpha_composite(tx)
    return yy + hgt

def draw_reply(fr, k, t, top):
    tl = t - SC[k]['t0']; a = ease_out(tl / 0.3)
    fb = F(XB, 58); x0, x1 = 110, 970
    lines = wrap_words(EM_REPLY, fb, 780)
    hgt = 110 + len(lines) * 74 + 30
    card = Image.new('RGBA', fr.size, (0, 0, 0, 0)); d = ImageDraw.Draw(card)
    tx = Image.new('RGBA', fr.size, (0, 0, 0, 0)); dt = ImageDraw.Draw(tx)
    yy = top + 40 * (1 - a)
    d.rounded_rectangle([x0, yy, x1, yy + hgt], 30, fill=(14, 14, 16, int(240 * a)), outline=(214, 24, 24, int(255 * a)), width=4)
    dt.text((x0 + 36, yy + 52), 'RESPOSTA DO EPSTEIN (RESUMO):', font=F(MONO, 28), fill=(255, 90, 90, int(255 * a)), anchor='lm')
    y = yy + 120; sp = fb.getlength(' ')
    for ln in lines:
        x = x0 + 36
        for w, wi in ln:
            u = ease_out((t - ws(wi) + 0.04) / 0.15)
            if u > 0: dt.text((x, y + 8 * (1 - u)), w, font=fb, fill=(255, 255, 255, int(255 * u)), anchor='lm')
            x += fb.getlength(w) + sp
        y += 74
    fr.alpha_composite(card); fr.alpha_composite(tx)

# ================= versiculos =================
V1 = [('“Nada', 182), ('há', 183), ('*encoberto*', 184), ('que', 186), ('não', 187), ('haja', 188), ('de', 189), ('ser', 190),
      ('*descoberto*.', 191), ('(…) O', 192), ('que', 193), ('falastes', 194), ('ao', 195), ('ouvido', 196), ('no', 197),
      ('*gabinete*,', 198), ('sobre', 199), ('os', 200), ('*telhados*', 201), ('será', 202), ('*apregoado*.”', 203)]
V2 = [('“O', 225), ('que', 226), ('*oprime*', 227), ('ao', 228), ('*pobre*', 229), ('*insulta*', 230), ('aquele', 231),
      ('que', 232), ('o', 233), ('*criou*…”', 234)]
VL = {}
def verse_layout(words, size, cy):
    k = (id(words), size, cy)
    if k in VL: return VL[k]
    font = F(SBI, size); maxw = 830; sp = font.getlength(' ')
    lines = [[]]; cw = 0
    for j, (w, _) in enumerate(words):
        ww = font.getlength(w.replace('*', ''))
        if lines[-1] and cw + sp + ww > maxw: lines.append([]); cw = 0
        lines[-1].append(j); cw += (sp if len(lines[-1]) > 1 else 0) + ww
    lh = int(size * 1.42); y0 = cy - len(lines) * lh / 2 + lh / 2
    pos = {}
    for li, ln in enumerate(lines):
        tw = sum(font.getlength(words[j][0].replace('*', '')) for j in ln) + sp * (len(ln) - 1)
        x = 540 - tw / 2
        for j in ln:
            pos[j] = (x, y0 + li * lh); x += font.getlength(words[j][0].replace('*', '')) + sp
    VL[k] = (font, pos, y0 - lh / 2, y0 + (len(lines) - 0.5) * lh)
    return VL[k]

def draw_verse_card(fr, k, t, words, ref, size, cy):
    font, pos, ya, yb = verse_layout(words, size, cy)
    tl = t - SC[k]['t0']; a = ease_out(tl / 0.3)
    ov = Image.new('RGBA', fr.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    d.rounded_rectangle([70, ya - 120, 1010, yb + 60], 40, fill=(8, 8, 10, int(205 * a)), outline=(214, 24, 24, int(255 * a)), width=3)
    fr.alpha_composite(ov)
    paste_c(fr, chip(ref), 540, ya - 62, a)
    d = ImageDraw.Draw(fr)
    for j, (w, wi) in enumerate(words):
        u = t - ws(wi) + 0.03
        if u < 0: continue
        b = ease_out(u / 0.15); red = '*' in w; x, y = pos[j]
        col = (255, 60, 60, int(255 * b)) if red else (255, 255, 255, int(255 * b))
        d.text((x, y + 10 * (1 - b)), w.replace('*', ''), font=font, fill=col, anchor='lm')

# ================= referencia final e frase-tese =================
def draw_title(fr, k, t):
    tl = t - SC[k]['t0']
    paste_c(fr, chip('ABRA HOJE À NOITE'), 540, 600, ease_out(tl / 0.25))
    u = t - ws(237) + 0.05
    if u >= 0:
        im, _ = head_img('PROVÉRBIOS', 126); paste_c(fr, im, 540, 760, ease_out(u / 0.15), 0.7 + 0.3 * ease_back(u / 0.3))
    u2 = t - ws(239) + 0.05
    if u2 >= 0:
        im, _ = head_img('*14:31*', 240); paste_c(fr, im, 540, 990, ease_out(u2 / 0.12), 0.6 + 0.4 * ease_back(u2 / 0.3))

def draw_title2(fr, k, t):
    rows = [('A *MENTIRA*', 140, None, 760), ('PROTEGE', 140, 178, 930), ('*ELES.*', 210, 179, 1140)]
    for txt, size, wi, y in rows:
        t_in = SC[k]['t0'] if wi is None else ws(wi) - 0.04
        u = t - t_in
        if u < 0: continue
        im, _ = head_img(txt, size)
        paste_c(fr, im, 540, y, ease_out(u / 0.1), 0.62 + 0.38 * ease_back(u / 0.26))

def draw_hook(fr, k, t):
    for name, cx in (('JEFFREY EPSTEIN', 282), ('BILL GATES', 798)):
        paste_c(fr, chip(name), cx, 1375)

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
    # tranco do carimbo FALSO
    if k == 12 and 0 <= t - ws(161) < 0.12:
        bg = np.roll(bg, int(14 * (1 - (t - ws(161)) / 0.12)), axis=0)
    return bg

def frame(t):
    k = scene_at(t); sc = SC[k]
    bg = bg_frame(k, t)
    same = k > 0 and sc['kind'] == SC[k - 1]['kind'] and sc['kind'] in ('reel', 'email')
    if k > 0 and t - sc['t0'] < XF and sc['kind'] != 'outro' and not same:
        a = ease_io((t - sc['t0']) / XF)
        bg = cv2.addWeighted(bg_frame(k - 1, t), 1 - a, bg, a, 0)
    bg = fx(bg, k, t)
    fr = Image.fromarray(bg).convert('RGBA')
    kind = sc['kind']
    if kind == 'outro':
        draw_outro(fr, t - sc['t0'], sc['t1'] - sc['t0']); return fr
    fr.alpha_composite(GRAD)
    if kind == 'hook': draw_hook(fr, k, t)
    if kind == 'email':
        if sc.get('reply'):
            bottom = draw_email(fr, k, t, top=470, dim=0.55, reveal_all=True)
            draw_reply(fr, k, t, bottom + 26)
        else:
            draw_email(fr, k, t, top=600)
    if kind == 'verse': draw_verse_card(fr, k, t, V1, 'LUCAS 12:2-3 • JESUS', 56, 980)
    if kind == 'verse2': draw_verse_card(fr, k, t, V2, 'PROVÉRBIOS 14:31', 62, 1010)
    if kind == 'title': draw_title(fr, k, t)
    if kind == 'title2': draw_title2(fr, k, t)
    if kind == 'reel' and k >= 12:
        draw_stamp(fr, 'FALSO', 190, ws(161) - 0.04, t, 540, 960 if k == 12 else 960 + int(900 * min(max((t - ws(171)) / max(sc['t1'] - ws(171), 0.1), 0), 1) ** 2))
    if sc.get('stamp'):
        txt, size, wi = sc['stamp']; draw_stamp(fr, txt, size, ws(wi) - 0.04, t, 540, 1000)
    draw_head(fr, k, t)
    draw_caps(fr, k, t, {'reel': 1475, 'photocard': 1440, 'hook': 1440}.get(kind, 1390))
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
