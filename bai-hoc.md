# Sổ bài học

Ghi bằng skill **ghi-bai-hoc**. Mỗi bài học một dòng. Lặp từ 2 lần thì đưa vào quy chuẩn hoặc skill.

```
<ngày> | <việc / skill> | <lỗi> → <cách đúng> | lần: n
```

---

2026-11-29 | khởi tạo | Tạo sổ bài học, quy chuẩn chung và các skill bảo trì (phỏng theo ECC) | lần: 1
2026-12-07 | xuất hồ sơ SketchUp (lô lớn) | SketchUp treo khi đang xuất PDF vector (nghi do ngắt màn hình thứ 2), không lưu được → mất mọi thay đổi từ lần lưu trước | Lưu một bản TEST (Save As) trước mỗi lô xuất lớn; mọi sửa model làm bằng script lưu thành file để làm lại được | lần: 1
2026-12-07 | xuất hồ sơ SketchUp | Chạy lệnh Ruby vào model khi lô xuất đang chạy làm hỏng trạng thái model | Không đụng model khi đang xuất; muốn dừng thì xoá hàng đợi, chờ việc đang chạy xong | lần: 2
2026-12-07 | tag SketchUp | Tên tag không phân biệt hoa thường: xoá tag cũ `011 - 1st…` làm mất luôn tag `011 - 1ST…` | So tên tag bằng casecmp, đổi tên thay vì xoá + tạo | lần: 1
2026-12-07 | tờ kết cấu | Thanh thép để Untagged nên thiếu trên tờ KC và phối cảnh khung có đoạn hở | Lọc thép theo tag VÀ theo vật liệu thép; gắn tag cho mọi thanh | lần: 1
2026-12-07 | chia tag khung | Chia khung theo tầng khó thống kê / thi công | Chia theo tiết diện (quy tắc tag 4.5); dựng phối cảnh tô màu cho trưởng phòng duyệt trước khi gắn | lần: 1
2026-12-07 | xuất mặt bằng / mặt đứng vector | Nét đứt giả ở mái do nét vector không có trên ảnh raster | Chỉ giữ nét vector trùng ≥75% với pixel tối của ảnh raster cùng góc nhìn | lần: 1
2026-12-07 | nhãn trên tờ | Nhãn tên phòng / cửa / thiết bị đè nhau, đè nét tường | Đặt nhãn có né: thử các vị trí lệch quanh điểm gốc, kéo leader mảnh; soát PDF tìm cặp khung chữ giao nhau | lần: 2
2026-12-12 | mặt bằng kiến trúc | Mặt phẳng cắt cắt qua cả đồ nội thất rời → chỉ cắt tường, khối WC, hộp kỹ thuật, vách ngăn; đồ rời vẽ nhìn từ trên | lần: 1
2026-12-12 | cote cao độ sàn | Phòng chật, cote bị đẩy ra lối đi bên ngoài → đọc thành sai cao độ lối đi; cote luôn nằm trong phòng của nó, phòng chật thì cho đè vùng cửa, không đè chữ | lần: 1
2026-12-12 | MB tầng 1 có nền đất | Bóng trục, dim đè lên phần đất trong lô → kéo trục và dim ra ngoài lô đất | lần: 1
2026-12-12 | ký hiệu mặt cắt | Ký hiệu cắt đặt sát nhà che dim → đặt ngoài hàng bóng trục, nét cắt chỉ chạy ngang qua nhà | lần: 1
2026-12-12 | MB kích thước tường xây | Thiếu dim tường → thêm dim tường màu xám 50 %, chỉ dim tường theo trục X/Y, không dim tường xéo | lần: 1
2026-12-12 | khung tên / danh mục | Ghi "KHÔNG TỶ LỆ" ở tờ phối cảnh, bảng → tờ không tỷ lệ thì để trống ô tỷ lệ (khung tên, mục lục, Excel) | lần: 1
2026-12-12 | MB tổng thể | Lô đất quá nhỏ trên giấy ở 1/200 → chọn tỷ lệ cho đất chiếm đủ vùng vẽ (1/100), xoay như MB tầng; có ranh đất, ranh xây dựng, dim khoảng lùi, chữ MẶT ĐƯỜNG | lần: 1
2026-12-12 | MB tổng thể | Ranh xây dựng lệch ranh đất một khe lẻ (50) → khoảng lùi bằng 0 thì ranh xây dựng trùng ranh đất, không để khe hở | lần: 1
2026-12-12 | mặt đứng | Lộ khung cột dầm trên mặt đứng → ẩn cột dầm; chỗ nào ẩn đi bị lộ lỗ thì giữ và hỏi lại | lần: 1
2026-12-12 | thống kê vật liệu | Bảng có vật liệu tạm (màu thể hiện), tên vật liệu trong model khác chú thích → bỏ vật liệu tạm khỏi thống kê; đổi tên vật liệu trong model trùng tên chú thích (lưu bản mới) | lần: 1
2026-12-28 | rà soát skill | Nhanh (lần đầu, 16 skill): Giữ 8, Sửa nhẹ 8, Gộp 0, Bỏ 0; mâu thuẫn "Không tỷ lệ" (quy-chuan §3, kiem-tra vòng 2) với bài học 12/12; chờ nâng cấp: "không đụng model khi đang xuất" (lần 2) vào quy-trinh-ho-so-hot
