#!/usr/bin/env python3
# FlyIdle: measures how high each figurine's stick must reach so it touches the cut-out paper.
# For each Media/*.tga, finds the lowest row where the center column is solid paper,
# then prints the Lua STICK_REACH table (fraction of the sprite height) to paste in Anim.lua.
#   python3 stick_reach.py
import glob, os
from PIL import Image

MEDIA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Media")
SKIP = ("plank", "darkportal_swirl", "fireball", "frostbolt", "naxxbolt", "naxxbolt_blue", "sweatdrop")
DEFAULT = 0.25      # stick top 16 px above the feet of a 64 px figurine
MARGIN = 0.08       # the stick goes a little into the paper, hidden behind it

out = []
for path in sorted(glob.glob(os.path.join(MEDIA, "*.tga"))):
    name = os.path.basename(path)[:-4]
    if name.startswith("game_") or name in SKIP:
        continue
    img = Image.open(path).convert("RGBA")
    w, h = img.size
    alpha = img.split()[3]
    for y in range(h - 1, -1, -1):
        if all(alpha.getpixel((x, y)) > 128 for x in range(w // 2 - 2, w // 2 + 3)):
            reach = round((h - 1 - y) / h + MARGIN, 2)
            if reach > DEFAULT:
                out.append(f"{name} = {reach}")
            break

lines, line = [], "\t"
for item in out:
    if len(line) + len(item) > 100:
        lines.append(line.rstrip())
        line = "\t"
    line += item + ", "
lines.append(line.rstrip().rstrip(","))
print("local STICK_REACH = {\n" + "\n".join(lines) + "\n}")
