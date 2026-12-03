#!/usr/bin/env python3
# FlyIdle: zone-scene figurines, fourth batch (Romain's region-by-region feedback, Kalimdor and new zones).
# Original cut-paper drawing, inspired by the game models (nothing is extracted from the client).
#   python3 zones_d.py [preview_folder]
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sprites_lib import cutout, save_tga, s, box, OUTL, S
from characters_v2 import eye, run_legs, orc_head, SKIN, MEDIA, tauren, whelp
from zones_c import body, human_head, flame, WOOD, MET, GO, CL

O = OUTL
ELF = (170, 150, 210, 255)


def zeppelin(d):
    # Horde zeppelin: patched red-brown balloon, Horde banner, wooden gondola, propeller.
    BA = (170, 80, 50, 255); DK = (130, 60, 40, 255)
    d.ellipse(box(8, 8, 120, 64), fill=BA, outline=O, width=S * 2)
    for x in (30, 52, 74, 96):
        d.arc(box(x - 22, 8, x + 22, 64), 270, 90, fill=DK, width=S * 2)
    d.rectangle(box(56, 24, 72, 44), fill=(40, 30, 30, 255), outline=O, width=S)
    d.polygon(s((60, 28), (64, 40), (68, 28)), fill=(200, 40, 30, 255))
    for x in (40, 84):
        d.line(s((x, 62), (x, 80)), fill=(90, 80, 70, 255), width=S)
    d.polygon(s((30, 80), (96, 80), (88, 96), (38, 96)), fill=WOOD, outline=O, width=S * 2)
    d.polygon(s((4, 34), (0, 22), (12, 30), (0, 44)), fill=DK, outline=O, width=S)
    d.line(s((120, 30), (126, 18)), fill=MET, width=S * 2); d.line(s((120, 36), (126, 48)), fill=MET, width=S * 2)


def darkspear(d):
    # Darkspear troll: blue skin, red mohawk, tusks, tribal loincloth, throwing spear.
    SK = (90, 130, 190, 255); LO = (140, 90, 50, 255)
    run_legs(d, SK, SK, (90, 64, 40, 255), hip=82)
    d.rounded_rectangle(box(46, 46, 72, 86), radius=6 * S, fill=SK, outline=O, width=S * 2)
    d.polygon(s((44, 76), (74, 76), (72, 92), (60, 88), (46, 92)), fill=LO, outline=O, width=S)
    d.line(s((48, 50), (68, 62)), fill=(220, 60, 60, 255), width=S * 2)
    d.line(s((70, 54), (86, 40)), fill=SK, width=S * 5)
    d.line(s((60, 50), (112, 20)), fill=WOOD, width=S * 2)
    d.polygon(s((108, 20), (122, 14), (114, 26)), fill=MET, outline=O, width=S)
    d.ellipse(box(50, 16, 78, 44), fill=SK, outline=O, width=S * 2)
    d.polygon(s((70, 28), (90, 34), (88, 40), (72, 40)), fill=SK, outline=O, width=S * 2)
    d.polygon(s((74, 40), (86, 30), (80, 42)), fill=CL, outline=O, width=S)
    d.polygon(s((52, 26), (32, 18), (50, 32)), fill=SK, outline=O, width=S * 2)
    d.polygon(s((52, 18), (50, 0), (58, 10), (62, -2), (66, 10), (72, 2), (72, 18)), fill=(210, 40, 40, 255), outline=O, width=S)
    eye(d, 70, 25, r=2, iris=(240, 200, 40, 255))


def totemtauren(d):
    # Tauren running with a big carved totem in his arms (Mulgore).
    tauren(d)
    TW = (150, 100, 60, 255)
    d.rectangle(box(98, 18, 112, 104), fill=TW, outline=O, width=S * 2)
    for y, c in ((26, (200, 60, 40, 255)), (50, (60, 120, 170, 255)), (74, (230, 190, 70, 255))):
        d.rectangle(box(98, y, 112, y + 14), fill=c, outline=O, width=S)
        d.ellipse(box(101, y + 3, 105, y + 7), fill=O); d.ellipse(box(106, y + 3, 110, y + 7), fill=O)
    d.polygon(s((98, 22), (84, 14), (98, 30)), fill=TW, outline=O, width=S)
    d.polygon(s((112, 22), (126, 14), (112, 30)), fill=TW, outline=O, width=S)
    d.line(s((86, 62), (100, 60)), fill=(128, 86, 52, 255), width=S * 7)


def centaur(d):
    # Desolace centaur (Kolkar / Gelkis): horse body, green-brown skin, bow, feathered hair.
    HO = (130, 96, 60, 255); SK = (150, 130, 90, 255); DK = (96, 70, 44, 255)
    for x, dx in ((24, -6), (38, 6), (70, -6), (84, 8)):
        d.line(s((x, 76), (x + dx, 106)), fill=DK, width=S * 5)
    d.ellipse(box(14, 54, 92, 86), fill=HO, outline=O, width=S * 2)
    d.line(s((16, 62), (2, 78)), fill=(60, 40, 30, 255), width=S * 5)
    d.rounded_rectangle(box(72, 26, 96, 66), radius=6 * S, fill=SK, outline=O, width=S * 2)
    d.line(s((94, 36), (110, 30)), fill=SK, width=S * 5)
    d.arc(box(102, 10, 122, 60), 270, 90, fill=WOOD, width=S * 3)
    d.line(s((112, 10), (112, 60)), fill=CL, width=S)
    d.ellipse(box(74, 4, 98, 28), fill=SK, outline=O, width=S * 2)
    d.polygon(s((76, 8), (64, 30), (76, 22)), fill=(60, 40, 30, 255), outline=O, width=S)
    d.polygon(s((78, 8), (72, 2), (84, 6)), fill=(220, 60, 40, 255))
    eye(d, 92, 14, r=2)


def deadquilboar(d):
    # Razorfen Downs undead quilboar: grey-green hide, bones showing, glowing eyes.
    FUR = (130, 140, 120, 255); DK = (90, 96, 84, 255); BN = (226, 220, 200, 255)
    run_legs(d, DK, FUR, (60, 60, 56, 255), hip=84)
    d.polygon(s((34, 56), (52, 42), (78, 46), (82, 88), (40, 90)), fill=FUR, outline=O, width=S * 2)
    for y in (58, 66, 74):
        d.line(s((52, y), (74, y)), fill=BN, width=S * 2)
    for i, y in enumerate(range(36, 80, 8)):
        d.polygon(s((40 - i % 2 * 4, y + 8), (24 - i % 2 * 4, y), (42, y + 2)), fill=BN, outline=O, width=S)
    d.line(s((78, 60), (96, 52)), fill=FUR, width=S * 6)
    d.polygon(s((58, 30), (80, 26), (100, 36), (104, 50), (84, 56), (60, 50)), fill=BN, outline=O, width=S * 2)
    d.polygon(s((92, 52), (86, 38), (96, 44)), fill=CL, outline=O, width=S)
    d.ellipse(box(78, 32, 90, 42), fill=(30, 30, 30, 255))
    eye(d, 84, 37, r=2, iris=(120, 230, 120, 255))


def catform(d):
    # Druid cat form: dark purple panther, mid-leap, glowing eyes.
    FU = (90, 70, 120, 255); DK = (60, 46, 86, 255)
    d.polygon(s((18, 70), (2, 54), (4, 48), (22, 62)), fill=FU, outline=O, width=S * 2)
    d.polygon(s((30, 76), (10, 94), (16, 100), (40, 82)), fill=DK, outline=O, width=S * 2)
    d.ellipse(box(16, 56, 98, 86), fill=FU, outline=O, width=S * 2)
    d.polygon(s((80, 76), (110, 92), (106, 98), (76, 84)), fill=FU, outline=O, width=S * 2)
    d.ellipse(box(84, 40, 116, 68), fill=FU, outline=O, width=S * 2)
    d.polygon(s((88, 44), (86, 30), (96, 40)), fill=FU, outline=O, width=S)
    d.polygon(s((104, 42), (108, 30), (112, 44)), fill=FU, outline=O, width=S)
    d.polygon(s((110, 58), (124, 58), (118, 64)), fill=(40, 30, 50, 255))
    eye(d, 106, 50, r=2, iris=(200, 240, 255, 255))
    for x in (40, 56, 70):
        d.line(s((x, 60), (x + 4, 68)), fill=DK, width=S * 2)


def gordok(d):
    # King Gordok (Dire Maul): big ogre with a crown and a two-handed maul.
    SK = (150, 170, 110, 255); DK = (110, 130, 80, 255); AR = (110, 70, 50, 255)
    d.polygon(s((32, 82), (50, 82), (48, 106), (28, 106)), fill=DK, outline=O, width=S * 2)
    d.polygon(s((66, 82), (84, 82), (90, 106), (70, 106)), fill=SK, outline=O, width=S * 2)
    d.ellipse(box(22, 36, 96, 94), fill=SK, outline=O, width=S * 2)
    d.polygon(s((30, 50), (90, 50), (92, 84), (28, 84)), fill=AR, outline=O, width=S)
    d.line(s((90, 52), (104, 66)), fill=SK, width=S * 12)
    d.line(s((100, 76), (112, 18)), fill=WOOD, width=S * 5)
    d.rounded_rectangle(box(98, 2, 126, 26), radius=4 * S, fill=MET, outline=O, width=S * 2)
    d.ellipse(box(44, 12, 80, 46), fill=SK, outline=O, width=S * 2)
    eye(d, 70, 26, r=3, iris=(40, 30, 20, 255), white=CL)
    d.polygon(s((60, 36), (62, 30), (64, 36)), fill=CL); d.polygon(s((72, 36), (74, 30), (76, 36)), fill=CL)
    d.polygon(s((48, 16), (48, 2), (54, 10), (60, 0), (66, 10), (72, 0), (76, 16)), fill=GO, outline=O, width=S * 2)


def chestthief(d):
    # Adventurer running off with the Gordok tribute chest.
    LE = (90, 110, 80, 255)
    body(d, LE, (90, 80, 60, 255), (60, 44, 30, 255))
    human_head(d, cx=60, cy=30, hair=(180, 120, 60, 255))
    d.rounded_rectangle(box(66, 44, 102, 72), radius=3 * S, fill=WOOD, outline=O, width=S * 2)
    d.rectangle(box(66, 52, 102, 56), fill=GO)
    d.rectangle(box(80, 54, 88, 62), fill=GO, outline=O, width=S)
    for x, y in ((70, 40), (82, 38), (94, 41)):
        d.ellipse(box(x, y, x + 6, y + 6), fill=(250, 210, 60, 255), outline=O, width=S)


def gahzrilla(d):
    # Gahz'rilla (Zul'Farrak): giant hydra, three heads, blue-green scales, lightning.
    SC = (70, 130, 150, 255); DK = (50, 96, 110, 255); BE = (190, 210, 170, 255)
    for x in (24, 70):
        d.polygon(s((x, 84), (x + 16, 84), (x + 14, 108), (x - 2, 108)), fill=DK, outline=O, width=S * 2)
    d.ellipse(box(6, 50, 96, 98), fill=SC, outline=O, width=S * 2)
    d.chord(box(20, 70, 90, 100), 0, 180, fill=BE)
    for (x0, y0), (x1, y1) in ((((60, 60), (84, 10))), (((70, 66), (108, 30))), (((54, 62), (64, 20)))):
        d.line(s((x0, y0), (x1, y1)), fill=SC, width=S * 9)
        d.polygon(s((x1 - 6, y1 - 6), (x1 + 14, y1 - 2), (x1 + 16, y1 + 6), (x1 - 4, y1 + 8)), fill=SC, outline=O, width=S * 2)
        eye(d, x1 + 4, y1, r=2, iris=(250, 220, 60, 255))
    d.line(s((118, 20), (110, 30), (118, 34), (108, 46)), fill=(240, 240, 120, 255), width=S * 2)


def bronzewhelp(d):
    whelp(d, BK=(150, 110, 50, 255), BE=(230, 200, 110, 255), MEM=(200, 160, 70, 255))


def chromwhelp(d):
    # Chromatic whelp: mixed scales, each wing a different flight color.
    whelp(d, BK=(120, 50, 140, 255), BE=(80, 170, 200, 255), MEM=(200, 60, 50, 255))


def winterfall(d):
    # Winterfall furbolg (Winterspring): white-grey fur, blue warpaint, club.
    FUR = (210, 214, 222, 255); DK = (160, 166, 180, 255); MU = (240, 240, 245, 255)
    d.polygon(s((40, 82), (54, 82), (52, 106), (36, 106)), fill=DK, outline=O, width=S * 2)
    d.polygon(s((64, 82), (78, 82), (84, 106), (66, 106)), fill=FUR, outline=O, width=S * 2)
    d.ellipse(box(34, 44, 84, 94), fill=FUR, outline=O, width=S * 2)
    d.ellipse(box(46, 60, 74, 90), fill=MU)
    d.line(s((80, 58), (94, 50)), fill=FUR, width=S * 8)
    d.line(s((94, 54), (104, 14)), fill=WOOD, width=S * 5)
    d.ellipse(box(46, 16, 80, 50), fill=FUR, outline=O, width=S * 2)
    d.polygon(s((70, 30), (92, 34), (90, 44), (72, 46)), fill=MU, outline=O, width=S * 2)
    d.ellipse(box(86, 34, 94, 40), fill=O)
    d.ellipse(box(46, 12, 58, 24), fill=FUR, outline=O, width=S * 2)
    d.line(s((62, 22), (66, 36)), fill=(60, 110, 200, 255), width=S * 2)
    eye(d, 72, 28, r=2)


def naga(d):
    # Naga (Azshara): serpent tail instead of legs, teal scales, fins, trident.
    SC = (60, 150, 140, 255); DK = (40, 110, 104, 255); FIN = (230, 120, 80, 255)
    d.line(s((60, 84), (40, 100), (14, 104), (2, 96)), fill=DK, width=S * 12)
    d.line(s((60, 84), (40, 100), (14, 104), (2, 96)), fill=SC, width=S * 8)
    d.rounded_rectangle(box(48, 44, 76, 90), radius=8 * S, fill=SC, outline=O, width=S * 2)
    d.polygon(s((48, 50), (36, 40), (46, 66)), fill=FIN, outline=O, width=S)
    d.line(s((72, 56), (88, 46)), fill=SC, width=S * 5)
    d.line(s((84, 104), (100, 10)), fill=GO, width=S * 3)
    for dx in (-6, 0, 6):
        d.line(s((100 + dx, 8), (100 + dx, 0)), fill=GO, width=S * 2)
    d.line(s((94, 8), (106, 8)), fill=GO, width=S * 2)
    d.ellipse(box(50, 16, 78, 44), fill=SC, outline=O, width=S * 2)
    d.polygon(s((52, 22), (40, 8), (60, 18)), fill=FIN, outline=O, width=S)
    d.polygon(s((66, 40), (74, 50), (78, 40)), fill=DK)
    eye(d, 70, 26, r=2, iris=(250, 220, 60, 255))


def moonkin(d):
    # Moonkin (druid owl form): round feathered body, antlers, big eyes, glowing starlight.
    FE = (130, 100, 160, 255); BE = (220, 200, 230, 255); AN = (170, 130, 90, 255)
    for x in (42, 70):
        d.polygon(s((x, 86), (x + 10, 86), (x + 12, 106), (x - 2, 106)), fill=(200, 170, 90, 255), outline=O, width=S * 2)
    d.ellipse(box(24, 36, 96, 96), fill=FE, outline=O, width=S * 2)
    d.ellipse(box(44, 54, 84, 92), fill=BE)
    d.polygon(s((26, 60), (8, 76), (30, 82)), fill=FE, outline=O, width=S * 2)
    d.polygon(s((50, 30), (36, 10), (42, 26), (30, 18), (44, 36)), fill=AN, outline=O, width=S)
    d.polygon(s((76, 30), (86, 8), (84, 24), (96, 16), (82, 36)), fill=AN, outline=O, width=S)
    eye(d, 56, 46, r=5, iris=(250, 230, 120, 255), white=CL); eye(d, 76, 46, r=5, iris=(250, 230, 120, 255), white=CL)
    d.polygon(s((63, 52), (69, 52), (66, 60)), fill=(230, 180, 60, 255))
    for x, y in ((104, 24), (112, 44), (100, 60)):
        d.polygon(s((x, y - 5), (x + 2, y - 1), (x + 6, y), (x + 2, y + 1), (x, y + 5), (x - 2, y + 1), (x - 6, y), (x - 2, y - 1)),
                  fill=(180, 200, 255, 255))


def treant(d):
    # Treant (Moonglade): walking tree, bark body, leafy crown, root feet.
    BA = (110, 80, 50, 255); DK = (80, 56, 34, 255); LF = (90, 150, 70, 255)
    for x in (40, 70):
        d.polygon(s((x, 80), (x + 12, 80), (x + 18, 108), (x - 6, 108)), fill=DK, outline=O, width=S * 2)
    d.rounded_rectangle(box(36, 36, 84, 92), radius=10 * S, fill=BA, outline=O, width=S * 2)
    for x in (46, 58, 70):
        d.line(s((x, 44), (x + 2, 86)), fill=DK, width=S * 2)
    d.line(s((82, 50), (104, 66)), fill=BA, width=S * 8)
    d.polygon(s((102, 62), (114, 58), (110, 72)), fill=DK, outline=O, width=S)
    d.ellipse(box(20, 0, 100, 48), fill=LF, outline=O, width=S * 2)
    for x, y in ((34, 14), (60, 6), (82, 18), (46, 30), (70, 32)):
        d.ellipse(box(x, y, x + 14, y + 12), fill=(120, 180, 90, 255))
    eye(d, 66, 58, r=3, iris=(220, 250, 120, 255)); eye(d, 78, 58, r=3, iris=(220, 250, 120, 255))


def cenarius(d):
    # Cenarius: demigod, stag body, night-elf torso, great antlers, green beard of leaves.
    HO = (150, 110, 70, 255); SK = (120, 110, 170, 255); AN = (190, 150, 100, 255); LF = (80, 150, 70, 255)
    for x, dx in ((22, -6), (36, 6), (70, -6), (84, 8)):
        d.line(s((x, 80), (x + dx, 108)), fill=(110, 80, 50, 255), width=S * 4)
    d.ellipse(box(12, 58, 92, 88), fill=HO, outline=O, width=S * 2)
    d.rounded_rectangle(box(70, 30, 96, 70), radius=6 * S, fill=SK, outline=O, width=S * 2)
    d.line(s((94, 40), (110, 52)), fill=SK, width=S * 5)
    d.ellipse(box(72, 8, 98, 34), fill=SK, outline=O, width=S * 2)
    d.polygon(s((76, 26), (98, 26), (92, 52), (80, 52)), fill=LF, outline=O, width=S)
    for sgn in (-1, 1):
        x = 85 + sgn * 6
        d.line(s((x, 12), (x + sgn * 18, 2)), fill=AN, width=S * 3)
        d.line(s((x + sgn * 10, 7), (x + sgn * 14, 1)), fill=AN, width=S * 2)
        d.line(s((x + sgn * 16, 3), (x + sgn * 26, 6)), fill=AN, width=S * 2)
    eye(d, 92, 18, r=2, iris=(220, 250, 120, 255))


def rider(d):
    # Human rider on a brown horse (Alliance horse-breeding reputation, Rives claires).
    HO = (140, 96, 60, 255); DK = (100, 66, 40, 255); BL = (40, 70, 150, 255)
    for x, dx in ((24, -8), (38, 6), (72, -6), (86, 10)):
        d.line(s((x, 80), (x + dx, 106)), fill=DK, width=S * 5)
        d.rectangle(box(x + dx - 3, 104, x + dx + 4, 108), fill=(60, 40, 30, 255))
    d.ellipse(box(14, 56, 96, 88), fill=HO, outline=O, width=S * 2)
    d.line(s((16, 62), (2, 80)), fill=(60, 40, 30, 255), width=S * 5)
    d.polygon(s((86, 64), (104, 36), (122, 42), (124, 54), (106, 58), (98, 76)), fill=HO, outline=O, width=S * 2)
    d.polygon(s((96, 40), (86, 50), (104, 42)), fill=(60, 40, 30, 255))
    eye(d, 112, 44, r=2)
    d.rectangle(box(40, 54, 70, 64), fill=BL, outline=O, width=S)
    d.rounded_rectangle(box(46, 24, 68, 58), radius=5 * S, fill=MET, outline=O, width=S * 2)
    d.line(s((66, 36), (84, 40)), fill=MET, width=S * 5)
    d.line(s((60, 28), (60, 6)), fill=WOOD, width=S * 2)
    d.polygon(s((60, 6), (80, 10), (60, 16)), fill=BL, outline=O, width=S)
    human_head(d, cx=58, cy=18, hair=(160, 110, 60, 255))


FIGURES = {"zeppelin": zeppelin, "darkspear": darkspear, "totemtauren": totemtauren, "centaur": centaur,
           "deadquilboar": deadquilboar, "catform": catform, "gordok": gordok, "chestthief": chestthief,
           "gahzrilla": gahzrilla, "bronzewhelp": bronzewhelp, "chromwhelp": chromwhelp, "winterfall": winterfall,
           "naga": naga, "moonkin": moonkin, "treant": treant, "cenarius": cenarius, "rider": rider}

if __name__ == "__main__":
    out_png = sys.argv[1] if len(sys.argv) > 1 else None
    for name, fn in FIGURES.items():
        img = cutout(fn)
        save_tga(img, os.path.join(MEDIA, f"{name}.tga"))
        if out_png:
            img.save(os.path.join(out_png, f"{name}.png"))
        print(f"written: {name}.tga")
