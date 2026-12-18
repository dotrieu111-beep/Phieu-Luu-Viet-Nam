#!/usr/bin/env python3
"""Đóng gói bản phát hành Săn Ảnh Xuyên Việt vào thư mục dist/.

    python3 tools/build.py                 # dist/ dùng đường dẫn tương đối
    SITE_URL=https://ten.github.io/repo python3 tools/build.py   # thêm URL tuyệt đối cho ảnh chia sẻ

Nguồn duy nhất của game là game.html (cũng chạy được trực tiếp khi mở file).
"""
import hashlib, html, json, os, re, shutil, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST = os.path.join(ROOT, 'dist')
STATIC = os.path.join(ROOT, 'static')
VERSION = open(os.path.join(ROOT, 'VERSION')).read().strip()
SITE_URL = os.environ.get('SITE_URL', '').rstrip('/')

TITLE = 'Vietnam Adventure · Săn Ảnh Xuyên Việt'
DESC = ('Game mô phỏng du lịch xuyên Việt: tạo nhân vật, đi làm kiếm tiền, ăn ở, lên kế hoạch chuyến đi '
        'và chụp ảnh 112 địa danh trên 34 tỉnh, thành. Chơi được ngoại tuyến.')


def fail(msg):
    sys.exit('build.py: ' + msg)


def sub_once(pattern, repl, text, flags=0):
    new, n = re.subn(pattern, repl, text, count=1, flags=flags)
    if n != 1:
        fail('không tìm thấy mẫu: ' + pattern[:60])
    return new


src = open(os.path.join(ROOT, 'game.html'), encoding='utf-8').read()

# 1) Phông chữ tự lưu trữ thay cho Google Fonts (chạy ngoại tuyến, không gọi bên thứ ba)
src = sub_once(r'<link rel="preconnect" href="https://fonts\.googleapis\.com">\s*'
               r'<link rel="preconnect" href="https://fonts\.gstatic\.com" crossorigin>\s*'
               r'<link href="https://fonts\.googleapis\.com/css2[^"]*" rel="stylesheet">',
               '<link rel="stylesheet" href="fonts/fonts.css">', src)

# 2) Thẻ meta của trình xem artifact -> meta mô tả chuẩn
src = re.sub(r'<meta name="claude:search"[^>]*>\s*', '', src)

if 'https://fonts.' in src:
    fail('vẫn còn tham chiếu Google Fonts')

# Mã băm nội dung để đánh phiên bản bộ nhớ đệm
static_files = []
for base, _, files in os.walk(STATIC):
    for f in sorted(files):
        static_files.append(os.path.relpath(os.path.join(base, f), STATIC).replace(os.sep, '/'))
static_files.sort()
h = hashlib.sha256(src.encode())
for f in static_files:
    h.update(f.encode()); h.update(open(os.path.join(STATIC, f), 'rb').read())
BUILD = h.hexdigest()[:10]

abs_ = (lambda p: f'{SITE_URL}/{p}') if SITE_URL else (lambda p: p)
head = f'''<meta name="description" content="{html.escape(DESC)}">
<meta name="theme-color" content="#c0262d">
<meta name="color-scheme" content="light dark">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; media-src 'self' blob:; font-src 'self'; connect-src 'self'; manifest-src 'self'; worker-src 'self'; base-uri 'self'; form-action 'none'">
<meta name="referrer" content="strict-origin-when-cross-origin">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" type="image/png" href="icons/favicon-64.png">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Săn Ảnh">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta property="og:type" content="website">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="{html.escape(DESC)}">
<meta property="og:image" content="{abs_('og-image.png')}">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:locale" content="vi_VN">
{f'<meta property="og:url" content="{SITE_URL}/">' if SITE_URL else ''}
<meta name="twitter:card" content="summary_large_image">
<script>window.__RELEASE__ = {json.dumps({'version': VERSION, 'build': BUILD})};</script>
'''
src = sub_once(r'(<title>[^<]*</title>)', lambda m: m.group(1) + '\n' + head, src)

sw_reg = '''<script>
if ('serviceWorker' in navigator && (location.protocol === 'https:' || location.hostname === 'localhost')) {
  addEventListener('load', () => navigator.serviceWorker.register('sw.js').then(reg => {
    reg.addEventListener('updatefound', () => {
      const nw = reg.installing; if (!nw) return;
      nw.addEventListener('statechange', () => {
        if (nw.state === 'installed' && navigator.serviceWorker.controller && typeof toast === 'function')
          toast('Đã có bản cập nhật — đóng và mở lại game để dùng bản mới');
      });
    });
  }).catch(() => {}));
}
</script>
'''
src = sub_once(r'</body>', lambda m: sw_reg + '</body>', src)

# 3) Ghi dist/
shutil.rmtree(DIST, ignore_errors=True)
shutil.copytree(STATIC, DIST)
open(os.path.join(DIST, 'index.html'), 'w', encoding='utf-8').write(src)

manifest = {
    'id': './', 'name': TITLE, 'short_name': 'Săn Ảnh', 'description': DESC, 'lang': 'vi',
    'start_url': './', 'scope': './', 'display': 'standalone', 'orientation': 'portrait',
    'background_color': '#fbf6ee', 'theme_color': '#c0262d', 'categories': ['games', 'travel'],
    'icons': [
        {'src': 'icons/icon-192.png', 'sizes': '192x192', 'type': 'image/png'},
        {'src': 'icons/icon-512.png', 'sizes': '512x512', 'type': 'image/png'},
        {'src': 'icons/maskable-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'maskable'},
    ],
}
json.dump(manifest, open(os.path.join(DIST, 'manifest.webmanifest'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)

# đường chi tiết (roads/t*.bin) chỉ tải khi người chơi tới gần, lưu vào bộ nhớ đệm riêng
ROADS_VER = hashlib.sha256(b''.join(open(os.path.join(STATIC, f), 'rb').read() for f in static_files if f.startswith('roads/t'))).hexdigest()[:8]
precache = ['./', 'index.html', 'manifest.webmanifest'] + [f for f in static_files if f != 'og-image.png' and not re.match(r'roads/t-?\d+_-?\d+\.bin$', f)]
sw = f'''/* Săn Ảnh Xuyên Việt service worker · v{VERSION} · build {BUILD} */
const CACHE = 'saxv-{BUILD}', ROADS = 'saxv-roads-{ROADS_VER}';
const ASSETS = {json.dumps(precache, ensure_ascii=False)};
self.addEventListener('install', e => {{
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(ASSETS)).then(() => self.skipWaiting()));
}});
self.addEventListener('activate', e => {{
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('saxv-') && k !== CACHE && k !== ROADS).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
}});
self.addEventListener('fetch', e => {{
  const req = e.request;
  if (req.method !== 'GET' || new URL(req.url).origin !== location.origin) return;
  if (req.mode === 'navigate') {{
    // Trang: ưu tiên mạng để nhận bản mới, mất mạng thì dùng bản đã lưu
    e.respondWith(fetch(req).then(r => {{ const cp = r.clone(); caches.open(CACHE).then(c => c.put('index.html', cp)); return r; }})
      .catch(() => caches.match(req, {{ ignoreSearch: true }}).then(r => r || caches.match('index.html'))));
    return;
  }}
  if (/\\/roads\\/t-?\\d+_-?\\d+\\.bin$/.test(req.url)) {{
    e.respondWith(caches.open(ROADS).then(c => c.match(req).then(r => r || fetch(req).then(res => {{ if (res.ok) c.put(req, res.clone()); return res; }}))));
    return;
  }}
  e.respondWith(caches.match(req, {{ ignoreSearch: true }}).then(r => r || fetch(req).then(res => {{
    if (res.ok) {{ const cp = res.clone(); caches.open(CACHE).then(c => c.put(req, cp)); }}
    return res;
  }})));
}});
'''
open(os.path.join(DIST, 'sw.js'), 'w', encoding='utf-8').write(sw)
open(os.path.join(DIST, '.nojekyll'), 'w').close()

size = sum(os.path.getsize(os.path.join(b, f)) for b, _, fs in os.walk(DIST) for f in fs)
print(f'dist/ v{VERSION} build {BUILD}: {len(precache)} tệp lưu ngoại tuyến, tổng {size // 1024} KB')
