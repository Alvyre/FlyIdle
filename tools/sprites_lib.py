from PIL import Image, ImageDraw, ImageFilter
import struct, sys
S=4; N=128; B=N*S

def save_tga(img, path):
    img=img.convert('RGBA').transpose(Image.FLIP_TOP_BOTTOM)  # bottom-left origin
    w,h=img.size
    hdr=bytes([0,0,2,0,0,0,0,0,0,0,0,0])+struct.pack('<HH',w,h)+bytes([32,8])
    px=img.tobytes()
    bgra=bytearray(len(px))
    bgra[0::4]=px[2::4]; bgra[1::4]=px[1::4]; bgra[2::4]=px[0::4]; bgra[3::4]=px[3::4]
    open(path,'wb').write(hdr+bytes(bgra))

def cutout(draw_fn):
    """Draws the figure, then adds a white paper border and a dark outline."""
    art=Image.new('RGBA',(B,B),(0,0,0,0))
    draw_fn(ImageDraw.Draw(art))
    a=art.split()[3].point(lambda v:255 if v>0 else 0)
    paper=a.filter(ImageFilter.MaxFilter(4*S+1))
    edge=paper.filter(ImageFilter.MaxFilter(2*S+1))
    out=Image.new('RGBA',(B,B),(0,0,0,0))
    out.paste((60,40,25,255),mask=edge)          # pencil line around the paper
    out.paste((245,238,220,255),mask=paper)       # cut paper
    out.alpha_composite(art)
    return out.resize((N,N),Image.LANCZOS)

def s(*pts): return [(x*S,y*S) for x,y in pts]
def box(x0,y0,x1,y1): return [x0*S,y0*S,x1*S,y1*S]
OUTL=(50,35,20,255)

def hunter(d):
    # legs and boots (mid-stride)
    d.polygon(s((50,84),(60,84),(52,108),(43,106)),fill=(110,80,50,255),outline=OUTL,width=S*2)
    d.polygon(s((62,84),(72,84),(82,104),(74,108)),fill=(95,68,42,255),outline=OUTL,width=S*2)
    d.rounded_rectangle(box(36,104,54,113),radius=3*S,fill=(60,40,25,255))
    d.rounded_rectangle(box(72,103,90,112),radius=3*S,fill=(60,40,25,255))
    # torso: khaki shirt + belt
    d.rounded_rectangle(box(46,48,76,88),radius=6*S,fill=(190,165,105,255),outline=OUTL,width=S*2)
    d.rectangle(box(46,78,76,83),fill=(90,60,35,255))
    d.line(s((61,50),(61,78)),fill=OUTL,width=S)
    # rifle held diagonally
    d.line(s((30,74),(100,40)),fill=(80,55,30,255),width=S*5)
    d.line(s((70,55),(104,38)),fill=(70,70,75,255),width=S*3)
    # arm
    d.line(s((70,56),(84,66)),fill=(190,165,105,255),width=S*7)
    d.ellipse(box(81,62,89,70),fill=(235,190,150,255))
    # head, white beard, moustache
    d.ellipse(box(48,22,76,50),fill=(235,190,150,255),outline=OUTL,width=S*2)
    d.polygon(s((52,38),(76,36),(72,54),(60,58),(50,48)),fill=(240,240,235,255),outline=OUTL,width=S)
    d.ellipse(box(68,32,72,36),fill=(30,20,10,255))
    d.polygon(s((76,34),(82,37),(76,40)),fill=(225,175,135,255))
    # pith helmet
    d.chord(box(44,8,82,36),180,360,fill=(215,195,140,255),outline=OUTL,width=S*2)
    d.rounded_rectangle(box(38,20,88,26),radius=3*S,fill=(200,178,120,255),outline=OUTL,width=S)
    d.rectangle(box(46,17,80,20),fill=(120,85,50,255))

def raptor(d):
    G=(95,150,70,255); DG=(60,110,45,255)
    # tail
    d.polygon(s((6,52),(44,56),(48,70),(14,62)),fill=G,outline=OUTL,width=S*2)
    # body
    d.ellipse(box(36,46,86,82),fill=G,outline=OUTL,width=S*2)
    # stripes
    for x in (46,56,66):
        d.polygon(s((x,48),(x+6,48),(x+2,62)),fill=DG)
    # neck + head
    d.polygon(s((74,58),(84,34),(96,34),(88,64)),fill=G,outline=OUTL,width=S*2)
    d.polygon(s((82,26),(118,30),(120,38),(100,40),(116,46),(98,48),(84,42)),fill=G,outline=OUTL,width=S*2)
    d.polygon(s((100,40),(116,46),(98,46)),fill=(170,40,40,255))  # open jaws
    for x in (104,109,113): d.polygon(s((x,39),(x+2,39),(x+1,42)),fill=(250,250,240,255))
    d.ellipse(box(92,29,97,34),fill=(250,220,60,255)); d.ellipse(box(94,30,96,33),fill=(20,20,20,255))
    # crest
    d.polygon(s((84,26),(88,16),(92,26),(96,18),(98,28)),fill=(200,70,40,255),outline=OUTL,width=S)
    # legs (stride) and claws
    d.polygon(s((50,74),(58,76),(48,100),(40,98)),fill=DG,outline=OUTL,width=S*2)
    d.polygon(s((66,76),(74,74),(84,96),(76,100)),fill=G,outline=OUTL,width=S*2)
    d.polygon(s((36,98),(50,100),(52,106),(34,106)),fill=(60,45,30,255))
    d.polygon(s((74,98),(88,96),(92,104),(74,106)),fill=(60,45,30,255))
    # small arm
    d.line(s((80,62),(90,70)),fill=DG,width=S*4)

