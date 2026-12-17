"""Generate placeholder art for Stage 4 (typebug, gear mouse, 铅子)."""
from PIL import Image, ImageDraw, ImageFilter
import os

ROOT = r"D:\Project\Github\类Touhou弹幕游戏\game\TSLSR"
SS = 4


def save(img, rel):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    img.save(p)
    print(p)


def make_typebug():
    W = 32 * SS
    im = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for r in range(2):
        for c in range(2):
            x = 6 + c * 11
            y = 8 + r * 10
            d.rectangle([x * SS, y * SS, (x + 9) * SS, (y + 8) * SS],
                        fill=(90, 86, 80, 255), outline=(40, 38, 36, 255), width=SS)
    d.rectangle([9 * SS, 9 * SS, 13 * SS, 10 * SS], fill=(230, 210, 150, 255))
    d.rectangle([20 * SS, 19 * SS, 24 * SS, 20 * SS], fill=(230, 210, 150, 255))
    d.ellipse([9 * SS, 14 * SS, 12 * SS, 17 * SS], fill=(250, 220, 160, 255))
    d.ellipse([20 * SS, 14 * SS, 23 * SS, 17 * SS], fill=(250, 220, 160, 255))
    im = im.resize((32, 32), Image.LANCZOS)
    save(im, "enemies/typebug.png")


def make_gearmouse():
    W = 48 * SS
    im = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    # gear body
    d.ellipse([10 * SS, 14 * SS, 34 * SS, 38 * SS], fill=(120, 116, 110, 255), outline=(50, 48, 46, 255), width=2 * SS)
    d.ellipse([16 * SS, 20 * SS, 28 * SS, 32 * SS], fill=(70, 68, 64, 255))
    d.ellipse([20 * SS, 24 * SS, 24 * SS, 28 * SS], fill=(220, 200, 150, 255))
    # ears & tail
    d.ellipse([8 * SS, 8 * SS, 18 * SS, 18 * SS], fill=(140, 134, 126, 255))
    d.ellipse([26 * SS, 8 * SS, 36 * SS, 18 * SS], fill=(140, 134, 126, 255))
    d.line([(38 * SS, 34 * SS), (46 * SS, 24 * SS)], fill=(70, 68, 64, 255), width=2 * SS)
    # eyes
    d.ellipse([16 * SS, 14 * SS, 19 * SS, 17 * SS], fill=(30, 30, 30, 255))
    d.ellipse([25 * SS, 14 * SS, 28 * SS, 17 * SS], fill=(30, 30, 30, 255))
    im = im.resize((48, 48), Image.LANCZOS)
    save(im, "enemies/gearmouse.png")


def make_rudko():
    W = 64 * SS
    im = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    glow = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([10 * SS, 12 * SS, 54 * SS, 56 * SS], fill=(230, 210, 150, 70))
    glow = glow.filter(ImageFilter.GaussianBlur(3 * SS))
    im.alpha_composite(glow)
    d = ImageDraw.Draw(im)
    # ink-stained apron/newsprint skirt
    d.polygon([(22 * SS, 36 * SS), (42 * SS, 36 * SS), (49 * SS, 60 * SS), (15 * SS, 60 * SS)],
              fill=(236, 228, 206, 255), outline=(80, 74, 64, 255))
    ascent_h = [0]
    for i in range(5):
        d.rectangle([(20 + i * 5) * SS, 44 * SS, (22 + i * 5) * SS, 56 * SS], fill=(70, 68, 66, 255))
    d.polygon([(22 * SS, 22 * SS), (42 * SS, 22 * SS), (42 * SS, 38 * SS), (22 * SS, 38 * SS)],
              fill=(60, 62, 70, 255), outline=(30, 30, 34, 200))
    # ink hands
    d.ellipse([12 * SS, 32 * SS, 20 * SS, 40 * SS], fill=(40, 40, 48, 255))
    d.ellipse([44 * SS, 32 * SS, 52 * SS, 40 * SS], fill=(40, 40, 48, 255))
    # head & lead-type hair ornaments
    d.ellipse([24 * SS, 8 * SS, 40 * SS, 24 * SS], fill=(255, 232, 210, 255), outline=(80, 50, 40, 255))
    d.chord([21 * SS, 4 * SS, 43 * SS, 22 * SS], 180, 360, fill=(44, 44, 52, 255))
    d.rectangle([20 * SS, 12 * SS, 24 * SS, 29 * SS], fill=(44, 44, 52, 255))
    d.rectangle([40 * SS, 12 * SS, 44 * SS, 29 * SS], fill=(44, 44, 52, 255))
    d.rectangle([30 * SS, 0, 34 * SS, 8 * SS], fill=(90, 86, 80, 255))
    d.ellipse([27 * SS, 14 * SS, 29 * SS, 17 * SS], fill=(40, 30, 40, 255))
    d.ellipse([35 * SS, 14 * SS, 37 * SS, 17 * SS], fill=(40, 30, 40, 255))
    im = im.resize((64, 64), Image.LANCZOS)
    save(im, "enemies/rudko.png")


make_typebug()
make_gearmouse()
make_rudko()
print("done")
