import json, re, subprocess, sys, math, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
V = sys.argv[1]; C = json.load(open(f'{V}/cfg.json')); os.chdir(V)
LIME = (203, 239, 75); INK = (20, 20, 20); CREAM = (242, 239, 230); RED = (217, 80, 63); OFF = (251, 250, 246); BLUE = (61, 123, 255); ORANGE = (255, 138, 61); VIOLET = (123, 92, 255)
COL = {'lime': LIME, 'red': RED, 'blue': BLUE, 'orange': ORANGE, 'violet': VIOLET, 'ink': INK}
FB = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'; FS = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'; FM = '/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf'
def F(p, s): return ImageFont.truetype(p, s)
T = C['T']; FPS = 30; N = int(T * FPS)
# ---------- words / captions
W = json.load(open('words.json'))
for k, v in C.get('fix', {}).items():
    for w in W:
        if w['w'] == k: w['w'] = v
W = [w for w in W if w['w']]
groups = []; cur = []
for w in W:
    cur.append(w)
    if len(cur) == 3 or re.search(r'[,.?!:]$', w['w']): groups.append(cur); cur = []
if cur: groups.append(cur)
KEY = set(k.lower() for k in C.get('keys', []))
# ---------- background scenes
SC = C['scenes']
if not os.path.exists('bg.mp4') or '--bg' in sys.argv:
    parts = []
    for i, (a, clip, off) in enumerate(SC):
        b = SC[i + 1][0] if i + 1 < len(SC) else T
        d = round(b - a, 3); n = int(round(d * FPS)) + 2
        src = f'../stock/{clip}.mp4'
        z = f"if(lt(on,10),1.22-0.22*on/10,1+0.0012*(on-10))"
        fc = (f"[0:v]setpts=PTS-STARTPTS,fps=30,split[a][b];"
              f"[a]scale=1080:1100:force_original_aspect_ratio=increase,crop=1080:1100,zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1100:fps=30,eq=saturation=1.08:contrast=1.04,setsar=1[p];"
              f"[b]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:3,eq=brightness=-0.25:saturation=0.7,setsar=1[bg];[bg][p]overlay=0:420,format=yuv420p")
        # loop short clips
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-stream_loop', '3', '-ss', str(off), '-i', src, '-t', str(d), '-filter_complex', fc, '-an', '-r', '30', '-c:v', 'libx264', '-crf', '17', '-preset', 'veryfast', f'sc_{i:02d}.mp4'], check=True)
        parts.append(f'sc_{i:02d}.mp4')
    open('list.txt', 'w').write(''.join(f"file '{p}'\n" for p in parts))
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'concat', '-i', 'list.txt', '-c', 'copy', 'bg.mp4'], check=True)
    print('bg ok')
# ---------- static pieces
def wrap(d, text, font, maxw):
    lines = []; cur = ''
    for word in text.split():
        t = (cur + ' ' + word).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else: lines.append(cur); cur = word
    lines.append(cur); return lines
def card(text, size=46, fg=INK, bg=OFF, border=INK, hl=None, maxw=900, pad=(30, 16), radius=20, shadow=True, font=FB):
    f = F(font, size); tmp = ImageDraw.Draw(Image.new('RGBA', (10, 10)))
    lines = wrap(tmp, text, f, maxw)
    lh = int(size * 1.18); w = int(max(tmp.textlength(l.replace('*', ''), font=f) for l in lines)) + pad[0] * 2; h = lh * len(lines) + pad[1] * 2
    im = Image.new('RGBA', (w + 14, h + 14), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if shadow: d.rounded_rectangle((10, 10, w + 10, h + 10), radius, fill=INK)
    d.rounded_rectangle((0, 0, w, h), radius, fill=bg, outline=border, width=5)
    for li, l in enumerate(lines):
        x = pad[0]; y = pad[1] + li * lh
        on = False
        for seg in re.split(r'(\*)', l):
            if seg == '*': on = not on; continue
            if not seg: continue
            if on and hl:
                tw = d.textlength(seg, font=f); d.rounded_rectangle((x - 6, y + 2, x + tw + 6, y + lh - 2), 8, fill=hl)
            d.text((x, y), seg, font=f, fill=fg); x += d.textlength(seg, font=f)
    return im
def head(l1, l2, sub):
    f1 = F(FB, 78); f3 = F(FS, 40)
    im = Image.new('RGBA', (1080, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    y = 20
    for l, col in ((l1, (255, 255, 255)), (l2, LIME)):
        if not l: continue
        tw = d.textlength(l, font=f1)
        if tw > 1000: f1 = F(FB, int(78 * 1000 / tw)); tw = d.textlength(l, font=f1)
        d.text(((1080 - tw) / 2 + 4, y + 5), l, font=f1, fill=(0, 0, 0, 200)); d.text(((1080 - tw) / 2, y), l, font=f1, fill=col); y += 88
    if sub:
        tw = d.textlength(sub, font=f3); d.text(((1080 - tw) / 2, y + 8), sub, font=f3, fill=CREAM)
    return im
def stamp(text, col):
    f = F(FB, 120); tmp = ImageDraw.Draw(Image.new('RGBA', (10, 10)))
    lines = text.split('|'); w = int(max(tmp.textlength(l, font=f) for l in lines)) + 90; h = 140 * len(lines) + 40
    im = Image.new('RGBA', (w + 20, h + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((14, 14, w + 14, h + 14), 26, fill=INK); d.rounded_rectangle((0, 0, w, h), 26, fill=col, outline=INK, width=8)
    for i, l in enumerate(lines):
        tw = d.textlength(l, font=f); d.text(((w - tw) / 2, 18 + i * 140), l, font=f, fill=INK if col != RED else (255, 255, 255))
    return im.rotate(4, expand=True, resample=Image.BICUBIC)
base = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); bd = ImageDraw.Draw(base)
bd.rectangle((0, 0, 1080, 118), fill=(43, 43, 43, 235))
fm = F(FM, 26); bd.ellipse((48, 46, 70, 68), fill=LIME); bd.text((84, 42), 'OBOLARI ACADEMY', font=fm, fill=(255, 255, 255))
tag = C['tag']; tw = bd.textlength(tag, font=fm); bd.text((1032 - tw, 42), tag, font=fm, fill=LIME)
bd.rectangle((0, 1520, 1080, 1920), fill=(0, 0, 0, 120))
ff = F(FS, 21); foot = 'CONTEÚDO EDUCATIVO · NÃO É RECOMENDAÇÃO MÉDICA NEM SUGESTÃO DE USO'; tw = bd.textlength(foot, font=ff); bd.text(((1080 - tw) / 2, 1846), foot, font=ff, fill=(255, 255, 255, 190))
bd.rectangle((0, 118, 1080, 420), fill=(0, 0, 0, 110))
HEADS = [(a, b, head(*t)) for a, b, *t in C['heads']]
PILLS = [(a, b, y, card(t, size=44, hl=COL.get(c, LIME), bg=OFF)) for a, b, y, t, c in C['pills']]
STAMPS = [(a, b, stamp(t, COL[c])) for a, b, t, c in C['stamps']]
fcnt = F(FB, 190)
CAPF = F(FB, 62)
def ease(x): x = max(0, min(1, x)); return 1 - (1 - x) ** 3
def back(x):
    x = max(0, min(1, x)); c1 = 1.9; c3 = c1 + 1; return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2
def paste_scaled(fr, im, cx, cy, s, alpha=1.0):
    if s <= 0.02 or alpha <= 0.02: return
    w, h = im.size; nw, nh = max(1, int(w * s)), max(1, int(h * s))
    im2 = im.resize((nw, nh), Image.BILINEAR) if s != 1 else im
    if alpha < 1: a = im2.getchannel('A').point(lambda p: int(p * alpha)); im2 = im2.copy(); im2.putalpha(a)
    fr.alpha_composite(im2, (int(cx - nw / 2), int(cy - nh / 2)))
capcache = {}
def capimg(gi, act):
    k = (gi, act)
    if k in capcache: return capcache[k]
    g = groups[gi]; d = ImageDraw.Draw(Image.new('RGBA', (10, 10)))
    words = [w['w'] for w in g]; sp = 18
    ws = [d.textlength(w, font=CAPF) for w in words]; tot = sum(ws) + sp * (len(ws) - 1)
    sc = min(1, 960 / tot) if tot > 0 else 1
    im = Image.new('RGBA', (1080, 130), (0, 0, 0, 0)); dd = ImageDraw.Draw(im)
    f = CAPF if sc == 1 else F(FB, int(62 * sc)); ws = [dd.textlength(w, font=f) for w in words]; tot = sum(ws) + sp * (len(ws) - 1)
    x = (1080 - tot) / 2
    dd.rounded_rectangle((x - 26, 10, x + tot + 26, 118), 22, fill=OFF, outline=INK, width=5)
    for j, w in enumerate(words):
        if j == act: dd.rounded_rectangle((x - 8, 20, x + ws[j] + 8, 108), 14, fill=LIME)
        col = RED if (w.lower().strip(',.?!:') in KEY and j != act) else INK
        dd.text((x, 26), w, font=f, fill=col); x += ws[j] + sp
    capcache[k] = im; return im
CNT = C.get('counters', [])
CTA = C.get('cta')
ctaimg = card(CTA[1], size=56, bg=LIME, hl=None, pad=(40, 20), radius=40) if CTA else None
cuts = [s[0] for s in SC[1:]]
p = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-i', 'bg.mp4', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', '1080x1920', '-r', '30', '-i', '-',
                      '-filter_complex', '[0:v][1:v]overlay=0:0:shortest=1,format=yuv420p', '-c:v', 'libx264', '-crf', '20', '-preset', 'veryfast', '-r', '30', 'vid.mp4'], stdin=subprocess.PIPE)
for n in range(N):
    t = n / FPS; fr = base.copy()
    for a, b, im in HEADS:
        if a <= t < b:
            k = ease((t - a) / 0.3); fr.alpha_composite(im, (0, 128 + int(30 * (1 - k)))) if k >= 1 else paste_scaled(fr, im, 540, 278 + int(30 * (1 - k)), 1, k)
    for a, b, y, im in PILLS:
        if a <= t < b:
            k = back((t - a) / 0.35); paste_scaled(fr, im, 540 + int(260 * (1 - min(1, (t - a) / 0.35))), y, 1, min(1, (t - a) / 0.15))
    for a, b, fr0, to, pre, suf, y, colr in CNT:
        if a <= t < b:
            k = ease((t - a) / max(0.01, (b - a) * 0.55)); val = int(round(fr0 + (to - fr0) * k))
            s = f'{pre}{val}{suf}'; d = ImageDraw.Draw(fr); tw = d.textlength(s, font=fcnt)
            d.text(((1080 - tw) / 2 + 8, y + 8), s, font=fcnt, fill=INK); d.text(((1080 - tw) / 2, y), s, font=fcnt, fill=COL[colr])
    for a, b, im in STAMPS:
        if a <= t < b:
            x = (t - a) / 0.22; s = 2.6 - 1.6 * ease(x) if x < 1 else 1.0
            paste_scaled(fr, im, 540, 900, s, min(1, x * 1.5))
    if CTA and t >= CTA[0]:
        x = (t - CTA[0]); s = back(x / 0.4) * (1 + 0.04 * math.sin(x * 6))
        paste_scaled(fr, ctaimg, 540, 1330, s)
    for gi, g in enumerate(groups):
        a = g[0]['s']; b = groups[gi + 1][0]['s'] if gi + 1 < len(groups) else T
        if a <= t < b:
            act = 0
            for j, w in enumerate(g):
                if t >= w['s']: act = j
            fr.alpha_composite(capimg(gi, act), (0, 1560)); break
    # flashes
    fl = 0
    for c in cuts:
        if 0 <= t - c < 0.15: fl = max(fl, 0.22 * (1 - (t - c) / 0.15))
    for a, b, im in STAMPS:
        if 0 <= t - a < 0.25: fl = max(fl, 0.6 * (1 - (t - a) / 0.25))
    if fl > 0: fr.alpha_composite(Image.new('RGBA', (1080, 1920), (255, 255, 255, int(255 * fl))))
    p.stdin.write(fr.tobytes())
p.stdin.close(); p.wait(); print('vid ok')
# ---------- audio
SFX = '/home/user/unchainedlife-app/brand/sfx-earshot/'; S2 = '/home/user/unchainedlife-app/brand/sfx/'
cues = []
wh = C['sfx']['whoosh']
for i, c in enumerate(cuts): cues.append((c - 0.12, SFX + wh[i % len(wh)], 0.16))
for a, b, y, im in PILLS: cues.append((a, S2 + 'ding.mp3', 0.22))
for a, b, im in STAMPS: cues.append((a - 0.05, SFX + C['sfx']['hit'], 0.5))
for r in C['sfx'].get('riser', []): cues.append((r[0], SFX + r[1], 0.25))
ins = ['-i', '../' + V + '/voice.wav', '-ss', str(C['music_off']), '-i', '../music.mp3']
fl = []
for i, (t0, f, v) in enumerate(cues):
    ins += ['-i', f]; ms = max(0, int(t0 * 1000)); fl.append(f'[{i + 2}:a]volume={v},adelay={ms}|{ms}[s{i}]')
mix = ''.join(f'[s{i}]' for i in range(len(cues)))
fc = ';'.join(fl) + (';' if fl else '') + \
     f"[0:a]asplit=2[v1][v2];[1:a]volume=0.16,afade=t=in:d=1.5,afade=t=out:st={T - 2}:d=2,atrim=0:{T}[m];[m][v2]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=300[md];" \
     f"[v1][md]{mix}amix=inputs={len(cues) + 2}:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11[a]"
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y'] + ins + ['-filter_complex', fc, '-map', '[a]', '-ar', '48000', '-c:a', 'pcm_s16le', 'mix.wav'], check=True)
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', 'vid.mp4', '-i', 'mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', 'final.mp4'], check=True)
print('final ok')
