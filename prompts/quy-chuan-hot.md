---
title: Quy chuẩn HOT (quy trình và danh mục bản vẽ)
description: Quy chuẩn riêng của HOT — các phase thiết kế, danh mục bản vẽ từng phase, cách đặt mã bản vẽ, nội dung bắt buộc từng loại bản vẽ, các cuộc họp chốt. Đọc khi làm, đặt tên hay kiểm tra hồ sơ cho dự án HOT (VD GVB), hoặc khi người dùng nói "theo HOT", "quy trình HOT", "mã bản vẽ HOT", "danh mục bản vẽ phase…".
tags: [quy-chuan, hot, quy-trinh, danh-muc, ma-ban-ve]
skill: true
---

# Quy chuẩn HOT

Quy chuẩn riêng của HOT, **ưu tiên hơn quy-chuan-ho-so**. File này chỉ ghi phần riêng của HOT
(quy trình, danh mục, mã bản vẽ); phần trình bày (font, cỡ chữ, nét, kích thước, ghi chú,
khung tên) vẫn theo **quy-chuan-ho-so** cho tới khi có bộ hồ sơ mẫu HOT để rút thêm.

Nguồn: `130526 - HOT - QUY TRÌNH BẢN VẼ.xlsx` (Drive), dùng hệ mã của các tab PHASE 01–03.

{{bang_tich}}

---

## 1. Mã bản vẽ

Dạng: `<MÃ TRƯỚC>-<MÃ SAU>`, VD `A1-2`, `P1-A3`, `S1-62`, `EL1-DE1`.

**Mã trước dấu "-"** = bộ môn + loại bản vẽ:

| Mã | Nội dung | Mã | Nội dung |
|---|---|---|---|
| A | Kiến trúc | I | Nội thất |
| A1 | Mặt bằng kiến trúc | I7 | Định vị nội thất / cửa đi – cửa sổ – vách |
| A2 | Mặt đứng kiến trúc | IF | Hoàn thiện nội thất |
| A3 | Mặt cắt kiến trúc | F | Đồ rời nội thất (furniture) |
| A4 | Trích phóng to chi tiết | S | Kết cấu |
| A5 | Chi tiết kiến trúc / kích thước tường xây | F. | PCCC |
| A6 | Bảng kê và sơ đồ | P | Đường ống cấp thoát nước |
| A9 | Biểu diễn 3D | E / EP | Điện / nguồn điện |
| AD | Chi tiết kiến trúc vẽ mới | EL | Chiếu sáng |
| AL | Chi tiết thư viện điển hình | ET | Điện nhẹ, viễn thông |
| G / V | Bìa / họa đồ vị trí khu đất | M | HVAC (điều hoà, thông gió) |
| L | Cảnh quan | Z | Bảng khối lượng công trình |

Số thứ hai trong mã trước = **loại tờ**: `1` mặt bằng, `4` chi tiết, `6` bảng kê
(VD `P6-1`, `EL6-2`, `S6-3`).

**Mã sau dấu "-"**:
- Số tầng: `0` móng, `1`, `2`, `3`… tầng, `4` mái (khi công trình 3 tầng + mái).
- Chữ + số tầng: `A` cấp nước, `B` thoát nước, `C` công tắc, `DE` décor / line đèn
  (VD `P1-A0`, `P1-B2`, `E1-C3`, `EL1-DE4`).
- Kết cấu `S1-<loại><tầng>`: `9x` sàn thô, `6x` cột, `3x` dầm, `2x` lanh tô; riêng
  `S1-0` móng – bể tự hoại – hố ga, `S1-PLIN` đà kiềng, `S1-TIEB` đà giằng.
- Hoàn thiện `IF1-<loại><tầng>`: `7x` sàn, `6x` tường, `3x` trần; bảng kê `IF6-71`, `IF6-61`, `IF6-31`.
- Ý tưởng: thêm `V` sau mã loại cho tờ dựng từ Layout SU (`A1V-1`, `A3V-2`, `A9V-0`).

## 2. Các phase và danh mục bản vẽ

Ký hiệu `1…4` = mỗi tầng một tờ, từ tầng 1 tới mái (số tầng theo dự án).
Mỗi phase kết thúc bằng **họp xác nhận → CĐT ký nội dung → thanh toán**; chưa ký thì chưa sang phase sau.

**Phase 0 — Trước thiết kế.** Gặp khách: brief, địa điểm, quy mô, ảnh hiện trạng, moodboard.
Họp xác nhận: đã có GPXD chưa, có muốn hoàn công không.

**Phase 1.1 — Thiết kế ý tưởng (tổng thể).** Đầu vào: file SU concept, render, layout concept, ref.
- `A1V-0…4` mặt bằng (Layout SU); `A3V-1…4` mặt cắt (Layout SU); `A9V-0…4`.
- `A91-1` MB không gian: công năng, rộng, sâu, diện tích. `A92-1` MĐ không gian, `A93-1` MC không gian: công năng, cao độ.
- Phối cảnh: `A09-1` tổng thể, `A19-1` mặt bằng, `A29-1` mặt đứng, `A39-1` mặt cắt; trục đo `A6-0…4`.
- Mô hình; `R-1` ảnh render.
- Họp giữa kỳ chốt phương án → lập hồ sơ xin phép.

**Phase 1.2 — Hồ sơ xin phép xây dựng.**
`G1-1` bìa, `V1-1` họa đồ vị trí + thông tin khu đất, `S1-0` móng – bể tự hoại – hố ga,
`A1-1…4` mặt bằng, `A2-1…4` mặt đứng, `A3-1…2` mặt cắt S1, S2,
MEP sơ bộ: `P1-A1` cấp nước, `P1-B1` thoát nước, `EP1-1` cấp điện tầng 1.
Họp: nhắc lại pháp lý hoàn công (GPXD).

**Phase 2.1 — Chuẩn bị kiến trúc cho các bộ môn.**
`A1-1…4`, `A2-1…4`, `A3-1…2`, `A5-1…4` kích thước tường xây, `I7-1…4` bố trí cửa đi – cửa sổ – vách,
`A6-1` bảng kê cửa đi, `A6-2` cửa sổ, `A6-3` vách.

**Phase 2.2 — Hồ sơ thiết kế cơ sở (lập báo giá thi công xây dựng).**
- Kết cấu: `S1-0`, `S1-PLIN`, `S1-TIEB`, `S1-91…94` sàn thô, `S1-61…64` trục cột, `S1-31…34` dầm, `S1-21…24` lanh tô, `S6-1…4` bảng kê cấu kiện.
- PCCC: `F1-1…4` lối thoát, `F6-1…4` bảng kê thiết bị.
- Nước: `P1-A0…A4` cấp, `P1-B0…B4` thoát, `P6-1…4` bảng kê.
- Điện: `EP1-0…4` cấp điện, `E1-C1…4` công tắc, `ET1-1…4` điện nhẹ, `EP6-1…4` bảng kê.
- Chiếu sáng (làm trước cho phase 3): `EL1-1…4` đèn, `EL1-DE1…4` line đèn, `EL6-1…4` bảng kê.
- HVAC: `M-HVAC1…4` vị trí và ống, `M6-1…4` bảng kê.
- Họp xác nhận hồ sơ chi tiết để thi công.

**Phase 3 — Hoàn thiện nội thất (lập báo giá hoàn thiện).** Đầu vào: kết cấu, SU final, góp ý CĐT.
`IF1-71…74` sàn + `IF6-71`; `IF1-61…64` tường + `IF6-61`; `IF1-31…34` trần + `IF6-31`;
chiếu sáng `EL1-1…4`, `EL1-DE1…4`, `EL6-1…4` (bản hoàn chỉnh).

**Phase 4.1 — Đồ nội thất.** `I1-1…4` bố trí nội thất, `F4-1…4` chi tiết khó đồ FUR,
`I6-1…4` bảng kê fit & out, `Z6-1` bảng khối lượng công trình (liệt kê đồ tận dụng, mua mới, đặt sản xuất đơn chiếc).

**Phase 4.2 — Cảnh quan.** `L1-1` mặt bằng cảnh quan, `L6-1` bảng kê cây trồng và đồ décor.

**Phase 5 — Giám sát tác giả.** Cập nhật hồ sơ giai đoạn cuối ở các vị trí thay đổi;
nhật ký giám sát (ngắn, đúng – đủ – kịp thời). Họp tất toán.

## 3. Nội dung bắt buộc từng loại bản vẽ

| Loại | Phải thể hiện |
|---|---|
| Mặt bằng kiến trúc | Tên không gian, diện tích từng khu, vị trí trích chi tiết, đường cắt, trục cột, chú thích hatch (cột, tường, vách nhẹ…) |
| Mặt đứng | Cao độ tầng, cao độ cửa sổ so với cote tầng, vật liệu hoàn thiện tường + chú thích |
| Mặt cắt | Cote sàn, trần, cột, dầm; vị trí trích chi tiết (sàn, cầu thang, bồn cây…) |
| Kích thước tường xây | Vị trí tường so với trục; kích thước, cao, dày, khoảng cách |
| Sàn / tường / trần hoàn thiện | Vật liệu, độ dày, cote (sàn, trần), diện tích; bảng chú thích – thống kê m² – ghi chú |
| Bố trí nội thất | Kích thước, khoảng cách đồ; đồ gắn kết cấu để chờ bản mã; bảng thống kê số lượng, kích thước, chủng loại (mua / đóng) |
| Cửa đi – cửa sổ – vách | Ký hiệu theo tầng, cao độ ô chờ, vật liệu; bảng m², số lượng |
| Chi tiết cửa | Mặt đứng kích thước, mặt cắt cấu tạo, trong – ngoài, chiều mở (mặt bằng) |
| Chi tiết cầu thang | Số bậc, rộng / sâu bậc, chiều đi (MB); cao độ bậc, cấu tạo, cote (MC); bảng m²/md |
| Chi tiết sàn / tường / trần | Mặt cắt, các lớp cấu tạo, độ dày từng lớp; trần thêm liên kết với tường – sàn – cột – dầm |
| Móng – bể tự hoại – hố ga | Kích thước, khoảng cách móng; cấu tạo; cote, độ sâu hố móng; vị trí, cấu tạo bể, hố ga |
| Cột / dầm / lanh tô | Loại, kích thước, khoảng cách (so với ranh đất), cao độ; bảng số lượng – chủng loại |
| Sàn thô | Phạm vi đổ bê tông, kích thước so với ranh đất, cao độ, độ dày, mác |
| Cấp nước | Hướng cấp, đồng hồ, van 1 chiều, đường vào hộp gain, lên bồn mái và xuống; đi âm hay nổi; vị trí, khoảng cách, cao độ đầu chờ theo thiết bị |
| Thoát nước | Phễu thu sàn, ống chờ âm tường, ống thiết bị, đường về hộp gain → bể tự hoại / hố ga → cống |
| Cấp điện | Hướng cấp vào nhà, đồng hồ, tủ tổng, ổ cắm, line chờ thiết bị (sàn – tường – trần – nội thất), nguồn LED |
| Công tắc | Vị trí, cao độ, khoảng cách cụm công tắc; bảng số lượng – chủng loại |
| Đèn / line đèn | Chủng loại, vị trí, khoảng cách; số line, nối từ công tắc tới đèn; bảng thống kê |

## 4. Khi kiểm tra hồ sơ HOT

- Vòng 1 của **kiem-tra-ho-so**: đối chiếu với danh mục của đúng phase ở mục 2.
- Mã tờ phải theo mục 1; sai hệ mã (VD dùng `P1-WATR1` thay vì `P1-A1`) là lỗi.
- Mỗi tờ đủ nội dung bắt buộc ở mục 3.

## 5. Chờ người dùng xác nhận

Các chỗ file nguồn còn chưa thống nhất — hỏi trước khi áp dụng, **không tự quyết**:
1. `F` vừa là đồ rời nội thất (`F4-1`) vừa là PCCC (`F1-1`, file ghi "F.").
2. `A6` vừa là bảng kê (`A6-1` bảng kê cửa đi) vừa là phối cảnh trục đo (`A6-0…4`, phase 1.1).
3. Phase 1.1 lặp hai lần nhóm `A91-1…A9V-4`; chưa rõ là hai vòng phương án hay lỗi chép.
4. Chưa có luật trình bày riêng của HOT (khung tên, font, layout) — cần bộ hồ sơ mẫu, dùng skill
   **rut-quy-chuan-tu-ho-so-mau**.

```bang-tich
# Dự án HOT
ten_du_an | Tên dự án | chữ | VD: GVB
phase | Phase đang làm | một | 0 Trước thiết kế, 1.1 Ý tưởng, 1.2 Xin phép, 2.1 Chuẩn bị bộ môn, 2.2 Thiết kế cơ sở, 3 Hoàn thiện nội thất, 4.1 Đồ nội thất, 4.2 Cảnh quan, 5 Giám sát
so_tang | Số tầng (không kể mái) | chữ | VD: 3
```
