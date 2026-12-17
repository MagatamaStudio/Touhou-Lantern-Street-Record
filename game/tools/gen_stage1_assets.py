"""Generate placeholder art for Stage 1 (players, enemies, boss, bullets).

These are program-made placeholders, matching the project convention that
all art is generated/replaceable original placeholder material.
"""
from PIL import Image, ImageDraw, ImageFilter
import os
import shutil

ROOT = r"D:\Project\Github\类Touhou弹幕游戏\game\TSLSR"
SS = 4


def save(img, rel):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    img.save(p)
    print(p)


def make_orb(cell_w, cell_h, radius, col):
    W, H = cell_w * SS, cell_h * SS
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    cx, cy, r = W / 2, H / 2, radius * SS
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([cx - r * 1.25, cy - r * 1.25, cx + r * 1.25, cy + r * 1.25], fill=col + (90,))
    glow = glow.filter(ImageFilter.GaussianBlur(SS * 1.2))
    im.alpha_composite(glow)
    d = ImageDraw.Draw(im)
    edge = tuple(min(255, c + 70) for c in col)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col + (255,), outline=edge + (255,), width=max(1, SS // 2))
    hr = r * 0.45
    d.ellipse([cx - r * 0.5 - hr * 0.5, cy - r * 0.5 - hr * 0.5,
               cx - r * 0.5 + hr * 0.5, cy - r * 0.5 + hr * 0.5], fill=(255, 255, 255, 200))
    return im.resize((cell_w, cell_h), Image.LANCZOS)


# ---------------- bullet sheet ----------------
sheet = Image.new("RGBA", (128, 32), (0, 0, 0, 0))
cells = [
    ((0, 0, 16, 16), 3, (230, 70, 50)),
    ((16, 0, 32, 16), 3, (255, 190, 80)),
    ((32, 0, 48, 16), 5, (235, 60, 45)),
    ((48, 0, 72, 24), 8, (246, 244, 255)),
    ((72, 0, 88, 16), 4, (230, 70, 50)),
    ((88, 0, 104, 16), 3, (90, 200, 235)),
    ((104, 0, 120, 16), 3, (246, 244, 255)),   # id 7: 白小玉（2 面用）
]
for (rect, rad, col) in cells:
    x0, y0, x1, y1 = rect
    orb = make_orb(x1 - x0, y1 - y0, rad, col)
    sheet.alpha_composite(orb, (x0, y0))
save(sheet, "shots/stage1_bullet.png")


def make_bullet_shotdata():
    lines = ["#UserShotData", "", 'shot_image = "./stage1_bullet.png"', ""]
    for (rect, rad, _col) in cells:
        lines += [
            "ShotData{",
            "    id = %d" % (cells.index((rect, rad, _col)) + 1),
            "    rect = (%d, %d, %d, %d)" % rect,
            "    render = ALPHA",
            "    alpha = 255",
            "    collision = %d" % rad,
            "}",
            "",
        ]
    p = os.path.join(ROOT, "shots", "stage1_shotdata.txt")
    with open(p, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(p)


make_bullet_shotdata()


# ---------------- enemies ----------------
def make_wick():
    W = 32 * SS
    im = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    glow = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([7 * SS, 6 * SS, 25 * SS, 27 * SS], fill=(255, 140, 50, 90))
    glow = glow.filter(ImageFilter.GaussianBlur(2 * SS))
    im.alpha_composite(glow)
    d = ImageDraw.Draw(im)
    d.ellipse([10 * SS, 8 * SS, 22 * SS, 24 * SS], fill=(235, 95, 50, 255))
    d.ellipse([12 * SS, 11 * SS, 20 * SS, 21 * SS], fill=(255, 205, 110, 255))
    d.polygon([(16 * SS, 2 * SS), (21 * SS, 12 * SS), (11 * SS, 12 * SS)], fill=(255, 160, 60, 255))
    d.ellipse([13 * SS, 14 * SS, 15 * SS, 16 * SS], fill=(60, 30, 30, 255))
    d.ellipse([17 * SS, 14 * SS, 19 * SS, 16 * SS], fill=(60, 30, 30, 255))
    im = im.resize((32, 32), Image.LANCZOS)
    save(im, "enemies/wick.png")


def make_lantern():
    W, H = 48 * SS, 48 * SS
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([5 * SS, 5 * SS, 43 * SS, 43 * SS], fill=(255, 155, 60, 80))
    glow = glow.filter(ImageFilter.GaussianBlur(3 * SS))
    im.alpha_composite(glow)
    d = ImageDraw.Draw(im)
    d.ellipse([10 * SS, 9 * SS, 38 * SS, 38 * SS], fill=(235, 100, 55, 255), outline=(90, 40, 30, 255), width=2 * SS)
    d.ellipse([15 * SS, 14 * SS, 33 * SS, 34 * SS], fill=(255, 200, 90, 255))
    d.ellipse([19 * SS, 19 * SS, 29 * SS, 30 * SS], fill=(255, 245, 200, 255))
    d.rectangle([15 * SS, 5 * SS, 33 * SS, 10 * SS], fill=(80, 40, 32, 255))
    d.rectangle([16 * SS, 37 * SS, 32 * SS, 42 * SS], fill=(80, 40, 32, 255))
    d.ellipse([17 * SS, 20 * SS, 22 * SS, 26 * SS], fill=(60, 30, 30, 255))
    d.ellipse([26 * SS, 20 * SS, 31 * SS, 26 * SS], fill=(60, 30, 30, 255))
    im = im.resize((48, 48), Image.LANCZOS)
    save(im, "enemies/lantern.png")


def make_akato():
    W, H = 64 * SS, 64 * SS
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    cx, cy = 32 * SS, 34 * SS
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([cx - 28 * SS, cy - 27 * SS, cx + 28 * SS, cy + 25 * SS], fill=(255, 150, 50, 80))
    glow = glow.filter(ImageFilter.GaussianBlur(3 * SS))
    im.alpha_composite(glow)
    d = ImageDraw.Draw(im)
    d.ellipse([cx - 18 * SS, cy - 20 * SS, cx + 18 * SS, cy + 20 * SS], fill=(230, 95, 50, 255), outline=(90, 35, 25, 255), width=2 * SS)
    d.ellipse([cx - 12 * SS, cy - 15 * SS, cx + 12 * SS, cy + 15 * SS], fill=(255, 196, 86, 255))
    d.ellipse([cx - 8 * SS, cy - 9 * SS, cx + 8 * SS, cy + 9 * SS], fill=(255, 248, 210, 255))
    d.rectangle([cx - 12 * SS, cy - 25 * SS, cx + 12 * SS, cy - 20 * SS], fill=(80, 40, 32, 255))
    d.rectangle([cx - 10 * SS, cy + 20 * SS, cx + 10 * SS, cy + 25 * SS], fill=(80, 40, 32, 255))
    # little wick flame on top
    d.polygon([(cx, cy - 37 * SS), (cx + 6 * SS, cy - 26 * SS), (cx - 6 * SS, cy - 26 * SS)], fill=(255, 150, 60, 255))
    d.ellipse([cx - 8 * SS, cy - 3 * SS, cx - 3 * SS, cy + 3 * SS], fill=(60, 30, 30, 255))
    d.ellipse([cx + 3 * SS, cy - 3 * SS, cx + 8 * SS, cy + 3 * SS], fill=(60, 30, 30, 255))
    d.arc([cx - 5 * SS, cy + 4 * SS, cx + 5 * SS, cy + 11 * SS], 20, 160, fill=(100, 40, 30, 255), width=SS)
    im = im.resize((64, 64), Image.LANCZOS)
    save(im, "enemies/akato.png")


make_wick()
make_lantern()
make_akato()


# ---------------- players ----------------
def draw_char(dress, shirt, hair, bow, hat):
    W = 64 * SS
    im = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse([12 * SS, 51 * SS, 52 * SS, 62 * SS], fill=(0, 0, 0, 60))
    d.polygon([(23 * SS, 35 * SS), (41 * SS, 35 * SS), (48 * SS, 59 * SS), (16 * SS, 59 * SS)], fill=dress + (255,), outline=(70, 25, 25, 255))
    d.polygon([(22 * SS, 20 * SS), (42 * SS, 20 * SS), (41 * SS, 38 * SS), (23 * SS, 38 * SS)], fill=shirt + (255,), outline=(90, 70, 60, 200))
    d.polygon([(8 * SS, 22 * SS), (22 * SS, 20 * SS), (25 * SS, 35 * SS), (11 * SS, 36 * SS)], fill=shirt + (255,), outline=(90, 70, 60, 200))
    d.polygon([(42 * SS, 20 * SS), (56 * SS, 22 * SS), (53 * SS, 36 * SS), (39 * SS, 35 * SS)], fill=shirt + (255,), outline=(90, 70, 60, 200))
    d.rectangle([20 * SS, 33 * SS, 44 * SS, 36 * SS], fill=bow + (255,))
    d.ellipse([23 * SS, 7 * SS, 41 * SS, 24 * SS], fill=(255, 224, 196, 255), outline=(80, 50, 40, 255))
    d.chord([21 * SS, 4 * SS, 43 * SS, 22 * SS], 180, 360, fill=hair + (255,))
    d.rectangle([20 * SS, 12 * SS, 24 * SS, 29 * SS], fill=hair + (255,))
    d.rectangle([40 * SS, 12 * SS, 44 * SS, 29 * SS], fill=hair + (255,))
    d.polygon([(18 * SS, 5 * SS), (32 * SS, 10 * SS), (18 * SS, 15 * SS)], fill=bow + (255,), outline=(70, 20, 20, 255))
    d.polygon([(46 * SS, 5 * SS), (32 * SS, 10 * SS), (46 * SS, 15 * SS)], fill=bow + (255,), outline=(70, 20, 20, 255))
    d.ellipse([29 * SS, 7 * SS, 35 * SS, 13 * SS], fill=bow + (255,))
    d.ellipse([27 * SS, 14 * SS, 29 * SS, 16 * SS], fill=(50, 30, 30, 255))
    d.ellipse([35 * SS, 14 * SS, 37 * SS, 16 * SS], fill=(50, 30, 30, 255))
    if hat == "witch":
        d.polygon([(10 * SS, 9 * SS), (32 * SS, -6 * SS), (54 * SS, 9 * SS)], fill=(28, 24, 30, 255))
        d.ellipse([8 * SS, 5 * SS, 56 * SS, 15 * SS], fill=(28, 24, 30, 255))
        d.rectangle([20 * SS, 6 * SS, 44 * SS, 9 * SS], fill=(245, 242, 232, 255))
    elif hat == "tokin":
        d.rectangle([20 * SS, 4 * SS, 44 * SS, 8 * SS], fill=(190, 45, 40, 255))
        d.rectangle([28 * SS, -2 * SS, 36 * SS, 6 * SS], fill=(190, 45, 40, 255))
    return im.resize((64, 64), Image.LANCZOS)


def make_shot_sheet(path, cells_):
    sheet = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
    for rect, painter in cells_:
        x0, y0, x1, y1 = rect
        cell = Image.new("RGBA", (x1 - x0, y1 - y0), (0, 0, 0, 0))
        d = ImageDraw.Draw(cell)
        painter(d, x1 - x0, y1 - y0)
        sheet.alpha_composite(cell, (x0, y0))
    save(sheet, path)


def star_painter(d, w, h):
    import math
    pts = []
    cx, cy = w / 2, h / 2
    for i in range(10):
        r = (w / 2 - 1) if i % 2 == 0 else (w / 4)
        a = math.radians(i * 36 - 90)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.polygon(pts, fill=(255, 236, 170, 255), outline=(214, 164, 74, 255))
    d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=(255, 255, 255, 255))


def laser_painter(d, w, h):
    d.rectangle([w / 2 - 4, 0, w / 2 + 4, h], fill=(190, 60, 220, 255))
    d.rectangle([w / 2 - 2, 0, w / 2 + 2, h], fill=(255, 230, 255, 255))


def wind_painter(d, w, h):
    d.polygon([(w / 2, 1), (w - 3, h * 0.35), (w / 2, h - 1), (3, h * 0.65)], fill=(160, 235, 220, 255), outline=(70, 160, 150, 255))
    d.line([(w / 2, 3), (w / 2, h - 3)], fill=(240, 255, 250, 255), width=2)


def paper_painter(d, w, h):
    d.rectangle([1, 1, w - 2, h - 2], fill=(250, 246, 235, 255), outline=(160, 160, 150, 255))
    d.rectangle([2, int(h * 0.30), w - 2, int(h * 0.30) + 1], fill=(80, 80, 90, 255))
    d.rectangle([2, int(h * 0.55), w - 3, int(h * 0.55) + 1], fill=(80, 80, 90, 255))


def make_select(sprite_path, name, out_rel, accent):
    im = Image.new("RGBA", (256, 256), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([8, 8, 248, 248], radius=16, fill=(25, 25, 38, 235), outline=accent + (255,), width=3)
    d.ellipse([20, 20, 90, 90], fill=accent + (170,))
    d.ellipse([170, 172, 236, 238], fill=(245, 242, 232, 190), outline=accent + (255,), width=3)
    sprite = Image.open(sprite_path).convert("RGBA").resize((160, 160), Image.LANCZOS)
    im.alpha_composite(sprite, (48, 32))
    d.rectangle([40, 208, 216, 240], fill=(12, 13, 24, 220), outline=accent + (255,), width=2)
    d.text((128, 224), name, fill=(247, 243, 232, 255), anchor="mm")
    save(im, out_rel)


# Reimu: reuse the existing test-sprite assets, add a clean select card.
src_player = os.path.join(ROOT, "players", "TSLSR_Reimu")
dst_player = os.path.join(ROOT, "players", "TSLSR_Reimu")
os.makedirs(dst_player, exist_ok=True)
shutil.copyfile(os.path.join(src_player, "reimu_test.png"), os.path.join(dst_player, "reimu_test.png"))
make_select(os.path.join(dst_player, "reimu_test.png"), "Reimu", "players/TSLSR_Reimu/reimu_select.png", (214, 164, 74))


def ofuda_painter(d, w, h):
    d.rectangle([0, 0, w - 1, h - 1], fill=(250, 246, 236, 255), outline=(214, 164, 74, 255))
    d.rectangle([1, 2, w - 2, 3], fill=(190, 45, 40, 255))
    d.rectangle([1, 5, w - 3, 6], fill=(190, 45, 40, 200))


def orb_painter(d, w, h):
    cx, cy = w / 2.0, h / 2.0
    r = w / 2.0 - 1
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 248, 228, 255), outline=(190, 45, 40, 255))
    d.ellipse([cx - r * 0.45, cy - r * 0.45, cx + r * 0.45, cy + r * 0.45], fill=(190, 45, 40, 255))


make_shot_sheet("players/TSLSR_Reimu/reimu_shot.png",
                [((0, 0, 6, 12), ofuda_painter), ((8, 0, 20, 12), orb_painter)])


def make_hitbox():
    # 判定点贴图：优先用 EoSD focus-only hitbox patch/hitbox.png（64x64）；
    # 没有时生成 16x16 占位点。
    ph = os.path.join(ROOT, "..", "..", "EoSD focus-only hitbox patch", "hitbox.png")
    if os.path.exists(ph):
        shutil.copyfile(ph, os.path.join(ROOT, "players", "TSLSR_Reimu", "reimu_hitbox.png"))
        shutil.copyfile(ph, os.path.join(ROOT, "players", "TSLSR_Marisa", "marisa_hitbox.png"))
        shutil.copyfile(ph, os.path.join(ROOT, "players", "TSLSR_Aya", "aya_hitbox.png"))
        return
    hs = 16 * SS
    im = Image.new("RGBA", (hs, hs), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse([1 * SS, 1 * SS, 15 * SS, 15 * SS], fill=(255, 255, 255, 255))
    d.ellipse([2 * SS, 2 * SS, 14 * SS, 14 * SS], fill=(232, 80, 70, 255))
    d.ellipse([4 * SS, 4 * SS, 12 * SS, 12 * SS], fill=(255, 246, 238, 255))
    im = im.resize((16, 16), Image.LANCZOS)
    save(im, "players/TSLSR_Reimu/reimu_hitbox.png")


# Marisa
mar_im = draw_char(dress=(42, 36, 48), shirt=(238, 234, 222), hair=(236, 206, 120), bow=(245, 242, 232), hat="witch")
save(mar_im, "players/TSLSR_Marisa/marisa_test.png")
make_select(os.path.join(ROOT, "players", "TSLSR_Marisa", "marisa_test.png"), "Marisa", "players/TSLSR_Marisa/marisa_select.png", (214, 164, 74))
make_shot_sheet("players/TSLSR_Marisa/marisa_shot.png", [((0, 0, 8, 8), star_painter), ((8, 0, 18, 32), laser_painter)])

# Aya
aya_im = draw_char(dress=(40, 38, 46), shirt=(245, 243, 235), hair=(30, 28, 34), bow=(190, 45, 40), hat="tokin")
save(aya_im, "players/TSLSR_Aya/aya_test.png")
make_select(os.path.join(ROOT, "players", "TSLSR_Aya", "aya_test.png"), "Aya", "players/TSLSR_Aya/aya_select.png", (90, 200, 235))
make_shot_sheet("players/TSLSR_Aya/aya_shot.png", [((0, 0, 6, 12), wind_painter), ((8, 0, 18, 12), paper_painter)])

make_hitbox()
shutil.copyfile(os.path.join(ROOT, "players", "TSLSR_Reimu", "reimu_hitbox.png"), os.path.join(ROOT, "players", "TSLSR_Marisa", "marisa_hitbox.png"))
shutil.copyfile(os.path.join(ROOT, "players", "TSLSR_Reimu", "reimu_hitbox.png"), os.path.join(ROOT, "players", "TSLSR_Aya", "aya_hitbox.png"))

print("done")
