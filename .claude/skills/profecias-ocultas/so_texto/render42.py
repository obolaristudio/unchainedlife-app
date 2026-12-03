# Video 42: so texto (sem narracao), imagens claras, cartoes pequenos, recibo "A CONTA",
# 2 versiculos no fechamento e encerramento simples (uma cor, so "Siga").
import os, sys, subprocess, math, json
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'v42')
W, H, FPS = 1080, 1920, 30
XF = 0.20  # crossfade
FI = '/usr/share/fonts/opentype/inter/'
FM = '/usr/share/fonts/truetype/jetbrains-mono/'
def F(name, size): return ImageFont.truetype(name, size)
F_TXT = F(FI + 'Inter-Bold.otf', 50)
F_ITA = F(FI + 'Inter-SemiBoldItalic.otf', 44)
F_TAG = F(FM + 'JetBrainsMono-ExtraBold.ttf', 25)
F_REF = F(FI + 'Inter-ExtraBold.otf', 28)
F_CHIP = F(FI + 'Inter-SemiBold.otf', 25)
INK = (20, 20, 22, 255); RED = (206, 38, 38, 255); WHITE = (255, 255, 255, 255)

# ---------------- roteiro (inicio, fim, tipo, imagem, texto, extras) ----------------
SC = [
 dict(t0=0.0,  t1=2.6,  img='copo',     txt='Qual é a coisa *mais perigosa* do mundo?', instant=True),
 dict(t0=2.6,  t1=4.4,  img='copo',     txt='Não é uma arma. Nem uma bomba.', zoom=(1.07, 1.13)),
 dict(t0=4.4,  t1=6.0,  img='brinde',   txt='É um *copo de bebida.*'),
 dict(t0=6.0,  t1=9.2,  img='globo',    txt='O álcool mata *2,6 milhões* de pessoas por ano.', chip='Fonte: OMS, relatório 2024'),
 dict(t0=9.2,  t1=13.8, kind='chart'),
 dict(t0=13.8, t1=16.4, img='multidao', txt='E mais de *2 bilhões* de pessoas bebem.', chip='Fonte: OMS'),
 dict(t0=16.4, t1=18.8, img='pessoa',   txt='Por que é tão *difícil parar?*'),
 dict(t0=18.8, t1=21.4, img='frasco',   txt='O álcool é uma *substância tóxica.*', chip='OMS: tóxico, psicoativo e causa dependência'),
 dict(t0=21.4, t1=24.4, img='fila',     txt='Seu fígado só dá conta de *1 dose por hora.*', chip='Média de um adulto'),
 dict(t0=24.4, t1=27.0, img='cabeca',   txt='O resto fica no sangue e *chega ao cérebro.*'),
 dict(t0=27.0, t1=29.4, img='freio',    txt='E afrouxa o *freio do cérebro.*'),
 dict(t0=29.4, t1=31.8, img='amigos',   txt='A timidez some. *Parece mágica.*'),
 dict(t0=31.8, t1=34.4, img='recibo',   txt='Mas a conta chega. *Em silêncio.*'),
 dict(t0=34.4, t1=37.0, img='dna',      txt='O corpo transforma o álcool em acetaldeído, que *danifica o DNA.*', tag='A CONTA · ITEM 1/4'),
 dict(t0=37.0, t1=39.6, img='corpo',    txt='Causa pelo menos *7 tipos de câncer.*', tag='A CONTA · ITEM 2/4', chip='Fonte: OMS'),
 dict(t0=39.6, t1=42.2, img='figados',  txt='Fígado: gordura, inflamação, *cicatriz.*', tag='A CONTA · ITEM 3/4'),
 dict(t0=42.2, t1=44.8, img='cerebros', txt='E o cérebro *perde volume.*', tag='A CONTA · ITEM 4/4', chip='Estudo UK Biobank, 2022'),
 dict(t0=44.8, t1=48.0, kind='receipt', img='recibo'),
 dict(t0=48.0, t1=50.8, img='ampulheta', txt='A coragem de uma noite custa *anos de saúde.*'),
 dict(t0=50.8, t1=54.8, img='biblia',   kind='verse', ref='PROVÉRBIOS 23:32',
      txt='“Pois ao cabo morderá como a cobra e picará como o basilisco.”'),
 dict(t0=54.8, t1=59.2, img='luz',      kind='verse', ref='EFÉSIOS 5:18',
      txt='“E não vos embriagueis com vinho, no qual há dissolução, mas enchei-vos do Espírito.”',
      help='Precisa de ajuda? CVV 188 · Alcoólicos Anônimos · CAPS AD (SUS)'),
 dict(t0=59.2, t1=62.0, kind='outro'),
]
VOZ = 'voz' in sys.argv
if VOZ:  # tempos das cenas = inicio de cada frase na narracao (tempos.json gerado por build42.py)
    TJ = json.load(open(f'{D}/tempos.json'))
    for k, sc in enumerate(SC):
        sc['t0'], sc['t1'], sc['sp'] = TJ['t0'][k], TJ['t1'][k], TJ['sp'][k]
    SC[0]['instant'] = True
    SC[17]['stamp'] = TJ['stamp']
END = SC[-1]['t1']

def ease_out(x): x = min(max(x, 0), 1); return 1 - (1 - x) ** 3
def ease_back(x):
    x = min(max(x, 0), 1); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2
def ease_io(x): x = min(max(x, 0), 1); return x * x * (3 - 2 * x)

# ---------------- fundos (imagens pre-escaladas, Ken Burns) ----------------
BG = {}
def load_bg(name, blur=False):
    key = (name, blur)
    if key in BG: return BG[key]
    im = cv2.cvtColor(cv2.imread(f'{D}/img/{name}.png'), cv2.COLOR_BGR2RGB)
    s = max(W / im.shape[1], H / im.shape[0]) * 1.0
    im = cv2.resize(im, (round(im.shape[1] * s), round(im.shape[0] * s)), interpolation=cv2.INTER_LANCZOS4)
    g = cv2.GaussianBlur(im, (0, 0), 1.2); im = cv2.addWeighted(im, 1.35, g, -0.35, 0)  # nitidez leve
    if blur:
        im = cv2.GaussianBlur(im, (0, 0), 22)
        im = (im.astype(np.float32) * 0.75 + 255 * 0.25).astype(np.uint8)
    BG[key] = im; return im

def bg_frame(k, t):
    sc = SC[k]
    if sc.get('kind') == 'chart':
        return np.full((H, W, 3), (247, 242, 235), np.uint8)
    if sc.get('kind') == 'outro':
        return np.full((H, W, 3), (198, 40, 40), np.uint8)
    im = load_bg(sc['img'], blur=sc.get('kind') == 'receipt')
    p = (t - sc['t0']) / (sc['t1'] - sc['t0'])
    z0, z1 = sc.get('zoom', (1.0, 1.07) if k % 2 == 0 else (1.07, 1.0))
    z = z0 + (z1 - z0) * ease_io(p) if sc.get('zoom') else z0 + (z1 - z0) * p
    dx = (12 if k % 3 == 0 else -12) * p
    ih, iw = im.shape[:2]
    M = np.float32([[z, 0, W / 2 - z * iw / 2 + dx], [0, z, H / 2 - z * ih / 2]])
    return cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)

# ---------------- cartao de texto ----------------
def parse(txt):
    out = []; red = False
    for w in txt.split(' '):
        st = w.startswith('*'); w2 = w.lstrip('*')
        if st: red = True
        en = w2.endswith('*') or w2.rstrip('.?!,:”').endswith('*')
        w3 = w2.replace('*', '')
        out.append((w3, red))
        if en: red = False
    return out

def rrect(size, r, fill):
    im = Image.new('RGBA', size, (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle([0, 0, size[0] - 1, size[1] - 1], r, fill=fill)
    return im

CARDS = {}
def build_card(k):
    if k in CARDS: return CARDS[k]
    sc = SC[k]; verse = sc.get('kind') == 'verse'
    font = F_ITA if verse else F_TXT
    lh = 58 if verse else 64
    maxw = 820
    toks = parse(sc['txt']); sp = font.getlength(' ')
    lines = [[]]; cw = 0
    for w, red in toks:
        wl = font.getlength(w)
        if lines[-1] and cw + sp + wl > maxw:
            lines.append([]); cw = 0
        cw += (sp if lines[-1] else 0) + wl; lines[-1].append((w, red, wl))
    lw = [sum(x[2] for x in L) + sp * (len(L) - 1) for L in lines]
    padx, pady = 38, 28
    tagf = F_REF if verse else F_TAG
    tag = sc.get('ref') if verse else sc.get('tag')
    tagh = 44 if tag else 0
    cwid = int(min(max(max(lw) + 2 * padx, (tagf.getlength(tag) + 2 * padx) if tag else 0), 960))
    chei = int(pady * 2 + tagh + lh * len(lines) - (lh - 52))
    card = rrect((cwid, chei), 30, (255, 255, 255, 240))
    d = ImageDraw.Draw(card)
    if tag:
        d.text((cwid / 2, pady + 12), tag, font=tagf, fill=RED, anchor='mm')
    words = []
    for li, L in enumerate(lines):
        x = (cwid - lw[li]) / 2; y = pady + tagh + li * lh
        for w, red, wl in L:
            spr = Image.new('RGBA', (int(wl) + 8, lh + 10), (0, 0, 0, 0))
            ImageDraw.Draw(spr).text((2, 2), w, font=font, fill=RED if red else INK)
            words.append((spr, int(x) - 2, int(y) - 2))
            x += wl + sp
    sh = Image.new('RGBA', (cwid + 80, chei + 80), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([40, 48, cwid + 40, chei + 48], 30, fill=(0, 0, 0, 70))
    sh = sh.filter(ImageFilter.GaussianBlur(16))
    CARDS[k] = (card, words, sh); return CARDS[k]

def chip_img(text, font=F_CHIP, bg=(18, 18, 20, 200), fg=WHITE, padx=22, h=50):
    w = int(font.getlength(text) + 2 * padx)
    im = rrect((w, h), h // 2, bg)
    ImageDraw.Draw(im).text((w / 2, h / 2 + 1), text, font=font, fill=fg, anchor='mm')
    return im
CHIPS = {}

def draw_card(fr, k, tl, dur, cy=1330):
    card, words, sh = build_card(k)
    if SC[k].get('instant'): tl = tl + 1.5; dur = dur + 1.5  # gancho ja completo no quadro 0
    a_in = ease_out(tl / 0.14); a_out = 1 - ease_out((tl - (dur - 0.14)) / 0.14)
    A = min(a_in, a_out)
    if A <= 0: return
    s = 0.9 + 0.1 * ease_back(tl / 0.24)
    c = card.copy()
    sp = SC[k].get('sp'); tot = sum(spr.width for spr, _, _ in words); acc = 0
    for i, (spr, x, y) in enumerate(words):
        if sp and not SC[k].get('instant'):
            wt = (tl - 0.02 - acc / tot * sp * 0.92) / 0.12; acc += spr.width
        else:
            wt = (tl - 0.08 - i * 0.055) / 0.14
        if wt <= 0: continue
        wa = ease_out(wt); spr2 = spr
        if wa < 1:
            spr2 = spr.copy(); al = np.array(spr2.getchannel('A'), np.float32) * wa
            spr2.putalpha(Image.fromarray(al.astype(np.uint8)))
        c.alpha_composite(spr2, (x, y + int(round(8 * (1 - wa)))))
    def put(im, cx, cyy, scale, alpha):
        if scale != 1: im = im.resize((max(1, int(im.width * scale)), max(1, int(im.height * scale))), Image.BILINEAR)
        if alpha < 1:
            im = im.copy(); im.putalpha(Image.fromarray((np.array(im.getchannel('A'), np.float32) * alpha).astype(np.uint8)))
        fr.alpha_composite(im, (int(cx - im.width / 2), int(cyy - im.height / 2)))
    put(sh, 540, cy, s, A)
    put(c, 540, cy, s, A)
    sc = SC[k]
    yb = cy + card.height / 2
    if sc.get('chip'):
        ch = CHIPS.setdefault(sc['chip'], chip_img(sc['chip']))
        ca = min(ease_out((tl - 0.45) / 0.2), a_out)
        if ca > 0: put(ch, 540, yb + 52 + 8 * (1 - ca), 1, ca)
    if sc.get('help'):
        ch = CHIPS.setdefault(sc['help'], chip_img(sc['help'], F(FI + 'Inter-SemiBold.otf', 24), h=48))
        ca = min(ease_out((tl - 0.9) / 0.25), a_out)
        if ca > 0: put(ch, 540, yb + 60, 1, ca)

# ---------------- grafico (dados reais) ----------------
F_CT = F(FI + 'Inter-ExtraBold.otf', 54); F_CS = F(FI + 'Inter-SemiBold.otf', 30)
F_CV = F(FI + 'Inter-ExtraBold.otf', 46); F_CL = F(FI + 'Inter-Bold.otf', 34)
F_SEG = F(FI + 'Inter-Bold.otf', 25); F_SRC = F(FI + 'Inter-Medium.otf', 22)
SEGS = [('Trânsito', 1.19, (60, 60, 64)), ('Homicídios', 0.46, (110, 110, 116)), ('Guerras', 0.20, (160, 160, 166)), ('Terrorismo', 0.008, (205, 205, 210))]
def draw_chart(fr, tl, dur):
    d = ImageDraw.Draw(fr)
    a = ease_out(tl / 0.25)
    col = lambda c: (*c[:3], int(255 * a))
    d.text((540, 300), 'Mortes por ano no mundo', font=F_CT, fill=col(INK), anchor='mm')
    d.text((540, 362), 'em milhões de pessoas', font=F_CS, fill=col((110, 110, 116)), anchor='mm')
    base, Hmax = 1130, 600; ppm = Hmax / 2.6
    # barra do alcool
    g1 = ease_out((tl - 0.25) / 0.9); h1 = 2.6 * ppm * g1
    x0, x1 = 200, 450
    if h1 > 1: d.rounded_rectangle([x0, base - h1, x1, base], 18, fill=RED)
    if g1 > 0.05:
        d.text(((x0 + x1) / 2, base - h1 - 40), f'{2.6 * g1:.1f}'.replace('.', ',') + ' mi', font=F_CV, fill=(206, 38, 38, int(255 * min(1, g1 * 2))), anchor='mm')
    d.text(((x0 + x1) / 2, base + 42), 'Álcool', font=F_CL, fill=col(INK), anchor='mm')
    # barra empilhada
    x0, x1 = 630, 880; y = base; tot = 0
    for i, (nm, v, c) in enumerate(SEGS):
        g = ease_out((tl - 0.9 - i * 0.28) / 0.35)
        if g <= 0: break
        hh = max(v * ppm * g, 3 if v < 0.05 else 0)
        d.rectangle([x0, y - hh, x1, y], fill=(*c, 255))
        if v >= 0.2 and g > 0.6:
            d.text(((x0 + x1) / 2, y - hh / 2), f'{nm} {str(v).replace(".", ",")}', font=F_SEG,
                   fill=(255, 255, 255, int(255 * min(1, (g - 0.6) * 3))) if v > 0.3 else (30, 30, 32, int(255 * min(1, (g - 0.6) * 3))), anchor='mm')
        y -= hh; tot += v * g
    gs = ease_out((tl - 2.1) / 0.3)
    if gs > 0:
        d.text(((x0 + x1) / 2, y - 76), '≈1,9 mi', font=F_CV, fill=(60, 60, 64, int(255 * gs)), anchor='mm')
        d.text(((x0 + x1) / 2, y - 30), '+ terrorismo 0,008', font=F_SEG, fill=(110, 110, 116, int(255 * gs)), anchor='mm')
    d.text(((x0 + x1) / 2, base + 42), 'Os 4 somados', font=F_CL, fill=col(INK), anchor='mm')
    d.line([150, base, 930, base], fill=col((40, 40, 44)), width=3)
    d.text((540, 1240), 'Fontes: OMS 2024 (álcool, dados de 2019) · OMS 2023 (trânsito)', font=F_SRC, fill=col((120, 120, 126)), anchor='mm')
    d.text((540, 1274), 'UNODC (homicídios) · UCDP (guerras) · GTI 2024 (terrorismo)', font=F_SRC, fill=col((120, 120, 126)), anchor='mm')

# ---------------- recibo "A CONTA" ----------------
F_RH = F(FM + 'JetBrainsMono-ExtraBold.ttf', 40); F_RL = F(FM + 'JetBrainsMono-Bold.ttf', 33)
F_RS = F(FM + 'JetBrainsMono-Medium.ttf', 24)
RL = [('h', 'A CONTA DO ÁLCOOL'), ('s', '- ' * 15), ('l', 'DNA danificado ......... ✓'), ('l', 'Câncer (7 tipos) ....... ✓'),
      ('l', 'Fígado com cicatriz .... ✓'), ('l', 'Cérebro menor .......... ✓'), ('s', '- ' * 15), ('r', 'DOSE SEGURA ...... NENHUMA'),
      ('m', 'OMS, 2023')]
RW = 780
def build_receipt():
    ys = []; y = 70
    for kind, _ in RL:
        ys.append(y); y += {'h': 78, 's': 50, 'l': 62, 'r': 74, 'm': 50}[kind]
    rh = y + 60
    paper = Image.new('RGBA', (RW, rh), (0, 0, 0, 0))
    pd = ImageDraw.Draw(paper)
    pd.rectangle([0, 0, RW, rh - 22], fill=(255, 253, 247, 255))
    zz = [(0, rh - 22)] + [(x, rh - 22 + (22 if (x // 26) % 2 else 0)) for x in range(0, RW + 26, 26)] + [(RW, rh - 22)]
    pd.polygon(zz, fill=(255, 253, 247, 255))
    sprites = []
    for (kind, txt), y in zip(RL, ys):
        f = {'h': F_RH, 's': F_RL, 'l': F_RL, 'r': F_RH, 'm': F_RS}[kind]
        fill = RED if kind == 'r' else ((120, 120, 120, 255) if kind in 'sm' else INK)
        spr = Image.new('RGBA', (RW, 70), (0, 0, 0, 0))
        ImageDraw.Draw(spr).text((RW / 2, 35), txt.strip() if kind == 's' else txt, font=f, fill=fill, anchor='mm')
        sprites.append((spr, y - 35 + 30))
    sh = Image.new('RGBA', (RW + 100, rh + 100), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle([50, 62, RW + 50, rh + 50], fill=(0, 0, 0, 80)); sh = sh.filter(ImageFilter.GaussianBlur(20))
    st = Image.new('RGBA', (600, 170), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
    sd.rounded_rectangle([8, 8, 592, 162], 18, outline=RED, width=9)
    sd.text((300, 86), 'QUEM PAGA É VOCÊ', font=F(FI + 'Inter-Black.otf', 52), fill=RED, anchor='mm')
    st = st.rotate(-11, expand=True, resample=Image.BICUBIC)
    return paper, sprites, sh, st
REC = None
def draw_receipt(fr, tl, dur):
    global REC
    if REC is None: REC = build_receipt()
    paper, sprites, sh, st = REC
    top_final = 1020 - paper.height // 2 - 120
    y0 = -paper.height + (top_final + paper.height) * ease_out(tl / 0.55)
    a_out = 1 - ease_out((tl - (dur - 0.15)) / 0.15)
    p = paper.copy()
    for i, (spr, y) in enumerate(sprites):
        if tl > 0.45 + i * 0.17: p.alpha_composite(spr, (0, y))
    if a_out < 1:
        for im in (p,):
            im.putalpha(Image.fromarray((np.array(im.getchannel('A'), np.float32) * a_out).astype(np.uint8)))
    fr.alpha_composite(sh, (int(540 - sh.width / 2), int(y0 - 50 + 12)))
    fr.alpha_composite(p, (int(540 - RW / 2), int(y0)))
    ts = tl - SC[17].get('stamp', 2.2)
    if ts > 0:
        g = ease_out(ts / 0.18); sc = 1.5 - 0.5 * g
        im = st.resize((int(st.width * sc), int(st.height * sc)), Image.BILINEAR)
        al = min(g, a_out)
        im.putalpha(Image.fromarray((np.array(im.getchannel('A'), np.float32) * al).astype(np.uint8)))
        fr.alpha_composite(im, (int(540 - im.width / 2), int(y0 + paper.height + 120 - im.height / 2)))

# ---------------- encerramento: uma cor, so "Siga" ----------------
F_O1 = F(FI + 'Inter-ExtraBold.otf', 64); F_O2 = F(FI + 'Inter-Bold.otf', 46); F_O0 = F(FI + 'Inter-SemiBold.otf', 38)
TAP = 1.15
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

# ---------------- render ----------------
def scene_at(t):
    for k, sc in enumerate(SC):
        if sc['t0'] <= t < sc['t1']: return k
    return len(SC) - 1

def overlays(fr, k, t):
    sc = SC[k]; tl = t - sc['t0']; dur = sc['t1'] - sc['t0']
    kind = sc.get('kind')
    if kind == 'chart':
        draw_chart(fr, tl, dur); dl = 0.1 if VOZ else 2.3; draw_card(fr, k, tl - dl, dur - dl, cy=1440)
    elif kind == 'receipt': draw_receipt(fr, tl, dur)
    elif kind == 'outro': draw_outro(fr, tl, dur)
    else: draw_card(fr, k, tl, dur, cy=1250 if kind == 'verse' else 1330)

SC[4]['txt'] = 'Mais que *trânsito, homicídios, guerras e terrorismo* somados.'

def render(path, t_list=None):
    if t_list is not None:
        for t in t_list:
            fr = frame(t); fr.convert('RGB').save(f'{D}/chk/f_{t:05.2f}.jpg', quality=88)
        return
    n = int(round(END * FPS))
    p = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
                          '-i', '-', '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', path], stdin=subprocess.PIPE)
    for i in range(n):
        p.stdin.write(frame(i / FPS).convert('RGB').tobytes())
        if i % 150 == 0: print('frame', i, '/', n, flush=True)
    p.stdin.close(); p.wait(); print('ok', path)

def frame(t):
    k = scene_at(t); sc = SC[k]
    bg = bg_frame(k, t)
    if k > 0 and t - sc['t0'] < XF:
        a = ease_io((t - sc['t0']) / XF)
        bg = cv2.addWeighted(bg_frame(k - 1, t), 1 - a, bg, a, 0)
    fr = Image.fromarray(bg).convert('RGBA')
    overlays(fr, k, t)
    return fr

if __name__ == '__main__':
    os.makedirs(f'{D}/chk', exist_ok=True)
    if 'test' in sys.argv:
        render(None, [float(x) for x in sys.argv if x.replace('.', '').isdigit()])
    else:
        render(f'{D}/base_voz.mp4' if VOZ else f'{D}/base.mp4')
