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

Tên bộ môn và loại tờ lấy theo chuẩn tiếng Anh **US National CAD Standard (NCS / UDS)**; cách viết
mã giữ kiểu HOT `A1-2` (NCS gốc viết `A-102`).
**Mỗi mã chỉ một nghĩa, mỗi tờ một mã.** Trùng mã là lỗi.

**Bộ môn (chữ trước số):**

| Mã | Bộ môn | Mã | Bộ môn |
|---|---|---|---|
| G | General – bìa, chung | S | Structural – kết cấu |
| V | Survey – họa đồ, khu đất | F | Fire Protection – PCCC |
| A | Architectural – kiến trúc | P | Plumbing – cấp thoát nước |
| AD | Chi tiết kiến trúc vẽ mới | M | Mechanical – HVAC |
| AL | Chi tiết thư viện điển hình | E | Electrical – điện chung, công tắc |
| AF | Architectural Finishes – hoàn thiện sàn, tường, trần | EP | Electrical Power – cấp điện |
| I | Interiors – nội thất | EL | Electrical Lighting – chiếu sáng |
| IF | Interior Furnishings – đồ rời nội thất | ET | Electrical Telecom – điện nhẹ |
| L | Landscape – cảnh quan | Z | Bảng khối lượng tổng công trình |

**Loại tờ (số ngay sau chữ):** `0` chung, `1` mặt bằng, `2` mặt đứng, `3` mặt cắt,
`4` trích phóng to, `5` chi tiết, `6` bảng thống kê và sơ đồ, `7`–`8` tự định nghĩa
(HOT: `I7` định vị cửa đi – cửa sổ – vách), `9` phối cảnh / 3D.

**Mã sau dấu "-"**:
- Số tầng: `0` móng, `1`, `2`, `3`… tầng, số kế tiếp là mái (3 tầng → mái `4`).
  Tầng lửng `M` (Mezzanine), VD `A1-M1` lửng trên tầng 1; tầng hầm `H1`, `H2`.
- Chữ + số tầng: `A` cấp nước, `B` thoát nước, `C` công tắc, `DE` décor / line đèn
  (VD `P1-A0`, `P1-B2`, `E1-C3`, `EL1-DE4`).
- Kết cấu `S1-<loại><tầng>`: `9x` sàn thô, `6x` cột, `3x` dầm, `2x` lanh tô; riêng
  `S1-0` móng – bể tự hoại – hố ga, `S1-PLIN` đà kiềng, `S1-TIEB` đà giằng.
- Hoàn thiện `AF1-<loại><tầng>`: `7x` sàn, `6x` tường, `3x` trần; bảng thống kê `AF6-71`, `AF6-61`, `AF6-31`.
- Ý tưởng: thêm `V` sau mã loại cho tờ dựng từ Layout SU (`A1V-1`, `A3V-2`, `A9V-0`).
- Nhiều phương án cùng một tờ: thêm hậu tố `-OP1`, `-OP2`… (Option), VD `A91-1-OP2`.

**Đổi so với file quy trình gốc** (để hết trùng mã):

| File gốc | Dùng | Lý do |
|---|---|---|
| `IF1-71…` hoàn thiện | `AF1-71…` | `IF` theo NCS là đồ rời nội thất |
| `F4-1…4` đồ FUR | `IF4-1…4` | `F` để riêng cho PCCC |
| `F.` PCCC | `F` | bỏ dấu chấm |
| `A6-0…4` trục đo | `A9-0…4` | `6` chỉ dùng cho bảng thống kê, 3D là `9` |
| `M-HVAC1…4` | `M1-1…4` | cùng dạng bộ môn + loại tờ như các bộ môn khác |
| Nhóm `A91-1…A9V-4` lặp ở phase 1.1 | `-OP1`, `-OP2` | mỗi phương án một bộ mã |

## 2. Các phase và danh mục bản vẽ

Ký hiệu `1…4` = mỗi tầng một tờ, từ tầng 1 tới mái (số tầng theo dự án).
Mỗi phase kết thúc bằng **họp xác nhận → CĐT ký nội dung → thanh toán**; chưa ký thì chưa sang phase sau.

**Phase 0 — Trước thiết kế.** Gặp khách: brief, địa điểm, quy mô, ảnh hiện trạng, moodboard.
Họp xác nhận: đã có GPXD chưa, có muốn hoàn công không.

**Phase 1.1 — Thiết kế ý tưởng (tổng thể).** Đầu vào: file SU concept, render, layout concept, ref.
- `A1V-0…4` mặt bằng (Layout SU); `A3V-1…4` mặt cắt (Layout SU); `A9V-0…4`.
- `A91-1` MB không gian: công năng, rộng, sâu, diện tích. `A92-1` MĐ không gian, `A93-1` MC không gian: công năng, cao độ.
- Phối cảnh: `A09-1` tổng thể, `A19-1` mặt bằng, `A29-1` mặt đứng, `A39-1` mặt cắt; trục đo `A9-0…4`.
- Mô hình; `R-1` ảnh render.
- Họp giữa kỳ chốt phương án → lập hồ sơ xin phép.

**Phase 1.2 — Hồ sơ xin phép xây dựng.**
`G1-1` bìa, `V1-1` họa đồ vị trí + thông tin khu đất, `S1-0` móng – bể tự hoại – hố ga,
`A1-1…4` mặt bằng, `A2-1…4` mặt đứng, `A3-1…2` mặt cắt S1, S2,
MEP sơ bộ: `P1-A1` cấp nước, `P1-B1` thoát nước, `EP1-1` cấp điện tầng 1.
Họp: nhắc lại pháp lý hoàn công (GPXD).

**Phase 2.1 — Chuẩn bị kiến trúc cho các bộ môn.**
`A1-1…4`, `A2-1…4`, `A3-1…2`, `A5-1…4` kích thước tường xây, `I7-1…4` bố trí cửa đi – cửa sổ – vách,
`A6-1` bảng thống kê cửa đi, `A6-2` cửa sổ, `A6-3` vách.

**Phase 2.2 — Hồ sơ thiết kế cơ sở (lập báo giá thi công xây dựng).**
- Kết cấu: `S1-0`, `S1-PLIN`, `S1-TIEB`, `S1-91…94` sàn thô, `S1-61…64` trục cột, `S1-31…34` dầm, `S1-21…24` lanh tô, `S6-1…4` bảng thống kê cấu kiện.
- PCCC: `F1-1…4` lối thoát, `F6-1…4` bảng thống kê thiết bị.
- Nước: `P1-A0…A4` cấp, `P1-B0…B4` thoát, `P6-1…4` bảng thống kê.
- Điện: `EP1-0…4` cấp điện, `E1-C1…4` công tắc, `ET1-1…4` điện nhẹ, `EP6-1…4` bảng thống kê.
- Chiếu sáng (làm trước cho phase 3): `EL1-1…4` đèn, `EL1-DE1…4` line đèn, `EL6-1…4` bảng thống kê.
- HVAC: `M1-1…4` vị trí máy và ống, `M6-1…4` bảng thống kê.
- Họp xác nhận hồ sơ chi tiết để thi công.

**Phase 3 — Hoàn thiện nội thất (lập báo giá hoàn thiện).** Đầu vào: kết cấu, SU final, góp ý CĐT.
`AF1-71…74` sàn + `AF6-71`; `AF1-61…64` tường + `AF6-61`; `AF1-31…34` trần + `AF6-31`;
chiếu sáng `EL1-1…4`, `EL1-DE1…4`, `EL6-1…4` (bản hoàn chỉnh).

**Phase 4.1 — Đồ nội thất.** `I1-1…4` bố trí nội thất, `IF4-1…4` chi tiết khó đồ rời (FUR),
`I6-1…4` bảng thống kê fit & out, `Z6-1` bảng khối lượng công trình (liệt kê đồ tận dụng, mua mới, đặt sản xuất đơn chiếc).

**Phase 4.2 — Cảnh quan.** `L1-1` mặt bằng cảnh quan, `L6-1` bảng thống kê cây trồng và đồ décor.

**Phase 5 — Giám sát tác giả.** Cập nhật hồ sơ giai đoạn cuối ở các vị trí thay đổi;
nhật ký giám sát (ngắn, đúng – đủ – kịp thời). Họp tất toán.

### Bản vẽ phát sinh (công trình đặc biệt)

Khi công trình cần thêm tờ ngoài danh mục (tầng hầm, hồ bơi, thang máy, mặt dựng đặc biệt…):
1. Đặt tờ vào **phase cần nó để báo giá / thi công**, không mở phase mới.
2. Mã vẫn theo mục 1: chọn bộ môn + loại tờ đúng nghĩa, số thứ tự **nối tiếp số lớn nhất đang có**
   (VD đã có `A5-1…4` → tờ thêm là `A5-5`). Tầng hầm dùng `H1`, `H2`… ở mã sau (VD `A1-H1`, `P1-AH1`); không dùng `B` vì `B` đã là thoát nước.
3. Không có loại phù hợp thì dùng loại tự định nghĩa `7` hoặc `8`, ghi nghĩa vào danh mục
   (VD `A7-1` mặt dựng nhôm kính).
4. Trước khi đặt, **dò cả danh mục**: mã đã có thì là lỗi, đặt mã khác.
5. Đánh dấu "PHÁT SINH" trong danh mục bản vẽ và báo trong cuộc họp xác nhận của phase đó để CĐT ký.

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
- Mã tờ phải theo mục 1; sai hệ mã (VD `P1-WATR1` thay vì `P1-A1`, `IF1-71` thay vì `AF1-71`) là lỗi.
- **Trùng mã** (hai tờ cùng mã, hoặc một mã hai nghĩa) là lỗi — đặt lại mã khác.
- Mỗi tờ đủ nội dung bắt buộc ở mục 3.

## 5. Còn chờ bổ sung

- Luật trình bày riêng của HOT (khung tên, font, layout) — cần bộ hồ sơ mẫu, dùng skill
  **rut-quy-chuan-tu-ho-so-mau**. Chưa có thì theo **quy-chuan-ho-so**.

```bang-tich
# Dự án HOT
ten_du_an | Tên dự án | chữ | VD: GVB
phase | Phase đang làm | một | 0 Trước thiết kế, 1.1 Ý tưởng, 1.2 Xin phép, 2.1 Chuẩn bị bộ môn, 2.2 Thiết kế cơ sở, 3 Hoàn thiện nội thất, 4.1 Đồ nội thất, 4.2 Cảnh quan, 5 Giám sát
so_tang | Số tầng (không kể mái) | chữ | VD: 3
```
