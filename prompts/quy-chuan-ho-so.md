---
title: Quy chuẩn hồ sơ chung (luật gốc cho mọi bản vẽ)
description: Luật trình bày chung cho mọi bản vẽ, hồ sơ PDF, file CAD/Rhino của văn phòng — font, tỷ lệ, cỡ chữ, nét, kích thước, ghi chú, khung tên, tổ chức file. Đọc TRƯỚC khi làm bất kỳ bản vẽ, layout, PDF hồ sơ hay file CAD nào, và khi skill khác ghi "theo quy chuẩn hồ sơ".
tags: [quy-chuan, ban-ve, cad, rhino, pdf, luat-chung]
skill: true
---

# Quy chuẩn hồ sơ chung

Đây là **luật gốc**. Các skill khác (triển khai, xuất phương án, bookmark PDF…) chỉ ghi phần
riêng của việc đó và dẫn về file này, không chép lại luật ở đây.

**Thứ tự ưu tiên khi luật mâu thuẫn**
1. Yêu cầu của người dùng trong lần làm việc hiện tại.
2. Quy chuẩn riêng của đơn vị / chủ đầu tư (VD: skill "quy chuẩn Quang Đức", bộ layout HOT).
3. File này.

Nếu bước 2 khác file này, làm theo bước 2 và **không** sửa file này.

---

## 1. Chữ và font

- Hồ sơ bằng tiếng Việt: chỉ dùng font **Việt hoá, không chân**.
- Chỉ 3 font: **UTM Avo, Arial, Helvetica**. Không thêm font khác.
- Cỡ chữ in ra giấy (trong model space nhân với N của tỷ lệ 1:N):

| Loại | Cao chữ in |
|---|---|
| Tên tờ / tên hình | 4 mm |
| Ghi chú | 2.5–3 mm |
| Ghi chú chung | 2.2 mm |
| Số kích thước | 2 mm |

## 2. Số liệu

- Kích thước, khoảng cách, kích thước khung **dùng số tròn**: 15, 20, 25, 30, 40, 50…
  Không dùng số lẻ kiểu 16, 17, 483 trừ khi là số đo thật của hiện trạng.
- **Độ dốc** ghi số tròn dạng `i = 50%`, không ghi góc lẻ (26,6°). Mũi tên dốc chỉ **từ cao xuống thấp**,
  đầu mũi tên ở phía thấp; không ghi chữ "dốc lên / dốc xuống".

## 3. Tỷ lệ và tờ

- Khổ thường dùng: **A3 ngang 420 × 297**.
- Tỷ lệ chọn **theo từng hình** cho vừa tờ, không cố định một tỷ lệ cho cả bộ.
- Chọn tỷ lệ chuẩn **nhỏ nhất** mà vẫn chứa đủ hình + kích thước + ghi chú + khung tên:
  1:5, 1:10, 1:15, 1:20, 1:25, 1:30, 1:40, 1:50, 1:75, 1:100…
- Chi tiết nhỏ có thể đưa sang tờ riêng tỷ lệ lớn hơn.
- Phối cảnh / axonometric ghi **"Không tỷ lệ"**.

## 4. Tổ chức file CAD / Rhino

- **Một file** chứa cả bộ, đơn vị **mm**.
- Các tờ xếp **theo chiều dọc** trong model space. Mỗi tờ = khổ giấy × N (tỷ lệ 1:N).
- Mỗi tỷ lệ một dimstyle tên **BV_1-N** (VD: `BV_1-40`), DimensionScale = 1; cỡ chữ, tick,
  khoảng cách đường kích thước, chấm đầu ghi chú đều nhân N.
- Màu dùng **ACI index** (không dùng true color) để in bằng CTB.
- Mỗi loại thép một layer; mỗi thanh thép vẽ thành **hình chữ nhật kín**, không vẽ bằng nét rời
  (chọn vào là thấy loại thép). Vít, chi tiết nhỏ dùng nét mảnh.

## 5. Nét

- Trục / lưới trục: **nét gạch chấm**.
- Hoa văn trang trí phía trước **che** khung phía sau: không để nét chồng, rối.

## 6. Kích thước

- Đầu đường kích thước dùng **gạch xiên kiến trúc (tick)**, không dùng mũi tên.

## 7. Ghi chú có đường dẫn

- Dùng **đối tượng leader thật** của CAD, chữ nằm trên đường leader.
- Các leader **song song** với nhau. Nếu kéo hết về một phía mà bị cắt nhau thì kéo một số
  sang phía bên kia.
- Nhãn (tên phòng, mã cửa, thiết bị, công tắc) **không đè lên nhau, lên chữ hay nét tường**;
  chỗ chật thì dời nhãn ra và kéo leader mảnh về vật thể.
- Nhãn tên phòng **chỉ đặt ở tờ cần** (mặt bằng kiến trúc, nội thất); tờ chuyên ngành (chiếu sáng,
  kết cấu, MEP…) không bắt buộc, chỉ giữ khi giúp đọc.

## 7b. Bảng thống kê giao đi (Excel)

- **Tô vàng** các ô bên nhận cần điền (thương hiệu, giá…); các ô khác để trắng.
- **Không để ghi chú nội bộ** (ghi chú cho người vẽ, "theo model", "VỊ TRÍ / TAG"…) trong bản gửi chủ đầu tư.

## 8. Khung tên

- Chỉ có ô **"Tỷ lệ"** trên tờ thật sự có tỷ lệ; tờ không tỷ lệ thì bỏ ô này.
- Không cần ô phiên bản (PB).

## 9. Tổ chức thư mục dự án

- File mới nhất phải **dễ thấy ngay**.
- Gom mọi file cũ vào **một thư mục lưu trữ** để không nhầm.

---

## Bảo trì file này

- Thêm luật mới bằng skill **rut-quy-chuan-chung** (gom luật lặp lại từ các skill) hoặc
  **ghi-bai-hoc** (khi một lỗi lặp lại từ 2 lần trở lên).
- Mỗi luật một dòng, viết dạng mệnh lệnh, có số cụ thể nếu có.
