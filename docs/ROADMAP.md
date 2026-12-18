# Vietnam Adventure: đánh giá và lộ trình tái thiết

Tài liệu này so sánh game hiện tại với bản yêu cầu "Vietnam Adventure – Open World Travel Simulator" và chia việc thành từng giai đoạn.

## 1. Đánh giá hiện trạng (trước bản 3.0.0)

| Hạng mục | Đã có | Còn thiếu |
|---|---|---|
| Bản đồ | Bản đồ Việt Nam 3D tương tác, 34 tỉnh, 112 địa danh, phóng to, tự lái trên mạng đường OSM/Overture | Lớp miền/tỉnh lọc riêng, điểm bí mật, mở khóa theo tiến trình |
| Di chuyển | 8 phương tiện, giá vé, thời gian, tiền ăn dọc đường | Năng lượng, lịch trình nhiều chặng, dự toán trước khi đi |
| Nhân vật | Hình người đi trên bản đồ | Tạo nhân vật, chỉ số máu/năng lượng/XP/cấp |
| Kiếm tiền | Chỉ có thưởng chụp ảnh | Việc làm, giúp dân, bán ảnh, kinh doanh nhỏ |
| Chi tiêu | Vé xe, ăn dọc đường, gợi ý | Chỗ ở, ăn uống, vé tham quan |
| Nhiệm vụ | Huy hiệu vùng miền, tem hộ chiếu | Nhiệm vụ ngày, địa phương, văn hóa, ẩm thực, xuyên Việt, bí mật, thành tựu |
| Đồ họa | Cảnh 3D dựng bằng mã (WebGL), đổ bóng, bầu trời | Ảnh/mô hình thật theo từng địa danh |

**Về đồ họa "photorealistic":** cảnh 3D hiện tại được dựng hoàn toàn bằng mã, không phải ảnh chụp hay mô hình quét thật. Muốn đạt mức chân thực như yêu cầu thì cần nguồn ảnh hoặc mô hình 3D thật cho từng nơi (có bản quyền rõ ràng). Bản 3.0.0 thêm hệ thống kho ảnh (`static/assets/manifest.json`) để thay dần, và ghi rõ trong game khi một nơi vẫn đang dùng cảnh mô phỏng.

## 2. Giai đoạn 1: bản 3.0.0 (đã làm)

- **Nhân vật:** tạo ngay ở màn chào: tên, giới tính, màu da, trang phục, nón lá. Màu áo và màu da hiện trên nhân vật ngoài bản đồ.
- **Chỉ số:** sức khỏe, năng lượng, XP, cấp độ (năng lượng tối đa tăng theo cấp). Đói quá 8 giờ thì mất sức khỏe; cạn sức khỏe phải vào trạm y tế.
- **Việc làm:** 21 việc, mỗi việc có mô tả, điều kiện, thời gian, độ khó, tiền công, XP và trạng thái (mỗi việc một lần mỗi ngày ở mỗi nơi). Gồm việc phổ thông, việc theo vùng (biển, núi, miền Tây, thành phố) và việc riêng ở một số nơi (làm đèn lồng Hội An, bán trái cây trên ghe Cái Răng, hái chè Tân Cương…). Làm việc có thể thất bại, khi đó chỉ nhận một phần tiền công.
- **Chi tiêu:** vé xe như cũ, cộng thêm chỗ ở (khách sạn, homestay, nhà nghỉ, ngủ võng miễn phí), ăn uống (cơm bình dân, đặc sản 63 tỉnh cũ), vé tham quan ở các khu có thu vé (Xu trong game, không phải giá thật).
- **Năng lượng khi đi:** mỗi chuyến tốn năng lượng theo thời gian và phương tiện. Thiếu năng lượng hoặc thiếu tiền thì không đi được.
- **Kế hoạch hành trình:** xếp tối đa 12 chặng; game tính tổng Xu (vé, ăn, vé tham quan, chỗ ngủ), giờ trên đường, số đêm nghỉ, và báo đủ hay thiếu ngân sách.
- **Nhiệm vụ:** 3 nhiệm vụ ngày (đổi mỗi ngày trong game), nhiệm vụ địa phương theo tỉnh, khám phá, văn hóa, ẩm thực, xuyên Việt, bí mật, thành tựu.
- **Địa điểm bí mật:** 20 nơi ít người biết (Hang Múa, Hẻm Tu Sản, Rừng dừa Bảy Mẫu…), tìm ra khi "Khám phá quanh đây" ở địa danh gần đó và đủ cấp.
- **Cân bằng kinh tế:** thưởng chụp ảnh lần đầu giảm còn 90–420 Xu để việc làm có ý nghĩa; một ngày làm 2–3 việc đủ cho một chuyến xe khách liên tỉnh.

## 3. Giai đoạn tiếp theo (đề xuất)

1. **Kho ảnh thật:** thu thập ảnh có giấy phép (tự chụp, CC BY/CC BY-SA, hoặc mua bản quyền) cho từng địa danh và khai báo trong `manifest.json`. Hiển thị ảnh thật trong trang chi tiết, bưu thiếp và màn chào.
2. **Mô hình 3D thật:** hỗ trợ nạp mô hình glTF/GLB cho một số địa danh trọng điểm, thay cho cảnh dựng bằng mã khi có.
3. **Thời tiết và giờ trong ngày:** mưa, nắng, sương; ánh sáng theo giờ trong game; mùa lúa chín, mùa hoa.
4. **NPC và hội thoại:** người dân giao nhiệm vụ địa phương có cốt truyện ngắn (ví dụ ở Hội An).
5. **Bản đồ:** lọc theo miền/tỉnh, đánh dấu nơi đã khám phá, mở khóa vùng mới theo cấp.
6. **Kinh doanh nhỏ:** quầy hàng, xe cà phê có lãi lỗ theo ngày; mua/thuê xe riêng.
7. **Máy chủ (backend):** đồng bộ tiến trình giữa nhiều máy, bảng xếp hạng. Hiện game chạy tĩnh, lưu trên máy người chơi.

Bản yêu cầu bị cắt ở mục VIII ("Ví dụ: Tại Hội An"), nên các mục sau đó chưa được đưa vào kế hoạch.
