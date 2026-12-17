# Hướng dẫn tiếp tục (cho Claude ở tài khoản/chat mới)

Website: https://nguyentiendung010804.github.io/portfolio/ — repo này, GitHub Pages từ nhánh `main` (thư mục gốc).

## Nguồn nội dung
- Nội dung gốc là artifact Claude Design **"Portfolio 2"** (tài khoản mới, tạo 17/12/2026): https://claude.ai/artifact/EnRSuMFUTcNV8V6hdz1KQW
  (slug `6f9e5685-dae7-45ba-bc49-b6434d56ad6b`). File thiết kế: `project/Main.dc.html`. Mọi chỉnh sửa từ giờ làm trên artifact này.
- Artifact **"Backup"** (https://claude.ai/artifact/XEtWssgSFLLfrhJSoNZT6m, slug `f4e2937d-66dd-4be7-9b55-3882b8a701c6`) là bản sao lưu nguyên trạng, không sửa.
  Người dùng sửa mọi phần tử ngay trên artifact này (bấm đúp để sửa chữ, thả ảnh vào, đổi màu...) rồi nhắn "cập nhật web".
- Link web https://nguyentiendung010804.github.io/portfolio/ là GitHub Pages của repo này, không phụ thuộc artifact nên sửa artifact không làm hỏng link.
- Ảnh trong artifact là bản tải lên `/_blob/<id mới>`. `_source/blob_map.json` ghi id mới -> id cũ để `build.py`
  lấy ảnh gốc độ phân giải đầy đủ trong `_source/blobs/` (không cần tải). Ảnh mới thêm vào thiết kế (id chưa có trong map)
  thì `build.py` tải từ artifact, nếu không tải được thì lưu ảnh vào `_source/blobs/` và thêm dòng vào `blob_map.json`.

## Bản sao nguồn
- `_source/Main.dc.html`: bản thiết kế mới nhất (đã trỏ tới ảnh của artifact mới). Sau mỗi lần "cập nhật web", ghi đè file này bằng bản mới đọc từ artifact.
- `_source/blobs/<id cũ>`: ảnh gốc độ phân giải đầy đủ.
- Chạy thử không cần artifact: `python3 _tools/build.py _source/Main.dc.html .` cho ra đúng `index.html` hiện tại (đã kiểm tra, giống từng byte).

## Cập nhật web từ artifact ("cập nhật web")
1. Đọc `project/Main.dc.html` của artifact (read_file), bỏ thẻ bọc untrusted-document, lưu thành `_source/Main.dc.html`.
2. `python3 _tools/build.py _source/Main.dc.html .` — tự tải ảnh, dựng `index.html`, thêm giao diện điện thoại (`_tools/mobile.py`),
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

## Bản tương tác (17/12/2026)
- `index.html` giờ là **code viết tay** (không còn build từ artifact). Sửa thẳng file này. Bản cũ build từ artifact giữ ở `v1.html`.
- Thứ tự: Hero tím → Pitch TrustLedger (Context, Problem, Gap, Solution, Prototype, Next at IID) → About me → dải ngang "My journey" (desktop: cuộn dọc thành trượt ngang; điện thoại: vuốt ngang) → Liên hệ.
- Ảnh chụp prototype ở `img/tl/` (chụp từ https://trustledger-app.vercel.app bằng tài khoản demo).
