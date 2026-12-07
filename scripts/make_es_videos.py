"""Make Spanish versions of the weekly animations (videos/es-weekNN.*).

The English videos come from a separate Remotion project. This script keeps the
English video (code, memory and output panels stay in English, like the code in
the Spanish book) and replaces the words around it: the title card, the header,
the section pill, the captions, and the key-idea card. The Spanish wording comes
from the "Text version of the animation" on each Spanish overview page, so the
video and the page always say the same thing.

How: a first pass measures, frame by frame, how much text each screen region
shows. Captions and pill labels are matched to the text version in order. A
second pass paints the background back over the English text (filling each row
from its neighbours) and draws the Spanish text with the same fade.

Run from the repository root:  python3 scripts/make_es_videos.py [week numbers]
Needs ffmpeg, numpy, Pillow, and the Red Hat Text/Display fonts in scripts/fonts.
"""
import json, re, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
FONTS = Path(__file__).resolve().parent / "fonts"
VID = ROOT / "videos"
W, H, FPS = 1920, 1080, 30

TITLE_FIX = {4: "Funciones: print frente a return", 13: "Robótica: percibir, decidir, actuar",
             14: "Proyecto final: juntarlo todo"}

# ---------------------------------------------------------------- text
def clean(s):
    return re.sub(r"`([^`]*)`", r"\1", s).replace("**", "").strip()

def parse(path, es=False):
    t = path.read_text()
    title = re.search(r"^## (?:Watch|Mira): (.+)$", t, re.M).group(1).strip()
    sub = re.search(r"\*\*(?:Week \d+ animation|Animación de la semana \d+) \([\d:]+\)\.\*\* (.+?\.)\s", t).group(1)
    dd = t[t.index(":::{dropdown}"):]
    dd = dd[dd.index("\n") + 1:]
    keyword = "**Idea clave" if es else "**Key idea"
    key = re.search(r"\*\*(?:Key idea|Idea clave):\*\* (.+)", dd).group(1).strip()
    secs = []
    for line in dd[:dd.index(keyword)].splitlines():
        m = re.match(r"^\*\*(.+)\*\*\s*$", line)
        if m:
            secs.append([clean(m.group(1)), []])
        elif line.startswith("- "):
            secs[-1][1].append(clean(line[2:]))
    key = key[0].upper() + key[1:]
    m = re.match(r"(.+?[.!?])\s+(.*)", key)
    big, small = (m.group(1), m.group(2)) if m else (key, "")
    return dict(title=clean(title), sub=clean(sub), secs=secs, big=clean(big), small=clean(small))

def texts(n):
    en = parse(ROOT / f"week{n:02d}/overview.md")
    es = parse(ROOT / f"es/week{n:02d}/overview.md", True)
    es["title"] = TITLE_FIX.get(n, es["title"][0].upper() + es["title"][1:])
    return en, es

# ---------------------------------------------------------------- fonts
_f = {}
def font(name, size):
    k = (name, round(size * 4))
    if k not in _f:
        _f[k] = ImageFont.truetype(str(FONTS / f"{name}.ttf"), round(size))
    return _f[k]

def cap_top(f):
    return f.getbbox("H")[1]

def wrap(text, f, width):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if f.getlength(t) <= width or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    return lines + [cur] if cur else lines

def spaced(d, x, y, text, f, fill, tracking):
    for ch in text:
        d.text((x, y), ch, font=f, fill=fill)
        x += f.getlength(ch) + tracking
    return x

# ---------------------------------------------------------------- regions (full-res boxes)
REG = {
    "cap":   (70, 878, 1890, 1078),
    "hdr":   (60, 44, 1150, 112),
    "pill":  (1150, 38, 1890, 116),
    "intro": (130, 300, 1860, 800),
    "key":   (130, 90, 1860, 1060),
}

def excess(gray):
    """Text-ness of each pixel: brighter than its row's median."""
    med = np.median(gray, axis=1, keepdims=True)
    return (gray.astype(np.int16) - med) > 30

# ---------------------------------------------------------------- pass 1: analysis
def analyze(path):
    sw, sh = W // 2, H // 2
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(path), "-vf", f"scale={sw}:{sh}",
                          "-f", "rawvideo", "-pix_fmt", "gray", "-"], stdout=subprocess.PIPE)
    ink = {k: [] for k in REG}
    sig = {"cap": [], "pill": []}
    while True:
        b = p.stdout.read(sw * sh)
        if len(b) < sw * sh:
            break
        g = np.frombuffer(b, np.uint8).reshape(sh, sw)
        for k, (x0, y0, x1, y1) in REG.items():
            m = excess(g[y0 // 2:y1 // 2, x0 // 2:x1 // 2])
            ink[k].append(m.mean())
            if k in sig:
                sig[k].append(np.packbits(m[::2, ::2]))
    p.wait()
    return {k: np.array(v) for k, v in ink.items()}, sig

def runs(mask, min_len=3):
    out, start = [], None
    for i, v in enumerate(list(mask) + [False]):
        if v and start is None:
            start = i
        elif not v and start is not None:
            if i - start >= min_len:
                out.append([start, i])
            start = None
    return out

def scenes(ink):
    """Main scene = header has text. Intro = card before it, key card = after."""
    main = ink["hdr"] > 0.004
    r = runs(main, 10)
    m0, m1 = r[0][0], r[-1][1]
    n = len(ink["hdr"])
    return dict(intro=(0, m0), main=(m0, m1), key=(m1, n))

def pill_segments(sig, a, b):
    """Split the main scene wherever the pill's text changes."""
    segs, start = [], a
    prev = np.unpackbits(sig[a])
    for i in range(a + 1, b):
        cur = np.unpackbits(sig[i])
        if (cur != prev).mean() > 0.02:
            # wait until it settles, so a fade does not count twice
            nxt = np.unpackbits(sig[min(i + 8, b - 1)])
            if (nxt != prev).mean() > 0.02 and i - start > 15:
                segs.append([start, i]); start = i
                prev = nxt
                continue
        prev = cur if i - start < 15 else prev
    segs.append([start, b])
    return segs

# ---------------------------------------------------------------- frames
def grab(path, idx):
    out = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{idx / FPS:.3f}", "-i", str(path), "-frames:v", "1",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    return np.frombuffer(out, np.uint8).reshape(H, W, 3).copy()

def inpaint(rgb, mask):
    """Fill each row's text span from clean background at both ends of the span, then
    soften the filled area vertically so rows blend into each other."""
    out = rgb.astype(np.float32).copy()
    w = rgb.shape[1]
    filled = np.zeros(mask.shape, bool)
    for y in range(rgb.shape[0]):
        xs = np.flatnonzero(mask[y])
        if len(xs) == 0:
            continue
        x0, x1 = max(xs[0] - 6, 1), min(xs[-1] + 6, w - 2)
        left = np.median(rgb[y, max(0, x0 - 8):x0], axis=0)
        right = np.median(rgb[y, x1 + 1:min(w, x1 + 9)], axis=0)
        t = np.linspace(0, 1, x1 - x0 + 1)[:, None]
        out[y, x0:x1 + 1] = left * (1 - t) + right * t
        filled[y, x0:x1 + 1] = True
    soft = out.copy()
    k = 4
    for y in range(rgb.shape[0]):
        if filled[y].any():
            soft[y] = out[max(0, y - k):y + k + 1].mean(axis=0)
    out[filled] = soft[filled]
    return out, filled

def dilate(m, r):
    out = m.copy()
    for dy in range(-r, r + 1):
        for dx in range(-r, r + 1):
            out |= np.roll(np.roll(m, dy, 0), dx, 1)
    return out

def sample(frame, box, mask):
    x0, y0, x1, y1 = box
    px = frame[y0:y1, x0:x1][mask]
    if len(px) == 0:
        return (240, 240, 240)
    lum = px.mean(axis=1)
    top = px[lum >= np.percentile(lum, 80)]
    return tuple(int(v) for v in top.mean(axis=0))

# ---------------------------------------------------------------- Spanish layers
def layer(box):
    x0, y0, x1, y1 = box
    return Image.new("RGBA", (x1 - x0, y1 - y0), (0, 0, 0, 0))

def draw_caption(text, color, bar):
    box = REG["cap"]; img = layer(box); d = ImageDraw.Draw(img)
    f = font("red-hat-text-400", 39.5)
    lines = wrap(text, f, 1730)
    if len(lines) > 3:
        f = font("red-hat-text-400", 34); lines = wrap(text, f, 1740)
    pitch = 54 if f.size > 36 else 47
    top = 903 - box[1]
    for i, ln in enumerate(lines):
        d.text((115 - box[0], top + i * pitch - cap_top(f)), ln, font=f, fill=color)
    bt = 892 - box[1]
    d.rounded_rectangle((80 - box[0], bt, 86 - box[0], bt + len(lines) * pitch - 2), 3, fill=bar)
    return img

def draw_header(n, title, gold, white):
    box = REG["hdr"]; img = layer(box); d = ImageDraw.Draw(img)
    lf = font("red-hat-text-700", 25.5)
    x = spaced(d, 80 - box[0], 68 - box[1] - cap_top(lf), f"SEMANA {n}", lf, gold, 4.2)
    tf = font("red-hat-text-600", 35.5)
    d.text((x + 25, 64 - box[1] - cap_top(tf)), title, font=tf, fill=white)
    return img

def draw_pill(label, color):
    box = REG["pill"]; img = layer(box); d = ImageDraw.Draw(img)
    f = font("red-hat-text-700", 27)
    tw = f.getlength(label)
    right, left = 1838, 1838 - 25 - tw - 50
    d.rounded_rectangle((left - box[0], 49 - box[1], right - box[0], 105 - box[1]), 28, outline=color, width=3)
    cx, cy = left + 30 - box[0], 77 - box[1]
    d.ellipse((cx - 5, cy - 5, cx + 5, cy + 5), fill=color)
    d.text((left + 50 - box[0], 68 - box[1] - cap_top(f)), label, font=f, fill=color)
    return img

def draw_intro(n, title, sub, gold, white, grey):
    box = REG["intro"]; img = layer(box); d = ImageDraw.Draw(img)
    lf = font("red-hat-text-700", 32.5)
    spaced(d, 161 - box[0], 393 - box[1] - cap_top(lf), f"SEMANA {n}", lf, gold, 6)
    size = 110.5
    while font("red-hat-display-700", size).getlength(title) > 1640:
        size -= 2
    tf = font("red-hat-display-700", size)
    d.text((161 - box[0], 470 - box[1] - cap_top(tf)), title, font=tf, fill=white)
    d.rectangle((161 - box[0], 594 - box[1], 381 - box[0], 600 - box[1]), fill=gold)
    sf = font("red-hat-text-400", 42.5)
    for i, ln in enumerate(wrap(sub, sf, 1640)):
        d.text((163 - box[0], 654 - box[1] + i * 56 - cap_top(sf)), ln, font=sf, fill=grey)
    return img

def card_colors(fr, key, m):
    """Gold from the card's first text line (the label), grey from its last (the small text)."""
    x0, y0, x1, y1 = REG[key]
    ys = np.flatnonzero(m.any(axis=1))
    top = np.zeros_like(m); top[ys[0]:ys[0] + 28] = True
    bot = np.zeros_like(m); bot[max(ys[-1] - 30, 0):ys[-1] + 1] = True
    return sample(fr, REG[key], m & top), sample(fr, REG[key], m & bot)

def center_on(lay, m):
    """Move a drawn card vertically so its text block is centred where the English one was."""
    ys = np.flatnonzero(m.any(axis=1))
    bb = lay.getbbox()
    if len(ys) == 0 or bb is None:
        return lay
    dy = int(round((ys[0] + ys[-1]) / 2 - (bb[1] + bb[3]) / 2))
    out = Image.new("RGBA", lay.size, (0, 0, 0, 0))
    out.paste(lay, (0, dy))
    return out

def draw_key(n, big, small, gold, white, grey):
    box = REG["key"]; img = layer(box); d = ImageDraw.Draw(img)
    lf = font("red-hat-text-700", 28.5)
    spaced(d, 162 - box[0], 343 - box[1] - cap_top(lf), f"IDEA CLAVE · SEMANA {n}", lf, gold, 5.5)
    bf = font("red-hat-display-700", 86)
    blines = wrap(big, bf, 1500)
    if len(blines) > 3:
        bf = font("red-hat-display-700", 72); blines = wrap(big, bf, 1540)
    pitch = 98 if bf.size > 80 else 84
    for i, ln in enumerate(blines):
        d.text((161 - box[0], 420 - box[1] + i * pitch - cap_top(bf)), ln, font=bf, fill=white)
    sf = font("red-hat-text-400", 40.5)
    stop = 420 + (len(blines) - 1) * pitch + 127
    for i, ln in enumerate(wrap(small, sf, 1450)):
        d.text((163 - box[0], stop - box[1] + i * 57 - cap_top(sf)), ln, font=sf, fill=grey)
    return img

# ---------------------------------------------------------------- build one week
def build(n, log=print):
    src = VID / f"week{n:02d}.mp4"
    en, es = texts(n)
    ink, sig = analyze(src)
    sc = scenes(ink)
    nfr = len(ink["hdr"])

    bullets_es = [b for s in es["secs"] for b in s[1]]
    bullets_en = [b for s in en["secs"] for b in s[1]]
    a, b = sc["main"]
    capsegs = [r for r in runs(ink["cap"][a:b] > 0.004, 6)]
    capsegs = [[s + a, e + a] for s, e in capsegs]
    pillsegs = pill_segments(sig["pill"], a, b)
    log(f"week {n}: frames {nfr}, scenes {sc}, captions {len(capsegs)}/{len(bullets_es)}, "
        f"pills {len(pillsegs)}/{len(es['secs'])}")
    if len(capsegs) != len(bullets_es):
        raise SystemExit(f"week {n}: {len(capsegs)} captions in the video, {len(bullets_es)} in the text version")
    if len(pillsegs) != len(es["secs"]):
        # fall back: assign pill sections by where each section's first caption starts
        starts, k = [], 0
        for s in es["secs"]:
            starts.append(capsegs[k][0]); k += len(s[1])
        pillsegs = [[max(a, st - 10) if i else a, (starts[i + 1] - 10) if i + 1 < len(starts) else b]
                    for i, st in enumerate(starts)]
        log(f"week {n}: pill split by caption timing instead")

    # per-region plates, masks, and alpha curves
    plan = []  # (box, mask, plate, [(start, end, layer, inkcurve-peak)])
    def region(key, segs, painter, frames_for_mask):
        x0, y0, x1, y1 = REG[key]
        peak_i = max(frames_for_mask, key=lambda i: ink[key][i])
        fr = grab(src, peak_i)
        union = np.zeros((y1 - y0, x1 - x0), bool)
        for i in sorted(set(frames_for_mask))[::max(1, len(frames_for_mask) // 40)] + [s[0] + (s[1] - s[0]) // 2 for s in segs]:
            g = grab(src, i)[y0:y1, x0:x1].mean(axis=2)
            union |= excess(g)
        union = dilate(union, 4)
        plate, union = inpaint(fr[y0:y1, x0:x1], union)
        items = []
        for k, (s, e) in enumerate(segs):
            mid = grab(src, s + (e - s) // 2)
            m = excess(mid[y0:y1, x0:x1].mean(axis=2))
            lay = painter(k, mid, m)
            peak = np.percentile(ink[key][s:e], 90) or 1
            items.append((s, e, np.asarray(lay, np.float32), peak))
        plan.append((key, union, plate, items))

    gold_default = (240, 180, 60)
    # captions
    def cap_painter(k, fr, m):
        x0, y0 = REG["cap"][:2]
        bar = tuple(int(v) for v in fr[940, 83])
        txt = sample(fr, REG["cap"], m & (np.arange(m.shape[1]) > 40)[None, :])
        return draw_caption(bullets_es[k], txt, bar)
    region("cap", capsegs, cap_painter, [i for s, e in capsegs for i in range(s, e)])
    # header
    def hdr_painter(k, fr, m):
        lab = fr[62:92, 78:200]
        gold = sample(fr, (78, 62, 200, 92), excess(lab.mean(axis=2)))
        return draw_header(n, es["title"], gold, (236, 240, 248))
    region("hdr", [[a, b]], hdr_painter, list(range(a, b, 5)))
    # pill
    def pill_painter(k, fr, m):
        col = sample(fr, REG["pill"], m)
        return draw_pill(es["secs"][k][0], col)
    region("pill", pillsegs, pill_painter, list(range(a, b, 5)))
    # cards
    if sc["intro"][1] - sc["intro"][0] > 10:
        s, e = sc["intro"]
        def intro_painter(k, fr, m):
            gold, grey = card_colors(fr, "intro", m)
            return center_on(draw_intro(n, es["title"], es["sub"], gold, (240, 242, 248), grey), m)
        region("intro", [[s, e]], intro_painter, list(range(s, e)))
    if sc["key"][1] - sc["key"][0] > 10:
        s, e = sc["key"]
        def key_painter(k, fr, m):
            gold, grey = card_colors(fr, "key", m)
            return center_on(draw_key(n, es["big"], es["small"], gold, (240, 242, 248), grey), m)
        region("key", [[s, e]], key_painter, list(range(s, e)))
    if PREVIEW:
        return preview(src, nfr, ink, plan, n, PREVIEW)
    return render(src, nfr, ink, plan, n)

PREVIEW = []

def composite(fr, i, nfr, ink, plan):
    fr = fr.copy()
    for key, union, plate, items in plan:
        x0, y0, x1, y1 = REG[key]
        active = [(s, e, lay, peak) for s, e, lay, peak in items if s - 3 <= i < e + 3]
        if not active:
            continue
        reg = fr[y0:y1, x0:x1].astype(np.float32)
        reg[union] = plate[union]
        for s, e, lay, peak in active:
            al = float(np.clip(ink[key][min(i, nfr - 1)] / peak, 0, 1))
            if al <= 0.01:
                continue
            a = lay[..., 3:4] / 255.0 * al
            reg = reg * (1 - a) + lay[..., :3] * a
        fr[y0:y1, x0:x1] = np.clip(reg, 0, 255).astype(np.uint8)
    return fr

def preview(src, nfr, ink, plan, n, times):
    for t in times:
        i = int(t * FPS)
        Image.fromarray(composite(grab(src, i), i, nfr, ink, plan)).save(f"/tmp/prev_{n:02d}_{t}.png")

# ---------------------------------------------------------------- pass 2: render
def render(src, nfr, ink, plan, n):
    out = VID / f"es-week{n:02d}.mp4"
    tmp = VID / f".es-week{n:02d}.tmp.mp4"
    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(src), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                           stdout=subprocess.PIPE)
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                            "-r", str(FPS), "-i", "-", "-i", str(src), "-map", "0:v", "-map", "1:a?",
                            "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p",
                            "-c:a", "copy", "-movflags", "+faststart", str(tmp)], stdin=subprocess.PIPE)
    i = 0
    while True:
        b = dec.stdout.read(W * H * 3)
        if len(b) < W * H * 3:
            break
        fr = composite(np.frombuffer(b, np.uint8).reshape(H, W, 3), i, nfr, ink, plan)
        enc.stdin.write(fr.tobytes())
        i += 1
    enc.stdin.close(); enc.wait(); dec.wait()
    if enc.returncode != 0:
        raise SystemExit(f"encoding week {n} failed")
    tmp.rename(out)
    return out

def page(n, title):
    eng = (VID / f"week{n:02d}.html").read_text()
    html = (eng.replace('lang="en"', 'lang="es"')
               .replace(f"week{n:02d}.", f"es-week{n:02d}.")
               .replace("Your browser can't play this video.", "Tu navegador no puede reproducir este video.")
               .replace("Download it</a> instead.", "Descárgalo</a>."))
    html = re.sub(r"<title>.*?</title>", f"<title>Animación de la semana {n}: {title}</title>", html)
    html = re.sub(r'aria-label="[^"]*"', f'aria-label="Animación de la semana {n}: {title}. Hay una versión en texto en la página del libro, debajo del video."', html)
    (VID / f"es-week{n:02d}.html").write_text(html)

def poster(n):
    # same moment as the English poster: find it by comparing to frames of the English video
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "2.5", "-i", str(VID / f"es-week{n:02d}.mp4"),
                    "-frames:v", "1", "-q:v", "3", str(VID / f"es-week{n:02d}.jpg")], check=True)

if __name__ == "__main__":
    args = sys.argv[1:]
    if args and args[0] == "--preview":
        PREVIEW[:] = [float(x) for x in args[1].split(",")]; args = args[2:]
    weeks = [int(a) for a in args] or list(range(1, 15))
    for n in weeks:
        build(n)
        if PREVIEW:
            continue
        page(n, texts(n)[1]["title"])
        poster(n)
        print(f"wrote videos/es-week{n:02d}.mp4")
