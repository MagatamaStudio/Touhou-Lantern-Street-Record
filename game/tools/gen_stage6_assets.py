"""Generate placeholder art for Stage 6 (street shadow, neon grass, 长明)."""
from PIL import Image, ImageDraw, ImageFilter
import os

ROOT = r"D:\Project\Github\类Touhou弹幕游戏\game\TSLSR"
SS = 4


def save(img, rel):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    img.save(p)
    print(p)


def make_shadow():
    W = 32 * SS
    im = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    glow = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([4 * SS, 4 * SS, 28 * SS, 28 * SS], fill=(250, 200, 120, 80))
    glow = glow.filter(ImageFilter.GaussianBlur(2 * SS))
    im.alpha_composite(glow)
    d = ImageDraw.Draw(im)
    d.ellipse([7 * SS, 5 * SS, 25 * SS, 27 * SS], fill=(16, 14, 22, 255))
    d.polygon([(8 * SS, 22 * SS), (24 * SS, 22 * SS), (28 * SS, 29 * SS), (4 * SS, 29 * SS)],
              fill=(16, 14, 22, 255))
    d.ellipse([11 * SS, 12 * SS, 14 * SS, 16 * SS], fill=(250, 250, 250, 255))
    d.ellipse([18 * SS, 12 * SS, 21 * SS, 16 * SS], fill=(250, 250, 250, 255))
    im = im.resize((32, 32), Image.LANCZOS)
    save(im, "enemies/streetshadow.png")


def make_neongrass():
    W = 48 * SS
    im = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    glow = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([6 * SS, 6 * SS, 42 * SS, 42 * SS], fill=(240, 120, 150, 70))
    glow = glow.filter(ImageFilter.GaussianBlur(3 * SS))
    im.alpha_composite(glow)
    d = ImageDraw.Draw(im)
    for k in range(6):
        ang = k * 60.0
        import math
        a = math.radians(ang)
        x2 = 24 * SS + 16 * SS * math.cos(a)
        y2 = 24 * SS + 16 * SS * math.sin(a)
        d.line([(24 * SS, 24 * SS), (x2, y2)], fill=(230, 90, 120, 255), width=2 * SS)
        col = (250, 220, 120, 255) if k % 2 == 0 else (90, 220, 240, 255)
        d.ellipse([x2 - 3 * SS, y2 - 3 * SS, x2 + 3 * SS, y2 + 3 * SS], fill=col)
    d.ellipse([19 * SS, 19 * SS, 29 * SS, 29 * SS], fill=(255, 240, 180, 255), outline=(120, 60, 70, 255), width=SS)
    im = im.resize((48, 48), Image.LANCZOS)
    save(im, "enemies/neongrass.png")


def make_nagaaki():
    W = 64 * SS
    im = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    glow = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([8 * SS, 8 * SS, 56 * SS, 56 * SS], fill=(250, 200, 110, 80))
    glow = glow.filter(ImageFilter.GaussianBlur(3 * SS))
    im.alpha_composite(glow)
    d = ImageDraw.Draw(im)
    # deep purple cloak with warm gold trim
    d.polygon([(22 * SS, 34 * SS), (42 * SS, 34 * SS), (50 * SS, 60 * SS), (14 * SS, 60 * SS)],
              fill=(70, 40, 90, 255), outline=(36, 20, 50, 255))
    d.polygon([(22 * SS, 22 * SS), (42 * SS, 22 * SS), (42 * SS, 38 * SS), (22 * SS, 38 * SS)],
              fill=(96, 56, 120, 255), outline=(36, 20, 50, 200))
    d.rectangle([20 * SS, 38 * SS, 44 * SS, 41 * SS], fill=(240, 196, 90, 255))
    d.ellipse([30 * SS, 42 * SS, 34 * SS, 46 * SS], fill=(250, 220, 120, 255))
    # head
    d.ellipse([24 * SS, 8 * SS, 40 * SS, 24 * SS], fill=(255, 236, 214, 255), outline=(80, 50, 50, 255))
    d.chord([21 * SS, 2 * SS, 43 * SS, 22 * SS], 180, 360, fill=(40, 30, 50, 255))
    d.rectangle([20 * SS, 12 * SS, 24 * SS, 32 * SS], fill=(40, 30, 50, 255))
    d.rectangle([40 * SS, 12 * SS, 44 * SS, 32 * SS], fill=(40, 30, 50, 255))
    # lamp ornament
    d.ellipse([29 * SS, 0, 35 * SS, 7 * SS], fill=(250, 200, 90, 255), outline=(120, 70, 20, 255), width=SS)
    d.ellipse([27 * SS, 14 * SS, 29 * SS, 17 * SS], fill=(40, 30, 40, 255))
    d.ellipse([35 * SS, 14 * SS, 37 * SS, 17 * SS], fill=(40, 30, 40, 255))
    im = im.resize((64, 64), Image.LANCZOS)
    save(im, "enemies/nagaaki.png")


make_shadow()
make_neongrass()
make_nagaaki()
print("done")
