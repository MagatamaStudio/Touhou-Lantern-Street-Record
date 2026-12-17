"""Generate placeholder art for Extra (white lamp shade, faded paper, 昼灯)."""
from PIL import Image, ImageDraw, ImageFilter
import os

ROOT = r"D:\Project\Github\类Touhou弹幕游戏\game\TSLSR"
SS = 4


def save(img, rel):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    img.save(p)
    print(p)


def make_whitelamp():
    W = 32 * SS
    im = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse([9 * SS, 8 * SS, 23 * SS, 24 * SS], fill=(222, 222, 214, 255), outline=(130, 130, 126, 255), width=SS)
    d.ellipse([12 * SS, 11 * SS, 20 * SS, 21 * SS], fill=(244, 244, 236, 255))
    d.rectangle([10 * SS, 4 * SS, 22 * SS, 8 * SS], fill=(150, 150, 146, 255))
    d.rectangle([13 * SS, 24 * SS, 19 * SS, 27 * SS], fill=(150, 150, 146, 255))
    d.ellipse([13 * SS, 15 * SS, 15 * SS, 17 * SS], fill=(90, 90, 96, 255))
    d.ellipse([17 * SS, 15 * SS, 19 * SS, 17 * SS], fill=(90, 90, 96, 255))
    im = im.resize((32, 32), Image.LANCZOS)
    save(im, "enemies/whitelamp.png")


def make_fadepaper():
    W = 48 * SS
    im = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    # several overlapping faded newspaper sheets
    d.polygon([(8 * SS, 10 * SS), (30 * SS, 6 * SS), (34 * SS, 30 * SS), (10 * SS, 34 * SS)],
              fill=(214, 210, 196, 255), outline=(140, 136, 126, 255))
    d.polygon([(20 * SS, 16 * SS), (42 * SS, 14 * SS), (40 * SS, 38 * SS), (22 * SS, 40 * SS)],
              fill=(230, 226, 214, 255), outline=(140, 136, 126, 255))
    for i in range(3):
        d.rectangle([(24) * SS, (20 + i * 5) * SS, (38 - i * 2) * SS, (21 + i * 5) * SS], fill=(120, 118, 110, 255))
    d.ellipse([13 * SS, 18 * SS, 16 * SS, 21 * SS], fill=(60, 58, 56, 255))
    d.ellipse([20 * SS, 17 * SS, 23 * SS, 20 * SS], fill=(60, 58, 56, 255))
    im = im.resize((48, 48), Image.LANCZOS)
    save(im, "enemies/fadepaper.png")


def make_hirukari():
    W = 64 * SS
    im = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    glow = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([8 * SS, 8 * SS, 56 * SS, 56 * SS], fill=(245, 240, 220, 80))
    glow = glow.filter(ImageFilter.GaussianBlur(3 * SS))
    im.alpha_composite(glow)
    d = ImageDraw.Draw(im)
    # white / gray / pale gold outfit
    d.polygon([(22 * SS, 36 * SS), (42 * SS, 36 * SS), (50 * SS, 60 * SS), (14 * SS, 60 * SS)],
              fill=(236, 234, 224, 255), outline=(120, 118, 110, 255))
    d.polygon([(22 * SS, 22 * SS), (42 * SS, 22 * SS), (42 * SS, 38 * SS), (22 * SS, 38 * SS)],
              fill=(248, 246, 238, 255), outline=(140, 136, 126, 200))
    d.rectangle([20 * SS, 38 * SS, 44 * SS, 41 * SS], fill=(214, 190, 120, 255))
    # head & wide-brim hat
    d.ellipse([24 * SS, 8 * SS, 40 * SS, 24 * SS], fill=(255, 240, 226, 255), outline=(100, 80, 70, 255))
    d.chord([21 * SS, 4 * SS, 43 * SS, 22 * SS], 180, 360, fill=(232, 226, 210, 255))
    d.rectangle([20 * SS, 12 * SS, 24 * SS, 30 * SS], fill=(232, 226, 210, 255))
    d.rectangle([40 * SS, 12 * SS, 44 * SS, 30 * SS], fill=(232, 226, 210, 255))
    d.ellipse([8 * SS, 2 * SS, 56 * SS, 12 * SS], fill=(250, 248, 240, 255), outline=(150, 146, 136, 255))
    d.ellipse([20 * SS, 0, 44 * SS, 9 * SS], fill=(250, 248, 240, 255), outline=(150, 146, 136, 255))
    d.ellipse([27 * SS, 14 * SS, 29 * SS, 17 * SS], fill=(80, 70, 70, 255))
    d.ellipse([35 * SS, 14 * SS, 37 * SS, 17 * SS], fill=(80, 70, 70, 255))
    im = im.resize((64, 64), Image.LANCZOS)
    save(im, "enemies/hirukari.png")


make_whitelamp()
make_fadepaper()
make_hirukari()
print("done")
