#!/usr/bin/env python3
# FlyIdle: zone-scene figurines, fifth batch (Romain's feedback on the scene GIFs).
# Original cut-paper drawing, inspired by the game models (nothing is extracted from the client).
#   python3 zones_e.py [preview_folder]
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from sprites_lib import cutout, save_tga, s, box, OUTL, S, N, B
from characters_v2 import eye, run_legs, MEDIA
from zones_c import MET, CL, WOOD

O = OUTL
ELF = (170, 150, 210, 255)


def sandfury(d):
    # Sandfury troll (Zul'Farrak): pale blue skin, sand-colored wraps, curved blade, black crest.
    SK = (120, 170, 190, 255); WR = (214, 190, 130, 255); DW = (170, 140, 90, 255)
    run_legs(d, SK, SK, DW, hip=82)
    d.rounded_rectangle(box(46, 46, 72, 86), radius=6 * S, fill=SK, outline=O, width=S * 2)
    d.polygon(s((44, 74), (74, 74), (76, 94), (60, 88), (44, 94)), fill=WR, outline=O, width=S)
    d.line(s((46, 50), (72, 70)), fill=DW, width=S * 4)                                    # shoulder wrap
    d.line(s((70, 54), (86, 44)), fill=SK, width=S * 5)
    d.arc(box(78, 12, 104, 52), 250, 60, fill=MET, width=S * 4)                             # curved blade
    d.line(s((86, 44), (88, 50)), fill=WOOD, width=S * 3)
    d.ellipse(box(82, 40, 90, 48), fill=SK, outline=O, width=S)
    d.ellipse(box(50, 16, 78, 44), fill=SK, outline=O, width=S * 2)
    d.polygon(s((70, 28), (90, 34), (88, 40), (72, 40)), fill=SK, outline=O, width=S * 2)
    d.polygon(s((74, 40), (86, 30), (80, 42)), fill=CL, outline=O, width=S)
    d.polygon(s((52, 26), (32, 18), (50, 32)), fill=SK, outline=O, width=S * 2)
    d.polygon(s((54, 18), (58, 0), (64, 12), (72, 2), (72, 18)), fill=(40, 40, 50, 255), outline=O, width=S)
    eye(d, 70, 25, r=2, iris=(240, 200, 40, 255))


def fangdruid(d):
    # Druid of the Fang (Wailing Caverns): night elf in a green and purple robe, serpent-head hood.
    RB = (60, 120, 70, 255); PU = (110, 70, 140, 255); SC = (90, 160, 80, 255)
    d.polygon(s((46, 50), (72, 50), (86, 102), (34, 102)), fill=RB, outline=O, width=S * 2)
    d.polygon(s((54, 56), (66, 56), (72, 102), (48, 102)), fill=PU)
    for y in (66, 78, 90):
        d.polygon(s((56, y), (60, y + 6), (64, y)), fill=SC)                             # scale pattern
    d.rounded_rectangle(box(36, 100, 52, 109), radius=3 * S, fill=(60, 44, 30, 255))
    d.rounded_rectangle(box(70, 99, 86, 108), radius=3 * S, fill=(60, 44, 30, 255))
    d.line(s((70, 58), (86, 52)), fill=RB, width=S * 5)
    d.line(s((90, 104), (94, 24)), fill=WOOD, width=S * 3)                                  # staff
    d.ellipse(box(88, 12, 102, 26), fill=SC, outline=O, width=S)                            # snake head on the staff
    eye(d, 97, 18, r=1, iris=(250, 220, 60, 255))
    d.ellipse(box(84, 48, 92, 56), fill=ELF, outline=O, width=S)
    d.ellipse(box(48, 20, 74, 48), fill=ELF, outline=O, width=S * 2)
    d.polygon(s((50, 30), (28, 20), (48, 36)), fill=ELF, outline=O, width=S * 2)
    # serpent-head hood: a green cobra hood over the head, two fangs on the brow
    d.chord(box(42, 8, 80, 44), 150, 360, fill=SC, outline=O, width=S * 2)
    d.polygon(s((76, 22), (86, 26), (78, 30)), fill=SC, outline=O, width=S)
    for x in (70, 76):
        d.polygon(s((x, 26), (x + 2, 26), (x + 1, 32)), fill=CL)
    eye(d, 66, 34, r=2, iris=(240, 240, 255, 255))


def serpent(d):
    # Serpent form: green and purple cobra, rearing, hood spread, tail coiled behind.
    GR = (80, 150, 80, 255); DK = (54, 108, 60, 255); BE = (220, 210, 150, 255); PU = (120, 80, 150, 255)
    d.ellipse(box(8, 84, 64, 108), fill=DK, outline=O, width=S * 2)                       # coil
    d.ellipse(box(20, 88, 52, 102), fill=GR)
    d.polygon(s((10, 96), (0, 90), (4, 100)), fill=DK, outline=O, width=S)                 # tail tip
    d.polygon(s((44, 98), (60, 60), (74, 64), (62, 104)), fill=GR, outline=O, width=S * 2)  # neck
    d.polygon(s((54, 90), (64, 64), (70, 66), (60, 94)), fill=BE)
    d.ellipse(box(52, 22, 98, 72), fill=PU, outline=O, width=S * 2)                       # hood
    d.ellipse(box(62, 30, 88, 66), fill=GR)
    d.polygon(s((70, 40), (75, 48), (80, 40)), fill=(240, 220, 80, 255))
    d.ellipse(box(70, 14, 104, 38), fill=GR, outline=O, width=S * 2)                      # head
    eye(d, 92, 22, r=2, iris=(250, 220, 60, 255))
    d.line(s((104, 28), (116, 28)), fill=(200, 40, 50, 255), width=S * 2)                 # tongue
    d.line(s((116, 28), (122, 24)), fill=(200, 40, 50, 255), width=S)
    d.line(s((116, 28), (122, 32)), fill=(200, 40, 50, 255), width=S)
    d.polygon(s((96, 32), (98, 32), (97, 38)), fill=CL)


def skeleton(d):
    # Scourge skeleton: bare bones, rusty sword, notched round shield.
    BO = (232, 226, 204, 255); SH = (170, 160, 140, 255)
    for (a, b) in (((50, 80), (44, 104)), ((66, 80), (76, 104))):
        d.line(s(a, b), fill=BO, width=S * 4)
    d.rounded_rectangle(box(36, 100, 52, 108), radius=2 * S, fill=SH, outline=O, width=S)
    d.rounded_rectangle(box(68, 100, 84, 108), radius=2 * S, fill=SH, outline=O, width=S)
    d.ellipse(box(46, 74, 70, 86), fill=BO, outline=O, width=S)                             # pelvis
    d.line(s((58, 46), (58, 78)), fill=BO, width=S * 4)                                     # spine
    for y in (52, 60, 68):
        d.line(s((48, y), (68, y)), fill=BO, width=S * 3)                                   # ribs
    d.ellipse(box(24, 50, 48, 76), fill=(110, 90, 70, 255), outline=O, width=S * 2)        # shield
    d.ellipse(box(33, 59, 39, 67), fill=MET)
    d.line(s((66, 54), (84, 50)), fill=BO, width=S * 3)
    d.line(s((84, 52), (104, 22)), fill=(150, 120, 100, 255), width=S * 4)                 # rusty sword
    d.line(s((80, 48), (90, 56)), fill=WOOD, width=S * 3)
    d.ellipse(box(46, 16, 74, 46), fill=BO, outline=O, width=S * 2)                       # skull
    d.ellipse(box(62, 26, 70, 34), fill=(20, 20, 24, 255))
    d.ellipse(box(64, 28, 68, 32), fill=(120, 230, 255, 255))
    d.rectangle(box(60, 38, 72, 44), fill=SH, outline=O, width=S)
    for x in (63, 66, 69):
        d.line(s((x, 38), (x, 44)), fill=O, width=S)


def spark(core, glow):
    # Small Scourge lightning bolt, diagonal: it leaves the top-right corner and strikes down to the left.
    # Anim.lua mirrors it for the right side of the citadel. Thick strokes so it reads at 20-28 px.
    def draw(d):
        path = s((120, 6), (80, 42), (96, 50), (50, 82), (66, 88), (8, 122))
        d.line(path, fill=O, width=S * 18, joint="curve")
        d.line(path, fill=glow, width=S * 13, joint="curve")
        d.line(path, fill=core, width=S * 5, joint="curve")
    return draw


naxxbolt = spark((215, 255, 195, 255), (90, 220, 80, 255))
naxxbolt_blue = spark((215, 240, 255, 255), (80, 170, 240, 255))


def chain(d, pts, step=7):
    # Chain: small grey links along a polyline.
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = max(1, int(((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5 / step))
        for k in range(n):
            x, y = x0 + (x1 - x0) * k / n, y0 + (y1 - y0) * k / n
            d.ellipse(box(x - 3, y - 2, x + 3, y + 2), fill=(170, 190, 210, 255), outline=O, width=S)


def kelthuzad(d):
    # Kel'Thuzad, after Romain's references: tall pointed headdress with a red gem, horned skull with glowing
    # eyes, wide gold shoulder pads, bare ribcage crossed by chains, gold belt, navy robe flaring into
    # pointed panels with red gems, skeletal arms in gold bracers reaching for his cat.
    NV = (40, 44, 104, 255); NV2 = (28, 30, 74, 255); GD = (214, 176, 70, 255); GD2 = (160, 124, 40, 255)
    RD = (200, 40, 50, 255); BO = (232, 228, 210, 255); BD = (190, 184, 166, 255); FR = (160, 225, 255, 255)
    # robe, flaring wide with pointed panels
    d.polygon(s((48, 76), (76, 76), (90, 96), (112, 112), (94, 116), (80, 108), (64, 126), (48, 108), (32, 116),
                (12, 112), (34, 96)), fill=NV, outline=O, width=S * 2)
    for a, b in (((56, 80), (48, 108)), ((68, 80), (80, 108)), ((50, 80), (32, 112)), ((74, 80), (94, 112))):
        d.line(s(a, b), fill=GD, width=S * 2)
    d.polygon(s((56, 80), (68, 80), (64, 122), (60, 122)), fill=NV2)
    for x, y in ((62, 112), (28, 108), (96, 108)):
        d.polygon(s((x, y - 5), (x + 4, y), (x, y + 5), (x - 4, y)), fill=RD, outline=O, width=S)
    # back arm, hanging, gold bracer and claws
    d.line(s((36, 56), (30, 74)), fill=BO, width=S * 3)
    d.rounded_rectangle(box(24, 72, 36, 82), radius=S, fill=GD, outline=O, width=S)
    for dx in (-4, 0, 4):
        d.line(s((30, 82), (30 + dx, 92)), fill=BO, width=S * 2)
    # ribcage and spine
    d.polygon(s((50, 50), (74, 50), (70, 76), (54, 76)), fill=(30, 40, 70, 255), outline=O, width=S)
    d.line(s((62, 48), (62, 78)), fill=BO, width=S * 3)
    for y in (54, 60, 66):
        d.arc(box(50, y - 3, 74, y + 7), 195, 345, fill=BO, width=S * 2)
    d.ellipse(box(58, 68, 66, 76), fill=FR, outline=O, width=S)                          # cold glow in the chest
    # gold belt with a red gem, chain round the waist
    d.rounded_rectangle(box(46, 74, 78, 82), radius=2 * S, fill=GD, outline=O, width=S * 2)
    d.polygon(s((62, 73), (66, 78), (62, 83), (58, 78)), fill=RD, outline=O, width=S)
    chain(d, [(42, 84), (60, 90), (84, 84)])
    # headdress behind the head: tall point, navy with gold trim, red gem
    d.polygon(s((44, 36), (40, 16), (62, 0), (84, 16), (80, 36)), fill=GD, outline=O, width=S * 2)
    d.polygon(s((48, 34), (46, 18), (62, 6), (78, 18), (76, 34)), fill=NV)
    d.polygon(s((62, 8), (67, 15), (62, 22), (57, 15)), fill=RD, outline=O, width=S)
    # horns
    HN = (226, 218, 196, 255)
    for side in (-1, 1):
        pts = [(62 + side * x, y) for x, y in ((8, 32), (20, 30), (28, 20), (26, 10), (20, 6))]
        d.line(s(*pts), fill=O, width=S * 8, joint="curve")
        d.line(s(*pts), fill=HN, width=S * 5, joint="curve")
    # skull and jaw
    d.ellipse(box(52, 22, 72, 42), fill=BO, outline=O, width=S * 2)
    d.polygon(s((55, 38), (69, 38), (66, 48), (62, 52), (58, 48)), fill=BD, outline=O, width=S * 2)
    for x in (59, 62, 65):
        d.line(s((x, 38), (x, 43)), fill=O, width=S)
    for ex in (57, 67):
        d.ellipse(box(ex - 3, 28, ex + 3, 34), fill=(16, 20, 44, 255))
        d.ellipse(box(ex - 1, 30, ex + 2, 33), fill=FR)
    # wide shoulder pads with gems
    d.polygon(s((50, 46), (40, 42), (16, 48), (24, 56), (48, 56)), fill=GD, outline=O, width=S * 2)
    d.polygon(s((74, 46), (84, 42), (108, 48), (100, 56), (76, 56)), fill=GD, outline=O, width=S * 2)
    for a, b in (((24, 50), (46, 50)), ((78, 50), (100, 50))):
        d.line(s(a, b), fill=NV, width=S * 2)
    for x in (36, 88):
        d.polygon(s((x, 47), (x + 3, 51), (x, 55), (x - 3, 51)), fill=RD, outline=O, width=S)
    # chains crossing the chest
    chain(d, [(48, 48), (76, 74)])
    chain(d, [(76, 48), (48, 74)])
    # front arm reaching for the cat
    d.line(s((90, 56), (104, 64)), fill=BO, width=S * 3)
    d.rounded_rectangle(box(98, 58, 110, 70), radius=S, fill=GD, outline=O, width=S)
    for dy in (-5, 0, 5):
        d.line(s((110, 64), (122, 62 + dy)), fill=BO, width=S * 2)
    # cold blue flame in the open hand
    d.polygon(s((114, 58), (112, 46), (118, 50), (120, 38), (124, 50), (126, 58), (120, 62)), fill=(90, 200, 240, 255),
              outline=O, width=S)
    d.polygon(s((117, 58), (118, 50), (121, 56), (123, 58)), fill=(220, 250, 255, 255))


def bigglesworth(d):
    # Mr. Bigglesworth: black cat, mid-run, pink nose, tail up, a bit smug.
    W = (44, 42, 50, 255); SH = (28, 26, 32, 255); PK = (240, 150, 170, 255)
    d.line(s((24, 66), (8, 40), (14, 30)), fill=W, width=S * 8, joint="curve")             # tail
    d.polygon(s((30, 76), (16, 98), (24, 102), (42, 82)), fill=SH, outline=O, width=S * 2)
    d.polygon(s((80, 80), (102, 100), (96, 106), (74, 88)), fill=SH, outline=O, width=S * 2)
    d.ellipse(box(20, 56, 92, 90), fill=W, outline=O, width=S * 2)
    d.polygon(s((44, 82), (38, 106), (48, 106), (56, 84)), fill=W, outline=O, width=S * 2)
    d.polygon(s((70, 82), (80, 104), (88, 100), (78, 80)), fill=W, outline=O, width=S * 2)
    d.ellipse(box(76, 36, 112, 70), fill=W, outline=O, width=S * 2)                       # head
    d.polygon(s((80, 42), (80, 24), (92, 38)), fill=W, outline=O, width=S)
    d.polygon(s((98, 38), (108, 24), (110, 44)), fill=W, outline=O, width=S)
    d.polygon(s((82, 40), (83, 30), (89, 38)), fill=PK)
    d.polygon(s((106, 54), (112, 54), (109, 58)), fill=PK)
    d.arc(box(94, 44, 102, 52), 200, 340, fill=(240, 220, 90, 255), width=S * 2)          # half-closed smug eye
    for dy in (-3, 2):
        d.line(s((108, 58), (124, 56 + dy)), fill=(220, 220, 220, 255), width=S)          # whiskers


def sweatdrop(d):
    # Cartoon sweat drop, light blue with a white shine.
    d.polygon(s((64, 6), (98, 70), (64, 122), (30, 70)), fill=(130, 200, 250, 255))
    d.ellipse(box(30, 50, 98, 122), fill=(130, 200, 250, 255), outline=O, width=S * 3)
    d.line(s((64, 6), (30, 72)), fill=O, width=S * 3)
    d.line(s((64, 6), (98, 72)), fill=O, width=S * 3)
    d.polygon(s((64, 14), (94, 72), (34, 72)), fill=(130, 200, 250, 255))
    d.ellipse(box(44, 72, 58, 92), fill=(240, 250, 255, 255))


def bare(draw_fn):
    # No paper border: the bolts stay thin and bright, like the portal swirl.
    art = Image.new("RGBA", (B, B), (0, 0, 0, 0))
    draw_fn(ImageDraw.Draw(art))
    return art.resize((N, N), Image.LANCZOS)


BARE = ("naxxbolt", "naxxbolt_blue", "sweatdrop")

FIGURES = {"sandfury": sandfury, "fangdruid": fangdruid, "serpent": serpent, "skeleton": skeleton, "naxxbolt": naxxbolt, "naxxbolt_blue": naxxbolt_blue,
           "kelthuzad": kelthuzad, "bigglesworth": bigglesworth, "sweatdrop": sweatdrop}

if __name__ == "__main__":
    out_png = sys.argv[1] if len(sys.argv) > 1 else None
    for name, fn in FIGURES.items():
        img = bare(fn) if name in BARE else cutout(fn)
        save_tga(img, os.path.join(MEDIA, f"{name}.tga"))
        if out_png:
            img.save(os.path.join(out_png, f"{name}.png"))
        print(f"written: {name}.tga")
