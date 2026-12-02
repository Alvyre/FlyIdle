#!/usr/bin/env python3
# FlyIdle: the kodo, redrawn after the Classic model.
#   python3 kodo2.py [preview_folder]   -> rewrites Media/<name>.tga for each figurine in FIGURES
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sprites_lib import *
from PIL import Image

MEDIA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Media")


def kodo(d):
    # After the Classic model: long low body, humped back, low head forward,
    # two curved horns on the snout, big white claws, tawny striped hide.
    SK=(176,128,70,255); DK=(128,88,46,255); BE=(214,180,120,255); CL=(240,232,210,255); O=OUTL
    def leg(x,c,top):
        d.polygon(s((x,top),(x+16,top),(x+18,100),(x-2,100)),fill=c,outline=O,width=S*2)
        for t in range(3):
            d.polygon(s((x-4+t*7,98),(x+3+t*7,98),(x+1+t*7,108),(x-6+t*7,106)),fill=CL,outline=O,width=S)
    # long thick tail
    d.polygon(s((20,60),(2,76),(0,86),(10,84),(26,74)),fill=DK,outline=O,width=S*2)
    leg(26,DK,70); leg(74,DK,72)                         # far legs
    # body: long, humped back (high shoulders and hips)
    d.polygon(s((14,66),(22,46),(40,38),(54,44),(70,32),(88,38),(98,56),(94,80),(60,86),(24,84)),fill=SK,outline=O,width=S*2)
    d.chord(box(22,66,96,92),15,165,fill=BE)
    for x0,y0,x1,y1 in ((30,44,34,66),(42,42,46,66),(60,38,64,62),(74,36,78,60),(86,44,90,64)):
        d.polygon(s((x0,y0),(x1,y0),(x1-2,y1),(x0-2,y1)),fill=DK)          # dark stripes
    leg(16,SK,72); leg(62,SK,74)                         # near legs
    # low head forward
    d.polygon(s((90,48),(108,46),(124,58),(124,70),(110,76),(94,72)),fill=SK,outline=O,width=S*2)
    d.line(s((100,68),(124,66)),fill=O,width=S*2)        # big lizard mouth
    d.polygon(s((104,68),(107,74),(110,68)),fill=CL)
    # two horns curving up on the snout
    d.polygon(s((108,52),(110,40),(118,32),(126,30),(120,38),(118,52)),fill=CL,outline=O,width=S*2)
    d.polygon(s((98,50),(98,40),(104,34),(110,33),(106,40),(106,50)),fill=CL,outline=O,width=S*2)
    d.ellipse(box(98,52,104,58),fill=(255,210,80,255),outline=O,width=S)
    d.ellipse(box(100,53,103,57),fill=(20,10,5,255))
    for x,y in ((0,104),(8,110),(-4,110)): d.ellipse(box(x,y,x+10,y+6),fill=(215,195,160,200))

FIGURES = {"kodo": kodo}


if __name__ == "__main__":
    out_png = sys.argv[1] if len(sys.argv) > 1 else None
    for name, fn in FIGURES.items():
        img = cutout(fn)
        save_tga(img, os.path.join(MEDIA, f"{name}.tga"))
        if out_png:
            img.save(os.path.join(out_png, f"{name}.png"))
        print(f"written: {name}.tga")
