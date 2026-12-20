// Vercel function (project "portfolio-visit", https://portfolio-visit-orcin.vercel.app/api/visit).
// Trả về nội dung email (quốc gia/thành phố lấy từ header của Vercel); trình duyệt gửi email qua FormSubmit
// (FormSubmit chặn gửi từ máy chủ). Biến môi trường NOTIFY_EMAIL = địa chỉ nhận hoặc mã ẩn danh của FormSubmit.
export default function handler(req, res) {
  // Chỉ trả lời trang portfolio; nơi khác gọi vào sẽ không lấy được địa chỉ nhận.
  // Đổi thêm tên miền qua biến môi trường ALLOWED_ORIGINS (phân cách bằng dấu phẩy).
  const allowed = (process.env.ALLOWED_ORIGINS || 'https://nguyentiendungportfolio.vercel.app')
    .split(',').map((s) => s.trim()).filter(Boolean);
  const h = req.headers;
  const origin = h.origin || '';
  res.setHeader('Cache-Control', 'no-store');
  res.setHeader('Vary', 'Origin');
  if (!allowed.includes(origin)) return res.status(403).end();
  res.setHeader('Access-Control-Allow-Origin', origin);
  // Nên dùng mã ẩn danh của FormSubmit, không dùng email thật.
  const to = process.env.NOTIFY_EMAIL;
  const ua = h['user-agent'] || '';
  if (!to || /bot|crawler|spider|preview|headless/i.test(ua)) return res.status(204).end();
  const country = h['x-vercel-ip-country'] || '?';
  const city = decodeURIComponent(h['x-vercel-ip-city'] || '');
  const cn = country === 'CN';
  res.status(200).json({
    url: `https://formsubmit.co/ajax/${encodeURIComponent(to)}`,
    data: {
      _subject: `${cn ? '🇨🇳 [TRUNG QUỐC] ' : ''}Có người vừa xem portfolio (${country}${city ? ', ' + city : ''})`,
      _template: 'table',
      _captcha: 'false',
      'Quốc gia': country,
      'Thành phố': city || '?',
      'Thời gian (VN)': new Date().toLocaleString('vi-VN', { timeZone: 'Asia/Ho_Chi_Minh' }),
    },
  });
}
