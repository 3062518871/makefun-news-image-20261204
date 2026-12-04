#!/usr/bin/env python3
"""Render the Dec 4 2026 world-news one-page image (1024x1024 PNG).

Local build tool only (needs Pillow + DejaVu/Liberation fonts, present on this
machine). The graded entrypoint is main.py, which deterministically copies
assets/entry.png to /output/entry.png with no network and no dependencies.
Facts verified 2026-12-04 09:11 CST against live news search (see NEWS.md).
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 242, 232)
INK = (18, 18, 18)
RED = (178, 34, 34)
NAVY = (16, 42, 67)
TEAL = (0, 110, 110)
GOLD = (176, 124, 0)
GREY = (90, 86, 78)
LIGHT = (238, 232, 219)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap by pixel width."""
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, xy, text, fnt, width, fill=INK, leading=1.25):
    x, y = xy
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += int(fnt.size * leading)
    return y


def explosion(draw, cx, cy, r, color):
    import math
    pts = []
    for i in range(16):
        ang = math.pi * 2 * i / 16
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    draw.polygon(pts, fill=color)
    draw.ellipse([cx - r * 0.28, cy - r * 0.28, cx + r * 0.28, cy + r * 0.28],
                 fill=(255, 200, 60))


def skyline(draw, x0, y0, x1, y1, color):
    import random
    rnd = random.Random(4)
    x = x0
    while x < x1:
        bw = rnd.randint(28, 62)
        bh = rnd.randint(30, 95)
        draw.rectangle([x, y1 - bh, min(x + bw, x1), y1], fill=color)
        for wy in range(y1 - bh + 8, y1 - 6, 14):
            for wx in range(x + 6, min(x + bw, x1) - 6, 12):
                if rnd.random() < 0.5:
                    draw.rectangle([wx, wy, wx + 5, wy + 7], fill=(255, 210, 90))
        x += bw + 6


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---- top bar ----
d.rectangle([0, 0, W, 46], fill=INK)
d.text((28, 10), "FRIDAY  4  DECEMBER  2026", font=font(SANS_B, 22), fill=(255, 255, 255))
d.text((W - 28 - d.textlength("THE WORLD IN ONE PAGE", font=font(SANS_B, 22)), 10),
       "THE WORLD IN ONE PAGE", font=font(SANS_B, 22), fill=(255, 200, 60))

# ---- masthead ----
d.text((28, 62), "THE WORLD TODAY", font=font(SERIF, 76), fill=INK)
d.text((28, 152), "The day's world news, summed up in one image.",
       font=font(SERIF_R, 26), fill=GREY)
d.line([28, 196, W - 28, 196], fill=RED, width=5)

# ---- LEAD: Kyiv ----
d.rectangle([28, 214, W - 28, 470], fill=NAVY)
# skyline + explosion illustration, right side
skyline(d, 640, 230, 980, 400, (10, 28, 48))
explosion(d, 880, 300, 62, (255, 140, 40))
explosion(d, 760, 340, 34, (255, 90, 30))
d.text((52, 232), "LEAD  •  UKRAINE", font=font(SANS_B, 22), fill=(255, 200, 60))
y = para(d, (52, 266),
         "KYIV HIT AGAIN: MISSILE STRIKES SHOPPING CENTRE",
         font(SERIF, 32), 580, fill=(255, 255, 255), leading=1.12)
y = para(d, (52, y + 10),
         "Third straight day of daytime strikes on the capital. "
         "At least 25 people were killed across Ukraine on 2 Dec; "
         "the German embassy and the National Opera were damaged; "
         "six died at a Kharkiv bus station.",
         font(SANS, 20), 580, fill=(225, 230, 238), leading=1.3)
d.text((52, 446), "Zelenskyy urges air defence — 60 Patriot interceptors await Pentagon approval.",
       font=font(SANS_B, 18), fill=(255, 200, 60))

# ---- 2x2 grid ----
stories = [
    ("HORMUZ  •  ENERGY", RED,
     "MORE TANKERS HIT BY MINES IN THE STRAIT",
     "Iran says more ships struck mines on 3 Dec as a US blockade continues. "
     "An LNG carrier was hit by a projectile; its crew is safe. Brent neared $110.",
     "ship"),
    ("BEIJING  •  ASIA", TEAL,
     "KIM'S FIRST STATE VISIT TO CHINA IN 44 YEARS",
     "Kim Jong Un met Xi Jinping in Beijing, 1–3 Dec — the first state visit by a "
     "North Korean leader since 1982. Kyiv says Pyongyang paused military aid to Russia.",
     "flags"),
    ("SPACE  •  ARMS RACE", GOLD,
     "PENTAGON: CHINA TESTED A WEAPON IN ORBIT",
     "China tested a kinetic anti-satellite system in low Earth orbit in late October, "
     "the Pentagon confirmed on 2 Dec. No debris cloud was left.",
     "sat"),
    ("TALKS  •  CEASEFIRE", NAVY,
     "ZELENSKYY OPEN TO A FRONTLINE CEASEFIRE",
     "Kyiv would halt along the current front line, Zelenskyy said. "
     "First direct Russia–Ukraine talks in nine months ended with no breakthrough — "
     "but a large prisoner swap was agreed.",
     "hands"),
]
gx, gy = 28, 488
cw, ch, gap = 464, 222, 14
for i, (kick, color, head, body, icon) in enumerate(stories):
    x = gx + (i % 2) * (cw + gap)
    yy = gy + (i // 2) * (ch + gap)
    d.rectangle([x, yy, x + cw, yy + ch], fill=(255, 255, 255),
                outline=(200, 192, 175), width=2)
    d.rectangle([x, yy, x + cw, yy + 8], fill=color)
    d.text((x + 16, yy + 20), kick, font=font(SANS_B, 18), fill=color)
    hy = para(d, (x + 16, yy + 52), head, font(SERIF, 26), cw - 32,
              leading=1.12)
    para(d, (x + 16, hy + 8), body, font(SANS, 18), cw - 32, fill=(50, 48, 44),
         leading=1.25)

# ---- footer ----
d.line([28, 962, W - 28, 962], fill=(200, 192, 175), width=2)
d.text((28, 972),
       "Sources: Reuters, AP, BBC, UKMTO  •  Events 2–3 Dec 2026, reported 4 Dec  •  5 stories",
       font=font(SANS, 17), fill=GREY)

img.save("assets/entry.png", optimize=True)
print("saved assets/entry.png", img.size)
