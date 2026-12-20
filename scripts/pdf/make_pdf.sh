#!/bin/bash
# Build the <2 MB PDF of the site. Usage: bash scripts/pdf/make_pdf.sh OUTPUT.pdf   (run from repo root)
set -e
OUT=${1:-Portfolio_NguyenTienDung_nho.pdf}; HERE=$(cd "$(dirname "$0")" && pwd); ROOT=$(cd "$HERE/../.." && pwd)
pip install -q pikepdf playwright --break-system-packages >/dev/null 2>&1 || true
# Static (non-variable) fonts so Chrome embeds compact TrueType instead of Type3 outlines
U='https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,16,300;0,16,400;0,16,500;0,16,600;0,16,700;1,16,300;1,16,400;1,16,500;1,16,600&family=Geist:wght@300;400;500;600;700&family=Geist+Mono:wght@400;500&family=Noto+Serif+SC:wght@500;700&family=Pinyon+Script&display=swap'
mkdir -p "$ROOT/pfont"; curl -sS -A "Mozilla/5.0 (Windows NT 6.1; WOW64; rv:40.0) Gecko/20100101 Firefox/40.1" "$U" -o /tmp/old.css
grep -oE "url\(https://[^)]+\)" /tmp/old.css | sed 's/url(//;s/)//' | while read u; do f="$ROOT/pfont/$(echo $u | md5sum | cut -c1-12).woff2"; [ -f "$f" ] || curl -sS -o "$f" "$u"; done
python3 -c "
import re,hashlib;css=open('/tmp/old.css').read()
open('$ROOT/pfont/print.css','w').write(re.sub(r'url\((https://[^)]+)\)',lambda m:'url(/pfont/'+hashlib.md5((m.group(1)+'\n').encode()).hexdigest()[:12]+'.woff2)',css))"
(cd "$ROOT" && python3 -m http.server 8774 >/dev/null 2>&1 & echo $! > /tmp/pdfsrv.pid); sleep 1
python3 "$HERE/mkpdf.py" 1.25 0.7 /tmp/raw.pdf
python3 "$HERE/shrink.py" /tmp/raw.pdf "$OUT" 60 0.8
kill $(cat /tmp/pdfsrv.pid); rm -rf "$ROOT/pfont"
ls -l "$OUT"
