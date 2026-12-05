---
title: Quy tắc tag SketchUp HOT (bản 4.2)
description: Quy tắc đánh số và đặt tên tag SketchUp của văn phòng HOT, kèm bảng ghép với plugin 5D+. Đọc TRƯỚC khi gắn tag, dọn file, kiểm tra tag hoặc khai 5D+ cho bất kỳ model SketchUp nào của HOT.
tags: [sketchup, tag, layer, 5d-plus, hot, quy-chuan]
skill: true
---

# Quy tắc tag SketchUp HOT – bản 4.2 (05/12/2026)

**Bản gốc là file Excel `quy-tac/HOT - QUY TAC TAG SKETCHUP.xlsx`** (sinh từ `quy-tac/mk_tag_xlsx.py`), có sheet KIEM TRA để dán danh sách tag của model và tự báo lỗi. Khi đổi quy tắc: sửa script → chạy lại → cập nhật file này → chép Excel lên Drive.

**Nơi lưu (tìm lại ở đây):**

| Nơi | Đường dẫn | Vai trò |
|---|---|---|
| Repo prompt-kit | `quy-tac/HOT - QUY TAC TAG SKETCHUP.xlsx` · `quy-tac/HOT - QUY TAC TAG SKETCHUP - A3 hop.pdf` · `quy-tac/mk_tag_xlsx.py` | **bản gốc**, sửa ở đây |
| Google Drive | `G:\My Drive\00.WORK\_QUY TAC HOT\` (Excel + PDF) | bản chép để mở nhanh, phát cho phòng – không sửa tay |
| Máy anh (LTH) | `C:\Users\Admin\Desktop\BINH\LTH\_layout\cabin\phase3\` | bản đi kèm hồ sơ cabin |
| Repo lth-cabin-ho-so-concept | `phase3/mk_tag.py` | script sinh PDF họp |

Bản in để họp: `quy-tac/HOT - QUY TAC TAG SKETCHUP - A3 hop.pdf` (3 tờ A3, sinh bằng `phase3/mk_tag.py` trong repo `lth-cabin-ho-so-concept`).

## 1. Nguyên tắc chung

- **Tag chỉ gắn cho group / component.** Mặt và cạnh luôn để Untagged.
- **Lồng bằng component:** 010 gán cho một component chứa nguyên tầng 1, bên trong có nhiều tag khác. Tường cũng vậy: tường bên trong là WALL, nhưng group tường có thể nằm ở tag FRONT để tắt cả mặt tiền.
- **Bóc lớp:** tắt tag thì phần phía trên tắt đi để lớp bên dưới lộ dần ra. VD tắt 101 (hoàn thiện mái) thì thấy 102 (khung mái).
- Có tag trông như trùng, nhưng khi kết hợp với component thì hợp lý: một vật chỉ hiện khi mọi tag chứa nó đều bật.
- **Tag không có số là lỗi** (tag CAD, thư viện, tạm): gom về tag có số hoặc xoá trước khi ra hồ sơ.
- **Số nào chưa dùng thì không tạo tag**, không để tag trống.
- **Ngoại lệ – tag khung luôn giữ, kể cả khi trống:** 000 - AROUND, 001 - GROUND, tag tầng 0X0 (010 - 1ST, 020 - 2ND, 030 - 3RD…, đủ số tầng của công trình), 100 - ROOF, 101 - Roof finished, 102 - Roof frame. Khi dọn tag không được xoá các tag này.
- **Folder tag:** `REF` gom tag tham chiếu vật liệu tên "1. …" (không xoá); `NamO` gom tag thư viện cửa NamO (giữ tên); `170 - LIGHTING` gom các loại đèn 170.x; `5D+` cho tag Classification của 5D+ (đề xuất, chờ thử).
- **Cửa đi / cửa sổ:** bậu cách sàn > 150 mm là cửa sổ (163), còn lại là cửa đi (161). Tên component cửa không ghi "Vẽ tay".
- **Tên tầng:** 1ST, 2ND, 3RD, 4TH…; hầm BM; mái RF.

## 2. Dải số

| Dải | Nhóm | Ghi chú |
|---|---|---|
| 000–009 | Quản lý xem | bao cảnh, cột, dầm, hướng, thang |
| 0X0–0X9 | Tầng X | 0X0 = component cả tầng; 0X1–0X9 phần phụ của tầng |
| 100–199 | Kiến trúc, nội thất, cơ điện | mái, dầm, nội thất, cửa, cơ, điện, nước |
| 200–299 | Làm layout | 201 trục đề xuất · 210 SPACE |
| 300–399 | Kết cấu | dành riêng |
| 500–599 | Hoàn thiện bề mặt nội thất | dành riêng |
| 900–999 | Phụ trợ | lưới, ẩn, ghi chú, flycam, người, xe, cây |

## 3. Cách viết tên

- Dạng `NNN - Nội dung`: 3 chữ số, dấu ` - `, rồi chữ. Riêng `000B`, `009B`.
- **VIẾT HOA:** 000–009, số tròn (010, 150, 160…), 900 trở đi. VD `010 - 1ST`, `150 - FURNITURE`, `960 - GRID 600`.
- **Tag con viết thường** (chữ đầu hoa) như file: `011 - 1ST ceiling`, `151 - Closed`.

## 4. Dải 000–009

| Tag | Chứa gì |
|---|---|
| 000 - AROUND | bao cảnh xung quanh khu đất, hiện trạng |
| 000B - AROUND B | bao cảnh lớp 2 (xa hơn) |
| 001 - GROUND | địa hình, nền đất |
| 002 - COLUMNS | cột |
| 003 - BEAMS | dầm |
| 004 - LEFT | mảng tường hướng trái |
| 005 - RIGHT | mảng tường hướng phải |
| 006 - FRONT | mảng tường hướng trước (tắt cả mặt tiền) |
| 007 - BACK | mảng tường hướng sau |
| 008 - MID | tường giữa, tắt khi xem nội thất |
| 009 - STAIR / ELEVATOR | cầu thang, thang máy |
| 009B - BASEMENT | tầng hầm |

## 5. Mẫu một tầng: 010–019 (tầng 1)

| Tag | Chứa gì |
|---|---|
| 010 - 1ST | component chứa nguyên tầng 1 |
| 011 - 1ST ceiling | trần hoàn thiện (5D+: A. FINISHING CEILING) |
| 012 - 1ST ceiling frame / bar top | khung trần; chỉ đặt "bar top" khi công trình có bar hoặc trần giật xuống |
| 015 - 1ST wall | tường |
| 016 - 1ST wall finished | lớp hoàn thiện tường |
| 017 - 1ST wall frame | khung tường |
| 018 - 1ST floor finished | lớp hoàn thiện sàn |
| 019 - 1ST floor | sàn thô |

Tầng khác cộng 10: `020 - 2ND`, `021 - 2ND ceiling` … `029 - 2ND floor`; `030 - 3RD` …

## 6. Dải 100–199

| Tag | Chứa gì |
|---|---|
| 100 - ROOF | mái (cả cụm) |
| 101 - Roof finished | lớp hoàn thiện mái |
| 102 - Roof frame | khung mái, thấy khi tắt 101 |
| 103 - Sub beam | dầm phụ |
| 104 - Main beam | dầm chính |
| 150 - FURNITURE | nội thất |
| 151 - Closed | cánh cửa, cánh tủ đóng |
| 152 - Open | cánh cửa, cánh tủ mở |
| 153 - Accessories | nệm, gối – đồ mua, không đóng sản xuất |
| 155 - Curtain | rèm |
| 160 - DOOR WINDOW | cửa đi, cửa sổ (cả cụm) |
| 161 - Door | cửa đi |
| 162 - 2D door | ký hiệu cửa đi mở 2D trên mặt bằng |
| 163 - Window | cửa sổ, vách kính |
| 164 - 2D window | ký hiệu cửa sổ 2D trên mặt bằng |
| 170 - LIGHTING | đèn; loại đèn là tag con 170.x trong folder "170 - LIGHTING" |
| 180 - MEP | cơ điện (cả cụm) |
| 181 · 182 · 183 - Mechanical 1 · 2 · 3 | cơ, điện lạnh: máy lạnh, cục nóng, quạt hút… |
| 184 · 185 · 186 - Electrical 1 · 2 · 3 | điện: ổ cắm, công tắc, tủ điện… |
| 187 · 188 · 189 - Plumbing 1 · 2 · 3 | nước: cấp, thoát, thiết bị vệ sinh… |

181–189 là tên tạm, nằm trong 180 - MEP; đặt lại nội dung từng nhóm theo công trình. Chỉ tạo tag khi công trình cần.

## 7. Dải 200–599

| Tag / dải | Dùng cho |
|---|---|
| 203 - Cote layout | cao độ (cote) trên layout |
| 201 - Axis | trục đề xuất của HOT, mỗi tầng một group "TRUC DE XUAT - <tầng>", chỉ hiện ở scene mặt bằng tầng đó |
| 210 - SPACE | khối phòng: tên + diện tích; dùng chung mã phòng tiếng Anh 2 chữ (LR, KD, BR…) với mã nội thất |
| 300–399 | kết cấu |
| 500–599 | hoàn thiện bề mặt nội thất |

## 8. Dải 900–999 (VIẾT HOA)

| Tag | Chứa gì |
|---|---|
| 900 - GRID | lưới chung |
| 915 - GRID 1500 | lưới 1500 mm |
| 930 - GRID 3000 | lưới 3000 mm |
| 960 - GRID 600 | lưới 600 mm |
| 975 - GRID 750 | lưới 750 mm |
| 990 - HIDE | ẩn tạm |
| 991 - NOTES | dim và ghi chú |
| 992 - FLYCAM | map 2D chụp bằng flycam |
| 993 - BLENDER | địa hình xuất từ Blender |
| 994 - RANH DAT | ranh đất |
| 995 - HUMAN | người |
| 998 - VEHICLES | xe |
| 999 - PLANTS | cây |

## 9. Ghép với 5D+

Khai trong cài đặt 5D+ (sheet Classification), **không đổi tên tag trong model**.

| Tag HOT | Tag 5D+ | Nghĩa |
|---|---|---|
| 010 · 020 · 030 · 040 | 3. LEVEL 1 · 2 · 3 · 4 | tầng: cao độ, cắt mặt bằng từng tầng |
| 009B | 3. BASEMENT 1 | tầng hầm |
| 001 | L. TOPOGRAPHY | địa hình |
| 002 | S. COLUMN | cột kết cấu |
| 003 · 103 · 104 | S. BEAM | dầm kết cấu |
| 009 | A. STAIR | cầu thang |
| 100 · 101 · 102 | A. ROOF | mái |
| 150 · 151–155 | Q. FURNITURE | nội thất, đồ rời |
| 161 · 163 | A. DOOR · A. WINDOW | cửa đi · cửa sổ (160 là cụm, 5D+ không đọc) |
| 015 · 025 … (wall) | A. WALL | tường – khai từng tầng (đề xuất) |
| 019 · 029 … (floor) | S. SLAB | sàn thô – khai từng tầng (đề xuất) |
| 210 | A. SPACE | khối phòng: tên + diện tích |
| 170 · 180–189 | chưa ghép | tra danh sách cơ điện của 5D+ |
| 900 | !grid | lưới trục 5D+ (dấu ! = tag hệ thống) |
| 994 | 2. PROPERTY BOUNDARY | ranh đất |
| 995 · 998 · 999 | 1. HUMAN · VEHICLE · VEGETATION | người · xe · cây |
| 000, 004–008, 0X1–0X9 còn lại, 99x | — | 5D+ không đọc, chỉ dùng để xem |

Chữ đầu tag 5D+ (suy từ tên, chưa có tài liệu xác nhận): A = kiến trúc · S = kết cấu · L = cảnh quan · Q = nội thất, thiết bị · số 1 / 2 / 3 = phụ trợ / khu đất / tầng.

## 10. Khi kiểm tra / dọn tag một model

1. Liệt kê mọi tag kèm số đối tượng; đánh dấu tag không số, tag sai dải, tag rỗng, mặt/cạnh gắn tag trực tiếp.
2. Đề xuất gom: tag thư viện cửa → 160/161/163; tag theo vật liệu → trả mặt về Untagged rồi xoá; tag làm việc → 990–993.
3. **Nội thất phải nằm ở 150** – nếu để Untagged hoặc chung tag tường, mặt bằng cắt sẽ hatch nội thất như tường.
4. Khi xoá tag rỗng: đếm theo đồ **đang đặt trong model** (không tính definition thư viện chưa dùng) và chừa các tag khung ở mục 1.
5. Không tự đổi tên / xoá tag hàng loạt khi chưa được duyệt; không tự lưu file .skp.
