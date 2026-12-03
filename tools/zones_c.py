#!/usr/bin/env python3
# FlyIdle: zone-scene figurines, third batch (Romain's region-by-region feedback, Eastern Kingdoms).
# Original cut-paper drawing, inspired by the game models (nothing is extracted from the client).
#   python3 zones_c.py [preview_folder]
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sprites_lib import cutout, save_tga, s, box, OUTL, S
from characters_v2 import eye, run_legs, orc_head, SKIN, MEDIA

O = OUTL
MET = (184, 188, 198, 255); GO = (214, 176, 60, 255); CL = (240, 232, 210, 255)
WOOD = (120, 80, 44, 255); FIRE = (250, 160, 40, 255); FIRE2 = (255, 230, 120, 255)


def body(d, torso, legs, boots, hip=84, top=48):
    # Running humanoid: legs, then a rounded torso. Arms and head are drawn by each figure.
    run_legs(d, legs, legs, boots, hip=hip)
    d.rounded_rectangle(box(44, top, 76, hip + 6), radius=6 * S, fill=torso, outline=O, width=S * 2)


def human_head(d, skin=SKIN, cx=61, cy=32, hair=None):
    d.ellipse(box(cx - 13, cy - 14, cx + 13, cy + 14), fill=skin, outline=O, width=S * 2)
    eye(d, cx + 6, cy - 2)
    if hair:
        d.chord(box(cx - 14, cy - 16, cx + 12, cy + 6), 160, 330, fill=hair, outline=O, width=S)


def flame(d, x, y, k=1.0):
    d.polygon(s((x - 6 * k, y), (x - 2 * k, y - 12 * k), (x + 2 * k, y - 6 * k), (x + 4 * k, y - 16 * k), (x + 8 * k, y)),
              fill=FIRE, outline=O, width=S)
    d.polygon(s((x - 2 * k, y), (x + 1 * k, y - 7 * k), (x + 4 * k, y)), fill=FIRE2)


def blackrock(d):
    # Blackrock orc: green skin, black spiked armor with the red Blackrock eye, cleaver.
    SK = (110, 140, 70, 255); BK = (50, 46, 50, 255); RD = (170, 30, 30, 255)
    body(d, BK, (70, 60, 50, 255), (40, 36, 36, 255), top=46)
    d.ellipse(box(54, 58, 66, 70), fill=RD, outline=O, width=S)
    d.polygon(s((40, 44), (34, 34), (52, 44)), fill=BK, outline=O, width=S)
    d.line(s((72, 56), (90, 48)), fill=SK, width=S * 6)
    d.polygon(s((88, 50), (96, 22), (110, 26), (102, 52)), fill=MET, outline=O, width=S * 2)
    d.line(s((92, 52), (88, 62)), fill=WOOD, width=S * 3)
    orc_head(d, 62, 30, SK, hair=(30, 26, 24, 255))


def watchman(d):
    # Night Watch volunteer (Duskwood): brown leather, grey hood, torch held high.
    LE = (110, 80, 50, 255); HOOD = (110, 110, 100, 255)
    body(d, LE, (80, 64, 44, 255), (50, 38, 28, 255))
    d.rectangle(box(44, 80, 76, 84), fill=(60, 40, 24, 255))
    d.line(s((72, 56), (88, 40)), fill=LE, width=S * 6)
    d.line(s((88, 46), (94, 12)), fill=WOOD, width=S * 3)
    flame(d, 94, 14, 1.2)
    human_head(d, cx=62, cy=32)
    d.chord(box(46, 14, 78, 46), 150, 340, fill=HOOD, outline=O, width=S * 2)
    d.polygon(s((52, 36), (70, 40), (64, 46), (54, 46)), fill=(120, 90, 60, 255))


def prisoner(d):
    # Stockade escapee: torn grey rags, ball and chain dragging behind, bald head.
    RG = (150, 146, 136, 255)
    run_legs(d, RG, RG, (120, 100, 80, 255))
    d.polygon(s((44, 48), (76, 48), (78, 90), (70, 86), (62, 92), (54, 86), (44, 92)), fill=RG, outline=O, width=S * 2)
    for y in (58, 70):
        d.line(s((46, y), (74, y)), fill=(110, 106, 98, 255), width=S * 2)
    d.line(s((40, 104), (10, 104)), fill=(90, 90, 96, 255), width=S * 2)
    d.ellipse(box(0, 94, 16, 110), fill=(70, 70, 76, 255), outline=O, width=S * 2)
    d.line(s((72, 56), (90, 44)), fill=SKIN, width=S * 5)
    human_head(d, cx=62, cy=32)
    d.line(s((52, 40), (64, 42)), fill=(150, 110, 90, 255), width=S)


def mechastrider(d):
    # Broken gnome mechanostrider: long bird legs, rusty body, smoke and sparks, a loose spring.
    RU = (170, 150, 130, 255); DK = (110, 100, 96, 255)
    for a, b, c in (((50, 70), (38, 88), (46, 106)), ((70, 70), (84, 86), (78, 106))):
        d.line(s(a, b), fill=DK, width=S * 4); d.line(s(b, c), fill=DK, width=S * 4)
        d.polygon(s((c[0] - 8, c[1]), (c[0] + 8, c[1]), (c[0] + 4, c[1] + 4), (c[0] - 6, c[1] + 4)), fill=DK, outline=O, width=S)
    d.ellipse(box(30, 46, 90, 78), fill=RU, outline=O, width=S * 2)
    d.line(s((84, 54), (102, 32)), fill=DK, width=S * 4)
    d.polygon(s((96, 28), (118, 26), (120, 36), (100, 40)), fill=RU, outline=O, width=S * 2)
    eye(d, 110, 31, r=2, iris=(240, 60, 40, 255))
    for x, y, r in ((40, 36, 6), (32, 24, 8), (22, 12, 9)):
        d.ellipse(box(x - r, y - r, x + r, y + r), fill=(90, 90, 96, 200))
    for x, y in ((92, 60), (98, 66)):
        d.line(s((x, y), (x + 6, y - 6)), fill=(255, 220, 60, 255), width=S * 2)
    for k in range(4):
        d.arc(box(56 + k * 4, 36, 64 + k * 4, 46), 180, 360, fill=MET, width=S * 2)
    d.rectangle(box(44, 56, 60, 62), fill=(220, 90, 160, 255))


def dragonmaw(d):
    # Dragonmaw orc (Grim Batol): grey-green skin, red leather, dragon-tooth necklace, net.
    SK = (120, 130, 100, 255); RD = (130, 40, 30, 255)
    body(d, RD, (80, 50, 40, 255), (50, 34, 28, 255))
    d.line(s((48, 52), (70, 70)), fill=CL, width=S * 2)
    d.line(s((72, 56), (92, 44)), fill=SK, width=S * 6)
    for k in range(4):
        d.line(s((86 + k * 6, 20), (92 + k * 4, 52)), fill=(150, 130, 90, 255), width=S)
        d.line(s((84, 24 + k * 8), (112, 22 + k * 8)), fill=(150, 130, 90, 255), width=S)
    orc_head(d, 62, 30, SK, hair=(40, 30, 26, 255))


def fencreeper(d):
    # Fen creeper (Wetlands): a big walking tuft of swamp grass with two glowing eyes.
    G1 = (90, 120, 60, 255); G2 = (120, 150, 70, 255); G3 = (70, 96, 50, 255)
    for x in (34, 70):
        d.polygon(s((x, 84), (x + 12, 84), (x + 14, 106), (x - 2, 106)), fill=G3, outline=O, width=S * 2)
    d.ellipse(box(16, 30, 104, 96), fill=G1, outline=O, width=S * 2)
    for i in range(14):
        a = math.pi * (0.1 + 0.8 * i / 13)
        x0, y0 = 60 - 40 * math.cos(a), 62 - 30 * math.sin(a)
        d.polygon(s((x0 - 4, y0 + 6), (x0 - 8 * math.cos(a), y0 - 18 * math.sin(a)), (x0 + 4, y0 + 6)), fill=G2 if i % 2 else G3)
    for x in (30, 50, 70, 90):
        d.line(s((x, 70), (x - 4, 92)), fill=G3, width=S * 2)
    eye(d, 72, 54, r=3, iris=(250, 240, 100, 255)); eye(d, 86, 54, r=3, iris=(250, 240, 100, 255))


def traveler(d):
    # Traveler: green hood, brown cloak, big backpack, walking stick.
    GR = (70, 110, 70, 255); BR = (130, 90, 56, 255)
    d.rounded_rectangle(box(26, 44, 48, 80), radius=4 * S, fill=(150, 110, 70, 255), outline=O, width=S * 2)
    d.rectangle(box(24, 50, 50, 54), fill=(90, 60, 36, 255))
    d.ellipse(box(26, 34, 46, 46), fill=(170, 60, 50, 255), outline=O, width=S)
    body(d, BR, (110, 90, 60, 255), (70, 50, 30, 255))
    d.line(s((72, 56), (88, 60)), fill=BR, width=S * 5)
    d.line(s((86, 104), (96, 30)), fill=WOOD, width=S * 3)
    human_head(d, cx=62, cy=32, hair=(120, 80, 40, 255))
    d.chord(box(46, 14, 78, 44), 150, 330, fill=GR, outline=O, width=S * 2)


def broom(d):
    # Enchanted broom (Alterac / Dalaran): straw broom hopping on its bristles, arcane sparkles.
    d.line(s((60, 84), (84, 10)), fill=WOOD, width=S * 4)
    d.polygon(s((48, 82), (72, 82), (84, 106), (36, 106)), fill=(220, 190, 100, 255), outline=O, width=S * 2)
    for x in (44, 52, 60, 68, 76):
        d.line(s((60, 84), (x, 106)), fill=(180, 150, 70, 255), width=S)
    d.rectangle(box(52, 80, 70, 86), fill=(150, 60, 160, 255), outline=O, width=S)
    for x, y in ((90, 20), (100, 40), (40, 60), (96, 70)):
        d.polygon(s((x, y - 5), (x + 2, y - 1), (x + 6, y), (x + 2, y + 1), (x, y + 5), (x - 2, y + 1), (x - 6, y), (x - 2, y - 1)),
                  fill=(200, 140, 255, 255))


def worgen(d):
    # Worgen (Silverpine, Duskwood): grey wolf-man, hunched, claws forward, tattered trousers.
    FU = (110, 104, 100, 255); DK = (80, 74, 72, 255)
    run_legs(d, DK, FU, (60, 56, 54, 255), hip=82)
    d.polygon(s((40, 50), (74, 42), (80, 86), (42, 88)), fill=FU, outline=O, width=S * 2)
    d.polygon(s((42, 78), (80, 78), (78, 92), (44, 92)), fill=(90, 70, 50, 255), outline=O, width=S)
    d.line(s((74, 54), (98, 58)), fill=FU, width=S * 6)
    for k in range(3):
        d.line(s((98, 56 + k * 3), (106, 54 + k * 4)), fill=CL, width=S)
    d.polygon(s((62, 24), (90, 26), (106, 36), (104, 44), (84, 46), (62, 46)), fill=FU, outline=O, width=S * 2)
    d.polygon(s((64, 26), (66, 8), (76, 24)), fill=FU, outline=O, width=S)
    d.polygon(s((94, 42), (96, 46), (98, 42), (100, 46), (102, 42)), fill=CL)
    eye(d, 82, 32, r=2, iris=(240, 200, 40, 255))


def emerald(d):
    # Emerald Dream dragon (Seradane): big green dragon, pale belly, closed eyes, flying.
    GR = (70, 150, 90, 255); DK = (50, 110, 70, 255); BE = (200, 220, 160, 255)
    d.polygon(s((50, 56), (28, 8), (22, 24), (8, 22), (16, 40), (2, 44), (34, 64)), fill=DK, outline=O, width=S * 2)
    d.polygon(s((20, 70), (4, 64), (0, 74), (14, 78)), fill=GR, outline=O, width=S)
    d.ellipse(box(14, 54, 90, 88), fill=GR, outline=O, width=S * 2)
    d.chord(box(24, 66, 86, 92), 0, 180, fill=BE)
    d.polygon(s((60, 58), (66, 4), (80, 18), (92, 6), (94, 28), (108, 28), (84, 64)), fill=GR, outline=O, width=S * 2)
    d.polygon(s((80, 60), (104, 40), (120, 44), (124, 56), (106, 62)), fill=GR, outline=O, width=S * 2)
    d.polygon(s((104, 42), (100, 30), (110, 40)), fill=(230, 220, 180, 255), outline=O, width=S)
    d.line(s((110, 48), (116, 48)), fill=O, width=S * 2)
    d.polygon(s((40, 86), (36, 100), (48, 98)), fill=GR, outline=O, width=S)


def darkiron(d):
    # Dark Iron dwarf: grey skin, black beard, dark iron armor with red glow, hammer.
    SK = (120, 120, 128, 255); AR = (60, 56, 60, 255)
    run_legs(d, AR, AR, (40, 36, 40, 255), hip=88)
    d.rounded_rectangle(box(38, 52, 82, 92), radius=8 * S, fill=AR, outline=O, width=S * 2)
    d.ellipse(box(54, 66, 66, 78), fill=(230, 80, 30, 255))
    d.line(s((78, 62), (94, 52)), fill=SK, width=S * 6)
    d.line(s((94, 56), (98, 20)), fill=WOOD, width=S * 3)
    d.rectangle(box(88, 12, 110, 26), fill=MET, outline=O, width=S * 2)
    d.ellipse(box(46, 22, 76, 52), fill=SK, outline=O, width=S * 2)
    d.polygon(s((50, 42), (78, 40), (72, 70), (60, 74), (50, 62)), fill=(30, 26, 28, 255), outline=O, width=S)
    eye(d, 68, 34, r=2, iris=(250, 120, 40, 255))
    d.chord(box(44, 14, 78, 40), 180, 360, fill=AR, outline=O, width=S * 2)


def deathwing(d):
    # Deathwing: huge black dragon, molten cracks, iron plates bolted on, flying.
    BK = (40, 34, 36, 255); LA = (250, 120, 30, 255); PL = (120, 120, 130, 255)
    d.polygon(s((44, 56), (20, 4), (12, 20), (0, 18), (8, 36), (0, 46), (30, 62)), fill=BK, outline=O, width=S * 2)
    d.ellipse(box(10, 52, 92, 90), fill=BK, outline=O, width=S * 2)
    for a, b in (((24, 70), (40, 80)), ((50, 62), (60, 76)), ((70, 70), (82, 64))):
        d.line(s(a, b), fill=LA, width=S * 2)
    d.rectangle(box(36, 54, 64, 64), fill=PL, outline=O, width=S)
    for x in (40, 48, 56):
        d.ellipse(box(x, 57, x + 3, 60), fill=O)
    d.polygon(s((58, 58), (62, 0), (78, 16), (92, 2), (96, 26), (112, 26), (82, 64)), fill=BK, outline=O, width=S * 2)
    d.line(s((66, 30), (74, 52)), fill=LA, width=S * 2)
    d.polygon(s((80, 58), (104, 38), (122, 40), (126, 54), (106, 62)), fill=BK, outline=O, width=S * 2)
    d.polygon(s((100, 40), (98, 24), (108, 38)), fill=PL, outline=O, width=S)
    d.line(s((112, 54), (124, 54)), fill=LA, width=S * 2)
    eye(d, 110, 46, r=2, iris=(250, 200, 60, 255))


def felorc(d):
    # Fel orc from the Dark Portal: red skin, spiked armor, axe.
    SK = (190, 60, 50, 255); AR = (70, 50, 50, 255)
    body(d, AR, (90, 50, 46, 255), (50, 30, 30, 255))
    for x in (46, 60):
        d.polygon(s((x, 48), (x + 4, 38), (x + 8, 48)), fill=MET, outline=O, width=S)
    d.line(s((72, 56), (90, 44)), fill=SK, width=S * 6)
    d.line(s((90, 50), (96, 14)), fill=WOOD, width=S * 3)
    d.polygon(s((96, 14), (112, 10), (110, 30), (96, 26)), fill=MET, outline=O, width=S * 2)
    orc_head(d, 62, 30, SK, hair=(30, 20, 20, 255))


def darkportal(d):
    # The Dark Portal: two massive carved pillars, a heavy lintel with curved horns,
    # and the swirling fel-green portal between them.
    ST = (104, 108, 96, 255); DK = (70, 74, 66, 255); HI = (150, 154, 136, 255)
    GN1 = (40, 110, 50, 255); GN2 = (90, 190, 80, 255); GN3 = (190, 250, 140, 255)
    # portal surface; the swirl is a separate texture that turns in game (darkportal_swirl)
    d.rectangle(box(30, 30, 98, 112), fill=GN1)
    d.ellipse(box(32, 40, 96, 104), fill=(60, 150, 60, 255))
    # pillars: wider at the base, carved bands
    for x0, x1 in ((10, 32), (96, 118)):
        d.polygon(s((x0 + 2, 28), (x1 - 2, 28), (x1 + 3, 112), (x0 - 3, 112)), fill=ST, outline=O, width=S * 2)
        d.line(s((x0 + 4, 30), (x0 + 1, 110)), fill=HI, width=S * 2)
        for y in (44, 66, 88):
            d.rectangle(box(x0, y, x1, y + 5), fill=DK, outline=O, width=S)
        d.polygon(s(((x0 + x1) / 2 - 4, 52), ((x0 + x1) / 2, 46), ((x0 + x1) / 2 + 4, 52), ((x0 + x1) / 2, 60)), fill=GN2)
    d.rectangle(box(2, 108, 126, 118), fill=DK, outline=O, width=S * 2)
    # lintel with curved horns at both ends
    d.polygon(s((4, 34), (8, 18), (120, 18), (124, 34)), fill=ST, outline=O, width=S * 2)
    d.line(s((10, 20), (118, 20)), fill=HI, width=S * 2)
    d.polygon(s((6, 20), (0, 2), (12, 8), (20, 20)), fill=DK, outline=O, width=S * 2)
    d.polygon(s((122, 20), (128, 2), (116, 8), (108, 20)), fill=DK, outline=O, width=S * 2)
    d.polygon(s((54, 18), (64, 4), (74, 18)), fill=DK, outline=O, width=S * 2)
    d.polygon(s((60, 26), (64, 20), (68, 26), (64, 32)), fill=GN2, outline=O, width=S)


def portal_swirl():
    # Swirl of the Dark Portal, alone on a transparent square: the game spins it inside the gate.
    from PIL import Image, ImageDraw
    N = 128 * S
    img = Image.new("RGBA", (N, N), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for r, c in ((30, (60, 150, 60, 230)), (22, (90, 190, 80, 255)), (12, (150, 230, 110, 255)), (5, (190, 250, 140, 255))):
        d.ellipse(box(64 - r, 64 - r, 64 + r, 64 + r), fill=c)
    for k, c in enumerate(((170, 90, 200, 255), (230, 140, 60, 255), (190, 250, 140, 255))):
        pts = []
        for t in range(26):
            ang = math.radians(k * 120 + t * 14); rr = 4 + t * 1.05
            pts.append((64 + rr * math.cos(ang), 64 + rr * math.sin(ang)))
        d.line([(x * S, y * S) for x, y in pts], fill=c, width=S * 2)
    return img.resize((128, 128), Image.LANCZOS)


def naxxramas(d):
    # Naxxramas: the floating Scourge necropolis, green-lit, with chains and spikes underneath.
    ST = (110, 110, 120, 255); DK = (70, 70, 80, 255); GN = (120, 230, 110, 255)
    d.polygon(s((10, 50), (118, 50), (100, 70), (82, 96), (64, 110), (46, 96), (28, 70)), fill=ST, outline=O, width=S * 2)
    for x in (30, 52, 76, 98):
        d.polygon(s((x - 8, 50), (x, 24), (x + 8, 50)), fill=DK, outline=O, width=S * 2)
        d.ellipse(box(x - 2, 38, x + 2, 44), fill=GN)
    d.polygon(s((54, 50), (64, 10), (74, 50)), fill=DK, outline=O, width=S * 2)
    for x, y in ((40, 62), (60, 66), (80, 62), (64, 84)):
        d.rectangle(box(x, y, x + 6, y + 6), fill=GN)
    d.line(s((20, 54), (10, 70)), fill=(90, 90, 96, 255), width=S * 2)
    d.line(s((108, 54), (118, 70)), fill=(90, 90, 96, 255), width=S * 2)


def baron(d):
    # Baron Rivendare (Stratholme): death knight in black plate on a skeletal deathcharger.
    BN = (220, 214, 196, 255); BK = (50, 50, 58, 255)
    for x in (24, 40, 74, 90):
        d.line(s((x, 80), (x - 6 + (x % 3) * 4, 108)), fill=BN, width=S * 3)
    d.ellipse(box(14, 58, 100, 88), fill=BK, outline=O, width=S * 2)
    for x in (30, 44, 58, 72):
        d.line(s((x, 64), (x + 2, 84)), fill=BN, width=S * 2)
    d.polygon(s((92, 64), (110, 40), (124, 46), (122, 58), (104, 74)), fill=BN, outline=O, width=S * 2)
    eye(d, 114, 47, r=2, iris=(120, 220, 255, 255))
    d.line(s((16, 66), (2, 82)), fill=(120, 220, 255, 255), width=S * 3)
    d.polygon(s((46, 60), (74, 60), (72, 24), (48, 24)), fill=BK, outline=O, width=S * 2)
    d.ellipse(box(50, 4, 72, 28), fill=BK, outline=O, width=S * 2)
    d.rectangle(box(60, 14, 70, 17), fill=(120, 220, 255, 255))
    d.line(s((70, 34), (112, 4)), fill=MET, width=S * 3)
    d.polygon(s((44, 26), (36, 20), (48, 32)), fill=BK, outline=O, width=S)


def crusader(d, tabard, emblem, cape):
    body(d, MET, MET, (110, 114, 124, 255))
    d.polygon(s((44, 50), (36, 90), (46, 92)), fill=cape, outline=O, width=S)
    d.polygon(s((50, 54), (70, 54), (72, 98), (60, 94), (48, 98)), fill=tabard, outline=O, width=S)
    emblem(d)
    d.line(s((72, 56), (88, 44)), fill=MET, width=S * 6)
    d.line(s((88, 48), (110, 6)), fill=MET, width=S * 3)
    d.line(s((84, 38), (96, 46)), fill=GO, width=S * 2)
    human_head(d, cx=62, cy=32, hair=(200, 170, 110, 255))


def scarlet(d):
    # Scarlet Crusade soldier: red and white tabard with the scarlet flame, sword raised.
    def em(d):
        d.polygon(s((56, 74), (60, 62), (64, 74)), fill=(250, 200, 60, 255))
    crusader(d, (180, 30, 30, 255), em, (240, 236, 226, 255))


def argent(d):
    # Argent Dawn crusader: white and gold tabard with the argent sun, sword raised.
    def em(d):
        d.ellipse(box(54, 62, 66, 74), fill=GO, outline=O, width=S)
    crusader(d, (236, 236, 240, 255), em, (90, 110, 170, 255))


def stromgarde(d):
    # Stromgarde soldier (Arathi): red tabard with the yellow fist, round shield, sword.
    RD = (160, 40, 40, 255)
    body(d, MET, MET, (110, 114, 124, 255))
    d.polygon(s((50, 54), (70, 54), (72, 98), (60, 94), (48, 98)), fill=RD, outline=O, width=S)
    d.ellipse(box(56, 64, 64, 72), fill=GO)
    d.ellipse(box(28, 50, 52, 74), fill=(140, 100, 60, 255), outline=O, width=S * 2)
    d.ellipse(box(36, 58, 44, 66), fill=MET)
    d.line(s((72, 56), (88, 46)), fill=MET, width=S * 6)
    d.line(s((88, 48), (104, 14)), fill=MET, width=S * 3)
    human_head(d, cx=62, cy=32)
    d.chord(box(46, 14, 78, 40), 180, 360, fill=MET, outline=O, width=S * 2)


def lostone(d):
    # Lost One (Swamp of Sorrows): broken draenei, blue-grey skin, tentacle beard, hooves, hunched.
    SK = (110, 130, 170, 255); RG = (120, 90, 60, 255)
    for a, b in (((50, 84), (40, 104)), ((68, 84), (80, 104))):
        d.line(s(a, b), fill=SK, width=S * 7)
        d.polygon(s((b[0] - 6, b[1]), (b[0] + 6, b[1]), (b[0] + 4, b[1] + 6), (b[0] - 4, b[1] + 6)), fill=(60, 50, 50, 255))
    d.polygon(s((40, 50), (76, 44), (80, 88), (40, 90)), fill=RG, outline=O, width=S * 2)
    d.line(s((74, 56), (94, 66)), fill=SK, width=S * 5)
    d.line(s((90, 100), (100, 40)), fill=WOOD, width=S * 3)
    d.ellipse(box(56, 18, 86, 48), fill=SK, outline=O, width=S * 2)
    for x in (68, 74, 80):
        d.line(s((x, 44), (x - 2, 58)), fill=SK, width=S * 3)
    d.polygon(s((60, 24), (48, 10), (62, 20)), fill=(70, 60, 60, 255), outline=O, width=S)
    eye(d, 78, 30, r=2, iris=(220, 240, 255, 255))


def dragonkin(d):
    # Green dragonkin of the Sunken Temple: upright dragon-man, wings, spear.
    GR = (70, 140, 80, 255); BE = (210, 200, 140, 255)
    d.polygon(s((46, 56), (22, 22), (14, 40), (30, 64)), fill=(60, 110, 70, 255), outline=O, width=S * 2)
    run_legs(d, GR, GR, (50, 80, 50, 255))
    d.rounded_rectangle(box(44, 46, 76, 90), radius=6 * S, fill=GR, outline=O, width=S * 2)
    d.rounded_rectangle(box(52, 54, 70, 88), radius=4 * S, fill=BE)
    d.line(s((40, 86), (24, 100)), fill=GR, width=S * 4)
    d.line(s((72, 56), (88, 48)), fill=GR, width=S * 6)
    d.line(s((86, 100), (98, 8)), fill=WOOD, width=S * 3)
    d.polygon(s((94, 12), (99, 0), (104, 12)), fill=MET, outline=O, width=S)
    d.polygon(s((56, 24), (80, 22), (94, 30), (90, 40), (58, 40)), fill=GR, outline=O, width=S * 2)
    d.polygon(s((58, 26), (52, 12), (64, 22)), fill=BE, outline=O, width=S)
    eye(d, 76, 28, r=2, iris=(250, 200, 40, 255))


FIGURES = {"blackrock": blackrock, "watchman": watchman, "prisoner": prisoner, "mechastrider": mechastrider,
           "dragonmaw": dragonmaw, "fencreeper": fencreeper, "traveler": traveler, "broom": broom, "worgen": worgen,
           "emerald": emerald, "darkiron": darkiron, "deathwing": deathwing, "felorc": felorc, "darkportal": darkportal,
           "naxxramas": naxxramas, "baron": baron, "scarlet": scarlet, "argent": argent, "stromgarde": stromgarde,
           "lostone": lostone, "dragonkin": dragonkin}

if __name__ == "__main__":
    out_png = sys.argv[1] if len(sys.argv) > 1 else None
    for name, fn in FIGURES.items():
        img = cutout(fn)
        save_tga(img, os.path.join(MEDIA, f"{name}.tga"))
        if out_png:
            img.save(os.path.join(out_png, f"{name}.png"))
        print(f"written: {name}.tga")
    save_tga(portal_swirl(), os.path.join(MEDIA, "darkportal_swirl.tga"))
