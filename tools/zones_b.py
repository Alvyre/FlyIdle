#!/usr/bin/env python3
# FlyIdle: zone-scene figurines, Kalimdor.
# Original cut-paper drawing, inspired by the game models (nothing is extracted from the client).
#   python3 zones_b.py [preview_folder]
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sprites_lib import cutout, save_tga, s, box, OUTL, S
from characters_v2 import eye, run_legs, orc_head, SKIN, MEDIA

O = OUTL
MET = (184, 188, 198, 255); GO = (214, 176, 60, 255); CL = (240, 232, 210, 255)
ELF = (170, 150, 210, 255)


def mankrik(d):
    # Mankrik: orc in leather armor, pauldrons, lost look, arms raised (looking for his wife).
    SK = (104, 140, 64, 255); LE = (110, 76, 46, 255)
    run_legs(d, LE, LE, (60, 42, 28, 255), hip=84)
    d.rounded_rectangle(box(40, 48, 78, 90), radius=6 * S, fill=LE, outline=O, width=S * 2)
    d.rectangle(box(40, 76, 78, 82), fill=(60, 40, 26, 255))
    d.line(s((44, 54), (30, 36)), fill=SK, width=S * 6)
    d.line(s((76, 54), (90, 36)), fill=SK, width=S * 6)
    d.ellipse(box(24, 28, 34, 38), fill=SK, outline=O, width=S); d.ellipse(box(86, 28, 96, 38), fill=SK, outline=O, width=S)
    for x0 in (34, 64):
        d.chord(box(x0, 42, x0 + 22, 62), 180, 360, fill=(90, 90, 96, 255), outline=O, width=S * 2)
    orc_head(d, 62, 32, SK, hair=(30, 26, 24, 255))


def quilboar(d):
    # Razormane quilboar: boar-man, bristles on the back, tusks, spear.
    FUR = (130, 90, 60, 255); DK = (80, 54, 36, 255); PINK = (214, 150, 140, 255)
    run_legs(d, DK, FUR, (60, 40, 26, 255), hip=84)
    d.polygon(s((34, 56), (52, 42), (78, 46), (82, 88), (40, 90)), fill=FUR, outline=O, width=S * 2)
    for i, y in enumerate(range(36, 80, 8)):
        d.polygon(s((40 - i % 2 * 4, y + 8), (24 - i % 2 * 4, y), (42, y + 2)), fill=(230, 220, 190, 255), outline=O, width=S)
    d.rectangle(box(40, 78, 82, 84), fill=DK)
    d.line(s((78, 60), (92, 66)), fill=FUR, width=S * 6)
    d.line(s((70, 90), (104, 28)), fill=(120, 80, 40, 255), width=S * 3)
    d.polygon(s((100, 30), (110, 14), (108, 34)), fill=MET, outline=O, width=S)
    d.polygon(s((58, 30), (80, 26), (100, 36), (104, 50), (84, 56), (60, 50)), fill=FUR, outline=O, width=S * 2)
    d.ellipse(box(96, 38, 108, 52), fill=PINK, outline=O, width=S)
    d.polygon(s((92, 52), (86, 38), (96, 44)), fill=CL, outline=O, width=S)
    d.polygon(s((64, 30), (60, 18), (72, 28)), fill=DK, outline=O, width=S)
    eye(d, 84, 36, r=2, iris=(200, 40, 30, 255))


def kart(d, body, trim, pilot_skin, pilot_hat, exhaust):
    # Thousand Needles race car (shared base for gnome / goblin).
    d.polygon(s((10, 64), (6, 72), (16, 80)), fill=(150, 150, 150, 160))
    for x, y, r in ((0, 60, 6), (-4, 70, 5)):
        d.ellipse(box(x, y, x + r * 2, y + r * 2), fill=exhaust)
    d.polygon(s((14, 66), (40, 58), (90, 58), (120, 72), (118, 86), (14, 86)), fill=body, outline=O, width=S * 2)
    d.rectangle(box(20, 70, 112, 74), fill=trim)
    d.polygon(s((14, 66), (10, 52), (22, 52), (26, 62)), fill=trim, outline=O, width=S)      # fin
    for x in (24, 92):
        d.ellipse(box(x, 76, x + 24, 100), fill=(40, 36, 36, 255), outline=O, width=S * 2)
        d.ellipse(box(x + 8, 84, x + 16, 92), fill=MET)
    # driver
    d.ellipse(box(48, 32, 72, 56), fill=pilot_skin, outline=O, width=S * 2)
    d.chord(box(46, 28, 74, 50), 180, 360, fill=pilot_hat, outline=O, width=S * 2)
    d.rectangle(box(56, 38, 76, 42), fill=(80, 60, 40, 255))
    d.ellipse(box(64, 35, 74, 45), fill=(150, 210, 230, 255), outline=O, width=S)
    d.line(s((70, 56), (84, 54)), fill=(60, 60, 60, 255), width=S * 3)                    # steering wheel


def gnomecar(d):
    kart(d, (60, 110, 190, 255), (240, 240, 240, 255), SKIN, (240, 90, 160, 255), (220, 220, 230, 200))


def goblincar(d):
    kart(d, (220, 150, 40, 255), (40, 40, 40, 255), (150, 176, 60, 255), (170, 50, 40, 255), (90, 90, 90, 200))
    d.polygon(s((50, 40), (30, 30), (36, 40)), fill=(150, 176, 60, 255), outline=O, width=S)  # goblin ear


def devilsaur(d):
    # Un'Goro devilsaur: huge, dark blue-green with stripes, light belly,
    # massive fanged head, tiny arms.
    G = (70, 100, 90, 255); DK = (40, 64, 60, 255); BE = (190, 190, 150, 255)
    d.polygon(s((0, 40), (34, 50), (38, 64), (4, 50)), fill=G, outline=O, width=S * 2)
    d.polygon(s((36, 64), (52, 66), (50, 90), (60, 106), (40, 106), (36, 90)), fill=DK, outline=O, width=S * 2)
    d.polygon(s((26, 50), (50, 36), (80, 40), (92, 56), (84, 78), (52, 82), (30, 70)), fill=G, outline=O, width=S * 2)
    d.polygon(s((44, 74), (84, 64), (82, 78), (54, 82)), fill=BE)
    for x in (38, 50, 62, 74):
        d.polygon(s((x, 40), (x + 7, 40), (x + 2, 56)), fill=DK)
    d.polygon(s((70, 50), (84, 28), (96, 30), (92, 54)), fill=G, outline=O, width=S * 2)
    d.polygon(s((80, 14), (112, 16), (126, 26), (124, 34), (104, 36), (124, 42), (120, 50), (96, 50), (80, 36)),
              fill=G, outline=O, width=S * 2)
    d.polygon(s((102, 36), (124, 42), (120, 48), (98, 46)), fill=(160, 40, 40, 255))
    for x in range(100, 124, 5):
        d.polygon(s((x, 35), (x + 3, 35), (x + 1, 39)), fill=CL)
        d.polygon(s((x, 47), (x + 3, 47), (x + 1, 43)), fill=CL)
    eye(d, 96, 24, r=2, iris=(240, 120, 30, 255))
    d.line(s((86, 58), (94, 64)), fill=DK, width=S * 3)                                     # small arm
    d.polygon(s((60, 70), (78, 70), (76, 88), (88, 104), (70, 106), (62, 88)), fill=G, outline=O, width=S * 2)


def sentinel(d):
    # Night elf sentinel: purple skin, long ears, blue-green hair,
    # purple leather armor, moonglaive.
    PU = (90, 70, 130, 255); DK = (60, 46, 90, 255); HAIR = (70, 160, 170, 255)
    run_legs(d, DK, PU, (50, 40, 60, 255), hip=84)
    d.rounded_rectangle(box(46, 48, 72, 88), radius=6 * S, fill=PU, outline=O, width=S * 2)
    d.polygon(s((44, 44), (60, 46), (52, 56)), fill=MET, outline=O, width=S)
    d.rectangle(box(46, 76, 72, 81), fill=(60, 40, 30, 255))
    d.line(s((70, 58), (86, 54)), fill=ELF, width=S * 4)
    d.line(s((86, 30), (86, 80)), fill=(120, 90, 60, 255), width=S * 2)                     # glaive
    d.chord(box(76, 14, 112, 46), 270, 90, fill=MET, outline=O, width=S * 2)
    d.chord(box(60, 60, 96, 96), 90, 270, fill=MET, outline=O, width=S * 2)
    d.ellipse(box(48, 16, 74, 44), fill=ELF, outline=O, width=S * 2)
    d.polygon(s((52, 26), (28, 14), (50, 32)), fill=ELF, outline=O, width=S * 2)            # long ear
    d.polygon(s((46, 30), (48, 12), (72, 14), (74, 24), (56, 22), (50, 48), (40, 56)), fill=HAIR, outline=O, width=S)
    eye(d, 66, 30, r=2, iris=(240, 240, 255, 255))


def druid(d):
    # Night elf druid: purple skin, long green hair, green and brown robe, gnarled staff.
    RB = (70, 110, 60, 255); BR = (120, 84, 50, 255); HAIR = (90, 170, 90, 255)
    d.polygon(s((46, 50), (72, 50), (84, 100), (36, 100)), fill=RB, outline=O, width=S * 2)
    d.polygon(s((54, 60), (66, 60), (70, 100), (50, 100)), fill=BR)
    d.rounded_rectangle(box(36, 98, 52, 108), radius=3 * S, fill=(70, 50, 30, 255))
    d.rounded_rectangle(box(70, 98, 86, 108), radius=3 * S, fill=(70, 50, 30, 255))
    d.line(s((70, 58), (86, 62)), fill=RB, width=S * 5)
    d.line(s((88, 100), (94, 18)), fill=BR, width=S * 3)
    d.polygon(s((90, 22), (84, 12), (94, 16), (100, 8), (98, 22)), fill=(110, 170, 80, 255), outline=O, width=S)
    d.ellipse(box(84, 56, 92, 64), fill=ELF, outline=O, width=S)
    d.ellipse(box(48, 18, 74, 46), fill=ELF, outline=O, width=S * 2)
    d.polygon(s((52, 28), (28, 16), (50, 34)), fill=ELF, outline=O, width=S * 2)
    d.polygon(s((46, 32), (48, 14), (72, 16), (74, 26), (56, 24), (54, 60), (42, 66)), fill=HAIR, outline=O, width=S)
    eye(d, 66, 32, r=2, iris=(240, 240, 255, 255))


def shredder(d):
    # Venture Co. shredder: rusty metal biped, cockpit with a goblin,
    # circular saw arm, smoking chimney.
    RU = (170, 110, 60, 255); DK = (110, 70, 40, 255)
    d.polygon(s((34, 78), (44, 78), (36, 108), (24, 108)), fill=DK, outline=O, width=S * 2)
    d.polygon(s((70, 78), (80, 78), (92, 108), (80, 108)), fill=RU, outline=O, width=S * 2)
    d.rectangle(box(20, 104, 40, 110), fill=(60, 60, 64, 255)); d.rectangle(box(76, 104, 96, 110), fill=(60, 60, 64, 255))
    d.rounded_rectangle(box(26, 34, 88, 82), radius=6 * S, fill=RU, outline=O, width=S * 2)
    for x, y in ((30, 40), (82, 40), (30, 76), (82, 76)):
        d.ellipse(box(x, y, x + 3, y + 3), fill=(80, 60, 50, 255))
    d.rectangle(box(40, 40, 74, 58), fill=(60, 50, 44, 255), outline=O, width=S)
    d.ellipse(box(50, 40, 66, 56), fill=(150, 176, 60, 255), outline=O, width=S)           # pilot
    d.polygon(s((50, 46), (40, 40), (48, 50)), fill=(150, 176, 60, 255))
    d.rectangle(box(30, 18, 38, 36), fill=(80, 80, 84, 255), outline=O, width=S)            # chimney
    for x, y, r in ((30, 8, 5), (24, 0, 4)):
        d.ellipse(box(x, y, x + r * 2, y + r * 2), fill=(150, 150, 150, 200))
    d.line(s((86, 56), (104, 56)), fill=DK, width=S * 6)
    d.ellipse(box(98, 40, 126, 68), fill=MET, outline=O, width=S * 2)                       # saw
    for k in range(8):
        import math
        a = k * math.pi / 4
        x = 112 + 15 * math.cos(a); y = 54 + 15 * math.sin(a)
        d.polygon(s((x, y), (x + 4 * math.cos(a + 1), y + 4 * math.sin(a + 1)), (112 + 12 * math.cos(a + .4), 54 + 12 * math.sin(a + .4))), fill=MET, outline=O, width=S)
    d.ellipse(box(108, 50, 116, 58), fill=DK)


def silithid(d):
    # Silithid: insect with a segmented yellow-ochre body, carapace, mandibles, thin legs.
    SH = (200, 160, 70, 255); DK = (140, 100, 40, 255)
    for x, dx in ((30, -10), (50, -6), (70, 6), (86, 12)):
        d.line(s((x, 74), (x + dx, 92), (x + dx * 1.5, 106)), fill=DK, width=S * 3)
    d.ellipse(box(4, 52, 50, 86), fill=SH, outline=O, width=S * 2)                         # abdomen
    for x in (14, 24, 34):
        d.arc(box(x, 54, x + 20, 84), 300, 60, fill=DK, width=S * 2)
    d.ellipse(box(44, 50, 84, 80), fill=SH, outline=O, width=S * 2)                         # thorax
    d.polygon(s((50, 52), (60, 34), (66, 50)), fill=DK, outline=O, width=S)                 # dorsal spike
    d.polygon(s((70, 52), (80, 32), (84, 52)), fill=DK, outline=O, width=S)
    d.ellipse(box(78, 44, 108, 70), fill=SH, outline=O, width=S * 2)                        # head
    d.polygon(s((102, 58), (124, 50), (110, 62)), fill=DK, outline=O, width=S)             # mandibles
    d.polygon(s((102, 64), (124, 72), (108, 66)), fill=DK, outline=O, width=S)
    eye(d, 96, 52, r=3, iris=(60, 20, 60, 255))
    d.line(s((90, 46), (100, 28), (112, 22)), fill=DK, width=S * 2)                        # antenna
    for x, dx in ((40, -8), (62, 4), (80, 14)):
        d.line(s((x, 76), (x + dx, 94), (x + dx * 1.3, 108)), fill=SH, width=S * 3)


def satyr(d):
    # Felwood satyr: purplish skin, horns, hoofed goat legs, tail, fins.
    SK = (150, 90, 130, 255); FUR = (90, 60, 50, 255); HORN = (60, 40, 40, 255)
    d.polygon(s((46, 80), (56, 80), (60, 92), (48, 104), (42, 102), (50, 92)), fill=FUR, outline=O, width=S * 2)
    d.polygon(s((62, 80), (72, 80), (68, 92), (80, 102), (74, 106), (60, 94)), fill=FUR, outline=O, width=S * 2)
    d.polygon(s((40, 102), (50, 102), (48, 108), (40, 108)), fill=HORN)
    d.polygon(s((74, 102), (84, 100), (84, 108), (74, 108)), fill=HORN)
    d.line(s((42, 80), (26, 74), (20, 60)), fill=SK, width=S * 2)
    d.polygon(s((44, 66), (76, 66), (76, 86), (42, 86)), fill=FUR, outline=O, width=S * 2)
    d.rounded_rectangle(box(46, 44, 74, 72), radius=6 * S, fill=SK, outline=O, width=S * 2)
    d.line(s((72, 52), (86, 46)), fill=SK, width=S * 5)
    d.polygon(s((84, 40), (96, 30), (92, 46)), fill=MET, outline=O, width=S)                # blade claw
    d.ellipse(box(50, 18, 76, 46), fill=SK, outline=O, width=S * 2)
    d.polygon(s((52, 22), (40, 6), (44, 0), (58, 18)), fill=HORN, outline=O, width=S)
    d.polygon(s((64, 18), (68, 2), (74, 6), (70, 20)), fill=HORN, outline=O, width=S)
    d.polygon(s((60, 40), (74, 40), (70, 50), (62, 50)), fill=(40, 30, 30, 255))           # goatee
    eye(d, 70, 28, r=2, iris=(120, 240, 80, 255))


def furbolg(d):
    # Furbolg: standing bear, brown fur, light muzzle, totem, feathers.
    FUR = (120, 84, 54, 255); DK = (86, 58, 36, 255); MU = (196, 160, 120, 255)
    d.polygon(s((40, 82), (54, 82), (52, 106), (36, 106)), fill=DK, outline=O, width=S * 2)
    d.polygon(s((64, 82), (78, 82), (84, 106), (66, 106)), fill=FUR, outline=O, width=S * 2)
    d.ellipse(box(34, 44, 84, 94), fill=FUR, outline=O, width=S * 2)
    d.ellipse(box(46, 60, 74, 90), fill=MU)
    d.line(s((40, 50), (62, 70)), fill=(200, 60, 50, 255), width=S * 2)                    # bandolier
    d.line(s((80, 58), (92, 66)), fill=FUR, width=S * 8)
    d.line(s((96, 90), (98, 28)), fill=(120, 84, 50, 255), width=S * 3)
    d.rectangle(box(92, 22, 104, 38), fill=(170, 60, 40, 255), outline=O, width=S)
    d.polygon(s((104, 26), (114, 20), (108, 32)), fill=CL, outline=O, width=S)
    d.ellipse(box(88, 60, 98, 70), fill=DK, outline=O, width=S)
    d.ellipse(box(46, 16, 80, 50), fill=FUR, outline=O, width=S * 2)
    d.polygon(s((70, 30), (92, 34), (90, 44), (72, 46)), fill=MU, outline=O, width=S * 2)
    d.ellipse(box(86, 34, 94, 40), fill=O)
    d.ellipse(box(46, 12, 58, 24), fill=FUR, outline=O, width=S * 2)
    d.polygon(s((50, 18), (40, 4), (46, 20)), fill=(240, 200, 80, 255), outline=O, width=S)  # feather
    eye(d, 72, 28, r=2)


def frostsaber(d):
    # Winterspring frostsaber: big white cat with blue stripes, long fangs.
    W = (236, 240, 246, 255); BL = (110, 140, 190, 255); G = (200, 210, 226, 255)
    d.polygon(s((20, 56), (6, 40), (2, 44), (12, 62)), fill=W, outline=O, width=S * 2)
    d.polygon(s((30, 70), (20, 92), (12, 102), (22, 104), (36, 84)), fill=G, outline=O, width=S * 2)
    d.polygon(s((74, 70), (92, 90), (104, 96), (100, 102), (84, 96), (68, 80)), fill=G, outline=O, width=S * 2)
    d.polygon(s((18, 60), (34, 50), (74, 48), (90, 54), (86, 72), (60, 76), (26, 76)), fill=W, outline=O, width=S * 2)
    for x in (34, 46, 58, 70):
        d.polygon(s((x, 50), (x + 6, 50), (x + 1, 64)), fill=BL)
    d.polygon(s((32, 72), (46, 74), (36, 96), (26, 104), (22, 100), (30, 90)), fill=W, outline=O, width=S * 2)
    d.polygon(s((68, 70), (80, 66), (96, 82), (112, 90), (110, 96), (90, 92)), fill=W, outline=O, width=S * 2)
    d.polygon(s((78, 44), (90, 34), (106, 36), (120, 46), (118, 56), (100, 60), (84, 60)), fill=W, outline=O, width=S * 2)
    d.polygon(s((86, 36), (86, 24), (96, 34)), fill=W, outline=O, width=S * 2)
    d.polygon(s((104, 56), (106, 66), (110, 56)), fill=CL, outline=O, width=S)            # fang
    d.ellipse(box(116, 44, 122, 50), fill=(60, 50, 60, 255))
    for a, b in (((92, 40), (98, 44)), ((90, 48), (96, 50))):
        d.line(s(a, b), fill=BL, width=S * 2)
    eye(d, 104, 44, r=2, iris=(120, 200, 240, 255))


def spider(d):
    # Teldrassil spider: patterned dark green body, eight legs, red eyes.
    G = (60, 80, 60, 255); DK = (36, 50, 36, 255); MK = (150, 190, 110, 255)
    for k in range(4):
        x = 40 + k * 12
        d.line(s((x, 70), (x - 18 + k * 4, 52), (x - 24 + k * 6, 100)), fill=DK, width=S * 3)
    d.ellipse(box(12, 52, 64, 96), fill=G, outline=O, width=S * 2)
    d.polygon(s((30, 62), (40, 58), (48, 66), (40, 86), (30, 80)), fill=MK)
    d.ellipse(box(58, 62, 92, 92), fill=G, outline=O, width=S * 2)
    for k in range(4):
        x = 64 + k * 8
        d.line(s((x, 78), (x + 14, 56), (x + 24, 102)), fill=G, width=S * 3)
    d.polygon(s((88, 82), (98, 88), (88, 90)), fill=CL, outline=O, width=S)
    for x, y in ((80, 68), (86, 70), (82, 74)):
        d.ellipse(box(x, y, x + 4, y + 4), fill=(230, 40, 30, 255))


FIGURES = {"mankrik": mankrik, "quilboar": quilboar, "gnomecar": gnomecar, "goblincar": goblincar,
           "devilsaur": devilsaur, "sentinel": sentinel, "druid": druid, "shredder": shredder,
           "silithid": silithid, "satyr": satyr, "furbolg": furbolg, "frostsaber": frostsaber, "spider": spider}

if __name__ == "__main__":
    out_png = sys.argv[1] if len(sys.argv) > 1 else None
    for name, fn in FIGURES.items():
        img = cutout(fn)
        save_tga(img, os.path.join(MEDIA, f"{name}.tga"))
        if out_png:
            img.save(os.path.join(out_png, f"{name}.png"))
        print(f"written: {name}.tga")
