# Báo cáo sửa tag – 261216-LTH-02

- Đầu vào: `E:\00.WORK\02. HOT\LTH\101226 - LTH 21.0.skp` – **không bị ghi** (thời điểm sửa đổi file vẫn là 16/12/2026 09:45:53, trước khi bắt đầu).
- Đầu ra: `E:\00.WORK\02. HOT\LTH\161226 - LTH 21.1.skp` – Save As bằng `model.save(path_moi)` trước khi sửa (đã xác nhận `active_model.path` là 21.1), lưu lại sau bước A và sau khi xong (10:56, 53,9 MB, `modified? = false`).
- Script: `hot-office/giao-viec/261216-LTH-02-sua-tag.rb` (module `HOT_LTH02`: `dem`, `step_a`, `step_b`, `luu`). Mỗi bước là một `start_operation` / `commit_operation`, có `abort_operation` khi lỗi. Đổi tên bằng `layer.name=`, tìm tag bằng `casecmp`.
- Bản 21.0 **chưa chuyển vào `_cu`** (phiếu không yêu cầu; để trưởng phòng quyết).

## 1. Số liệu trước / sau (cùng phép đếm báo cáo 01)

| Chỉ số | Trước (21.0) | Sau (21.1) |
|---|---|---|
| Tổng tag (không kể Untagged) | 121 | 123 (−4 xoá, +6 tạo) |
| Group/component cấp ngoài cùng | 95 | 96 (+1 group bọc cạnh 995) |
| … trong đó Untagged | 19 | 11 |
| Mặt/cạnh nằm trên tag (tính cả REF) | 958 | 111 |
| … trừ REF (110, ngoại lệ đã duyệt) | 848 | 1 |

## 2. Đã sửa theo biên bản

1. **Mục 1** – `041 - WATER IN` → `189 - Water in` (đổi tên, giữ 10 đối tượng).
2. **Mục 2** – bỏ dấu, chữ đầu hoa: `301 - Mong option 1`, `311 - Mong don`, `312 - Mong kim cuong`, `313 - Da kieng`; 13 tag đèn `170.1 - Downlight 3w` … `170.13 - Ledmirror light` (chỉ đổi chữ đầu, không đổi chữ khác).
3. **Mục 3** – `300 - FOUNDATION` → `300 - STRUCTURE` (đổi tên). `310 - MÓNG` → **`310 - FOUNDATION`**: 310 là số tròn và là tag cha (như `320 - STEEL FRAME`) nên viết HOA theo luật, không theo ví dụ "310 - Foundation" trong lời giao – xem câu hỏi 1.
4. **Mục 4** – 110 mặt/cạnh mẫu vật liệu trên REF: giữ nguyên.
5. **Mục 5, 6** – không thuộc model (phiếu 03 cập nhật bảng quy tắc). Tag 5D+ và thư mục `160 - DOOR WINDOW` giữ nguyên.
6. **Mục 7** – tạo tag khung: `014 - 1ST finished`, `024 - 2ND finished`, `034 - 3RD finished`, `044 - 4TH finished`, `154 - 2D furniture`, `156 - 2D sanitary`. Các tag mới đặt ở gốc, đang bật.
7. **Mục 8** – xoá `990.1 - extra bedroom later` (rỗng).
8. **Tag thừa** –
   - `Tag`: 35 mặt/cạnh (gương cố định `Gương cố định` trong `F1.WC.FUR02`) chuyển về Untagged. `Tag` đang bật ở cả 17 scene nên hiển thị không đổi.
   - `HIDE`: 1 group (`Group#479`, 20,5 × 7,2 × 1,35 m, nằm trong `Component#82`) chuyển sang `990 - HIDE`.
   - Sau khi kiểm lại 0 đối tượng mới xoá `Tag`, `Tag1`, `HIDE`, `990.1`. Thư mục `ZZ - TAG THUA` rỗng, đã xoá.
   - **Lưu ý:** `HIDE` đang bật, còn `990 - HIDE` đang tắt ở mọi scene. Vì vậy `Group#479` **nay bị ẩn ở cả 17 scene** (xem câu hỏi 2).
9. **Group/component cấp ngoài cùng Untagged: đã gắn 8 trên 19.**

| Đối tượng | Tag gắn | Căn cứ |
|---|---|---|
| `CABIN TACH - khung thep tang 1` (Component#336) | 320 - STEEL FRAME | chứa thanh 321/331/334: nhóm nhiều tiết diện nên dùng tag nhóm 320 |
| Component#150 | 320 - STEEL FRAME | con trên 320 + thanh 50x100 |
| `CABIN TACH - khung mai` (Group#2313) | 102 - Roof frame | khung mái (QC) |
| `CABIN - MEP` (Group#355) | 180 - MEP | chứa 180/181/187 |
| `CABIN TACH - san tang 1` (Component#440) | 019 - 1ST floor | sàn tầng 1 của cabin (xem câu hỏi 3) |
| `Sumele` | 995 - HUMAN | người (vật liệu Skin/Hair, cao 1650) |
| Group#53 | 900 - GRID | chứa 544 nét trên 930 - GRID 3000 |
| Group#538 | 990 - HIDE | 20 mặt/cạnh bên trong đều nằm trên 990. Group mang 990, mặt/cạnh về Untagged (hiển thị không đổi) |

10. **Mặt/cạnh nằm trên tag (trừ REF): đã xử lý 847 trên 848.**
   - Theo từng tag, trong đúng ngữ cảnh (đặt `active_path` tới instance rồi `add_group`), mặt/cạnh được bọc vào một group mới mang chính tag đó, còn mặt/cạnh bên trong đặt Untagged. Cách bật/tắt giữ nguyên.
   - Đã bọc trong: 000 (Group#444, #482, #447 + bản tách #2358, #448, Component#23, #24), 185 (DOUBLE SOCKET#2, #3), 020 (Group#2461, #2464, #2628), 170.6 (LED FURNITURE 1#1), 151 (Gương tủ), 152 (Group#369), 995 (1 cạnh ở cấp ngoài cùng).
   - Cạnh mang tag là biên của mặt Untagged bên ngoài (000 - AROUND, 283 cạnh tính theo definition) không bọc được: `add_group` để lại bản sao bên ngoài. Các cạnh này đặt về Untagged, vì mặt kề chúng vốn luôn hiện.
   - Lần chạy thử đầu tạo group trùng cạnh. Đã Undo ngay, sửa script (`fix_shared_edges`), rồi chạy lại. Kết quả không còn group trùng.
   - `Group#447` có 2 bản đặt. Khi mở để bọc, SketchUp tách bản thứ hai thành `Group#2358`; cả hai đã được xử lý.

## 3. Để nguyên

| Đối tượng | Lý do |
|---|---|
| `ĐỊNH VỊ TRỤC` ×3 | trục chưa chốt (theo lời giao) |
| `Component#445 - BAN TACH TANG` | khối tách tầng chứa lẫn 020, 005, 006, 028, Untagged – không rõ vai trò |
| Group#134 | mặt phẳng 625 × 603 m ở cao độ 0, vật liệu Lisanne_Metal – nền hay bao cảnh? |
| Group#65 | đang ẩn, chứa 2 group lớn (đến 166 m) – không rõ |
| Component#414 | 2 tấm 25 × 37,5 m trên `020 - 2ND`, vật liệu "Steve_Book copy2" – không rõ |
| Group#579, #581, #582, #584 | tấm dày 25 mm (225–1725 × 863–2275), không vật liệu, z 7050–10187 – không rõ (cửa? vách?) |
| 1 mặt trên `152 - Open` trong Group#590 | chỉ nằm trong definition không được đặt (`Component#341` → `Component#321` → `1F.TU2`); không mở được bằng `active_path`, không bọc để tránh crash. Sẽ mất khi purge |

Ghi nhận thêm (ngoài phạm vi, chưa sửa):
- Trong `Component#336`, `#150`, `#2313` còn thanh thép lồng để Untagged, ví dụ `Component#277` 50x100, `Component#303` 100 × 2450 × 4450, `Component#15` (khung mái). Bài học 07/12 yêu cầu gắn tag từng thanh, nên đề xuất làm thành phiếu riêng.
- Hai bản đặt khác của `Component#336` (trong `CABIN - 010 TANG 1`) đang mang `017 - 1ST wall frame`, còn bản cấp ngoài cùng nay mang `320`.
- Model có nhiều definition không được đặt (ví dụ `Component#341`, `#369`, `#447 - BAN TACH TANG`); chưa purge.

## 4. Câu hỏi
Xem mục **Câu hỏi** trong phiếu `261216-LTH-02-sua-tag.md`.
