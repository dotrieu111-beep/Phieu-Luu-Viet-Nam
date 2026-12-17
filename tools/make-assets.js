// Tạo icon PWA và ảnh chia sẻ (Open Graph) từ chính hình vẽ trong game.
// Chạy: node tools/make-assets.js   (cần Playwright + Chromium)
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const root = path.join(__dirname, '..');
(async () => {
  const b = await chromium.launch(); const pg = await b.newPage();
  await pg.goto('file://' + path.join(root, 'game.html')); await pg.waitForTimeout(800);
  await pg.evaluate(() => Promise.all(["800 76px 'Be Vietnam Pro'", "500 32px 'Be Vietnam Pro'", "34px 'Patrick Hand'"].map(f => document.fonts.load(f, 'Săn Ảnh Việt'))));
  const out = await pg.evaluate(async () => {
    const X = window.__saxv, art = X.full('hoan-kiem').cv || X.full('hoan-kiem');
    const src = art instanceof HTMLCanvasElement ? art : await new Promise(r => { const i = new Image(); i.onload = () => r(i); i.src = X.full('hoan-kiem').url; });
    const icon = (S, maskable) => {
      const c = document.createElement('canvas'); c.width = c.height = S; const g = c.getContext('2d');
      g.fillStyle = '#c0262d'; if (maskable) g.fillRect(0, 0, S, S); else { g.beginPath(); g.roundRect(0, 0, S, S, S * .22); g.fill(); }
      const k = maskable ? .62 : .74, w = S * k * .82, h = S * k, x = (S - w) / 2, y = (S - h) / 2 - S * .01;
      g.save(); g.translate(S / 2, S / 2); g.rotate(-.06); g.translate(-S / 2, -S / 2);
      g.shadowColor = 'rgba(0,0,0,.35)'; g.shadowBlur = S * .03; g.fillStyle = '#fdfbf6'; g.fillRect(x, y, w, h); g.shadowBlur = 0;
      const p = w * .07, iw = w - 2 * p, ih = h * .76; g.drawImage(src, 0, (src.height - src.width * ih / iw) / 2, src.width, src.width * ih / iw, x + p, y + p, iw, ih);
      g.restore();
      g.beginPath(); g.arc(S * .74, S * .74, S * (maskable ? .1 : .12), 0, 7); g.fillStyle = '#f4b41a'; g.fill();
      g.lineWidth = S * .018; g.strokeStyle = '#7a1219'; g.stroke();
      g.fillStyle = '#7a1219'; g.beginPath(); const cx = S * .74, cy = S * .74, r = S * (maskable ? .06 : .07);
      for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, rr = i % 2 ? r * .45 : r; g.lineTo(cx + rr * Math.cos(a), cy + rr * Math.sin(a)); } g.fill();
      return c.toDataURL('image/png');
    };
    const og = (() => {
      const c = document.createElement('canvas'); c.width = 1200; c.height = 630; const g = c.getContext('2d');
      g.fillStyle = '#fbf6ee'; g.fillRect(0, 0, 1200, 630); g.fillStyle = '#c0262d'; g.fillRect(0, 0, 1200, 14);
      const ids = ['ha-long', 'hoi-an', 'cai-rang'];
      ids.forEach((id, i) => { g.save(); g.translate(790 + i * 135, 320 + (i % 2) * 30); g.rotate((i - 1) * .12); g.shadowColor = 'rgba(80,30,10,.25)'; g.shadowBlur = 24; g.fillStyle = '#fff'; g.fillRect(-130, -190, 260, 340); g.shadowBlur = 0; g.restore(); });
      return { c, ids };
    })();
    const imgs = await Promise.all(og.ids.map(id => new Promise(r => { const i = new Image(); i.onload = () => r(i); i.src = X.full(id).url; })));
    const g = og.c.getContext('2d');
    g.fillStyle = '#fbf6ee'; g.fillRect(600, 14, 600, 616);
    imgs.forEach((im, i) => { g.save(); g.translate(790 + i * 135, 320 + (i % 2) * 30); g.rotate((i - 1) * .12); g.shadowColor = 'rgba(80,30,10,.25)'; g.shadowBlur = 24; g.fillStyle = '#fff'; g.fillRect(-130, -190, 260, 340); g.shadowBlur = 0; g.drawImage(im, -114, -174, 228, 284); g.restore(); });
    g.fillStyle = '#c0262d'; g.font = "800 76px 'Be Vietnam Pro'"; g.fillText('Săn Ảnh', 70, 230); g.fillText('Xuyên Việt', 70, 316);
    g.fillStyle = '#2a1a14'; g.font = "500 32px 'Be Vietnam Pro'"; g.fillText('63 tỉnh thành · 63 khung hình', 72, 390);
    g.fillStyle = '#7a665b'; g.font = "36px 'Patrick Hand'"; g.fillText('Du lịch trên bản đồ, căn đúng khung,', 72, 450); g.fillText('nhận tem hộ chiếu', 72, 494);
    return { i192: icon(192), i512: icon(512), m512: icon(512, true), apple: icon(180, true), fav: icon(64), og: og.c.toDataURL('image/png') };
  });
  const w = (f, d) => fs.writeFileSync(path.join(root, 'static', f), Buffer.from(d.split(',')[1], 'base64'));
  w('icons/icon-192.png', out.i192); w('icons/icon-512.png', out.i512); w('icons/maskable-512.png', out.m512);
  w('icons/apple-touch-icon.png', out.apple); w('icons/favicon-64.png', out.fav); w('og-image.png', out.og);
  console.log('ok'); await b.close();
})();
