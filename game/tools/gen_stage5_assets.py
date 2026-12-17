"""Generate placeholder art for Stage 5 (old talisman, dark fire, 灯守)."""
from PIL import Image, ImageDraw, ImageFilter
import os

ROOT = r"D:\Project\Github\类Touhou弹幕游戏\game\TSLSR"
SS = 4


def save(img, rel):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    img.save(p)
    print(p)


def make_talisman():
    W = 32 * SS
    im = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle([8 * SS, 4 * SS, 24 * SS, 28 * SS], fill=(230, 214, 150, 255), outline=(120, 100, 50, 255), width=SS)
    for i in range(4):
        d.rectangle([11 * SS, (9 + i * 4) * SS, (21 - i) * SS, (10 + i * 4) * SS], fill=(70, 60, 40, 255))
    d.ellipse([12 * SS, 14 * SS, 14 * SS, 17 * SS], fill=(50, 40, 30, 255))
    d.ellipse([18 * SS, 14 * SS, 20 * SS, 17 * SS], fill=(50, 40, 30, 255))
    im = im.resize((32, 32), Image.LANCZOS)
    save(im, "enemies/talisman.png")


def make_darkfire():
    W = 48 * SS
    im = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    glow = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([8 * SS, 8 * SS, 40 * SS, 42 * SS], fill=(70, 150, 200, 90))
    glow = glow.filter(ImageFilter.GaussianBlur(3 * SS))
    im.alpha_composite(glow)
    d = ImageDraw.Draw(im)
    d.polygon([(24 * SS, 5 * SS), (36 * SS, 24 * SS), (31 * SS, 38 * SS), (17 * SS, 38 * SS), (12 * SS, 24 * SS)],
              fill=(70, 150, 200, 255), outline=(30, 70, 110, 255))
    d.polygon([(24 * SS, 15 * SS), (29 * SS, 27 * SS), (24 * SS, 35 * SS), (19 * SS, 27 * SS)],
              fill=(20, 40, 70, 255))
    d.ellipse([18 * SS, 22 * SS, 21 * SS, 26 * SS], fill=(200, 230, 255, 255))
    d.ellipse([27 * SS, 22 * SS, 30 * SS, 26 * SS], fill=(200, 230, 255, 255))
    im = im.resize((48, 48), Image.LANCZOS)
    save(im, "enemies/darkfire.png")


def make_tomori():
    W = 64 * SS
    im = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    glow = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([10 * SS, 10 * SS, 54 * SS, 56 * SS], fill=(240, 200, 130, 70))
    glow = glow.filter(ImageFilter.GaussianBlur(3 * SS))
    im.alpha_composite(glow)
    d = ImageDraw.Draw(im)
    # faded shrine maiden outfit
    d.polygon([(22 * SS, 36 * SS), (42 * SS, 36 * SS), (50 * SS, 60 * SS), (14 * SS, 60 * SS)],
              fill=(232, 226, 210, 255), outline=(120, 110, 96, 255))
    d.polygon([(22 * SS, 22 * SS), (42 * SS, 22 * SS), (42 * SS, 38 * SS), (22 * SS, 38 * SS)],
              fill=(246, 240, 228, 255), outline=(140, 120, 100, 200))
    d.rectangle([20 * SS, 38 * SS, 44 * SS, 41 * SS], fill=(190, 60, 60, 255))
    # head & faded hair
    d.ellipse([24 * SS, 8 * SS, 40 * SS, 24 * SS], fill=(255, 238, 220, 255), outline=(100, 80, 70, 255))
    d.chord([21 * SS, 4 * SS, 43 * SS, 22 * SS], 180, 360, fill=(150, 140, 160, 255))
    d.rectangle([20 * SS, 12 * SS, 24 * SS, 32 * SS], fill=(150, 140, 160, 255))
    d.rectangle([40 * SS, 12 * SS, 44 * SS, 32 * SS], fill=(150, 140, 160, 255))
    # old lantern halo
    d.ellipse([28 * SS, 2 * SS, 36 * SS, 10 * SS], fill=(240, 190, 90, 255), outline=(120, 80, 30, 255), width=SS)
    d.ellipse([27 * SS, 14 * SS, 29 * SS, 17 * SS], fill=(70, 50, 50, 255))
    d.ellipse([35 * SS, 14 * SS, 37 * SS, 17 * SS], fill=(70, 50, 50, 255))
    im = im.resize((64, 64), Image.LANCZOS)
    save(im, "enemies/tomori.png")


make_talisman()
make_darkfire()
make_tomori()
print("done")
