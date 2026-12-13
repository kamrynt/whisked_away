"""Generates the flat, warm-toned art for the seafood boil, ramen and
chicken alfredo minigame chains, in the same style as the quesadilla props.

Run from the repo root:  python3 tools/make_dish_props.py
Writes PNGs into game/images/props/dish/.
"""
import math, os, random
from PIL import Image, ImageDraw, ImageFilter

OUT = os.path.join(os.path.dirname(__file__), "..", "game", "images", "props", "dish")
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


STEEL = (196, 186, 178, 255)
STEEL_D = (150, 140, 132, 255)
STEEL_L = (226, 220, 214, 255)
CREAM = (255, 241, 222, 255)
HI = (255, 255, 255, 150)
SHRIMP_RAW = (204, 196, 190, 255)
SHRIMP = (250, 140, 96, 255)
POTATO = (196, 92, 74, 255)
SAUS = (150, 64, 44, 255)
CORN = (255, 202, 70, 255)
BUTTER = (255, 226, 130, 255)
BROTH = (214, 104, 52, 255)
LEMON = (255, 222, 80, 255)
GREEN = (110, 170, 70, 255)
GREEN_D = (70, 130, 56, 255)


def shine(d, box, a0=200, a1=290, w=7):
    d.arc(S(list(box)), a0, a1, fill=HI, width=S(w))


# ---------------------------------------------------------------- tools/pots

def stockpot():
    """Big pot from above: handles, rim, empty inside."""
    im, d = canvas(720, 620)
    for x0 in (4, 636):
        rrect(d, (x0, 270, x0 + 80, 340), 22, STEEL_D, 6)
    ell(d, (50, 20, 670, 600), STEEL, 8)
    ell(d, (80, 50, 640, 570), (120, 112, 106, 255), 6)
    ell(d, (96, 66, 624, 554), (92, 86, 82, 255), 0)
    shine(d, (60, 30, 660, 590), 200, 260, 9)
    save(im, "stockpot.png")


def pot_fill(name, color, bubbles=None, foam=None):
    """Liquid layer sized to sit inside the stockpot's rim."""
    im, d = canvas(528, 488)
    ell(d, (0, 0, 528, 488), color, 0)
    if foam:
        for i in range(16):
            x, y = random.randint(60, 440), random.randint(60, 400)
            r = random.randint(10, 26)
            ell(d, (x, y, x + r, y + r), foam, 0)
    if bubbles:
        for i in range(22):
            x, y = random.randint(50, 450), random.randint(50, 410)
            r = random.randint(8, 22)
            d.ellipse(S([x, y, x + r, y + r]), outline=bubbles, width=S(3))
    d.arc(S([30, 30, 498, 458]), 200, 280, fill=(255, 255, 255, 90), width=S(10))
    save(im, name)


def tray():
    im, d = canvas(700, 460)
    rrect(d, (6, 6, 694, 454), 30, STEEL, 7)
    rrect(d, (34, 34, 666, 426), 20, (176, 132, 92, 255), 5)
    for i in range(6):
        x = random.randint(60, 600)
        line(d, [(x, 60), (x + random.randint(-40, 40), 400)], (160, 116, 80, 255), 3)
    save(im, "tray.png")


def strainer():
    im, d = canvas(380, 240)
    line(d, [(190, 130), (370, 40)], (120, 70, 40, 255), 20)
    line(d, [(190, 130), (370, 40)], (190, 120, 70, 255), 12)
    ell(d, (10, 40, 230, 230), STEEL_D, 6)
    for i in range(7):
        line(d, [(30 + i * 28, 60), (30 + i * 28, 212)], (110, 100, 96, 255), 3)
        line(d, [(24, 70 + i * 22), (216, 70 + i * 22)], (110, 100, 96, 255), 3)
    d.ellipse(S([10, 40, 230, 230]), outline=INK, width=S(6))
    save(im, "strainer.png")


def tongs():
    im, d = canvas(300, 120)
    poly(d, [(10, 50), (280, 30), (290, 44), (20, 64)], STEEL, 5)
    poly(d, [(10, 70), (280, 90), (290, 76), (20, 56)], STEEL_D, 5)
    save(im, "tongs.png")


def saucepan():
    im, d = canvas(720, 560)
    rrect(d, (500, 240, 716, 300), 26, (54, 44, 40, 255), 6)
    ell(d, (10, 20, 530, 540), STEEL, 8)
    ell(d, (40, 50, 500, 510), (110, 102, 96, 255), 0)
    shine(d, (20, 30, 520, 530), 200, 260, 8)
    save(im, "saucepan.png")


def ramen_bowl():
    im, d = canvas(640, 640)
    ell(d, (10, 10, 630, 630), (226, 98, 70, 255), 8)
    ell(d, (56, 56, 584, 584), (250, 236, 220, 255), 6)
    d.arc(S([20, 20, 620, 620]), 200, 280, fill=(255, 200, 160, 255), width=S(10))
    for i in range(14):
        a = i * 2 * math.pi / 14
        x, y = 320 + 290 * math.cos(a), 320 + 290 * math.sin(a)
        ell(d, (x - 7, y - 7, x + 7, y + 7), CREAM, 0)
    save(im, "ramen_bowl.png")


def ice_bowl():
    im, d = canvas(300, 240)
    ell(d, (10, 30, 290, 230), (190, 220, 236, 255), 6)
    ell(d, (34, 50, 266, 200), (150, 200, 226, 255), 0)
    for i in range(6):
        x, y = random.randint(60, 220), random.randint(70, 170)
        rrect(d, (x, y, x + 34, y + 30), 6, (236, 248, 255, 255), 3)
    save(im, "ice_bowl.png")


def water_pot_small():
    im, d = canvas(420, 380)
    for x0 in (2, 360):
        rrect(d, (x0, 160, x0 + 58, 210), 16, STEEL_D, 5)
    ell(d, (34, 20, 386, 360), STEEL, 7)
    ell(d, (60, 44, 360, 336), (150, 196, 220, 255), 5)
    for i in range(10):
        x, y = random.randint(90, 310), random.randint(80, 290)
        r = random.randint(8, 18)
        d.ellipse(S([x, y, x + r, y + r]), outline=(230, 244, 250, 255), width=S(3))
    save(im, "small_pot.png")


# ---------------------------------------------------------------- bottles and jars

def bottle(name, body, cap, text, sub=None, w=170, h=300):
    im, d = canvas(w, h)
    neck = w * 0.32
    rrect(d, (w / 2 - neck / 2, 6, w / 2 + neck / 2, 60), 10, cap, 5)
    rrect(d, (w / 2 - neck / 2 - 6, 50, w / 2 + neck / 2 + 6, 90), 12, body, 5)
    rrect(d, (10, 80, w - 10, h - 6), 28, body, 6)
    rrect(d, (22, h * 0.42, w - 22, h * 0.76), 10, CREAM, 4)
    label(d, (w / 2, h * 0.55), text, 22 if len(text) > 5 else 28)
    if sub:
        label(d, (w / 2, h * 0.67), sub, 16)
    line(d, [(30, 110), (30, h * 0.36)], HI, 8)
    save(im, name)


def shaker(name, body, lid, text):
    im, d = canvas(170, 250)
    rrect(d, (26, 8, 144, 60), 14, lid, 6)
    for i in range(4):
        ell(d, (50 + i * 20, 24, 60 + i * 20, 34), INK, 0)
    rrect(d, (16, 54, 154, 244), 22, body, 6)
    rrect(d, (26, 110, 144, 190), 10, CREAM, 4)
    label(d, (85, 150), text, 20 if len(text) > 5 else 26)
    line(d, [(32, 70), (32, 100)], HI, 7)
    save(im, name)


def tub(name, body, lid, text):
    im, d = canvas(220, 200)
    rrect(d, (20, 60, 200, 194), 20, body, 6)
    ell(d, (14, 30, 206, 86), lid, 6)
    rrect(d, (36, 100, 184, 160), 10, CREAM, 4)
    label(d, (110, 130), text, 22)
    save(im, name)


def carton(name, body, top, text):
    im, d = canvas(190, 300)
    poly(d, [(20, 90), (95, 50), (170, 90), (170, 294), (20, 294)], body, 6)
    poly(d, [(20, 90), (95, 50), (170, 90), (95, 120)], top, 5)
    rrect(d, (70, 14, 120, 66), 6, top, 5)
    rrect(d, (32, 150, 158, 240), 10, CREAM, 4)
    label(d, (95, 195), text, 24 if len(text) > 5 else 30)
    save(im, name)


def seasoning_bag():
    im, d = canvas(220, 240)
    poly(d, blob(110, 140, 90, 90, wobble=0.06, k=5), (236, 214, 170, 255), 6)
    for i in range(8):
        line(d, [(30 + i * 22, 60), (40 + i * 22, 220)], (200, 170, 120, 255), 3)
    line(d, [(70, 54), (110, 30), (150, 54)], (180, 60, 40, 255), 8)
    for i in range(10):
        x, y = random.randint(50, 170), random.randint(90, 200)
        ell(d, (x, y, x + 10, y + 10), (170, 70, 40, 255), 0)
    save(im, "seasoning_bag.png")


# ---------------------------------------------------------------- food

def sausage(name="sausage.png", n=5):
    im, d = canvas(300, 220)
    pos = [(70, 70), (160, 60), (240, 90), (110, 150), (200, 160)][:n]
    for x, y in pos:
        ell(d, (x - 46, y - 40, x + 46, y + 40), SAUS, 6)
        ell(d, (x - 32, y - 27, x + 32, y + 27), (214, 110, 84, 255), 0)
        for i in range(5):
            px, py = x + random.randint(-22, 18), y + random.randint(-18, 14)
            ell(d, (px, py, px + 8, py + 6), (246, 196, 170, 255), 0)
    save(im, name)


def potatoes():
    im, d = canvas(300, 220)
    for x, y, r in [(80, 140, 60), (180, 150, 58), (130, 80, 56), (230, 90, 50)]:
        poly(d, blob(x, y, r, r * 0.86, wobble=0.06, k=3, rot=x), POTATO, 6)
        shine(d, (x - r + 10, y - r + 10, x + r - 10, y + r - 10), 200, 260, 6)
        for i in range(3):
            px, py = x + random.randint(-30, 26), y + random.randint(-26, 20)
            ell(d, (px, py, px + 6, py + 5), (140, 60, 50, 255), 0)
    save(im, "potatoes.png")


def corn(name="corn.png", cooked=False):
    im, d = canvas(140, 300)
    base = (255, 214, 96, 255) if cooked else CORN
    rrect(d, (20, 10, 120, 290), 50, base, 6)
    for row in range(11):
        for col in range(3):
            x = 34 + col * 26 + (row % 2) * 6
            y = 26 + row * 24
            rrect(d, (x, y, x + 22, y + 20), 8, (255, 236, 140, 255) if cooked else (255, 226, 110, 255), 2)
    rrect(d, (52, 270, 88, 298), 8, (170, 190, 90, 255), 4)
    save(im, name)


def crab():
    im, d = canvas(320, 240)
    red = (226, 74, 50, 255)
    for i, a in enumerate([-0.9, -0.5, -0.1, 0.3]):
        x0, y0 = 160, 120
        x1, y1 = x0 - 120 * math.cos(a), y0 + 100 * math.sin(a) + 40
        line(d, [(x0, y0), (x1, y1), (x1 - 30, y1 + 40)], INK, 22)
        line(d, [(x0, y0), (x1, y1), (x1 - 30, y1 + 40)], red, 14)
        x1 = x0 + 120 * math.cos(a)
        line(d, [(x0, y0), (x1, y1), (x1 + 30, y1 + 40)], INK, 22)
        line(d, [(x0, y0), (x1, y1), (x1 + 30, y1 + 40)], red, 14)
    poly(d, blob(160, 100, 110, 70, wobble=0.04, k=6), red, 6)
    ell(d, (110, 70, 210, 110), (246, 140, 110, 255), 0)
    save(im, "crab.png")


def shrimp(name, color, n=4):
    im, d = canvas(300, 240)
    pos = [(90, 80), (200, 90), (100, 170), (210, 175)][:n]
    for k, (x, y) in enumerate(pos):
        rot = k * 0.6
        pts = []
        for i in range(7):
            a = math.pi * 0.2 + i * math.pi * 1.2 / 6 + rot
            pts.append((x + 52 * math.cos(a), y + 46 * math.sin(a)))
        line(d, pts, INK, 40)
        line(d, pts, color, 32)
        for p in pts[1:-1]:
            ell(d, (p[0] - 3, p[1] - 3, p[0] + 3, p[1] + 3), (255, 255, 255, 120), 0)
        tx, ty = pts[-1]
        poly(d, [(tx, ty), (tx + 22, ty - 18), (tx + 26, ty + 10)], color, 4)
    save(im, name)


def lemon_wedges():
    im, d = canvas(280, 200)
    for x, y, a in [(80, 120, 0), (180, 100, 30), (140, 60, -20)]:
        d.pieslice(S([x - 70, y - 60, x + 70, y + 80]), 180 + a, 360 + a, fill=LEMON, outline=INK, width=S(5))
        d.pieslice(S([x - 56, y - 46, x + 56, y + 66]), 182 + a, 358 + a, fill=(255, 246, 180, 255))
    save(im, "lemon.png")


def onion_rings():
    im, d = canvas(260, 220)
    for x, y in [(90, 90), (170, 120), (110, 150)]:
        for r in (64, 46, 28):
            d.ellipse(S([x - r, y - r * 0.8, x + r, y + r * 0.8]), outline=INK, width=S(10))
            d.ellipse(S([x - r, y - r * 0.8, x + r, y + r * 0.8]), outline=(236, 214, 236, 255), width=S(6))
    save(im, "onion_rings.png")


def butter():
    im, d = canvas(260, 160)
    poly(d, [(20, 70), (70, 30), (250, 30), (200, 70)], (255, 240, 170, 255), 5)
    rrect(d, (20, 70, 200, 150), 6, BUTTER, 5)
    poly(d, [(200, 70), (250, 30), (250, 110), (200, 150)], (240, 200, 100, 255), 5)
    rrect(d, (40, 90, 140, 130), 6, CREAM, 3)
    save(im, "butter.png")


def garlic_minced():
    im, d = canvas(220, 160)
    for i in range(40):
        x, y = random.randint(30, 180), random.randint(30, 120)
        rrect(d, (x, y, x + 16, y + 12), 4, (250, 240, 214, 255), 2)
    save(im, "garlic_minced.png")


def sauce_layer(name, color, spots=None, r=260):
    im, d = canvas(r * 2, r * 2)
    poly(d, blob(r, r, r - 10, r - 10, wobble=0.04, k=7), color, 0)
    if spots:
        for i in range(60):
            a = random.random() * 2 * math.pi
            rr = random.random() * (r - 40)
            x, y = r + rr * math.cos(a), r + rr * math.sin(a)
            ell(d, (x, y, x + 8, y + 8), spots, 0)
    d.arc(S([30, 30, 2 * r - 30, 2 * r - 30]), 200, 280, fill=(255, 255, 255, 110), width=S(12))
    im = im.filter(ImageFilter.GaussianBlur(SS * 1.2))
    save(im, name)


def tray_sauce():
    """Glossy Cajun butter that covers the whole boil spread on the tray."""
    im, d = canvas(620, 380)
    random.seed(8)
    for i in range(26):
        x, y = random.randint(40, 580), random.randint(30, 350)
        rx, ry = random.randint(50, 110), random.randint(40, 80)
        poly(d, blob(x, y, rx, ry, wobble=0.1, k=5, rot=i), (236, 130, 40, 150), 0)
    for i in range(140):
        x, y = random.randint(30, 590), random.randint(20, 360)
        ell(d, (x, y, x + 7, y + 7), (170, 50, 20, 210), 0)
    for i in range(18):
        x, y = random.randint(40, 560), random.randint(30, 330)
        d.arc(S([x, y, x + 60, y + 30]), 200, 300, fill=(255, 240, 200, 200), width=S(4))
    im = im.filter(ImageFilter.GaussianBlur(SS * 0.6))
    save(im, "tray_sauce.png")


def boil_spread():
    """Seafood boil laid out on the tray (top view, sits inside tray.png)."""
    im, d = canvas(620, 380)
    random.seed(5)
    items = []
    for i in range(30):
        items.append((random.choice("ssppcxk"), random.randint(60, 560), random.randint(50, 330)))
    for kind, x, y in items:
        if kind == "s":
            ell(d, (x - 36, y - 30, x + 36, y + 30), SAUS, 5)
            ell(d, (x - 24, y - 19, x + 24, y + 19), (214, 110, 84, 255), 0)
        elif kind == "p":
            poly(d, blob(x, y, 40, 34, wobble=0.06, k=3), POTATO, 5)
        elif kind == "c":
            rrect(d, (x - 30, y - 50, x + 30, y + 50), 26, CORN, 5)
            for r_ in range(4):
                line(d, [(x - 18, y - 36 + r_ * 24), (x + 18, y - 36 + r_ * 24)], (255, 236, 140, 255), 4)
        elif kind == "x":
            pts = [(x + 34 * math.cos(a), y + 30 * math.sin(a)) for a in [math.pi * 0.2 + j * 0.6 for j in range(6)]]
            line(d, pts, INK, 30)
            line(d, pts, SHRIMP, 22)
        else:
            line(d, [(x - 60, y), (x + 60, y + 16)], INK, 30)
            line(d, [(x - 60, y), (x + 60, y + 16)], (226, 74, 50, 255), 22)
    for i in range(5):
        x, y = random.randint(80, 540), random.randint(60, 320)
        d.pieslice(S([x - 34, y - 26, x + 34, y + 40]), 180, 360, fill=LEMON, outline=INK, width=S(4))
    save(im, "boil_spread.png")


def boil_in_pot(name, cooked):
    """Pot contents layer: what you see floating in the broth."""
    im, d = canvas(528, 488)
    random.seed(9 if cooked else 3)
    sh = SHRIMP if cooked else SHRIMP_RAW
    for i in range(36):
        kind = random.choice("spcxxk")
        a = random.random() * 2 * math.pi
        rr = random.random() * 180
        x, y = 264 + rr * math.cos(a), 244 + rr * 0.9 * math.sin(a)
        if kind == "s":
            ell(d, (x - 30, y - 26, x + 30, y + 26), SAUS, 5)
            ell(d, (x - 20, y - 17, x + 20, y + 17), (214, 110, 84, 255), 0)
        elif kind == "p":
            poly(d, blob(x, y, 34, 30, wobble=0.06, k=3), POTATO, 5)
        elif kind == "c":
            rrect(d, (x - 26, y - 44, x + 26, y + 44), 22, CORN, 5)
        elif kind == "x":
            pts = [(x + 30 * math.cos(b), y + 26 * math.sin(b)) for b in [math.pi * 0.2 + j * 0.6 for j in range(6)]]
            line(d, pts, INK, 26)
            line(d, pts, sh, 18)
        else:
            line(d, [(x - 50, y), (x + 50, y + 14)], INK, 26)
            line(d, [(x - 50, y), (x + 50, y + 14)], (226, 74, 50, 255) if cooked else (150, 110, 100, 255), 18)
    save(im, name)


def sausage_potato_in_pot():
    im, d = canvas(528, 488)
    random.seed(21)
    for i in range(14):
        a = random.random() * 2 * math.pi
        rr = random.random() * 170
        x, y = 264 + rr * math.cos(a), 244 + rr * 0.9 * math.sin(a)
        if i % 2:
            ell(d, (x - 30, y - 26, x + 30, y + 26), SAUS, 5)
            ell(d, (x - 20, y - 17, x + 20, y + 17), (214, 110, 84, 255), 0)
        else:
            poly(d, blob(x, y, 34, 30, wobble=0.06, k=3), POTATO, 5)
    save(im, "pot_sausage.png")


def aromatics_in_pot():
    im, d = canvas(528, 488)
    random.seed(31)
    for i in range(12):
        a = random.random() * 2 * math.pi
        rr = random.random() * 170
        x, y = 264 + rr * math.cos(a), 244 + rr * 0.9 * math.sin(a)
        if i % 3 == 0:
            d.pieslice(S([x - 34, y - 26, x + 34, y + 40]), 180, 360, fill=LEMON, outline=INK, width=S(4))
        else:
            d.ellipse(S([x - 30, y - 24, x + 30, y + 24]), outline=(236, 214, 236, 255), width=S(6))
    save(im, "pot_aromatics.png")


# ramen ---------------------------------------------------------------

def veg(name):
    if name == "carrot":
        im, d = canvas(300, 120)
        poly(d, [(20, 40), (260, 50), (270, 60), (260, 72), (20, 84)], (246, 140, 50, 255), 6)
        for x in (70, 130, 190):
            line(d, [(x, 48), (x + 6, 60)], (200, 100, 40, 255), 4)
        for a in (-0.5, 0, 0.5):
            line(d, [(20, 62), (20 - 50 * math.cos(a), 62 + 40 * math.sin(a))], GREEN, 10)
    elif name == "celery":
        im, d = canvas(320, 110)
        rrect(d, (20, 30, 300, 80), 24, (170, 210, 120, 255), 6)
        for y in (44, 56, 68):
            line(d, [(40, y), (280, y)], (140, 186, 96, 255), 3)
        poly(d, blob(290, 40, 30, 26, wobble=0.2, k=6), GREEN, 4)
    elif name == "onion_half":
        im, d = canvas(220, 200)
        ell(d, (10, 20, 210, 190), (236, 214, 236, 255), 6)
        for r in (70, 46, 24):
            d.ellipse(S([110 - r, 105 - r * 0.8, 110 + r, 105 + r * 0.8]), outline=(200, 160, 200, 255), width=S(5))
    elif name == "ginger":
        im, d = canvas(240, 160)
        for x, y, rx, ry in [(80, 90, 60, 40), (150, 70, 50, 34), (180, 120, 40, 30)]:
            poly(d, blob(x, y, rx, ry, wobble=0.1, k=4), (226, 190, 120, 255), 5)
    elif name == "leek":
        im, d = canvas(340, 120)
        rrect(d, (10, 36, 200, 86), 24, (240, 244, 220, 255), 6)
        poly(d, [(190, 36), (330, 10), (330, 60), (190, 86)], GREEN_D, 6)
        line(d, [(200, 60), (320, 36)], GREEN, 6)
    elif name == "leek_sliced":
        im, d = canvas(260, 200)
        for i in range(9):
            x, y = 50 + (i % 3) * 80, 50 + (i // 3) * 54
            d.ellipse(S([x - 32, y - 22, x + 32, y + 22]), fill=(230, 240, 200, 255), outline=INK, width=S(4))
            d.ellipse(S([x - 16, y - 10, x + 16, y + 10]), outline=GREEN, width=S(4))
    elif name == "spinach":
        im, d = canvas(260, 220)
        for x, y, a in [(90, 110, 0), (160, 90, 1), (130, 150, 2), (190, 150, 3)]:
            poly(d, blob(x, y, 56, 40, wobble=0.08, k=5, rot=a), GREEN_D, 5)
            line(d, [(x - 40, y + 4), (x + 40, y - 4)], GREEN, 4)
    elif name == "carrot_sticks":
        im, d = canvas(240, 180)
        for i in range(8):
            x = 40 + i * 22
            line(d, [(x, 30), (x + 20, 150)], INK, 16)
            line(d, [(x, 30), (x + 20, 150)], (246, 140, 50, 255), 10)
    save(im, name + ".png")


def pork(stage):
    im, d = canvas(320, 240)
    if stage == "shredded":
        random.seed(41)
        for i in range(36):
            x, y = random.randint(40, 260), random.randint(40, 190)
            a = random.random() * math.pi
            line(d, [(x, y), (x + 50 * math.cos(a), y + 30 * math.sin(a))], INK, 14)
            line(d, [(x, y), (x + 50 * math.cos(a), y + 30 * math.sin(a))], (186, 110, 70, 255), 8)
    else:
        col = (236, 150, 140, 255) if stage == "raw" else (150, 80, 44, 255)
        poly(d, blob(160, 120, 140, 96, wobble=0.07, k=3), col, 7)
        fat = (250, 230, 220, 255) if stage == "raw" else (214, 140, 80, 255)
        d.arc(S([50, 50, 270, 190]), 150, 260, fill=fat, width=S(14))
        if stage == "seared":
            for i in range(5):
                line(d, [(90 + i * 34, 60), (70 + i * 34, 180)], (100, 50, 30, 255), 7)
    save(im, "pork_%s.png" % stage)


def egg(name, cracked=False):
    im, d = canvas(160, 200)
    if name == "egg_half":
        im, d = canvas(200, 160)
        ell(d, (10, 10, 190, 150), (255, 250, 240, 255), 6)
        ell(d, (56, 40, 144, 120), (250, 160, 40, 255), 4)
        ell(d, (76, 56, 124, 104), (255, 200, 80, 255), 0)
    elif name == "egg_soft":
        ell(d, (14, 10, 146, 190), (240, 220, 190, 255), 6)
        shine(d, (24, 20, 136, 180), 200, 250, 8)
    else:
        ell(d, (14, 10, 146, 190), (250, 236, 214, 255), 6)
        shine(d, (24, 20, 136, 180), 200, 250, 8)
    save(im, name + ".png")


def noodles(name):
    if name == "noodles_dry":
        im, d = canvas(280, 200)
        rrect(d, (14, 20, 266, 180), 30, (250, 222, 140, 255), 6)
        for i in range(12):
            d.arc(S([20 + i * 18, 30, 80 + i * 18, 170]), 260, 460, fill=(226, 190, 100, 255), width=S(4))
    elif name == "noodles_cooked":
        im, d = canvas(300, 240)
        for i in range(22):
            x, y = random.randint(30, 170), random.randint(40, 140)
            d.arc(S([x, y, x + 110, y + 80]), random.randint(0, 120), random.randint(220, 360), fill=INK, width=S(12))
            d.arc(S([x, y, x + 110, y + 80]), random.randint(0, 120), random.randint(220, 360), fill=(255, 226, 140, 255), width=S(7))
    elif name == "fettuccine":
        im, d = canvas(300, 220)
        for i in range(9):
            y = 30 + i * 18
            line(d, [(20, y), (280, y + 10)], INK, 16)
            line(d, [(20, y), (280, y + 10)], (250, 226, 150, 255), 10)
    elif name == "fettuccine_cooked":
        im, d = canvas(320, 260)
        random.seed(51)
        for i in range(18):
            x, y = random.randint(20, 180), random.randint(30, 150)
            a0 = random.randint(0, 120)
            d.arc(S([x, y, x + 130, y + 90]), a0, a0 + 200, fill=INK, width=S(16))
            d.arc(S([x, y, x + 130, y + 90]), a0, a0 + 200, fill=(255, 232, 160, 255), width=S(10))
    save(im, name + ".png")


def broth_layer(name, color):
    im, d = canvas(520, 520)
    ell(d, (0, 0, 520, 520), color, 0)
    d.arc(S([30, 30, 490, 490]), 200, 280, fill=(255, 255, 255, 90), width=S(10))
    for i in range(10):
        x, y = random.randint(80, 420), random.randint(80, 420)
        r = random.randint(10, 22)
        ell(d, (x, y, x + r, y + r), (255, 200, 120, 140), 0)
    save(im, name)


def garnish():
    im, d = canvas(520, 520)
    random.seed(61)
    for i in range(70):
        x, y = random.randint(110, 410), random.randint(110, 410)
        if (x - 260) ** 2 + (y - 260) ** 2 > 190 ** 2:
            continue
        k = i % 3
        if k == 0:
            ell(d, (x, y, x + 8, y + 5), CREAM, 0)
        elif k == 1:
            d.ellipse(S([x, y, x + 18, y + 14]), outline=GREEN, width=S(4))
        else:
            ell(d, (x, y, x + 7, y + 7), (220, 50, 40, 255), 0)
    save(im, "garnish.png")


# alfredo -------------------------------------------------------------

def parmesan():
    im, d = canvas(260, 200)
    poly(d, [(20, 160), (240, 160), (200, 40)], (252, 222, 130, 255), 6)
    poly(d, [(20, 160), (200, 40), (190, 30), (14, 150)], (236, 190, 100, 255), 5)
    for i in range(6):
        x, y = random.randint(100, 200), random.randint(100, 150)
        ell(d, (x, y, x + 10, y + 8), (236, 200, 110, 255), 0)
    save(im, "parmesan.png")


def chicken_sliced():
    """Seared chicken breast cut into a fan of slices."""
    im, d = canvas(320, 200)
    for i in range(5):
        x = 60 + i * 48
        y = 100 + (i - 2) ** 2 * 4
        poly(d, blob(x, y, 42, 74, wobble=0.04, k=2, rot=i), (214, 140, 70, 255), 5)
        poly(d, blob(x + 10, y, 22, 60, wobble=0.03, k=2), (250, 226, 196, 255), 0)
        line(d, [(x - 30, y - 40), (x - 18, y + 40)], (150, 80, 36, 255), 6)
    save(im, "chicken_sliced.png")


def chicken_breast(name, golden):
    im, d = canvas(320, 220)
    col = (214, 140, 70, 255) if golden else (244, 176, 160, 255)
    poly(d, blob(160, 110, 140, 80, wobble=0.1, k=2, rot=0.5), col, 6)
    if golden:
        for i in range(4):
            line(d, [(90 + i * 44, 50), (70 + i * 44, 170)], (140, 76, 36, 255), 7)
    else:
        d.arc(S([60, 50, 260, 170]), 200, 280, fill=(255, 220, 210, 255), width=S(10))
    save(im, name)


def dish_card(name):
    """Finished dishes for the picker and the final plate shot."""
    im, d = canvas(560, 440)
    random.seed(71)
    if name == "boil":
        rrect(d, (20, 60, 540, 420), 30, STEEL, 7)
        rrect(d, (44, 84, 516, 396), 20, (176, 132, 92, 255), 5)
        sub = Image.open(os.path.join(OUT, "boil_spread.png")).resize((460, 300))
        im.alpha_composite(sub.resize((460 * SS, 300 * SS)), (50 * SS, 90 * SS))
    elif name == "ramen":
        for nm, sz in (("ramen_bowl.png", 400), ("ramen_broth.png", 330), ("noodles_cooked.png", 260)):
            sub = Image.open(os.path.join(OUT, nm)).convert("RGBA").resize((sz * SS, int(sz * (1 if "bowl" in nm or "broth" in nm else 0.8)) * SS))
            im.alpha_composite(sub, ((280 - sz // 2) * SS, (230 - sub.height // SS // 2) * SS))
        for nm, x, y, w in (("pork_shredded.png", 190, 190, 140), ("egg_half.png", 340, 180, 110), ("egg_half.png", 370, 260, 100),
                            ("leek_sliced.png", 210, 280, 110), ("spinach.png", 300, 300, 110), ("garnish.png", 280, 230, 330)):
            sub = Image.open(os.path.join(OUT, nm)).convert("RGBA")
            h = int(w * sub.height / sub.width)
            sub = sub.resize((w * SS, h * SS))
            im.alpha_composite(sub, ((x - w // 2) * SS, (y - h // 2) * SS))
    elif name == "alfredo":
        ell(d, (30, 60, 530, 420), (250, 244, 236, 255), 7)
        ell(d, (70, 90, 490, 390), (255, 250, 244, 255), 0)
        for nm, x, y, w in (("fettuccine_cooked.png", 280, 230, 340), ("alfredo_sauce.png", 280, 230, 300), ("chicken_sliced.png", 290, 200, 220)):
            sub = Image.open(os.path.join(OUT, nm)).convert("RGBA")
            h = int(w * sub.height / sub.width)
            sub = sub.resize((w * SS, h * SS))
            if nm == "alfredo_sauce.png":
                a = sub.getchannel("A").point(lambda v: v * 0.55)
                sub.putalpha(a)
            im.alpha_composite(sub, ((x - w // 2) * SS, (y - h // 2) * SS))
        for i in range(16):
            x, y = random.randint(140, 420), random.randint(130, 330)
            ell(d, (x, y, x + 10, y + 10), (100, 160, 60, 255), 0)
    save(im, "dish_%s.png" % name)


# exam dishes: wellington and shrimp & grits ---------------------------

def beef(stage):
    im, d = canvas(340, 200)
    col = (200, 60, 64, 255) if stage == "raw" else (110, 58, 40, 255)
    rrect(d, (14, 30, 326, 176), 70, col, 7)
    if stage == "raw":
        for i in range(6):
            x = random.randint(60, 280)
            d.arc(S([x - 40, 60, x + 40, 150]), 200, 320, fill=(240, 150, 150, 255), width=S(5))
    else:
        for i in range(6):
            line(d, [(70 + i * 40, 46), (50 + i * 40, 160)], (70, 34, 24, 255), 7)
        shine(d, (24, 40, 316, 166), 200, 250, 8)
    save(im, "beef_%s.png" % stage)


def mushrooms():
    im, d = canvas(300, 220)
    for x, y in [(90, 90), (190, 80), (140, 150), (230, 150)]:
        rrect(d, (x - 14, y, x + 14, y + 50), 10, (240, 226, 200, 255), 5)
        d.pieslice(S([x - 50, y - 40, x + 50, y + 30]), 180, 360, fill=(170, 120, 80, 255), outline=INK, width=S(5))
    save(im, "mushrooms.png")


def wellington(stage):
    im, d = canvas(420, 240)
    col = (250, 226, 170, 255) if stage == "raw" else (226, 150, 60, 255)
    rrect(d, (14, 40, 406, 220), 80, col, 7)
    for i in range(7):
        x = 70 + i * 46
        line(d, [(x, 60), (x + 24, 200)], (255, 240, 200, 255) if stage == "raw" else (180, 100, 40, 255), 6)
    if stage != "raw":
        shine(d, (24, 50, 396, 210), 200, 250, 10)
    save(im, "wellington_%s.png" % stage)


def wellington_plate():
    im, d = canvas(560, 440)
    ell(d, (30, 60, 530, 420), (250, 244, 236, 255), 7)
    ell(d, (70, 90, 490, 390), (255, 250, 244, 255), 0)
    for k, x in enumerate((170, 280, 390)):
        rrect(d, (x - 50, 150, x + 50, 300), 30, (226, 150, 60, 255), 6)
        rrect(d, (x - 36, 166, x + 36, 284), 22, (150, 110, 70, 255), 0)
        rrect(d, (x - 26, 178, x + 26, 272), 18, (214, 90, 90, 255), 0)
        rrect(d, (x - 12, 196, x + 12, 254), 10, (236, 130, 130, 255), 0)
    for i in range(10):
        x, y = random.randint(140, 420), random.randint(310, 350)
        ell(d, (x, y, x + 12, y + 12), (100, 160, 60, 255), 0)
    d.arc(S([110, 300, 450, 380]), 10, 170, fill=(120, 50, 40, 255), width=S(8))
    save(im, "wellington_plate.png")


def grits(stage):
    im, d = canvas(360, 300)
    ell(d, (10, 40, 350, 290), (60, 50, 46, 255), 7)
    col = (250, 240, 214, 255) if stage == "raw" else (255, 226, 150, 255)
    ell(d, (36, 62, 324, 268), col, 0)
    for i in range(30):
        x, y = random.randint(70, 280), random.randint(90, 230)
        ell(d, (x, y, x + 8, y + 6), (236, 220, 180, 255) if stage == "raw" else (255, 244, 200, 255), 0)
    if stage != "raw":
        d.arc(S([60, 80, 300, 250]), 200, 280, fill=(255, 250, 230, 255), width=S(10))
    save(im, "grits_%s.png" % stage)


def grits_plate():
    im, d = canvas(560, 440)
    ell(d, (30, 60, 530, 420), (250, 244, 236, 255), 7)
    ell(d, (90, 110, 470, 370), (255, 226, 150, 255), 0)
    d.arc(S([120, 130, 440, 350]), 200, 280, fill=(255, 250, 230, 255), width=S(12))
    sub = Image.open(os.path.join(OUT, "butter_sauce.png")).convert("RGBA").resize((300 * SS, 300 * SS))
    a = sub.getchannel("A").point(lambda v: v * 0.6)
    sub.putalpha(a)
    im.alpha_composite(sub, (130 * SS, 90 * SS))
    sub = Image.open(os.path.join(OUT, "shrimp.png")).convert("RGBA").resize((300 * SS, 240 * SS))
    im.alpha_composite(sub, (130 * SS, 110 * SS))
    for i in range(14):
        x, y = random.randint(150, 410), random.randint(140, 330)
        ell(d, (x, y, x + 10, y + 10), (100, 160, 60, 255), 0)
    save(im, "grits_plate.png")


if __name__ == "__main__":
    stockpot(); tray(); strainer(); tongs(); saucepan(); ramen_bowl(); ice_bowl(); water_pot_small()
    pot_fill("pot_water.png", (150, 196, 220, 255), bubbles=(230, 244, 250, 255))
    pot_fill("pot_broth.png", BROTH, bubbles=(255, 190, 120, 255), foam=(240, 140, 80, 255))
    pot_fill("pot_stock.png", (200, 140, 80, 255), bubbles=(240, 200, 140, 255))
    bottle("boil_liquid.png", (200, 60, 40, 255), (60, 40, 30, 255), "BOIL", "liquid")
    bottle("soy.png", (70, 40, 30, 255), (220, 60, 40, 255), "SOY")
    bottle("mirin.png", (240, 220, 170, 255), (200, 160, 60, 255), "MIRIN")
    bottle("hot_sauce.png", (220, 60, 40, 255), (250, 240, 220, 255), "HOT", "sauce", w=130, h=280)
    shaker("cajun.png", (226, 98, 50, 255), (60, 40, 30, 255), "CAJUN")
    shaker("bay.png", (250, 200, 70, 255), (40, 90, 160, 255), "BAY")
    shaker("paprika.png", (190, 50, 40, 255), (60, 40, 30, 255), "PAPRIKA")
    tub("gochujang.png", (200, 50, 40, 255), (150, 30, 30, 255), "GOCHU")
    carton("cream.png", (250, 248, 240, 255), (120, 170, 220, 255), "CREAM")
    carton("stock.png", (236, 200, 120, 255), (200, 110, 60, 255), "STOCK")
    seasoning_bag(); sausage(); potatoes(); corn(); corn("corn_cooked.png", True); crab()
    shrimp("shrimp_raw.png", SHRIMP_RAW); shrimp("shrimp.png", SHRIMP)
    lemon_wedges(); onion_rings(); butter(); garlic_minced()
    sauce_layer("butter_sauce.png", (240, 150, 50, 200), spots=(190, 60, 30, 220))
    sauce_layer("alfredo_sauce.png", (255, 244, 214, 235), spots=(236, 220, 180, 255))
    sauce_layer("garlic_butter.png", (255, 214, 110, 230), spots=(250, 240, 214, 255))
    tray_sauce(); boil_spread(); boil_in_pot("pot_raw.png", False); boil_in_pot("pot_cooked.png", True)
    sausage_potato_in_pot(); aromatics_in_pot()
    for v in ("carrot", "celery", "onion_half", "ginger", "leek", "leek_sliced", "spinach", "carrot_sticks"):
        veg(v)
    for st in ("raw", "seared", "shredded"):
        pork(st)
    egg("egg"); egg("egg_soft"); egg("egg_half")
    for n in ("noodles_dry", "noodles_cooked", "fettuccine", "fettuccine_cooked"):
        noodles(n)
    broth_layer("ramen_broth.png", (196, 110, 60, 255))
    garnish(); parmesan(); chicken_sliced()
    chicken_breast("chicken_raw.png", False); chicken_breast("chicken_golden.png", True)
    dish_card("boil"); dish_card("ramen"); dish_card("alfredo")
    beef("raw"); beef("seared"); mushrooms(); wellington("raw"); wellington("baked"); wellington_plate()
    grits("raw"); grits("cooked"); grits_plate()
