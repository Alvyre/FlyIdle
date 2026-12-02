#!/usr/bin/env python3
# FlyIdle: second-batch figurines and spells still in use (the others were redrawn in characters_v2.py).
#   python3 duo3.py [preview_folder]   -> rewrites Media/<name>.tga for each figurine in FIGURES
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sprites_lib import *
from PIL import Image

MEDIA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Media")


SKIN=(235,190,150,255)

def legs(d, c1, c2, boot, hip=84, w=10, stride=1.0, top=0):
    d.polygon(s((50-w//2,hip),(50+w//2+2,hip),(44-14*stride,108),(34-14*stride+6,104)),fill=c1,outline=OUTL,width=S*2)
    d.polygon(s((62,hip),(72,hip-2),(86+4*stride,100),(78+4*stride,106)),fill=c2,outline=OUTL,width=S*2)
    d.rounded_rectangle(box(24-14*stride+10,102,46-14*stride+8,111),radius=3*S,fill=boot)
    d.rounded_rectangle(box(76+4*stride,99,96+4*stride,108),radius=3*S,fill=boot)

def torso(d, c, x0=44, y0=50, x1=76, y1=88, belt=None):
    d.rounded_rectangle(box(x0,y0,x1,y1),radius=6*S,fill=c,outline=OUTL,width=S*2)
    if belt: d.rectangle(box(x0,y1-10,x1,y1-6),fill=belt)

def head(d, skin=SKIN, cx=61, cy=36, r=13, mouth=None):
    d.ellipse(box(cx-r,cy-r,cx+r,cy+r),fill=skin,outline=OUTL,width=S*2)
    d.ellipse(box(cx+5,cy-3,cx+9,cy+1),fill=(30,20,10,255))
    if mouth: d.ellipse(box(cx+5,cy+5,cx+11,cy+10),fill=mouth)

def arm(d, a, b, c, w=7): d.line(s(a,b),fill=c,width=S*w)

def candlethief(d):  # adventurer running off with the candle
    legs(d,(80,60,45,255),(95,72,52,255),(60,40,25,255))
    torso(d,(60,110,70,255),belt=(90,60,30,255))
    arm(d,(70,58),(90,50),(60,110,70,255))
    d.rectangle(box(88,34,94,50),fill=(245,235,200,255),outline=OUTL,width=S)
    d.polygon(s((91,22),(95,30),(91,34),(87,30)),fill=(255,190,40,255))
    d.polygon(s((91,26),(93,30),(91,32),(89,30)),fill=(255,250,180,255))
    head(d,mouth=(90,20,20,255))
    d.chord(box(46,18,76,40),180,360,fill=(110,70,40,255),outline=OUTL,width=S*2)   # hood

def sheep(d):
    W=(245,245,240,255)
    for x,y in ((40,60),(52,52),(66,54),(78,62),(46,72),(62,74),(76,74)):
        d.ellipse(box(x-12,y-12,x+12,y+12),fill=W,outline=OUTL,width=S*2)
    for x,y in ((40,60),(52,52),(66,54),(78,62),(46,72),(62,74),(76,74)):
        d.ellipse(box(x-10,y-10,x+10,y+10),fill=W)
    d.ellipse(box(80,44,104,70),fill=(60,55,60,255),outline=OUTL,width=S*2)
    d.ellipse(box(94,52,99,57),fill=(255,255,255,255)); d.ellipse(box(96,53,98,56),fill=(0,0,0,255))
    d.ellipse(box(76,42,88,52),fill=(60,55,60,255))
    for x in (44,54,68,78): d.line(s((x,82),(x+(4 if x%4 else -4),104)),fill=(60,55,60,255),width=S*4)
    for x,y in ((102,30),(112,24)): d.polygon(s((x,y),(x+4,y+4),(x,y+8),(x-4,y+4)),fill=(200,150,255,255))  # sparks

def mage(d, cast=False):
    P=(110,60,170,255); DP=(80,40,130,255)
    d.polygon(s((44,52),(78,52),(90,108),(32,108)),fill=P,outline=OUTL,width=S*2)  # robe
    d.polygon(s((56,60),(66,60),(70,108),(52,108)),fill=DP)
    d.rectangle(box(44,74,78,78),fill=(220,180,60,255))
    arm(d,(72,58),(96,48),P,8); d.ellipse(box(94,44,102,52),fill=SKIN)
    d.line(s((40,104),(30,24)),fill=(120,80,40,255),width=S*4)             # staff
    d.ellipse(box(24,14,38,28),fill=(120,200,255,255),outline=OUTL,width=S*2)
    arm(d,(48,60),(36,64),P,8)
    head(d)
    d.polygon(s((60,44),(74,44),(68,62)),fill=(230,230,235,255))            # beard
    d.polygon(s((44,28),(80,28),(62,-2)),fill=P,outline=OUTL,width=S*2)    # pointy hat
    d.rounded_rectangle(box(40,26,84,32),radius=2*S,fill=DP)
    if cast:
        d.ellipse(box(100,40,116,56),fill=(255,170,40,200)); d.ellipse(box(104,44,112,52),fill=(255,240,160,255))

def leg(d):   # the forsaken's leg, running away on its own
    d.polygon(s((54,30),(70,30),(68,90),(56,90)),fill=(150,170,140,255),outline=OUTL,width=S*2)
    d.ellipse(box(52,24,72,38),fill=(170,60,60,255),outline=OUTL,width=S)
    d.ellipse(box(57,27,67,35),fill=(230,230,220,255))                     # bone
    d.rounded_rectangle(box(52,86,86,100),radius=4*S,fill=(60,40,25,255),outline=OUTL,width=S*2)
    for x,y in ((40,96),(32,100)): d.line(s((x,y),(x-8,y)),fill=(200,200,200,255),width=S*2)  # speed lines

def fireball(d):
    d.ellipse(box(40,48,88,80),fill=(255,140,30,255))
    d.polygon(s((44,56),(8,64),(44,74)),fill=(255,90,20,220))
    d.ellipse(box(56,54,82,74),fill=(255,235,140,255))

def frostbolt(d):
    d.polygon(s((30,64),(70,50),(96,64),(70,78)),fill=(140,210,255,255),outline=(40,90,160,255),width=S*2)
    d.polygon(s((70,56),(90,64),(70,72)),fill=(230,250,255,255))

FIGURES = {"candlethief": candlethief, "sheep": sheep, "mage": mage, "leg": leg, "fireball": fireball, "frostbolt": frostbolt}


if __name__ == "__main__":
    out_png = sys.argv[1] if len(sys.argv) > 1 else None
    for name, fn in FIGURES.items():
        img = cutout(fn)
        save_tga(img, os.path.join(MEDIA, f"{name}.tga"))
        if out_png:
            img.save(os.path.join(out_png, f"{name}.png"))
        print(f"written: {name}.tga")
