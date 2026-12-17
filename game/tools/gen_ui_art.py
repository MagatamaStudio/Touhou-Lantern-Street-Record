# -*- coding: utf-8 -*-
"""Draw UI button highlight bar (ui/buton_high.png)."""
from PIL import Image, ImageDraw
import os

ROOT = r"D:\Project\Github\类Touhou弹幕游戏\game\TSLSR"
im = Image.new("RGBA", (260, 32), (0, 0, 0, 0))
d = ImageDraw.Draw(im)
for b in range(9):
    x0 = b * 29
    x1 = min(260, x0 + 31)
    a = 150 - b * 16
    if a < 0:
        a = 0
    d.polygon([(x0, 0), (x1, 0), (x1, 32), (x0, 32)], fill=(226, 180, 96, a))
d.polygon([(0, 0), (4, 0), (4, 32), (0, 32)], fill=(255, 225, 150, 230))
d.polygon([(0, 0), (260, 0), (260, 2), (0, 2)], fill=(255, 225, 150, 200))
d.polygon([(0, 30), (260, 30), (260, 32), (0, 32)], fill=(255, 225, 150, 140))
im.save(os.path.join(ROOT, "ui", "buton_high.png"))
print("ui/buton_high.png drawn")
