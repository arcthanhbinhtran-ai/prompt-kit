---
name: kiem-tra-ho-so
description: Dùng trước khi giao bất kỳ bộ bản vẽ, PDF hồ sơ hay file CAD/Rhino nào, hoặc khi người dùng nói "kiểm tra hồ sơ", "soát bản vẽ", "check PDF". Soát đủ bản vẽ theo giai đoạn, tỷ lệ, khung tên, font, ghi chú, kích thước, bookmark, rồi kết luận ĐẠT hoặc KHÔNG ĐẠT.
---

# Kiểm tra hồ sơ trước khi giao

Phỏng theo skill `verification-loop` của ECC (MIT): thay build/test code bằng 6 vòng soát hồ sơ.
Luật dùng để soát: **quy-chuan-ho-so**, cộng quy chuẩn riêng của đơn vị nếu có.

(Các lựa chọn của người dùng — xem mục "Chỗ cần hỏi người dùng" ở cuối.)

## 6 vòng soát

Làm lần lượt. Vòng nào KHÔNG ĐẠT thì ghi lỗi và vẫn soát tiếp các vòng sau.

**1. Đủ bản vẽ theo giai đoạn**
- Đối chiếu danh mục bản vẽ chuẩn của giai đoạn đã chọn (file quy trình bản vẽ của công ty,
  VD "HOT - QUY TRÌNH BẢN VẼ") với các tờ thực có.
- Liệt kê tờ thiếu, tờ thừa, tờ sai thứ tự. Không có danh mục chuẩn thì hỏi người dùng.

**2. Khung tên và đánh số**
- Mọi tờ có khung tên; tên dự án, tên hạng mục, số tờ, ngày đúng và thống nhất.
- Ô "Tỷ lệ" chỉ có ở tờ có tỷ lệ; hình phối cảnh ghi "Không tỷ lệ".
- Số tờ liên tục, khớp với danh mục.

**3. Tỷ lệ và bố cục**
- Tỷ lệ là tỷ lệ chuẩn, nhỏ nhất vừa tờ; ghi tỷ lệ trên hình khớp với tỷ lệ thật.
- Tờ không bị trống lớn, không có hình tràn ra ngoài khung.

**4. Chữ, font, nét**
- Chỉ UTM Avo / Arial / Helvetica, không lỗi dấu tiếng Việt (ô vuông, chữ rời dấu).
- Cỡ chữ đúng bảng trong quy chuẩn.
- Trục nét gạch chấm; không nét chồng, không vật thể lạc ngoài tờ.

**5. Kích thước và ghi chú**
- Kích thước đầu tick, số tròn, số trong chi tiết phóng to ra số thật.
- Ghi chú: leader song song, không cắt nhau, không cắt chữ.
- Nhãn không đè nhau / đè chữ / đè nét tường (soát tự động: lấy khung chữ từng trang PDF, tìm cặp giao nhau).
- Nhãn tên phòng chỉ ở tờ cần; độ dốc ghi `i = NN%`, mũi tên từ cao xuống thấp, không có chữ "dốc lên".
- Không còn nét đứt / nét lẻ giả do xuất vector (mái, mặt đứng) – so với ảnh raster cùng tờ.
- Chính tả tiếng Anh trong tên tag, chú thích (finish / finished…).
- Số liệu đồng bộ giữa mặt bằng, mặt đứng, mặt cắt, chi tiết.

**6. File giao**
- PDF: số trang đúng, mọi trang có bookmark (theo skill pdf-bookmark), mở được.
- File gốc (.dwg/.3dm/.skp) đã lưu — kiểm tra giờ sửa file. Giờ sửa .skp phải **sau** lần sửa model cuối; nếu trước thì bản giao thiếu thay đổi.
- Excel thống kê: ô cần điền tô vàng, không còn ghi chú nội bộ.
- File mới nhất đặt đúng chỗ dễ thấy, bản cũ đã vào thư mục lưu trữ.

## Cách soát PDF

Xuất ảnh từng trang (≈150 dpi), phóng to từng vùng để xem. Không kết luận khi chỉ đọc chữ
trích từ PDF. Bộ dày thì soát theo lô 5 trang để đỡ tốn token.

## Báo cáo

```
KIỂM TRA HỒ SƠ — {{ten_du_an}} — giai đoạn {{giai_doan}}
1 Đủ bản vẽ ........ ĐẠT / KHÔNG ĐẠT
2 Khung tên ........ ...
3 Tỷ lệ, bố cục .... ...
4 Chữ, font, nét ... ...
5 Kích thước, GC ... ...
6 File giao ........ ...
KẾT LUẬN: ĐẠT / KHÔNG ĐẠT (n lỗi)

Lỗi: | Tờ | Vòng | Lỗi | Cách sửa |
```

Chỉ kết luận **ĐẠT** khi cả 6 vòng đạt. Lỗi nào lặp lại từ lần kiểm tra trước thì gọi skill
**ghi-bai-hoc** để ghi lại.

## Chỗ cần hỏi người dùng

Nếu người dùng chưa nói rõ, hỏi trước khi làm:

**Hồ sơ cần kiểm**

- Tên dự án (VD: GSTAY)
- Giai đoạn: chọn một trong: Ý tưởng (concept), Thiết kế chi tiết, Hồ sơ thi công
- Loại file: chọn một hoặc nhiều trong: PDF, DWG (AutoCAD), 3DM (Rhino), SKP / LayOut
