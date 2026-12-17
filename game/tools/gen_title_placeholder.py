from PIL import Image, ImageDraw, ImageFilter
import random, math

W, H = 640, 480
SS = 2
rnd = random.Random(20261216)
img = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0))
d = ImageDraw.Draw(img)

def S(*vals):
    return [int(v * SS) for v in vals]

# night sky gradient
for y in range(H * SS):
    t = y / (H * SS)
    r = int(10 + 25 * t)
    g = int(18 + 34 * t)
    b = int(34 + 48 * t)
    d.line([(0, y), (W * SS, y)], fill=(r, g, b, 255))

# stars
for _ in range(160):
    x = rnd.randrange(0, W * SS)
    y = rnd.randrange(0, int(315 * SS))
    a = rnd.randrange(70, 190)
    s = rnd.choice([1, 1, 1, 2])
    d.rectangle([x, y, x + s * SS, y + s * SS], fill=(225, 231, 240, a))

# moon glow
moon = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0))
md = ImageDraw.Draw(moon)
md.ellipse(S(484, 62, 572, 150), fill=(245, 230, 178, 70))
moon = moon.filter(ImageFilter.GaussianBlur(18 * SS))
img.alpha_composite(moon)
d = ImageDraw.Draw(img)
d.ellipse(S(512, 90, 556, 134), fill=(250, 241, 205, 255))
d.ellipse(S(524, 98, 544, 118), fill=(236, 224, 183, 255))

# distant rooftops
roof = (18, 18, 26, 255)
x = 0
while x < W * SS:
    w = rnd.randrange(38, 90) * SS
    h = rnd.randrange(22, 70) * SS
    d.rectangle([x, H * SS - 152 * SS - h, x + w, H * SS - 152 * SS], fill=roof)
    # a few warm windows
    for _ in range(rnd.randrange(0, 3)):
        wx = x + rnd.randrange(6, max(7, w // SS - 6)) * SS
        wy = H * SS - 152 * SS - h + rnd.randrange(8, max(9, h // SS - 10)) * SS
        d.rectangle([wx, wy, wx + 4 * SS, wy + 5 * SS], fill=(220, 160, 80, 110))
    x += w + rnd.randrange(2, 14) * SS

# street surface
road_y = 316
d.polygon([(0, 480 * SS), (W * SS, 480 * SS), (418 * SS, road_y * SS), (332 * SS, road_y * SS)], fill=(20, 20, 27, 255))
# pavement planes
d.polygon([(0, 480 * SS), (222 * SS, 480 * SS), (332 * SS, road_y * SS), (0, road_y * SS)], fill=(14, 14, 19, 255))
d.polygon([(W * SS, 480 * SS), (418 * SS, 480 * SS), (418 * SS, road_y * SS), (W * SS, road_y * SS)], fill=(14, 14, 19, 255))

# perspective cobblestone hints
for i in range(1, 12):
    t = i / 12.0
    y = (road_y + (480 - road_y) * t) * SS
    lx = (332 + (222 - 332) * t) * SS
    rx = (418 + (418 - 418) * t) * SS
    d.line([(lx, y), (rx * 2 - lx, y)], fill=(46, 46, 56, 100), width=max(1, int(SS * t * 1.4)))
for side in (-1, 1):
    for i in range(0, 12):
        t = i / 12.0
        y1 = (road_y + (480 - road_y) * t) * SS
        y2 = (road_y + (480 - road_y) * (t + 0.08)) * SS
        vx = 375 if side == -1 else 375
        x1 = vx + side * (0 + 105 * t) * SS
        x2 = vx + side * (0 + 105 * (t + 0.08)) * SS
        d.line([(x1, y1), (x2, y2)], fill=(40, 40, 50, 120), width=max(1, int(SS * t * 2)))

# gas lamps along both sides, receding to vanishing point
light_layer = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0))
ld = ImageDraw.Draw(light_layer)
for side in (-1, 1):
    for i in range(6):
        t = 0.15 + i * 0.145
        y = road_y + (480 - road_y) * t
        x = 375 + side * (0 + 105 * t) - side * 22
        pole_top = y - 96 * (0.45 + t * 0.65)
        d.line([(x * SS, y * SS), (x * SS, pole_top * SS)], fill=(28, 28, 35, 255), width=max(2, int(3 * (0.5 + t))))
        r = 4 + 11 * t
        # glow
        ld.ellipse(S(x - r * 2.2, pole_top - r * 2.2, x + r * 2.2, pole_top + r * 2.2), fill=(255, 178, 84, 120))
        # lamp head
        d.rounded_rectangle(S(x - r, pole_top - r * 1.3, x + r, pole_top + r * 0.5), radius=int(r * 0.5 * SS), fill=(255, 219, 139, 255), outline=(70, 42, 32, 255), width=SS)
        # window light spill
        d.line([(x * SS, pole_top * SS), ((x - side * 22) * SS, (y + 30) * SS)], fill=(255, 190, 100, 80), width=SS)
light_layer = light_layer.filter(ImageFilter.GaussianBlur(10 * SS))
img.alpha_composite(light_layer)
d = ImageDraw.Draw(img)

# foreground hanging lantern on the right
red = (150, 46, 40, 230)
d.line(S(576, 0, 576, 40), fill=(30, 24, 22, 255), width=2 * SS)
d.line(S(548, 40, 604, 40), fill=(30, 24, 22, 255), width=2 * SS)
d.rounded_rectangle(S(550, 40, 602, 118), radius=18 * SS, fill=red, outline=(78, 26, 22, 255), width=2 * SS)
d.rectangle(S(562, 50, 590, 108), fill=(224, 154, 68, 180))
d.line(S(576, 118, 576, 136), fill=(30, 24, 22, 255), width=2 * SS)
d.line(S(562, 136, 590, 136), fill=(30, 24, 22, 255), width=2 * SS)
head_glow = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0))
hd = ImageDraw.Draw(head_glow)
hd.ellipse(S(500, 30, 652, 182), fill=(255, 138, 70, 65))
head_glow = head_glow.filter(ImageFilter.GaussianBlur(22 * SS))
img.alpha_composite(head_glow)
d = ImageDraw.Draw(img)

# darken the left / top-left for title readability
overlay = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0))
od = ImageDraw.Draw(overlay)
for x in range(0, int(430 * SS)):
    a = int(135 * (1 - x / (430 * SS)) ** 1.3)
    od.line([(x, 0), (x, H * SS)], fill=(4, 5, 10, a))
for y in range(0, int(240 * SS)):
    a = int(120 * (1 - y / (240 * SS)) ** 1.2)
    od.line([(0, y), (W * SS, y)], fill=(4, 5, 10, a))
img.alpha_composite(overlay)

# vignette
vig = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0))
vd = ImageDraw.Draw(vig)
vd.ellipse(S(-200, -160, 840, 760), fill=(0, 0, 0, 0), outline=(0, 0, 0, 150), width=220 * SS)
# fallback simple edge darkening
img.alpha_composite(vig)

img = img.resize((W, H), Image.LANCZOS).convert("RGB")
img.save(r"D:\Project\Github\类Touhou弹幕游戏\game\TSLSR\title_bg.png")
print("title_bg.png saved")
