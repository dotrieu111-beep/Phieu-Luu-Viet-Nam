# Kho ảnh thật theo địa danh

Game đọc `assets/manifest.json` khi chạy trên web (không đọc khi mở file trực tiếp). Mỗi khóa trong `places` là id địa danh (xem mảng `LANDMARKS` trong `game.html`).

```json
{
  "version": 1,
  "places": {
    "hoi-an": {
      "photos": [
        { "src": "assets/hoi-an/pho-co-1.jpg", "alt": "Phố cổ Hội An về đêm", "credit": "Tên tác giả", "license": "CC BY-SA 4.0" }
      ]
    }
  }
}
```

- Đặt ảnh trong `static/assets/<id>/`. Ảnh phải nằm cùng tên miền với game (chính sách bảo mật CSP chặn ảnh từ trang khác).
- Mỗi nơi dùng ảnh riêng, không dùng chung một ảnh cho nhiều địa danh.
- Chỉ dùng ảnh bạn có quyền dùng, và luôn ghi tác giả và giấy phép.
- Nên nén ảnh về khoảng 1600 px cạnh dài, JPEG/WebP dưới 300 KB, vì mọi tệp trong `static/` đều được lưu ngoại tuyến.
