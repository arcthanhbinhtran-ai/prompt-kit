---
ma_phieu: 261216-LTH-02
du_an: LTH
nguoi_lam: nv-mo-hinh
may: PC Bình
phan_mem: SketchUp
trang_thai: Chờ sếp duyệt
can_phan_bien: không
han: 2026-12-16
so_lan_tra_lai: 1
nguon: họp 261216-hop-LTH
---

## Mục tiêu
Sửa tag model LTH theo báo cáo 261216-LTH-01 và các quyết định trong `hop/261216-hop-LTH.md`, ra bản 21.1 sạch tag để tiếp tục hồ sơ Phase 3.

## Đầu vào
- `E:\00.WORK\02. HOT\LTH\101226 - LTH 21.0.skp` (đang mở trên PC Bình)
- Báo cáo: `giao-viec/261216-LTH-01-bao-cao.md`; quyết định: `hop/261216-hop-LTH.md`
- Quy tắc: `quy-tac/HOT - QUY TAC TAG SKETCHUP.xlsx` (bản 4.7)

## Đầu ra
- `E:\00.WORK\02. HOT\LTH\161226 - LTH 21.1.skp` (Save As; KHÔNG ghi đè 21.0)
- Script Ruby đã dùng: `hot-office/giao-viec/261216-LTH-02-sua-tag.rb`
- Báo cáo ngắn: `giao-viec/261216-LTH-02-bao-cao.md` (đã sửa gì, còn gì, số liệu trước/sau)

## Tiêu chí đạt
- [ ] Các mục 1–8 trong biên bản họp đã làm đúng
- [ ] 19 group/component cấp ngoài cùng có tag đúng (thép 320–334, khung mái 102, bê tông 300); đối tượng không chắc → để nguyên, ghi vào Câu hỏi
- [ ] Mặt/cạnh nằm trên tag (trừ REF) được bọc vào group mang đúng tag đó (giữ nguyên cách bật/tắt)
- [ ] Đổi tên tag thay vì xoá rồi tạo; so tên bằng casecmp
- [ ] Không xoá tag nào còn đối tượng; `Tag` chuyển hết đối tượng sang tag đúng trước
- [ ] Bản 21.0 không bị sửa

## Câu hỏi
1. Tên tag cha móng: em đặt `310 - FOUNDATION` (số tròn → VIẾT HOA như `320 - STEEL FRAME`). (A) giữ `310 - FOUNDATION`; (B) đổi thành `310 - Foundation` như ví dụ khi giao.
2. `Group#479` (20,5 × 7,2 × 1,35 m, trong `Component#82` / BAN TACH TANG) chuyển từ `HIDE` (đang bật) sang `990 - HIDE` (đang tắt) nên nay bị ẩn ở cả 17 scene. (A) đúng ý – để ẩn; (B) cần hiện → chuyển sang tag nội dung đúng (nhờ chỉ tag).
3. `CABIN TACH - san tang 1` (chứa sàn hoàn thiện 018 + khung sàn) em gắn `019 - 1ST floor`. (A) giữ 019; (B) đổi `014 - 1ST finished` (tag cha của 018).
4. Trục `ĐỊNH VỊ TRỤC` ×3 (cấp ngoài cùng, Untagged): (A) `201 - Axis`; (B) `900 - GRID`.
5. `Component#445 - BAN TACH TANG` (khối tách tầng, chứa lẫn 020/005/006/028): (A) `020 - 2ND`; (B) `990 - HIDE` nếu chỉ là bản trình bày tách tầng.
6. Group#134 (mặt phẳng 625 × 603 m ở cao độ 0): (A) `001 - GROUND`; (B) `000 - AROUND`.
7. Group#65 (đang ẩn, 2 group lớn) và Component#414 (2 tấm 25 × 37,5 m trên 020): (A) `990 - HIDE`; (B) xoá / chuyển vào phiếu dọn riêng.
8. 4 tấm dày 25 mm Group#579, #581, #582, #584 (z 7050–10187, không vật liệu): là gì? (A) cửa → `161 - Door`/`163 - Window`; (B) vách → tag tường tầng tương ứng.
9. Thép lồng còn Untagged bên trong khung cabin (ví dụ `Component#277` 50x100, `Component#303`, `Component#15`) và 2 bản `Component#336` đang mang `017 - 1ST wall frame`: (A) mở phiếu mới gắn tag từng thanh theo tiết diện 321–334; (B) để nguyên.
10. 1 mặt trên `152 - Open` nằm trong definition không được đặt (Group#590) và các definition thừa: (A) purge model ở phiếu sau; (B) để nguyên.

## Đầu ra đã làm
- `E:\00.WORK\02. HOT\LTH\161226 - LTH 21.1.skp` (đã lưu 16/12 10:56)
- Script: `hot-office/giao-viec/261216-LTH-02-sua-tag.rb`
- Báo cáo: `giao-viec/261216-LTH-02-bao-cao.md`
- Lần 2: 21.1 lưu lại 16/12 11:07:19; script `hot-office/giao-viec/261216-LTH-02-sua-tag-lan2.rb`; báo cáo mục "## Lần 2"

## Kết quả kiểm tra
QC 2026-12-16: TRẢ LẠI
Lỗi: 1) `Group#53` (lưới, 544 nét trên `930 - GRID 3000`) – gắn `900 - GRID`, tag này tắt ở cả 17 scene → lưới **mất ở Scene 1, 2, 3, 5, 6, 7, 12** (trước đây group Untagged, 930 bật ở 7 scene này). Trái với "hiển thị không đổi" – gắn `930 - GRID 3000` cho group (đúng nội dung, hiện/ẩn giữ y như cũ).
      2) Mục 2 biên bản chưa xong – còn 3 tag có dấu trong thư mục `NamO Door`: `Cửa - Khung` (4 đối tượng), `Cửa - Kính` (1), `Cửa - Phụ kiện` (2) – đổi tên không dấu (vd. `Cua - Khung`) bằng `layer.name=`, hoặc nếu là tag plugin tự sinh thì gộp về Untagged theo quy tắc 4.7; ghi rõ cách chọn trong báo cáo.
      3) Báo cáo – `fix_shared_edges` chạy cho mọi definition nhưng báo cáo chỉ nêu 283 cạnh của `000 - AROUND` – bổ sung số cạnh đã đặt Untagged theo từng tag cũ; nếu có cạnh từ tag đang tắt ở scene (001, 900, 930, 960, 975, 990, 991, 993) thì nêu rõ vì cạnh đó nay hiện.
Đã đúng: mục 1, 3, 7, 8 (tag mới/đổi tên/xoá khớp; 034, 044 có, ở gốc); 8 group cấp ngoài mang đúng tag ghi trong báo cáo; `310 - FOUNDATION` viết HOA đúng luật (số tròn HOA – bảng 4.7, trang DAI SO); 283 cạnh của 000 về Untagged đúng luật (mặt/cạnh để Untagged) và không đổi hiển thị (000 bật ở cả 17 scene); bản 21.0 mtime 2026-12-16 09:45:53, không bị ghi đè.
Số kiểm lại (21.1, modified? = false trước/sau khi soát): 123 tag · 11/96 cấp ngoài Untagged · 111 mặt/cạnh trên tag (110 REF + 1 `152 - Open` trong definition không đặt) – khớp báo cáo.
Chưa so được: `Group#479` – tag `HIDE` đã xoá ở 21.1, không mở 21.0 (sẽ đổi model đang mở) nên chưa biết trước đây HIDE có ẩn ở scene nào. Nay `990 - HIDE` ẩn ở cả 17 scene → chờ sếp chốt câu hỏi 2.
Sếp cần chốt thêm: `189` trong bảng quy tắc 4.7 đang là `189 - Plumbing 3` – biên bản đặt `189 - Water in`, cần đưa vào phiếu 03 (hiện phiếu 03 chỉ ghi mục 3, 5, 6).

QC 2026-12-16 lần 2: ĐẠT
Soát trên model thật: `E:\00.WORK\02. HOT\LTH\161226 - LTH 21.1.skp` (mtime 13:14:24), chỉ đọc, `modified? = false` trước và sau (3 đoạn Ruby đọc).
1) 3 lỗi lần 1 đã hết: `Group#53` mang `930 - GRID 3000`, hiện đúng ở Scene 1, 2, 3, 5, 6, 7, 12 · quét toàn bộ 125 tên tag (kể Untagged) không còn ký tự có dấu (NamO: `Cua - Khung`, `Cua - Kinh`, `Cua - Phu kien`) · báo cáo Lần 2 đã ghi số cạnh: 250 + 33 bản tách = 283, tất cả từ `000 - AROUND` (bật cả 17 scene).
2) Quyết định 11:04 đúng: `Component#440 CABIN TACH - san tang 1` → `014 - 1ST finished`; 3 `ĐỊNH VỊ TRỤC` → `201 - Axis` (bật 17 scene); `Component#445 - BAN TACH TANG` → `020 - 2ND`; `Group#134` → `001 - GROUND` (ẩn cả 17 scene – sếp chọn giữ, 13:13); `Group#65`, `Component#414` → `990 - HIDE`; `Group#479` ở `990 - HIDE` (trong Component#82); `189 - Water interior`; `310 - FOUNDATION` giữ.
3) 4 tấm 25 mm đã xoá: không còn definition `Group#579/581/582/584`.
4) Số: 124 tag · 0/92 cấp ngoài Untagged (96 − 4 tấm) · 111 mặt/cạnh trên tag = 110 REF + 1 `152 - Open` (definition không đặt).
5) Quét lại 124 tag với bảng 4.7: không có tag không số ngoài REF / NamO Door / 5D+; đủ mọi tag "Giữ khi rỗng"; tên khớp bảng hoặc là biến thể cho phép (`0X2 … / bar top`, `181`/`184 - Switch`/`185 - Socket / Standby power`/`186 - CB` là tên tạm đặt lại theo công trình, `301`, `311–313` trong dải móng 301–319, `189 - Water interior` và `310 - FOUNDATION` theo quyết định sếp).
6) Bản 21.0 mtime 2026-12-16 09:45:53 – không đổi.
Ghi nhận (không phải lỗi) – sếp xoá móng không dùng lúc nghỉ, lưu 13:14:
  a) Tag móng sau khi xoá: KHÔNG tag nào rỗng – `300 - STRUCTURE` 1, `301 - Mong option 1` 4, `310 - FOUNDATION` 1, `311 - Mong don` 37, `312 - Mong kim cuong` 19, `313 - Da kieng` 1 đối tượng, tất cả đều nằm trong definition có đặt. Theo bảng 4.7 chỉ `300` là "Giữ khi rỗng"; 301–319 (kể cả 310) không thuộc danh sách này.
  b) Definition móng mồ côi: 0 definition móng riêng. Có 1 definition tổng hợp mồ côi `Component#447 - BAN TACH TANG` (bản tách tầng cũ) chứa lồng 310/311/313. Model có tổng 20 definition không còn instance – để nguyên theo câu 10 sếp đã chốt.

