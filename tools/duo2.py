#!/usr/bin/env python3
# FlyIdle: first-batch figurines still in use (the others were redrawn in characters_v2.py).
#   python3 duo2.py [preview_folder]   -> rewrites Media/<name>.tga for each figurine in FIGURES
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sprites_lib import *
from PIL import Image

MEDIA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Media")


def peasant(d):
    d.polygon(s((48,84),(58,84),(46,108),(36,104)),fill=(90,70,50,255),outline=OUTL,width=S*2)
    d.polygon(s((62,84),(72,82),(88,100),(80,106)),fill=(110,85,60,255),outline=OUTL,width=S*2)
    d.rounded_rectangle(box(28,102,46,111),radius=3*S,fill=(70,50,30,255))
    d.rounded_rectangle(box(78,100,96,109),radius=3*S,fill=(70,50,30,255))
    d.rounded_rectangle(box(44,50,76,88),radius=6*S,fill=(150,120,80,255),outline=OUTL,width=S*2)
    d.rectangle(box(44,78,76,82),fill=(90,60,30,255))
    # arms up, panicking; wheat sack falling behind
    d.line(s((48,56),(30,36)),fill=(150,120,80,255),width=S*7)
    d.line(s((72,56),(92,34)),fill=(150,120,80,255),width=S*7)
    d.ellipse(box(25,30,33,38),fill=(235,190,150,255)); d.ellipse(box(88,28,96,36),fill=(235,190,150,255))
    d.ellipse(box(48,22,74,50),fill=(235,190,150,255),outline=OUTL,width=S*2)
    d.ellipse(box(64,32,69,37),fill=(255,255,255,255)); d.ellipse(box(66,33,68,36),fill=(0,0,0,255))
    d.ellipse(box(66,41,72,47),fill=(90,20,20,255))
    # straw hat
    d.chord(box(46,12,76,34),180,360,fill=(225,195,110,255),outline=OUTL,width=S*2)
    d.rounded_rectangle(box(38,24,84,29),radius=2*S,fill=(215,180,95,255),outline=OUTL,width=S)
    # sweat drops
    for x,y in ((80,22),(84,30)): d.polygon(s((x,y),(x+3,y+6),(x-3,y+6)),fill=(150,200,255,255))

FIGURES = {"peasant": peasant}


if __name__ == "__main__":
    out_png = sys.argv[1] if len(sys.argv) > 1 else None
    for name, fn in FIGURES.items():
        img = cutout(fn)
        save_tga(img, os.path.join(MEDIA, f"{name}.tga"))
        if out_png:
            img.save(os.path.join(out_png, f"{name}.png"))
        print(f"written: {name}.tga")
