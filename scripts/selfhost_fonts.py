"""Download Google Fonts used by index.html into fonts/, keep only subsets the page's text needs.
Usage: python3 selfhost_fonts.py SITE_DIR"""
import re, sys, os, hashlib, subprocess, html as H
site = sys.argv[1]; idx = os.path.join(site, 'index.html'); s = open(idx).read()
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36'
text = H.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', s, flags=re.S)))
chars = {ord(c) for c in text} | set(range(0x20, 0x7f))
def covers(rng):
    for part in rng.split(','):
        part = part.strip().replace('U+', '')
        if '?' in part: lo, hi = int(part.replace('?', '0'), 16), int(part.replace('?', 'F'), 16)
        elif '-' in part: lo, hi = (int(x, 16) for x in part.split('-'))
        else: lo = hi = int(part, 16)
        if any(lo <= c <= hi for c in chars): return True
    return False
os.makedirs(os.path.join(site, 'fonts'), exist_ok=True)
links = re.findall(r'<link[^>]+href="(https://fonts\.googleapis\.com/[^"]+)"[^>]*>', s)
out, n = [], 0
for href in links:
    css = subprocess.run(['curl', '-sS', '-A', UA, H.unescape(href)], capture_output=True, text=True, check=True).stdout
    for block in re.findall(r'@font-face\s*{[^}]*}', css):
        m = re.search(r'unicode-range:\s*([^;]+);', block)
        if m and not covers(m.group(1)): continue
        url = re.search(r'url\((https://[^)]+)\)', block).group(1)
        name = hashlib.md5(url.encode()).hexdigest()[:12] + '.woff2'
        p = os.path.join(site, 'fonts', name)
        if not os.path.exists(p): subprocess.run(['curl', '-sS', '-o', p, url], check=True); n += 1
        out.append(block.replace(url, name))
open(os.path.join(site, 'fonts', 'fonts.css'), 'w').write('\n'.join(out) + '\n')
s = re.sub(r'<link[^>]+href="https://fonts\.googleapis\.com/[^"]+"[^>]*>\s*', '', s)
s = re.sub(r'<link[^>]+href="https://fonts\.gstatic\.com"[^>]*>\s*', '', s)
s = s.replace('</head>', '<link rel="stylesheet" href="fonts/fonts.css">\n</head>', 1)
open(idx, 'w').write(s)
print(len(out), 'faces,', n, 'files')
