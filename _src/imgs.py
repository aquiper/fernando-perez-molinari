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

def og_info(rel):
    """Absolute URL and pixel size of the file used as og:image.
    Fixed cards (og-*.jpg) are served as-is; other photos use the largest srcset variant."""
    src = os.path.join(ROOT, 'assets', rel)
    if os.path.basename(rel).startswith('og-') or not rel.startswith('img/'):
        im = Image.open(src)
        w, h = im.size
        return '/assets/' + rel, w, h
    v = variants(rel)
    ww = v['set'][-1][0]
    hh = max(1, round(v['h'] * ww / v['w']))
    return v['big'], ww, hh

def ensure_og_home():
    """1200×630 sharing card: the Horse of light photograph on the site's dark ground, uncropped."""
    dest_rel = 'img/og-home.jpg'
    dest = os.path.join(ROOT, 'assets', dest_rel)
    src = os.path.join(ROOT, 'assets', 'img/B5opCfgHKAB.jpg')
    if os.path.exists(dest) and os.path.exists(src) and os.path.getmtime(dest) >= os.path.getmtime(src):
        return dest_rel
    W, H, pad = 1200, 630, 40
    canvas = Image.new('RGB', (W, H), (7, 6, 10))
    im = ImageOps.exif_transpose(Image.open(src)).convert('RGB')
    ratio = min((W - 2 * pad) / im.width, (H - 2 * pad) / im.height)
    nw, nh = max(1, int(im.width * ratio)), max(1, int(im.height * ratio))
    im = im.resize((nw, nh), Image.LANCZOS)
    canvas.paste(im, ((W - nw) // 2, (H - nh) // 2))
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    canvas.save(dest, 'JPEG', quality=90, optimize=True, progressive=True)
    return dest_rel
