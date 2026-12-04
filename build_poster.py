#!/usr/bin/env python3
"""Build the 1024x1024 news front-page poster for 3 December 2026.

Flat editorial illustration + real text rendered with system fonts, so every
word is spelled exactly as written. All facts verified against AP / AFP /
Reuters / Copernicus / ITV reporting of 3 Dec 2026 (see news-sources.md).
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS_R = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"

NAVY = (16, 32, 56)
NAVY2 = (22, 44, 76)
GOLD = (232, 184, 75)
PAPER = (247, 243, 234)
INK = (18, 22, 30)
WHITE = (255, 255, 255)
GREY = (210, 214, 220)


def font(path, size):
    return ImageFont.truetype(path, size)


def vgrad(draw, box, top, bottom):
    x0, y0, x1, y1 = box
    h = max(1, y1 - y0)
    for y in range(y0, y1):
        t = (y - y0) / h
        c = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
        draw.line([(x0, y), (x1, y)], fill=c)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, max_w, lines, fnt, fill, leading=None):
    if leading is None:
        leading = int(fnt.size * 1.22)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def kicker(draw, x, y, text, color):
    f = font(SANS_B, 17)
    draw.text((x, y), text, font=f, fill=color)
    return y + 24


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---------------------------------------------------------------- header
d.rectangle([0, 0, W, 112], fill=NAVY)
d.rectangle([0, 112, W, 116], fill=GOLD)
title = "THE WORLD IN ONE DAY"
tf = font(SERIF_B, 56)
tw = d.textlength(title, font=tf)
d.text(((W - tw) / 2, 12), title, font=tf, fill=WHITE)
df = font(SANS_B, 20)
d.text((16, 78), "THURSDAY, 3 DECEMBER 2026", font=df, fill=GOLD)
right = "WORLD NEWS  •  FRONT PAGE"
rw = d.textlength(right, font=df)
d.text((W - 16 - rw, 78), right, font=df, fill=GREY)

M, G = 14, 12          # margin, gutter
CW = W - 2 * M         # 996 content width

# ================================================================ ROW 1
R1Y, R1H = 128, 420
PW1 = (CW - G) // 2    # 492


def panel(x, y, w, h, bg):
    d.rounded_rectangle([x, y, x + w, y + h], radius=10, fill=bg)
    return x, y, w, h


# ---- Panel A: KYIV ------------------------------------------------------
ax, ay = M, R1Y
panel(ax, ay, PW1, R1H, (24, 30, 44))
# dusk sky
vgrad(d, (ax + 2, ay + 2, ax + PW1 - 2, ay + 238), (58, 74, 104), (214, 120, 58))
# explosion burst
cx, cy = ax + 330, ay + 120
for r, col in ((86, (255, 176, 32)), (62, (255, 120, 30)), (38, (255, 214, 90))):
    pts = []
    for i in range(16):
        ang = math.pi * i / 8
        rr = r if i % 2 == 0 else r * 0.55
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang) * 0.85))
    d.polygon(pts, fill=col)
# smoke
for (sx, sy, sr, col) in ((300, 70, 34, (90, 92, 100)), (360, 60, 28, (110, 110, 116)),
                          (395, 95, 24, (80, 82, 92)), (285, 105, 22, (100, 100, 108))):
    d.ellipse([ax + sx - sr, ay + sy - sr, ax + sx + sr, ay + sy + sr], fill=col)
# skyline silhouettes
for (bx, bw, bh) in ((0, 46, 120), (50, 38, 150), (92, 52, 100), (150, 40, 165),
                     (196, 44, 118), (244, 36, 150), (420, 44, 132), (466, 26, 96)):
    d.rectangle([ax + bx, ay + 238 - bh, ax + bx + bw, ay + 240], fill=(16, 20, 30))
    for wy in range(ay + 238 - bh + 12, ay + 232, 22):
        for wx in range(ax + bx + 7, ax + bx + bw - 6, 14):
            if (wx + wy) % 3:
                d.rectangle([wx, wy, wx + 5, wy + 7], fill=(255, 190, 90))
# text block
ty = ay + 256
kicker(d, ax + 18, ty, "UKRAINE  •  KYIV", (255, 176, 32))
hf = font(SANS_B, 40)
text_block(d, ax + 18, ty + 30, PW1 - 36,
           wrap(d, "MISSILE HITS KYIV MALL", hf, PW1 - 36), hf, WHITE)
sf = font(SANS_R, 19)
text_block(d, ax + 18, ty + 118, PW1 - 36,
           wrap(d, "At least 4 killed, 26 wounded in a morning strike on a shopping centre.", sf, PW1 - 36),
           sf, GREY)

# ---- Panel B: +2.05 C ---------------------------------------------------
bx0 = M + PW1 + G
panel(bx0, ay, PW1, R1H, (74, 16, 14))
vgrad(d, (bx0 + 2, ay + 2, bx0 + PW1 - 2, ay + 238), (122, 28, 18), (214, 84, 30))
# globe
gx, gy, gr = bx0 + 112, ay + 96, 66
d.ellipse([gx - gr, gy - gr, gx + gr, gy + gr], fill=(38, 110, 160))
d.ellipse([gx - gr, gy - gr, gx + gr, gy + gr], outline=(255, 220, 150), width=4)
for (lx, ly, lr) in ((-30, -18, 21), (22, 20, 24), (8, -38, 14), (-6, 34, 13)):
    d.ellipse([gx + lx - lr, gy + ly - lr * 0.7, gx + lx + lr, gy + ly + lr * 0.7],
              fill=(86, 168, 92))
# thermometer
tx = bx0 + 336
d.rounded_rectangle([tx, ay + 30, tx + 32, ay + 150], radius=16, fill=(255, 255, 255))
d.ellipse([tx - 11, ay + 130, tx + 43, ay + 182], fill=(255, 255, 255))
d.rounded_rectangle([tx + 8, ay + 72, tx + 24, ay + 146], radius=8, fill=(214, 48, 32))
d.ellipse([tx - 3, ay + 138, tx + 35, ay + 176], fill=(214, 48, 32))
for i, yy in enumerate(range(ay + 42, ay + 140, 20)):
    d.line([(tx + 32, yy), (tx + 41, yy)], fill=(255, 255, 255), width=3)
# big number
nf = font(SANS_B, 62)
num = "+2.05°C"
nw = d.textlength(num, font=nf)
d.text((bx0 + (PW1 - nw) / 2, ay + 182), num, font=nf, fill=WHITE)
ty = ay + 256
kicker(d, bx0 + 18, ty, "CLIMATE  •  RECORD HEAT", (255, 214, 120))
text_block(d, bx0 + 18, ty + 30, PW1 - 36,
           wrap(d, "FIRST MONTH ABOVE 2°C", hf, PW1 - 36), hf, WHITE)
text_block(d, bx0 + 18, ty + 118, PW1 - 36,
           wrap(d, "November 2026: the hottest month ever recorded, 2.05°C above pre-industrial levels.",
                sf, PW1 - 36), sf, (255, 226, 200))

# ================================================================ ROW 2
R2Y, R2H = 560, 348
PW2 = (CW - 2 * G) // 3   # 324
hf2 = font(SANS_B, 30)
sf2 = font(SANS_R, 17)


def row2_panel(x, label, label_color, headline, sub, head_size=30):
    panel(x, R2Y, PW2, R2H, (24, 30, 44))
    return x


# ---- Panel C: BUFFETT ---------------------------------------------------
cx0 = M
panel(cx0, R2Y, PW2, R2H, (20, 28, 52))
vgrad(d, (cx0 + 2, R2Y + 2, cx0 + PW2 - 2, R2Y + 168), (30, 44, 78), (16, 22, 40))
# gold circle + silhouette
scx, scy = cx0 + PW2 // 2, R2Y + 92
d.ellipse([scx - 62, scy - 62, scx + 62, scy + 62], fill=(232, 184, 75))
d.ellipse([scx - 62, scy - 62, scx + 62, scy + 62], outline=(255, 226, 150), width=3)
d.ellipse([scx - 26, scy - 46, scx + 26, scy + 6], fill=(24, 30, 44))          # head
d.pieslice([scx - 52, scy + 2, scx + 52, scy + 78], 180, 360, fill=(24, 30, 44))  # shoulders
d.ellipse([scx - 20, scy - 30, scx - 4, scy - 14], outline=(232, 184, 75), width=3)  # glasses
d.ellipse([scx + 4, scy - 30, scx + 20, scy - 14], outline=(232, 184, 75), width=3)
d.line([(scx - 4, scy - 22), (scx + 4, scy - 22)], fill=(232, 184, 75), width=3)
d.polygon([(scx - 8, scy + 22), (scx + 8, scy + 22), (scx, scy + 34)], fill=(232, 184, 75))  # tie
ty = R2Y + 182
kicker(d, cx0 + 16, ty, "OBITUARY", (232, 184, 75))
text_block(d, cx0 + 16, ty + 28, PW2 - 32,
           wrap(d, "BUFFETT DIES AT 96", hf2, PW2 - 32), hf2, WHITE)
text_block(d, cx0 + 16, ty + 96, PW2 - 32,
           wrap(d, "The “Oracle of Omaha” built Berkshire Hathaway into an empire. Tributes pour in.",
                sf2, PW2 - 32), sf2, GREY)

# ---- Panel D: NEPAL -----------------------------------------------------
dx0 = M + PW2 + G
panel(dx0, R2Y, PW2, R2H, (12, 52, 66))
vgrad(d, (dx0 + 2, R2Y + 2, dx0 + PW2 - 2, R2Y + 168), (18, 96, 120), (10, 58, 84))
# flood waves
for wy, col in ((R2Y + 96, (120, 190, 205)), (R2Y + 122, (80, 160, 185)), (R2Y + 146, (52, 130, 160))):
    for k in range(3):
        wx = dx0 + k * 112
        d.ellipse([wx - 8, wy - 22, wx + 120, wy + 22], fill=col)
# half-submerged house (right side, clear of the 3,915 figure)
hx, hy = dx0 + 216, R2Y + 92
d.polygon([(hx, hy - 26), (hx + 68, hy - 26), (hx + 34, hy - 52)], fill=(150, 60, 44))
d.rectangle([hx + 6, hy - 26, hx + 62, hy + 6], fill=(232, 220, 196))
d.rectangle([hx + 28, hy - 12, hx + 40, hy + 6], fill=(60, 40, 30))
# big number
nf2 = font(SANS_B, 56)
num2 = "3,915"
nw2 = d.textlength(num2, font=nf2)
d.text((dx0 + 16, R2Y + 8), num2, font=nf2, fill=WHITE)
ty = R2Y + 182
kicker(d, dx0 + 16, ty, "DISASTER  •  NEPAL", (140, 210, 225))
text_block(d, dx0 + 16, ty + 28, PW2 - 32,
           wrap(d, "FLOOD MISSING DECLARED DEAD", hf2, PW2 - 32), hf2, WHITE)
text_block(d, dx0 + 16, ty + 96, PW2 - 32,
           wrap(d, "Those missing since the August floods are now officially deceased; families can seek compensation.",
                sf2, PW2 - 32), sf2, GREY)

# ---- Panel E: RIYADH ----------------------------------------------------
ex0 = M + 2 * (PW2 + G)
panel(ex0, R2Y, PW2, R2H, (52, 30, 44))
vgrad(d, (ex0 + 2, R2Y + 2, ex0 + PW2 - 2, R2Y + 168), (96, 52, 74), (226, 140, 62))
# towers
for (tx_, tw_, th_) in ((10, 30, 96), (48, 24, 122), (80, 40, 84), (128, 26, 138),
                        (162, 34, 100), (204, 26, 122), (238, 30, 88), (276, 24, 110)):
    d.rectangle([ex0 + tx_, R2Y + 168 - th_, ex0 + tx_ + tw_, R2Y + 170], fill=(30, 18, 28))
    for wy in range(R2Y + 168 - th_ + 10, R2Y + 164, 18):
        d.rectangle([ex0 + tx_ + 6, wy, ex0 + tx_ + tw_ - 6, wy + 4], fill=(255, 190, 110))
# Kingdom-Centre-style tower with arch opening
kx = ex0 + 128
d.polygon([(kx, R2Y + 30), (kx + 26, R2Y + 30), (kx + 26, R2Y + 168),
           (kx, R2Y + 168)], fill=(30, 18, 28))
d.polygon([(kx + 6, R2Y + 38), (kx + 20, R2Y + 38), (kx + 13, R2Y + 78)],
          fill=(226, 140, 62))
# debris streaks
for (sx, sy, ex_, ey_) in ((40, 20, 90, 60), (210, 12, 260, 52), (260, 40, 300, 78)):
    d.line([(ex0 + sx, R2Y + sy), (ex0 + ex_, R2Y + ey_)], fill=(255, 220, 130), width=4)
    d.ellipse([ex0 + ex_ - 4, R2Y + ey_ - 4, ex0 + ex_ + 4, R2Y + ey_ + 4], fill=(255, 220, 130))
ty = R2Y + 182
kicker(d, ex0 + 16, ty, "MIDDLE EAST  •  RIYADH", (255, 190, 120))
text_block(d, ex0 + 16, ty + 28, PW2 - 32,
           wrap(d, "MISSILE DEBRIS HITS RIYADH", hf2, PW2 - 32), hf2, WHITE)
text_block(d, ex0 + 16, ty + 96, PW2 - 32,
           wrap(d, "Debris from an intercepted Houthi missile injures at least 4 downtown.",
                sf2, PW2 - 32), sf2, GREY)

# ================================================================ FOOTER
d.rectangle([M, 920, M + CW, 1010], fill=NAVY)
d.rectangle([M, 920, M + CW, 924], fill=GOLD)
tf2 = font(SANS_B, 22)
d.text((M + 16, 936), "MARKETS  •  BITCOIN FALLS BELOW $55,000 — DOWN MORE THAN 14% IN A DAY",
       font=tf2, fill=WHITE)
ff = font(SANS_R, 15)
d.text((M + 16, 972), "Sources: AP  •  AFP / France 24  •  Reuters  •  Copernicus  •  ITV  —  All stories from Thursday 3 December 2026",
       font=ff, fill=GREY)

# Portable output: prefer /output/entry.png (the competition runner's
# location), creating /output when possible; otherwise save next to
# this script.
try:
    os.makedirs("/output", exist_ok=True)
    out = "/output/entry.png"
except OSError:
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, format="PNG", optimize=True)
print("saved", out)
print("bytes:", os.path.getsize(out))
