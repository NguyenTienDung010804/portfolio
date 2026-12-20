"""Build the static site from the design source. Usage: python3 build.py main.html REPO_DIR"""
import re, os, sys, subprocess, json
src, out = sys.argv[1], sys.argv[2]
t = open(src).read()
origin = os.environ.get('IMAGE_HOST', '')  # optional remote host for images not in design/blobs
here0 = os.path.dirname(os.path.abspath(__file__))
src_blobs = os.path.join(here0, '..', 'design', 'blobs')
# Uploaded image ids map back to the full-resolution originals kept in design/blobs.
bmap = json.load(open(os.path.join(here0, '..', 'design', 'blob_map.json')))
imgdir = os.path.join(out, 'img'); os.makedirs(imgdir, exist_ok=True)
for f in os.listdir(imgdir): os.remove(os.path.join(imgdir, f))
names = {}
EXT = {'image/png': '.png', 'image/webp': '.webp', 'image/gif': '.gif', 'image/svg+xml': '.svg', 'image/jpeg': '.jpg'}
import shutil
for bid in sorted(set(re.findall(r'/_blob/([0-9a-f]+)', t))):
    local = os.path.join(src_blobs, bmap.get(bid, bid))
    fid = bmap.get(bid, bid)  # keep the original file names so the repo does not churn
    tmp = os.path.join(imgdir, fid)
    if os.path.exists(local):
        shutil.copy(local, tmp)
        ct = subprocess.run(['file', '-b', '--mime-type', tmp], capture_output=True, text=True, check=True).stdout.strip()
    else:  # a new image added in the design: download it (needs IMAGE_HOST)
        ct = subprocess.run(['curl', '-sS', '-f', '-o', tmp, '-w', '%{content_type}', f'{origin}/_blob/{bid}'], capture_output=True, text=True, check=True).stdout
    ext = EXT.get(ct.split(';')[0], '.jpg')
    os.rename(tmp, tmp + ext); names[bid] = fid + ext
helmet = re.search(r'<helmet>(.*?)</helmet>', t, re.S).group(1)
body = re.search(r'</helmet>(.*?)</x-dc>', t, re.S).group(1)
title = re.search(r'<title>.*?</title>', t).group(0)
fix = lambda s: re.sub(r'/_blob/([0-9a-f]+)', lambda m: 'img/' + names[m.group(1)], s)
import hashlib
_cj = os.path.join(out, 'comments.js')  # comment mode was removed; strip.py drops the tag anyway
ver = hashlib.md5(open(_cj, 'rb').read()).hexdigest()[:8] if os.path.exists(_cj) else '0'
open(os.path.join(out, 'index.html'), 'w').write(
    f'<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n{title}\n{fix(helmet)}\n<style id="pf-scale">body > :not([id^="pfc-"]):not(.pfc-pop){{zoom:.8}}</style>\n</head>\n<body>\n{fix(body)}\n<script>window.PFC_API="https://script.google.com/macros/s/AKfycbyQ06l4YIH_-Jl6RyuPqZngkhguKNeQVLRCsvALCMFCiFzRrBTey3BtrYDBbGGF1bge_Q/exec"</script>\n<script src="comments.js?v={ver}" defer></script>\n<script>if(!sessionStorage.pfv){{sessionStorage.pfv=1;fetch("https://portfolio-visit-orcin.vercel.app/api/visit").then(r=>r.status==200&&r.json()).then(j=>{{if(!j)return;var d=j.data;d["Trang"]=location.href;d["Đến từ"]=document.referrer||"(mở trực tiếp)";d["Thiết bị"]=navigator.userAgent;return fetch(j.url,{{method:"POST",headers:{{"Content-Type":"application/json",Accept:"application/json"}},body:JSON.stringify(d)}})}}).catch(()=>{{}})}}</script>\n</body>\n</html>\n')
print(len(names), 'images')

# China-friendly post-processing: self-host Google Fonts, shrink images, lazy-load images after the first two.
here = os.path.dirname(os.path.abspath(__file__))
subprocess.run([sys.executable, os.path.join(here, 'selfhost_fonts.py'), out], check=True)
subprocess.run([sys.executable, os.path.join(here, 'compress_images.py'), out], check=True)
_p = os.path.join(out, 'index.html'); _s = open(_p).read(); _i = [0]
def _lazy(m):
    _i[0] += 1; t = m.group(0)
    return t if _i[0] <= 2 or 'loading=' in t else t.replace('<img', '<img loading="lazy" decoding="async"', 1)
open(_p, 'w').write(re.sub(r'<img\b[^>]*>', _lazy, _s))

# Owner asked (15/12/2026) to remove the QR placeholders and the comment mode from the site.
subprocess.run([sys.executable, os.path.join(here, 'strip.py'), out], check=True)

# Phone layout (17/12/2026): stack grids, resize type and photos below 760px; keep the 80% zoom for desktop only.
subprocess.run([sys.executable, os.path.join(here, 'mobile.py'), out], check=True)
