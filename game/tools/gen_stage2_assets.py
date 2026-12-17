"""Generate placeholder art for Stage 2 (ticket spirit, bell bug, Suzuno)."""
from PIL import Image, ImageDraw, ImageFilter
import os

ROOT = r"D:\Project\Github\类Touhou弹幕游戏\game\TSLSR"
SS = 4


def save(img, rel):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    img.save(p)
    print(p)


def make_ticket():
    W = 32 * SS
    im = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    # folded ticket: two panels
    d.polygon([(5 * SS, 8 * SS), (17 * SS, 6 * SS), (17 * SS, 26 * SS), (5 * SS, 24 * SS)],
              fill=(250, 246, 235, 255), outline=(150, 130, 100, 255))
    d.polygon([(17 * SS, 6 * SS), (27 * SS, 10 * SS), (27 * SS, 24 * SS), (17 * SS, 26 * SS)],
              fill=(236, 226, 200, 255), outline=(150, 130, 100, 255))
    # punch holes on corner
    d.ellipse([8 * SS, 10 * SS, 11 * SS, 13 * SS], fill=(60, 50, 50, 255))
    d.ellipse([20 * SS, 10 * SS, 23 * SS, 13 * SS], fill=(120, 100, 90, 255))
    # text lines
    d.rectangle([8 * SS, 16 * SS, 15 * SS, 17 * SS], fill=(150, 130, 100, 255))
    d.rectangle([9 * SS, 19 * SS, 14 * SS, 20 * SS], fill=(150, 130, 100, 255))
    # eyes
    d.ellipse([9 * SS, 13 * SS, 11 * SS, 15 * SS], fill=(40, 30, 30, 255))
    d.ellipse([13 * SS, 13 * SS, 15 * SS, 15 * SS], fill=(40, 30, 30, 255))
    im = im.resize((32, 32), Image.LANCZOS)
    save(im, "enemies/ticket.png")


def make_bell():
    W = 48 * SS
    im = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    glow = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([8 * SS, 10 * SS, 40 * SS, 40 * SS], fill=(240, 190, 80, 80))
    glow = glow.filter(ImageFilter.GaussianBlur(3 * SS))
    im.alpha_composite(glow)
    d = ImageDraw.Draw(im)
    # wings
    d.polygon([(10 * SS, 14 * SS), (2 * SS, 6 * SS), (14 * SS, 10 * SS)], fill=(220, 240, 250, 170))
    d.polygon([(38 * SS, 14 * SS), (46 * SS, 6 * SS), (34 * SS, 10 * SS)], fill=(220, 240, 250, 170))
    # bell body
    d.ellipse([13 * SS, 12 * SS, 35 * SS, 36 * SS], fill=(214, 164, 74, 255), outline=(100, 70, 30, 255), width=2 * SS)
    d.ellipse([18 * SS, 17 * SS, 30 * SS, 31 * SS], fill=(245, 214, 130, 255))
    d.rectangle([22 * SS, 8 * SS, 26 * SS, 13 * SS], fill=(120, 80, 40, 255))
    d.ellipse([22 * SS, 34 * SS, 26 * SS, 38 * SS], fill=(90, 60, 30, 255))
    # slit + eyes
    d.rectangle([18 * SS, 33 * SS, 30 * SS, 34 * SS], fill=(100, 70, 30, 255))
    d.ellipse([19 * SS, 20 * SS, 22 * SS, 24 * SS], fill=(60, 40, 30, 255))
    d.ellipse([26 * SS, 20 * SS, 29 * SS, 24 * SS], fill=(60, 40, 30, 255))
    im = im.resize((48, 48), Image.LANCZOS)
    save(im, "enemies/bell.png")


def make_suzuno():
    W = 64 * SS
    im = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    # glow
    glow = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([10 * SS, 12 * SS, 54 * SS, 56 * SS], fill=(240, 200, 90, 70))
    glow = glow.filter(ImageFilter.GaussianBlur(3 * SS))
    im.alpha_composite(glow)
    d = ImageDraw.Draw(im)
    # station uniform (dark blue) skirt + body
    d.polygon([(22 * SS, 36 * SS), (42 * SS, 36 * SS), (48 * SS, 60 * SS), (16 * SS, 60 * SS)],
              fill=(38, 52, 86, 255), outline=(20, 26, 44, 255))
    d.polygon([(22 * SS, 22 * SS), (42 * SS, 22 * SS), (42 * SS, 40 * SS), (22 * SS, 40 * SS)],
              fill=(50, 66, 104, 255), outline=(20, 26, 44, 200))
    # gold buttons & belt
    d.rectangle([31 * SS, 26 * SS, 33 * SS, 28 * SS], fill=(230, 190, 90, 255))
    d.rectangle([31 * SS, 32 * SS, 33 * SS, 34 * SS], fill=(230, 190, 90, 255))
    d.rectangle([20 * SS, 39 * SS, 44 * SS, 42 * SS], fill=(214, 164, 74, 255))
    # head
    d.ellipse([24 * SS, 9 * SS, 40 * SS, 25 * SS], fill=(255, 228, 204, 255), outline=(80, 50, 40, 255))
    # hair (brown)
    d.chord([21 * SS, 5 * SS, 43 * SS, 24 * SS], 180, 360, fill=(120, 80, 50, 255))
    d.rectangle([20 * SS, 13 * SS, 24 * SS, 30 * SS], fill=(120, 80, 50, 255))
    d.rectangle([40 * SS, 13 * SS, 44 * SS, 30 * SS], fill=(120, 80, 50, 255))
    # bell cap
    d.ellipse([22 * SS, 1 * SS, 42 * SS, 11 * SS], fill=(214, 164, 74, 255), outline=(100, 70, 30, 255), width=SS)
    d.ellipse([30 * SS, 0, 34 * SS, 3 * SS], fill=(120, 80, 40, 255))
    # clock dial on chest
    d.ellipse([29 * SS, 43 * SS, 37 * SS, 51 * SS], fill=(250, 246, 235, 255), outline=(100, 70, 30, 255), width=SS)
    d.line([(33 * SS, 47 * SS), (33 * SS, 44 * SS)], fill=(60, 40, 30, 255), width=SS)
    d.line([(33 * SS, 47 * SS), (36 * SS, 47 * SS)], fill=(60, 40, 30, 255), width=SS)
    # eyes
    d.ellipse([28 * SS, 15 * SS, 30 * SS, 18 * SS], fill=(50, 30, 30, 255))
    d.ellipse([35 * SS, 15 * SS, 37 * SS, 18 * SS], fill=(50, 30, 30, 255))
    im = im.resize((64, 64), Image.LANCZOS)
    save(im, "enemies/suzuno.png")


make_ticket()
make_bell()
make_suzuno()
print("done")
