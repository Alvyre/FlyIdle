#!/usr/bin/env python3
# FlyIdle: turns a picture (PNG, JPG, WEBP) into a paper-theatre figurine for the addon.
#
#   python3 cutout.py picture.png name [--size 128|256] [--mirror] [--threshold 40]
#
# 1. Background removal: keeps the PNG transparency; otherwise removes the flat background (corner color).
# 2. Crops to the character and centers it in a square, feet at the bottom.
# 3. Adds the cream paper border and the pencil outline, like the current figurines.
# 4. Writes Media/<name>.tga (32-bit, uncompressed, bottom-left origin: the format WoW reads)
#    and a preview tools/preview-<name>.png.
# --mirror flips the picture: figurines must face right.
#
# Dependency: Pillow (pip install pillow).

import argparse, os, struct
from PIL import Image, ImageFilter, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__))
MEDIA = os.path.join(HERE, "..", "Media")


def save_tga(img, path):
    img = img.convert("RGBA").transpose(Image.FLIP_TOP_BOTTOM)
    w, h = img.size
    header = bytes([0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0]) + struct.pack("<HH", w, h) + bytes([32, 8])
    px = img.tobytes()
    bgra = bytearray(len(px))
    bgra[0::4], bgra[1::4], bgra[2::4], bgra[3::4] = px[2::4], px[1::4], px[0::4], px[3::4]
    with open(path, "wb") as f:
        f.write(header + bytes(bgra))


def remove_background(img, threshold):
    """Makes the flat background transparent, sampled from the 4 corners."""
    rgb = img.convert("RGB")
    w, h = rgb.size
    corners = [rgb.getpixel(p) for p in ((0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1))]
    bg = tuple(sum(c[i] for c in corners) // 4 for i in range(3))
    diff = ImageChops.difference(rgb, Image.new("RGB", rgb.size, bg)).convert("L")
    mask = diff.point(lambda v: 255 if v > threshold else 0).filter(ImageFilter.MedianFilter(5))
    out = img.convert("RGBA")
    out.putalpha(mask)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("image")
    ap.add_argument("name")
    ap.add_argument("--size", type=int, default=128, choices=(64, 128, 256, 512))
    ap.add_argument("--mirror", action="store_true")
    ap.add_argument("--threshold", type=int, default=40, help="tolerance of the flat background removal")
    a = ap.parse_args()

    img = Image.open(a.image).convert("RGBA")
    if img.getextrema()[3][0] == 255:          # no transparent pixel: remove the background
        img = remove_background(img, a.threshold)
    if a.mirror:
        img = img.transpose(Image.FLIP_LEFT_RIGHT)

    # Crop to the character, in a square with room for the border
    img = img.crop(img.getbbox())
    N = a.size * 4                           # work at 4x then downscale (smooth edges)
    border = N // 32
    inner = N - 4 * border
    scale = inner / max(img.size)
    img = img.resize((max(1, int(img.width * scale)), max(1, int(img.height * scale))), Image.LANCZOS)
    canvas = Image.new("RGBA", (N, N), (0, 0, 0, 0))
    canvas.alpha_composite(img, ((N - img.width) // 2, N - 2 * border - img.height))

    alpha = canvas.split()[3].point(lambda v: 255 if v > 40 else 0)
    paper = alpha.filter(ImageFilter.MaxFilter(2 * border + 1))
    pencil = paper.filter(ImageFilter.MaxFilter(2 * (border // 3) + 1))
    out = Image.new("RGBA", (N, N), (0, 0, 0, 0))
    out.paste((60, 40, 25, 255), mask=pencil)
    out.paste((245, 238, 220, 255), mask=paper)
    out.alpha_composite(canvas)
    out = out.resize((a.size, a.size), Image.LANCZOS)

    os.makedirs(MEDIA, exist_ok=True)
    tga = os.path.join(MEDIA, f"{a.name}.tga")
    save_tga(out, tga)
    out.save(os.path.join(HERE, f"preview-{a.name}.png"))
    print(f"written: {tga}")


if __name__ == "__main__":
    main()
