# Sổ đồ nghề

Công cụ để nguyên chỗ cũ, file này chỉ ghi đường dẫn và cách dùng. Gốc: `G:\My Drive\00.WORK\` (Drive) và repo `prompt-kit` (`..` tính từ thư mục này).

Code mới hoặc sửa code: đưa vào repo qua pull request. File nặng (.zip, .rbz, .3dm) giữ trên Drive.

## Dùng chung
| Công cụ | Đường dẫn | Dùng khi |
|---|---|---|
| Quy trình thiết kế | `../quy-tac/HOT - QUY TRINH THIET KE - cap nhat 08-12-2026.xlsx` | Xác định tờ cần có theo phase |
| Sổ bài học | `../bai-hoc.md` | Đọc trước mọi việc; ghi bằng skill ghi-bai-hoc |
| Skill (plugin prompt-kit) | `../plugins/prompt-kit/skills/` | quy-chuan-ho-so, kiem-tra-ho-so, quy-tac-tag-hot, quy-trinh-ho-so-hot, ghi-bai-hoc, ra-soat-skill… |

## NV Mô hình
| Công cụ | Đường dẫn | Dùng khi |
|---|---|---|
| Quy tắc tag SketchUp | `../quy-tac/HOT - QUY TAC TAG SKETCHUP.xlsx` (+ PDF A3) | Gắn / kiểm tag |
| Quy trình dọn model SU bản 4 + bảng tích | `../quy-tac/HOT - QUY TRINH DON MODEL SU - ...` | Dọn model trước khi ra hồ sơ |
| Script tag / khung | `../quy-tac/sketchup/hot_tag_khung.rb`, `hot_khung3d.rb` | Gắn tag khung thép, dựng khung 3D |
| Plugin HOME | (cài trong SketchUp) | Cote, Space (5D+), HOT TREE |
| M5_Blender_SU.rbz | `_BO CONG CU RENDER BLENDER\SKETCHUP\` | Chuyển SketchUp ↔ Blender |
| Tool thien25 (line, rectangle, merge) | `_BO CONG CU RENDER BLENDER\thien25_*.zip` | Dựng hình nhanh |

## NV Bản vẽ
| Công cụ | Đường dẫn | Dùng khi |
|---|---|---|
| Mẫu triển khai Rhino | `_BO MAU TRIEN KHAI\MAU_TRIEN KHAI.3dm` | Tờ triển khai trong Rhino |
| Khung tên / thư viện | `_BO MAU TRIEN KHAI\code\khung_lib.py` | Dựng khung tên, khung tờ |
| Chữ bản vẽ / CNC | `_BO MAU TRIEN KHAI\code\ban_ve_chu.py`, `cnc_font.py` | Chữ trên bản vẽ, chữ CNC |
| Phối cảnh Rhino | `_BO MAU TRIEN KHAI\code\phoi_canh.py` | Hình phối cảnh trên tờ |
| Quy chuẩn chữ | `_BO MAU TRIEN KHAI\QUY CHUAN CHU.txt`, `HUONG DAN.txt` | Cỡ chữ, cách dùng bộ mẫu |
| Ví dụ dự án | `_BO MAU TRIEN KHAI\vi_du_doan_nhu_hai\khung_du_an.py`, `bao_cao_pdf.py` | Mẫu ra bộ + báo cáo PDF |

## NV Phối cảnh
| Công cụ | Đường dẫn | Dùng khi |
|---|---|---|
| Hướng dẫn cài | `_BO CONG CU RENDER BLENDER\00_DOC TRUOC - CAI DAT.txt` | Lần đầu trên máy mới |
| Render một góc | `_ren_mot.py` | Render từng camera |
| Cảnh camera | `_canh_cam.py` | Đặt / lưu camera |
| Tách theo component | `_tach_theo_component.py` | Tách model SU khi đưa vào Blender |
| Cấu hình render | `render_cfg.json`, `cau_hinh.json` | Thông số chung |
| Xuất PDF phối cảnh | `xuat_pdf.py` (hoặc skill ghep-pdf-render) | Ghép ảnh thành PDF |
| Addon | `max_import_pro.zip`, `m5_link_sb.zip`, `m5_blender_su.zip`, `blender_mcp_extension.zip` | Mở file 3ds Max, nối SU–Blender, MCP |
| Nhật ký sửa so với SU gốc | `NHAT KY SUA SO VOI SU GOC.txt` | Biết các chỉnh đã làm trong Blender |

**Cần dọn (chờ sếp chốt):** `cau_hinh.json` và `xuat_pdf.py` có 2 bản (gốc và `RENDER\_PDF\`); `gvb_render.py`, `gvb_scene.py` là code riêng GVB nằm trong bộ chung.

## NV Kiểm tra
| Công cụ | Đường dẫn | Dùng khi |
|---|---|---|
| Skill kiem-tra-ho-so | plugin prompt-kit | Soát 6 vòng mọi hồ sơ |
| Bảng tích dọn model | `../quy-tac/HOT - QUY TRINH DON MODEL SU - BANG TICH (ban 4 - 11-12).xlsx` | Soát model |
| Hướng dẫn check báo giá | `LTH HỒ SƠ\PHASE 3\TRAO ĐỔI BÁO GIÁ\HUONG DAN - CHECK BAO GIA.md` | Soát thống kê / báo giá |
| Nhận xét hậu kỳ | `LTH HỒ SƠ\RENDER\NHAN_XET_HAU_KY_v03.md` | Soát ảnh render |
