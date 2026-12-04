"""Composite the Reel: behind-head words, globe on the hand, captions, punch-ins.
usage: compose.py SRC WORKDIR OUT_SILENT_MP4 [--frames a,b,c --still-dir DIR]
"""
import sys, json, math, subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

SRC, WORK, OUT = sys.argv[1:4]
STILLS = None
if "--frames" in sys.argv:
    STILLS = [int(x) for x in sys.argv[sys.argv.index("--frames") + 1].split(",")]
    STILL_DIR = sys.argv[sys.argv.index("--still-dir") + 1]

W, H, FPS = 1080, 1920, 30
LIME = (203, 239, 75)
BRIC = "/mnt/skills/examples/canvas-design/canvas-fonts/BricolageGrotesque-Bold.ttf"
INTER = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
GLOBE_DIR = f"{WORK}/../globe/frames"

def ease_out_back(x, s=1.70158):
    x = min(max(x, 0), 1) - 1
    return 1 + (s + 1) * x ** 3 + s * x ** 2

def ease_io(x):
    x = min(max(x, 0), 1)
    return 0.5 - 0.5 * math.cos(math.pi * x)

# ---------------- words / captions ----------------
words = json.load(open(f"{WORK}/words.json"))
for w in words:
    if w["w"].lower().startswith("albolari"):
        w["w"] = "Obolari"
words[0]["s"] = 0.25  # whisper starts at 0.0; first word is audible ~0.25s
KEY = {"inteligência", "artificial", "artificial,", "artificial.", "globo", "terrestre,", "mão.", "Obolari", "mundo", "globalizado."}

# group into <=3 words, break at punctuation / pauses
groups, cur = [], []
for i, w in enumerate(words):
    cur.append(w)
    nxt = words[i + 1] if i + 1 < len(words) else None
    brk = len(cur) == 3 or w["w"][-1] in ",.?!" or (nxt and nxt["s"] - w["e"] > 0.35) or nxt is None
    if brk:
        groups.append(cur); cur = []
for gi, g in enumerate(groups):
    g_end = groups[gi + 1][0]["s"] if gi + 1 < len(groups) else g[-1]["e"] + 0.6
    for w in g:
        w["g_end"] = min(g_end, g[-1]["e"] + 0.7)

# behind-head words: (start, end, text, color, mask range)
BIG = [
    (2.54, 6.6, "IA", (255, 255, 255)),
    (31.56, 36.2, "OBOLARI", LIME),
]
HIDE_CAPTION_WORDS = {"Obolari"}

def big_active(t):
    for s, e, txt, col in BIG:
        if s - 0.02 <= t <= e:
            return (s, e, txt, col)
    return None

cap_font = ImageFont.truetype(INTER, 74)

def draw_captions(img, t):
    g = None
    for grp in groups:
        if grp[0]["s"] - 0.03 <= t < grp[0]["g_end"]:
            g = grp
    if not g:
        return
    shown = [w for w in g if w["s"] - 0.03 <= t and w["w"] not in HIDE_CAPTION_WORDS]
    if not shown:
        return
    ba = big_active(t)
    y_c = int(H * (0.205 if not ba else (0.685 if ba[2] == "IA" else 0.125)))
    d = ImageDraw.Draw(img)
    texts = [w["w"].rstrip(",.") for w in g if w["w"] not in HIDE_CAPTION_WORDS]
    full = " ".join(texts)
    tw = d.textlength(full, font=cap_font)
    max_w = W * 0.82
    lines = [texts]
    if tw > max_w and len(texts) > 1:
        lines = [texts[:-1], texts[-1:]] if len(texts) == 2 else [texts[:2], texts[2:]]
    shadow = Image.new("RGBA", img.size, (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    txt_layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    td = ImageDraw.Draw(txt_layer)
    lh = 88
    y0 = y_c - lh * len(lines) // 2
    k = 0
    for li, line in enumerate(lines):
        lw = d.textlength(" ".join(line), font=cap_font)
        x = (W - lw) / 2
        y = y0 + li * lh
        for word in line:
            wobj = [w for w in g if w["w"] not in HIDE_CAPTION_WORDS][k]; k += 1
            ww = d.textlength(word, font=cap_font)
            if wobj["s"] - 0.03 <= t:
                age = t - wobj["s"]
                pop = ease_out_back(age / 0.16)
                a = int(255 * min(1, max(0, age / 0.06 + 0.4)))
                col = LIME if wobj["w"] in KEY else (255, 255, 255)
                dy = int((1 - pop) * 14)
                sd.text((x + 3, y + dy + 5), word, font=cap_font, fill=(0, 0, 0, int(a * 0.75)))
                td.text((x, y + dy), word, font=cap_font, fill=(*col, a))
            x += ww + d.textlength(" ", font=cap_font)
    shadow = shadow.filter(ImageFilter.GaussianBlur(7))
    img.alpha_composite(shadow)
    img.alpha_composite(txt_layer)

# ---------------- behind-head word ----------------
big_cache = {}
def big_layer(txt, col):
    if txt in big_cache:
        return big_cache[txt]
    target_w = W * (0.62 if len(txt) <= 3 else 0.86)
    size = 400
    f = ImageFont.truetype(BRIC, size)
    tw = f.getlength(txt)
    size = int(size * target_w / tw)
    f = ImageFont.truetype(BRIC, size)
    bbox = f.getbbox(txt)
    lay = Image.new("RGBA", (W, bbox[3] - bbox[1] + 40), (0, 0, 0, 0))
    ImageDraw.Draw(lay).text(((W - (bbox[2] - bbox[0])) / 2 - bbox[0], 20 - bbox[1]), txt, font=f, fill=(*col, 255))
    big_cache[txt] = lay
    return lay

def head_top(mask):
    c = mask[:, int(W * 0.3):int(W * 0.7)]
    ys = np.where(c.max(1) > 128)[0]
    return int(ys.min()) if len(ys) else int(H * 0.3)

# per-segment stable head top (median) so the word doesn't jitter
seg_head = {}
for s, e, txt, col in BIG:
    tops = []
    for f in range(int(s * FPS), int(e * FPS) + 1, 5):
        m = cv2.imread(f"{WORK}/mask/m_{f:04d}.png", 0)
        if m is not None:
            tops.append(head_top(m))
    seg_head[txt] = int(np.median(tops))

def load_mask(f):
    m = cv2.imread(f"{WORK}/mask/m_{f:04d}.png", 0)
    if m is None:
        return None
    m = cv2.GaussianBlur(m, (0, 0), 2.0)
    return m.astype(np.float32) / 255

# ---------------- hand track / globe ----------------
hd = json.load(open(f"{WORK}/hand.json"))
tr = {r["f"]: r for r in hd["frames"] if r["x"] is not None}
fs = sorted(tr)
arr = np.array([[tr[f]["x"], tr[f]["y"], tr[f]["span"]] for f in fs])
# fill + smooth (gaussian, sigma 3 frames) to kill landmark jitter
full_f = np.arange(fs[0], fs[-1] + 1)
filled = np.stack([np.interp(full_f, fs, arr[:, i]) for i in range(3)], 1)
k = cv2.getGaussianKernel(19, 3.0).ravel()
pad = np.pad(filled, ((9, 9), (0, 0)), mode="edge")
smooth = np.stack([np.convolve(pad[:, i], k, mode="valid") for i in range(3)], 1)
span_med = float(np.median(smooth[:, 2]))
HAND = {int(f): smooth[i] for i, f in enumerate(full_f)}

G_IN, G_OUT = 14.20, 24.62   # globe appears on "isso aqui ó", leaves after "na minha mão."
globe_frames = None
def globe_rgba(i):
    global globe_frames
    if globe_frames is None:
        import glob
        globe_frames = sorted(glob.glob(f"{GLOBE_DIR}/g_*.png"))
    im = cv2.imread(globe_frames[i % len(globe_frames)], cv2.IMREAD_UNCHANGED)
    return im  # BGRA 640x640, disc radius ~250

def paste_rgba(dst, src_bgra, cx, cy):
    h, w = src_bgra.shape[:2]
    x0, y0 = int(round(cx - w / 2)), int(round(cy - h / 2))
    xa, ya, xb, yb = max(x0, 0), max(y0, 0), min(x0 + w, W), min(y0 + h, H)
    if xa >= xb or ya >= yb:
        return
    s = src_bgra[ya - y0:yb - y0, xa - x0:xb - x0].astype(np.float32)
    a = s[..., 3:4] / 255
    d = dst[ya:yb, xa:xb]
    dst[ya:yb, xa:xb] = d * (1 - a) + s[..., :3] * a

def add_glow(dst, cx, cy, rx, ry, color_bgr, strength):
    yy, xx = np.ogrid[:H, :W]
    y0, y1 = int(max(cy - ry * 3, 0)), int(min(cy + ry * 3, H))
    x0, x1 = int(max(cx - rx * 3, 0)), int(min(cx + rx * 3, W))
    if y0 >= y1 or x0 >= x1:
        return
    yy = np.arange(y0, y1)[:, None]; xx = np.arange(x0, x1)[None, :]
    g = np.exp(-(((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2))[..., None] * strength
    region = dst[y0:y1, x0:x1]
    dst[y0:y1, x0:x1] = 255 - (255 - region) * (1 - g * np.array(color_bgr, np.float32) / 255)  # screen blend

def draw_globe(frame, f, t):
    if not (G_IN <= t <= G_OUT + 0.4) or f not in HAND:
        return
    px, py, sp = HAND[f]
    sp = 0.5 * sp + 0.5 * span_med  # keep size steady
    R = 0.92 * sp                    # disc radius in px
    # appear / disappear
    if t < G_IN + 0.5:
        sc = ease_out_back((t - G_IN) / 0.45, 2.2)
    elif t > G_OUT:
        sc = 1 - ease_io((t - G_OUT) / 0.4)
    else:
        sc = 1.0
    if sc <= 0.01:
        return
    bob = 10 * math.sin(2 * math.pi * (t - G_IN) / 2.4)
    cx = px + 0.05 * sp
    cy = py - R * sc - 0.55 * sp + bob
    # light the palm (globe glow falling on the hand)
    add_glow(frame, px, py - 0.15 * sp, 1.05 * sp, 0.5 * sp, (255, 190, 120), 0.32 * min(sc, 1))
    gi = int(round((t - G_IN) * FPS))
    g = globe_rgba(gi + 70)
    scale = (R * sc) / 250.0
    g = cv2.resize(g, None, fx=scale, fy=scale, interpolation=cv2.INTER_AREA if scale < 1 else cv2.INTER_CUBIC)
    # soft outer glow behind globe
    add_glow(frame, cx, cy, R * sc * 1.25, R * sc * 1.25, (255, 170, 90), 0.22 * min(sc, 1))
    paste_rgba(frame, g, cx, cy)
    # entry flash
    if t < G_IN + 0.35:
        fl = 1 - (t - G_IN) / 0.35
        add_glow(frame, cx, cy, R * 1.6, R * 1.6, (255, 240, 220), 0.6 * fl)

# ---------------- punch-ins ----------------
def zoom_at(t):
    z = 1.0
    for s, amt in [(2.54, 0.09), (31.56, 0.08)]:         # snap zooms
        if s <= t < s + 1.6:
            x = t - s
            z += amt * (ease_out_back(x / 0.15) if x < 0.15 else 1 - ease_io((x - 0.9) / 0.7) if x > 0.9 else 1)
    if 16.45 <= t < 20.4:                                  # slow push on "globo terrestre"
        x = t - 16.45
        z += 0.05 * (ease_io(x / 1.2) if x < 3.2 else 1 - ease_io((x - 3.2) / 0.75))
    return z

def apply_zoom(img, z, cy_frac=0.42):
    if z <= 1.0005:
        return img
    M = np.float32([[z, 0, (1 - z) * W / 2], [0, z, (1 - z) * H * cy_frac]])
    return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)

# ---------------- end card ----------------
END_T = 36.0
handle_font = ImageFont.truetype(INTER, 58)
def draw_endcard(img, t):
    if t < END_T:
        return
    a = ease_out_back((t - END_T) / 0.35)
    txt = "@obolari_academy"
    d = ImageDraw.Draw(img)
    tw = d.textlength(txt, font=handle_font)
    pw, ph = tw + 90, 104
    cx, cy = W / 2, H * 0.205 + (1 - a) * 40
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(lay)
    ld.rounded_rectangle([cx - pw / 2 + 8, cy - ph / 2 + 8, cx + pw / 2 + 8, cy + ph / 2 + 8], 52, fill=(0, 0, 0, 160))
    ld.rounded_rectangle([cx - pw / 2, cy - ph / 2, cx + pw / 2, cy + ph / 2], 52, fill=(20, 20, 20, 255), outline=LIME, width=4)
    ld.text((cx - tw / 2, cy - 36), txt, font=handle_font, fill=(*LIME, 255))
    lay.putalpha(lay.getchannel("A").point(lambda v: int(v * min(1, (t - END_T) / 0.15))))
    img.alpha_composite(lay)

# ---------------- main loop ----------------
def render(f, bgr):
    t = f / FPS
    fr = bgr.astype(np.float32)
    ba = big_active(t)
    if ba:
        s, e, txt, col = ba
        m = load_mask(f)
        if m is not None:
            lay = big_layer(txt, col)
            age = t - s
            sc = 0.8 + 0.2 * ease_out_back(age / 0.2, 2.0)
            fade = min(1, age / 0.08) * (1 - ease_io((t - (e - 0.25)) / 0.25) if t > e - 0.25 else 1)
            lw, lh = lay.size
            L = lay.resize((int(lw * sc), int(lh * sc)), Image.LANCZOS)
            arr = np.asarray(L).astype(np.float32)
            top = seg_head[txt]
            # letters sit so the head covers ~40% of their height
            y_text_bottom = top + 0.5 * lh
            cy = y_text_bottom - lh / 2 - 20
            canvas = np.zeros((H, W, 4), np.float32)
            x0 = int(W / 2 - arr.shape[1] / 2); y0 = int(cy - arr.shape[0] / 2)
            xa, ya = max(x0, 0), max(y0, 0)
            xb, yb = min(x0 + arr.shape[1], W), min(y0 + arr.shape[0], H)
            canvas[ya:yb, xa:xb] = arr[ya - y0:yb - y0, xa - x0:xb - x0]
            # soft shadow of the word on the wall
            sh = cv2.GaussianBlur(canvas[..., 3], (0, 0), 14) / 255 * 0.35
            sh = np.roll(sh, (10, 6), (0, 1))
            a = canvas[..., 3] / 255 * fade
            behind = (1 - m)
            fr = fr * (1 - (sh * fade * behind)[..., None])
            rgb = canvas[..., :3][..., ::-1]
            fr = fr * (1 - (a * behind)[..., None]) + rgb * (a * behind)[..., None]
    draw_globe(fr, f, t)
    fr = apply_zoom(np.clip(fr, 0, 255).astype(np.uint8), zoom_at(t))
    img = Image.fromarray(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)).convert("RGBA")
    draw_captions(img, t)
    draw_endcard(img, t)
    return cv2.cvtColor(np.asarray(img.convert("RGB")), cv2.COLOR_RGB2BGR)

cap = cv2.VideoCapture(SRC)
if STILLS:
    for f in STILLS:
        cap.set(cv2.CAP_PROP_POS_FRAMES, f)
        ok, bgr = cap.read()
        cv2.imwrite(f"{STILL_DIR}/s_{f:04d}.jpg", render(f, bgr))
    sys.exit()

enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                        "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p",
                        "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-color_range", "tv", OUT], stdin=subprocess.PIPE)
f = 0
while True:
    ok, bgr = cap.read()
    if not ok:
        break
    enc.stdin.write(render(f, bgr).tobytes())
    f += 1
    if f % 150 == 0:
        print("frame", f, flush=True)
enc.stdin.close(); enc.wait()
print("done", f)
