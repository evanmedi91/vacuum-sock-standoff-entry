#!/usr/bin/env python3
"""High Noon on the Rug - a wordless western standoff between a round
robot vacuum and one stubborn sock, drawn procedurally with PIL.
Writes /output/entry.png (or $MAKEFUN_OUTPUT_DIR/entry.png), 1024x1024,
no text anywhere in the picture."""
import math
import os
import random

from PIL import Image, ImageDraw, ImageFilter

W = H = 1024
random.seed(3859)

img = Image.new("RGB", (W, H), (250, 214, 165))
d = ImageDraw.Draw(img, "RGBA")

# ---- sunset wall gradient -------------------------------------------------
for y in range(0, 640):
    t = y / 640
    r = int(252 - 60 * t)
    g = int(196 - 70 * t)
    b = int(120 - 30 * t)
    d.line([(0, y), (W, y)], fill=(r, g, b))

# big low sun through the window light
d.ellipse([362, 60, 662, 360], fill=(255, 236, 170))
d.ellipse([392, 90, 632, 330], fill=(255, 244, 196))

# distant mesas silhouetted on the wall (painted backdrop gag)
d.polygon([(0, 470), (150, 470), (180, 400), (330, 400), (360, 470)],
          fill=(196, 110, 78))
d.polygon([(650, 480), (790, 480), (815, 420), (940, 420), (975, 480)],
          fill=(186, 100, 72))
d.rectangle([0, 470, W, 500], fill=(176, 96, 66))

# floorboards
d.rectangle([0, 640, W, H], fill=(168, 108, 66))
for i in range(9):
    y = 640 + i * 48
    d.line([(0, y), (W, y)], fill=(140, 86, 50), width=4)
for x in range(60, W, 170):
    d.line([(x, 640), (x - 40, H)], fill=(150, 94, 56), width=3)

# ---- the rug: the duelling ground ----------------------------------------
rug = [(90, 700), (934, 700), (1010, 990), (14, 990)]
d.polygon(rug, fill=(146, 44, 44))
inner = [(150, 735), (874, 735), (930, 955), (94, 955)]
d.polygon(inner, fill=(172, 58, 50))
# rug diamonds
for cx in range(210, 900, 115):
    for cy, s in ((800, 26), (895, 32)):
        d.polygon([(cx, cy - s), (cx + s, cy), (cx, cy + s), (cx - s, cy)],
                  outline=(240, 205, 140), width=5)
# rug fringe
for x in range(30, 1000, 26):
    d.line([(x, 990), (x - 6, 1018)], fill=(240, 220, 180), width=5)

# long high-noon shadows stretching toward each other
d.polygon([(250, 880), (560, 905), (575, 930), (265, 915)],
          fill=(90, 40, 30, 110))
d.polygon([(770, 875), (480, 905), (470, 930), (760, 915)],
          fill=(90, 40, 30, 110))


def dust_puff(cx, cy, r, alpha=150):
    for _ in range(14):
        ox = random.randint(-r, r)
        oy = random.randint(-r // 2, r // 2)
        rr = random.randint(r // 3, r)
        d.ellipse([cx + ox - rr, cy + oy - rr // 2,
                   cx + ox + rr, cy + oy + rr // 2],
                  fill=(238, 214, 175, alpha))


def cowboy_hat(cx, cy, scale, color, band):
    # brim
    d.ellipse([cx - 120 * scale, cy - 26 * scale,
               cx + 120 * scale, cy + 30 * scale], fill=color)
    # crown
    d.pieslice([cx - 72 * scale, cy - 105 * scale,
                cx + 72 * scale, cy + 45 * scale], 180, 360, fill=color)
    d.rectangle([cx - 72 * scale, cy - 32 * scale,
                 cx + 72 * scale, cy + 4 * scale], fill=color)
    # crown dent
    d.ellipse([cx - 34 * scale, cy - 108 * scale,
               cx + 34 * scale, cy - 78 * scale],
              fill=tuple(max(0, c - 28) for c in color))
    # band
    d.rectangle([cx - 72 * scale, cy - 26 * scale,
                 cx + 72 * scale, cy + 2 * scale], fill=band)


# ============================ ROBOT VACUUM (left) =========================
vx, vy = 300, 790          # centre of the round body
# body: squat disc with a domed top
d.ellipse([vx - 185, vy - 95, vx + 185, vy + 115], fill=(52, 58, 72))
d.ellipse([vx - 185, vy - 130, vx + 185, vy + 80], fill=(86, 96, 118))
d.ellipse([vx - 150, vy - 118, vx + 150, vy + 55], fill=(108, 120, 144))
# bumper stripe facing the sock
d.arc([vx - 185, vy - 130, vx + 185, vy + 80], -55, 55,
      fill=(240, 120, 60), width=16)
# lidar turret
d.ellipse([vx - 55, vy - 175, vx + 55, vy - 105], fill=(66, 74, 92))
d.ellipse([vx - 55, vy - 185, vx + 55, vy - 125], fill=(96, 108, 132))
d.ellipse([vx - 16, vy - 168, vx + 16, vy - 140], fill=(40, 46, 60))
# one narrowed gunslinger eye (camera lens) glaring right
d.ellipse([vx + 78, vy - 92, vx + 140, vy - 34], fill=(245, 245, 240))
d.ellipse([vx + 104, vy - 80, vx + 136, vy - 46], fill=(25, 25, 30))
d.ellipse([vx + 116, vy - 74, vx + 128, vy - 60], fill=(255, 255, 255))
# angry brow slashing down toward the sock
d.line([(vx + 66, vy - 108), (vx + 148, vy - 78)], fill=(30, 32, 40),
       width=15)
# gritted grille mouth
d.rounded_rectangle([vx + 70, vy + 6, vx + 150, vy + 40], 12,
                    fill=(40, 44, 56))
for gx in range(vx + 84, vx + 146, 14):
    d.line([(gx, vy + 10), (gx, vy + 36)], fill=(200, 205, 215), width=4)
# status light: red, ready
d.ellipse([vx - 120, vy - 70, vx - 92, vy - 42], fill=(235, 60, 50))
d.ellipse([vx - 112, vy - 64, vx - 102, vy - 54], fill=(255, 190, 180))
# side brush held low like a gunslinger's hand over a holster:
# three bristle arms fanned at the front-right edge
bx, by = vx + 168, vy + 78
for ang in (-38, -8, 24):
    ex = bx + 95 * math.cos(math.radians(ang))
    ey = by + 95 * math.sin(math.radians(ang)) + 26
    d.line([(bx, by), (ex, ey)], fill=(245, 200, 70), width=13)
    for s in (-16, 0, 16):
        d.line([(ex, ey), (ex + 30, ey + s)], fill=(245, 200, 70), width=7)
d.ellipse([bx - 20, by - 20, bx + 20, by + 20], fill=(60, 66, 82))
# little wheel peeking out, braced
d.ellipse([vx - 130, vy + 78, vx - 60, vy + 128], fill=(35, 38, 48))
d.ellipse([vx - 108, vy + 92, vx - 82, vy + 116], fill=(120, 128, 145))
# poncho draped over the back half
d.pieslice([vx - 200, vy - 120, vx - 10, vy + 125], 100, 260,
           fill=(158, 74, 44))
for i, col in enumerate([(240, 205, 140), (90, 130, 110), (240, 205, 140)]):
    d.arc([vx - 200 + i * 20, vy - 120 + i * 20,
           vx - 10 - i * 20, vy + 125 - i * 20], 105, 255,
          fill=col, width=9)
cowboy_hat(vx - 10, vy - 168, 1.05, (122, 82, 48), (70, 44, 28))
# sweat drop of tension
d.polygon([(vx - 168, vy - 150), (vx - 148, vy - 150), (vx - 158, vy - 118)],
          fill=(140, 200, 240))
d.ellipse([vx - 168, vy - 138, vx - 148, vy - 114], fill=(140, 200, 240))

# ================================ THE SOCK (right) ========================
sx, sy = 745, 800          # sock stands upright on its toe, heel out
# sock body: tall leg, heel bulge, toe planted like a boot
sock = [(sx - 62, sy - 300), (sx + 62, sy - 300), (sx + 58, sy - 60),
        (sx + 108, sy - 6), (sx + 112, sy + 62), (sx + 40, sy + 88),
        (sx - 78, sy + 88), (sx - 96, sy + 40), (sx - 70, sy - 40),
        (sx - 58, sy - 150)]
d.polygon(sock, fill=(238, 232, 222))
d.line(sock + [sock[0]], fill=(150, 140, 128), width=6, joint="curve")
# cuff stripes
d.rectangle([sx - 62, sy - 300, sx + 62, sy - 262], fill=(198, 52, 52))
d.rectangle([sx - 62, sy - 252, sx + 62, sy - 228], fill=(52, 92, 160))
d.rectangle([sx - 62, sy - 218, sx + 62, sy - 200], fill=(198, 52, 52))
# heel patch and toe cap
d.pieslice([sx - 108, sy - 30, sx - 8, sy + 92], 90, 270, fill=(198, 52, 52))
d.pieslice([sx + 22, sy - 2, sx + 122, sy + 92], -80, 90, fill=(52, 92, 160))
# knit shading
for kx in range(sx - 44, sx + 52, 16):
    d.line([(kx, sy - 190), (kx - 6, sy + 60)], fill=(214, 206, 192), width=4)
# arms crossed, unimpressed: two bent yarn arms
d.line([(sx - 58, sy - 92), (sx + 44, sy - 40)], fill=(222, 214, 200),
       width=30)
d.line([(sx + 58, sy - 92), (sx - 44, sy - 40)], fill=(232, 224, 210),
       width=30)
d.line([(sx - 58, sy - 92), (sx + 44, sy - 40)], fill=(160, 150, 136),
       width=4)
d.line([(sx + 58, sy - 92), (sx - 44, sy - 40)], fill=(160, 150, 136),
       width=4)
# half-lidded eyes looking left, one brow raised
for ex in (sx - 38, sx + 22):
    d.ellipse([ex, sy - 190, ex + 34, sy - 154], fill=(255, 255, 255))
    d.ellipse([ex + 2, sy - 180, ex + 20, sy - 160], fill=(25, 25, 30))
    d.rectangle([ex - 2, sy - 192, ex + 36, sy - 176], fill=(238, 232, 222))
    d.line([(ex - 2, sy - 176), (ex + 36, sy - 176)], fill=(90, 80, 70),
           width=5)
d.line([(sx - 44, sy - 206), (sx - 4, sy - 198)], fill=(90, 80, 70), width=8)
d.line([(sx + 16, sy - 214), (sx + 56, sy - 210)], fill=(90, 80, 70), width=8)
# flat unimpressed mouth, toothpick of lint sticking out
d.line([(sx - 26, sy - 132), (sx + 30, sy - 132)], fill=(90, 80, 70),
       width=7)
d.line([(sx + 30, sy - 132), (sx + 78, sy - 152)], fill=(214, 178, 120),
       width=6)
d.ellipse([sx + 72, sy - 164, sx + 94, sy - 144], fill=(240, 240, 235))
cowboy_hat(sx, sy - 318, 0.92, (84, 60, 40), (150, 44, 44))

# ---- set dressing ----------------------------------------------------------
# tumbleweed of dust and hair rolling between them
tx, ty = 525, 838
for _ in range(46):
    a1 = random.uniform(0, 6.28)
    a2 = a1 + random.uniform(0.6, 2.2)
    r1 = random.randint(20, 40)
    d.arc([tx - r1, ty - r1, tx + r1, ty + r1],
          math.degrees(a1), math.degrees(a2), fill=(196, 168, 120), width=4)
dust_puff(430, 900, 46, 120)
dust_puff(640, 905, 40, 120)
dust_puff(300, 925, 60, 110)
dust_puff(760, 920, 54, 110)
# cactus houseplant watching from the corner
d.rectangle([896, 560, 972, 640], fill=(176, 96, 60))
d.rectangle([888, 548, 980, 574], fill=(196, 110, 70))
d.rounded_rectangle([916, 420, 952, 560], 18, fill=(74, 140, 84))
d.rounded_rectangle([884, 462, 916, 520], 14, fill=(74, 140, 84))
d.rounded_rectangle([952, 448, 984, 512], 14, fill=(74, 140, 84))
for _ in range(26):
    px = random.randint(890, 978)
    py = random.randint(428, 552)
    d.line([(px, py), (px + 6, py - 6)], fill=(220, 240, 210), width=3)
# blank wanted poster on the wall (no words, just a sock silhouette)
d.rectangle([84, 150, 224, 330], fill=(246, 232, 198))
d.rectangle([84, 150, 224, 330], outline=(150, 110, 70), width=5)
d.polygon([(138, 196), (176, 196), (174, 252), (196, 276), (192, 298),
           (128, 298), (118, 272), (134, 248)], fill=(120, 96, 72))
d.line([(112, 176), (196, 176)], fill=(120, 96, 72), width=7)
d.line([(122, 312), (186, 312)], fill=(120, 96, 72), width=6)
# a second, smaller poster: the vacuum
d.rectangle([806, 140, 930, 300], fill=(246, 232, 198))
d.rectangle([806, 140, 930, 300], outline=(150, 110, 70), width=5)
d.ellipse([830, 196, 906, 256], fill=(120, 96, 72))
d.line([(838, 176), (898, 176)], fill=(120, 96, 72), width=7)
d.line([(844, 276), (892, 276)], fill=(120, 96, 72), width=6)
# heat shimmer / tension marks between the rivals
for i, mx in enumerate((470, 512, 554)):
    yy = 640 + (i % 2) * 26
    d.line([(mx, yy), (mx + 16, yy - 34), (mx + 32, yy)],
           fill=(255, 250, 235, 200), width=7)

# soft vignette
vig = Image.new("L", (W, H), 0)
vd = ImageDraw.Draw(vig)
vd.ellipse([-220, -220, W + 220, H + 220], fill=255)
vig = vig.filter(ImageFilter.GaussianBlur(140))
dark = Image.new("RGB", (W, H), (70, 34, 22))
img = Image.composite(img, dark, vig)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
out = os.path.join(out_dir, "entry.png")
img.save(out, "PNG", optimize=True)
print("wrote", out, os.path.getsize(out), "bytes")
