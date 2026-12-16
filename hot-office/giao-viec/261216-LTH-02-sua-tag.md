---
ma_phieu: 261216-LTH-02
du_an: LTH
nguoi_lam: nv-mo-hinh
may: PC Bình
phan_mem: SketchUp
trang_thai: Đang làm
can_phan_bien: không
han: 2026-12-16
so_lan_tra_lai: 0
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

## Kết quả kiểm tra
