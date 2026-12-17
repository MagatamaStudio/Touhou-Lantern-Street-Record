# -*- coding: utf-8 -*-
"""Draw TSLSR bullet sprite sheet (128x32, 7 shapes in the ORIGINAL rect coords)
and the spell HUD bar (ui/hudbar.png)."""
from PIL import Image, ImageDraw
import os

ROOT = r"D:\Project\Github\类Touhou弹幕游戏\game\TSLSR"
SS = 4
W = 128 * SS
H = 32 * SS

im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
d = ImageDraw.Draw(im)


def e(cx, cy, rx, ry, fill=None, outline=None, width=0):
    d.ellipse([int((cx - rx) * SS), int((cy - ry) * SS), int((cx + rx) * SS), int((cy + ry) * SS)],
              fill=fill, outline=outline, width=max(1, int(width * SS)))


def orb(cx, cy, r, col, edge, core, core_r):
    e(cx, cy, r + 0.9, r + 0.9, fill=edge)
    e(cx, cy, r, r, fill=col)
    e(cx, cy, r * 0.72, r * 0.72, fill=(255, 255, 255, 235))
    e(cx, cy, core_r, core_r, fill=core)
    e(cx - r * 0.32, cy - r * 0.32, r * 0.18, r * 0.18, fill=(255, 255, 255, 255))


# id1 小赤 (0..16,16)
orb(8, 8, 6.2, (212, 48, 42, 255), (110, 22, 18, 255), (255, 225, 220, 255), 2.9)
# id2 金 (16..32,16)
orb(24, 8, 6.0, (240, 190, 62, 255), (130, 86, 14, 255), (255, 250, 225, 255), 2.7)
# id3 赤中 (32..48,16)
orb(40, 8, 7.3, (196, 36, 38, 255), (96, 14, 16, 255), (255, 240, 230, 255), 3.3)
# id4 白大 (48..72,24)
e(60, 12, 10.8, 10.8, fill=(150, 178, 222, 230))
e(60, 12, 9.8, 9.8, fill=(232, 242, 255, 225))
e(60, 12, 6.0, 6.0, fill=(255, 255, 255, 245))
e(60, 12, 3.4, 3.4, fill=(200, 225, 255, 235))
e(47.5, 12, 0.8, 6.0, fill=(255, 255, 255, 200))
e(72.5 - 13, 12, 0.8, 6.0, fill=(255, 255, 255, 200))
e(60, 3.0, 6.0, 0.8, fill=(255, 255, 255, 200))
e(60, 21.0, 6.0, 0.8, fill=(255, 255, 255, 200))
# id5 赤四角星 (72..88,16)
cx, cy = 80, 8
pts = [(cx, cy - 7.2), (cx + 2.4, cy - 2.4), (cx + 7.2, cy), (cx + 2.4, cy + 2.4),
       (cx, cy + 7.2), (cx - 2.4, cy + 2.4), (cx - 7.2, cy), (cx - 2.4, cy - 2.4)]
d.polygon([(int(x * SS), int(y * SS)) for (x, y) in pts], fill=(196, 40, 50, 255), outline=(96, 14, 20, 255))
e(cx, cy, 2.6, 2.6, fill=(255, 235, 230, 255))
# id6 青小 (88..104,16)
orb(96, 8, 5.9, (72, 190, 236, 255), (20, 80, 126, 255), (235, 250, 255, 255), 2.7)
# id7 白小 (104..120,16)
orb(112, 8, 5.9, (240, 244, 250, 255), (130, 140, 170, 255), (255, 255, 255, 255), 2.7)

im2 = im.resize((128, 32), Image.LANCZOS)
im2.save(os.path.join(ROOT, "shots", "stage1_bullet.png"))
print("stage1_bullet.png redrawn")

# spell HUD bar (256x24)
hb = Image.new("RGBA", (256, 24), (0, 0, 0, 0))
hd = ImageDraw.Draw(hb)
hd.polygon([(0, 0), (256, 0), (256, 24), (0, 24)], fill=(14, 16, 30, 190))
hd.polygon([(0, 0), (256, 0), (256, 2), (0, 2)], fill=(226, 180, 96, 230))
hd.polygon([(0, 21), (256, 21), (256, 24), (0, 24)], fill=(226, 180, 96, 150))
hd.polygon([(0, 3), (256, 3), (256, 4), (0, 4)], fill=(90, 100, 150, 120))
hb.save(os.path.join(ROOT, "ui", "hudbar.png"))
print("ui/hudbar.png drawn")
