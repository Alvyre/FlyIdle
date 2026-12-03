#!/usr/bin/env python3
# FlyIdle: Raptor Run sprites and backgrounds, cut out of paper like the figurines.
#   python3 game_sprites.py [preview_folder]
# Writes to Media/: game_raptor1/2, game_raptor_duck, the obstacles game_<name> and the backgrounds
# game_bg_<biome> (512x128, tiled horizontally).
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFilter
from sprites_lib import cutout, save_tga, s, box, OUTL, S
from characters_v2 import eye, MEDIA

O = OUTL
CL = (240, 232, 210, 255)
G = (98, 152, 66, 255); DG = (52, 96, 40, 255); BE = (205, 200, 140, 255); RD = (210, 80, 40, 255)


# ---------------------------------------------------------------- raptor
def raptor_body(d, dy=0, duck=False):
    def q(*pts): return s(*[(x, y + dy) for x, y in pts])
    if duck:
        # head and neck horizontal, close to the ground
        d.polygon(q((0, 62), (36, 64), (40, 74), (4, 70)), fill=G, outline=O, width=S * 2)
        d.polygon(q((30, 62), (50, 54), (84, 56), (96, 64), (88, 80), (56, 84), (34, 76)), fill=G, outline=O, width=S * 2)
        d.polygon(q((44, 76), (60, 72), (88, 70), (86, 80), (56, 83)), fill=BE)
        for x in (44, 56, 68, 80):
            d.polygon(q((x, 56), (x + 6, 56), (x + 1, 68)), fill=DG)
        d.polygon(q((88, 58), (112, 60), (128, 66), (126, 70), (110, 72), (124, 76), (120, 80), (100, 80), (88, 74)), fill=G, outline=O, width=S * 2)
        d.polygon(q((106, 72), (124, 76), (120, 79), (100, 78)), fill=(170, 40, 40, 255))
        d.ellipse(box(98, 61, 104, 67), fill=(250, 210, 50, 255), outline=O, width=S)
        d.polygon(q((84, 58), (74, 50), (86, 54), (82, 46), (94, 56)), fill=RD, outline=O, width=S)
        return
    d.polygon(q((2, 48), (40, 52), (46, 66), (8, 56)), fill=G, outline=O, width=S * 2)
    for x in (12, 22, 32):
        d.polygon(q((x, 50), (x + 5, 51), (x + 3, 57)), fill=DG)
    d.polygon(q((34, 54), (52, 44), (78, 46), (90, 56), (82, 74), (56, 78), (38, 70)), fill=G, outline=O, width=S * 2)
    d.polygon(q((44, 70), (60, 66), (82, 62), (80, 72), (56, 77)), fill=BE)
    for x in (48, 58, 68, 78):
        d.polygon(q((x, 46), (x + 6, 46), (x + 1, 60)), fill=DG)
    d.polygon(q((76, 50), (88, 32), (98, 34), (92, 58)), fill=G, outline=O, width=S * 2)
    d.polygon(q((86, 26), (110, 28), (126, 34), (124, 38), (106, 40), (122, 44), (120, 48), (100, 48), (88, 42)), fill=G, outline=O, width=S * 2)
    d.polygon(q((104, 40), (122, 44), (120, 47), (100, 46)), fill=(170, 40, 40, 255))
    for x in (106, 111, 116):
        d.polygon(q((x, 39), (x + 2, 39), (x + 1, 42)), fill=CL)
    d.ellipse(box(96, 29 + dy, 102, 35 + dy), fill=(250, 210, 50, 255), outline=O, width=S)
    d.ellipse(box(98, 30 + dy, 101, 34 + dy), fill=(20, 20, 20, 255))
    d.polygon(q((84, 28), (78, 18), (90, 24), (88, 12), (96, 24), (98, 16), (100, 28)), fill=RD, outline=O, width=S)
    d.polygon(q((80, 34), (70, 30), (78, 40), (68, 40), (78, 46)), fill=RD, outline=O, width=S)
    d.line(q((84, 60), (96, 66), (98, 72)), fill=DG, width=S * 4)


def leg(d, hip, foot, c, dy=0):
    hx, hy = hip; fx, fy = foot
    kx, ky = (hx + fx) / 2 - 6, (hy + fy) / 2 + 2
    d.line(s((hx, hy + dy), (kx, ky + dy), (fx, fy)), fill=c, width=S * 7)
    d.polygon(s((fx - 8, fy - 2), (fx + 10, fy - 2), (fx + 12, fy + 4), (fx - 10, fy + 4)), fill=(70, 50, 30, 255))
    d.polygon(s((fx + 8, fy - 4), (fx + 14, fy - 8), (fx + 12, fy)), fill=CL, outline=O, width=S)


def raptor1(d):
    leg(d, (52, 72), (36, 104), DG)
    raptor_body(d)
    leg(d, (68, 70), (86, 102), G)


def raptor2(d):
    leg(d, (52, 72), (62, 104), DG, dy=2)
    raptor_body(d, dy=2)
    leg(d, (68, 72), (56, 98), G, dy=2)


def raptor_duck(d):
    leg(d, (50, 80), (40, 104), DG)
    raptor_body(d, duck=True, dy=10)
    leg(d, (70, 80), (80, 104), G)


# ---------------------------------------------------------------- obstacles
def bramble(d):  # brambles (forest)
    for cx, cy, r in ((40, 88, 22), (70, 82, 26), (96, 90, 20), (58, 66, 18)):
        d.ellipse(box(cx - r, cy - r, cx + r, cy + r), fill=(70, 110, 50, 255), outline=O, width=S * 2)
    for x, y in ((30, 70), (52, 52), (78, 58), (100, 74), (64, 74), (40, 96), (88, 98)):
        d.polygon(s((x, y), (x + 4, y - 8), (x + 8, y)), fill=CL, outline=O, width=S)
    for x, y in ((50, 80), (82, 76)):
        d.ellipse(box(x, y, x + 6, y + 6), fill=(170, 40, 60, 255))


def stump(d):  # stump
    d.polygon(s((40, 108), (44, 40), (84, 40), (88, 108), (100, 110), (28, 110)), fill=(120, 84, 50, 255), outline=O, width=S * 2)
    d.ellipse(box(42, 32, 86, 48), fill=(214, 176, 120, 255), outline=O, width=S * 2)
    d.ellipse(box(54, 36, 74, 44), outline=(150, 110, 70, 255), width=S)
    for x in (52, 66, 78):
        d.line(s((x, 52), (x - 2, 100)), fill=(90, 60, 34, 255), width=S)
    d.polygon(s((84, 60), (100, 50), (96, 62)), fill=(120, 84, 50, 255), outline=O, width=S)


def cactus(d):  # cactus (desert)
    C = (90, 140, 70, 255)
    d.rounded_rectangle(box(52, 24, 74, 110), radius=10 * S, fill=C, outline=O, width=S * 2)
    d.rounded_rectangle(box(28, 50, 42, 82), radius=6 * S, fill=C, outline=O, width=S * 2)
    d.rounded_rectangle(box(28, 74, 56, 86), radius=6 * S, fill=C, outline=O, width=S * 2)
    d.rounded_rectangle(box(84, 40, 98, 70), radius=6 * S, fill=C, outline=O, width=S * 2)
    d.rounded_rectangle(box(70, 62, 98, 74), radius=6 * S, fill=C, outline=O, width=S * 2)
    for y in range(32, 104, 12):
        d.line(s((63, y), (63, y + 6)), fill=(60, 100, 50, 255), width=S)
    d.ellipse(box(56, 18, 70, 30), fill=(240, 120, 160, 255), outline=O, width=S)


def bones(d):  # kodo skull (desert, Barrens)
    d.polygon(s((24, 108), (30, 78), (60, 66), (96, 70), (108, 96), (104, 110)), fill=CL, outline=O, width=S * 2)
    d.polygon(s((36, 80), (14, 56), (20, 50), (44, 72)), fill=CL, outline=O, width=S * 2)
    d.polygon(s((92, 72), (112, 44), (118, 50), (100, 78)), fill=CL, outline=O, width=S * 2)
    d.ellipse(box(48, 80, 60, 92), fill=(60, 46, 36, 255)); d.ellipse(box(74, 80, 86, 92), fill=(60, 46, 36, 255))
    for x in (54, 62, 70, 78):
        d.line(s((x, 100), (x, 108)), fill=O, width=S)


def tombstone(d):  # tombstone (plague)
    d.rounded_rectangle(box(36, 30, 92, 112), radius=22 * S, fill=(150, 150, 156, 255), outline=O, width=S * 2)
    d.rectangle(box(36, 70, 92, 112), fill=(150, 150, 156, 255))
    d.line(s((36, 112), (36, 52)), fill=O, width=S * 2); d.line(s((92, 112), (92, 52)), fill=O, width=S * 2)
    d.line(s((64, 46), (64, 74)), fill=(90, 90, 96, 255), width=S * 4)
    d.line(s((54, 56), (74, 56)), fill=(90, 90, 96, 255), width=S * 4)
    d.polygon(s((40, 50), (52, 68), (46, 80)), fill=(110, 140, 80, 255))
    d.rectangle(box(26, 106, 102, 112), fill=(90, 110, 60, 255))


def icerock(d):  # ice block (snow)
    d.polygon(s((22, 110), (30, 64), (52, 34), (76, 44), (96, 30), (108, 70), (106, 110)), fill=(190, 220, 240, 255), outline=O, width=S * 2)
    d.polygon(s((52, 34), (60, 70), (76, 44)), fill=(150, 190, 220, 255))
    d.polygon(s((96, 30), (88, 76), (108, 70)), fill=(220, 238, 250, 255))
    d.line(s((40, 70), (54, 100)), fill=(120, 160, 200, 255), width=S * 2)
    d.polygon(s((22, 110), (36, 98), (60, 104), (86, 96), (106, 110)), fill=(250, 250, 252, 255))


def totem(d):  # troll totem (jungle)
    d.rectangle(box(46, 30, 82, 112), fill=(130, 90, 56, 255), outline=O, width=S * 2)
    d.rectangle(box(46, 60, 82, 64), fill=(80, 54, 34, 255))
    d.rectangle(box(46, 88, 82, 92), fill=(80, 54, 34, 255))
    for cy in (44, 74):
        d.ellipse(box(52, cy - 4, 60, cy + 4), fill=(240, 200, 60, 255)); d.ellipse(box(68, cy - 4, 76, cy + 4), fill=(240, 200, 60, 255))
        d.rectangle(box(54, cy + 7, 74, cy + 11), fill=CL)
    d.polygon(s((46, 34), (28, 18), (40, 40)), fill=(200, 60, 40, 255), outline=O, width=S)
    d.polygon(s((82, 34), (100, 18), (88, 40)), fill=(60, 140, 160, 255), outline=O, width=S)


def bat(d):  # bat
    BK = (70, 50, 70, 255)
    d.polygon(s((60, 60), (30, 34), (24, 50), (10, 48), (18, 64), (6, 74), (46, 72)), fill=BK, outline=O, width=S * 2)
    d.polygon(s((68, 60), (98, 34), (104, 50), (118, 48), (110, 64), (122, 74), (82, 72)), fill=BK, outline=O, width=S * 2)
    d.ellipse(box(48, 50, 80, 82), fill=(100, 76, 90, 255), outline=O, width=S * 2)
    d.polygon(s((52, 54), (50, 40), (60, 52)), fill=BK, outline=O, width=S); d.polygon(s((76, 54), (78, 40), (68, 52)), fill=BK, outline=O, width=S)
    eye(d, 58, 62, r=2, iris=(240, 60, 40, 255)); eye(d, 70, 62, r=2, iris=(240, 60, 40, 255))
    d.polygon(s((60, 72), (62, 77), (64, 72)), fill=CL); d.polygon(s((66, 72), (68, 77), (70, 72)), fill=CL)


def vulture(d):  # vulture (desert)
    BR = (110, 74, 50, 255)
    d.polygon(s((56, 62), (20, 40), (10, 52), (4, 50), (14, 66), (46, 74)), fill=BR, outline=O, width=S * 2)
    d.polygon(s((70, 62), (106, 40), (116, 52), (122, 50), (112, 66), (80, 74)), fill=BR, outline=O, width=S * 2)
    d.ellipse(box(46, 54, 82, 80), fill=(90, 60, 40, 255), outline=O, width=S * 2)
    d.ellipse(box(74, 44, 96, 62), fill=(220, 150, 140, 255), outline=O, width=S * 2)
    d.polygon(s((92, 52), (108, 56), (94, 60)), fill=(230, 200, 80, 255), outline=O, width=S)
    d.ellipse(box(70, 56, 86, 66), fill=CL)
    eye(d, 86, 51, r=1)


def owl(d):  # snowy owl (snow), faces left
    WH, GR = (240, 242, 248, 255), (150, 160, 180, 255)
    d.polygon(s((60, 58), (98, 30), (118, 40), (104, 50), (116, 56), (80, 72)), fill=WH, outline=O, width=S * 2)
    for x in (92, 102, 110):
        d.line(s((x, 40), (x - 6, 50)), fill=GR, width=S * 2)
    d.ellipse(box(38, 48, 80, 84), fill=WH, outline=O, width=S * 2)
    for x, y in ((52, 66), (62, 72), (56, 76), (68, 64)):
        d.polygon(s((x, y), (x + 3, y + 3), (x + 6, y)), fill=GR)
    d.polygon(s((66, 62), (40, 30), (28, 36), (38, 48), (30, 54), (56, 76)), fill=WH, outline=O, width=S * 2)
    d.ellipse(box(26, 38, 58, 66), fill=WH, outline=O, width=S * 2)
    eye(d, 36, 50, r=3, iris=(240, 190, 40, 255)); eye(d, 48, 50, r=3, iris=(240, 190, 40, 255))
    d.ellipse(box(35, 49, 38, 52), fill=CL); d.ellipse(box(47, 49, 50, 52), fill=CL)
    d.polygon(s((40, 54), (44, 54), (42, 60)), fill=(60, 50, 40, 255))


def parrot(d):  # jungle parrot, faces left
    RD, YE, BL = (220, 40, 40, 255), (250, 200, 40, 255), (40, 110, 220, 255)
    d.polygon(s((82, 66), (118, 76), (122, 84), (112, 82), (116, 90), (80, 76)), fill=BL, outline=O, width=S * 2)
    d.polygon(s((62, 58), (96, 28), (112, 34), (100, 44), (110, 48), (78, 68)), fill=YE, outline=O, width=S * 2)
    d.line(s((98, 34), (86, 52)), fill=BL, width=S * 3)
    d.ellipse(box(42, 52, 88, 80), fill=RD, outline=O, width=S * 2)
    d.polygon(s((70, 66), (50, 34), (40, 40), (48, 50), (42, 56), (60, 78)), fill=YE, outline=O, width=S * 2)
    d.line(s((50, 42), (62, 68)), fill=BL, width=S * 3)
    d.ellipse(box(28, 42, 58, 68), fill=RD, outline=O, width=S * 2)
    d.ellipse(box(34, 48, 46, 58), fill=(250, 250, 240, 255))
    eye(d, 40, 53, r=2)
    d.chord(box(16, 50, 36, 66), 90, 270, fill=(60, 50, 44, 255), outline=O, width=S)


def crow(d):  # plague crow, faces left
    BK, PU = (40, 36, 46, 255), (90, 70, 110, 255)
    d.polygon(s((84, 64), (120, 60), (124, 70), (116, 68), (118, 76), (84, 74)), fill=BK, outline=O, width=S * 2)
    d.polygon(s((62, 58), (90, 26), (104, 30), (96, 40), (108, 42), (98, 50), (78, 68)), fill=BK, outline=O, width=S * 2)
    for x in (88, 96):
        d.line(s((x, 36), (x - 8, 52)), fill=PU, width=S * 2)
    d.ellipse(box(42, 52, 90, 78), fill=BK, outline=O, width=S * 2)
    d.polygon(s((72, 64), (52, 34), (42, 40), (50, 50), (44, 56), (62, 78)), fill=PU, outline=O, width=S * 2)
    d.ellipse(box(26, 44, 54, 68), fill=BK, outline=O, width=S * 2)
    eye(d, 36, 52, r=2, iris=(150, 230, 80, 255))
    d.polygon(s((28, 54), (8, 60), (28, 62)), fill=(110, 110, 100, 255), outline=O, width=S)


def whelp(d):  # black dragon whelp (any biome), faces left
    BK, BE, HO = (44, 36, 40, 255), (220, 140, 60, 255), (230, 220, 190, 255)
    d.polygon(s((86, 66), (112, 62), (124, 54), (120, 68), (110, 72), (88, 76)), fill=BK, outline=O, width=S * 2)
    d.polygon(s((120, 56), (126, 50), (124, 60)), fill=BE)
    d.polygon(s((66, 58), (84, 22), (96, 30), (104, 20), (108, 34), (118, 32), (100, 56), (82, 66)), fill=BE, outline=O, width=S * 2)
    d.line(s((84, 24), (82, 62)), fill=BK, width=S * 2); d.line(s((104, 22), (90, 60)), fill=BK, width=S * 2)
    d.ellipse(box(44, 52, 92, 80), fill=BK, outline=O, width=S * 2)
    d.ellipse(box(52, 64, 84, 80), fill=BE)
    d.polygon(s((58, 58), (40, 28), (30, 32), (34, 44), (22, 46), (46, 70)), fill=BE, outline=O, width=S * 2)
    d.line(s((40, 30), (52, 62)), fill=BK, width=S * 2)
    d.polygon(s((50, 56), (34, 44), (18, 48), (10, 58), (22, 66), (44, 68)), fill=BK, outline=O, width=S * 2)
    d.polygon(s((14, 60), (4, 62), (14, 66)), fill=(240, 120, 40, 255))
    d.polygon(s((34, 46), (40, 34), (44, 48)), fill=HO, outline=O, width=S)
    d.polygon(s((42, 50), (52, 40), (50, 54)), fill=HO, outline=O, width=S)
    eye(d, 26, 54, r=2, iris=(250, 200, 40, 255))


# ---------------------------------------------------------------- backgrounds
BIOMES = {
    # high sky, low sky, far hill, near hill, ground, silhouette drawing
    "forest": ((120, 170, 210), (200, 225, 230), (110, 150, 110), (70, 110, 60), (120, 90, 50)),
    "desert": ((230, 170, 110), (250, 220, 160), (210, 150, 100), (190, 120, 70), (200, 160, 100)),
    "snow":   ((150, 180, 220), (225, 235, 245), (200, 215, 235), (170, 190, 220), (235, 240, 248)),
    "jungle": ((110, 170, 160), (190, 225, 190), (60, 120, 80), (40, 90, 50), (110, 80, 50)),
    "plague": ((90, 100, 80), (160, 170, 130), (90, 100, 80), (60, 66, 54), (90, 80, 60)),
}


def wave(W, base, amp, k, phase):
    return [(x, base - amp * (0.6 * math.sin(2 * math.pi * k * x / W + phase) + 0.4 * math.sin(2 * math.pi * 2 * k * x / W + phase * 2))) for x in range(0, W + 1, 4)]


def backdrop(biome):
    W, H, K = 512, 128, 4
    top, bot, far, near, _ = BIOMES[biome]
    img = Image.new("RGBA", (W * K, H * K))
    d = ImageDraw.Draw(img)
    for y in range(H * K):
        t = y / (H * K)
        d.line([(0, y), (W * K, y)], fill=tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3)) + (255,))

    def layer(pts, col):
        # edges outside the image: no vertical line visible at the tiling seam
        pts = [(-8, pts[0][1])] + list(pts) + [(W + 8, pts[-1][1])]
        poly = [(x * K, y * K) for x, y in pts] + [((W + 8) * K, (H + 8) * K), (-8 * K, (H + 8) * K)]
        d.polygon(poly, fill=col + (255,), outline=(60, 40, 25, 255), width=K * 2)

    if biome == "forest":
        layer(wave(W, 70, 14, 2, 0.3), far)
        for x in range(10, W, 46):
            h = 30 + (x * 7) % 18
            d.polygon([((x) * K, 96 * K), ((x + 14) * K, (96 - h) * K), ((x + 28) * K, 96 * K)], fill=near + (255,), outline=(60, 40, 25, 255), width=K * 2)
            d.rectangle([(x + 12) * K, 96 * K, (x + 16) * K, 104 * K], fill=(90, 60, 34, 255))
        layer(wave(W, 104, 4, 3, 1.0), (90, 130, 70))
    elif biome == "desert":
        layer(wave(W, 84, 10, 2, 0.8), far)
        for x0, w0, h0 in ((40, 70, 46), (250, 90, 58), (420, 60, 40)):
            d.polygon([(x0 * K, 100 * K), ((x0 + 10) * K, (100 - h0) * K), ((x0 + w0 - 10) * K, (100 - h0) * K), ((x0 + w0) * K, 100 * K)],
                      fill=near + (255,), outline=(60, 40, 25, 255), width=K * 2)
        d.ellipse([400 * K, 14 * K, 430 * K, 44 * K], fill=(255, 240, 200, 255))
        layer(wave(W, 106, 3, 2, 0.2), (220, 180, 120))
    elif biome == "snow":
        for x0, w0, h0 in ((-32, 160, 70), (90, 190, 84), (250, 150, 62), (370, 180, 78), (480, 160, 70)):
            peak = (x0 + w0 / 2, 100 - h0)
            d.polygon([(x0 * K, 100 * K), (peak[0] * K, peak[1] * K), ((x0 + w0) * K, 100 * K)],
                      fill=far + (255,), outline=(60, 40, 25, 255), width=K * 2)
            d.polygon([((peak[0] - 16) * K, (peak[1] + 18) * K), (peak[0] * K, peak[1] * K), ((peak[0] + 16) * K, (peak[1] + 18) * K),
                       ((peak[0] + 6) * K, (peak[1] + 14) * K), ((peak[0] - 4) * K, (peak[1] + 20) * K)], fill=(250, 250, 255, 255))
        for x in range(20, W, 64):
            d.polygon([(x * K, 100 * K), ((x + 12) * K, 70 * K), ((x + 24) * K, 100 * K)], fill=(60, 100, 90, 255), outline=(60, 40, 25, 255), width=K * 2)
            d.polygon([((x + 6) * K, 84 * K), ((x + 12) * K, 70 * K), ((x + 18) * K, 84 * K)], fill=(250, 250, 255, 255))
        layer(wave(W, 104, 3, 2, 0.0), near)
    elif biome == "jungle":
        layer(wave(W, 60, 12, 3, 0.5), far)
        for x in range(0, W, 38):
            h = 50 + (x * 13) % 24
            d.rectangle([(x + 16) * K, (104 - h) * K, (x + 20) * K, 104 * K], fill=(100, 70, 40, 255), outline=(60, 40, 25, 255), width=K)
            for a in range(5):
                ang = math.pi * (0.15 + 0.175 * a)
                ex, ey = x + 18 + 18 * math.cos(ang) * (1 if a < 3 else 1), 104 - h - 14 * math.sin(ang) + 6
                ex = x + 18 - 20 * math.cos(ang)
                d.line([((x + 18) * K, (104 - h) * K), (ex * K, ey * K)], fill=near + (255,), width=K * 5)
        layer(wave(W, 106, 4, 4, 0.7), (60, 110, 60))
    elif biome == "plague":
        layer(wave(W, 76, 10, 2, 1.2), far)
        for x in range(30, W, 90):
            d.line([(x * K, 104 * K), (x * K, 60 * K)], fill=near + (255,), width=K * 4)
            d.line([(x * K, 74 * K), ((x - 14) * K, 62 * K)], fill=near + (255,), width=K * 3)
            d.line([(x * K, 68 * K), ((x + 16) * K, 56 * K)], fill=near + (255,), width=K * 3)
        for x in range(70, W, 90):
            d.rounded_rectangle([x * K, 92 * K, (x + 10) * K, 106 * K], radius=4 * K, fill=(120, 120, 126, 255), outline=(60, 40, 25, 255), width=K)
        d.ellipse([60 * K, 14 * K, 84 * K, 38 * K], fill=(220, 230, 170, 255))
        layer(wave(W, 106, 3, 2, 0.4), (80, 90, 60))
    return img.resize((W, H), Image.LANCZOS)



# ---------------------------------------------------------------- tauren (coureur au choix)
TFUR = (128, 86, 52, 255); TDK = (90, 58, 34, 255); HORN = (236, 226, 196, 255); TCL = (70, 110, 150, 255)
HOOF = (50, 40, 34, 255)


def hoof_leg(d, hip, foot, c):
    hx, hy = hip; fx, fy = foot
    d.line(s((hx, hy), ((hx + fx) / 2 + 4, (hy + fy) / 2), (fx, fy)), fill=c, width=S * 9)
    d.rounded_rectangle(box(fx - 8, fy - 2, fx + 8, fy + 6), radius=2 * S, fill=HOOF, outline=O, width=S)


def tauren_top(d, dy=0):
    def q(*pts): return s(*[(x, y + dy) for x, y in pts])
    d.polygon(q((30, 54), (48, 40), (82, 42), (92, 60), (84, 90), (38, 90)), fill=TFUR, outline=O, width=S * 2)
    d.polygon(q((42, 80), (82, 80), (84, 94), (40, 94)), fill=TCL, outline=O, width=S)
    for x in (48, 58, 68, 78):
        d.polygon(q((x, 84), (x + 4, 88), (x, 92), (x - 4, 88)), fill=(230, 200, 90, 255))
    d.line(q((86, 58), (100, 70)), fill=TFUR, width=S * 10)
    d.ellipse(box(96, 64 + dy, 108, 76 + dy), fill=TDK, outline=O, width=S)
    d.polygon(q((58, 30), (80, 24), (100, 34), (106, 48), (98, 56), (76, 54), (60, 46)), fill=TFUR, outline=O, width=S * 2)
    d.ellipse(box(94, 40 + dy, 110, 56 + dy), fill=(70, 50, 44, 255), outline=O, width=S)
    d.ellipse(box(100, 50 + dy, 108, 60 + dy), outline=(220, 190, 80, 255), width=S * 2)
    d.polygon(q((62, 28), (46, 26), (36, 10), (48, 16), (66, 22)), fill=HORN, outline=O, width=S * 2)
    d.polygon(q((76, 24), (84, 10), (82, 0), (92, 8), (88, 26)), fill=HORN, outline=O, width=S * 2)
    d.polygon(q((60, 38), (50, 36), (54, 44)), fill=TFUR, outline=O, width=S)
    d.line(q((62, 46), (56, 66)), fill=(200, 170, 110, 255), width=S * 3)
    eye(d, 86, 34 + dy, r=2)


def tauren1(d):
    hoof_leg(d, (52, 90), (34, 104), TDK)
    tauren_top(d)
    hoof_leg(d, (70, 90), (88, 102), TFUR)


def tauren2(d):
    hoof_leg(d, (52, 92), (62, 104), TDK)
    tauren_top(d, dy=2)
    hoof_leg(d, (70, 92), (56, 98), TFUR)


def tauren_duck(d):
    # Charges on all fours, horns forward, all below the ducking hitbox.
    for x0, x1 in ((30, 22), (80, 92)):
        hoof_leg(d, (x0 + 6, 92), (x1, 104), TDK)
    d.ellipse(box(14, 68, 96, 100), fill=TFUR, outline=O, width=S * 2)
    d.polygon(s((24, 88), (70, 88), (72, 100), (22, 100)), fill=TCL, outline=O, width=S)
    for x0, x1 in ((44, 38), (70, 78)):
        hoof_leg(d, (x0, 94), (x1, 106), TFUR)
    d.polygon(s((84, 72), (108, 70), (124, 80), (122, 94), (100, 98), (86, 92)), fill=TFUR, outline=O, width=S * 2)
    d.ellipse(box(112, 80, 126, 96), fill=(70, 50, 44, 255), outline=O, width=S)
    d.polygon(s((96, 72), (110, 66), (126, 64), (112, 74)), fill=HORN, outline=O, width=S * 2)
    d.polygon(s((88, 74), (96, 62), (106, 58), (98, 72)), fill=HORN, outline=O, width=S * 2)
    eye(d, 108, 80, r=2)

SPRITES = {"game_raptor1": raptor1, "game_raptor2": raptor2, "game_raptor_duck": raptor_duck,
           "game_bramble": bramble, "game_stump": stump, "game_cactus": cactus, "game_bones": bones,
           "game_tombstone": tombstone, "game_icerock": icerock, "game_totem": totem,
           "game_bat": bat, "game_vulture": vulture, "game_owl": owl, "game_parrot": parrot, "game_crow": crow, "game_whelp": whelp,
           "game_tauren1": tauren1, "game_tauren2": tauren2, "game_tauren_duck": tauren_duck}

FACE_RIGHT = {"game_vulture"}   # drawn facing right

if __name__ == "__main__":
    out_png = sys.argv[1] if len(sys.argv) > 1 else None
    for name, fn in SPRITES.items():
        img = cutout(fn)
        if name in FACE_RIGHT:   # flyers come from the right: turn them toward the runner
            img = img.transpose(Image.FLIP_LEFT_RIGHT)
        save_tga(img, os.path.join(MEDIA, f"{name}.tga"))
        if out_png: img.save(os.path.join(out_png, f"{name}.png"))
    for b in BIOMES:
        img = backdrop(b)
        save_tga(img, os.path.join(MEDIA, f"game_bg_{b}.tga"))
        if out_png: img.save(os.path.join(out_png, f"game_bg_{b}.png"))
    print("ok")
