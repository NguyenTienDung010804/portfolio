#!/usr/bin/env bash
# Dựng lại web từ _source/Main.dc.html rồi đẩy lên main (GitHub Pages tự cập nhật sau ~1 phút).
set -euo pipefail
cd "$(dirname "$0")"
python3 _tools/build.py _source/Main.dc.html .   # đã gồm giao diện điện thoại (mobile.py)
git add -A
git diff --cached --quiet && { echo "Không có thay đổi."; exit 0; }
git commit -qm "${1:-Cập nhật web}"
git push origin HEAD:main
echo "Xong. Web cập nhật sau ~1 phút."
