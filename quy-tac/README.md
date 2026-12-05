# Quy tắc tag SketchUp HOT – bản 4.4 (05/12/2026)

Bản gốc của quy tắc tag. Bản dạng prompt / skill: `prompts/quy-tac-tag-hot.md`.

| File | Là gì |
|---|---|
| `HOT - QUY TAC TAG SKETCHUP.xlsx` | Danh sách tag chuẩn (sheet TAG), dải số, folder, ghép 5D+, sheet KIEM TRA để dán tag của model vào soát |
| `HOT - QUY TAC TAG SKETCHUP - A3 hop.pdf` | Bản in A3 để họp (3 tờ) |
| `mk_tag.py` | Script sinh PDF họp |
| `cap_nhat_xlsx.py` | Script đã dùng để nâng Excel từ 4.2 lên 4.4 (chạy một lần; giữ lại để làm mẫu cho lần sửa sau) |

## Lưu ý
- `mk_tag.py` dùng khung tên của `mk_pdf.py` (bộ script hồ sơ phase 3 của từng công trình, có font UTM Avo, logo và PDF mẫu khung HOT) nên **không chạy độc lập trong repo này**. Chép vào thư mục `phase3/script/` của công trình rồi chạy `python mk_tag.py`.
- Excel sau khi sửa bằng script chưa được mở tính lại bằng Excel / LibreOffice trên máy tạo ra nó – mở kiểm sheet KIEM TRA trước khi chép lên Drive.
- Không sửa tay trên bản Drive; sửa ở đây rồi chép lên.

## Lịch sử
- **4.4** – tag 000–099, 100–152 và từ 900 trở đi luôn có trong file, không được xoá dù rỗng; thêm 160, 162, 164.
- **4.3** – 160 = mỗi tầng một component `1ST DOOR WINDOW`… gom hết cửa; 162 / 164 luôn tạo sẵn cho plugin HOT; khung thép frame / sub frame về dải sau 300 (`321`, `322`).
- **4.2** – 170 LIGHTING, 180 MEP (181–189), 203 Cote layout, 994 RANH DAT.

Chưa chốt: `0X7 wall frame`, `0X2 ceiling frame`, `102 Roof frame` có chuyển sang dải 300 không.
