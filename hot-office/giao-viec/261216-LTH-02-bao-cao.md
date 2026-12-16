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

## Lần 2 (sau QC trả lại lần 1 + quyết định sếp "Bổ sung 11:04")

- Model: `E:\00.WORK\02. HOT\LTH\161226 - LTH 21.1.skp` – lưu 16/12 11:07:19 (`modified? = false`). Bản 21.0 không bị mở, không bị ghi (mtime vẫn 09:45:53).
- Script: `hot-office/giao-viec/261216-LTH-02-sua-tag-lan2.rb` (module `HOT_LTH02B`: `tim_canh`, `sua`, `kiem_canh`, `dem`, `luu`). Mọi sửa nằm trong một `start_operation` / `commit_operation` ("LTH02 lan 2"). Đổi tên bằng `layer.name=`, tìm tag bằng `casecmp`.

### 1. Ba lỗi QC
1. **Lưới `Group#53`**: `900 - GRID` → `930 - GRID 3000`. Lưới hiện lại ở Scene 1, 2, 3, 5, 6, 7, 12, đúng như trước lần 1.
2. **3 tag có dấu trong `NamO Door`**: đổi tên, không xoá rồi tạo lại. `Cửa - Khung` → `Cua - Khung`, `Cửa - Kính` → `Cua - Kinh`, `Cửa - Phụ kiện` → `Cua - Phu kien`. Em không gộp về Untagged vì 3 tag này đang có đối tượng và đang dùng cho cửa; đổi tên thì giữ nguyên đối tượng và cách bật/tắt.
3. **Cạnh mà `fix_shared_edges` lần 1 đặt về Untagged**
   - Cách đếm: em không mở 21.0. Em chép `161226 - LTH 21.1.skb` (bản SketchUp lưu sau bước A lần 1, trước bước B) sang `%TEMP%\LTH02_tam_skb.skp`, mở tạm bản sao đó rồi chạy lại đúng điều kiện của `fix_shared_edges`. Bản sao khớp trạng thái sau bước A: 123 tag, 11 Untagged cấp ngoài, 903 mặt/cạnh trên tag. Sau đó em mở lại 21.1.
   - Kết quả: **250 cạnh, tất cả thuộc `000 - AROUND`**, không có cạnh của tag nào khác. Theo definition: Group#444 62 · Group#482 62 · Component#23 50 · Component#24 41 · Group#447 33 · Group#448 2. Cộng 33 cạnh của bản tách `Group#2358` (tách từ Group#447) thì đủ **283**, khớp lần 1.
   - Kiểm trên 21.1: tìm theo `persistent_id`, thấy đủ 250 cạnh và cả 250 vẫn Untagged. `000 - AROUND` bật ở cả 17 scene, nên **không có cạnh nào mới hiện ra ở scene nào**. Không có cạnh từ tag 001, 900, 930, 960, 975, 990, 991, 993. Không cần trả lại tag.

### 2. Quyết định của sếp đã áp
| Câu | Đối tượng | Trước → Sau | Hiển thị theo scene |
|---|---|---|---|
| 2 | Group#479 | để nguyên trên `990 - HIDE` | ẩn ở cả 17 scene (đúng ý sếp) |
| 3 | `CABIN TACH - san tang 1` (Component#440) | `019 - 1ST floor` → `014 - 1ST finished` | 014 bật ở cả 17 scene, không đổi |
| 4 | `ĐỊNH VỊ TRỤC` ×3 | Untagged → `201 - Axis` (tag mới, tạo ở gốc, đang bật) | hiện ở cả 17 scene, không đổi |
| 5 | Component#445 BAN TACH TANG | Untagged → `020 - 2ND` | 020 bật ở cả 17 scene, không đổi |
| 6 | Group#134 (mặt nền 625 × 603 m) | Untagged → `001 - GROUND` | **trước hiện ở cả 17 scene, nay ẩn ở cả 17 scene**, vì 001 tắt ở mọi scene |
| 7 | Group#65 | Untagged → `990 - HIDE` | vốn đã ẩn (hidden), không đổi |
| 7 | Component#414 | Untagged → `990 - HIDE` | **trước hiện, nay ẩn ở cả 17 scene** (đúng ý "HIDE") |
| 189 | tag | `189 - Water in` → `189 - Water interior` (đổi tên) | không đổi |

- Câu 1, 9, 10: không làm gì. Câu 8: 4 tấm 25 mm (Group#579, #581, #582, #584) chưa gắn tag, chờ trưởng phòng chụp ảnh.
- **Cần sếp xem:** sau câu 6, mặt nền Group#134 bị ẩn ở mọi scene. Hai cách xử lý: (A) giữ như vậy, nếu mặt nền không cần ra hình; (B) bật `001 - GROUND` ở các scene cần mặt nền. Em chưa đổi cách bật/tắt scene nào.

### 3. Số liệu sau lần 2
| Chỉ số | Sau lần 1 | Sau lần 2 |
|---|---|---|
| Tổng tag (không kể Untagged) | 123 | 124 (+`201 - Axis`) |
| Group/component cấp ngoài cùng | 96 | 96 |
| … trong đó Untagged | 11 | 4 (Group#579, #581, #582, #584 – câu 8) |
| Mặt/cạnh nằm trên tag | 111 | 111 (110 REF + 1 `152 - Open` trong definition không đặt) |

- File tạm (không thuộc dự án, có thể xoá): `%TEMP%\LTH02_tam_skb.skp` và `%TEMP%\LTH02_canh_fix_shared_edges.json`.
- Lưu ý: SketchUp đã ghi đè `161226 - LTH 21.1.skb` bằng bản 21.1 trước lần 2.
