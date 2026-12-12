"""Generates the flat, warm-toned prop art used by the cooking minigames.

Run from the repo root:  python3 tools/make_props.py
Writes PNGs into game/images/props/.
"""
import math, os, random
from PIL import Image, ImageDraw, ImageFilter

OUT = os.path.join(os.path.dirname(__file__), "..", "game", "images", "props")
os.makedirs(OUT, exist_ok=True)
SS = 4  # supersampling
INK = (59, 36, 23, 255)
random.seed(7)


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
    d.ellipse(S(box), fill=fill, outline=outline, width=S(ow) if ow else 0)


def poly(d, pts, fill, ow=5, outline=INK):
    d.polygon([(x * SS, y * SS) for x, y in pts], fill=fill, outline=outline if ow else None, width=S(ow) if ow else 0)


def rrect(d, box, r, fill, ow=5, outline=INK):
    d.rounded_rectangle(S(box), radius=S(r), fill=fill, outline=outline if ow else None, width=S(ow) if ow else 0)


def blob(cx, cy, rx, ry, n=48, wobble=0.0, rot=0.0):
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n
        k = 1 + wobble * math.sin(3 * a + rot)
        pts.append((cx + rx * k * math.cos(a), cy + ry * k * math.sin(a)))
    return pts

# ---------------------------------------------------------------- board

def board():
    im, d = canvas(1160, 660)
    rrect(d, (8, 8, 1000, 652), 60, (204, 140, 82, 255), 7)
    # handle
    rrect(d, (960, 250, 1150, 410), 70, (204, 140, 82, 255), 7)
    rrect(d, (980, 240, 1010, 420), 0, (204, 140, 82, 255), 0)
    ell(d, (1065, 305, 1115, 355), (120, 74, 40, 255), 5)
    # grain
    for i in range(26):
        y = 40 + i * 23 + random.randint(-4, 4)
        x0 = random.randint(40, 200)
        x1 = random.randint(700, 960)
        d.line(S([x0, y, x1, y + random.randint(-6, 6)]), fill=(178, 116, 64, 150), width=S(3))
    # inner bevel
    rrect(d, (30, 30, 978, 630), 46, None, 4, (236, 178, 118, 160))
    save(im, "board.png")

# ---------------------------------------------------------------- onion

def onion(peeled):
    im, d = canvas(440, 440)
    body = (235, 214, 190, 255) if peeled else (196, 120, 62, 255)
    hi = (250, 236, 220, 255) if peeled else (222, 152, 86, 255)
    poly(d, blob(220, 250, 165, 160, wobble=0.03), body, 6)
    # top sprout
    poly(d, [(200, 110), (220, 40), (245, 110)], (150, 170, 80, 255) if peeled else (160, 100, 50, 255), 5)
    # rings / skin lines
    for k in range(4):
        a0 = 200 + k * 10
        d.arc(S([90 + k * 30, 100 + k * 10, 350 - k * 30, 400 - k * 8]), a0, 340 - k * 10, fill=INK if not peeled else (190, 160, 130, 255), width=S(3))
    ell(d, (120, 160, 175, 230), hi, 0)
    # root
    for i in range(7):
        x = 190 + i * 10
        d.line(S([x, 405, x + random.randint(-14, 14), 432]), fill=INK, width=S(3))
    save(im, "onion_peeled.png" if peeled else "onion.png")


def pepper(state):
    im, d = canvas(420, 460)
    red = (214, 58, 40, 255)
    lobes = [(150, 260, 110, 170), (270, 260, 110, 170), (210, 280, 95, 165)]
    for cx, cy, rx, ry in lobes:
        poly(d, blob(cx, cy, rx, ry), red, 6)
    for cx, cy, rx, ry in lobes:
        poly(d, blob(cx, cy, rx - 8, ry - 8), red, 0)
    d.arc(S([110, 120, 230, 420]), 200, 330, fill=(240, 120, 90, 255), width=S(10))
    if state == "whole":
        rrect(d, (178, 70, 242, 120), 18, (90, 130, 50, 255), 5)
        poly(d, [(200, 76), (210, 20), (230, 24), (224, 78)], (100, 140, 55, 255), 5)
    else:
        # cut top: show inner opening
        ell(d, (90, 85, 330, 160), (240, 200, 160, 255), 6)
        ell(d, (110, 97, 310, 150), (226, 92, 64, 255), 0)
        if state == "open":
            ell(d, (175, 100, 245, 150), (246, 232, 180, 255), 4)
            for i in range(14):
                x = 185 + random.randint(0, 50)
                y = 105 + random.randint(0, 35)
                ell(d, (x, y, x + 9, y + 7), (238, 214, 140, 255), 2)
    save(im, {"whole": "pepper.png", "open": "pepper_open.png", "clean": "pepper_clean.png"}[state])


def chicken():
    im, d = canvas(560, 340)
    pts = []
    for i in range(60):
        a = 2 * math.pi * i / 60
        r = 1 + 0.12 * math.sin(2 * a + 0.6) - 0.08 * math.cos(3 * a)
        pts.append((280 + 250 * r * math.cos(a), 170 + 135 * r * math.sin(a) * (0.85 + 0.15 * math.cos(a))))
    poly(d, pts, (246, 178, 160, 255), 6)
    for k in range(5):
        y = 110 + k * 30
        d.arc(S([90, y - 40, 470, y + 60]), 200, 330, fill=(232, 150, 136, 255), width=S(5))
    ell(d, (120, 120, 220, 170), (252, 206, 192, 255), 0)
    save(im, "chicken.png")


def knife():
    im, d = canvas(140, 520)
    poly(d, [(40, 20), (100, 60), (100, 330), (40, 330)], (222, 226, 232, 255), 5)
    d.line(S([90, 70, 90, 320]), fill=(255, 255, 255, 200), width=S(4))
    rrect(d, (30, 330, 110, 500), 22, (92, 52, 28, 255), 5)
    for y in (370, 420, 460):
        ell(d, (62, y, 78, y + 16), (220, 190, 120, 255), 3)
    save(im, "knife.png")


def bowl():
    im, d = canvas(680, 420)
    # rim (back)
    ell(d, (20, 20, 660, 140), (140, 82, 46, 255), 7)
    ell(d, (44, 34, 636, 124), (102, 58, 30, 255), 0)
    # body
    pts = [(20, 80)] + [(340 + 320 * math.cos(a), 80 + 270 * math.sin(a)) for a in [i * math.pi / 40 for i in range(41)]] + [(660, 80)]
    poly(d, pts, (214, 144, 84, 255), 7)
    # foot
    rrect(d, (240, 330, 440, 400), 20, (196, 128, 72, 255), 6)
    poly(d, pts, (214, 144, 84, 255), 7)
    d.arc(S([60, -40, 620, 300]), 20, 160, fill=(236, 178, 118, 255), width=S(12))
    save(im, "bowl.png")


def pan():
    im, d = canvas(900, 330)
    rrect(d, (620, 140, 890, 190), 24, (54, 44, 40, 255), 6)
    ell(d, (20, 30, 660, 310), (60, 50, 46, 255), 7)
    ell(d, (50, 52, 630, 286), (38, 32, 30, 255), 0)
    d.arc(S([60, 56, 620, 284]), 200, 300, fill=(110, 100, 96, 255), width=S(6))
    save(im, "pan.png")


def flame():
    w, h = 160, 260
    im = Image.new("RGBA", (w * SS, h * SS), (0, 0, 0, 0))
    for layer, (col, sc) in enumerate([((255, 112, 40), 1.0), ((255, 170, 60), 0.72), ((255, 236, 160), 0.42)]):
        lay = Image.new("RGBA", im.size, (0, 0, 0, 0))
        ld = ImageDraw.Draw(lay)
        pts = []
        for i in range(60):
            t = i / 59
            y = h - 10 - t * (h - 20) * sc
            ww = (w / 2 - 10) * sc * math.sin(math.pi * (1 - t) ** 0.8) ** 0.9
            pts.append((w / 2 + ww, y))
        pts += [(w - x, y) for x, y in reversed(pts)]
        ld.polygon([(x * SS, y * SS) for x, y in pts], fill=col + (255,))
        im = Image.alpha_composite(im, lay)
    im = im.filter(ImageFilter.GaussianBlur(SS * 1.5))
    save(im, "flame.png")


def tortilla(golden):
    im, d = canvas(560, 220)
    base = (238, 200, 140, 255) if not golden else (218, 150, 70, 255)
    ell(d, (10, 10, 550, 210), base, 6)
    for i in range(16 if golden else 8):
        x = random.randint(80, 460)
        y = random.randint(50, 160)
        ell(d, (x, y, x + 34, y + 14), (176, 98, 40, 200) if golden else (220, 176, 120, 200), 0)
    save(im, "food_golden.png" if golden else "food_raw.png")


def ring():
    im, d = canvas(220, 220)
    ell(d, (10, 10, 210, 210), None, 10, (255, 214, 140, 255))
    ell(d, (30, 30, 190, 190), None, 4, (255, 240, 210, 180))
    save(im, "ring.png")


def glow():
    w = 400
    im = Image.new("RGBA", (w, w), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for r in range(200, 0, -2):
        a = int(255 * (1 - r / 200) ** 2)
        d.ellipse([200 - r, 200 - r, 200 + r, 200 + r], fill=(255, 190, 90, a))
    im.save(os.path.join(OUT, "glow.png"))


def star(full):
    im, d = canvas(220, 220)
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        r = 100 if i % 2 == 0 else 44
        pts.append((110 + r * math.cos(a), 115 + r * math.sin(a)))
    poly(d, pts, (255, 196, 60, 255) if full else (70, 52, 44, 255), 7, (59, 36, 23, 255))
    if full:
        poly(d, [(110, 40), (124, 90), (100, 90)], (255, 236, 160, 255), 0)
    save(im, "star_full.png" if full else "star_empty.png")


def chip():
    im, d = canvas(120, 72)
    rrect(d, (3, 3, 117, 69), 32, (255, 241, 222, 255), 4, (120, 62, 28, 255))
    save(im, "chip.png")


def plate():
    im, d = canvas(720, 720)
    ell(d, (10, 10, 710, 710), (250, 244, 236, 255), 6)
    ell(d, (80, 80, 640, 640), (240, 230, 218, 255), 0)
    d.arc(S([20, 20, 700, 700]), 200, 340, fill=(214, 172, 96, 255), width=S(8))
    save(im, "plate.png")


def dish(name):
    im, d = canvas(560, 440)
    if name == "quesadilla":
        for k, off in enumerate([(0, 0), (150, 40), (60, 150)]):
            ox, oy = off
            poly(d, [(60 + ox, 120 + oy), (300 + ox, 60 + oy), (260 + ox, 260 + oy)], (226, 160, 82, 255), 6)
            for i in range(4):
                d.line(S([110 + ox + i * 40, 110 + oy, 150 + ox + i * 30, 230 + oy]), fill=(150, 86, 40, 255), width=S(6))
            ell(d, (140 + ox, 160 + oy, 175 + ox, 180 + oy), (230, 70, 50, 255), 3)
            ell(d, (190 + ox, 120 + oy, 220 + ox, 140 + oy), (110, 170, 70, 255), 3)
        ell(d, (380, 40, 500, 120), (250, 244, 236, 255), 5)
        ell(d, (395, 52, 485, 100), (130, 180, 70, 255), 0)
    elif name == "wellington":
        rrect(d, (70, 150, 470, 330), 90, (214, 144, 64, 255), 6)
        for i in range(7):
            d.line(S([120 + i * 50, 160, 100 + i * 50, 320]), fill=(176, 100, 40, 255), width=S(5))
        poly(d, [(330, 170), (470, 170), (470, 330), (330, 330)], (130, 50, 46, 255), 6)
        ell(d, (360, 200, 440, 300), (206, 90, 90, 255), 0)
        for i in range(5):
            ell(d, (60 + i * 90, 350, 110 + i * 90, 380), (110, 150, 60, 255), 3)
    elif name == "grits":
        ell(d, (40, 60, 520, 400), (248, 228, 168, 255), 6)
        for i in range(7):
            a = i * 2 * math.pi / 7
            x = 280 + 140 * math.cos(a)
            y = 230 + 100 * math.sin(a)
            d.arc(S([x - 50, y - 40, x + 50, y + 40]), 30, 300, fill=(244, 140, 96, 255), width=S(22))
            d.arc(S([x - 50, y - 40, x + 50, y + 40]), 30, 300, fill=INK, width=S(4))
        for i in range(20):
            x = random.randint(120, 440)
            y = random.randint(130, 330)
            ell(d, (x, y, x + 10, y + 10), (100, 160, 60, 255), 0)
    elif name == "boil":
        for i in range(9):
            x = 80 + (i % 3) * 140 + random.randint(-10, 10)
            y = 90 + (i // 3) * 100 + random.randint(-10, 10)
            d.arc(S([x, y, x + 130, y + 90]), 20, 320, fill=(232, 82, 52, 255), width=S(30))
            d.arc(S([x, y, x + 130, y + 90]), 20, 320, fill=INK, width=S(4))
        for x, y in [(110, 300), (300, 320)]:
            rrect(d, (x, y, x + 140, y + 60), 26, (250, 210, 70, 255), 5)
        for x, y in [(230, 250), (420, 200)]:
            ell(d, (x, y, x + 70, y + 60), (210, 180, 140, 255), 5)
    save(im, "dish_%s.png" % name)


board(); onion(False); onion(True)
pepper("whole"); pepper("open"); pepper("clean")
chicken(); knife(); bowl(); pan(); flame(); tortilla(False); tortilla(True)
ring(); glow(); star(True); star(False); chip(); plate()
for n in ("quesadilla", "wellington", "grits", "boil"):
    dish(n)
