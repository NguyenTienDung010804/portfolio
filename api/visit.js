// Vercel function (project "portfolio-visit", https://portfolio-visit-orcin.vercel.app/api/visit).
// Trả về nội dung email (quốc gia/thành phố lấy từ header của Vercel); trình duyệt gửi email qua FormSubmit
// (FormSubmit chặn gửi từ máy chủ). Biến môi trường NOTIFY_EMAIL = địa chỉ nhận hoặc mã ẩn danh của FormSubmit.
export default function handler(req, res) {
  res.setHeader('Access-Control-Allow-Origin', '*');
  res.setHeader('Cache-Control', 'no-store');
  const to = process.env.NOTIFY_EMAIL;
  const h = req.headers;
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
