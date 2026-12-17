# Hướng dẫn tiếp tục (cho Claude ở tài khoản/chat mới)

Website: https://nguyentiendung010804.github.io/portfolio/ — repo này, GitHub Pages từ nhánh `main` (thư mục gốc).

## Nguồn nội dung
- Nội dung gốc là artifact Claude Design "Portfolio": https://claude.ai/artifact/DcQDdHnPgKTMa8zgrzm15E
  (slug `661f0118-3cd0-4770-8430-7961d15e1745`). File thiết kế: `project/Main.dc.html`.
- Ảnh tải công khai tại `https://661f0118-3cd0-4770-8430-7961d15e1745.frame.claudeusercontent.com/_blob/<id>`.
- Tool artifact chỉ đọc được `Main.dc.html` từ tài khoản sở hữu artifact. Nếu chuyển tài khoản, người dùng
  tạo bản sao artifact trong tài khoản mới, rồi sửa origin/slug trong `_tools/build.py`.

## Bản sao nguồn (để chuyển sang tài khoản Claude mới)
- `_source/Main.dc.html`: file thiết kế Claude Design mới nhất (lưu ngày 15/12/2026).
- `_source/blobs/<id>`: ảnh gốc độ phân giải đầy đủ; trong Main.dc.html chúng được gọi là `/_blob/<id>`.
- Dựng lại artifact ở tài khoản mới: tạo artifact từ type Design, upload từng ảnh trong `_source/blobs/`
  làm asset (upload_asset), thay `/_blob/<id>` cũ bằng URL asset mới, rồi đặt nội dung vào `project/Main.dc.html`.
  Sau đó sửa origin trong `_tools/build.py` sang artifact mới.

## Cập nhật web từ artifact ("cập nhật web")
1. Đọc `project/Main.dc.html` của artifact (read_file), lưu ra file, bỏ thẻ bọc untrusted-document.
2. `python3 _tools/build.py Main.dc.html .` — tự tải ảnh, dựng `index.html`, thêm giao diện điện thoại (`_tools/mobile.py`),
   tự host Google Fonts (`fonts/`), nén ảnh, lazy-load. Thu nhỏ trang 80% bằng style `#pf-scale`
   chỉ áp dụng cho màn hình > 760px; dưới 760px dùng style `#pf-mobile` (cả hai do `_tools/mobile.py` chèn).
3. Kiểm tra bằng Playwright (không có ảnh lỗi), commit, push. Pages cập nhật sau ~1 phút.

## Góp ý của mentor (ĐÃ GỠ khỏi web ngày 15/12/2026 theo yêu cầu; `_tools/strip.py` gỡ cả ô [QR]. Thông tin dưới đây chỉ để tham khảo nếu muốn bật lại)
- `comments.js` + Google Apps Script web app (code: `_tools/Code.gs`), lưu vào Google Sheet
  "Portfolio – Góp ý của mentor" (Google Drive của chủ website), tab đầu tiên. Tab "Lưu trữ 08-11" = góp ý cũ.
- URL web app nằm trong `index.html` và `_tools/build.py` (`window.PFC_API`). Sửa script: mở dự án Apps Script,
  dán code, Triển khai > Quản lý > Chỉnh sửa > Phiên bản mới (giữ nguyên URL).
- Mỗi góp ý có mã sửa bí mật lưu ở trình duyệt người gửi; chỉ người gửi sửa/xoá được trên web.
- Ở Trung Quốc Google bị chặn nên nút góp ý tự ẩn.

## PDF (< 2 MB để nộp)
`bash _tools/pdf/make_pdf.sh Portfolio_NguyenTienDung_nho.pdf` — chữ vector, phông tĩnh, ảnh JPEG đúng
độ phân giải hiển thị, chất lượng 60. Nếu > 2 MB thì giảm tham số cuối của shrink.py (0.8 → 0.75) hoặc 60 → 55.
