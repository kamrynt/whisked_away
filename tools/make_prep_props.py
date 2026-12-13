"""Generates the flat, warm-toned art for the Kitchen Prep, Make Dough,
Roll Out Dough and Cheese Crust minigames, the closet outfits and the
dish-picker cards.

Run from the repo root:  python3 tools/make_prep_props.py
Writes PNGs into game/images/props/prep/.
"""
import math, os, random
from PIL import Image, ImageDraw, ImageFilter

OUT = os.path.join(os.path.dirname(__file__), "..", "game", "images", "props", "prep")
os.makedirs(OUT, exist_ok=True)
SS = 4
INK = (59, 36, 23, 255)
random.seed(11)


def canvas(w, h):
    im = Image.new("RGBA", (w * SS, h * SS), (0, 0, 0, 0))
    return im, ImageDraw.Draw(im)


def S(v):
    if isinstance(v, (list, tuple)):
        return [S(x) for x in v]
    return v * SS


def save(im, name):
    w, h = im.size
    im = im.resize((w // SS, h // SS), Image.LANCZOS)
    im.save(os.path.join(OUT, name))
    print("wrote", name, im.size)


def ell(d, box, fill, ow=5, outline=INK):
    d.ellipse(S(box), fill=fill, outline=outline if ow else None, width=S(ow) if ow else 0)


def poly(d, pts, fill, ow=5, outline=INK):
    d.polygon([(x * SS, y * SS) for x, y in pts], fill=fill, outline=outline if ow else None, width=S(ow) if ow else 0)


def rrect(d, box, r, fill, ow=5, outline=INK):
    d.rounded_rectangle(S(box), radius=S(r), fill=fill, outline=outline if ow else None, width=S(ow) if ow else 0)


def line(d, pts, fill, w):
    d.line(S(pts), fill=fill, width=S(w), joint="curve")


def label(d, xy, text, size, fill=INK):
    from PIL import ImageFont
    font = ImageFont.truetype(os.path.join(os.path.dirname(__file__), "..", "game", "fonts", "Fredoka.ttf"), S(size))
    d.text(S(xy), text, font=font, fill=fill, anchor="mm")


def blob(cx, cy, rx, ry, n=60, wobble=0.0, rot=0.0, k=3):
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n
        m = 1 + wobble * math.sin(k * a + rot)
        pts.append((cx + rx * m * math.cos(a), cy + ry * m * math.sin(a)))
    return pts


STEEL = (196, 186, 178, 255)
STEEL_D = (150, 140, 132, 255)
WOOD = (204, 140, 82, 255)
CREAM = (255, 241, 222, 255)
FLOUR = (250, 244, 232, 255)
DOUGH = (240, 214, 168, 255)


def sink():
    im, d = canvas(460, 330)
    rrect(d, (10, 90, 450, 320), 30, STEEL, 7)
    rrect(d, (40, 116, 420, 294), 24, (120, 112, 106, 255), 5)
    rrect(d, (52, 128, 408, 282), 20, (150, 190, 214, 255), 0)
    for i in range(5):
        y = 150 + i * 26
        line(d, [(80 + i * 8, y), (180 + i * 12, y + 4)], (200, 226, 240, 255), 5)
    # faucet
    rrect(d, (214, 40, 246, 110), 10, STEEL_D, 6)
    line(d, [(230, 46), (230, 20), (310, 20), (310, 60)], STEEL_D, 18)
    line(d, [(230, 46), (230, 20), (310, 20), (310, 60)], INK, 4)
    ell(d, (296, 54, 324, 70), (150, 190, 214, 255), 3)
    save(im, "sink.png")


def colander():
    im, d = canvas(340, 230)
    ell(d, (4, 70, 64, 110), (220, 120, 70, 255), 5)
    ell(d, (276, 70, 336, 110), (220, 120, 70, 255), 5)
    pts = [(30, 70)] + [(170 + 140 * math.cos(a), 70 + 140 * math.sin(a)) for a in [i * math.pi / 30 for i in range(31)]] + [(310, 70)]
    poly(d, pts, (236, 132, 74, 255), 7)
    ell(d, (30, 40, 310, 100), (200, 104, 58, 255), 7)
    for row in range(3):
        for i in range(7 - row * 2):
            x = 120 - (3 - row) * 10 + i * 34 + row * 34 - 30
            y = 130 + row * 34
            ell(d, (x, y, x + 14, y + 14), (120, 56, 30, 255), 0)
    rrect(d, (130, 200, 210, 226), 10, (200, 104, 58, 255), 5)
    save(im, "colander.png")


def sharpener():
    im, d = canvas(380, 170)
    rrect(d, (6, 80, 374, 164), 18, WOOD, 6)
    rrect(d, (36, 40, 344, 96), 10, (120, 130, 150, 255), 6)
    rrect(d, (36, 40, 190, 96), 10, (170, 120, 100, 255), 6)
    for i in range(10):
        x = random.randint(50, 330)
        ell(d, (x, 56, x + 6, 62), (255, 255, 255, 120), 0)
    save(im, "sharpener.png")


def veggies():
    im, d = canvas(300, 230)
    # leaf
    poly(d, blob(90, 120, 80, 56, wobble=0.12, k=7), (120, 180, 80, 255), 6)
    line(d, [(40, 130), (150, 110)], (80, 140, 60, 255), 5)
    # pepper
    poly(d, blob(190, 140, 60, 70, wobble=0.08, k=3), (226, 70, 50, 255), 6)
    rrect(d, (180, 60, 200, 84), 6, (90, 140, 60, 255), 4)
    # onion
    ell(d, (60, 120, 160, 214), (226, 170, 120, 255), 6)
    line(d, [(110, 124), (110, 108)], (150, 110, 60, 255), 6)
    # tomato
    ell(d, (180, 130, 280, 220), (236, 96, 60, 255), 6)
    poly(d, [(230, 130), (214, 118), (232, 124), (246, 116), (238, 132)], (90, 150, 60, 255), 3)
    save(im, "veggies.png")


def dirt(im_name, src):
    pass


def flour_bag():
    im, d = canvas(230, 290)
    poly(d, [(20, 50), (210, 50), (220, 280), (10, 280)], (238, 222, 190, 255), 6)
    poly(d, [(20, 50), (60, 20), (170, 20), (210, 50)], (226, 206, 170, 255), 6)
    rrect(d, (40, 120, 190, 210), 14, (214, 92, 52, 255), 5)
    label(d, (115, 165), "FLOUR", 34, CREAM)
    for i in range(6):
        x = random.randint(30, 200)
        ell(d, (x, 230, x + 10, 240), FLOUR, 0)
    save(im, "flour_bag.png")


def bp_tin():
    im, d = canvas(170, 220)
    rrect(d, (14, 30, 156, 214), 16, (250, 200, 80, 255), 6)
    ell(d, (14, 14, 156, 50), (220, 60, 50, 255), 6)
    rrect(d, (24, 90, 146, 170), 10, CREAM, 4)
    label(d, (85, 116), "BAKING", 22)
    label(d, (85, 146), "POWDER", 22)
    save(im, "bp_tin.png")


def jug():
    im, d = canvas(230, 280)
    poly(d, [(40, 40), (170, 40), (190, 260), (20, 260)], (210, 232, 240, 200), 6)
    poly(d, [(36, 110), (178, 110), (190, 258), (22, 258)], (130, 186, 220, 220), 0)
    poly(d, [(40, 40), (170, 40), (190, 260), (20, 260)], None, 6)
    d.arc(S([150, 80, 226, 200]), 270, 90, fill=INK, width=S(16))
    d.arc(S([150, 80, 226, 200]), 270, 90, fill=(210, 232, 240, 255), width=S(8))
    poly(d, [(40, 40), (14, 26), (50, 52)], (210, 232, 240, 255), 4)
    save(im, "jug.png")


def mound(kind):
    im, d = canvas(460, 260)
    if kind in ("flour", "well"):
        poly(d, blob(230, 170, 210, 80, wobble=0.05, k=5), FLOUR, 6)
        poly(d, blob(230, 140, 150, 80, wobble=0.04, k=4), (255, 250, 240, 255), 0)
        if kind == "well":
            ell(d, (150, 120, 310, 190), (222, 208, 186, 255), 5)
            ell(d, (170, 132, 290, 178), (206, 190, 166, 255), 0)
    elif kind == "shaggy":
        poly(d, blob(230, 160, 190, 90, wobble=0.14, k=9), (232, 204, 156, 255), 6)
        for i in range(14):
            x = random.randint(80, 360)
            y = random.randint(100, 210)
            ell(d, (x, y, x + 26, y + 14), FLOUR, 0)
    elif kind == "smooth":
        poly(d, blob(230, 160, 180, 92, wobble=0.02, k=3), DOUGH, 6)
        d.arc(S([110, 90, 330, 200]), 200, 300, fill=(255, 236, 200, 255), width=S(10))
    save(im, "dough_%s.png" % kind)


def towel():
    im, d = canvas(440, 220)
    rrect(d, (10, 10, 430, 210), 20, (226, 98, 70, 255), 6)
    for i in range(1, 7):
        x = 10 + i * 60
        d.rectangle(S([x - 12, 14, x + 12, 206]), fill=(255, 226, 200, 140))
    for j in range(1, 4):
        y = 10 + j * 50
        d.rectangle(S([14, y - 12, 426, y + 12]), fill=(255, 226, 200, 140))
    rrect(d, (10, 10, 430, 210), 20, None, 6)
    save(im, "towel.png")


def wrap():
    im, d = canvas(440, 260)
    poly(d, [(20, 30), (420, 14), (430, 240), (10, 250)], (230, 244, 255, 110), 5, (160, 190, 210, 255))
    for i in range(5):
        y = 50 + i * 40
        line(d, [(60, y), (200, y - 10)], (255, 255, 255, 200), 5)
    save(im, "wrap.png")


def rolling_pin():
    im, d = canvas(620, 110)
    rrect(d, (4, 38, 110, 72), 16, (176, 110, 60, 255), 5)
    rrect(d, (510, 38, 616, 72), 16, (176, 110, 60, 255), 5)
    rrect(d, (100, 14, 520, 96), 38, WOOD, 6)
    line(d, [(140, 34), (480, 34)], (236, 184, 128, 255), 7)
    save(im, "rolling_pin.png")


def tortilla_top(golden):
    im, d = canvas(520, 520)
    base = (240, 214, 166, 255) if not golden else (226, 164, 84, 255)
    poly(d, blob(260, 260, 245, 245, n=90, wobble=0.015, k=7), base, 7)
    for i in range(30 if golden else 14):
        a = random.uniform(0, 2 * math.pi)
        r = random.uniform(0, 200)
        x, y = 260 + r * math.cos(a), 260 + r * math.sin(a)
        c = (176, 98, 40, 210) if golden else (226, 190, 140, 200)
        ell(d, (x - 14, y - 8, x + 14, y + 8), c, 0)
    save(im, "tortilla_%s.png" % ("golden" if golden else "raw"))


def cheese_layer():
    im, d = canvas(520, 520)
    for i in range(170):
        a = random.uniform(0, 2 * math.pi)
        r = 220 * math.sqrt(random.random())
        x, y = 260 + r * math.cos(a), 260 + r * math.sin(a)
        t = random.uniform(0, math.pi)
        dx, dy = 22 * math.cos(t), 22 * math.sin(t)
        line(d, [(x - dx, y - dy), (x + dx, y + dy)], INK, 12)
        line(d, [(x - dx, y - dy), (x + dx, y + dy)], (255, 206, 80, 255), 7)
    save(im, "cheese_layer.png")


def cheese_bag():
    im, d = canvas(220, 250)
    poly(d, [(20, 30), (200, 30), (210, 240), (10, 240)], (255, 214, 90, 255), 6)
    rrect(d, (14, 14, 206, 44), 8, (226, 98, 70, 255), 5)
    label(d, (110, 120), "CHEESE", 30)
    for i in range(8):
        x = random.randint(40, 170)
        y = random.randint(160, 220)
        line(d, [(x, y), (x + 20, y + 8)], (230, 160, 40, 255), 6)
    save(im, "cheese_bag.png")


def cutter():
    im, d = canvas(240, 240)
    rrect(d, (120, 118, 232, 150), 14, (226, 98, 70, 255), 5)
    ell(d, (14, 34, 164, 184), STEEL, 7)
    ell(d, (74, 94, 104, 124), STEEL_D, 4)
    save(im, "cutter.png")


def board_top():
    im, d = canvas(640, 640)
    poly(d, blob(320, 320, 300, 300, n=90), WOOD, 7)
    for i in range(6):
        r = 40 + i * 44
        d.arc(S([320 - r, 320 - r, 320 + r, 320 + r]), random.randint(0, 90), random.randint(180, 300), fill=(186, 122, 66, 255), width=S(4))
    save(im, "board_top.png")


def outfit(name, palette):
    im, d = canvas(380, 560)
    # hanger
    d.arc(S([168, 6, 212, 50]), 180, 360, fill=INK, width=S(7))
    line(d, [(212, 28), (212, 46), (190, 60)], INK, 7)
    line(d, [(190, 60), (40, 130), (340, 130), (190, 60)], (150, 110, 70, 255), 10)
    a, b, c = palette
    if name == "chef":
        poly(d, [(70, 120), (310, 120), (360, 260), (310, 280), (300, 520), (80, 520), (70, 280), (20, 260)], CREAM, 7)
        for row in range(4):
            for col in (165, 215):
                ell(d, (col - 10, 200 + row * 70, col + 10, 220 + row * 70), a, 3)
        poly(d, [(150, 120), (190, 180), (230, 120)], b, 5)
        rrect(d, (100, 470, 280, 500), 6, c, 4)
    elif name == "cozy":
        poly(d, [(60, 130), (320, 130), (370, 400), (320, 410), (300, 520), (80, 520), (60, 410), (10, 400)], a, 7)
        poly(d, blob(190, 140, 70, 40), b, 6)
        rrect(d, (120, 360, 260, 450), 20, b, 5)
        label(d, (190, 260), "CHEF", 44, c)
        line(d, [(170, 170), (166, 240)], c, 5)
        line(d, [(210, 170), (214, 240)], c, 5)
    elif name == "nightout":
        poly(d, [(60, 120), (320, 120), (370, 470), (300, 480), (290, 520), (90, 520), (80, 480), (10, 470)], a, 7)
        poly(d, [(150, 120), (230, 120), (250, 520), (130, 520)], b, 6)
        poly(d, [(150, 120), (120, 260), (170, 230)], c, 5)
        poly(d, [(230, 120), (260, 260), (210, 230)], c, 5)
        for y in (300, 360, 420):
            ell(d, (240, y, 256, y + 16), (255, 214, 120, 255), 3)
    elif name == "glam":
        poly(d, [(80, 160), (300, 160), (370, 500), (10, 500)], (b[0], b[1], b[2], 170), 5)
        poly(d, [(110, 120), (270, 120), (330, 520), (50, 520)], a, 7)
        rrect(d, (110, 250, 270, 280), 10, c, 4)
        for i in range(10):
            x = random.randint(90, 290)
            y = random.randint(300, 500)
            ell(d, (x, y, x + 8, y + 8), (255, 246, 220, 220), 0)
    save(im, "outfit_%s.png" % name)


def dish(name):
    im, d = canvas(560, 440)
    if name == "ramen":
        ell(d, (30, 120, 530, 420), (226, 98, 70, 255), 7)
        ell(d, (50, 100, 510, 260), (246, 196, 120, 255), 7)
        for i in range(8):
            d.arc(S([110 + i * 30, 140, 230 + i * 30, 230]), 200, 340, fill=(255, 236, 170, 255), width=S(9))
        ell(d, (300, 130, 380, 190), CREAM, 5)
        ell(d, (322, 146, 358, 176), (250, 170, 40, 255), 0)
        poly(d, [(140, 140), (230, 120), (240, 180), (150, 196)], (200, 120, 90, 255), 5)
        for i in range(12):
            x = random.randint(110, 420)
            y = random.randint(140, 220)
            ell(d, (x, y, x + 14, y + 10), (110, 170, 70, 255), 0)
        line(d, [(400, 40), (300, 200)], (150, 100, 50, 255), 10)
        line(d, [(440, 50), (330, 205)], (150, 100, 50, 255), 10)
    elif name == "alfredo":
        ell(d, (40, 80, 520, 400), (250, 244, 236, 255), 6)
        for i in range(16):
            x = random.randint(110, 360)
            y = random.randint(140, 280)
            d.arc(S([x, y, x + 120, y + 70]), random.randint(0, 120), random.randint(200, 340), fill=(250, 226, 150, 255), width=S(14))
            d.arc(S([x, y, x + 120, y + 70]), 0, 360, fill=(0, 0, 0, 0), width=1)
        for k, (x, y) in enumerate([(170, 200), (260, 180), (330, 240)]):
            rrect(d, (x, y, x + 90, y + 50), 18, (120, 64, 36, 255), 5)
            line(d, [(x + 20, y + 10), (x + 30, y + 40)], (60, 30, 20, 255), 5)
        for i in range(14):
            x = random.randint(130, 420)
            y = random.randint(140, 320)
            ell(d, (x, y, x + 10, y + 10), (100, 160, 60, 255), 0)
    save(im, "dish_%s.png" % name)


sink(); colander(); sharpener(); veggies(); flour_bag(); bp_tin(); jug()
for k in ("flour", "well", "shaggy", "smooth"):
    mound(k)
towel(); wrap(); rolling_pin(); tortilla_top(False); tortilla_top(True)
cheese_layer(); cheese_bag(); cutter(); board_top()
outfit("chef", ((59, 36, 23, 255), (226, 98, 70, 255), (255, 179, 71, 255)))
outfit("cozy", ((214, 120, 70, 255), (190, 96, 56, 255), (255, 241, 222, 255)))
outfit("nightout", ((60, 40, 34, 255), (236, 196, 150, 255), (90, 60, 48, 255)))
outfit("glam", ((226, 132, 104, 255), (255, 206, 160, 255), (255, 179, 71, 255)))
# dish cards now come from tools/make_dish_props.py


def dot():
    im, d = canvas(32, 32)
    ell(d, (2, 2, 30, 30), (255, 255, 255, 255), 0)
    save(im, "dot.png")


def arrow():
    im, d = canvas(160, 200)
    poly(d, [(80, 6), (154, 96), (108, 96), (108, 194), (52, 194), (52, 96), (6, 96)], (255, 179, 71, 255), 7)
    save(im, "arrow.png")


def skillet_top():
    im, d = canvas(760, 620)
    rrect(d, (560, 270, 756, 340), 30, (54, 44, 40, 255), 6)
    ell(d, (10, 10, 610, 610), (60, 50, 46, 255), 8)
    ell(d, (44, 44, 576, 576), (38, 32, 30, 255), 0)
    d.arc(S([60, 60, 560, 560]), 200, 300, fill=(110, 100, 96, 255), width=S(8))
    save(im, "skillet_top.png")


dot(); arrow(); skillet_top()


def salt_shaker():
    """Recolors Kam's pepper shaker into a salt shaker."""
    src = os.path.join(os.path.dirname(__file__), "..", "game", "images", "props", "kam", "pepper_shaker.png")
    im = Image.open(src).convert("RGBA")
    px = im.load()
    W, H = im.size
    for y in range(280, H):
        for x in range(W):
            r, g, b, a = px[x, y]
            if a < 200:
                continue
            lum = (r * 3 + g * 6 + b) / 10
            if lum < 120 and r >= b - 10:
                if any(not (0 <= x + dx < W) or px[x + dx, y][3] < 200 for dx in (-6, 6)):
                    continue
                if lum < 35:
                    px[x, y] = (206, 200, 194, 255)
                else:
                    k = lum / 120
                    px[x, y] = (int(236 + 14 * k), int(232 + 12 * k), int(226 + 10 * k), 255)
    im.save(os.path.join(OUT, "salt_shaker.png"))


salt_shaker()


def bowl_front():
    """Front half of props/bowl.png, drawn over the bowl's contents so they sit inside it."""
    im, d = canvas(680, 420)
    pts = [(20, 80)] + [(340 + 320 * math.cos(a), 80 + 270 * math.sin(a)) for a in [i * math.pi / 40 for i in range(41)]] + [(660, 80)]
    rrect(d, (240, 330, 440, 400), 20, (196, 128, 72, 255), 6)
    poly(d, pts, (214, 144, 84, 255), 7)
    d.arc(S([20, 20, 660, 140]), 0, 180, fill=INK, width=S(7))
    d.arc(S([60, -40, 620, 300]), 20, 160, fill=(236, 178, 118, 255), width=S(12))
    save(im, "bowl_front.png")


bowl_front()
