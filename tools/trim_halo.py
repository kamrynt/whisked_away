"""Trims the light halo some Canva sprites have around their outline.
usage: python3 tools/trim_halo.py <in_dir> <out_dir> [iterations=12]"""
import sys, os, numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage
src, dst, iters = sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 12
os.makedirs(dst, exist_ok=True)
for f in sorted(os.listdir(src)):
    im = Image.open(os.path.join(src, f)).convert('RGBA'); a = np.asarray(im).astype(int)
    rgb = a[..., :3]; solid = a[..., 3] > 100
    lum = rgb @ [0.3, 0.59, 0.11]
    light = (lum > 135) & ((rgb.max(2) - rgb.min(2)) < 45)
    removed = 0
    for _ in range(iters):
        border = solid & ~ndimage.binary_erosion(solid)
        peel = border & light
        if not peel.any(): break
        solid &= ~peel; removed += peel.sum()
    # small light specks trapped between curls near the edge
    band = solid & ~ndimage.binary_erosion(solid, iterations=14)
    lab, n = ndimage.label(light & band)
    if n:
        sizes = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))
        small = np.isin(lab, np.where(sizes < 600)[0] + 1)
        solid &= ~ndimage.binary_dilation(small, iterations=1)
    solid = ndimage.binary_opening(solid, iterations=1)
    solid = ndimage.binary_erosion(solid, iterations=1)
    al = Image.fromarray((solid * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.7))
    out = Image.fromarray(a.astype(np.uint8)); out.putalpha(al)
    out.save(os.path.join(dst, f)); print(f, removed)
