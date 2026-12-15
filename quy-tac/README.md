# Quy tắc tag SketchUp HOT – bản 4.7 (11/12/2026)

Bản gốc của quy tắc tag. Bản dạng prompt / skill: `prompts/quy-tac-tag-hot.md`.

| File | Là gì |
|---|---|
| `HOT - QUY TAC TAG SKETCHUP.xlsx` | Danh sách tag chuẩn (sheet TAG), dải số, folder, ghép 5D+, sheet KIEM TRA để dán tag của model vào soát |
| `HOT - QUY TAC TAG SKETCHUP - A3 hop.pdf` | Bản in A3 để họp (3 tờ) |
| `mk_tag.py` | Script sinh PDF họp |
| `HOT - QUY TRINH DON MODEL SU - A3 (ban 4 - 11-12).pdf` | Quy trình dọn model SketchUp trước khi chạy hồ sơ (bản 4, tag 4.7): tờ 1 cấu trúc tầng + 12 bước, tờ 2 bảng tích DỰNG / KIỂM |
| `HOT - QUY TRINH DON MODEL SU - BANG TICH (ban 4 - 11-12).xlsx` | Excel bảng tích bản 4: chọn V / X / -, tự đếm và ra KẾT LUẬN |
| `HOT - QUY TRINH THIET KE - cap nhat 08-12-2026.xlsx` | Quy trình thiết kế HOT phase 0–3 (phase 3 theo danh mục hồ sơ mới) |
| `mk_quytrinh.py` | Script sinh Excel quy trình |
| `mk_donmodel.py` | Script sinh PDF + Excel dọn model bản 4 (chạy như `mk_tag.py`) |
| `mk_chuanhoa.py` | Bản 3 (08/12, tag 4.6) – đã thay bằng `mk_donmodel.py`, giữ để tham khảo phần tự nạp thông tin dự án |
| `sketchup/hot_tag_khung.rb` | Gắn tag khung thép theo tiết diện (4.5) |
| `sketchup/hot_khung3d.rb` | Phối cảnh tô màu khung chính / phụ để duyệt cách chia |
| `cap_nhat_xlsx.py` | Script đã dùng để nâng Excel từ 4.2 lên 4.4 (chạy một lần; giữ lại để làm mẫu cho lần sửa sau) |

## Lưu ý
- `mk_tag.py` dùng khung tên của `mk_pdf.py` (bộ script hồ sơ phase 3 của từng công trình, có font UTM Avo, logo và PDF mẫu khung HOT) nên **không chạy độc lập trong repo này**. Chép vào thư mục `phase3/script/` của công trình rồi chạy `python mk_tag.py`.
- Excel sau khi sửa bằng script chưa được mở tính lại bằng Excel / LibreOffice trên máy tạo ra nó – mở kiểm sheet KIEM TRA trước khi chép lên Drive.
- Không sửa tay trên bản Drive; sửa ở đây rồi chép lên.

## Lịch sử
- **4.7** (11/12/2026) – tầng `0X0` chia 3 phần (4 nếu phức tạp): kết cấu `300 - STRUCTURE` (tag chung cả file, mỗi tầng 1 component; sàn bê tông vẫn `0X9` theo tầng) · tường + cửa `0X5` (mỗi hướng 1 group `004`–`008` chứa cả tường lẫn cửa; cửa không gom vào 160 nữa) · hoàn thiện + nội thất `0X4` (`014 - 1ST finished`, sàn hoàn thiện `0X8`). Tag mới `154 - 2D furniture`, `156 - 2D sanitary`. Tờ in quy trình dọn model: `HOT - QUY TRINH DON MODEL SU - A3 (ban 4 - 11-12).pdf`.
- **4.6** (08/12/2026) – tường mỗi tầng gom 1 group ở tag tường tầng `0X5`; từng bức là group riêng gắn `004`–`008`; `006 FRONT` chỉ là tường mặt tiền, `008 MID` là tường không thuộc 4 mặt kia. Bỏ câu cũ "group tường nằm ở FRONT". PDF họp đã lên 4.6; **Excel chưa nâng** (vẫn 4.4).
- **4.5** – khung thép chia theo tiết diện (320 nhóm · 321 khung chính 100x100 · 331–334 khung phụ), gắn tag từng thanh, thép Untagged phải gắn; mái tầng 1 ở 102, mái tầng trên tính khung chính; bê tông (móng 300–319, đà kiềng 313, dầm 003) thuộc kết cấu; Text / Dim ở 991; tag plugin gộp về Untagged; đèn ở 170. Script mẫu trong `sketchup/`. PDF họp đã nâng lên 4.5 (08/12/2026); **Excel chưa nâng** (vẫn 4.4).
- **4.4** – tag 000–099, 100–152 và từ 900 trở đi luôn có trong file, không được xoá dù rỗng; thêm 160, 162, 164.
- **4.3** – 160 = mỗi tầng một component `1ST DOOR WINDOW`… gom hết cửa; 162 / 164 luôn tạo sẵn cho plugin HOT; khung thép frame / sub frame về dải sau 300 (`321`, `322`).
- **4.2** – 170 LIGHTING, 180 MEP (181–189), 203 Cote layout, 994 RANH DAT.

Chưa chốt: `0X7 wall frame`, `0X2 ceiling frame`, `102 Roof frame` có chuyển sang dải 300 không.
