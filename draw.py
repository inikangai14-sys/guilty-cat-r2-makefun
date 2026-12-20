#!/usr/bin/env python3
"""Guilty Cat R2 — interrogation spotlight, wordless. Fresh PIL generator.
Renders at 2x and downscales to a crisp 1024x1024 entry.png."""
import math, random
from PIL import Image, ImageDraw, ImageFilter

S = 2                      # supersample
W = 1024 * S
def p(x, y): return (x * S, y * S)
def box(x0, y0, x1, y1): return [x0 * S, y0 * S, x1 * S, y1 * S]

random.seed(7)
img = Image.new("RGB", (W, W), (10, 26, 38))
d = ImageDraw.Draw(img, "RGBA")

# ---- background: teal-navy vertical gradient + vignette ----
for y in range(W):
    t = y / W
    r = int(16 + 6 * t); g = int(42 - 14 * t); b = int(58 - 20 * t)
    d.line([(0, y), (W, y)], fill=(r, g, b))
# floor
for y in range(int(760 * S), W):
    t = (y / S - 760) / 264
    d.line([(0, y), (W, y)], fill=(int(24 + 14 * t), int(44 + 8 * t), int(52 + 2 * t)))
d.line([p(0, 760), p(1024, 760)], fill=(70, 110, 115, 90), width=3 * S)

# ---- spotlight cone + pool (soft) ----
spot = Image.new("RGBA", (W, W), (0, 0, 0, 0))
sd = ImageDraw.Draw(spot)
sd.polygon([p(430, -20), p(590, -20), p(920, 830), p(90, 830)], fill=(255, 214, 140, 62))
sd.ellipse(box(70, 700, 950, 940), fill=(255, 220, 155, 70))
spot = spot.filter(ImageFilter.GaussianBlur(38 * S))
img.paste(Image.alpha_composite(img.convert("RGBA"), spot).convert("RGB"), (0, 0))
d = ImageDraw.Draw(img, "RGBA")
# hanging lamp hint at top
d.line([p(512, 0), p(512, 46)], fill=(8, 14, 20), width=7 * S)
d.polygon([p(452, 92), p(572, 92), p(540, 42), p(484, 42)], fill=(18, 30, 40))
d.ellipse(box(470, 82, 554, 104), fill=(255, 226, 160))

# soft shadows
sh = Image.new("RGBA", (W, W), (0, 0, 0, 0)); shd = ImageDraw.Draw(sh)
shd.ellipse(box(150, 852, 660, 945), fill=(0, 0, 0, 130))
shd.ellipse(box(585, 862, 1010, 965), fill=(0, 0, 0, 140))
img.paste(Image.alpha_composite(img.convert("RGBA"), sh.filter(ImageFilter.GaussianBlur(16 * S))).convert("RGB"), (0, 0))
d = ImageDraw.Draw(img, "RGBA")

ORANGE = (238, 145, 62); ORANGE_D = (203, 105, 38); CREAM = (255, 236, 205)
PINK = (240, 130, 140); BROWN = (92, 52, 28); COFFEE = (74, 40, 20)

# ---- tail: long, sneaking along floor to the mug handle (drawn first) ----
tail_pts = [(560, 820), (655, 858), (765, 845), (845, 785), (878, 705), (872, 648)]
for wdt, col in [(46, ORANGE_D), (38, ORANGE)]:
    d.line([p(x, y) for x, y in tail_pts], fill=col, width=wdt * S, joint="curve")
    for x, y in tail_pts:
        d.ellipse(box(x - wdt // 2, y - wdt // 2, x + wdt // 2, y + wdt // 2), fill=col)
for x, y in [(668, 856), (770, 842), (848, 778), (876, 700)]:
    d.line([p(x, y - 18), p(x + 8, y + 18)], fill=ORANGE_D, width=11 * S)

# ---- body: sitting formally upright, haunches + torso ----
d.ellipse(box(185, 600, 640, 915), fill=ORANGE)                    # haunches
d.ellipse(box(240, 520, 590, 900), fill=ORANGE)                    # torso
d.ellipse(box(318, 585, 512, 875), fill=CREAM)                     # chest bib
for y in (665, 735, 805):                                          # haunch stripes
    d.line([p(232, y), p(292, y + 16)], fill=ORANGE_D, width=13 * S)
    d.line([p(592, y), p(532, y + 16)], fill=ORANGE_D, width=13 * S)
# front legs straight down, paws pressed neatly together (innocent!)
for x0 in (352, 424):
    d.rounded_rectangle(box(x0, 690, x0 + 56, 892), radius=26 * S, fill=ORANGE)
    d.ellipse(box(x0 - 8, 862, x0 + 66, 916), fill=CREAM)
    for tx in (x0 + 16, x0 + 36):
        d.line([p(tx, 884), p(tx, 906)], fill=(190, 140, 110), width=4 * S)
d.line([p(416, 700), p(416, 890)], fill=ORANGE_D, width=5 * S)

# ---- GIANT head (focal, ~45% of width) ----
HX, HY = 412, 372
# flattened guilty ears, splayed sideways
d.polygon([p(238, 300), p(120, 205), p(300, 190)], fill=ORANGE)
d.polygon([p(586, 300), p(704, 205), p(524, 190)], fill=ORANGE)
d.polygon([p(242, 282), p(168, 222), p(288, 214)], fill=PINK)
d.polygon([p(582, 282), p(656, 222), p(536, 214)], fill=PINK)
d.ellipse(box(HX - 232, HY - 205, HX + 232, HY + 205), fill=ORANGE)
# cheek fluff
for sx in (-1, 1):
    for i, dy in enumerate((-30, 35, 100)):
        x = HX + sx * 218
        d.polygon([p(x, HY + dy), p(x + sx * 52, HY + dy + 42), p(x - sx * 6, HY + dy + 72)], fill=ORANGE)
# forehead tabby stripes
for dx, ln in ((-78, 58), (-28, 74), (26, 74), (78, 58)):
    d.line([p(HX + dx, HY - 196), p(HX + dx * 0.82, HY - 196 + ln)], fill=ORANGE_D, width=15 * S)
# cream muzzle
d.ellipse(box(HX - 138, HY + 52, HX + 138, HY + 196), fill=CREAM)
# raised guilty brows
d.arc(box(HX - 168, HY - 128, HX - 38, HY - 38), 195, 340, fill=ORANGE_D, width=13 * S)
d.arc(box(HX + 38, HY - 128, HX + 168, HY - 38), 200, 345, fill=ORANGE_D, width=13 * S)
# huge side-eye eyes, pupils slid toward viewer/mug (right)
for ex in (HX - 104, HX + 104):
    d.ellipse(box(ex - 66, HY - 78, ex + 66, HY + 62), fill=(255, 252, 244))
    d.ellipse(box(ex - 66, HY - 78, ex + 66, HY + 62), outline=(120, 66, 30), width=5 * S)
    px, py = ex + 30, HY - 4                                       # side-eye offset
    d.ellipse(box(px - 34, py - 44, px + 34, py + 44), fill=(64, 140, 92))   # iris
    d.ellipse(box(px - 15, py - 38, px + 15, py + 38), fill=(16, 14, 12))    # pupil
    d.ellipse(box(px + 2, py - 34, px + 20, py - 16), fill=(255, 255, 255))
    d.arc(box(ex - 66, HY - 86, ex + 66, HY + 40), 180, 360, fill=ORANGE_D, width=9 * S)  # lid
# nose + small crooked guilty mouth
d.polygon([p(HX - 27, HY + 86), p(HX + 27, HY + 86), p(HX, HY + 118)], fill=(226, 96, 110))
d.line([p(HX, HY + 118), p(HX, HY + 132)], fill=(150, 90, 70), width=5 * S)
# wavy, lopsided guilty mouth (not a smile)
wave = [(HX - 56 + i * 14, HY + 140 + (7 if i % 2 else -4) + i * 2) for i in range(9)]
d.line([p(x, y) for x, y in wave], fill=(150, 90, 70), width=6 * S, joint="curve")
# coffee drop on the nose/chin — evidence!
d.ellipse(box(HX + 34, HY + 96, HX + 58, HY + 130), fill=COFFEE)
d.polygon([p(HX + 36, HY + 104), p(HX + 56, HY + 104), p(HX + 46, HY + 82)], fill=COFFEE)
d.ellipse(box(HX + 40, HY + 104, HX + 48, HY + 116), fill=(200, 150, 105))
# nervous sweat drop flying off the temple
d.ellipse(box(HX + 238, HY - 168, HX + 272, HY - 118), fill=(150, 205, 235))
d.polygon([p(HX + 240, HY - 154), p(HX + 270, HY - 154), p(HX + 255, HY - 188)], fill=(150, 205, 235))
d.ellipse(box(HX + 247, HY - 152, HX + 258, HY - 132), fill=(225, 245, 255))
# droopy whiskers
for sx in (-1, 1):
    for i, dy in enumerate((92, 122, 152)):
        x0 = HX + sx * 92; x1 = HX + sx * (238 + i * 8)
        d.line([p(x0, HY + dy - 18), p((x0 + x1) // 2, HY + dy + 6), p(x1, HY + dy + 34)],
               fill=(255, 244, 224, 215), width=5 * S)

# ---- GIANT red mug, knocked over on its side (foreground right) ----
# handle arching up from the body — the tail tip grips it
d.arc(box(768, 560, 962, 760), 180, 360, fill=(190, 34, 40), width=36 * S)
# body lying on its side, mouth at left, base at right, slight taper
d.polygon([p(648, 668), p(940, 640), p(962, 862), p(648, 884)], fill=(214, 44, 48))
d.ellipse(box(902, 640, 982, 862), fill=(186, 36, 42))              # base end
d.polygon([p(652, 672), p(928, 646), p(934, 702), p(652, 728)], fill=(236, 82, 82))  # top sheen
d.rounded_rectangle(box(700, 700, 748, 845), radius=22 * S, fill=(240, 110, 108))    # highlight
# open mouth facing left/camera, coffee still inside
d.ellipse(box(592, 660, 706, 892), fill=(246, 240, 228))
d.ellipse(box(612, 682, 690, 870), fill=COFFEE)
d.ellipse(box(624, 706, 672, 790), fill=(122, 78, 44))
# the tail itself, snaking in FRONT of the mug up to the handle (the joke!)
def spline(pts, n=90):
    ext = [pts[0]] + pts + [pts[-1]]; out = []
    for i in range(len(ext) - 3):
        p0, p1, p2, p3 = ext[i:i + 4]
        for j in range(n // (len(pts) - 1)):
            t = j / (n // (len(pts) - 1)); t2, t3 = t * t, t * t * t
            out.append(tuple(0.5 * ((2 * p1[k]) + (-p0[k] + p2[k]) * t +
                        (2 * p0[k] - 5 * p1[k] + 4 * p2[k] - p3[k]) * t2 +
                        (-p0[k] + 3 * p1[k] - 3 * p2[k] + p3[k]) * t3) for k in (0, 1)))
    return out + [pts[-1]]
front_tail = spline([(572, 806), (662, 852), (772, 840), (846, 756), (870, 648), (873, 600)])
for wdt, col in [(44, ORANGE_D), (36, ORANGE)]:
    d.line([p(x, y) for x, y in front_tail], fill=col, width=wdt * S, joint="curve")
    for x, y in front_tail[::6]:
        d.ellipse(box(x - wdt // 2, y - wdt // 2, x + wdt // 2, y + wdt // 2), fill=col)
for x, y in [(688, 852), (782, 832), (848, 748)]:
    d.line([p(x, y - 17), p(x + 9, y + 17)], fill=ORANGE_D, width=11 * S)
# tail tip wrapped twice around the handle top
d.ellipse(box(836, 546, 910, 620), fill=ORANGE)
d.arc(box(836, 546, 910, 620), 290, 140, fill=ORANGE_D, width=10 * S)
d.arc(box(844, 556, 902, 612), 290, 140, fill=ORANGE_D, width=8 * S)

# ---- coffee puddle flowing toward camera + paw-print trail ----
pud = [(600, 905), (730, 872), (880, 882), (985, 925), (960, 995), (800, 1024),
       (585, 1012), (520, 958), (548, 920)]
d.polygon([p(x, y) for x, y in spline(pud + [pud[0]], n=140)], fill=COFFEE)
inner = [(630, 918), (770, 892), (900, 905), (880, 950), (705, 965), (600, 948)]
d.polygon([p(x, y) for x, y in spline(inner + [inner[0]], n=110)], fill=(96, 58, 32))
for x, y, rx, ry in [(720, 925, 62, 13), (845, 960, 80, 15), (640, 982, 48, 10)]:
    d.ellipse(box(x - rx, y - ry, x + rx, y + ry), fill=(190, 140, 95, 150))
# stream pouring from mug mouth down into puddle
d.polygon([p(618, 838), p(662, 852), p(690, 918), p(622, 922)], fill=COFFEE)
# paw prints: from puddle back to the innocent paws
def paw(cx, cy, s, ang):
    ca, sa = math.cos(ang), math.sin(ang)
    def rot(dx, dy): return p(cx + (dx * ca - dy * sa) * s, cy + (dx * sa + dy * ca) * s)
    pts = [rot(16 * math.cos(t), 13 * math.sin(t)) for t in [i * math.pi / 10 for i in range(20)]]
    d.polygon(pts, fill=(80, 46, 24, 235))
    for dx, dy in [(-17, -14), (-6, -20), (6, -20), (17, -14)]:
        c = rot(dx, dy); r = 6.5 * s * S
        d.ellipse([c[0] - r, c[1] - r, c[0] + r, c[1] + r], fill=(80, 46, 24, 235))
paw(560, 935, 1.0, -0.5); paw(512, 905, 0.92, -0.9); paw(540, 965, 0.9, -0.3)
# splashes
for x, y, r in [(585, 862, 8), (560, 905, 6), (975, 900, 7)]:
    d.ellipse(box(x - r, y - r, x + r, y + r), fill=COFFEE)

# vignette
vig = Image.new("L", (W, W), 0); vd = ImageDraw.Draw(vig)
vd.ellipse(box(-260, -260, 1284, 1284), fill=255)
vig = vig.filter(ImageFilter.GaussianBlur(120 * S))
black = Image.new("RGB", (W, W), (4, 10, 16))
img = Image.composite(img, black, vig.point(lambda v: int(90 + v * 165 / 255)))

out = img.resize((1024, 1024), Image.LANCZOS)
out.save("entry.png", optimize=True)
out.resize((300, 300), Image.LANCZOS).save("preview-300.png")
print("wrote entry.png + preview-300.png")
