"""Generate placeholder art for Stage 3 (glass butterfly, window doll, Ruri)."""
from PIL import Image, ImageDraw, ImageFilter
import os

ROOT = r"D:\Project\Github\类Touhou弹幕游戏\game\TSLSR"
SS = 4


def save(img, rel):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    img.save(p)
    print(p)


def make_butterfly():
    W = 32 * SS
    im = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.polygon([(15 * SS, 12 * SS), (4 * SS, 5 * SS), (8 * SS, 18 * SS), (15 * SS, 20 * SS)],
              fill=(200, 240, 250, 220), outline=(120, 180, 200, 255))
    d.polygon([(17 * SS, 12 * SS), (28 * SS, 5 * SS), (24 * SS, 18 * SS), (17 * SS, 20 * SS)],
              fill=(200, 240, 250, 220), outline=(120, 180, 200, 255))
    d.polygon([(15 * SS, 20 * SS), (7 * SS, 26 * SS), (14 * SS, 25 * SS)],
              fill=(170, 220, 235, 200), outline=(120, 180, 200, 255))
    d.polygon([(17 * SS, 20 * SS), (25 * SS, 26 * SS), (18 * SS, 25 * SS)],
              fill=(170, 220, 235, 200), outline=(120, 180, 200, 255))
    d.rectangle([15 * SS, 10 * SS, 17 * SS, 24 * SS], fill=(230, 250, 255, 255))
    d.ellipse([14 * SS, 7 * SS, 18 * SS, 11 * SS], fill=(230, 250, 255, 255))
    d.ellipse([14 * SS, 9 * SS, 18 * SS, 11 * SS], fill=(60, 90, 110, 255))
    im = im.resize((32, 32), Image.LANCZOS)
    save(im, "enemies/butterfly.png")


def make_doll():
    W = 48 * SS
    im = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    # wine-red dress, deep blue trim
    d.polygon([(17 * SS, 26 * SS), (31 * SS, 26 * SS), (36 * SS, 42 * SS), (12 * SS, 42 * SS)],
              fill=(130, 36, 52, 255), outline=(60, 20, 30, 255))
    d.rectangle([15 * SS, 30 * SS, 33 * SS, 33 * SS], fill=(36, 52, 100, 255))
    # porcelain head
    d.ellipse([19 * SS, 8 * SS, 29 * SS, 19 * SS], fill=(250, 240, 232, 255), outline=(120, 100, 110, 255))
    d.ellipse([17 * SS, 5 * SS, 31 * SS, 15 * SS], fill=(60, 50, 70, 255))
    d.ellipse([21 * SS, 12 * SS, 23 * SS, 14 * SS], fill=(40, 30, 50, 255))
    d.ellipse([25 * SS, 12 * SS, 27 * SS, 14 * SS], fill=(40, 30, 50, 255))
    d.ellipse([21 * SS, 22 * SS, 27 * SS, 28 * SS], fill=(230, 220, 210, 255), outline=(120, 100, 110, 255))
    im = im.resize((48, 48), Image.LANCZOS)
    save(im, "enemies/doll.png")


def make_ruri():
    W = 64 * SS
    im = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    glow = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([10 * SS, 12 * SS, 54 * SS, 56 * SS], fill=(180, 220, 250, 70))
    glow = glow.filter(ImageFilter.GaussianBlur(3 * SS))
    im.alpha_composite(glow)
    d = ImageDraw.Draw(im)
    # deep blue & wine dress, glass shard skirt
    d.polygon([(22 * SS, 36 * SS), (42 * SS, 36 * SS), (50 * SS, 60 * SS), (14 * SS, 60 * SS)],
              fill=(36, 52, 100, 255), outline=(20, 26, 60, 255))
    d.polygon([(20 * SS, 50 * SS), (26 * SS, 56 * SS), (22 * SS, 60 * SS)], fill=(180, 230, 250, 200))
    d.polygon([(44 * SS, 50 * SS), (38 * SS, 56 * SS), (42 * SS, 60 * SS)], fill=(180, 230, 250, 200))
    d.polygon([(22 * SS, 22 * SS), (42 * SS, 22 * SS), (42 * SS, 38 * SS), (22 * SS, 38 * SS)],
              fill=(130, 36, 52, 255), outline=(60, 20, 30, 200))
    d.rectangle([20 * SS, 39 * SS, 44 * SS, 41 * SS], fill=(214, 164, 74, 255))
    # porcelain head
    d.ellipse([24 * SS, 8 * SS, 40 * SS, 24 * SS], fill=(255, 244, 236, 255), outline=(120, 100, 110, 255))
    d.chord([21 * SS, 4 * SS, 43 * SS, 22 * SS], 180, 360, fill=(60, 50, 70, 255))
    d.rectangle([20 * SS, 12 * SS, 24 * SS, 29 * SS], fill=(60, 50, 70, 255))
    d.rectangle([40 * SS, 12 * SS, 44 * SS, 29 * SS], fill=(60, 50, 70, 255))
    # glass shard hairpin
    d.polygon([(38 * SS, 4 * SS), (46 * SS, 8 * SS), (40 * SS, 12 * SS)], fill=(180, 230, 250, 230))
    d.ellipse([27 * SS, 14 * SS, 29 * SS, 17 * SS], fill=(60, 40, 60, 255))
    d.ellipse([35 * SS, 14 * SS, 37 * SS, 17 * SS], fill=(60, 40, 60, 255))
    im = im.resize((64, 64), Image.LANCZOS)
    save(im, "enemies/ruri.png")


make_butterfly()
make_doll()
make_ruri()
print("done")
