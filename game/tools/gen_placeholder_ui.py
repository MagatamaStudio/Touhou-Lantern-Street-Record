from PIL import Image, ImageDraw, ImageFilter
import os

ROOT = r"D:\Project\Github\类Touhou弹幕游戏\game\TSLSR"
PLAYER = os.path.join(ROOT, "players", "TSLSR_Reimu")

# player select art: 640x480
im = Image.new("RGBA", (640, 480), (0, 0, 0, 0))
d = ImageDraw.Draw(im)
d.rectangle([0, 0, 640, 480], fill=(18, 20, 34, 255))
d.rectangle([16, 16, 624, 464], outline=(214, 164, 74, 255), width=3)
d.rectangle([30, 30, 610, 450], outline=(214, 164, 74, 110), width=1)

# light motif
for cx, cy, r, col in [(95, 100, 55, (194, 58, 50, 170)), (545, 370, 85, (245, 242, 232, 90)),
                       (540, 95, 30, (214, 164, 74, 160)), (100, 385, 35, (78, 195, 212, 120))]:
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)

sprite = Image.open(os.path.join(PLAYER, "reimu_test.png")).convert("RGBA")
big = sprite.resize((300, 300), Image.LANCZOS)
im.alpha_composite(big, (170, 78))

# name plate (ASCII to avoid depending on a specific font file)
d.rectangle([190, 370, 450, 420], fill=(12, 13, 24, 220), outline=(214, 164, 74, 255), width=2)
d.text((320, 386), "Reimu Test", fill=(247, 243, 232, 255), anchor="mm")
d.text((320, 406), "TSLSR / PLAYER 01", fill=(214, 164, 74, 255), anchor="mm")

im.save(os.path.join(PLAYER, "reimu_select.png"))
print("select image saved")

# focus hitbox dot: 8x8
ss = 8
im = Image.new("RGBA", (8 * ss, 8 * ss), (0, 0, 0, 0))
d = ImageDraw.Draw(im)
d.ellipse([1 * ss, 1 * ss, 7 * ss, 7 * ss], fill=(255, 255, 255, 255))
d.ellipse([2 * ss, 2 * ss, 6 * ss, 6 * ss], fill=(232, 80, 70, 255))
d.ellipse([3 * ss, 3 * ss, 5 * ss, 5 * ss], fill=(255, 245, 235, 255))
im.resize((8, 8), Image.LANCZOS).save(os.path.join(PLAYER, "reimu_hitbox.png"))
print("hitbox dot saved")
