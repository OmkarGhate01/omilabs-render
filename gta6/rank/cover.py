"""cover.py: reference-style thumbnails for GTA 6 Moments ranking / compilation / comparison videos (Omkar, 14 Dec 2026).
Style (from Omkar's reference "The CRAZIEST GTA 6 Streamer Clips"): one big action gameplay frame full-bleed, a 1-3 word
SHOUT in huge white Anton with a thick black outline top-left, a red curved arrow pointing at the action, the GTA VI logo
top-right, and a row of streamer reaction faces (big, shocked, white outline + glow) across the bottom.

make(hero_frame, faces, shout, out, size=(1280,720) | (1080,1920), arrow_to=(x,y) in 0..1 of the canvas)
- hero_frame: path to a gameplay frame (game area only)
- faces: list of face-crop paths (facecam crops), 0-5
"""
import math, os
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance, ImageOps
HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, "Anton-Regular.ttf"); LOGO = os.path.join(HERE, "gta6_logo.png")

def _fill(im, W, H, fy=0.5):
    r = max(W / im.width, H / im.height); im = im.resize((int(im.width * r) + 1, int(im.height * r) + 1), Image.LANCZOS)
    y = int((im.height - H) * fy)
    return im.crop(((im.width - W) // 2, y, (im.width - W) // 2 + W, y + H))

def _sticker(path, s):
    f = _fill(Image.open(path).convert("RGB"), s, s)
    f = ImageEnhance.Contrast(ImageEnhance.Color(f).enhance(1.35)).enhance(1.15)
    m = Image.new("L", (s, s), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, s - 1, s - 1), s // 6, fill=255)
    b = 10; out = Image.new("RGBA", (s + 2 * b, s + 2 * b), (0, 0, 0, 0))
    wm = Image.new("L", out.size, 0); ImageDraw.Draw(wm).rounded_rectangle((0, 0, out.width - 1, out.height - 1), s // 6 + b, fill=255)
    out.paste((255, 255, 255, 255), (0, 0), wm); out.paste(f, (b, b), m)
    return out

def _arrow(d, p0, p1, w):
    # quadratic bezier from p0 to p1 bending up, thick red with white outline, triangle head
    cx, cy = (p0[0] + p1[0]) / 2 - (p1[1] - p0[1]) * 0.35, (p0[1] + p1[1]) / 2 + (p1[0] - p0[0]) * 0.35 * -0.2
    pts = [((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * cx + t * t * p1[0], (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * cy + t * t * p1[1]) for t in [i / 40 for i in range(41)]]
    a = math.atan2(pts[-1][1] - pts[-4][1], pts[-1][0] - pts[-4][0]); L = w * 2.6
    tip = p1; base = (tip[0] - L * math.cos(a), tip[1] - L * math.sin(a))
    left = (base[0] + L * 0.7 * math.cos(a + math.pi / 2), base[1] + L * 0.7 * math.sin(a + math.pi / 2))
    right = (base[0] + L * 0.7 * math.cos(a - math.pi / 2), base[1] + L * 0.7 * math.sin(a - math.pi / 2))
    shaft = pts[:-3]
    d.line(shaft, fill="white", width=w + 14, joint="curve"); d.polygon([tip, left, right], fill="white", outline="white", width=14)
    d.line(shaft, fill=(230, 20, 30), width=w, joint="curve"); d.polygon([tip, left, right], fill=(230, 20, 30))

def make(hero, faces, shout, out, size=(1280, 720), arrow_to=(0.55, 0.42), focus_y=0.5):
    W, H = size; vert = H > W
    im = _fill(Image.open(hero).convert("RGB"), W, H, focus_y)
    im = ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.45)).enhance(1.18)
    im = ImageEnhance.Brightness(im).enhance(1.06).convert("RGBA")
    d = ImageDraw.Draw(im)
    # shout text, top-left, auto-size to ~62% width, max 2 lines
    words = shout.upper().split(); lines = [shout.upper()] if len(shout) <= 12 else [" ".join(words[:len(words) // 2 + len(words) % 2]), " ".join(words[len(words) // 2 + len(words) % 2:])]
    maxw = W * (0.68 if vert else 0.6); fs = int(H * (0.16 if vert else 0.2))
    font = ImageFont.truetype(FONT, fs)
    while max(d.textlength(l, font=font) for l in lines) > maxw: fs -= 4; font = ImageFont.truetype(FONT, fs)
    x0, y0 = int(W * 0.035), int(H * (0.05 if vert else 0.04))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
    y = y0
    for l in lines:
        sd.text((x0 + 8, y + 10), l, font=font, fill=(0, 0, 0, 200), stroke_width=int(fs * 0.09), stroke_fill=(0, 0, 0, 200)); y += int(fs * 1.02)
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(6))); d = ImageDraw.Draw(im)
    y = y0
    for l in lines:
        d.text((x0, y), l, font=font, fill="white", stroke_width=int(fs * 0.075), stroke_fill="black"); y += int(fs * 1.02)
    text_bottom = y; tw = max(d.textlength(l, font=font) for l in lines)
    # arrow from the text to the action point
    p1 = (int(W * arrow_to[0]), int(H * arrow_to[1]))
    p0 = (x0 + int(tw * 0.55), text_bottom + int(H * 0.015)) if vert or p1[0] < x0 + tw else (x0 + int(tw) + int(W * 0.02), y0 + int(fs * 0.6))
    if math.dist(p0, p1) > W * 0.12: _arrow(d, p0, p1, max(14, W // 70))
    # logo top-right
    ls = int(W * (0.2 if vert else 0.13)); logo = Image.open(LOGO).convert("RGB").resize((ls, ls))
    m = Image.new("L", (ls, ls), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, ls - 1, ls - 1), ls // 7, fill=255)
    im.paste(logo, (W - ls - int(W * 0.025), int(H * 0.03)), m)
    # faces row along the bottom with glow
    if faces:
        n = len(faces); s = int(min(W / (n + 0.4), H * (0.2 if vert else 0.36))); gap = (W - n * s) // (n + 1)
        glow = Image.new("RGBA", im.size, (0, 0, 0, 0)); gd = ImageDraw.Draw(glow)
        yb = H - s - int(H * (0.04 if vert else 0.03))
        for i in range(n):
            xb = gap + i * (s + gap); gd.rounded_rectangle((xb - 6, yb - 6, xb + s + 26, yb + s + 26), s // 5, fill=(255, 210, 0, 170))
        im = Image.alpha_composite(im, glow.filter(ImageFilter.GaussianBlur(18)))
        for i, fpath in enumerate(faces):
            st = _sticker(fpath, s).rotate((-4, 3, -2, 4, -3)[i % 5], expand=True, resample=Image.BICUBIC)
            xb = gap + i * (s + gap); im.alpha_composite(st, (max(0, xb - 6), max(0, yb - 6)))
    im.convert("RGB").save(out, quality=92)
    return out


def face_from_split(clip, t, out):
    """Face crop from a GTA 6 Moments split clip (facecam = top 1080x960): the loud moment's frame, square around the face."""
    import subprocess
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "%.2f" % t, "-i", clip, "-frames:v", "1", "-vf", "crop=720:720:130:30", out], check=True)
    return out


def game_from_split(clip, t, out):
    import subprocess
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "%.2f" % t, "-i", clip, "-frames:v", "1", "-vf", "crop=1080:960:0:960", out], check=True)
    return out


def loud_peaks(clip, k=1):
    """Times (s) of the k loudest half-seconds in a clip (reaction peaks)."""
    import subprocess, re
    r = subprocess.run(["ffmpeg", "-i", clip, "-af", "asetnsamples=24000,astats=metadata=1:reset=1,ametadata=print:key=lavfi.astats.Overall.RMS_level", "-f", "null", "-"], capture_output=True, text=True).stderr
    ts = [float(x) for x in re.findall(r"pts_time:([\d.]+)", r)]; lv = [float(x) if x not in ("-inf", "inf") else -90 for x in re.findall(r"RMS_level=([-\w.]+)", r)]
    pr = sorted(zip(lv, ts), reverse=True); out = []
    for l, t in pr:
        if all(abs(t - o) > 3 for o in out): out.append(t)
        if len(out) >= k: break
    return out or [2.0]


def sharpest_game(clip, t, out, span=4.0, n=9):
    """Sharpest gameplay frame (game half) around time t: best hero image for a thumbnail."""
    import subprocess, cv2, numpy as np, tempfile, os as _os
    best, bt = -1, t; d = tempfile.mkdtemp()
    for i in range(n):
        tt = max(0, t - span + 2 * span * i / (n - 1)); f = _os.path.join(d, "g%d.jpg" % i)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "%.2f" % tt, "-i", clip, "-frames:v", "1", "-vf", "crop=1080:960:0:960", f])
        im = cv2.imread(f, 0)
        if im is None: continue
        v = cv2.Laplacian(im, cv2.CV_64F).var() * (0.5 + im.std() / 64)
        if v > best: best, bt = v, tt
    return game_from_split(clip, bt, out)
