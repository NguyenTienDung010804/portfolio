"""Recompute the inline script hash in the Content-Security-Policy of index.html.

Run after every change to the inline <script>; a stale hash makes the browser block it.
"""
import base64, hashlib, re

html = open("index.html", encoding="utf8").read()
body = re.search(r"<script>(.*?)</script>", html, re.S).group(1)
digest = base64.b64encode(hashlib.sha256(body.encode()).digest()).decode()
html, n = re.subn(r"'sha256-[^']+'", f"'sha256-{digest}'", html, count=1)
assert n == 1, "no script hash found in the policy"
open("index.html", "w", encoding="utf8").write(html)
print(digest)
