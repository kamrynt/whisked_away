"""Turns sprites exported on a white page into transparent PNGs.

The white that touches the page edge (and any white pocket fully enclosed by
background-white, such as the gap between arms and body) becomes transparent;
white inside the outlines (chef coats, eyes) is kept.

usage: python3 tools/key_sprites.py <in_dir> <out_dir> [target_height] [keep_fraction]

keep_fraction crops to the top part of the figure (0.75 = roughly knee-up).
"""
import os, sys
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

src, dst = sys.argv[1], sys.argv[2]
target_h = int(sys.argv[3]) if len(sys.argv) > 3 else 1000
keep = float(sys.argv[4]) if len(sys.argv) > 4 else 1.0
os.makedirs(dst, exist_ok=True)

for f in sorted(os.listdir(src)):
    if not f.endswith(".png"):
        continue
    im = Image.open(os.path.join(src, f)).convert("RGB")
    a = np.asarray(im).astype(np.int16)
    white = (a.min(axis=2) > 236) & ((a.max(axis=2) - a.min(axis=2)) < 14)
    lab, n = ndimage.label(white)
    edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    bg = np.isin(lab, list(edge))
    # enclosed pockets of page white (the gap between an arm and the body) are background too.
    # page white is flat (~253); clothing white is shaded, so most of its pixels sit lower.
    mn = a.min(axis=2)
    sizes = ndimage.sum(white, lab, range(1, n + 1))
    for i, s in enumerate(sizes, start=1):
        if i in edge or s < 5000:
            continue
        region = lab == i
        v = mn[region]
        if (v >= 251).mean() > 0.92 and v.std() < 3.0:
            bg |= region
    # grow the background 1px into the anti-aliased fringe, then feather
    bg = ndimage.binary_dilation(bg, iterations=1)
    alpha = Image.fromarray(np.where(bg, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8))
    out = im.convert("RGBA")
    out.putalpha(alpha)
    bbox = out.getbbox()
    out = out.crop(bbox)
    if keep < 1.0:
        out = out.crop((0, 0, out.width, int(out.height * keep)))
    scale = target_h / out.height
    out = out.resize((int(out.width * scale), target_h), Image.LANCZOS)
    name = f[:-4].replace("_", " ") + ".png"
    out.save(os.path.join(dst, name))
    print(name, out.size)
