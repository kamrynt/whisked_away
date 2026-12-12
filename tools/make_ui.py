"""Warm-toned dialogue box, namebox, and choice buttons. Run: python3 tools/make_ui.py"""
import os
from PIL import Image, ImageDraw, ImageFilter
G = os.path.join(os.path.dirname(__file__), "..", "game", "gui")
SS = 3

def rr(w, h, r, fill, outline=None, ow=0, shadow=False):
    im = Image.new("RGBA", (w * SS, h * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([ow * SS, ow * SS, (w - ow) * SS - 1, (h - ow) * SS - 1], radius=r * SS, fill=fill,
                        outline=outline, width=ow * SS)
    return im.resize((w, h), Image.LANCZOS)

# textbox: 1920x300 area, the box itself centered 1500 wide
tb = Image.new("RGBA", (1920, 300), (0, 0, 0, 0))
box = rr(1560, 250, 26, (34, 20, 14, 232), (255, 160, 70, 255), 3)
glow = Image.new("RGBA", (1920, 300), (0, 0, 0, 0)); glow.paste(rr(1580, 262, 30, (255, 120, 40, 90)), (170, 28), rr(1580, 262, 30, (255, 120, 40, 90)))
glow = glow.filter(ImageFilter.GaussianBlur(12))
tb.alpha_composite(glow); tb.alpha_composite(box, (180, 34))
# little whisk flourish on right
d = ImageDraw.Draw(tb)
for k in range(5):
    d.arc([1640 + k * 6, 60 + k * 4, 1720 - k * 6, 230 - k * 4], 200, 340, fill=(255, 160, 70, 60), width=3)
tb.save(os.path.join(G, "textbox.png"))
nb = rr(360, 64, 32, (255, 150, 60, 255), (59, 36, 23, 255), 3)
nb.save(os.path.join(G, "namebox.png"))
os.makedirs(os.path.join(G, "button"), exist_ok=True)
rr(1100, 78, 39, (34, 20, 14, 215), (255, 160, 70, 120), 2).save(os.path.join(G, "button", "choice_idle_background.png"))
rr(1100, 78, 39, (255, 140, 50, 240), (255, 230, 190, 255), 3).save(os.path.join(G, "button", "choice_hover_background.png"))
# warm overlays for menus
ov = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
for x in range(1920):
    a = int(235 * max(0, 1 - x / 760) ** 1.2)
    d.line([x, 0, x, 1080], fill=(30, 16, 10, a))
ov.save(os.path.join(G, "overlay", "main_menu.png"))
Image.new("RGBA", (1920, 1080), (26, 14, 8, 225)).save(os.path.join(G, "overlay", "game_menu.png"))
Image.new("RGBA", (1920, 1080), (26, 14, 8, 170)).save(os.path.join(G, "overlay", "confirm.png"))
print("ok")
