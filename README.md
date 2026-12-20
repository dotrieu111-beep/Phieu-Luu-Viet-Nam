# Vietnam Adventure · Săn Ảnh Xuyên Việt (Phiêu Lưu Việt Nam)

**Từ bản 3.0:** game trở thành mô phỏng du lịch xuyên Việt. Người chơi tạo nhân vật (tên, giới tính, màu da, trang phục, nón lá), bắt đầu với 100 Xu và phải tự xoay xở: đi làm (21 việc, có điều kiện, thời gian, độ khó, tiền công, XP, mỗi việc một lần mỗi ngày ở mỗi nơi), ăn uống (đặc sản 63 tỉnh cũ), ngủ trọ (khách sạn, homestay, nhà nghỉ, ngủ võng), mua vé tham quan, giữ sức khỏe và năng lượng (mỗi chuyến đi tốn năng lượng), lên kế hoạch nhiều chặng với dự toán chi phí, làm nhiệm vụ (ngày, địa phương, khám phá, văn hóa, ẩm thực, xuyên Việt, bí mật, thành tựu) và tìm 20 địa điểm bí mật. Tất cả nằm ở tab **Cuộc sống**. **Từ bản 3.1:** người chơi đăng ký tài khoản (tên đăng nhập và mật khẩu) rồi đăng nhập; mỗi tài khoản có tiến trình riêng, game tự nhớ đăng nhập, một máy dùng được cho nhiều người. Tài khoản chỉ lưu trên máy (không có máy chủ); chuyển sang máy khác bằng mã sao lưu hoặc tệp sao lưu trong tab Hộ chiếu. Tiến trình chơi dở từ bản cũ được chuyển vào tài khoản đầu tiên. Cảnh 3D trong game vẫn dựng bằng mã, chưa phải ảnh thật; ảnh thật được thêm dần qua kho ảnh `static/assets/manifest.json` (xem `docs/ASSETS.md`). Đánh giá và lộ trình: `docs/ROADMAP.md`.

Game du lịch ảo xuyên Việt: nhân vật đi trên bản đồ Việt Nam qua 112 địa danh trên 34 tỉnh, thành (theo địa giới mới từ 1/7/2025; mỗi tỉnh có một hoặc nhiều điểm đến, kèm tên tỉnh cũ để dễ tra cứu). Điểm xuất phát lấy theo vị trí GPS thật của người chơi (làm tròn khoảng 1 km, chỉ lưu trên máy) hoặc tự chọn một địa danh. Mỗi chuyến đi, người chơi chọn một trong 8 phương tiện: đi bộ, xe đạp, xe máy, ô tô, xe khách, tàu hỏa (cần ga ở hai đầu), máy bay (cần sân bay ở hai đầu) và tàu cao tốc ra đảo. Chi phí = vé + tiền ăn ở theo số giờ trên đường, và đồng hồ trong game chạy theo thời gian di chuyển. Bản đồ là mô hình 3D WebGL như một sa bàn: địa hình dựng từ dữ liệu độ cao thật (phóng đại 6 lần), màu tự nhiên, biển trong có sóng và bọt sóng ven bờ, khung gỗ quanh mô hình; kéo để di chuyển, chụm/lăn chuột để phóng to sát tới từng thung lũng, xoay hai ngón (hoặc chuột phải) để xoay và nghiêng, nút la bàn để quay về hướng Bắc. Máy không hỗ trợ WebGL tự dùng bản đồ nghiêng phối cảnh 2.5D vẽ từ dữ liệu địa hình thật (bóng đổ độ cao từ mô hình số độ cao, sông ngòi, Quốc lộ 1, đường biên 34 tỉnh mới; mặt đất SVG nghiêng bằng CSS perspective, dải đất có độ dày như sa bàn, núi/cây/ghim đứng thẳng và nhỏ dần về phía xa, bầu trời có mây). Chế độ Tự lái: người chơi tự cầm lái đi bộ, xe đạp, xe máy, ô tô thuê hoặc ca nô thuê, tự chọn đường và hướng đi trên mạng lưới quốc lộ, đường tỉnh thật (cần điều khiển ảo trên điện thoại, W A S D hoặc phím mũi tên trên máy tính); có bản đồ nhỏ xoay theo hướng nhìn, mũi tên chỉ tới điểm đến (bấm ghim để chọn), đồng hồ tốc độ, camera bám sau lưng; đi trên đường nhanh hơn băng đồng, xe máy và ô tô tốn xăng theo km, xe không xuống được biển, ca nô không lên bờ và không vượt biên giới; tới gần địa danh nào thì dừng lại chụp ảnh, hoặc dừng chân ở bất kỳ đâu rồi lái tiếp sau. Từ bản 2.7, Tự lái là không gian 3D sát mặt đất như game thế giới mở: mạng lưới đường chi tiết lấy từ OpenStreetMap (cao tốc, quốc lộ, đường tỉnh, huyện, xã, đường phố; khoảng 24 MB, tải dần theo ô quanh người chơi và lưu ngoại tuyến), mặt đường nhựa có vạch kẻ, tên đường trên bảng điều khiển, nhà cửa mọc dọc phố, cây xanh (dừa ở miền Nam), xe và người lái 3D; nút 👁️ đổi góc nhìn từ trên cao xuống sát mặt đất. Nhân vật đội nón lá được vẽ bằng SVG, có hoạt cảnh đi bộ, đạp xe, chạy xe máy, ô tô, xe khách, tàu hỏa, máy bay cất/hạ cánh và tàu cao tốc; đường bộ men theo trục quốc lộ 1, chuyến ra đảo đi xe tới cảng rồi xuống tàu. Đến nơi, người chơi mở máy ảnh trong game: mỗi địa danh là một sa bàn 3D riêng (112 cảnh: chùa tháp, nhà thờ, núi đá vôi trên vịnh, thác, ruộng bậc thang, cầu, phố cổ…), người chơi đi bộ trong sa bàn ở góc nhìn thứ nhất (cần điều khiển trên điện thoại, W A S D và phím mũi tên trên máy tính, đẩy hết cần hoặc giữ Shift để chạy), kéo màn hình để nhìn quanh, chụm/lăn chuột để thu phóng; leo được lên đồi, ruộng bậc thang, vách núi đá vôi thì chắn lối; bản đồ nhỏ góc phải chỉ vị trí và hướng nhìn; chụp từ bất kỳ chỗ đứng nào; điểm số so ảnh chụp với ảnh mẫu chụp từ tầm mắt người đứng ở một chỗ đặt trước (màu sắc 45%, chỗ đứng và hướng nhìn 55%) để nhận xu, sao và tem hộ chiếu. Đồ họa sa bàn (từ bản 2.9): ánh sáng tính theo từng điểm ảnh, bóng đổ thật từ mặt trời, bầu trời có mây trôi và quầng mặt trời, sương mù xa nhuộm màu trời, mặt nước phản chiếu trời và gợn sóng, chất liệu cỏ, ngói, nền lát, cát, đá vẽ bằng nhiễu thủ tục, cây tán tròn và thông nhiều tầng, rừng phủ sườn núi, dãy núi xa ở chân trời, khách tham quan đứng quanh địa danh, chỉnh tông màu kiểu điện ảnh. Máy không có WebGL dùng máy ảnh 2D cũ (kéo, phóng to khung trên tranh toàn cảnh). Không cần camera.

- Web app cài được lên màn hình chính (PWA), chơi được khi không có mạng, trên điện thoại lẫn máy tính.
- Không tài khoản, không quảng cáo, không thống kê, không xin quyền nào (xem `static/privacy.html`).
- Mỗi địa danh có cẩm nang khi đi thật: tỉnh/thành hiện nay, mùa nên đi, lưu ý, đường đi trên Google Maps.

## Cấu trúc

| Đường dẫn | Nội dung |
|---|---|
| `game.html` | Toàn bộ game (HTML/CSS/JS một tệp). Mở trực tiếp trong trình duyệt để chạy thử. |
| `static/` | Phông chữ tự lưu trữ, icon, ảnh chia sẻ, trang quyền riêng tư. |
| `static/roads/` | Mạng lưới đường chi tiết cho Tự lái: `r0.bin` (cao tốc, quốc lộ, đường chính, kèm bảng tên đường) và 115 ô `t{i}_{j}.bin` (đường tỉnh tới đường phố), mã hóa varint delta; `index.json` liệt kê các ô. |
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

Mở http://localhost:8000. Thêm `?debug` vào địa chỉ để bật móc kiểm thử `window.__saxv`.

## Phát hành lên GitHub Pages

1. Đẩy mã lên nhánh `main`. Workflow *Deploy GitHub Pages* tự build `dist/` và đẩy lên nhánh `gh-pages`.
2. Một lần duy nhất: **Settings → Pages → Build and deployment → Source: Deploy from a branch → `gh-pages` / `(root)` → Save**.
3. Game ở https://dotrieu111-beep.github.io/Phieu-Luu-Viet-Nam/

Mỗi lần ra bản mới: sửa `game.html`, tăng `VERSION`, đẩy lên `main`. Service worker tự nhận bản mới và báo người chơi mở lại game.

## Cách chấm điểm

Máy ảnh 3D (mặc định khi có WebGL): ảnh mẫu là ảnh chụp sa bàn ở một góc đặt trước. Điểm = 45% màu sắc (biểu đồ màu HSV toàn ảnh và 4 góc) + 55% chỗ đứng và hướng nhìn (khoảng cách tới chỗ đứng mẫu so với tầm xa tới chủ thể, góc lệch hướng nhìn, tiêu cự). Đứng lệch 30% tầm xa hoặc nhìn lệch 14° thì phần này về 0.

Máy ảnh 2D (dự phòng, hoặc thêm `?flat`): toàn cảnh mỗi địa danh là tranh vẽ 1200×1600; khung ảnh mẫu là một ô 3:4 chiếm 58–72% toàn cảnh, cố định theo từng địa danh. Điểm = 60% màu sắc (biểu đồ màu HSV toàn ảnh và 4 góc) + 40% bố cục (độ trùng khít giữa khung ngắm và khung mẫu). Đạt từ 70%; 2 sao từ 85%, 3 sao từ 95%. Lệch khung khoảng 10% còn chừng 75 điểm.

## Việc nên làm tiếp

- Thử trên vài điện thoại thật (Android Chrome, iPhone Safari): kéo, chụm hai ngón trên bản đồ và máy ảnh, cài lên màn hình chính, chia sẻ bưu thiếp.
- Chọn giấy phép cho mã nguồn.

## Giấy phép

Phông chữ Be Vietnam Pro và Patrick Hand: SIL Open Font License 1.1. Đường biên tỉnh (gộp thành 34 tỉnh mới), sông, hồ, mạng lưới đường bộ rút gọn: Natural Earth (phạm vi công cộng). Mạng lưới đường chi tiết (static/roads): © OpenStreetMap contributors, giấy phép ODbL, lấy qua bản phát hành Overture Maps 2026-12-16; bản đã xử lý cũng theo ODbL. Địa hình: Terrain Tiles trên AWS Open Data (Mapzen), gồm dữ liệu SRTM (NASA), GMTED2010 (USGS) và ETOPO1 (NOAA). Giấy phép cho mã nguồn game: chưa chọn.
