# THE MERIDIAN POST v2 — fresh renderer (Path B).
# Same slate, same layout geometry as the counting entry; the 13 scene
# illustrations are redrawn at winner craft class (see scenes.py).
# Deterministic: no clocks, no unseeded randomness; two runs byte-identical.
import math, os, sys
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import slate
from scenes import SCENES

W = H = 1024
M = 14                      # page margin
PAPER = (247, 241, 227)
INK = (18, 30, 52)
NAVY = (24, 42, 72)
NAVY2 = (16, 30, 54)
CRIMSON = (176, 42, 48)
GOLD = (233, 190, 92)
GRAY = (96, 100, 108)

FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")
_SYSFD = "/usr/share/fonts/truetype"
def _fp(name, sysrel):
    p = os.path.join(FD, name)
    return p if os.path.exists(p) else f"{_SYSFD}/{sysrel}"
F_SERIF_BLACK = _fp("NotoSerifDisplay-Black.ttf", "noto/NotoSerifDisplay-Black.ttf")
F_SERIF_B = _fp("LiberationSerif-Bold.ttf", "liberation/LiberationSerif-Bold.ttf")
F_SERIF_I = _fp("LiberationSerif-Italic.ttf", "liberation/LiberationSerif-Italic.ttf")
F_SANS = _fp("LiberationSans-Regular.ttf", "liberation/LiberationSans-Regular.ttf")
F_SANS_B = _fp("LiberationSans-Bold.ttf", "liberation/LiberationSans-Bold.ttf")

_cache = {}
def F(path, size):
    k = (path, size)
    if k not in _cache:
        _cache[k] = ImageFont.truetype(path, size)
    return _cache[k]

def tw(d, text, font):
    return d.textlength(text, font=font)

def fit(d, text, path, maxw, start, minimum=8):
    s = start
    while s > minimum and tw(d, text, F(path, s)) > maxw:
        s -= 1
    return F(path, s)

def wrap(d, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if tw(d, t, font) <= maxw:
            cur = t
        else:
            if cur: lines.append(cur)
            cur = wd
    if cur: lines.append(cur)
    return lines

def chip(d, x, y, label):
    """Confidence chip at top-right of a card header; returns nothing."""
    if label == "REPORTED":
        f = F(F_SANS_B, 10)
        wdt = tw(d, label, f) + 12
        d.rounded_rectangle([x - wdt, y - 3, x, y + 13], 6, fill=(30, 122, 70))
        d.text((x - wdt + 6, y - 1), label, font=f, fill=(255, 255, 255))
    else:
        f = F(F_SANS_B, 10)
        d.text((x - tw(d, label, f), y), label, font=f, fill=(255, 255, 255))

def card_header(d, x, y, wdt, num, place):
    d.rectangle([x, y, x + wdt, y + 22], fill=NAVY2)
    f = F(F_SANS_B, 12)
    d.text((x + 7, y + 4), str(num), font=f, fill=GOLD)
    nw = tw(d, str(num), f)
    d.text((x + 13 + nw, y + 5), place, font=F(F_SANS_B, 11), fill=(255, 255, 255))

def tag_bar(d, x, y, wdt, tag):
    d.rectangle([x, y, x + wdt, y + 17], fill=NAVY2)
    f = fit(d, tag, F_SANS_B, wdt - 12, 10)
    d.text((x + 6, y + 3.5), tag, font=f, fill=(255, 255, 255))

def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- top bar
    d.rectangle([0, 0, W, 27], fill=NAVY2)
    d.text((M, 7), slate.TOP_LEFT, font=F(F_SANS_B, 12), fill=(255, 255, 255))
    r = slate.TOP_RIGHT
    d.text((W - M - tw(d, r, F(F_SANS_B, 12)), 7), r, font=F(F_SANS_B, 12), fill=(255, 255, 255))

    # ---- title + kicker
    f = fit(d, slate.TITLE, F_SERIF_BLACK, W - 2 * M, 84)
    d.text(((W - tw(d, slate.TITLE, f)) / 2, 30), slate.TITLE, font=f, fill=INK)
    f = fit(d, slate.KICKER, F_SERIF_I, W - 2 * M, 20)
    d.text(((W - tw(d, slate.KICKER, f)) / 2, 116), slate.KICKER, font=f, fill=CRIMSON)
    d.line([M, 142, W - M, 142], fill=INK, width=2)

    # ---- region chips
    labels = [f"{n} {c}" for n, c, _ in slate.REGIONS]
    f = F(F_SANS_B, 10.5 if False else 10)
    widths = [tw(d, t, f) + 14 for t in labels]
    total = sum(widths) + 6 * (len(labels) - 1)
    x = (W - total) / 2
    for (name, cnt, col), t, wdt in zip(slate.REGIONS, labels, widths):
        rgb = tuple(int(col[i:i + 2], 16) for i in (1, 3, 5))
        d.rounded_rectangle([x, 148, x + wdt, 164], 4, fill=rgb)
        d.text((x + 7, 151), t, font=f, fill=(255, 255, 255))
        x += wdt + 6

    # ---- stat strip (v3: trimmed 42->36px tall, space goes to ALSO)
    d.rectangle([M, 170, W - M, 206], fill=NAVY)
    colw = (W - 2 * M) / 6
    for i, (num, lab) in enumerate(slate.STATS):
        cx = M + colw * i + 10
        fn = fit(d, num, F_SERIF_B, colw - 18, 20, 15)
        d.text((cx, 174), num, font=fn, fill=(255, 255, 255))
        fl = fit(d, lab, F_SANS_B, colw - 16, 8, 6)
        d.text((cx, 194), lab, font=fl, fill=GOLD)

    # ---- timeline
    y = 212
    lab = "THE DAY IN UTC"
    d.text((M, y), lab, font=F(F_SANS_B, 10), fill=CRIMSON)
    x = M + tw(d, lab, F(F_SANS_B, 10)) + 14
    for t, ev in slate.TIMELINE:
        d.text((x, y), t, font=F(F_SANS_B, 10), fill=INK)
        x += tw(d, t, F(F_SANS_B, 10)) + 4
        d.text((x, y), ev, font=F(F_SANS, 10), fill=(60, 64, 72))
        x += tw(d, ev, F(F_SANS, 10)) + 13

    # ---- heroes (size unchanged in v3 — space for ALSO came from elsewhere)
    hy, hw, hh = 226, 326, 224
    for i, (key, num, place, chp, tag, section, head, deck, src) in enumerate(slate.HEROES):
        x = M + i * (hw + 9)
        card_header(d, x, hy, hw, num, place)
        chip(d, x + hw - 7, hy + 5, chp)
        img.paste(SCENES[key](hw, 96), (x, hy + 22))
        d = ImageDraw.Draw(img)
        tag_bar(d, x, hy + 118, hw, tag)
        ty = hy + 138
        d.text((x + 1, ty), section, font=F(F_SANS_B, 10), fill=CRIMSON)
        fh = fit(d, head, F_SERIF_B, hw - 2, 25, 17)
        d.text((x, ty + 13), head, font=fh, fill=INK)
        fd = F(F_SANS, 11.5)
        ly = ty + 44
        for ln in wrap(d, deck, fd, hw - 2):
            d.text((x, ly), ln, font=fd, fill=(40, 44, 52))
            ly += 13
        d.text((x, hy + 219), src, font=F(F_SANS, 9.5), fill=GRAY)

    # ---- mids (2 rows of 5; v3 row pitch 176->166, scene size unchanged)
    mw = (W - 2 * M - 4 * 8) / 5
    for row in range(2):
        my = 458 + row * 166
        for c in range(5):
            key, num, place, chp, tag, section, head, deck, src = slate.MIDS[row * 5 + c]
            x = M + c * (mw + 8)
            card_header(d, x, my, mw, num, place)
            chip(d, x + mw - 6, my + 5, chp)
            img.paste(SCENES[key](int(mw), 46), (int(round(x)), my + 22))
            d = ImageDraw.Draw(img)
            tag_bar(d, x, my + 68, mw, tag)
            ty = my + 89
            d.text((x + 1, ty), section, font=F(F_SANS_B, 8.5), fill=CRIMSON)
            fh = fit(d, head, F_SERIF_B, mw - 2, 16.5, 12)
            d.text((x, ty + 11), head, font=fh, fill=INK)
            fd = F(F_SANS, 10)
            ly = ty + 30
            for ln in wrap(d, deck, fd, mw - 2):
                d.text((x, ly), ln, font=fd, fill=(40, 44, 52))
                ly += 12
            d.text((x, my + 155), src, font=F(F_SANS, 8.5), fill=GRAY)

    # ---- ALSO + map (v3 rewrite)
    # Named defects fixed here: (1) v2's map-side brief column was fitted
    # down to 6.5px and still overran its 180px column into the map's dot
    # field (dots began x=756, brief ink reached ~x=810). v3: brief zone
    # ends at x=776, the map starts at x=786 — a hard 10px gutter, and no
    # brief can overflow because every brief is word-wrapped, never
    # font-shrunk. (2) v2 briefs were one-line fragments at 9px fitted to
    # 6.5px; v3 briefs are complete explanations at a FIXED 9.5px, two
    # lines each, in four columns. Space came from stat/timeline/title
    # trims, mid row pitch and DATE CHECK pitch — never from the heroes.
    ay = 794
    d.line([M, ay - 4, W - M, ay - 4], fill=INK, width=1)
    d.text((M, ay), "ALSO ON FRIDAY 27 NOVEMBER", font=F(F_SANS_B, 12), fill=INK)
    briefs = {b[0]: b for b in slate.BRIEFS}
    MAPX = 786
    colx = [M + i * 193 for i in range(4)]          # 14, 207, 400, 593
    colwdt = 183                                    # col4 ends 776 < 786
    fy = ay + 15
    FB, FR = F(F_SANS_B, 9.5), F(F_SANS, 9.5)
    for ci, col in enumerate(slate.BRIEF_COLS):
        for ri, num in enumerate(col):
            _, place, text, bands = briefs[num]
            yy = fy + ri * 19.6
            # flag chip
            fx, fw, fhgt = colx[ci], 15, 10
            nb = len(bands)
            for bi, bc in enumerate(bands):
                if bc.startswith("dot:"):
                    d.rectangle([fx, yy + 1 + bi * fhgt / nb, fx + fw, yy + 1 + (bi + 1) * fhgt / nb], fill=(255, 255, 255))
                    d.ellipse([fx + 4.5, yy + 3, fx + 10.5, yy + 9], fill=tuple(int(bc[5:][i:i + 2], 16) for i in (1, 3, 5)))
                else:
                    rgb = tuple(int(bc[i:i + 2], 16) for i in (1, 3, 5))
                    d.rectangle([fx, yy + 1 + bi * fhgt / nb, fx + fw, yy + 1 + (bi + 1) * fhgt / nb], fill=rgb)
            d.rectangle([fx, yy + 1, fx + fw, yy + 1 + fhgt], outline=(120, 120, 120))
            tx = fx + fw + 5
            ns = str(num)
            d.text((tx, yy), ns, font=F(F_SANS_B, 9.5), fill=CRIMSON)
            tx += tw(d, ns, F(F_SANS_B, 9.5)) + 4
            # segmented wrap: bold place + regular explanation, hanging indent
            tokens = [(wd, FB, INK) for wd in (place + " \u2014").split()]
            tokens += [(wd, FR, (40, 44, 52)) for wd in text.split()]
            avail = colx[ci] + colwdt - tx
            lines, cur, curw = [], [], 0.0
            for wd, fnt, colr in tokens:
                wdw = tw(d, wd, fnt)
                add = wdw if not cur else wdw + tw(d, " ", fnt)
                if cur and curw + add > avail:
                    lines.append(cur); cur, curw = [(wd, fnt, colr)], wdw
                else:
                    cur.append((wd, fnt, colr)); curw += add
            if cur: lines.append(cur)
            assert len(lines) <= 2, f"brief {num} wraps to {len(lines)} lines"
            for li, line in enumerate(lines):
                lx = tx
                for wd, fnt, colr in line:
                    d.text((lx, yy + li * 9.8), wd, font=fnt, fill=colr)
                    lx += tw(d, wd, fnt) + tw(d, " ", fnt)

    # map (dot world, lon/lat polygons) — starts x=786, clear of all briefs
    mx, mwdt = MAPX, W - M - MAPX
    d.text((mx, ay), "WHERE IT HAPPENED", font=F(F_SANS_B, 10), fill=INK)
    d.text((mx, ay + 12), "pins = pictured stories", font=F(F_SANS, 8.5), fill=GRAY)
    draw_map(d, mx, ay + 26, mwdt, 84)

    # ---- DATE CHECK (v3: pitch trimmed but audited — title 8px, clause
    # 7px at +7.5, item pitch 16: no line touches the next, box 46 tall)
    dy = 967
    d.rectangle([M, dy, W - M, 1013], outline=CRIMSON, width=2)
    d.text((M + 8, dy + 3), "DATE CHECK", font=F(F_SANS_B, 11), fill=CRIMSON)
    intro_x = M + 8 + tw(d, "DATE CHECK", F(F_SANS_B, 11)) + 10
    fi = fit(d, slate.DATE_CHECK_INTRO, F_SANS, W - M - 8 - intro_x, 9.5, 7)
    d.text((intro_x, dy + 4), slate.DATE_CHECK_INTRO, font=fi, fill=(40, 44, 52))
    cw4 = (W - 2 * M - 24) / 4
    for i, (ttl, clause) in enumerate(slate.DATE_CHECK):
        cx = M + 8 + (i % 4) * cw4
        cy = dy + 13.5 + (i // 4) * 16
        ft = fit(d, ttl, F_SANS_B, cw4 - 6, 8, 6.5)
        d.text((cx, cy), ttl, font=ft, fill=INK)
        fs = fit(d, clause, F_SANS, cw4 - 6, 7, 6.5)
        d.text((cx, cy + 7.5), clause, font=fs, fill=(90, 60, 40))

    # ---- footer
    ff = fit(d, slate.FOOTER, F_SANS, W - 2 * M, 8, 7)
    d.text((M, 1015), slate.FOOTER, font=ff, fill=(70, 74, 82))
    return img

# continent polygons (lon, lat) — coarse, for the dot map
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 68), (-95, 70), (-85, 66), (-80, 62), (-78, 58), (-85, 55), (-92, 57), (-95, 50), (-90, 46), (-84, 42), (-76, 40), (-70, 42), (-66, 45), (-60, 47), (-65, 50), (-80, 44), (-76, 36), (-76, 30), (-81, 26), (-84, 30), (-90, 29), (-97, 26), (-97, 20), (-105, 20), (-110, 24), (-114, 29), (-120, 34), (-124, 40), (-124, 47), (-130, 55), (-145, 60), (-158, 58), (-168, 60)],
    [(-80, 9), (-72, 12), (-62, 10), (-52, 5), (-44, -3), (-35, -8), (-40, -15), (-48, -22), (-58, -30), (-62, -35), (-65, -41), (-68, -48), (-68, -54), (-73, -50), (-73, -40), (-72, -30), (-70, -20), (-75, -15), (-79, -8), (-81, -4), (-80, 2)],
    [(-6, 36), (0, 38), (3, 42), (8, 44), (10, 44), (12, 42), (14, 40), (16, 38), (18, 40), (20, 40), (23, 36), (26, 38), (28, 36), (30, 36), (32, 36), (34, 31), (36, 30), (38, 28), (40, 26), (43, 20), (48, 14), (52, 12), (55, 12), (58, 16), (60, 22), (58, 24), (52, 25), (50, 27), (48, 28), (44, 29), (40, 31), (36, 34), (32, 35), (28, 34), (22, 33), (16, 32), (10, 34), (5, 34), (0, 35), (-6, 33), (-10, 31), (-14, 26), (-16, 20), (-17, 15), (-15, 11), (-12, 8), (-8, 5), (-4, 5), (2, 6), (6, 4), (9, 4), (13, -2), (12, -8), (14, -14), (16, -20), (18, -28), (20, -35), (26, -34), (30, -28), (32, -24), (34, -18), (36, -12), (39, -6), (40, -2), (41, 2), (46, 6), (50, 10), (48, 12), (43, 18), (40, 24), (38, 28), (35, 30), (32, 31), (28, 32), (22, 33), (16, 32), (10, 34), (0, 35)],
    [(-10, 36), (-9, 43), (-2, 44), (-1, 46), (-5, 48), (-2, 50), (2, 51), (5, 53), (8, 55), (8, 57), (10, 59), (5, 60), (5, 62), (12, 64), (18, 66), (25, 68), (30, 66), (28, 62), (24, 60), (22, 58), (24, 56), (28, 54), (30, 50), (28, 46), (30, 42), (28, 40), (24, 38), (20, 40), (16, 38), (12, 40), (10, 44), (6, 43), (3, 42), (0, 38), (-6, 36)],
    [(-10, 36), (0, 35), (10, 34), (22, 33), (28, 32), (32, 31), (36, 34), (40, 31), (44, 29), (48, 28), (52, 25), (58, 24), (60, 22), (58, 16), (55, 12), (52, 12), (48, 14), (44, 20), (40, 26), (38, 28), (44, 38), (48, 40), (50, 44), (48, 50), (44, 56), (40, 60), (44, 64), (50, 66), (60, 68), (75, 68), (90, 70), (105, 72), (120, 72), (135, 71), (150, 70), (165, 68), (178, 66), (178, 62), (162, 60), (158, 52), (150, 48), (142, 46), (140, 40), (135, 35), (130, 33), (126, 36), (122, 32), (120, 26), (112, 22), (108, 16), (106, 9), (103, 2), (100, 8), (98, 14), (94, 17), (90, 21), (86, 20), (80, 14), (77, 8), (73, 16), (68, 22), (62, 24), (58, 24), (52, 25), (48, 28), (44, 29), (40, 31), (36, 34), (32, 31), (28, 32), (22, 33), (10, 34), (0, 35)],
    [(95, 5), (100, 2), (104, -2), (110, -4), (114, -6), (119, -8), (124, -10), (130, -11), (136, -12), (141, -13), (146, -15), (150, -20), (153, -26), (150, -32), (147, -38), (140, -38), (135, -34), (129, -32), (124, -33), (118, -35), (114, -33), (110, -30), (106, -24), (103, -18), (100, -12), (97, -8), (95, 5)],
    [(166, -46), (172, -41), (174, -37), (176, -38), (174, -42), (169, -47), (166, -46)],
]

def _inpoly(x, y, poly):
    inside = False
    n = len(poly)
    for i in range(n):
        x1, y1 = poly[i]; x2, y2 = poly[(i + 1) % n]
        if (y1 > y) != (y2 > y):
            xin = (x2 - x1) * (y - y1) / (y2 - y1) + x1
            if x < xin: inside = not inside
    return inside

def draw_map(d, x, y, w, h):
    step = 4.6
    cols = int(w / step); rows = int(h / step)
    for r in range(rows):
        lat = 78 - (r / rows) * 140
        for c in range(cols):
            lon = -172 + (c / cols) * 352
            if any(_inpoly(lon, lat, p) for p in CONTINENTS):
                cx, cy = x + c * step + 1.6, y + r * step + 1.6
                d.ellipse([cx - 1.15, cy - 1.15, cx + 1.15, cy + 1.15], fill=(178, 160, 118))
    def proj(lon, lat):
        return (x + (lon + 172) / 352 * w, y + (78 - lat) / 140 * h)
    # de-collision nudges for the Europe cluster
    nudge = {7: (-7, -3), 8: (5, -5), 9: (-3, 6), 11: (3, -7), 4: (7, 2),
             1: (-5, 0), 3: (-10, 8), 10: (9, -3), 13: (-2, -8), 6: (10, 5), 12: (-6, -3)}
    for num, (lon, lat) in sorted(slate.PINS.items()):
        px, py = proj(lon, lat)
        dx, dy = nudge.get(num, (0, 0))
        px, py = px + dx, py + dy
        d.ellipse([px - 7.5, py - 7.5, px + 7.5, py + 7.5], fill=CRIMSON, outline=(255, 255, 255), width=1)
        s = str(num)
        f = F(F_SANS_B, 9 if len(s) < 2 else 8)
        d.text((px - tw(d, s, f) / 2, py - 5.5), s, font=f, fill=(255, 255, 255))

def main(out=None):
    img = render()
    out = out or os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, optimize=False)
    return out

if __name__ == "__main__":
    print(main(sys.argv[1] if len(sys.argv) > 1 else None))
