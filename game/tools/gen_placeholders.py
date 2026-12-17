from PIL import Image, ImageDraw, ImageFilter
import math, os

OUT = r"D:\Project\Github\类Touhou弹幕游戏\game\TSLSR"
SS = 4  # supersampling

def save(img, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    img.save(path)
    print(path)

def lerp(a,b,t): return tuple(int(a[i]+(b[i]-a[i])*t) for i in range(len(a)))

# ---------------- square bullet sheet 64x64 ----------------
W=64*SS; H=64*SS
im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
# bullet cell 0..16 (1px margin)
x0,y0=SS,SS; x1,y1=15*SS,15*SS
d.rectangle([x0+2*SS,y0+2*SS,x1-2*SS,y1-2*SS], fill=(230,70,50,255))
d.rectangle([x0+4*SS,y0+4*SS,x1-4*SS,y1-4*SS], fill=(255,227,180,255))
d.rectangle([x0+6*SS,y0+6*SS,x1-6*SS,y1-6*SS], fill=(255,255,255,255))
d.rectangle([x0+2*SS,y0+2*SS,x0+4*SS,y1-2*SS], fill=(255,170,120,255))
# delay cloud cell 32..48
dx0,dy0=33*SS,SS; dx1,dy1=47*SS,15*SS
d.ellipse([dx0,dy0,dx1,dy1], fill=(255,255,255,70), outline=(255,255,255,110), width=SS)
d.ellipse([dx0+3*SS,dy0+3*SS,dx1-3*SS,dy1-3*SS], fill=(255,255,255,30))
im=im.resize((W//SS,H//SS), Image.LANCZOS); save(im, os.path.join(OUT,'tests','square_spell','square_shot.png'))

# ---------------- lamp boss 64x64 ----------------
W=64*SS; H=64*SS
im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
cx,cy=32*SS,34*SS
# outer glow
glow=Image.new('RGBA',(W,H),(0,0,0,0)); gd=ImageDraw.Draw(glow); gd.ellipse([cx-28*SS,cy-27*SS,cx+28*SS,cy+25*SS], fill=(255,150,50,80)); glow=glow.filter(ImageFilter.GaussianBlur(3*SS)); im.alpha_composite(glow); d=ImageDraw.Draw(im)
# lantern body
d.ellipse([cx-18*SS,cy-20*SS,cx+18*SS,cy+20*SS], fill=(230,95,50,255), outline=(90,35,25,255), width=2*SS)
d.ellipse([cx-12*SS,cy-15*SS,cx+12*SS,cy+15*SS], fill=(255,196,86,255))
d.ellipse([cx-8*SS,cy-9*SS,cx+8*SS,cy+9*SS], fill=(255,248,210,255))
# top/bottom caps
d.rectangle([cx-12*SS,cy-25*SS,cx+12*SS,cy-20*SS], fill=(80,40,32,255))
d.rectangle([cx-10*SS,cy+20*SS,cx+10*SS,cy+25*SS], fill=(80,40,32,255))
# eyes
d.ellipse([cx-8*SS,cy-3*SS,cx-3*SS,cy+3*SS], fill=(60,30,30,255))
d.ellipse([cx+3*SS,cy-3*SS,cx+8*SS,cy+3*SS], fill=(60,30,30,255))
d.arc([cx-5*SS,cy+4*SS,cx+5*SS,cy+11*SS], 20, 160, fill=(100,40,30,255), width=SS)
im=im.resize((W//SS,H//SS), Image.LANCZOS); save(im, os.path.join(OUT,'tests','square_spell','lamp_boss.png'))

# ---------------- player sprite 64x64 ----------------
W=64*SS; H=64*SS
im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
# shadow
d.ellipse([12*SS,51*SS,52*SS,62*SS], fill=(0,0,0,60))
# hakama skirt
d.polygon([(23*SS,35*SS),(41*SS,35*SS),(48*SS,59*SS),(16*SS,59*SS)], fill=(196,50,45,255), outline=(80,25,25,255))
# white top
d.polygon([(22*SS,20*SS),(42*SS,20*SS),(41*SS,38*SS),(23*SS,38*SS)], fill=(247,243,232,255), outline=(90,70,60,200))
# sleeves
d.polygon([(8*SS,22*SS),(22*SS,20*SS),(25*SS,35*SS),(11*SS,36*SS)], fill=(247,243,232,255), outline=(90,70,60,200))
d.polygon([(42*SS,20*SS),(56*SS,22*SS),(53*SS,36*SS),(39*SS,35*SS)], fill=(247,243,232,255), outline=(90,70,60,200))
# red ribbon details
d.rectangle([20*SS,33*SS,44*SS,36*SS], fill=(150,30,30,255))
# head
d.ellipse([23*SS,7*SS,41*SS,24*SS], fill=(255,224,196,255), outline=(80,50,40,255))
# hair bangs
d.chord([21*SS,4*SS,43*SS,22*SS], 180, 360, fill=(35,28,28,255))
# hair side locks
d.rectangle([20*SS,12*SS,24*SS,29*SS], fill=(35,28,28,255))
d.rectangle([40*SS,12*SS,44*SS,29*SS], fill=(35,28,28,255))
# big red bow
d.polygon([(18*SS,5*SS),(32*SS,10*SS),(18*SS,15*SS)], fill=(210,50,45,255), outline=(70,20,20,255))
d.polygon([(46*SS,5*SS),(32*SS,10*SS),(46*SS,15*SS)], fill=(210,50,45,255), outline=(70,20,20,255))
d.ellipse([29*SS,7*SS,35*SS,13*SS], fill=(235,120,100,255))
# eyes
d.ellipse([27*SS,14*SS,29*SS,16*SS], fill=(50,30,30,255)); d.ellipse([35*SS,14*SS,37*SS,16*SS], fill=(50,30,30,255))
# gohei in hand
d.line([(55*SS,26*SS),(52*SS,55*SS)], fill=(120,80,40,255), width=SS)
d.polygon([(57*SS,20*SS),(61*SS,26*SS),(55*SS,30*SS)], fill=(250,250,250,255), outline=(150,130,100,255))
im=im.resize((W//SS,H//SS), Image.LANCZOS); save(im, os.path.join(OUT,'players','TSLSR_Reimu','reimu_test.png'))

# ---------------- player select art 256x256 ----------------
im=Image.new('RGBA',(256,256),(0,0,0,0)); d=ImageDraw.Draw(im)
# card background
d.rounded_rectangle([8,8,248,248], radius=16, fill=(25,25,38,230), outline=(214,164,74,255), width=3)
# reimu enlarged
sprite=Image.open(os.path.join(OUT,'players','TSLSR_Reimu','reimu_test.png'))
big=sprite.resize((160,160), Image.LANCZOS)
im.alpha_composite(big, (48,32))
# red/white circle motif
d.ellipse([30,24,100,94], fill=(190,45,40,180))
d.ellipse([160,160,230,230], fill=(245,242,232,200), outline=(190,45,40,255), width=3)
# name text (Pillow default font; no Chinese)
d.text((128,212), "Reimu Test", fill=(245,242,232,255), anchor='mm')
save(im, os.path.join(OUT,'players','TSLSR_Reimu','reimu_select.png'))

# ---------------- player shots 64x64 ----------------
W=64*SS; H=64*SS
im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
# ofuda cell (0,0)-(16,32)
ox0,oy0,ox1,oy1=1*SS,1*SS,15*SS,31*SS
d.rectangle([ox0,oy0,ox1,oy1], fill=(248,243,230,255), outline=(214,164,74,255), width=SS)
d.rectangle([4*SS,8*SS,12*SS,11*SS], fill=(190,45,40,255))
d.rectangle([4*SS,15*SS,12*SS,17*SS], fill=(190,45,40,190))
d.rectangle([6*SS,21*SS,10*SS,25*SS], fill=(190,45,40,255))
# orb cell (16,0)-(48,32)
cx,cy=32*SS,16*SS
d.ellipse([cx-14*SS,cy-14*SS,cx+14*SS,cy+14*SS], fill=(255,248,225,255), outline=(190,45,40,255), width=2*SS)
d.pieslice([cx-11*SS,cy-11*SS,cx+11*SS,cy+11*SS], 90, 270, fill=(190,45,40,255))
d.pieslice([cx-11*SS,cy-11*SS,cx+11*SS,cy+11*SS], 270, 450, fill=(255,255,255,255))
d.ellipse([cx-5*SS,cy-5*SS,cx+5*SS,cy+5*SS], fill=(190,45,40,255))
d.ellipse([cx-2*SS,cy-2*SS,cx+2*SS,cy+2*SS], fill=(255,255,255,255))
d.ellipse([cx-5*SS,cy+3*SS,cx-1*SS,cy+7*SS], fill=(255,255,255,255))
d.ellipse([cx+1*SS,cy-7*SS,cx+5*SS,cy-3*SS], fill=(190,45,40,255))
im=im.resize((W//SS,H//SS), Image.LANCZOS); save(im, os.path.join(OUT,'players','TSLSR_Reimu','reimu_shot.png'))
