---
ma_phieu: 261216-LTH-01
du_an: LTH
nguoi_lam: nv-mo-hinh
phan_mem: SketchUp
trang_thai: Đã duyệt
can_phan_bien: không
han: 2026-12-16
so_lan_tra_lai: 0
nguon: sếp
---

## Mục tiêu
Kiểm tra tag của model LTH 21.0 theo quy tắc tag HOT, để biết model đã sạch chưa trước khi ra tiếp hồ sơ Phase 3. Chỉ đọc, không sửa.

## Đầu vào
- Model đang mở trong SketchUp: `G:\My Drive\00.WORK\LTH HỒ SƠ\101226 - LTH 21.0.skp`
- Quy tắc: `quy-tac/HOT - QUY TAC TAG SKETCHUP.xlsx` (bản chuẩn trên repo)

## Đầu ra
- Báo cáo `hot-office/giao-viec/261216-LTH-01-bao-cao.md`: danh sách tag, số đối tượng mỗi tag, các lỗi theo nhóm.

## Tiêu chí đạt
- [x] Liệt kê đủ mọi tag (cả thư mục tag) và số đối tượng trên mỗi tag
- [x] Chỉ ra: tag không có số, tag không có trong quy tắc, sai số / sai tên / sai hoa thường, tag khung bị thiếu, tag rỗng ngoài danh sách được giữ
- [x] Đối tượng hình học (face/edge) nằm trực tiếp trên tag khác Untagged; group/component Untagged ở cấp ngoài cùng
- [x] Không sửa, không lưu model

## Câu hỏi

## Kết quả kiểm tra
Báo cáo: `hot-office/giao-viec/261216-LTH-01-bao-cao.md` (chỉ đọc, model không sửa/không lưu). Câu hỏi cho sếp ở mục 5 báo cáo.

QC 2026-12-16: ĐẠT
Kiểm lại trên model thật (SketchUp MCP, chỉ đọc; modified? = false trước và sau), file đang mở: `E:\00.WORK\02. HOT\LTH\101226 - LTH 21.0.skp`
- Tổng số tag (không kể Untagged): 121 – khớp báo cáo.
- Group/component cấp ngoài cùng Untagged: 19/95 – khớp (cùng danh sách: CABIN TACH ×3, CABIN - MEP, BAN TACH TANG, ĐỊNH VỊ TRỤC ×3…).
- Mặt/cạnh nằm trực tiếp trên tag (model.entities + mỗi definition đang dùng 1 lần): 958 – khớp, phân bổ theo tag khớp bảng 3.6.
Logic so với quy tắc bản 4.7 (sheet HUONG DAN, TAG):
- `300 - FOUNDATION` → `300 - STRUCTURE`: đúng (TAG: 300 - STRUCTURE, Giữ khi rỗng = Có, mới ở 4.7).
- `041 - WATER IN`: đúng là trùng số – model có cả `041 - 4TH ceiling` (tag chuẩn) và `041 - WATER IN`.
- 7 tag khung thiếu (014, 024, 034, 044, 154, 156, 300): đúng, cả 7 có "Giữ khi rỗng" = Có; HUONG DAN ghi "toàn bộ 000-099 … thêm 160, 162, 164, 154, 156, 300". Các tag khung khác (000-009, 0X0-0X9 trừ 0X4, 100-152, 160/162/164, 900+) model đều có. Không bỏ sót.
- Đủ các nhóm lỗi trong tiêu chí (không số, ngoài quy tắc, sai số/tên/hoa thường, khung thiếu, rỗng ngoài danh sách giữ, mặt/cạnh trên tag, Untagged cấp ngoài).
Ghi chú (không phải lỗi, không trả lại):
1) Mục 4 đề xuất 1 – khung thép cabin ghi "nằm trong 300 - STRUCTURE": theo 4.5/4.7 thép chia theo tiết diện ở 320–334 (gắn từng thanh), khung mái tầng 1 ở 102 Roof frame; 300 chỉ chứa cột/dầm/sàn/thang bê tông. NV Mô hình sửa lại khi làm phiếu dọn.
2) Cần sếp chốt: bản chuẩn E: hay G: (kết quả trên áp cho bản E:); 034/044 bắt buộc vì 030/040 mỗi tầng chỉ có 1 đối tượng – công trình thật có 4 tầng không; 990.1 nằm dải 900+ nhưng không có trong bảng – xoá hay giữ; cùng 7 câu hỏi ở mục 5 báo cáo.
