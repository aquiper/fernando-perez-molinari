# -*- coding: utf-8 -*-
"""Responsive image variants (full frame, never cropped).
Variants are written once to assets/img/r/ and reused on later builds."""
import os
from PIL import Image, ImageOps
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WIDTHS = (480, 960, 1600)
_cache = {}

def variants(rel):
    """rel: path under assets/, e.g. 'img/B5opCfgHKAB.jpg' or 'img/p/picaflor.jpg'.
    Returns dict(w, h, set=[(width, url)], big=url)."""
    if rel in _cache:
        return _cache[rel]
    src = os.path.join(ROOT, 'assets', rel)
    im = Image.open(src)
    im = ImageOps.exif_transpose(im)
    W, H = im.size
    key = rel[4:-4].replace('/', '_') if rel.startswith('img/') else rel[:-4].replace('/', '_')
    out = []
    for w in WIDTHS:
        ww = min(w, W)
        if out and ww <= out[-1][0]:
            break
        dst_rel = f'assets/img/r/{key}-{ww}.jpg'
        dst = os.path.join(ROOT, dst_rel)
        if not os.path.exists(dst) or os.path.getmtime(dst) < os.path.getmtime(src):
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            v = im.convert('RGB')
            if ww < W:
                v = v.resize((ww, round(H * ww / W)), Image.LANCZOS)
            v.save(dst, 'JPEG', quality=82, optimize=True, progressive=True)
        out.append((ww, '/' + dst_rel))
    r = dict(w=W, h=H, set=out, big=out[-1][1], mid=out[min(1, len(out) - 1)][1], small=out[0][1])
    _cache[rel] = r
    return r
