#!/usr/bin/env python3
"""Render a spinning, lit Earth globe with an atmosphere halo as an RGBA PNG sequence.

Pure numpy + OpenCV. The per-pixel geometry (sphere normal, shading, halo, coverage)
is computed once on a 2x supersampled grid; each frame only re-samples the textures
at a longitude offset with cv2.remap, then composites premultiplied RGBA and
downsamples with INTER_AREA (which gives antialiased disc edges).

Output: globe/frames/g_0000.png ... g_0359.png (640x640 RGBA), globe/preview.png
"""
import math
import os
import sys
import time

import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
TEX_DIR = os.path.join(HERE, "tex")
OUT_DIR = os.path.join(HERE, "frames")
PREVIEW_PATH = os.path.join(HERE, "preview.png")

# ---- output / geometry ----
OUT = 640              # output frame size (square)
SS = 2                 # supersampling factor
R = 250.0              # globe radius in output px
HALO = 40.0           # atmosphere halo width in output px
TILT_DEG = 23.0        # axial tilt; north pole leans to the right
N_FRAMES = 360         # 360 frames @ 30 fps = 12 s = exactly one revolution
CLOUD_SPEED = 1.15     # clouds drift slightly faster than the ground
SEAM_FRAMES = 36       # cloud phase cross-fade window that makes the loop seamless

# ---- look ----
SUN_DIR = np.array([-0.55, 0.55, 0.65], dtype=np.float64)   # upper-left-front
SUN_DIR /= np.linalg.norm(SUN_DIR)
HALO_RGB = np.array([0.36, 0.66, 1.0], dtype=np.float32)    # sRGB sky blue
RIM_LIN = np.array([0.25, 0.60, 1.0], dtype=np.float32)     # linear rim colour
CITY_TINT = np.array([1.0, 0.78, 0.50], dtype=np.float32)   # warm night lights
NIGHT_GAIN = 0.55      # "faint" city lights
SATURATION = 1.22
CONTRAST = 0.22        # blend amount of an S-curve on top of the image


def srgb_to_lin(x):
    x = np.clip(x, 0.0, 1.0)
    return np.where(x <= 0.04045, x / 12.92, ((x + 0.055) / 1.055) ** 2.4).astype(np.float32)


def lin_to_srgb(x):
    x = np.clip(x, 0.0, 1.0)
    return np.where(x <= 0.0031308, x * 12.92, 1.055 * np.power(x, 1 / 2.4) - 0.055).astype(np.float32)


def smoothstep(e0, e1, x):
    t = np.clip((x - e0) / (e1 - e0), 0.0, 1.0)
    return t * t * (3.0 - 2.0 * t)


def load_rgb(name):
    bgr = cv2.imread(os.path.join(TEX_DIR, name), cv2.IMREAD_UNCHANGED)
    if bgr is None:
        raise SystemExit(f"missing texture {name}")
    if bgr.shape[2] == 4:
        return cv2.cvtColor(bgr, cv2.COLOR_BGRA2RGBA).astype(np.float32) / 255.0
    return cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB).astype(np.float32) / 255.0


def pad_x(tex, p=2):
    """Wrap p columns on each side so bilinear sampling across the antimeridian is seamless."""
    return np.concatenate([tex[:, -p:], tex, tex[:, :p]], axis=1)


# ---------------------------------------------------------------------------
# Textures (precomputed once)
# ---------------------------------------------------------------------------
def build_textures():
    day = load_rgb("earth_atmos_2048.jpg")[..., :3]
    r, g, b = day[..., 0], day[..., 1], day[..., 2]
    lum = 0.2126 * r + 0.7152 * g + 0.0722 * b
    # Ocean mask: blue-dominant, not bright (ice/cloud-white and desert stay 0).
    ocean = smoothstep(0.03, 0.12, b - r) * (1.0 - smoothstep(0.45, 0.75, lum))
    ocean = cv2.GaussianBlur(ocean.astype(np.float32), (0, 0), 1.2)
    day_lin = srgb_to_lin(day)
    day_pack = np.dstack([day_lin, ocean]).astype(np.float32)      # 4 channels

    lights = load_rgb("earth_lights_2048.png")[..., :3]
    lights_lum = (0.2126 * lights[..., 0] + 0.7152 * lights[..., 1] + 0.0722 * lights[..., 2])
    lights_pack = np.ascontiguousarray(lights_lum.astype(np.float32)[..., None])

    clouds = load_rgb("earth_clouds_1024.png")                    # RGBA
    c_bright = clouds[..., 0]
    c_alpha = clouds[..., 3]
    cloud_pack = np.ascontiguousarray(np.dstack([c_bright, c_alpha]).astype(np.float32))

    return day_pack, lights_pack, cloud_pack


# ---------------------------------------------------------------------------
# Screen geometry (2x supersampled), constant across frames
# ---------------------------------------------------------------------------
def build_geometry():
    S = OUT * SS
    Rs = R * SS
    c = S / 2.0
    rows, cols = np.mgrid[0:S, 0:S].astype(np.float32)
    X = (cols + 0.5) - c
    Y = c - (rows + 0.5)                       # y up
    r = np.sqrt(X * X + Y * Y)

    cov = np.clip(Rs - r + 0.5, 0.0, 1.0).astype(np.float32)    # disc coverage (AA edge)

    # Clamp to the sphere for the colour of edge pixels (avoids NaNs outside the disc).
    k = np.minimum(1.0, (Rs - 1.0) / np.maximum(r, 1e-6))
    xs = (X * k / Rs).astype(np.float32)
    ys = (Y * k / Rs).astype(np.float32)
    zs = np.sqrt(np.maximum(0.0, 1.0 - xs * xs - ys * ys)).astype(np.float32)

    # View-space normal -> object space (tilt the axis: north pole leans right).
    th = math.radians(TILT_DEG)
    ct, st = math.cos(th), math.sin(th)
    ox = ct * xs - st * ys
    oy = st * xs + ct * ys
    oz = zs
    lat = np.arcsin(np.clip(oy, -1.0, 1.0)).astype(np.float32)
    lon0 = np.arctan2(ox, oz).astype(np.float32)

    # Lighting (sun is fixed in view space, so this is constant per pixel).
    L = SUN_DIR.astype(np.float32)
    ndl = xs * L[0] + ys * L[1] + zs * L[2]
    diff = np.clip(ndl, 0.0, 1.0)
    term = smoothstep(-0.20, 0.35, ndl)                 # soft terminator
    shade = (0.05 + 0.95 * (0.55 * diff + 0.45 * term)).astype(np.float32)
    lit = smoothstep(-0.05, 0.30, ndl).astype(np.float32)
    night_w = (1.0 - smoothstep(-0.12, 0.20, ndl)).astype(np.float32)

    # Blinn-Phong glint on oceans.
    Hx, Hy, Hz = L[0], L[1], L[2] + 1.0
    hn = math.sqrt(Hx * Hx + Hy * Hy + Hz * Hz)
    ndh = np.clip((xs * Hx + ys * Hy + zs * Hz) / hn, 0.0, 1.0)
    spec = (ndh ** 40).astype(np.float32) * 0.28 * lit
    fres = (1.0 - zs) ** 5
    spec = spec + 0.04 * fres * lit                     # slight sheen on ocean limb

    rim = ((1.0 - zs) ** 3).astype(np.float32) * (0.25 + 0.75 * diff)

    # Halo outside the disc: alpha fades to 0 at HALO px.
    d = (r - Rs) / SS                                    # distance outside disc, output px
    t = np.clip(d / HALO, 0.0, 1.0)
    halo_a = np.where(d > 0, 0.88 * (1.0 - t) ** 2.3, 0.0).astype(np.float32)
    halo_a = np.where(d > HALO, 0.0, halo_a)
    # Brighter on the sunlit side of the halo.
    rr = np.maximum(r, 1e-6)
    l2 = (X * L[0] + Y * L[1]) / rr
    halo_side = (0.70 + 0.30 * np.clip(l2, -1.0, 1.0)).astype(np.float32)

    return dict(
        cov=cov, lat=lat, lon0=lon0, shade=shade, lit=lit, night_w=night_w,
        spec=spec, rim=rim, halo_a=halo_a, halo_side=halo_side, zs=zs,
    )


# ---------------------------------------------------------------------------
# Per-frame render
# ---------------------------------------------------------------------------
def sample(tex, lon, lat, W_t, H_t, pad, mode_pad=True):
    """Sample an equirectangular texture at (lon, lat) arrays."""
    u = (lon / (2.0 * np.pi) + 0.5) * W_t
    u = np.mod(u, W_t) + pad
    v = (0.5 - lat / np.pi) * H_t
    v = np.clip(v, 0.0, H_t - 1.0)
    mx = u.astype(np.float32)
    my = v.astype(np.float32)
    return cv2.remap(tex, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)


def render_frame(f, tex, geo):
    day_pack, lights_pack, cloud_pack = tex
    Hd, Wd = day_pack.shape[:2]
    Hl, Wl = lights_pack.shape[:2]
    Hc, Wc = cloud_pack.shape[:2]
    phase = 2.0 * np.pi * f / N_FRAMES

    # Ground: spin eastward (sub-viewer longitude decreases over time).
    lon_g = geo["lon0"] - phase
    day = sample(pad_x(day_pack), lon_g, geo["lat"], Wd, Hd, 2)
    albedo = day[..., :3]
    ocean = day[..., 3]
    lights = sample(pad_x(lights_pack), lon_g, geo["lat"], Wl, Hl, 2)  # 2D (single channel)

    # Clouds: 1.15x ground speed, cross-faded over the loop seam so frame 359 -> 0 is seamless.
    def cloud_layer(offset):
        cs = sample(pad_x(cloud_pack), geo["lon0"] - offset, geo["lat"], Wc, Hc, 2)
        return cs[..., 0], cs[..., 1]

    off_a = CLOUD_SPEED * phase
    bright_a, alpha_a = cloud_layer(off_a)
    seam_start = N_FRAMES - SEAM_FRAMES
    if f >= seam_start:
        # Layer B is the same pattern phase-shifted by one drift step; it lands on
        # the start pattern exactly at f = N_FRAMES, so the cross-fade closes the loop.
        w = smoothstep(0.0, 1.0, (f - seam_start) / float(SEAM_FRAMES))
        off_b = off_a - 2.0 * np.pi * (CLOUD_SPEED - 1.0)
        bright_b, alpha_b = cloud_layer(off_b)
        bright = (1 - w) * bright_a + w * bright_b
        alpha = (1 - w) * alpha_a + w * alpha_b
    else:
        bright, alpha = bright_a, alpha_a
    ca = smoothstep(0.18, 0.85, bright) * smoothstep(0.02, 0.5, alpha) * 0.9

    shade = geo["shade"]
    # Surface
    col = albedo * shade[..., None] * 1.0
    col = col + albedo * 0.015                                   # faint ambient on the night side
    col = col + (geo["spec"] * ocean)[..., None] * np.array([1.0, 0.97, 0.92], np.float32)
    # Night-side city lights.
    night = (lights * geo["night_w"] * NIGHT_GAIN)[..., None] * CITY_TINT
    col = col + night * (1.0 - ca[..., None])
    # Clouds, lit by the same sun.
    cloud_c = (0.04 + 0.96 * shade)[..., None] * np.ones(3, np.float32)
    col = col * (1.0 - ca[..., None]) + cloud_c * ca[..., None]
    # Fresnel atmosphere rim on the disc edge.
    col = col + RIM_LIN * (geo["rim"] * (0.9 + 0.5 * geo["lit"]))[..., None] * 0.9

    # Encode to sRGB and grade (vivid but natural).
    s = lin_to_srgb(col)
    lum = (0.2126 * s[..., 0] + 0.7152 * s[..., 1] + 0.0722 * s[..., 2])[..., None]
    s = lum + (s - lum) * SATURATION
    sc = s * s * (3.0 - 2.0 * np.clip(s, 0, 1))
    s = (1 - CONTRAST) * s + CONTRAST * sc
    s = np.clip(s, 0.0, 1.0).astype(np.float32)

    # Premultiplied composite: globe disc over the halo.
    cov = geo["cov"]
    ha = geo["halo_a"] * (1.0 - cov)
    alpha = cov + ha
    g = HALO_RGB[None, None, :] * geo["halo_side"][..., None]
    pm = s * cov[..., None] + g * ha[..., None]
    full = np.dstack([pm, alpha]).astype(np.float32)
    small = cv2.resize(full, (OUT, OUT), interpolation=cv2.INTER_AREA)
    a = small[..., 3]
    rgb = np.where(a[..., None] > 1e-5, small[..., :3] / np.maximum(a[..., None], 1e-5), 0.0)
    rgb = np.clip(rgb, 0.0, 1.0)
    rgba = np.dstack([rgb, np.clip(a, 0.0, 1.0)])
    return rgba


def to_bgra8(rgba):
    out = (rgba * 255.0 + 0.5).astype(np.uint8)
    return cv2.cvtColor(out, cv2.COLOR_RGBA2BGRA)


def write_preview(frames_by_index):
    """4x2 contact sheet of frames 0,45,...,315 over mid-grey."""
    cols, rows = 4, 2
    tile = OUT
    sheet = np.full((rows * tile, cols * tile, 3), 128, np.uint8)
    for n, i in enumerate(range(0, N_FRAMES, 45)):
        fr = frames_by_index[i]
        a = fr[..., 3:4]
        comp = fr[..., :3] * a + 0.5 * (1 - a)
        comp = (np.clip(comp, 0, 1) * 255 + 0.5).astype(np.uint8)
        rr, cc = divmod(n, cols)
        sheet[rr * tile:(rr + 1) * tile, cc * tile:(cc + 1) * tile] = cv2.cvtColor(comp, cv2.COLOR_RGB2BGR)
    cv2.imwrite(PREVIEW_PATH, sheet)


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    t0 = time.time()
    tex = build_textures()
    geo = build_geometry()
    print(f"setup {time.time() - t0:.1f}s", flush=True)

    sheet_frames = {}
    for f in range(N_FRAMES):
        rgba = render_frame(f, tex, geo)
        cv2.imwrite(os.path.join(OUT_DIR, f"g_{f:04d}.png"), to_bgra8(rgba),
                    [cv2.IMWRITE_PNG_COMPRESSION, 6])
        if f % 45 == 0:
            sheet_frames[f] = rgba
        if f % 60 == 0:
            print(f"frame {f}/{N_FRAMES} {time.time() - t0:.1f}s", flush=True)

    write_preview(sheet_frames)
    print(f"done {N_FRAMES} frames in {time.time() - t0:.1f}s -> {OUT_DIR}", flush=True)


if __name__ == "__main__":
    sys.exit(main())
