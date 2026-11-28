# Scene illustrations for THE MERIDIAN POST v2 (Path B fresh build).
# Every scene is drawn at 3x and downscaled (supersampling) with layered
# depth: gradient sky, mid-ground silhouettes, foreground detail, glow.
# Deterministic: all pseudo-random placement uses crc32-seeded Random.
import math, zlib
from PIL import Image, ImageDraw, ImageFilter

SS = 3

def _rng(key):
    import random
    return random.Random(zlib.crc32(key.encode()))

def _lerp(c1, c2, t):
    return tuple(int(a + (b - a) * t) for a, b in zip(c1, c2))

def canvas(w, h, top, bottom, key=""):
    """Vertical-gradient scene canvas at supersample size."""
    W, H = w * SS, h * SS
    img = Image.new("RGB", (W, H), top)
    d = ImageDraw.Draw(img)
    for y in range(H):
        d.line([(0, y), (W, y)], fill=_lerp(top, bottom, y / max(1, H - 1)))
    return img, d

def glow(img, cx, cy, r, color, peak=110):
    """Soft radial glow centred at (cx,cy) in final-plate coords."""
    W, H = img.size
    ov = Image.new("L", (W, H), 0)
    od = ImageDraw.Draw(ov)
    steps = 14
    for i in range(steps, 0, -1):
        rr = r * SS * i / steps
        od.ellipse([cx * SS - rr, cy * SS - rr, cx * SS + rr, cy * SS + rr],
                   fill=int(peak * (1 - i / steps) ** 1.5) + 6)
    ov = ov.filter(ImageFilter.GaussianBlur(SS * 2))
    tint = Image.new("RGB", (W, H), color)
    img.paste(Image.composite(tint, img, ov), (0, 0))

def finish(img, w, h):
    out = img.resize((w, h), Image.LANCZOS)
    # subtle deterministic film grain (hwang-steven texture push, v3)
    import random as _r
    rng = _r.Random(zlib.crc32(f"grain{w}x{h}".encode()))
    noise = Image.frombytes("L", (w, h), rng.randbytes(w * h))
    noise = noise.point(lambda v: 128 + (v - 128) // 9)
    from PIL import ImageChops
    return ImageChops.add(out, noise.convert("RGB"), 1.0, -128)

def P(d, pts, fill):
    d.polygon([(x * SS, y * SS) for x, y in pts], fill=fill)

def R(d, box, fill, outline=None, width=1):
    d.rectangle([box[0] * SS, box[1] * SS, box[2] * SS, box[3] * SS],
                fill=fill, outline=outline, width=width * SS if outline else 1)

def E(d, box, fill, outline=None, width=1):
    d.ellipse([box[0] * SS, box[1] * SS, box[2] * SS, box[3] * SS],
              fill=fill, outline=outline, width=width * SS if outline else 1)

def L(d, pts, fill, width=1):
    d.line([(x * SS, y * SS) for x, y in pts], fill=fill, width=max(1, int(width * SS)))

def windows(d, rng, x, y, w, h, cols, rows, lit="#ffd98a", dark="#1c2f47", p=0.55):
    cw, rh = w / cols, h / rows
    for i in range(cols):
        for j in range(rows):
            if rng.random() < p:
                wx, wy = x + i * cw + cw * 0.22, y + j * rh + rh * 0.25
                R(d, (wx, wy, wx + cw * 0.5, wy + rh * 0.45), lit if rng.random() < 0.8 else "#fff3c4")

def person(d, x, y, s, color, pose="stand"):
    """Tiny silhouette figure: head + torso + legs; s = height in plate px."""
    hr = s * 0.16
    E(d, (x - hr, y - s, x + hr, y - s + 2 * hr), color)
    if pose == "stand":
        L(d, [(x, y - s + 2 * hr), (x, y - s * 0.42)], color, s * 0.16)
        L(d, [(x, y - s * 0.42), (x - s * 0.16, y)], color, s * 0.13)
        L(d, [(x, y - s * 0.42), (x + s * 0.17, y)], color, s * 0.13)
        L(d, [(x, y - s * 0.78), (x - s * 0.24, y - s * 0.5)], color, s * 0.11)
        L(d, [(x, y - s * 0.78), (x + s * 0.24, y - s * 0.52)], color, s * 0.11)
    elif pose == "sit":
        L(d, [(x, y - s + 2 * hr), (x, y - s * 0.45)], color, s * 0.16)
        L(d, [(x, y - s * 0.45), (x + s * 0.3, y - s * 0.4)], color, s * 0.13)
        L(d, [(x + s * 0.3, y - s * 0.4), (x + s * 0.32, y)], color, s * 0.12)

def stars(d, rng, w, h, n, ymax_frac=0.6):
    for _ in range(n):
        x, y = rng.uniform(0, w), rng.uniform(0, h * ymax_frac)
        r = rng.uniform(0.5, 1.3)
        E(d, (x - r, y - r, x + r, y + r), "#ffffff")

# ---------------------------------------------------------------- HEROES

def sc_wellington(w, h):
    # v3: dusk harbour with lit hills, warm-stone Beehive on a plinth,
    # columned parliament block, lit ferry + reflections (was dark/flat).
    img, d = canvas(w, h, (16, 32, 70), (104, 122, 150), "wel")
    rng = _rng("wel")
    stars(d, rng, w, h, 30, 0.4)
    glow(img, w * 0.80, h * 0.26, 48, (255, 190, 110), 95)   # dusk glow right
    glow(img, w * 0.10, h * 0.55, 40, (255, 170, 100), 55)   # warm horizon left
    d = ImageDraw.Draw(img)
    # crescent moon
    E(d, (w * 0.865, h * 0.06, w * 0.915, h * 0.24), (238, 240, 230))
    E(d, (w * 0.885, h * 0.045, w * 0.935, h * 0.225), (19, 35, 74))
    # layered hills with scattered house lights (Wellington hillsides)
    P(d, [(0, h * 0.66), (w * 0.22, h * 0.46), (w * 0.45, h * 0.64), (w * 0.66, h * 0.50),
          (w * 0.88, h * 0.66), (w, h * 0.58), (w, h), (0, h)], (44, 62, 96))
    P(d, [(0, h * 0.78), (w * 0.30, h * 0.60), (w * 0.58, h * 0.76), (w * 0.82, h * 0.62),
          (w, h * 0.74), (w, h), (0, h)], (30, 46, 76))
    for i in range(46):
        x = rng.uniform(w * 0.02, w * 0.97); y = rng.uniform(h * 0.55, h * 0.80)
        R(d, (x, y, x + 1.7, y + 1.7), "#ffca7a" if rng.random() < 0.75 else "#ffe9bb")
    # parliament block left: columns + lit windows
    R(d, (w * 0.045, h * 0.60, w * 0.30, h * 0.90), (52, 58, 74))
    P(d, [(w * 0.035, h * 0.60), (w * 0.172, h * 0.50), (w * 0.31, h * 0.60)], (40, 45, 60))
    for i in range(5):
        cx = w * (0.065 + 0.048 * i)
        R(d, (cx, h * 0.635, cx + w * 0.016, h * 0.875), (24, 28, 40))
        R(d, (cx + w * 0.003, h * 0.66, cx + w * 0.013, h * 0.85), "#ffd98a")
    # the Beehive centre: warm stone tiers with band lines + lit windows
    bx, bw, by0, by1 = w * 0.375, w * 0.235, h * 0.36, h * 0.90
    R(d, (bx - w * 0.02, by1 - h * 0.045, bx + bw + w * 0.02, by1), (34, 38, 50))  # plinth
    tiers = 7
    for i in range(tiers):
        t = i / tiers
        x0 = bx + bw * 0.34 * t; x1 = bx + bw - bw * 0.34 * t
        y0 = by0 + (by1 - by0 - h * 0.045) * t; y1 = by0 + (by1 - by0 - h * 0.045) * (t + 1 / tiers)
        R(d, (x0, y0, x1, y1), (168, 148, 118) if i % 2 else (186, 166, 134))
        L(d, [(x0, y1), (x1, y1)], (96, 82, 62), 1.2)
        nw = max(1, 5 - i // 2)
        for k in range(nw):
            wx = x0 + (k + 0.5) * (x1 - x0) / nw - 1.7
            R(d, (wx, y0 + (y1 - y0) * 0.28, wx + 3.4, y0 + (y1 - y0) * 0.72),
              "#ffe1a0" if rng.random() < 0.8 else "#c8b490")
    E(d, (bx + bw * 0.44, by0 - h * 0.035, bx + bw * 0.56, by0 + h * 0.012), (210, 190, 150))
    # modern towers right with denser lit windows
    R(d, (w * 0.665, h * 0.46, w * 0.79, h * 0.90), (36, 52, 82))
    windows(d, rng, w * 0.678, h * 0.49, w * 0.10, h * 0.38, 3, 7, p=0.68)
    R(d, (w * 0.825, h * 0.62, w * 0.955, h * 0.90), (28, 42, 70))
    windows(d, rng, w * 0.838, h * 0.65, w * 0.105, h * 0.22, 3, 4, p=0.65)
    # flag pole + flag between Beehive and tower
    L(d, [(w * 0.635, h * 0.90), (w * 0.635, h * 0.30)], (215, 218, 224), 1.6)
    P(d, [(w * 0.635, h * 0.30), (w * 0.685, h * 0.325), (w * 0.635, h * 0.365)], (26, 46, 112))
    for sx, sy in [(0.662, 0.315), (0.668, 0.328), (0.657, 0.338)]:
        E(d, (w * sx, h * sy, w * sx + 2, h * sy + 2), "#d84a4a")
    # harbour water: reflections under Beehive + lit ferry crossing
    R(d, (0, h * 0.90, w, h), (16, 32, 60))
    for i in range(30):
        x = rng.uniform(0, w); y = rng.uniform(h * 0.915, h * 0.99)
        col = (255, 205, 130) if rng.random() < 0.4 else (150, 180, 220)
        L(d, [(x, y), (x + rng.uniform(3, 10), y)], col, 1)
    fx = w * 0.13
    P(d, [(fx, h * 0.885), (fx + w * 0.085, h * 0.885), (fx + w * 0.07, h * 0.915), (fx + w * 0.012, h * 0.915)], (14, 20, 34))
    R(d, (fx + w * 0.018, h * 0.845, fx + w * 0.062, h * 0.885), (20, 28, 44))
    for i in range(3):
        R(d, (fx + w * (0.024 + 0.013 * i), h * 0.858, fx + w * (0.032 + 0.013 * i), h * 0.875), "#ffd98a")
    L(d, [(fx + w * 0.01, h * 0.945), (fx + w * 0.075, h * 0.945)], (255, 205, 130), 1.2)
    return finish(img, w, h)

def sc_archer(w, h):
    img, d = canvas(w, h, (250, 128, 52), (146, 44, 54), "arc")
    rng = _rng("arc")
    glow(img, w * 0.16, h * 0.34, 55, (255, 214, 130), 130)
    d = ImageDraw.Draw(img)
    E(d, (w * 0.10, h * 0.16, w * 0.22, h * 0.52), (255, 224, 150))  # low sun
    # far shore: Bandar Abbas skyline
    for bx, bh in [(0.60, 0.16), (0.66, 0.24), (0.72, 0.13), (0.78, 0.2), (0.86, 0.15), (0.93, 0.22)]:
        R(d, (w * bx, h * (0.62 - bh), w * (bx + 0.045), h * 0.62), (104, 52, 60))
    P(d, [(w * 0.90, h * 0.40), (w * 0.915, h * 0.30), (w * 0.93, h * 0.40)], (104, 52, 60))  # minaret-ish
    # sea layers
    R(d, (0, h * 0.62, w, h), (38, 62, 104))
    for yy, col in [(0.70, (58, 88, 132)), (0.80, (48, 76, 118)), (0.90, (66, 100, 142))]:
        for i in range(16):
            x = rng.uniform(0, w); ln = rng.uniform(6, 20)
            L(d, [(x, h * yy + rng.uniform(-1.5, 1.5)), (x + ln, h * yy)], col, 1.1)
    # missile contrail from upper left toward stern
    L(d, [(w * 0.03, h * 0.04), (w * 0.60, h * 0.44)], (255, 240, 210), 2.2)
    L(d, [(w * 0.05, h * 0.10), (w * 0.60, h * 0.47)], (255, 200, 150), 1.1)
    glow(img, w * 0.615, h * 0.47, 15, (255, 170, 80), 140)
    d = ImageDraw.Draw(img)
    E(d, (w * 0.585, h * 0.36, w * 0.645, h * 0.58), (255, 176, 92))
    # tanker: long hull slightly down at stern, deck, superstructure, funnel + smoke
    hull_y = h * 0.60
    P(d, [(w * 0.16, hull_y), (w * 0.88, hull_y), (w * 0.845, h * 0.80), (w * 0.22, h * 0.80)], (16, 20, 30))
    P(d, [(w * 0.16, hull_y), (w * 0.88, hull_y), (w * 0.875, h * 0.655), (w * 0.175, h * 0.655)], (126, 40, 40))
    R(d, (w * 0.24, h * 0.50, w * 0.315, h * 0.60), (226, 228, 232))   # bow superstructure
    R(d, (w * 0.25, h * 0.455, w * 0.305, h * 0.50), (200, 204, 210))
    for cx in (0.42, 0.52, 0.62):  # deck tanks / hatches
        R(d, (w * cx, h * 0.545, w * (cx + 0.07), h * 0.60), (40, 46, 58))
    R(d, (w * 0.755, h * 0.47, w * 0.80, h * 0.60), (196, 88, 52))     # funnel
    for i, (sx, sy, sr) in enumerate([(0.775, 0.40, 5), (0.795, 0.32, 7), (0.825, 0.235, 9.5), (0.865, 0.15, 12)]):
        E(d, (w * sx - sr, h * sy - sr * 0.6, w * sx + sr, h * sy + sr * 0.6), (52, 48, 52))
    # wake + damaged stern swirl (propulsion wrecked)
    for i in range(5):
        L(d, [(w * 0.86, h * (0.74 + i * 0.035)), (w * (0.93 + i * 0.012), h * (0.74 + i * 0.035))], (190, 214, 235), 1.2)
    for a in range(0, 300, 40):
        x = w * 0.865 + 9 * math.cos(math.radians(a)); y = h * 0.80 + 4.5 * math.sin(math.radians(a))
        E(d, (x - 1.4, y - 1.4, x + 1.4, y + 1.4), (210, 228, 242))
    return finish(img, w, h)

def sc_shanghai(w, h):
    img, d = canvas(w, h, (12, 22, 52), (44, 68, 116), "sha")
    rng = _rng("sha")
    stars(d, rng, w, h, 40)
    glow(img, w * 0.85, h * 0.2, 34, (120, 160, 255), 60)
    d = ImageDraw.Draw(img)
    # skyline silhouettes
    def tower(x, tw, th, col=(30, 46, 84)):
        R(d, (w * x, h * (0.78 - th), w * (x + tw), h * 0.78), col)
        windows(d, rng, w * (x + 0.008), h * (0.78 - th + 0.03), w * (tw - 0.016), h * (th - 0.06), 2, max(2, int(th * 14)), p=0.4)
    tower(0.03, 0.07, 0.34); tower(0.13, 0.05, 0.46); tower(0.55, 0.06, 0.4); tower(0.86, 0.08, 0.36)
    # Oriental Pearl: two spheres on legs
    px = w * 0.30
    L(d, [(px, h * 0.78), (px + w * 0.035, h * 0.30)], (70, 90, 140), 2.4)
    L(d, [(px + w * 0.075, h * 0.78), (px + w * 0.035, h * 0.30)], (70, 90, 140), 2.4)
    E(d, (px - w * 0.016, h * 0.50, px + w * 0.088, h * 0.72), (186, 74, 108))
    E(d, (px + w * 0.008, h * 0.315, px + w * 0.064, h * 0.445), (204, 96, 124))
    L(d, [(px + w * 0.035, h * 0.30), (px + w * 0.035, h * 0.16)], (90, 110, 160), 1.6)
    # Shanghai Tower: twisting tall slab centre-right
    for i in range(7):
        t = i / 7
        R(d, (w * (0.66 + 0.012 * t), h * (0.74 - 0.58 * (t + 1 / 7)), w * (0.735 - 0.010 * t), h * (0.74 - 0.58 * t)), (20, 34, 66))
    windows(d, rng, w * 0.675, h * 0.24, w * 0.045, h * 0.44, 1, 8, p=0.5)
    R(d, (0, h * 0.78, w, h * 0.80), (8, 12, 26))
    # candlesticks rising across the foreground, gold trend line
    base = h * 0.97; tops = []
    n = 9
    for i in range(n):
        cx = w * (0.06 + 0.105 * i)
        top = h * (0.86 - 0.085 * i) - (h * 0.05 if i >= 6 else 0)
        bot = top + h * (0.10 + 0.012 * i)
        col = (214, 48, 49) if i != 4 else (30, 166, 96)  # red = up in CN; one green pause
        L(d, [(cx, top - h * 0.03), (cx, bot + h * 0.025)], col, 2.0)
        R(d, (cx - w * 0.026, top, cx + w * 0.026, bot), col)
        tops.append((cx, top - h * 0.035))
    L(d, tops, (240, 190, 70), 2.0)
    for tx, ty in tops:
        E(d, (tx - 2, ty - 2, tx + 2, ty + 2), (255, 214, 110))
    return finish(img, w, h)

# ---------------------------------------------------------------- MIDS

def sc_kyiv(w, h):
    img, d = canvas(w, h, (8, 12, 34), (30, 44, 84), "kyi")
    rng = _rng("kyi")
    stars(d, rng, w, h, 26)
    # skyline
    for bx, bw, bh in [(0.02, 0.10, 0.34), (0.15, 0.08, 0.46), (0.27, 0.11, 0.3), (0.55, 0.09, 0.4), (0.68, 0.12, 0.28), (0.84, 0.10, 0.42)]:
        R(d, (w * bx, h * (0.98 - bh), w * (bx + bw), h * 0.98), (10, 16, 32))
        windows(d, rng, w * (bx + 0.012), h * (0.98 - bh + 0.05), w * (bw - 0.024), h * (bh - 0.1), 2, 3, p=0.5)
    # searchlight beams
    for bx in (0.2, 0.75):
        P(d, [(w * bx, h * 0.98), (w * (bx + 0.16), h * 0.05), (w * (bx + 0.23), h * 0.05)], (70, 90, 130))
    img2, d = img, ImageDraw.Draw(img)
    # drones with red trails
    for (dx, dy) in [(0.12, 0.22), (0.30, 0.14), (0.47, 0.26), (0.63, 0.12), (0.80, 0.24), (0.92, 0.16)]:
        L(d, [(w * (dx - 0.10), h * (dy - 0.16)), (w * dx, h * dy)], (232, 84, 60), 1.6)
        L(d, [(w * (dx - 0.085), h * (dy - 0.115)), (w * dx, h * dy)], (255, 170, 110), 1.0)
        P(d, [(w * dx, h * dy), (w * (dx - 0.022), h * (dy - 0.07)), (w * (dx + 0.016), h * (dy - 0.055))], (12, 14, 20))
        E(d, (w * dx - 1.6, h * dy - 1.6, w * dx + 1.6, h * dy + 1.6), (255, 90, 70))
    R(d, (0, h * 0.97, w, h), (6, 8, 18))
    return finish(img, w, h)

def sc_newyork(w, h):
    # v3: scene first, chart second — day skyline in two layers, the rising
    # market line lives on an LED ticker board in the foreground.
    img, d = canvas(w, h, (96, 140, 190), (196, 208, 214), "nyc")
    rng = _rng("nyc")
    glow(img, w * 0.12, h * 0.18, 24, (255, 226, 160), 100)
    d = ImageDraw.Draw(img)
    E(d, (w * 0.055, h * 0.03, w * 0.145, h * 0.30), (255, 232, 165))  # sun
    for i in range(6):  # soft clouds
        x, y = rng.uniform(0, w * 0.9), rng.uniform(0, h * 0.22)
        E(d, (x, y, x + w * 0.11, y + h * 0.13), (238, 242, 244))
    # back layer (pale) then front layer (dark) skyline
    for bx, bw, bh in [(0.0, 0.08, 0.52), (0.10, 0.07, 0.66), (0.20, 0.09, 0.46), (0.33, 0.07, 0.72),
                       (0.44, 0.10, 0.54), (0.58, 0.08, 0.68), (0.70, 0.09, 0.48), (0.83, 0.08, 0.60), (0.93, 0.07, 0.44)]:
        R(d, (w * bx, h * (0.92 - bh), w * (bx + bw), h * 0.92), (122, 142, 168))
    for bx, bw, bh in [(0.02, 0.09, 0.44), (0.14, 0.07, 0.60), (0.24, 0.10, 0.38), (0.38, 0.08, 0.70),
                       (0.50, 0.11, 0.48), (0.65, 0.08, 0.62), (0.77, 0.10, 0.40), (0.90, 0.09, 0.54)]:
        R(d, (w * bx, h * (1.0 - bh), w * (bx + bw), h), (22, 36, 62))
        windows(d, rng, w * (bx + 0.01), h * (1.0 - bh + 0.05), w * (bw - 0.02), h * (bh - 0.12), 2, 4, p=0.5)
    P(d, [(w * 0.405, h * 0.30), (w * 0.42, h * 0.20), (w * 0.435, h * 0.30)], (22, 36, 62))  # spire
    R(d, (w * 0.545, h * 0.40, w * 0.575, h * 0.52), (22, 36, 62))  # water tower
    P(d, [(w * 0.538, h * 0.40), (w * 0.56, h * 0.345), (w * 0.582, h * 0.40)], (16, 26, 46))
    # small US flag on the spire tower
    fx, fy = w * 0.452, h * 0.335
    R(d, (fx, fy, fx + w * 0.052, fy + h * 0.095), (178, 34, 52))
    for i in range(2):
        R(d, (fx, fy + h * 0.032 * (i + 1) - 0.7, fx + w * 0.052, fy + h * 0.032 * (i + 1) + 0.7), (240, 240, 240))
    R(d, (fx, fy, fx + w * 0.022, fy + h * 0.048), (60, 59, 110))
    # LED ticker board, foreground right: rising line + candles ON the board
    bx0, by0, bx1, by1 = w * 0.60, h * 0.60, w * 0.985, h * 0.965
    R(d, (bx0 - 2, by0 - 2, bx1 + 2, by1 + 2), (10, 14, 22))
    R(d, (bx0, by0, bx1, by1), (14, 30, 26))
    for gx in range(4):
        L(d, [(bx0 + (bx1 - bx0) * gx / 3, by0 + 2), (bx0 + (bx1 - bx0) * gx / 3, by1 - 2)], (30, 58, 48), 0.8)
    pts = [(bx0 + (bx1 - bx0) * 0.08, by1 - (by1 - by0) * 0.18), (bx0 + (bx1 - bx0) * 0.34, by1 - (by1 - by0) * 0.34),
           (bx0 + (bx1 - bx0) * 0.55, by1 - (by1 - by0) * 0.28), (bx0 + (bx1 - bx0) * 0.78, by1 - (by1 - by0) * 0.62),
           (bx0 + (bx1 - bx0) * 0.93, by1 - (by1 - by0) * 0.82)]
    L(d, pts, (52, 230, 130), 2.0)
    for px_, py_ in pts:
        E(d, (px_ - 1.8, py_ - 1.8, px_ + 1.8, py_ + 1.8), (140, 255, 190))
    P(d, [(bx0 + (bx1 - bx0) * 0.93, by1 - (by1 - by0) * 0.82), (bx0 + (bx1 - bx0) * 0.845, by1 - (by1 - by0) * 0.80),
          (bx0 + (bx1 - bx0) * 0.915, by1 - (by1 - by0) * 0.66)], (52, 230, 130))
    return finish(img, w, h)

def sc_mombasa(w, h):
    img, d = canvas(w, h, (46, 32, 18), (96, 66, 34), "mom")
    glow(img, w * 0.5, h * 0.42, 60, (255, 190, 100), 70)
    d = ImageDraw.Draw(img)
    # courthouse: pediment + columns
    P(d, [(w * 0.08, h * 0.30), (w * 0.5, h * 0.06), (w * 0.92, h * 0.30)], (58, 40, 24))
    R(d, (w * 0.10, h * 0.30, w * 0.90, h * 0.36), (66, 46, 28))
    for i in range(6):
        cx = w * (0.15 + 0.115 * i)
        R(d, (cx, h * 0.36, cx + w * 0.045, h * 0.94), (74, 52, 30))
        R(d, (cx - w * 0.008, h * 0.36, cx + w * 0.061, h * 0.41), (84, 60, 34))
    R(d, (w * 0.06, h * 0.94, w * 0.94, h), (50, 34, 20))
    # scales of justice, gold, centre foreground
    cx = w * 0.5
    L(d, [(cx, h * 0.30), (cx, h * 0.86)], (232, 184, 84), 2.6)
    L(d, [(cx - w * 0.17, h * 0.40), (cx + w * 0.17, h * 0.40)], (232, 184, 84), 2.2)
    for sgn in (-1, 1):
        px = cx + sgn * w * 0.17
        L(d, [(px, h * 0.40), (px - w * 0.045, h * 0.58)], (232, 184, 84), 1.2)
        L(d, [(px, h * 0.40), (px + w * 0.045, h * 0.58)], (232, 184, 84), 1.2)
        P(d, [(px - w * 0.055, h * 0.58), (px + w * 0.055, h * 0.58), (px, h * 0.70)], (200, 152, 62))
    E(d, (cx - 3.4, h * 0.245, cx + 3.4, h * 0.245 + 6.8), (240, 200, 100))
    return finish(img, w, h)

def sc_london(w, h):
    img, d = canvas(w, h, (52, 68, 92), (100, 114, 134), "lon")
    rng = _rng("lon")
    for i in range(5):  # grey cloud banks
        x, y = rng.uniform(-w * 0.05, w * 0.85), rng.uniform(0, h * 0.14)
        E(d, (x, y, x + w * 0.16, y + h * 0.16), (126, 138, 152))
    # skyline behind: St Paul's dome + blocks centre-right skyline
    E(d, (w * 0.80, h * 0.52, w * 0.94, h * 0.97), (30, 40, 58))
    R(d, (w * 0.845, h * 0.40, w * 0.895, h * 0.60), (30, 40, 58))
    L(d, [(w * 0.87, h * 0.40), (w * 0.87, h * 0.30)], (30, 40, 58), 1.6)
    R(d, (w * 0.185, h * 0.55, w * 0.235, h * 0.97), (34, 44, 62))
    # clock tower silhouette left (Westminster hint)
    R(d, (w * 0.05, h * 0.28, w * 0.15, h), (22, 30, 46))
    P(d, [(w * 0.04, h * 0.28), (w * 0.10, h * 0.08), (w * 0.16, h * 0.28)], (16, 22, 36))
    E(d, (w * 0.068, h * 0.34, w * 0.132, h * 0.58), (240, 226, 170))
    L(d, [(w * 0.10, h * 0.46), (w * 0.10, h * 0.385)], (30, 30, 30), 1.4)
    L(d, [(w * 0.10, h * 0.46), (w * 0.118, h * 0.475)], (30, 30, 30), 1.4)
    # big monitor with a dead webpage
    R(d, (w * 0.24, h * 0.14, w * 0.76, h * 0.80), (16, 20, 30))
    R(d, (w * 0.265, h * 0.20, w * 0.735, h * 0.74), (196, 204, 214))
    R(d, (w * 0.265, h * 0.20, w * 0.735, h * 0.30), (120, 130, 146))
    for i in range(3):
        R(d, (w * (0.285 + 0.035 * i), h * 0.225, w * (0.305 + 0.035 * i), h * 0.275), (214, 90, 80) if i == 0 else (230, 232, 236))
    for r in range(4):
        wd = [0.40, 0.43, 0.30, 0.36][r]
        R(d, (w * 0.285, h * (0.38 + 0.09 * r), w * (0.285 + wd), h * (0.415 + 0.09 * r)), (150, 158, 170))
    # red error slash glow
    glow(img, w * 0.62, h * 0.47, 26, (255, 90, 70), 60)
    d = ImageDraw.Draw(img)
    L(d, [(w * 0.56, h * 0.60), (w * 0.68, h * 0.34)], (214, 48, 49), 3.0)
    # padlock right
    R(d, (w * 0.815, h * 0.44, w * 0.945, h * 0.80), (24, 28, 38))
    P(d, [(w * 0.845, h * 0.44), (w * 0.845, h * 0.30), (w * 0.915, h * 0.30), (w * 0.915, h * 0.44),
          (w * 0.885, h * 0.44), (w * 0.885, h * 0.345), (w * 0.875, h * 0.345), (w * 0.875, h * 0.44)], (24, 28, 38))
    E(d, (w * 0.866, h * 0.545, w * 0.894, h * 0.60), (240, 200, 100))
    L(d, [(w * 0.88, h * 0.585), (w * 0.88, h * 0.66)], (240, 200, 100), 2.0)
    # Thames band + bridge silhouette along the bottom
    R(d, (0, h * 0.90, w, h), (26, 44, 66))
    for i in range(3):
        ax = w * (0.16 + 0.30 * i)
        P(d, [(ax, h * 0.965), (ax + w * 0.09, h * 0.885), (ax + w * 0.18, h * 0.965)], (16, 24, 38))
    for i in range(12):
        x = rng.uniform(0, w); y = rng.uniform(h * 0.925, h * 0.985)
        L(d, [(x, y), (x + rng.uniform(3, 8), y)], (140, 170, 200), 0.9)
    return finish(img, w, h)

def sc_berlin(w, h):
    img, d = canvas(w, h, (70, 96, 140), (196, 150, 96), "ber")
    rng = _rng("ber")
    glow(img, w * 0.16, h * 0.62, 30, (255, 190, 110), 90)
    d = ImageDraw.Draw(img)
    # Reichstag: long facade + glass dome
    R(d, (w * 0.16, h * 0.52, w * 0.84, h * 0.96), (34, 40, 54))
    for i in range(9):
        cx = w * (0.20 + 0.073 * i)
        R(d, (cx, h * 0.60, cx + w * 0.032, h * 0.90), (16, 20, 30))
        R(d, (cx, h * 0.60, cx + w * 0.032, h * 0.68), (255, 214, 130))
    R(d, (w * 0.13, h * 0.47, w * 0.87, h * 0.52), (26, 32, 44))
    for i in range(5):  # dome ribs
        t = i / 4
        L(d, [(w * (0.44 + 0.12 * t), h * 0.47), (w * (0.455 + 0.09 * t), h * 0.20)], (150, 190, 220), 1.6)
    L(d, [(w * 0.435, h * 0.47), (w * 0.565, h * 0.47)], (150, 190, 220), 1.4)
    # corner towers
    for tx in (0.10, 0.845):
        R(d, (w * tx, h * 0.40, w * (tx + 0.055), h * 0.96), (30, 36, 48))
        P(d, [(w * (tx - 0.006), h * 0.40), (w * (tx + 0.027), h * 0.32), (w * (tx + 0.061), h * 0.40)], (22, 27, 38))
    # German flag on pole
    L(d, [(w * 0.5, h * 0.20), (w * 0.5, h * 0.47)], (220, 220, 220), 1.4)
    for i, col in enumerate([(10, 10, 10), (221, 0, 0), (255, 206, 0)]):
        R(d, (w * 0.5, h * (0.20 + 0.035 * i), w * 0.545, h * (0.235 + 0.035 * i)), col)
    R(d, (0, h * 0.96, w, h), (20, 24, 34))
    return finish(img, w, h)

def _star(d, sx, sy, s, col=(244, 194, 64)):
    P(d, [(sx, sy - s), (sx + s * 0.29, sy - s * 0.31), (sx + s * 0.95, sy - s * 0.31),
          (sx + s * 0.41, sy + s * 0.20), (sx + s * 0.59, sy + s * 0.85), (sx, sy + s * 0.42),
          (sx - s * 0.59, sy + s * 0.85), (sx - s * 0.41, sy + s * 0.20),
          (sx - s * 0.95, sy - s * 0.31), (sx - s * 0.29, sy - s * 0.31)], col)

def sc_brussels(w, h):
    # v3: reads as EU SUMMIT, NO DEAL at plate height — big waving EU flag
    # left, Europa-building lantern centre, summit table with seated heads
    # along the bottom, rejected budget document with red X at right.
    img, d = canvas(w, h, (18, 32, 74), (52, 74, 122), "bru")
    rng = _rng("bru")
    # --- EU flag on a pole, left, large
    L(d, [(w * 0.055, h * 0.96), (w * 0.055, h * 0.04)], (215, 218, 224), 1.8)
    P(d, [(w * 0.055, h * 0.05), (w * 0.335, h * 0.10), (w * 0.335, h * 0.52), (w * 0.055, h * 0.46)],
      (28, 52, 148))
    cx, cy, rr = w * 0.195, h * 0.28, h * 0.155
    for i in range(12):
        a = 2 * math.pi * i / 12 - math.pi / 2
        _star(d, cx + rr * math.cos(a), cy + rr * math.sin(a), 2.6)
    _star(d, cx, cy, 2.2, (28, 52, 148))
    # --- Europa building lantern, centre: horizontal glass oval
    ex0, ey0, ex1, ey1 = w * 0.375, h * 0.10, w * 0.72, h * 0.60
    E(d, (ex0, ey0, ex1, ey1), (96, 130, 168))
    E(d, (ex0 + w * 0.02, ey0 + h * 0.05, ex1 - w * 0.02, ey1 - h * 0.05), (140, 172, 205))
    for i in range(6):
        gx = ex0 + (ex1 - ex0) * (i + 0.5) / 6
        L(d, [(gx, ey0 + h * 0.06), (gx, ey1 - h * 0.06)], (70, 100, 138), 1.2)
    for i in range(4):
        wx = ex0 + (ex1 - ex0) * (i + 0.3) / 4
        R(d, (wx, ey0 + h * 0.16, wx + w * 0.03, ey0 + h * 0.30), "#ffd98a")
    R(d, (w * 0.40, h * 0.60, w * 0.695, h * 0.68), (30, 44, 74))  # lantern base
    # --- summit table along the bottom: seated heads + name flags
    R(d, (w * 0.36, h * 0.80, w * 0.97, h * 0.90), (44, 30, 20))
    R(d, (w * 0.36, h * 0.76, w * 0.97, h * 0.815), (66, 46, 30))
    for i in range(6):
        hx = w * (0.415 + 0.088 * i)
        E(d, (hx - 3.2, h * 0.615, hx + 3.2, h * 0.615 + 6.4), (240, 205, 165))
        P(d, [(hx - 4.6, h * 0.79), (hx - 3.4, h * 0.66), (hx + 3.4, h * 0.66), (hx + 4.6, h * 0.79)], (26, 32, 48))
    for i, col in enumerate([(200, 40, 44), (240, 200, 60), (40, 90, 180)]):
        fx = w * (0.47 + 0.17 * i)
        R(d, (fx, h * 0.70, fx + w * 0.028, h * 0.775), col)
    # --- rejected budget document, right foreground, big red X
    P(d, [(w * 0.795, h * 0.30), (w * 0.945, h * 0.24), (w * 0.965, h * 0.72), (w * 0.815, h * 0.78)], (238, 234, 220))
    for i in range(3):
        L(d, [(w * 0.825, h * (0.36 + 0.075 * i)), (w * 0.925, h * (0.335 + 0.075 * i))], (150, 148, 138), 1.3)
    L(d, [(w * 0.825, h * 0.335), (w * 0.94, h * 0.68)], (196, 32, 38), 3.2)
    L(d, [(w * 0.94, h * 0.335), (w * 0.825, h * 0.68)], (196, 32, 38), 3.2)
    R(d, (0, h * 0.955, w, h), (10, 16, 34))
    return finish(img, w, h)

def sc_tokyo(w, h):
    img, d = canvas(w, h, (10, 14, 34), (40, 54, 92), "tok")
    # spotlight cones
    for sx in (0.16, 0.84):
        P(d, [(w * sx, 0), (w * (sx - 0.10 if sx < 0.5 else sx + 0.02), h), (w * (sx + 0.30 if sx < 0.5 else sx + 0.22), h)], (52, 66, 104))
    glow(img, w * 0.5, h * 0.72, 52, (170, 205, 255), 70)
    d = ImageDraw.Draw(img)
    # ice
    P(d, [(0, h), (w * 0.10, h * 0.60), (w * 0.90, h * 0.60), (w, h)], (196, 220, 238))
    for i in range(7):
        y = h * (0.68 + 0.045 * i)
        L(d, [(w * (0.06 + 0.02 * i), y), (w * (0.94 - 0.02 * i), y)], (168, 196, 222), 1)
    # skater silhouette in spin pose, centre
    cx, cy = w * 0.5, h * 0.60
    E(d, (cx - 3.4, cy - h * 0.34, cx + 3.4, cy - h * 0.34 + 6.8), (14, 18, 30))
    L(d, [(cx, cy - h * 0.27), (cx - 1, cy - h * 0.02)], (14, 18, 30), 3.2)          # torso+standing leg
    L(d, [(cx - 1, cy - h * 0.02), (cx - 2, cy + h * 0.16)], (14, 18, 30), 2.4)     # to skate
    L(d, [(cx, cy - h * 0.10), (cx + w * 0.115, cy - h * 0.20)], (14, 18, 30), 2.4)  # free leg back
    L(d, [(cx + w * 0.115, cy - h * 0.20), (cx + w * 0.15, cy - h * 0.135)], (14, 18, 30), 2.0)
    L(d, [(cx, cy - h * 0.235), (cx - w * 0.10, cy - h * 0.33)], (14, 18, 30), 2.2)  # arms
    L(d, [(cx, cy - h * 0.235), (cx + w * 0.095, cy - h * 0.345)], (14, 18, 30), 2.2)
    for sx, sy in [(0.40, 0.30), (0.60, 0.22), (0.44, 0.16), (0.57, 0.42)]:  # sparkles
        L(d, [(w * sx - 3, h * sy), (w * sx + 3, h * sy)], (255, 255, 255), 1.1)
        L(d, [(w * sx, h * sy - 3), (w * sx, h * sy + 3)], (255, 255, 255), 1.1)
    return finish(img, w, h)

def sc_oslo(w, h):
    img, d = canvas(w, h, (86, 120, 168), (196, 214, 228), "osl")
    rng = _rng("osl")
    for i in range(9):  # clouds
        x, y = rng.uniform(0, w), rng.uniform(0, h * 0.3)
        E(d, (x, y, x + w * 0.10, y + h * 0.10), (226, 234, 242))
    # plane side view, white with red tail (Norse-ish)
    fy = h * 0.46
    P(d, [(w * 0.10, fy + h * 0.10), (w * 0.16, fy - h * 0.06), (w * 0.80, fy - h * 0.10),
          (w * 0.90, fy + h * 0.02), (w * 0.86, fy + h * 0.14), (w * 0.20, fy + h * 0.16)], (240, 243, 246))
    P(d, [(w * 0.80, fy - h * 0.10), (w * 0.845, fy - h * 0.34), (w * 0.895, fy - h * 0.33), (w * 0.90, fy + h * 0.02)], (196, 40, 46))
    P(d, [(w * 0.38, fy + h * 0.10), (w * 0.50, fy + h * 0.30), (w * 0.60, fy + h * 0.29), (w * 0.52, fy + h * 0.085)], (206, 212, 220))
    for i in range(11):
        E(d, (w * (0.24 + 0.045 * i), fy - h * 0.015, w * (0.252 + 0.045 * i), fy + h * 0.045), (70, 110, 160))
    R(d, (w * 0.145, fy - h * 0.045, w * 0.185, fy + h * 0.03), (70, 110, 160))
    L(d, [(w * 0.10, fy + h * 0.155), (w * 0.86, fy + h * 0.135)], (150, 60, 60), 1.6)
    # terminal block far left with lit windows + jet bridge to the plane
    R(d, (0, h * 0.52, w * 0.13, h * 0.86), (70, 84, 104))
    windows(d, rng, w * 0.012, h * 0.56, w * 0.105, h * 0.24, 3, 2, p=0.7)
    L(d, [(w * 0.13, h * 0.60), (w * 0.185, h * 0.545)], (90, 100, 116), 2.2)
    # tarmac + terminal hint
    R(d, (0, h * 0.86, w, h), (52, 62, 78))
    L(d, [(0, h * 0.93), (w, h * 0.93)], (240, 200, 100), 1.6)
    # CANCELLED stamp (now with its word, sized to the plate)
    from PIL import ImageFont
    sw, sh = w * 0.355, h * 0.30
    sx, sy = w * 0.615, h * 0.05
    R(d, (sx, sy, sx + sw, sy + sh), None, (196, 30, 36), 2)
    import os as _os
    _fp512 = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "fonts", "LiberationSans-Bold.ttf")
    if not _os.path.exists(_fp512):
        _fp512 = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
    fnt = ImageFont.truetype(_fp512, int(11 * SS))
    txt = "CANCELLED"
    twd = d.textlength(txt, font=fnt)
    d.text((sx * SS + (sw * SS - twd) / 2, sy * SS + (sh * SS - 11 * SS) / 2), txt,
           font=fnt, fill=(196, 30, 36))
    return finish(img, w, h)

def sc_entebbe(w, h):
    img, d = canvas(w, h, (238, 205, 150), (214, 150, 92), "ent")
    glow(img, w * 0.82, h * 0.26, 30, (255, 230, 160), 90)
    d = ImageDraw.Draw(img)
    E(d, (w * 0.76, h * 0.08, w * 0.88, h * 0.34), (255, 236, 170))
    # distant hills behind everything (v3 depth)
    P(d, [(0, h * 0.99), (0, h * 0.84), (w * 0.18, h * 0.72), (w * 0.36, h * 0.85),
          (w * 0.52, h * 0.78), (w * 0.66, h * 0.88), (w, h * 0.82), (w, h * 0.99)], (198, 142, 88))
    # acacia tree right
    L(d, [(w * 0.80, h * 0.98), (w * 0.815, h * 0.52)], (90, 62, 34), 3.0)
    L(d, [(w * 0.815, h * 0.60), (w * 0.70, h * 0.44)], (90, 62, 34), 2.0)
    L(d, [(w * 0.815, h * 0.58), (w * 0.93, h * 0.42)], (90, 62, 34), 2.0)
    P(d, [(w * 0.62, h * 0.44), (w * 0.815, h * 0.34), (w * 1.0, h * 0.44), (w * 0.90, h * 0.50), (w * 0.70, h * 0.50)], (84, 110, 52))
    # vaccine vial big left with red cross
    R(d, (w * 0.10, h * 0.30, w * 0.235, h * 0.92), (238, 244, 246))
    R(d, (w * 0.10, h * 0.30, w * 0.235, h * 0.44), (30, 150, 110))
    R(d, (w * 0.115, h * 0.16, w * 0.22, h * 0.30), (120, 128, 138))
    R(d, (w * 0.10, h * 0.60, w * 0.235, h * 0.92), (206, 232, 236))
    R(d, (w * 0.148, h * 0.665, w * 0.187, h * 0.845), (200, 40, 44))
    R(d, (w * 0.128, h * 0.725, w * 0.207, h * 0.785), (200, 40, 44))
    # microscope centre
    L(d, [(w * 0.44, h * 0.30), (w * 0.50, h * 0.52)], (30, 34, 44), 3.4)
    R(d, (w * 0.415, h * 0.20, w * 0.455, h * 0.33), (30, 34, 44))
    L(d, [(w * 0.475, h * 0.52), (w * 0.475, h * 0.66)], (30, 34, 44), 2.6)
    R(d, (w * 0.36, h * 0.66, w * 0.60, h * 0.72), (30, 34, 44))
    L(d, [(w * 0.38, h * 0.92), (w * 0.58, h * 0.92)], (30, 34, 44), 3.0)
    L(d, [(w * 0.48, h * 0.72), (w * 0.48, h * 0.92)], (30, 34, 44), 2.6)
    E(d, (w * 0.545, h * 0.60, w * 0.575, h * 0.68), (240, 200, 100))
    # birds (v3 detail; hills are drawn behind the vial, earlier)
    for bx, by in [(0.30, 0.16), (0.42, 0.11), (0.55, 0.19)]:
        L(d, [(w * bx - 3, h * by), (w * bx, h * by - 2.2)], (90, 70, 50), 1.1)
        L(d, [(w * bx, h * by - 2.2), (w * bx + 3, h * by)], (90, 70, 50), 1.1)
    # cold box with red cross beside the microscope (trial supplies)
    R(d, (w * 0.615, h * 0.70, w * 0.72, h * 0.93), (238, 240, 238))
    R(d, (w * 0.615, h * 0.70, w * 0.72, h * 0.775), (30, 150, 110))
    R(d, (w * 0.652, h * 0.815, w * 0.683, h * 0.905), (200, 40, 44))
    R(d, (w * 0.640, h * 0.842, w * 0.695, h * 0.878), (200, 40, 44))
    # ground + grass tufts
    R(d, (0, h * 0.965, w, h), (120, 84, 44))
    rng = _rng("ent")
    for i in range(22):
        x = rng.uniform(0, w)
        L(d, [(x, h * 0.99), (x - 1.5, h * 0.90)], (96, 120, 58), 1.1)
        L(d, [(x, h * 0.99), (x + 1.8, h * 0.905)], (96, 120, 58), 1.1)
    return finish(img, w, h)

def sc_seoul(w, h):
    img, d = canvas(w, h, (250, 176, 96), (120, 90, 96), "seo")
    glow(img, w * 0.14, h * 0.4, 34, (255, 216, 140), 110)
    d = ImageDraw.Draw(img)
    E(d, (w * 0.065, h * 0.16, w * 0.215, h * 0.62), (255, 226, 150))
    # distant shore mountains (far side)
    P(d, [(w * 0.55, h * 0.58), (w * 0.68, h * 0.30), (w * 0.80, h * 0.58)], (96, 74, 88))
    P(d, [(w * 0.74, h * 0.58), (w * 0.88, h * 0.36), (w, h * 0.58)], (110, 84, 96))
    # sea
    R(d, (0, h * 0.58, w, h), (36, 74, 110))
    rng = _rng("seo")
    for i in range(18):
        x = rng.uniform(0, w); y = rng.uniform(h * 0.64, h * 0.96)
        L(d, [(x, y), (x + rng.uniform(4, 12), y)], (120, 170, 205), 1)
    # wooden fishing boat with mast + sail, six figures aboard
    by = h * 0.60
    P(d, [(w * 0.16, by), (w * 0.84, by), (w * 0.76, h * 0.86), (w * 0.26, h * 0.86)], (96, 60, 34))
    P(d, [(w * 0.16, by), (w * 0.84, by), (w * 0.82, by + h * 0.07), (w * 0.19, by + h * 0.07)], (122, 80, 46))
    L(d, [(w * 0.55, by), (w * 0.55, h * 0.10)], (70, 44, 26), 2.2)
    P(d, [(w * 0.55, h * 0.12), (w * 0.55, h * 0.56), (w * 0.76, h * 0.56)], (238, 230, 205))
    P(d, [(w * 0.55, h * 0.16), (w * 0.55, h * 0.52), (w * 0.40, h * 0.52)], (214, 196, 160))
    for i, fx in enumerate((0.26, 0.33, 0.42, 0.63, 0.70, 0.78)):
        person(d, w * fx, by - 1, h * 0.30, (30, 26, 26), "stand" if i % 2 else "sit")
    # reflection
    L(d, [(w * 0.3, h * 0.93), (w * 0.72, h * 0.93)], (150, 120, 90), 1.4)
    return finish(img, w, h)

SCENES = {"wellington": sc_wellington, "archer": sc_archer, "shanghai": sc_shanghai,
          "kyiv": sc_kyiv, "newyork": sc_newyork, "mombasa": sc_mombasa,
          "london": sc_london, "berlin": sc_berlin, "brussels": sc_brussels,
          "tokyo": sc_tokyo, "oslo": sc_oslo, "entebbe": sc_entebbe, "seoul": sc_seoul}
