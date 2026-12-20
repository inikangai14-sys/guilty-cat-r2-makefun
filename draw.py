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

# ---- spotlight cone + pool (bright warm interrogation cone) ----
spot = Image.new("RGBA", (W, W), (0, 0, 0, 0))
sd = ImageDraw.Draw(spot)
sd.polygon([p(438, -20), p(586, -20), p(945, 860), p(60, 860)], fill=(255, 208, 128, 78))
sd.polygon([p(472, -20), p(552, -20), p(830, 850), p(180, 850)], fill=(255, 226, 165, 72))
sd.ellipse(box(45, 690, 985, 955), fill=(255, 222, 158, 92))
sd.ellipse(box(210, 725, 820, 920), fill=(255, 236, 190, 70))
spot = spot.filter(ImageFilter.GaussianBlur(34 * S))
img.paste(Image.alpha_composite(img.convert("RGBA"), spot).convert("RGB"), (0, 0))
d = ImageDraw.Draw(img, "RGBA")
# hanging lamp hint at top
d.line([p(512, 0), p(512, 40)], fill=(8, 14, 20), width=7 * S)
d.polygon([p(446, 94), p(578, 94), p(542, 38), p(482, 38)], fill=(16, 28, 38))
d.ellipse(box(464, 82, 560, 108), fill=(255, 232, 172))
d.ellipse(box(486, 88, 538, 104), fill=(255, 248, 220))

# ---- shading helpers: soft gradient light/shadow clipped to a shape ----
from PIL import ImageChops
def clipped_shade(mask, shadow_box, shadow_rgba, hi_box, hi_rgba, blur=30):
    ov = Image.new("RGBA", (W, W), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    if shadow_box: od.ellipse(box(*shadow_box), fill=shadow_rgba)
    if hi_box: od.ellipse(box(*hi_box), fill=hi_rgba)
    ov = ov.filter(ImageFilter.GaussianBlur(blur * S))
    ov.putalpha(ImageChops.multiply(ov.split()[3], mask))
    return Image.alpha_composite(img.convert("RGBA"), ov).convert("RGB")
def ellipse_mask(b):
    m = Image.new("L", (W, W), 0); ImageDraw.Draw(m).ellipse(box(*b), fill=255); return m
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

# soft shadows
sh = Image.new("RGBA", (W, W), (0, 0, 0, 0)); shd = ImageDraw.Draw(sh)
shd.ellipse(box(150, 852, 660, 945), fill=(0, 0, 0, 130))
shd.ellipse(box(585, 862, 1010, 965), fill=(0, 0, 0, 140))
img.paste(Image.alpha_composite(img.convert("RGBA"), sh.filter(ImageFilter.GaussianBlur(16 * S))).convert("RGB"), (0, 0))
d = ImageDraw.Draw(img, "RGBA")

ORANGE = (238, 145, 62); ORANGE_D = (203, 105, 38); CREAM = (255, 236, 205)
PINK = (240, 130, 140); BROWN = (92, 52, 28); COFFEE = (74, 40, 20)

# ---- tail base emerging from behind the haunch, low on the floor ----
tail_pts = [(520, 852), (600, 876), (688, 890)]
for wdt, col in [(48, ORANGE_D), (39, ORANGE)]:
    d.line([p(x, y) for x, y in tail_pts], fill=col, width=wdt * S, joint="curve")
    for x, y in tail_pts:
        d.ellipse(box(x - wdt // 2, y - wdt // 2, x + wdt // 2, y + wdt // 2), fill=col)

# ---- body: sitting formally upright, haunches + torso (gradient-shaded) ----
d.ellipse(box(168, 555, 628, 922), fill=ORANGE)                    # haunches
d.ellipse(box(218, 492, 568, 908), fill=ORANGE)                    # torso
_bm = Image.new("L", (W, W), 0); _bd = ImageDraw.Draw(_bm)
_bd.ellipse(box(168, 555, 628, 922), fill=255); _bd.ellipse(box(218, 492, 568, 908), fill=255)
img = clipped_shade(_bm, (400, 560, 760, 1010), (122, 52, 8, 118),
                    (120, 470, 470, 800), (255, 224, 172, 86), blur=42)
d = ImageDraw.Draw(img, "RGBA")
d.ellipse(box(296, 568, 490, 872), fill=CREAM)                     # chest bib
d.ellipse(box(296, 568, 490, 872), outline=(232, 196, 158, 120), width=4 * S)
for i in range(9):                                                 # soft chest fur strokes
    fx = 330 + i * 16
    d.arc(box(fx, 640 + (i % 3) * 52, fx + 34, 690 + (i % 3) * 52), 20, 160,
          fill=(226, 190, 150, 110), width=4 * S)
for y in (668, 738, 808):                                          # haunch stripes
    d.line([p(214, y), p(278, y + 18)], fill=ORANGE_D, width=14 * S)
    d.line([p(584, y), p(520, y + 18)], fill=ORANGE_D, width=14 * S)
# front legs straight down, paws pressed neatly together (innocent!)
for x0 in (330, 404):
    d.rounded_rectangle(box(x0, 682, x0 + 60, 894), radius=28 * S, fill=ORANGE)
    d.line([p(x0 + 50, 706), p(x0 + 50, 866)], fill=(214, 116, 44, 160), width=9 * S)
    d.ellipse(box(x0 - 9, 858, x0 + 70, 918), fill=CREAM)
    for tx in (x0 + 17, x0 + 38):
        d.line([p(tx, 882), p(tx, 906)], fill=(190, 140, 110), width=4 * S)
d.line([p(397, 692), p(397, 892)], fill=ORANGE_D, width=5 * S)
# coffee evidence: one drop + smear on the right "innocent" paw
d.ellipse(box(438, 872, 462, 898), fill=COFFEE)
d.ellipse(box(444, 876, 452, 886), fill=(205, 155, 105))

# ---- GIANT head (focal, ~55% of width) ----
HX, HY = 385, 345
# flattened guilty ears, splayed sideways, tips drooping
d.polygon([p(198, 262), p(30, 166), p(292, 156)], fill=ORANGE)
d.polygon([p(572, 262), p(738, 166), p(480, 156)], fill=ORANGE)
d.polygon([p(202, 240), p(104, 188), p(274, 182)], fill=PINK)
d.polygon([p(568, 240), p(664, 188), p(498, 182)], fill=PINK)
d.line([p(52, 176), p(196, 252)], fill=ORANGE_D, width=7 * S)
d.line([p(716, 176), p(574, 252)], fill=ORANGE_D, width=7 * S)
d.ellipse(box(HX - 282, HY - 235, HX + 282, HY + 235), fill=ORANGE)
# cheek fluff
for sx in (-1, 1):
    for i, dy in enumerate((-38, 32, 102)):
        x = HX + sx * 264
        d.polygon([p(x, HY + dy), p(x + sx * 58, HY + dy + 46), p(x - sx * 8, HY + dy + 80)], fill=ORANGE)
# gradient shading: warm highlight upper-left, deep shade lower-right (anti-flat)
_hm = ellipse_mask((HX - 282, HY - 235, HX + 282, HY + 235))
img = clipped_shade(_hm, (HX + 40, HY - 60, HX + 470, HY + 420), (118, 48, 6, 122),
                    (HX - 360, HY - 330, HX + 90, HY + 60), (255, 228, 178, 96), blur=46)
d = ImageDraw.Draw(img, "RGBA")
# blush + fine fur texture on the cheeks
for bx in (HX - 238, HX + 150):
    d.ellipse(box(bx, HY + 88, bx + 92, HY + 138), fill=(244, 128, 118, 96))
for sx in (-1, 1):
    for i in range(7):
        fx, fy = HX + sx * (196 + (i % 3) * 26), HY - 120 + i * 34
        d.arc(box(fx - 20, fy, fx + 20, fy + 30), 300 if sx < 0 else 150,
              60 if sx < 0 else 30, fill=(206, 108, 40, 52), width=4 * S)
# forehead tabby stripes
for dx, ln in ((-92, 64), (-34, 84), (30, 84), (92, 64)):
    d.line([p(HX + dx, HY - 226), p(HX + dx * 0.82, HY - 226 + ln)], fill=ORANGE_D, width=17 * S)
# cream muzzle
d.ellipse(box(HX - 152, HY + 68, HX + 152, HY + 218), fill=CREAM)
d.ellipse(box(HX - 152, HY + 68, HX + 152, HY + 218), outline=(232, 196, 158, 110), width=4 * S)
# asymmetric guilty brows: left shot up, right slanted down toward the nose
d.arc(box(HX - 196, HY - 168, HX - 42, HY - 62), 190, 345, fill=(168, 78, 26), width=16 * S)
d.line([p(HX + 44, HY - 126), p(HX + 182, HY - 98)], fill=(168, 78, 26), width=16 * S)
for bx, by in [(HX + 44, HY - 126), (HX + 182, HY - 98)]:
    d.ellipse(box(bx - 8, by - 8, bx + 8, by + 8), fill=(168, 78, 26))
# huge eyes locked ON THE VIEWER, pupils nudged a guilty inch toward the mug
for ex in (HX - 114, HX + 114):
    d.ellipse(box(ex - 76, HY - 92, ex + 76, HY + 74), fill=(255, 252, 244))
    d.ellipse(box(ex - 76, HY - 92, ex + 76, HY + 74), outline=(120, 66, 30), width=6 * S)
    px, py = ex + 15, HY - 2                                       # near-centre = at viewer
    d.ellipse(box(px - 41, py - 52, px + 41, py + 52), fill=(52, 138, 90))   # iris
    d.ellipse(box(px - 41, py - 52, px + 41, py + 52), outline=(30, 92, 58), width=5 * S)
    d.ellipse(box(px - 19, py - 44, px + 19, py + 44), fill=(14, 12, 10))    # pupil
    d.ellipse(box(px + 3, py - 40, px + 25, py - 18), fill=(255, 255, 255))
    d.ellipse(box(px - 22, py + 16, px - 10, py + 28), fill=(255, 255, 255, 220))
    d.arc(box(ex - 76, HY - 102, ex + 76, HY + 46), 178, 362, fill=(168, 78, 26), width=11 * S)  # lid
    d.arc(box(ex - 60, HY + 34, ex + 60, HY + 92), 25, 155, fill=(206, 108, 40, 150), width=5 * S)  # under-eye
# nose + small crooked guilty mouth
d.polygon([p(HX - 27, HY + 86), p(HX + 27, HY + 86), p(HX, HY + 118)], fill=(226, 96, 110))
d.line([p(HX, HY + 118), p(HX, HY + 132)], fill=(150, 90, 70), width=5 * S)
# wavy, lopsided guilty mouth (not a smile)
wave = [(HX - 64 + i * 16, HY + 152 + (8 if i % 2 else -5) + i * 2) for i in range(9)]
d.line([p(x, y) for x, y in wave], fill=(150, 90, 70), width=7 * S, joint="curve")
# coffee drop on the chin — evidence!
d.ellipse(box(HX + 48, HY + 118, HX + 76, HY + 158), fill=COFFEE)
d.polygon([p(HX + 51, HY + 128), p(HX + 73, HY + 128), p(HX + 62, HY + 102)], fill=COFFEE)
d.ellipse(box(HX + 55, HY + 128, HX + 64, HY + 142), fill=(205, 155, 105))
# nervous sweat drop flying off the temple
d.ellipse(box(HX + 296, HY - 196, HX + 334, HY - 140), fill=(150, 205, 235))
d.polygon([p(HX + 299, HY - 180), p(HX + 331, HY - 180), p(HX + 315, HY - 218)], fill=(150, 205, 235))
d.ellipse(box(HX + 306, HY - 178, HX + 318, HY - 156), fill=(225, 245, 255))
# droopy whiskers
for sx in (-1, 1):
    for i, dy in enumerate((104, 136, 168)):
        x0 = HX + sx * 104; x1 = HX + sx * (288 + i * 8)
        d.line([p(x0, HY + dy - 18), p((x0 + x1) // 2, HY + dy + 6), p(x1, HY + dy + 34)],
               fill=(255, 244, 224, 215), width=5 * S)

# ---- GIANT red mug, tipped over diagonally (foreground right) ----
# C-handle loop on the RIGHT flank, background showing through the loop:
# unmistakably a mug handle, not a watering-can arch.
d.arc(box(838, 638, 1012, 862), -110, 110, fill=(172, 28, 34), width=40 * S)
d.arc(box(852, 652, 998, 848), -104, 104, fill=(226, 66, 66), width=17 * S)
# cylinder body slanting down-right, mouth at upper-left, base at right
d.polygon([p(700, 598), p(908, 650), p(884, 866), p(676, 802)], fill=(214, 44, 48))
d.ellipse(box(842, 642, 938, 868), fill=(188, 36, 42))              # base end
_mm = Image.new("L", (W, W), 0); _md = ImageDraw.Draw(_mm)
_md.polygon([p(700, 598), p(908, 650), p(884, 866), p(676, 802)], fill=255)
_md.ellipse(box(842, 642, 938, 868), fill=255)
img = clipped_shade(_mm, (640, 770, 1010, 1010), (96, 8, 14, 128),
                    (620, 520, 940, 720), (255, 196, 170, 84), blur=38)
d = ImageDraw.Draw(img, "RGBA")
# glossy sheen band + hard highlight stripe along the cylinder
d.polygon([p(706, 612), p(896, 662), p(890, 716), p(700, 664)], fill=(240, 96, 92, 205))
d.line([p(742, 648), p(724, 792)], fill=(255, 178, 168, 225), width=20 * S)
d.line([p(742, 648), p(724, 792)], fill=(255, 232, 224, 235), width=8 * S)
# open mouth: bright cream rim ellipse, coffee still sloshing inside
d.ellipse(box(606, 592, 770, 808), fill=(250, 244, 230))
d.ellipse(box(606, 592, 770, 808), outline=(255, 255, 250), width=7 * S)
d.ellipse(box(630, 618, 748, 784), fill=(232, 214, 192))
d.ellipse(box(642, 634, 738, 772), fill=COFFEE)
d.ellipse(box(654, 656, 716, 742), fill=(128, 82, 46))
d.arc(box(642, 634, 738, 772), 200, 320, fill=(214, 168, 116), width=8 * S)
# steam curls rising off the fresh spill (blurred layer, gentle S-curves)
_steam = Image.new("RGBA", (W, W), (0, 0, 0, 0)); _std = ImageDraw.Draw(_steam)
for sx, ph in [(684, 0.0), (720, 0.7)]:
    pts = [(sx + 15 * math.sin((t / 30) + ph), 590 - t) for t in range(0, 98, 6)]
    _std.line([p(x, y) for x, y in pts], fill=(242, 249, 252, 150), width=13 * S, joint="curve")
img = Image.alpha_composite(img.convert("RGBA"),
                            _steam.filter(ImageFilter.GaussianBlur(5 * S))).convert("RGB")
d = ImageDraw.Draw(img, "RGBA")
# the tail: LOW along the floor from behind the body, tip wrapped round
# the handle's lower arc — horizontal, never an upright arm (the joke!)
front_tail = spline([(642, 850), (712, 868), (796, 872), (886, 858), (942, 830), (956, 800)])
d.line([p(x, y + 17) for x, y in front_tail], fill=(0, 0, 0, 90), width=42 * S, joint="curve")
for wdt, col in [(50, ORANGE_D), (41, ORANGE)]:
    d.line([p(x, y) for x, y in front_tail], fill=col, width=wdt * S, joint="curve")
    for x, y in front_tail[::5]:
        d.ellipse(box(x - wdt // 2, y - wdt // 2, x + wdt // 2, y + wdt // 2), fill=col)
d.line([p(x, y - 11) for x, y in front_tail[3:-8]], fill=(255, 196, 130, 150), width=9 * S, joint="curve")
for x, y in [(688, 864), (780, 870), (862, 860), (924, 838)]:       # tail stripes
    d.line([p(x, y - 19), p(x + 10, y + 19)], fill=ORANGE_D, width=13 * S)
# striped tip coiled twice around the lower handle
d.arc(box(898, 756, 994, 860), 8, 172, fill=ORANGE, width=32 * S)
d.arc(box(898, 756, 994, 860), 30, 150, fill=ORANGE_D, width=10 * S)
d.arc(box(914, 772, 978, 844), 8, 172, fill=ORANGE, width=26 * S)
d.arc(box(914, 772, 978, 844), 40, 140, fill=ORANGE_D, width=9 * S)
d.ellipse(box(926, 786, 968, 828), fill=ORANGE)                     # tip knob
d.line([p(934, 792), p(960, 822)], fill=ORANGE_D, width=9 * S)

# ---- coffee puddle flowing toward camera + paw-print trail ----
pud = [(596, 908), (736, 874), (888, 884), (990, 928), (962, 998), (800, 1024),
       (580, 1014), (512, 960), (540, 920)]
d.polygon([p(x, y) for x, y in spline(pud + [pud[0]], n=140)], fill=COFFEE)
inner = [(628, 920), (772, 894), (902, 908), (880, 952), (702, 968), (596, 950)]
d.polygon([p(x, y) for x, y in spline(inner + [inner[0]], n=110)], fill=(100, 60, 32))
# glossy reflections: warm spotlight streak + red mug reflection in the coffee
for x, y, rx, ry in [(716, 926, 66, 13), (852, 962, 84, 15), (636, 984, 50, 10)]:
    d.ellipse(box(x - rx, y - ry, x + rx, y + ry), fill=(214, 168, 112, 165))
d.ellipse(box(768, 902, 952, 934), fill=(214, 66, 60, 88))
d.ellipse(box(800, 908, 920, 926), fill=(244, 120, 110, 80))
d.arc(box(560, 892, 980, 1010), 18, 150, fill=(226, 182, 128, 130), width=6 * S)
# stream pouring from the mug rim down into the puddle, with splash crown
d.polygon([p(638, 784), p(676, 794), p(682, 848), p(688, 904), p(646, 906), p(644, 846)], fill=COFFEE)
d.polygon([p(652, 792), p(664, 796), p(668, 896), p(654, 898)], fill=(150, 100, 58))
for x, y, r in [(612, 896, 10), (700, 888, 9), (724, 914, 7), (592, 922, 7), (664, 872, 6)]:
    d.ellipse(box(x - r, y - r, x + r, y + r), fill=COFFEE)
    d.ellipse(box(x - r // 3, y - r // 2, x + r // 3, y), fill=(214, 168, 116))
# paw prints: from puddle back to the innocent paws
def paw(cx, cy, s, ang):
    ca, sa = math.cos(ang), math.sin(ang)
    def rot(dx, dy): return p(cx + (dx * ca - dy * sa) * s, cy + (dx * sa + dy * ca) * s)
    pts = [rot(15 * math.cos(t), 12 * math.sin(t)) for t in [i * math.pi / 10 for i in range(20)]]
    d.polygon(pts, fill=(116, 72, 38, 242))
    for dx, dy in [(-18, -17), (-6, -24), (7, -24), (18, -16)]:
        c = rot(dx, dy); r = 5.2 * s * S
        d.ellipse([c[0] - r, c[1] - r, c[0] + r, c[1] + r], fill=(116, 72, 38, 242))
# four prints marching from the puddle straight to the "innocent" paws
paw(592, 924, 1.15, -0.45); paw(538, 892, 1.08, -0.85)
paw(498, 932, 1.02, -0.35); paw(466, 892, 0.95, -0.8)
# scattered splash droplets
for x, y, r in [(586, 856, 8), (978, 902, 7), (620, 830, 5), (716, 852, 5)]:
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
