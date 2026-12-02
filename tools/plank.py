#!/usr/bin/env python3
# FlyIdle: the wooden plank of the flight scene, in the same cut-paper style as the figurines.
#   python3 plank.py [preview_folder]   -> writes Media/plank.tga (512x32)
# The plank shows at 316x14 in game: it is drawn at that ratio, then squeezed into a
# power-of-two texture that the game stretches back.
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageChops, ImageDraw, ImageFilter
from sprites_lib import save_tga

MEDIA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Media")
K = 4                         # drawing scale
W, H = 316 * K, 14 * K        # in-game plank size, at drawing scale
PENCIL = (60, 40, 25, 255)
WOOD = (150, 98, 52)
DARK = (104, 64, 32)
LIGHT = (190, 138, 80)


def grain(d, rnd, x0, x1):
    # Wavy grain lines along the board, darker or lighter than the base
    for i in range(9):
        y = 3 * K + i * (H - 6 * K) / 8 + rnd.uniform(-K, K)
        amp, freq, phase = rnd.uniform(0.6, 1.8) * K, rnd.uniform(0.004, 0.012), rnd.uniform(0, 6.3)
        color = DARK if i % 3 else LIGHT
        pts = [(x, y + amp * math.sin(x * freq + phase)) for x in range(x0, x1, 6)]
        d.line(pts, fill=color + (150,), width=K if i % 2 else K // 2 + 1)


def knot(d, cx, cy, r):
    d.ellipse((cx - 2.2 * r, cy - r, cx + 2.2 * r, cy + r), fill=DARK + (255,))
    d.ellipse((cx - 1.4 * r, cy - 0.6 * r, cx + 1.4 * r, cy + 0.6 * r), outline=LIGHT + (200,), width=K // 2 + 1)
    d.ellipse((cx - 0.6 * r, cy - 0.3 * r, cx + 0.6 * r, cy + 0.3 * r), fill=(70, 42, 20, 255))


def nail(d, cx, cy):
    r = 1.6 * K
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(70, 70, 76, 255), outline=(30, 26, 22, 255), width=K // 2)
    d.ellipse((cx - r * 0.5, cy - r * 0.6, cx, cy - r * 0.1), fill=(200, 200, 205, 255))


def plank():
    rnd = random.Random(7)
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    seam = int(W * 0.58)
    d.rounded_rectangle((0, 0, W - 1, H - 1), radius=2 * K, fill=WOOD + (255,))
    grain(d, rnd, 0, seam)
    grain(d, rnd, seam, W)
    knot(d, int(W * 0.22), int(H * 0.55), 1.6 * K)
    knot(d, int(W * 0.81), int(H * 0.40), 1.2 * K)
    # Top edge catches the light, bottom edge in shadow
    d.rectangle((0, 0, W, 2 * K), fill=LIGHT + (255,))
    d.rectangle((0, H - 2 * K, W, H), fill=DARK + (255,))
    # Seam between the two boards
    d.line((seam, 0, seam, H), fill=PENCIL, width=K)
    d.line((seam + K, 2 * K, seam + K, H - 2 * K), fill=LIGHT + (200,), width=K // 2 + 1)
    for x in (5 * K, seam - 5 * K, seam + 6 * K, W - 5 * K):
        nail(d, x, H // 2)
    # Paper-cut look: pencil outline around the plank, clipped to the rounded shape
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, W - 1, H - 1), radius=2 * K, fill=255)
    inner = mask.filter(ImageFilter.MinFilter(2 * K + 1))
    img.paste(PENCIL, (0, 0), ImageChops.subtract(mask, inner))
    img.putalpha(mask)
    return img


if __name__ == "__main__":
    out_png = sys.argv[1] if len(sys.argv) > 1 else None
    img = plank()
    tex = img.resize((512, 32), Image.LANCZOS)
    save_tga(tex, os.path.join(MEDIA, "plank.tga"))
    if out_png:
        img.resize((316 * 2, 14 * 2), Image.LANCZOS).save(os.path.join(out_png, "plank.png"))
    print("written: plank.tga")
