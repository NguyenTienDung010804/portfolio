"""Shrink img/* for slow networks: max 1800px, JPEG q80 progressive; opaque PNGs become JPEG, PNGs with alpha become WebP.
Rewrites references in index.html. Usage: python3 compress_images.py SITE_DIR"""
import os, sys
from PIL import Image
site = sys.argv[1]; d = os.path.join(site, 'img'); idx = os.path.join(site, 'index.html'); html = open(idx).read()
before = after = 0
for f in sorted(os.listdir(d)):
    p = os.path.join(d, f); base, ext = os.path.splitext(f); before += os.path.getsize(p)
    im = Image.open(p); im.load()
    if max(im.size) > 1800: im.thumbnail((1800, 1800), Image.LANCZOS)
    alpha = im.mode in ('RGBA', 'LA', 'P') and im.convert('RGBA').getextrema()[3][0] < 255
    if alpha: new, kw = base + '.webp', dict(format='WEBP', quality=82, method=6)
    else: new, kw = base + '.jpg', dict(format='JPEG', quality=80, optimize=True, progressive=True); im = im.convert('RGB')
    tmp = os.path.join(d, new + '.tmp'); im.save(tmp, **kw)
    if new == f and os.path.getsize(tmp) >= os.path.getsize(p): os.remove(tmp); after += os.path.getsize(p); continue
    os.remove(p); os.rename(tmp, os.path.join(d, new)); after += os.path.getsize(os.path.join(d, new))
    if new != f: html = html.replace('img/' + f, 'img/' + new)
open(idx, 'w').write(html)
print(f'{before/1e6:.1f} MB -> {after/1e6:.1f} MB')
