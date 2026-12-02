#!/usr/bin/env python3
# FlyIdle: zone-scene figurines, Eastern Kingdoms.
# Original cut-paper drawing, inspired by the game models (nothing is extracted from the client).
#   python3 zones_a.py [preview_folder]
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sprites_lib import cutout, save_tga, s, box, OUTL, S
from characters_v2 import eye, run_legs, orc_head, SKIN, MEDIA

O = OUTL
MET = (184, 188, 198, 255); GO = (214, 176, 60, 255); CL = (240, 232, 210, 255)


def guard(d):
    # Alliance guard: silver plate, blue tabard with golden lion, nasal helmet, spear.
    BL = (40, 70, 150, 255)
    run_legs(d, MET, MET, (110, 114, 124, 255), hip=84)
    d.rounded_rectangle(box(44, 48, 76, 90), radius=6 * S, fill=MET, outline=O, width=S * 2)
    d.polygon(s((50, 54), (70, 54), (72, 98), (60, 94), (48, 98)), fill=BL, outline=O, width=S)
    d.ellipse(box(54, 64, 66, 76), fill=GO)
    d.rectangle(box(44, 80, 76, 84), fill=(90, 60, 34, 255))
    d.line(s((30, 100), (100, 14)), fill=(120, 80, 44, 255), width=S * 3)                  # spear
    d.polygon(s((96, 18), (106, 4), (104, 20)), fill=MET, outline=O, width=S)
    d.line(s((72, 58), (82, 54)), fill=MET, width=S * 8)
    d.ellipse(box(78, 48, 88, 58), fill=SKIN, outline=O, width=S)
    d.ellipse(box(48, 18, 74, 46), fill=SKIN, outline=O, width=S * 2)
    eye(d, 66, 32)
    d.polygon(s((54, 40), (72, 40), (68, 46), (56, 46)), fill=(130, 90, 50, 255))           # moustache-beard
    d.chord(box(44, 10, 78, 40), 180, 360, fill=MET, outline=O, width=S * 2)
    d.rectangle(box(62, 24, 65, 36), fill=MET, outline=O, width=S)                         # nasal guard
    d.polygon(s((56, 10), (60, 2), (64, 10)), fill=(40, 70, 150, 255), outline=O, width=S)  # plume


def stitches(d):
    # Stitches: big grey abomination, stitches, hook and chain, gaping belly.
    SK = (170, 180, 170, 255); DK = (120, 134, 124, 255); ST = (60, 40, 30, 255)
    d.polygon(s((30, 84), (48, 84), (46, 108), (26, 108)), fill=DK, outline=O, width=S * 2)
    d.polygon(s((70, 84), (88, 84), (94, 108), (72, 108)), fill=DK, outline=O, width=S * 2)
    d.ellipse(box(14, 30, 104, 98), fill=SK, outline=O, width=S * 2)                      # bulk
    d.ellipse(box(40, 58, 76, 88), fill=(150, 60, 70, 255), outline=O, width=S)            # open belly
    for x in range(44, 74, 6):
        d.line(s((x, 58), (x + 2, 64)), fill=ST, width=S)
    for a, b in (((24, 44), (40, 70)), ((80, 40), (92, 64)), ((60, 34), (64, 52))):
        d.line(s(a, b), fill=ST, width=S * 2)
        for k in range(4):
            x = a[0] + (b[0] - a[0]) * k / 3; y = a[1] + (b[1] - a[1]) * k / 3
            d.line(s((x - 3, y + 1), (x + 3, y - 1)), fill=ST, width=S)
    # hook arm + chain
    d.line(s((96, 54), (112, 46)), fill=SK, width=S * 10)
    d.arc(box(108, 30, 126, 50), 90, 330, fill=MET, width=S * 3)
    for k in range(4):
        d.ellipse(box(92 - k * 8, 80 + k * 3, 100 - k * 8, 86 + k * 3), outline=(110, 110, 116, 255), width=S * 2)
    # small head sunk in the shoulders
    d.ellipse(box(58, 16, 84, 40), fill=SK, outline=O, width=S * 2)
    eye(d, 76, 26, r=2, iris=(240, 220, 60, 255))
    d.line(s((70, 34), (82, 33)), fill=ST, width=S * 2)


def bellygrub(d):
    # Bellygrub: huge pink-brown pig charging, tusks, round belly.
    SK = (200, 140, 120, 255); DK = (150, 96, 80, 255); PINK = (230, 160, 160, 255)
    for x in (24, 66):
        d.polygon(s((x, 82), (x + 10, 82), (x + 10, 104), (x, 104)), fill=DK, outline=O, width=S)
    d.ellipse(box(6, 38, 102, 98), fill=SK, outline=O, width=S * 2)
    d.chord(box(20, 64, 90, 98), 0, 180, fill=(220, 170, 150, 255))
    d.polygon(s((8, 58), (0, 50), (4, 66)), fill=DK, outline=O, width=S)
    for x in (34, 78):
        d.polygon(s((x, 84), (x + 12, 84), (x + 12, 106), (x, 106)), fill=SK, outline=O, width=S * 2)
        d.rectangle(box(x, 102, x + 12, 107), fill=(70, 50, 40, 255))
    d.polygon(s((84, 44), (104, 46), (120, 60), (120, 78), (96, 82), (84, 72)), fill=SK, outline=O, width=S * 2)
    d.ellipse(box(110, 60, 126, 78), fill=PINK, outline=O, width=S)
    d.ellipse(box(115, 65, 118, 69), fill=O); d.ellipse(box(119, 69, 122, 73), fill=O)
    d.polygon(s((104, 80), (98, 64), (104, 58), (106, 70), (112, 80)), fill=CL, outline=O, width=S)
    d.polygon(s((88, 46), (84, 32), (96, 42)), fill=DK, outline=O, width=S)
    eye(d, 102, 54, r=2)


def defias(d):
    # Defias thief: red mask and bandana, dark leather, bag of copper coins.
    RD = (180, 40, 36, 255); LE = (70, 54, 44, 255); BAG = (170, 130, 80, 255)
    run_legs(d, LE, LE, (50, 36, 28, 255), hip=84)
    d.rounded_rectangle(box(44, 50, 74, 88), radius=6 * S, fill=LE, outline=O, width=S * 2)
    d.line(s((46, 54), (72, 86)), fill=(40, 30, 24, 255), width=S * 3)
    # big bag of coins on the shoulder
    d.ellipse(box(14, 30, 50, 70), fill=BAG, outline=O, width=S * 2)
    d.polygon(s((28, 32), (36, 22), (40, 34)), fill=BAG, outline=O, width=S)
    for x, y in ((22, 44), (32, 52), (26, 58), (38, 42)):
        d.ellipse(box(x, y, x + 7, y + 7), fill=(200, 110, 50, 255), outline=O, width=S)  # copper
    d.line(s((48, 58), (38, 40)), fill=LE, width=S * 6)
    d.line(s((72, 58), (86, 66)), fill=LE, width=S * 6)
    d.polygon(s((86, 60), (104, 54), (100, 62)), fill=MET, outline=O, width=S)              # dagger
    d.ellipse(box(46, 18, 74, 46), fill=SKIN, outline=O, width=S * 2)
    d.polygon(s((46, 34), (76, 32), (74, 46), (60, 50), (48, 44)), fill=RD, outline=O, width=S)  # mask
    d.chord(box(44, 14, 76, 38), 180, 360, fill=RD, outline=O, width=S * 2)                   # bandana
    d.polygon(s((46, 24), (32, 22), (36, 30)), fill=RD, outline=O, width=S)
    eye(d, 66, 29)


def croco(d):
    # Wetlands crocolisk: long, low, green-brown, scaly back, jaws full of teeth.
    G = (96, 120, 70, 255); DK = (64, 84, 50, 255); BE = (200, 190, 140, 255)
    d.polygon(s((2, 70), (30, 62), (36, 80), (8, 80)), fill=G, outline=O, width=S * 2)       # tail
    for x in (30, 70):
        d.polygon(s((x, 80), (x + 10, 80), (x + 16, 98), (x - 2, 98)), fill=DK, outline=O, width=S * 2)
    d.ellipse(box(22, 58, 96, 92), fill=G, outline=O, width=S * 2)
    d.chord(box(30, 74, 92, 96), 0, 180, fill=BE)
    for x in range(30, 92, 8):
        d.polygon(s((x, 62), (x + 4, 54), (x + 8, 62)), fill=DK, outline=O, width=S)
    # long head, open jaws
    d.polygon(s((86, 62), (126, 62), (126, 68), (96, 70)), fill=G, outline=O, width=S * 2)
    d.polygon(s((86, 76), (124, 80), (122, 86), (90, 86)), fill=G, outline=O, width=S * 2)
    d.polygon(s((96, 70), (126, 68), (124, 80), (90, 76)), fill=(170, 50, 50, 255))
    for x in range(98, 124, 6):
        d.polygon(s((x, 68), (x + 3, 68), (x + 1, 72)), fill=CL)
        d.polygon(s((x, 80), (x + 3, 80), (x + 1, 76)), fill=CL)
    d.ellipse(box(94, 54, 104, 64), fill=G, outline=O, width=S)
    eye(d, 99, 59, r=2, iris=(240, 200, 40, 255))
    for x in (38, 78):
        d.polygon(s((x, 84), (x + 12, 84), (x + 18, 102), (x - 2, 102)), fill=G, outline=O, width=S * 2)


def yeti(d):
    # Alterac yeti: shaggy white fur, blue face, horns, huge arms.
    W = (236, 238, 240, 255); SH = (196, 204, 214, 255); BL = (90, 130, 180, 255)
    d.polygon(s((36, 84), (52, 84), (50, 106), (32, 106)), fill=SH, outline=O, width=S * 2)
    d.polygon(s((66, 84), (82, 84), (88, 106), (68, 106)), fill=W, outline=O, width=S * 2)
    d.polygon(s((24, 50), (40, 30), (80, 30), (96, 52), (90, 92), (30, 92)), fill=W, outline=O, width=S * 2)
    for x in range(30, 92, 8):
        d.polygon(s((x, 88), (x + 4, 96), (x + 8, 88)), fill=W, outline=O, width=S)
    d.line(s((30, 54), (14, 82)), fill=W, width=S * 14)
    d.line(s((90, 54), (106, 76)), fill=W, width=S * 14)
    d.ellipse(box(8, 78, 24, 92), fill=BL, outline=O, width=S); d.ellipse(box(100, 72, 116, 86), fill=BL, outline=O, width=S)
    d.ellipse(box(58, 26, 90, 54), fill=BL, outline=O, width=S * 2)                       # blue face
    d.chord(box(66, 38, 90, 54), 0, 180, fill=(60, 40, 60, 255))
    d.polygon(s((70, 44), (72, 50), (74, 44)), fill=CL); d.polygon(s((82, 44), (84, 50), (86, 44)), fill=CL)
    eye(d, 80, 34, r=2, iris=(230, 40, 30, 255))
    d.polygon(s((60, 28), (50, 10), (66, 24)), fill=(200, 190, 160, 255), outline=O, width=S)
    d.polygon(s((84, 26), (96, 10), (90, 30)), fill=(200, 190, 160, 255), outline=O, width=S)


def ogre(d):
    # Ogre (Alterac, Gordunni): tall, ochre skin, one eye, studded club, loincloth.
    SK = (196, 150, 104, 255); DK = (150, 108, 70, 255); LO = (110, 80, 54, 255)
    d.polygon(s((32, 82), (50, 82), (48, 106), (28, 106)), fill=DK, outline=O, width=S * 2)
    d.polygon(s((66, 82), (84, 82), (90, 106), (70, 106)), fill=SK, outline=O, width=S * 2)
    d.ellipse(box(22, 36, 96, 94), fill=SK, outline=O, width=S * 2)                       # big belly
    d.polygon(s((26, 78), (92, 78), (90, 92), (76, 88), (60, 94), (44, 88), (28, 92)), fill=LO, outline=O, width=S)
    d.line(s((90, 52), (104, 66)), fill=SK, width=S * 12)
    d.line(s((100, 76), (112, 22)), fill=(120, 80, 40, 255), width=S * 6)                  # club
    d.ellipse(box(102, 8, 124, 34), fill=(130, 90, 50, 255), outline=O, width=S * 2)
    for x, y in ((104, 14), (118, 20), (110, 30)):
        d.polygon(s((x, y), (x + 3, y - 4), (x + 6, y)), fill=MET)
    d.ellipse(box(98, 66, 110, 78), fill=SK, outline=O, width=S)
    # small head, one eye (cyclops), fangs, tuft of hair
    d.ellipse(box(44, 12, 80, 46), fill=SK, outline=O, width=S * 2)
    eye(d, 68, 26, r=4, iris=(40, 30, 20, 255), white=CL)
    d.chord(box(56, 32, 80, 46), 0, 180, fill=(110, 40, 40, 255))
    d.polygon(s((60, 36), (62, 30), (64, 36)), fill=CL); d.polygon(s((72, 36), (74, 30), (76, 36)), fill=CL)
    d.polygon(s((52, 14), (48, 4), (58, 10), (60, 2), (64, 12)), fill=(60, 40, 30, 255))


def troll(d):
    # Witherbark troll: blue-green skin, long tusks, hair crest, long ears.
    SK = (88, 140, 150, 255); LO = (140, 90, 50, 255); HAIR = (210, 70, 50, 255)
    run_legs(d, SK, SK, (90, 64, 40, 255), hip=82)
    d.rounded_rectangle(box(46, 46, 72, 86), radius=6 * S, fill=SK, outline=O, width=S * 2)
    d.polygon(s((44, 76), (74, 76), (72, 92), (60, 88), (46, 92)), fill=LO, outline=O, width=S)
    d.line(s((48, 52), (70, 76)), fill=(220, 210, 180, 255), width=S * 2)                   # bone necklace
    d.line(s((70, 54), (84, 46)), fill=SK, width=S * 5)
    d.line(s((86, 74), (92, 20)), fill=(120, 80, 40, 255), width=S * 2)                    # spear
    d.polygon(s((88, 22), (92, 6), (96, 22)), fill=MET, outline=O, width=S)
    d.ellipse(box(82, 40, 90, 48), fill=SK, outline=O, width=S)
    d.ellipse(box(50, 16, 78, 44), fill=SK, outline=O, width=S * 2)
    d.polygon(s((70, 28), (90, 34), (88, 40), (72, 40)), fill=SK, outline=O, width=S * 2)    # long nose
    d.polygon(s((74, 40), (86, 30), (80, 42)), fill=CL, outline=O, width=S)                  # tusk
    d.polygon(s((52, 26), (32, 18), (50, 32)), fill=SK, outline=O, width=S * 2)             # ear
    d.polygon(s((54, 18), (56, 2), (62, 14), (68, 0), (70, 16)), fill=HAIR, outline=O, width=S)
    eye(d, 70, 25, r=2, iris=(240, 200, 40, 255))


def gryphon(d):
    # Aerie Peak gryphon: white eagle head, yellow beak, tawny lion body, big wings.
    W = (240, 236, 226, 255); FUR = (196, 150, 90, 255); WG = (150, 104, 60, 255); BK = (236, 190, 50, 255)
    d.polygon(s((50, 54), (18, 10), (14, 28), (2, 30), (12, 46), (4, 56), (34, 64)), fill=WG, outline=O, width=S * 2)
    d.line(s((28, 66), (6, 80)), fill=FUR, width=S * 4)
    d.polygon(s((2, 76), (8, 72), (10, 84)), fill=(120, 80, 40, 255))
    d.ellipse(box(24, 50, 90, 82), fill=FUR, outline=O, width=S * 2)
    for x in (34, 74):
        d.polygon(s((x, 76), (x + 10, 76), (x + 8, 94), (x - 2, 94)), fill=FUR, outline=O, width=S * 2)
    d.polygon(s((74, 70), (98, 86), (94, 92), (72, 80)), fill=(220, 200, 120, 255), outline=O, width=S)  # talon
    d.polygon(s((60, 54), (60, 6), (72, 18), (84, 6), (86, 28), (100, 26), (80, 60)), fill=WG, outline=O, width=S * 2)
    d.line(s((66, 40), (84, 6)), fill=(110, 76, 44, 255), width=S)
    d.ellipse(box(78, 34, 104, 60), fill=W, outline=O, width=S * 2)
    d.polygon(s((100, 42), (118, 48), (102, 54)), fill=BK, outline=O, width=S * 2)
    d.polygon(s((80, 40), (72, 30), (84, 36)), fill=W, outline=O, width=S)
    eye(d, 94, 44, r=2)


def trogg(d):
    # Trogg: stocky, stony grey skin, big forehead, hunched back, bone club.
    SK = (150, 140, 130, 255); DK = (110, 100, 92, 255)
    d.polygon(s((40, 84), (54, 84), (52, 106), (36, 106)), fill=DK, outline=O, width=S * 2)
    d.polygon(s((62, 84), (76, 84), (84, 106), (66, 106)), fill=SK, outline=O, width=S * 2)
    d.polygon(s((30, 60), (50, 40), (80, 44), (86, 74), (78, 90), (36, 90)), fill=SK, outline=O, width=S * 2)
    for x, y in ((40, 56), (58, 50), (48, 72), (70, 64)):
        d.ellipse(box(x, y, x + 8, y + 6), fill=DK)
    d.line(s((80, 60), (94, 74)), fill=SK, width=S * 9)
    d.line(s((90, 82), (106, 46)), fill=CL, width=S * 4)                                    # bone
    d.ellipse(box(100, 38, 112, 50), fill=CL, outline=O, width=S)
    d.polygon(s((56, 46), (64, 26), (86, 26), (96, 40), (90, 56), (66, 58)), fill=SK, outline=O, width=S * 2)
    d.rectangle(box(70, 32, 94, 38), fill=DK)                                               # brow ridge
    eye(d, 86, 42, r=2, iris=(240, 180, 40, 255))
    d.line(s((80, 50), (92, 50)), fill=O, width=S * 2)
    d.polygon(s((84, 50), (86, 54), (88, 50)), fill=CL)


def infernal(d):
    # Legion infernal: molten green rock golem, green flames, broken chains.
    RK = (70, 76, 66, 255); FL = (110, 220, 60, 255); GL = (190, 250, 120, 255)
    d.polygon(s((34, 82), (50, 82), (48, 108), (28, 108)), fill=RK, outline=O, width=S * 2)
    d.polygon(s((68, 82), (84, 82), (90, 108), (70, 108)), fill=RK, outline=O, width=S * 2)
    d.polygon(s((24, 48), (44, 32), (82, 32), (98, 50), (92, 88), (28, 88)), fill=RK, outline=O, width=S * 2)
    for a, b in (((40, 44), (54, 66)), ((54, 66), (48, 84)), ((72, 40), (66, 62)), ((66, 62), (82, 80))):
        d.line(s(a, b), fill=FL, width=S * 3)                                               # cracks
    d.line(s((30, 54), (14, 84)), fill=RK, width=S * 14)
    d.line(s((92, 54), (108, 80)), fill=RK, width=S * 14)
    d.rectangle(box(6, 80, 22, 94), fill=MET, outline=O, width=S)                           # chain cuff
    # low sunken head, green flames around
    d.polygon(s((50, 30), (46, 12), (56, 20), (60, 2), (66, 18), (74, 6), (76, 22), (86, 14), (80, 34)),
              fill=FL, outline=O, width=S)
    d.ellipse(box(52, 18, 82, 44), fill=RK, outline=O, width=S * 2)
    eye(d, 66, 30, r=3, iris=GL)
    eye(d, 76, 30, r=3, iris=GL)


def mandokir(d):
    # Mandokir: blue-green Gurubashi troll, big sword, riding Ohgan,
    # a dark red raptor with a black crest.
    RG = (150, 50, 40, 255); RD = (110, 34, 28, 255); SK = (88, 140, 150, 255); CR = (40, 30, 30, 255)
    # raptor
    d.polygon(s((2, 56), (36, 60), (40, 72), (8, 64)), fill=RG, outline=O, width=S * 2)
    d.polygon(s((40, 74), (50, 76), (46, 94), (54, 106), (40, 106), (36, 94)), fill=RD, outline=O, width=S * 2)
    d.polygon(s((30, 60), (50, 52), (80, 54), (92, 64), (84, 82), (54, 84), (34, 76)), fill=RG, outline=O, width=S * 2)
    d.polygon(s((78, 60), (90, 42), (100, 44), (94, 66)), fill=RG, outline=O, width=S * 2)
    d.polygon(s((88, 38), (112, 40), (126, 46), (124, 50), (106, 52), (120, 56), (100, 60), (90, 52)), fill=RG, outline=O, width=S * 2)
    d.polygon(s((86, 40), (82, 28), (94, 36), (96, 26), (102, 40)), fill=CR, outline=O, width=S)
    eye(d, 100, 45, r=2, iris=(250, 210, 50, 255))
    d.polygon(s((62, 74), (76, 76), (74, 92), (84, 104), (70, 106), (62, 90)), fill=RG, outline=O, width=S * 2)
    # saddle + troll
    d.rectangle(box(46, 50, 70, 58), fill=(90, 60, 34, 255), outline=O, width=S)
    d.rounded_rectangle(box(50, 22, 68, 54), radius=4 * S, fill=SK, outline=O, width=S * 2)
    d.rectangle(box(50, 30, 68, 40), fill=(170, 40, 40, 255))                               # red armor
    d.line(s((66, 30), (80, 22)), fill=SK, width=S * 4)
    d.polygon(s((78, 24), (108, 2), (112, 6), (82, 28)), fill=(230, 232, 240, 255), outline=O, width=S * 2)  # sword
    d.ellipse(box(52, 4, 72, 24), fill=SK, outline=O, width=S * 2)
    d.polygon(s((68, 14), (78, 8), (72, 18)), fill=CL, outline=O, width=S)
    d.polygon(s((54, 6), (50, -2), (60, 4)), fill=(200, 60, 40, 255), outline=O, width=S)
    eye(d, 66, 11, r=1, iris=(240, 200, 40, 255))


def ghoul(d):
    # Scourge ghoul: thin, grey-green skin, hunched, long claws, protruding ribs.
    SK = (150, 168, 140, 255); DK = (100, 118, 96, 255); RD = (160, 50, 50, 255)
    d.polygon(s((44, 82), (52, 82), (46, 106), (38, 104)), fill=DK, outline=O, width=S * 2)
    d.polygon(s((60, 82), (68, 82), (78, 104), (70, 106)), fill=SK, outline=O, width=S * 2)
    d.polygon(s((36, 52), (70, 46), (78, 64), (70, 86), (40, 86)), fill=SK, outline=O, width=S * 2)
    for y in (58, 66, 74):
        d.line(s((44, y), (68, y - 2)), fill=DK, width=S * 2)
    d.rectangle(box(38, 80, 72, 88), fill=(90, 70, 60, 255))
    for a, b in (((70, 56), (94, 50)), ((66, 62), (92, 66))):
        d.line(s(a, b), fill=SK, width=S * 4)
        for dy in (-3, 0, 3):
            d.line(s(b, (b[0] + 8, b[1] + dy)), fill=CL, width=S)
    d.ellipse(box(60, 26, 86, 52), fill=SK, outline=O, width=S * 2)
    d.chord(box(68, 38, 88, 52), 0, 180, fill=RD)
    for x in (72, 77, 82):
        d.polygon(s((x, 45), (x + 2, 45), (x + 1, 49)), fill=CL)
    eye(d, 78, 34, r=2, iris=(240, 220, 60, 255))
    d.polygon(s((62, 32), (56, 22), (66, 28)), fill=SK, outline=O, width=S)


FIGURES = {"guard": guard, "stitches": stitches, "bellygrub": bellygrub, "defias": defias, "croco": croco,
           "yeti": yeti, "ogre": ogre, "troll": troll, "gryphon": gryphon, "trogg": trogg,
           "infernal": infernal, "mandokir": mandokir, "ghoul": ghoul}

if __name__ == "__main__":
    out_png = sys.argv[1] if len(sys.argv) > 1 else None
    for name, fn in FIGURES.items():
        img = cutout(fn)
        save_tga(img, os.path.join(MEDIA, f"{name}.tga"))
        if out_png:
            img.save(os.path.join(out_png, f"{name}.png"))
        print(f"written: {name}.tga")
