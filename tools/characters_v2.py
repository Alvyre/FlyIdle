#!/usr/bin/env python3
# FlyIdle: figurines redrawn after the game models (Wowhead, 3D view).
# Original cut-paper drawing: keeps the silhouette, colors and recognizable
# details, without extracting anything from the client.
#   python3 characters_v2.py       -> rewrites Media/<name>.tga for each figurine below
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sprites_lib import cutout, save_tga, s, box, OUTL, S

MEDIA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Media")
O = OUTL
SKIN = (236, 188, 150, 255)


def eye(d, x, y, r=2, iris=(20, 15, 10, 255), white=None):
    if white:
        d.ellipse(box(x - r - 1, y - r - 1, x + r + 1, y + r + 1), fill=white, outline=O, width=S)
    d.ellipse(box(x - r, y - r, x + r, y + r), fill=iris)


def hunter(d):
    # Hemet Nesingwary: dwarf, grey-white beard and hair, white shirt,
    # dark green vest, brown trousers, belt, hunting rifle.
    SH = (238, 236, 228, 255); VE = (40, 62, 42, 255); PA = (118, 82, 50, 255); BO = (62, 42, 26, 255)
    HAIR = (215, 215, 210, 255)
    # short legs mid-stride
    d.polygon(s((46, 86), (58, 86), (54, 106), (42, 106)), fill=PA, outline=O, width=S * 2)
    d.polygon(s((62, 86), (74, 86), (80, 104), (68, 106)), fill=PA, outline=O, width=S * 2)
    d.rounded_rectangle(box(34, 102, 56, 112), radius=3 * S, fill=BO, outline=O, width=S)
    d.rounded_rectangle(box(66, 101, 88, 111), radius=3 * S, fill=BO, outline=O, width=S)
    # wide dwarf torso: white shirt + open green vest
    d.rounded_rectangle(box(36, 50, 84, 90), radius=8 * S, fill=SH, outline=O, width=S * 2)
    d.polygon(s((38, 54), (54, 54), (56, 88), (38, 88)), fill=VE)
    d.polygon(s((66, 54), (82, 54), (82, 88), (64, 88)), fill=VE)
    d.rectangle(box(37, 80, 83, 86), fill=(70, 45, 25, 255))
    d.rectangle(box(56, 79, 64, 87), fill=(205, 170, 80, 255), outline=O, width=S)   # buckle
    # rifle: wooden stock, long barrel
    d.polygon(s((26, 80), (40, 70), (46, 76), (32, 86)), fill=(120, 78, 40, 255), outline=O, width=S)
    d.line(s((40, 72), (110, 44)), fill=(70, 70, 78, 255), width=S * 3)
    d.line(s((40, 74), (80, 58)), fill=(120, 78, 40, 255), width=S * 4)
    # arm in white sleeve, hand on the barrel
    d.line(s((78, 58), (88, 66)), fill=SH, width=S * 9)
    d.ellipse(box(85, 60, 95, 70), fill=SKIN, outline=O, width=S)
    # head: grey hair swept back, big nose, long wide beard
    d.ellipse(box(44, 18, 80, 52), fill=SKIN, outline=O, width=S * 2)
    d.chord(box(42, 14, 78, 44), 150, 330, fill=HAIR, outline=O, width=S)
    d.polygon(s((44, 36), (82, 34), (84, 52), (74, 70), (62, 74), (48, 66), (42, 50)), fill=HAIR, outline=O, width=S * 2)
    for x in (52, 60, 68, 76):
        d.line(s((x, 50), (x - 2, 66)), fill=(180, 180, 175, 255), width=S)
    d.polygon(s((60, 40), (82, 38), (80, 44), (60, 45)), fill=(200, 200, 196, 255))   # moustache
    d.ellipse(box(76, 30, 86, 40), fill=(225, 160, 125, 255), outline=O, width=S)      # nose
    eye(d, 70, 30)
    d.line(s((65, 25), (75, 24)), fill=(150, 150, 146, 255), width=S * 2)               # eyebrow


def raptor(d):
    # Stranglethorn raptor: green, light belly, dark stripes on the back,
    # red-orange feather crest, long narrow head, powerful clawed legs.
    G = (98, 152, 66, 255); DG = (52, 96, 40, 255); BE = (205, 200, 140, 255); RD = (210, 80, 40, 255)
    CL = (240, 232, 210, 255)
    # stiff horizontal tail
    d.polygon(s((2, 48), (40, 52), (46, 66), (8, 56)), fill=G, outline=O, width=S * 2)
    for x in (12, 22, 32):
        d.polygon(s((x, 50), (x + 5, 51), (x + 3, 57)), fill=DG)
    # back leg (far side)
    d.polygon(s((44, 70), (54, 72), (50, 92), (58, 104), (44, 104), (40, 92)), fill=DG, outline=O, width=S * 2)
    # body leaning forward
    d.polygon(s((34, 54), (52, 44), (78, 46), (90, 56), (82, 74), (56, 78), (38, 70)), fill=G, outline=O, width=S * 2)
    d.polygon(s((44, 70), (60, 66), (82, 62), (80, 72), (56, 77)), fill=BE)
    for x in (48, 58, 68, 78):
        d.polygon(s((x, 46), (x + 6, 46), (x + 1, 60)), fill=DG)
    # neck and long head, jaws half open
    d.polygon(s((76, 50), (88, 32), (98, 34), (92, 58)), fill=G, outline=O, width=S * 2)
    d.polygon(s((86, 26), (110, 28), (126, 34), (124, 38), (106, 40), (122, 44), (120, 48), (100, 48), (88, 42)),
              fill=G, outline=O, width=S * 2)
    d.polygon(s((104, 40), (122, 44), (120, 47), (100, 46)), fill=(170, 40, 40, 255))
    for x in (106, 111, 116):
        d.polygon(s((x, 39), (x + 2, 39), (x + 1, 42)), fill=CL)
    d.ellipse(box(96, 29, 102, 35), fill=(250, 210, 50, 255), outline=O, width=S)
    d.ellipse(box(98, 30, 101, 34), fill=(20, 20, 20, 255))
    # red feather crest running down the nape
    d.polygon(s((84, 28), (78, 18), (90, 24), (88, 12), (96, 24), (98, 16), (100, 28)), fill=RD, outline=O, width=S)
    d.polygon(s((80, 34), (70, 30), (78, 40), (68, 40), (78, 46)), fill=RD, outline=O, width=S)
    # small clawed arm
    d.line(s((84, 60), (96, 66), (98, 72)), fill=DG, width=S * 4)
    # front leg (near side), thick thigh
    d.polygon(s((62, 64), (78, 66), (76, 84), (86, 102), (74, 104), (64, 86)), fill=G, outline=O, width=S * 2)
    d.polygon(s((72, 100), (90, 100), (92, 106), (70, 106)), fill=(70, 50, 30, 255))
    d.polygon(s((86, 98), (94, 94), (92, 102)), fill=CL, outline=O, width=S)          # sickle claw
    d.polygon(s((40, 100), (58, 100), (60, 106), (38, 106)), fill=(70, 50, 30, 255))


def hogger(d):
    # Fatfang: massive gnoll, spotted hyena fur, grey striped mane,
    # dark studded leather armor, big spiked golden pauldron.
    FUR = (184, 140, 88, 255); SPOT = (110, 76, 44, 255); MANE = (150, 150, 145, 255)
    LE = (66, 52, 44, 255); MET = (178, 180, 186, 255); GO = (210, 168, 60, 255)
    # bowed hyena legs
    d.polygon(s((40, 84), (54, 84), (50, 96), (56, 106), (38, 106), (38, 96)), fill=FUR, outline=O, width=S * 2)
    d.polygon(s((62, 84), (76, 84), (80, 96), (86, 106), (68, 106), (64, 96)), fill=FUR, outline=O, width=S * 2)
    for x, y in ((42, 92), (70, 92)):
        d.ellipse(box(x, y, x + 5, y + 4), fill=SPOT)
    # hunched torso in studded leather armor
    d.polygon(s((30, 54), (46, 40), (78, 42), (90, 58), (86, 88), (34, 88)), fill=LE, outline=O, width=S * 2)
    for x in range(40, 84, 8):
        for y in (60, 72):
            d.ellipse(box(x, y, x + 3, y + 3), fill=MET)
    d.rectangle(box(34, 80, 86, 86), fill=(46, 34, 28, 255))
    # grey striped mane on the back and nape
    d.polygon(s((24, 60), (32, 32), (48, 22), (58, 28), (52, 46), (36, 58)), fill=MANE, outline=O, width=S * 2)
    for a, b in (((30, 50), (40, 40)), ((34, 40), (44, 30)), ((40, 50), (48, 38))):
        d.line(s(a, b), fill=(90, 90, 88, 255), width=S * 2)
    # spiked golden pauldron
    d.chord(box(62, 36, 94, 64), 180, 360, fill=GO, outline=O, width=S * 2)
    for x in (66, 76, 86):
        d.polygon(s((x, 50), (x + 3, 38), (x + 6, 50)), fill=MET, outline=O, width=S)
    # arm and mace
    d.line(s((86, 60), (96, 76)), fill=FUR, width=S * 9)
    d.line(s((96, 84), (110, 44)), fill=(100, 70, 40, 255), width=S * 4)
    d.ellipse(box(100, 30, 120, 50), fill=MET, outline=O, width=S * 2)
    d.ellipse(box(92, 72, 102, 82), fill=FUR, outline=O, width=S)
    # hyena head: long black snout, round ears, spotted
    d.polygon(s((50, 30), (60, 16), (80, 16), (98, 26), (110, 34), (108, 42), (84, 44), (60, 42)), fill=FUR, outline=O, width=S * 2)
    d.polygon(s((96, 26), (110, 34), (108, 42), (96, 40)), fill=(40, 32, 28, 255))
    d.line(s((86, 40), (108, 40)), fill=O, width=S * 2)
    d.polygon(s((92, 40), (94, 45), (96, 40)), fill=(240, 232, 210, 255))
    d.ellipse(box(56, 6, 68, 20), fill=FUR, outline=O, width=S * 2)
    d.ellipse(box(59, 9, 65, 17), fill=(120, 70, 60, 255))
    for x, y in ((64, 24), (72, 30), (60, 34)):
        d.ellipse(box(x, y, x + 5, y + 4), fill=SPOT)
    eye(d, 82, 26, r=2, iris=(200, 30, 20, 255))


def kobold(d):
    # Kobold: rat head, long pink snout, whiskers, white tuft,
    # tan miner's helmet with a candle, rags, long pink tail.
    FUR = (150, 112, 80, 255); PINK = (226, 156, 150, 255); RAG = (186, 112, 58, 255)
    HAT = (196, 160, 100, 255); WAX = (226, 232, 190, 255)
    d.line(s((40, 86), (22, 90), (10, 80), (8, 70)), fill=PINK, width=S * 3)          # tail
    d.polygon(s((46, 86), (56, 86), (54, 104), (44, 104)), fill=FUR, outline=O, width=S * 2)
    d.polygon(s((62, 86), (72, 86), (78, 102), (68, 104)), fill=FUR, outline=O, width=S * 2)
    d.ellipse(box(38, 100, 56, 108), fill=PINK, outline=O, width=S)
    d.ellipse(box(66, 99, 84, 107), fill=PINK, outline=O, width=S)
    # ragged body with torn hem
    d.polygon(s((40, 60), (76, 58), (80, 88), (74, 84), (68, 90), (60, 84), (52, 90), (46, 84), (38, 88)),
              fill=RAG, outline=O, width=S * 2)
    d.line(s((44, 70), (76, 68)), fill=(120, 74, 40, 255), width=S * 2)
    # arm reaching forward (running off)
    d.line(s((74, 66), (90, 64)), fill=FUR, width=S * 6)
    d.ellipse(box(88, 60, 96, 68), fill=PINK, outline=O, width=S)
    # rat head
    d.ellipse(box(40, 30, 72, 62), fill=FUR, outline=O, width=S * 2)
    d.polygon(s((64, 38), (98, 48), (100, 54), (66, 58)), fill=FUR, outline=O, width=S * 2)   # long snout
    d.ellipse(box(94, 46, 104, 56), fill=PINK, outline=O, width=S)                           # pink nose
    for dy in (-3, 0, 3):
        d.line(s((96, 52), (112, 50 + dy * 2)), fill=(240, 240, 235, 255), width=S)          # whiskers
    d.polygon(s((76, 56), (90, 54), (80, 60)), fill=(250, 245, 230, 255))                    # incisors
    d.ellipse(box(38, 28, 52, 42), fill=PINK, outline=O, width=S * 2)                        # ear
    eye(d, 66, 42, r=2, iris=(240, 60, 40, 255))
    d.polygon(s((44, 40), (38, 50), (46, 48), (42, 58), (52, 50)), fill=(240, 238, 230, 255))  # white tuft
    # miner's helmet with candle
    d.chord(box(38, 18, 74, 46), 180, 360, fill=HAT, outline=O, width=S * 2)
    d.rectangle(box(36, 30, 76, 34), fill=(160, 124, 70, 255), outline=O, width=S)
    d.rectangle(box(52, 6, 60, 22), fill=WAX, outline=O, width=S)
    d.polygon(s((56, -2), (60, 4), (56, 8), (52, 4)), fill=(255, 200, 60, 255))
    d.ellipse(box(54, 1, 58, 6), fill=(255, 250, 200, 255))


def murloc(d):
    # Old murloc (Romain's favorite) with legs closer together:
    # blue-green body, red crest, open mouth, stolen fish.
    G = (80, 150, 140, 255); DG = (50, 110, 105, 255); FT = (40, 90, 85, 255)
    d.polygon(s((50, 86), (58, 86), (50, 104), (42, 102)), fill=DG, outline=O, width=S * 2)
    d.polygon(s((62, 86), (70, 86), (78, 102), (70, 104)), fill=G, outline=O, width=S * 2)
    d.rounded_rectangle(box(34, 100, 52, 109), radius=3 * S, fill=FT)
    d.rounded_rectangle(box(66, 100, 84, 109), radius=3 * S, fill=FT)
    d.ellipse(box(38, 40, 82, 94), fill=G, outline=O, width=S * 2)
    d.ellipse(box(48, 58, 74, 88), fill=(200, 220, 170, 255))                    # belly
    d.polygon(s((46, 40), (40, 18), (54, 34), (58, 14), (64, 34), (70, 18), (72, 40)),
              fill=(200, 80, 60, 255), outline=O, width=S)                       # fin
    d.ellipse(box(64, 46, 74, 56), fill=(255, 255, 220, 255)); d.ellipse(box(68, 48, 72, 53), fill=(0, 0, 0, 255))
    d.polygon(s((70, 62), (90, 58), (88, 70), (72, 70)), fill=(120, 30, 40, 255), outline=O, width=S)  # mouth
    for x in (74, 80, 85):
        d.polygon(s((x, 60), (x + 2, 60), (x + 1, 64)), fill=(255, 255, 240, 255))
    d.line(s((42, 60), (26, 48)), fill=G, width=S * 7)
    d.line(s((78, 70), (96, 62)), fill=G, width=S * 7)
    d.polygon(s((94, 56), (112, 52), (118, 60), (112, 66), (96, 64)), fill=(170, 190, 210, 255), outline=O, width=S * 2)
    d.polygon(s((118, 60), (126, 54), (126, 66)), fill=(170, 190, 210, 255), outline=O, width=S)


def natpagle(d):
    # Nat Pagle: human, white shirt, green overalls with straps,
    # brown boots, fisherman's hat, fishing rod.
    SH = (238, 236, 228, 255); OV = (70, 118, 64, 255); BO = (110, 72, 40, 255)
    d.polygon(s((50, 78), (60, 78), (56, 104), (46, 104)), fill=OV, outline=O, width=S * 2)
    d.polygon(s((62, 78), (72, 78), (78, 102), (68, 104)), fill=OV, outline=O, width=S * 2)
    d.rounded_rectangle(box(40, 98, 58, 110), radius=3 * S, fill=BO, outline=O, width=S)
    d.rounded_rectangle(box(66, 97, 84, 109), radius=3 * S, fill=BO, outline=O, width=S)
    # white shirt + overalls (bib and straps)
    d.rounded_rectangle(box(46, 42, 76, 84), radius=6 * S, fill=SH, outline=O, width=S * 2)
    d.rectangle(box(50, 58, 72, 84), fill=OV, outline=O, width=S)
    d.line(s((52, 44), (52, 60)), fill=OV, width=S * 3)
    d.line(s((70, 44), (70, 60)), fill=OV, width=S * 3)
    d.ellipse(box(50, 58, 54, 62), fill=(220, 200, 120, 255)); d.ellipse(box(68, 58, 72, 62), fill=(220, 200, 120, 255))
    # fishing rod and line
    d.line(s((60, 76), (118, 14)), fill=(130, 90, 50, 255), width=S * 2)
    d.line(s((118, 14), (120, 50)), fill=(230, 230, 230, 255), width=S)
    d.ellipse(box(117, 48, 123, 54), fill=(220, 50, 40, 255), outline=O, width=S)
    d.line(s((72, 50), (82, 62)), fill=SH, width=S * 7)
    d.ellipse(box(78, 58, 86, 66), fill=SKIN, outline=O, width=S)
    # head: brown hair, stubble, soft hat
    d.ellipse(box(48, 16, 76, 44), fill=SKIN, outline=O, width=S * 2)
    d.chord(box(50, 30, 76, 46), 0, 180, fill=(170, 130, 100, 255))
    eye(d, 68, 28)
    d.polygon(s((76, 28), (81, 32), (76, 35)), fill=(225, 170, 135, 255))
    d.chord(box(46, 6, 78, 30), 180, 360, fill=(150, 120, 70, 255), outline=O, width=S * 2)
    d.rounded_rectangle(box(40, 17, 84, 22), radius=2 * S, fill=(130, 100, 56, 255), outline=O, width=S)


FIGURES = {"hunter": hunter, "raptor": raptor, "hogger": hogger, "kobold": kobold, "murloc": murloc, "natpagle": natpagle}


# ---- Lot 2 ----

def whelp(d, BK=(44, 36, 40, 255), BE=(222, 160, 80, 255), MEM=(200, 120, 50, 255)):
    # Rookery whelp (Blackrock Spire): black back and head, tawny-orange belly
    # and wing membranes, small horns, long thin tail. Other colors give other flights.
    CL = (240, 232, 210, 255)
    # far wing
    d.polygon(s((54, 50), (40, 14), (34, 30), (22, 22), (24, 42), (12, 42), (36, 60)), fill=MEM, outline=O, width=S * 2)
    d.line(s((54, 50), (40, 14)), fill=BK, width=S * 3)
    # tail
    d.line(s((40, 72), (22, 78), (8, 70)), fill=BK, width=S * 5)
    d.polygon(s((4, 66), (12, 64), (10, 74)), fill=BK, outline=O, width=S)
    # potbellied body
    d.ellipse(box(36, 52, 80, 88), fill=BK, outline=O, width=S * 2)
    d.ellipse(box(50, 60, 78, 88), fill=BE)
    for y in (66, 72, 78):
        d.line(s((54, y), (76, y)), fill=(180, 120, 60, 255), width=S)
    # folded clawed legs
    for x in (48, 66):
        d.polygon(s((x, 84), (x + 8, 84), (x + 8, 96), (x - 2, 96)), fill=BK, outline=O, width=S)
        for k in range(3):
            d.polygon(s((x - 2 + k * 4, 96), (x + 1 + k * 4, 96), (x + k * 4, 100)), fill=CL)
    # near wing, raised
    d.polygon(s((56, 58), (60, 12), (70, 24), (80, 14), (84, 32), (96, 30), (74, 64)), fill=BE, outline=O, width=S * 2)
    d.line(s((56, 58), (60, 12)), fill=BK, width=S * 3)
    d.line(s((62, 40), (80, 14)), fill=MEM, width=S)
    d.line(s((66, 50), (96, 30)), fill=MEM, width=S)
    # dragon head: square snout, open jaws, horns
    d.polygon(s((68, 40), (76, 28), (98, 30), (112, 38), (110, 46), (96, 48), (108, 52), (96, 56), (74, 54)),
              fill=BK, outline=O, width=S * 2)
    d.polygon(s((96, 48), (108, 52), (96, 54)), fill=(190, 50, 40, 255))
    d.polygon(s((76, 30), (70, 16), (84, 28)), fill=CL, outline=O, width=S)
    d.polygon(s((86, 30), (84, 18), (92, 30)), fill=CL, outline=O, width=S)
    eye(d, 92, 38, r=2, iris=(255, 170, 40, 255))

def boar(d):
    # Boar: dark coat, crest of bristling black hair along the whole back,
    # big curved white tusks, pink snout, small red eyes.
    FUR = (78, 72, 80, 255); DK = (36, 32, 38, 255); PINK = (214, 140, 140, 255); CL = (240, 234, 214, 255)
    for x in (34, 74):                                                   # far legs
        d.polygon(s((x, 78), (x + 8, 78), (x + 8, 102), (x, 102)), fill=DK, outline=O, width=S)
    d.polygon(s((12, 60), (6, 54), (8, 66)), fill=DK, outline=O, width=S)      # small tail
    d.ellipse(box(10, 46, 96, 90), fill=FUR, outline=O, width=S * 2)          # massive body
    # hair crest
    for i, x in enumerate(range(20, 96, 6)):
        top = 30 if 36 < x < 80 else 40
        d.polygon(s((x - 5, 54), (x + 5, 54), (x + 1, top - (i % 2) * 5)), fill=DK, outline=O, width=S)
    d.chord(box(14, 48, 92, 70), 180, 360, fill=FUR)
    for x in (26, 62):                                                   # near legs
        d.polygon(s((x, 80), (x + 10, 80), (x + 10, 104), (x, 104)), fill=FUR, outline=O, width=S * 2)
        d.rectangle(box(x, 100, x + 10, 106), fill=DK)
    # low head, snout and tusks
    d.polygon(s((80, 50), (104, 54), (120, 66), (120, 80), (100, 84), (82, 78)), fill=FUR, outline=O, width=S * 2)
    d.ellipse(box(112, 66, 124, 80), fill=PINK, outline=O, width=S)
    d.ellipse(box(117, 70, 119, 73), fill=DK); d.ellipse(box(117, 75, 119, 78), fill=DK)
    d.polygon(s((104, 82), (96, 66), (100, 52), (104, 58), (104, 68), (112, 80)), fill=CL, outline=O, width=S)
    d.polygon(s((94, 48), (88, 38), (100, 46)), fill=DK, outline=O, width=S)  # ear
    eye(d, 102, 62, r=2, iris=(210, 40, 30, 255))


def goblin(d):
    # Goblin: yellow-green skin, huge pointy ears, big hooked nose,
    # toothy grin, red vest, purple bracers and boots, stick of dynamite.
    SK = (150, 176, 60, 255); VE = (170, 50, 40, 255); MV = (150, 80, 110, 255); BR = (90, 60, 40, 255)
    d.polygon(s((50, 84), (58, 84), (52, 102), (44, 100)), fill=BR, outline=O, width=S * 2)
    d.polygon(s((64, 84), (72, 84), (80, 100), (72, 102)), fill=BR, outline=O, width=S * 2)
    d.rounded_rectangle(box(34, 98, 54, 108), radius=3 * S, fill=MV, outline=O, width=S)
    d.rounded_rectangle(box(70, 97, 90, 107), radius=3 * S, fill=MV, outline=O, width=S)
    # skinny torso, open red vest, belt
    d.rounded_rectangle(box(46, 56, 74, 88), radius=5 * S, fill=SK, outline=O, width=S * 2)
    d.polygon(s((46, 58), (56, 58), (56, 82), (46, 82)), fill=VE)
    d.polygon(s((64, 58), (74, 58), (74, 82), (64, 82)), fill=VE)
    d.rectangle(box(46, 80, 74, 85), fill=(50, 40, 34, 255))
    d.rectangle(box(57, 80, 63, 85), fill=(190, 190, 196, 255))
    # long arm, hand waving the dynamite
    d.line(s((48, 62), (34, 74)), fill=SK, width=S * 5)
    d.rectangle(box(30, 70, 38, 78), fill=MV)
    d.line(s((72, 62), (86, 50)), fill=SK, width=S * 5)
    d.rectangle(box(80, 50, 88, 58), fill=MV)
    d.rounded_rectangle(box(86, 32, 94, 50), radius=2 * S, fill=(200, 40, 40, 255), outline=O, width=S)
    d.line(s((90, 32), (94, 24)), fill=(60, 50, 40, 255), width=S)
    d.polygon(s((94, 18), (98, 24), (94, 28), (90, 24)), fill=(255, 200, 60, 255))
    # head: big ears, big nose, grin
    d.polygon(s((50, 34), (16, 20), (24, 30), (46, 44)), fill=SK, outline=O, width=S * 2)   # far ear
    d.ellipse(box(44, 22, 76, 58), fill=SK, outline=O, width=S * 2)
    d.polygon(s((70, 38), (86, 44), (84, 50), (70, 48)), fill=SK, outline=O, width=S * 2)    # hooked nose
    d.chord(box(56, 44, 78, 56), 0, 180, fill=(250, 248, 230, 255), outline=O, width=S)       # grin
    for x in (60, 65, 70):
        d.line(s((x, 50), (x, 55)), fill=O, width=S)
    eye(d, 68, 34, r=3, iris=(230, 190, 30, 255))
    d.polygon(s((52, 30), (36, 4), (44, 6), (60, 26)), fill=SK, outline=O, width=S * 2)       # raised ear


def forsaken(d):
    # Forsaken (Deathguard): dark purple hood and tabard, grey-green skin,
    # fleshless jaw, glowing yellow eyes, studded pauldrons, hunched silhouette.
    PU = (70, 52, 96, 255); DP = (40, 30, 56, 255); SK = (150, 170, 140, 255); MET = (170, 160, 120, 255)
    BO = (54, 46, 40, 255)
    # Hopping on one leg: the other is just a stump with the bone sticking out
    d.polygon(s((52, 82), (62, 82), (62, 104), (50, 104)), fill=DP, outline=O, width=S * 2)
    d.rounded_rectangle(box(46, 100, 68, 110), radius=3 * S, fill=BO, outline=O, width=S)
    # hunched torso, tabard
    d.polygon(s((42, 52), (72, 48), (76, 88), (44, 90)), fill=PU, outline=O, width=S * 2)
    d.polygon(s((52, 60), (66, 60), (66, 94), (52, 94)), fill=DP, outline=O, width=S)
    d.rectangle(box(44, 74, 76, 79), fill=(36, 28, 24, 255))
    # studded pauldron
    d.chord(box(58, 42, 84, 64), 180, 360, fill=(60, 60, 66, 255), outline=O, width=S * 2)
    for x in (64, 72, 80):
        d.ellipse(box(x - 2, 46, x + 1, 49), fill=MET)
    # fleshless arm reaching forward
    d.line(s((74, 58), (92, 60), (106, 56)), fill=PU, width=S * 6)
    d.line(s((104, 56), (114, 54)), fill=SK, width=S * 3)
    for dy in (-3, 0, 3):
        d.line(s((114, 54), (120, 54 + dy)), fill=SK, width=S)
    # head in the hood, jaw showing
    d.polygon(s((42, 44), (48, 16), (66, 10), (82, 22), (80, 46)), fill=DP, outline=O, width=S * 2)
    d.polygon(s((60, 22), (78, 24), (80, 40), (70, 48), (60, 44)), fill=SK, outline=O, width=S)
    d.rectangle(box(66, 40, 78, 46), fill=(230, 226, 200, 255), outline=O, width=S)          # bare teeth
    for x in (69, 72, 75):
        d.line(s((x, 40), (x, 46)), fill=O, width=S)
    eye(d, 72, 30, r=2, iris=(250, 230, 80, 255))
    # Stump of the lost leg, in front of the tabard: raw flesh and bone sticking out
    d.polygon(s((68, 80), (82, 82), (84, 94), (70, 96)), fill=DP, outline=O, width=S * 2)
    d.polygon(s((70, 94), (77, 99), (84, 93)), fill=(150, 50, 50, 255), outline=O, width=S)
    d.line(s((77, 97), (86, 106)), fill=(236, 230, 206, 255), width=S * 3)
    d.ellipse(box(83, 103, 91, 110), fill=(236, 230, 206, 255), outline=O, width=S)


FIGURES.update({"whelp": whelp, "boar": boar, "goblin": goblin, "forsaken": forsaken})


# ---- Lot 2b ----

def run_legs(d, c1, c2, boot1, boot2=None, hip=84):
    boot2 = boot2 or boot1
    d.polygon(s((48, hip), (58, hip), (52, 104), (42, 102)), fill=c1, outline=O, width=S * 2)
    d.polygon(s((62, hip), (72, hip), (80, 102), (70, 104)), fill=c2, outline=O, width=S * 2)
    d.rounded_rectangle(box(34, 100, 54, 109), radius=3 * S, fill=boot1, outline=O, width=S)
    d.rounded_rectangle(box(66, 99, 86, 108), radius=3 * S, fill=boot2, outline=O, width=S)


def tauren(d):
    # Tauren: brown fur, big light horns curving up,
    # nose ring, braids, patterned loincloth, hooves, massive shoulders.
    FUR = (128, 86, 52, 255); DK = (90, 58, 34, 255); HORN = (236, 226, 196, 255); CL = (70, 110, 150, 255)
    run_legs(d, DK, FUR, (50, 40, 34, 255), hip=86)
    d.polygon(s((30, 54), (48, 40), (82, 42), (92, 60), (84, 90), (38, 90)), fill=FUR, outline=O, width=S * 2)
    d.polygon(s((42, 80), (82, 80), (84, 94), (40, 94)), fill=CL, outline=O, width=S)          # loincloth
    for x in (48, 58, 68, 78):
        d.polygon(s((x, 84), (x + 4, 88), (x, 92), (x - 4, 88)), fill=(230, 200, 90, 255))
    d.line(s((86, 58), (100, 70)), fill=FUR, width=S * 10)
    d.ellipse(box(96, 64, 108, 76), fill=DK, outline=O, width=S)
    # low bovine head forward
    d.polygon(s((58, 30), (80, 24), (100, 34), (106, 48), (98, 56), (76, 54), (60, 46)), fill=FUR, outline=O, width=S * 2)
    d.ellipse(box(94, 40, 110, 56), fill=(70, 50, 44, 255), outline=O, width=S)               # muzzle
    d.ellipse(box(100, 50, 108, 60), outline=(220, 190, 80, 255), width=S * 2)                # ring
    d.polygon(s((62, 28), (46, 26), (36, 10), (48, 16), (66, 22)), fill=HORN, outline=O, width=S * 2)
    d.polygon(s((76, 24), (84, 10), (82, -2), (92, 8), (88, 26)), fill=HORN, outline=O, width=S * 2)
    d.polygon(s((60, 38), (50, 36), (54, 44)), fill=FUR, outline=O, width=S)                  # ear
    d.line(s((62, 46), (56, 66)), fill=(200, 170, 110, 255), width=S * 3)                     # braid
    eye(d, 86, 34, r=2)


def gnome(d):
    # Gnome: big head, bright pink pigtails, engineer goggles, orange jumpsuit,
    # small body, wrench raised.
    HAIR = (240, 90, 160, 255); SU = (214, 120, 50, 255); BR = (90, 66, 46, 255)
    d.polygon(s((50, 92), (58, 92), (54, 106), (46, 104)), fill=SU, outline=O, width=S * 2)
    d.polygon(s((62, 92), (70, 92), (76, 104), (68, 106)), fill=SU, outline=O, width=S * 2)
    d.rounded_rectangle(box(38, 102, 56, 110), radius=3 * S, fill=BR)
    d.rounded_rectangle(box(66, 102, 84, 110), radius=3 * S, fill=BR)
    d.rounded_rectangle(box(46, 68, 74, 96), radius=5 * S, fill=SU, outline=O, width=S * 2)
    d.rectangle(box(46, 84, 74, 88), fill=BR)
    d.rectangle(box(52, 72, 60, 78), fill=(190, 190, 196, 255), outline=O, width=S)           # tool pocket
    d.line(s((48, 74), (34, 64)), fill=SU, width=S * 5)
    d.line(s((72, 74), (88, 62)), fill=SU, width=S * 5)
    d.line(s((88, 62), (98, 40)), fill=(170, 172, 180, 255), width=S * 4)                     # wrench
    d.polygon(s((92, 36), (98, 30), (106, 36), (102, 40), (98, 36), (96, 42)), fill=(170, 172, 180, 255), outline=O, width=S)
    # pigtails
    d.polygon(s((44, 30), (24, 18), (20, 34), (40, 40)), fill=HAIR, outline=O, width=S * 2)
    d.polygon(s((74, 20), (84, 4), (94, 12), (78, 28)), fill=HAIR, outline=O, width=S * 2)
    d.ellipse(box(38, 18, 82, 66), fill=SKIN, outline=O, width=S * 2)
    d.chord(box(38, 16, 82, 50), 180, 360, fill=HAIR, outline=O, width=S)
    # round goggles on the forehead
    d.rectangle(box(44, 34, 82, 37), fill=(80, 60, 40, 255))
    for x in (64, 76):
        d.ellipse(box(x - 6, 29, x + 6, 41), fill=(150, 210, 230, 255), outline=(150, 120, 60, 255), width=S * 2)
    eye(d, 72, 48, r=2)
    d.ellipse(box(76, 48, 86, 56), fill=(225, 160, 125, 255), outline=O, width=S)              # big nose
    d.chord(box(64, 52, 78, 62), 0, 180, fill=(150, 50, 50, 255))


def orc_head(d, cx, cy, SK, hair=None):
    d.ellipse(box(cx - 14, cy - 14, cx + 14, cy + 14), fill=SK, outline=O, width=S * 2)
    d.rectangle(box(cx - 6, cy - 9, cx + 14, cy - 6), fill=(50, 60, 30, 255))                 # thick brow
    eye(d, cx + 6, cy - 3, r=2, iris=(200, 40, 30, 255))
    d.chord(box(cx - 2, cy + 2, cx + 18, cy + 18), 180, 360, fill=SK, outline=O, width=S)      # jaw
    d.polygon(s((cx + 6, cy + 9), (cx + 8, cy + 1), (cx + 10, cy + 9)), fill=(245, 240, 220, 255), outline=O, width=S)
    d.polygon(s((cx + 13, cy + 9), (cx + 15, cy + 2), (cx + 17, cy + 9)), fill=(245, 240, 220, 255), outline=O, width=S)
    d.polygon(s((cx - 12, cy - 4), (cx - 20, cy - 10), (cx - 14, cy + 2)), fill=SK, outline=O, width=S)  # ear
    if hair:
        d.polygon(s((cx - 8, cy - 14), (cx - 14, cy - 22), (cx - 2, cy - 15), (cx - 26, cy - 2)), fill=hair, outline=O, width=S)


def peon(d):
    # Peon: hunched green orc, brown loincloth and straps, carries a bundle of logs on the back.
    SK = (104, 140, 64, 255); LO = (130, 92, 56, 255); WD = (150, 104, 60, 255)
    run_legs(d, SK, SK, (90, 64, 40, 255), hip=82)
    # bundle of logs
    for y in (40, 50, 60):
        d.rounded_rectangle(box(14, y, 52, y + 10), radius=4 * S, fill=WD, outline=O, width=S * 2)
        d.ellipse(box(10, y, 20, y + 10), fill=(214, 176, 120, 255), outline=O, width=S)
    d.line(s((30, 38), (30, 72)), fill=(70, 50, 30, 255), width=S * 2)
    d.polygon(s((40, 52), (72, 48), (78, 84), (42, 86)), fill=SK, outline=O, width=S * 2)    # hunched torso
    d.line(s((44, 54), (72, 82)), fill=(80, 56, 34, 255), width=S * 3)                         # strap
    d.polygon(s((42, 78), (78, 78), (76, 92), (64, 88), (54, 94), (44, 88)), fill=LO, outline=O, width=S)
    d.line(s((72, 58), (86, 68)), fill=SK, width=S * 7)
    d.ellipse(box(82, 64, 92, 74), fill=SK, outline=O, width=S)
    orc_head(d, 72, 42, SK)


def grunt(d):
    # Grunt: armored orc, big spiked metal pauldrons, red Horde
    # tabard, black hair crest, double-bladed axe.
    SK = (104, 140, 64, 255); MET = (150, 150, 156, 255); RD = (160, 36, 30, 255); LE = (90, 64, 40, 255)
    run_legs(d, LE, LE, (60, 44, 30, 255), hip=84)
    d.rounded_rectangle(box(38, 48, 80, 90), radius=6 * S, fill=SK, outline=O, width=S * 2)
    d.polygon(s((50, 56), (70, 56), (72, 96), (60, 92), (48, 96)), fill=RD, outline=O, width=S)
    d.rectangle(box(38, 76, 80, 82), fill=LE)
    # raised axe
    d.line(s((76, 84), (100, 22)), fill=(110, 76, 40, 255), width=S * 3)
    d.polygon(s((96, 20), (110, 10), (116, 26), (110, 40), (98, 32)), fill=MET, outline=O, width=S * 2)
    d.polygon(s((96, 22), (86, 14), (88, 30)), fill=MET, outline=O, width=S)
    d.line(s((76, 60), (88, 52)), fill=SK, width=S * 8)
    d.ellipse(box(84, 46, 94, 56), fill=SK, outline=O, width=S)
    # spiked pauldron
    d.chord(box(32, 40, 62, 66), 180, 360, fill=MET, outline=O, width=S * 2)
    for x in (36, 46, 56):
        d.polygon(s((x, 52), (x + 3, 38), (x + 6, 52)), fill=MET, outline=O, width=S)
    orc_head(d, 64, 32, SK, hair=(30, 26, 24, 255))


def dwarf(d):
    # Dwarf: long braided red beard, horned helmet, blue tunic,
    # belt with a big buckle, beer mug.
    BL = (60, 90, 160, 255); RB = (200, 90, 40, 255); MET = (170, 170, 176, 255); BR = (100, 70, 44, 255)
    run_legs(d, BR, BR, (60, 42, 28, 255), hip=86)
    d.rounded_rectangle(box(36, 50, 84, 92), radius=8 * S, fill=BL, outline=O, width=S * 2)
    d.rectangle(box(36, 80, 84, 86), fill=(70, 46, 28, 255))
    d.rectangle(box(56, 79, 64, 87), fill=(214, 176, 70, 255), outline=O, width=S)
    d.line(s((80, 60), (92, 66)), fill=BL, width=S * 9)
    d.rounded_rectangle(box(90, 54, 106, 74), radius=2 * S, fill=(200, 160, 90, 255), outline=O, width=S * 2)
    d.ellipse(box(88, 48, 108, 58), fill=(250, 248, 236, 255), outline=O, width=S)            # foam
    d.arc(box(102, 58, 112, 70), 270, 90, fill=O, width=S * 2)
    d.ellipse(box(44, 20, 80, 54), fill=SKIN, outline=O, width=S * 2)
    d.polygon(s((44, 38), (82, 36), (84, 56), (74, 74), (62, 78), (48, 68), (42, 52)), fill=RB, outline=O, width=S * 2)
    d.line(s((56, 70), (54, 84)), fill=RB, width=S * 4); d.line(s((68, 72), (70, 86)), fill=RB, width=S * 4)
    d.ellipse(box(52, 82, 58, 88), fill=(214, 176, 70, 255)); d.ellipse(box(67, 84, 73, 90), fill=(214, 176, 70, 255))
    d.ellipse(box(76, 30, 86, 40), fill=(225, 160, 125, 255), outline=O, width=S)
    eye(d, 70, 30)
    d.chord(box(42, 12, 80, 40), 180, 360, fill=MET, outline=O, width=S * 2)
    d.rectangle(box(40, 25, 82, 29), fill=(130, 130, 136, 255), outline=O, width=S)
    d.polygon(s((44, 22), (30, 16), (26, 2), (36, 10), (46, 16)), fill=(236, 226, 196, 255), outline=O, width=S * 2)
    d.polygon(s((76, 20), (88, 12), (92, 0), (94, 14), (80, 24)), fill=(236, 226, 196, 255), outline=O, width=S * 2)


def bear(d):
    # Bear: brown, big shoulder hump, wide head with a light muzzle, claws.
    FUR = (110, 74, 44, 255); DK = (76, 50, 30, 255); MU = (186, 150, 110, 255); CL = (240, 232, 210, 255)
    for x in (24, 70):
        d.polygon(s((x, 74), (x + 14, 74), (x + 14, 104), (x, 104)), fill=DK, outline=O, width=S * 2)
    d.polygon(s((10, 70), (18, 50), (48, 34), (70, 40), (90, 54), (92, 84), (16, 88)), fill=FUR, outline=O, width=S * 2)
    d.polygon(s((40, 36), (52, 32), (64, 38), (50, 44)), fill=DK)                              # hump
    for x in (32, 82):
        d.polygon(s((x, 76), (x + 16, 76), (x + 16, 106), (x, 106)), fill=FUR, outline=O, width=S * 2)
        for k in range(3):
            d.polygon(s((x + 2 + k * 5, 104), (x + 5 + k * 5, 104), (x + 4 + k * 5, 109)), fill=CL)
    d.polygon(s((84, 44), (106, 46), (122, 60), (120, 72), (100, 76), (86, 66)), fill=FUR, outline=O, width=S * 2)
    d.polygon(s((106, 58), (122, 60), (120, 72), (106, 70)), fill=MU)
    d.ellipse(box(116, 58, 124, 64), fill=(30, 22, 18, 255))
    d.ellipse(box(86, 36, 98, 48), fill=FUR, outline=O, width=S * 2)
    d.ellipse(box(89, 39, 95, 45), fill=DK)
    eye(d, 104, 54, r=2)
    d.line(s((108, 72), (120, 70)), fill=O, width=S * 2)


def wolf(d):
    # Timber wolf: grey, darker back, fur ruff, long snout,
    # upright ears, bushy tail, galloping.
    G = (150, 150, 152, 255); DK = (96, 96, 100, 255); LT = (210, 208, 200, 255)
    d.polygon(s((20, 56), (2, 48), (0, 58), (14, 66), (26, 64)), fill=DK, outline=O, width=S * 2)       # tail
    d.polygon(s((30, 70), (20, 92), (12, 102), (20, 104), (34, 84)), fill=DK, outline=O, width=S * 2)  # far back leg
    d.polygon(s((74, 70), (92, 90), (104, 96), (100, 102), (84, 96), (68, 80)), fill=DK, outline=O, width=S * 2)
    d.polygon(s((20, 62), (34, 50), (70, 48), (88, 54), (86, 72), (60, 76), (28, 76)), fill=G, outline=O, width=S * 2)
    d.polygon(s((30, 52), (70, 46), (86, 54), (60, 56)), fill=DK)
    d.polygon(s((40, 72), (62, 74), (80, 70), (60, 78)), fill=LT)
    d.polygon(s((32, 72), (46, 74), (36, 96), (26, 104), (22, 100), (30, 90)), fill=G, outline=O, width=S * 2)
    d.polygon(s((68, 70), (80, 66), (96, 82), (112, 90), (110, 96), (90, 92)), fill=G, outline=O, width=S * 2)
    # head
    d.polygon(s((76, 44), (88, 34), (102, 38), (124, 46), (122, 52), (104, 56), (86, 60)), fill=G, outline=O, width=S * 2)
    d.polygon(s((70, 46), (82, 40), (84, 62), (74, 66)), fill=LT, outline=O, width=S)           # ruff
    d.polygon(s((86, 36), (88, 20), (96, 34)), fill=G, outline=O, width=S * 2)
    d.ellipse(box(120, 44, 126, 50), fill=(30, 24, 22, 255))
    d.line(s((106, 54), (122, 52)), fill=O, width=S)
    eye(d, 98, 42, r=2, iris=(240, 200, 40, 255))


def leeroy(d):
    # Leeroy: paladin in silver plate with gold trim, big round pauldrons,
    # blue tabard, raised sword, mouth wide open shouting.
    MET = (190, 194, 204, 255); GO = (214, 176, 60, 255); BL = (40, 70, 150, 255)
    run_legs(d, MET, MET, (120, 124, 134, 255), hip=84)
    d.rounded_rectangle(box(42, 48, 78, 90), radius=6 * S, fill=MET, outline=O, width=S * 2)
    d.polygon(s((52, 56), (68, 56), (70, 96), (60, 92), (50, 96)), fill=BL, outline=O, width=S)
    d.polygon(s((60, 66), (64, 72), (60, 78), (56, 72)), fill=GO)
    d.rectangle(box(42, 78, 78, 83), fill=GO)
    # raised sword
    d.line(s((74, 58), (86, 48)), fill=MET, width=S * 8)
    d.polygon(s((86, 46), (112, 6), (116, 10), (90, 50)), fill=(230, 232, 240, 255), outline=O, width=S * 2)
    d.line(s((82, 42), (94, 52)), fill=GO, width=S * 3)
    # round golden pauldrons
    for x0 in (34, 64):
        d.ellipse(box(x0, 40, x0 + 22, 60), fill=MET, outline=O, width=S * 2)
        d.arc(box(x0 + 2, 42, x0 + 20, 58), 180, 360, fill=GO, width=S * 2)
    # head: brown hair, mouth wide open
    d.ellipse(box(48, 14, 76, 44), fill=SKIN, outline=O, width=S * 2)
    d.chord(box(46, 10, 78, 34), 160, 340, fill=(110, 70, 40, 255), outline=O, width=S)
    d.ellipse(box(64, 32, 74, 42), fill=(120, 30, 30, 255), outline=O, width=S)
    eye(d, 68, 26)
    d.line(s((64, 21), (72, 23)), fill=O, width=S * 2)


FIGURES.update({"tauren": tauren, "gnome": gnome, "peon": peon, "grunt": grunt, "dwarf": dwarf,
                "bear": bear, "wolf": wolf, "leeroy": leeroy})

if __name__ == "__main__":
    out_png = sys.argv[1] if len(sys.argv) > 1 else None
    for name, fn in FIGURES.items():
        img = cutout(fn)
        save_tga(img, os.path.join(MEDIA, f"{name}.tga"))
        if out_png:
            img.save(os.path.join(out_png, f"{name}.png"))
        print(f"written: {name}.tga")
