"""Generate 20x20 drop-item sprites (power / point / lifefrag / spellfrag)."""
from PIL import Image, ImageDraw
import os

ROOT = r"D:\Project\Github\类Touhou弹幕游戏\game\TSLSR"
OUT = os.path.join(ROOT, "items")
SS = 4
W = 20 * SS


def save(name, im):
    os.makedirs(OUT, exist_ok=True)
    im = im.resize((20, 20), Image.LANCZOS)
    p = os.path.join(OUT, name)
    im.save(p)
    print(p)


def base():
    im = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    return im, ImageDraw.Draw(im)


def ring(d, fill, edge):
    d.ellipse([2 * SS, 2 * SS, 18 * SS, 18 * SS], fill=fill, outline=edge, width=2 * SS)
    d.ellipse([4 * SS, 4 * SS, 16 * SS, 16 * SS], fill=(255, 255, 255, 200))


im, d = base()
ring(d, (230, 70, 50, 255), (120, 30, 20, 255))
d.ellipse([7 * SS, 7 * SS, 13 * SS, 13 * SS], fill=(255, 200, 90, 255))
save("item_power.png", im)

im, d = base()
d.polygon([(10 * SS, 2 * SS), (18 * SS, 10 * SS), (10 * SS, 18 * SS), (2 * SS, 10 * SS)],
          fill=(90, 170, 240, 255), outline=(30, 60, 130, 255))
d.polygon([(10 * SS, 6 * SS), (14 * SS, 10 * SS), (10 * SS, 14 * SS), (6 * SS, 10 * SS)],
          fill=(230, 245, 255, 255))
save("item_point.png", im)

im, d = base()
d.polygon([(10 * SS, 2 * SS), (17 * SS, 8 * SS), (14 * SS, 18 * SS), (6 * SS, 18 * SS), (3 * SS, 8 * SS)],
          fill=(110, 220, 130, 255), outline=(30, 90, 40, 255))
d.ellipse([7 * SS, 7 * SS, 13 * SS, 12 * SS], fill=(220, 255, 225, 255))
save("item_lifefrag.png", im)

im, d = base()
d.polygon([(10 * SS, 1 * SS), (12 * SS, 7 * SS), (19 * SS, 8 * SS), (14 * SS, 12 * SS),
           (16 * SS, 19 * SS), (10 * SS, 15 * SS), (4 * SS, 19 * SS), (6 * SS, 12 * SS),
           (1 * SS, 8 * SS), (8 * SS, 7 * SS)],
          fill=(200, 150, 240, 255), outline=(90, 40, 130, 255))
d.ellipse([8 * SS, 8 * SS, 12 * SS, 12 * SS], fill=(250, 240, 255, 255))
save("item_spellfrag.png", im)

# full-black cover used for scene fade-in/fade-out (ui/black.png, 8x8)
im = Image.new("RGBA", (8, 8), (0, 0, 0, 255))
os.makedirs(os.path.join(ROOT, "ui"), exist_ok=True)
im.save(os.path.join(ROOT, "ui", "black.png"))
print("ui/black.png")

# soft warm glow (title ambience): ui/glow.png 48x48
gim = Image.new("RGBA", (48, 48), (0, 0, 0, 0))
gd = ImageDraw.Draw(gim)
for k in range(6):
    rr = 24 - k * 4
    al = 22 + k * 16
    gd.ellipse([24 - rr, 24 - rr, 24 + rr, 24 + rr], fill=(255, 180, 90, al))
gim.save(os.path.join(ROOT, "ui", "glow.png"))
print("ui/glow.png")
print("item assets done")
