# Săn Ảnh Xuyên Việt (Phiêu Lưu Việt Nam)

Game du lịch trên điện thoại: mỗi địa danh trong 63 tỉnh thành (theo địa giới trước 1/7/2025) có một ảnh mẫu vẽ bằng mã. Người chơi đến tận nơi, xác thực GPS, căn góc chụp khớp ảnh mẫu để nhận xu và tem hộ chiếu. Có Chế độ Test để chơi thử ở nhà.

- Web app cài được lên màn hình chính (PWA), chơi được khi không có mạng.
- Không tài khoản, không quảng cáo, không thống kê; ảnh và vị trí xử lý ngay trên máy (xem `static/privacy.html`).

## Cấu trúc

| Đường dẫn | Nội dung |
|---|---|
| `game.html` | Toàn bộ game (HTML/CSS/JS một tệp). Mở trực tiếp trong trình duyệt để chạy thử. |
| `static/` | Phông chữ tự lưu trữ, icon, ảnh chia sẻ, trang quyền riêng tư. |
| `tools/build.py` | Đóng gói `dist/`: phông chữ cục bộ, manifest, service worker, CSP, thẻ chia sẻ. |
| `tools/make-assets.js` | Vẽ lại icon và ảnh chia sẻ từ hình trong game (cần Playwright). |
| `VERSION` | Số phiên bản hiện trong Hộ chiếu. |
| `.github/workflows/deploy.yml` | Khi đẩy lên `main`: tự build và đẩy bản chạy lên nhánh `gh-pages`. |

## Build và chạy thử

```bash
python3 tools/build.py
```

```bash
cd dist && python3 -m http.server 8000
```

Mở http://localhost:8000. Camera và GPS chỉ hoạt động trên HTTPS hoặc `localhost`. Thêm `?debug` vào địa chỉ để bật móc kiểm thử `window.__saxv`.

## Phát hành lên GitHub Pages

1. Đẩy mã lên nhánh `main`. Workflow *Deploy GitHub Pages* tự build `dist/` và đẩy lên nhánh `gh-pages`.
2. Một lần duy nhất: **Settings → Pages → Build and deployment → Source: Deploy from a branch → `gh-pages` / `(root)` → Save**.
3. Game ở https://dotrieu111-beep.github.io/Phieu-Luu-Viet-Nam/

Mỗi lần ra bản mới: sửa `game.html`, tăng `VERSION`, đẩy lên `main`. Service worker tự nhận bản mới và báo người chơi mở lại game.

## Việc cần làm trước khi quảng bá rộng

- Đối chiếu tọa độ 63 địa danh trên bản đồ; hiện là tọa độ gần đúng, bán kính check-in tối thiểu 3 km cộng sai số GPS.
- Thử trên vài điện thoại thật (Android Chrome, iPhone Safari): quyền camera, GPS, cài lên màn hình chính, chia sẻ bưu thiếp.

## Giấy phép

Phông chữ Be Vietnam Pro và Patrick Hand: SIL Open Font License 1.1. Giấy phép cho mã nguồn game: chưa chọn.
