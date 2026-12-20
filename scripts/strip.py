"""Remove [QR] placeholder boxes and the comment mode from index.html. Usage: python3 strip.py SITE_DIR"""
import re, sys, os
p = os.path.join(sys.argv[1], 'index.html'); s = open(p).read()
s = re.sub(r'<div style="display: flex; gap: 20px; justify-content: flex-end; flex-wrap: wrap">\s*(<div[^>]*><div[^>]*>\[QR\]</div>[^<]*</div>\s*)+</div>\s*', '', s)
s = re.sub(r'<div[^>]*><div[^>]*>\[QR\]</div>[^<]*</div>\s*', '', s)
s = re.sub(r'<script>window\.PFC_API=[^<]*</script>\s*', '', s)
s = re.sub(r'<script src="comments\.js[^"]*"[^>]*></script>\s*', '', s)
open(p, 'w').write(s)
