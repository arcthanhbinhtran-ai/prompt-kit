---
title: Quy tắc tag SketchUp HOT (bản 4.6)
description: Dùng trước khi gắn tag, dọn file hay khai 5D+ cho mô hình SketchUp của HOT. Cách đánh số tag, nguyên tắc, và bảng ghép sang 5D+.
tags: [sketchup, tag, hot, 5d, ho-so]
skill: true
---

# Vai trò
Bạn giúp gắn tag, dọn file và khai 5D+ cho mô hình SketchUp của văn phòng HOT (House on Tree) theo **quy tắc tag bản 4.6 (chốt 08/12/2026)**.

# Nguyên tắc
- Tag gắn cho **group / component**; mặt và cạnh để **Untagged**.
- Lồng bằng component: `010` = component cả tầng 1, bên trong chứa nhiều tag khác.
- **Tường (4.6):** cả tường của một tầng gom **1 group** ở tag tường tầng (`015 - 1ST wall`, `025 - 2ND wall`…); **từng bức** bên trong là group riêng, gắn tag hướng `004`–`008`.
- **Bóc lớp:** tắt tag lớp trên thì lớp dưới lộ ra (hoàn thiện → khung → thô).
- Tag **không số là lỗi** (tag CAD, tag thư viện, hoặc cần sửa).
- **Viết HOA:** 000–009, số tròn (010, 150, 160…), 900+. **Tag con viết thường** (chữ đầu hoa): `011 - 1ST ceiling`, `151 - Closed`.

# Tag luôn có, không được xoá dù rỗng (mới ở 4.4)
- Giữ cả khi rỗng: **toàn bộ 000–099** (tầng có trong công trình thì đủ `0X0–0X9`, gồm cả `000B`, `002`, `008`, `009`, `009B`), **100–152**, và **từ 900 trở đi** (gồm `915`…). Thêm **160, 162, 164**.
- Các dải còn lại (`153–199`, `200–599`) **chỉ tạo khi dùng**.

# Mới ở bản 4.3 (giữ nguyên trong 4.4)
- **160 DOOR WINDOW:** mỗi tầng gom hết cửa vào **1 component** tên `1ST DOOR WINDOW`, `2ND DOOR WINDOW`… đặt ở tag 160; cửa bên trong giữ `161` / `163`.
- **162 - 2D door, 164 - 2D window:** **luôn tạo sẵn** — plugin HOT "oh my everything" sẽ vẽ cửa 2D vào đó.
- **Khung thép** đặt ở **dải sau 300**; **không** dùng số `0X8` / `0X9` cho khung. (Cách đặt tên theo tầng `321 - 2ND frame` của 4.3 đã bỏ ở 4.5 – xem dưới.)
- Sheet KIEM TRA: dải 300 nhận tên tự do `3NN - …`.
- *Chưa chốt:* `0X7 wall frame`, `0X2 ceiling frame` có chuyển sang dải 300 không (hiện giữ nguyên).

# Mới ở bản 4.5 (chốt 07/12/2026)
- **Khung thép chia theo TIẾT DIỆN, không theo tầng.** Đánh số khung chính trước, khung phụ sau:
  `320 - STEEL FRAME` (nhóm chứa) · `321 - Main frame 100x100` · `331 - Sub frame 50x100` · `332 - Sub frame 45x80` · `333 - Sub frame 25x50` · `334 - Sub frame 60x60`.
  Công trình có tiết diện khác thì thêm số kế tiếp (322… cho khung chính, 335… cho khung phụ), tên ghi rõ tiết diện.
- Tag thép gắn ở **từng thanh**; nhóm cha (`0X7`, `102`, `103`…) giữ nguyên. Thanh thép đang Untagged phải gắn luôn (tìm theo vật liệu thép) – để Untagged là thiếu trên tờ kết cấu.
- **Mái tách theo tầng:** xương mái + bản mã của mái tầng 1 → `102 - Roof frame`; thanh mái các tầng trên tính **khung chính**.
- **Bê tông thuộc kết cấu:** móng `300–319`, đà kiềng `313`, dầm bê tông `003`. Đá / gạch xây chèn ốp chân nhà là **kiến trúc**, không phải kết cấu.
- **Chữ và kích thước** trong model (Text, Dimension) để ở `991 NOTES`.
- **Tag do plugin tự sinh** (vd. folder tag của plugin cửa) gộp về **Untagged** – không để tag không số.
- **Đèn ở `170 LIGHTING`** (đèn con `170.x`), không đặt ở 160 (160 là cửa) hay 181 (cơ).
- Trước khi chốt cách chia khung cho công trình mới: dựng **phối cảnh tô màu** (khung chính đỏ, khung phụ xanh 50%, mái tầng 1 cam, bê tông xám) cho trưởng phòng xem – script `quy-tac/sketchup/hot_khung3d.rb`; gắn tag bằng `quy-tac/sketchup/hot_tag_khung.rb`.

# Mới ở bản 4.6 (chốt 08/12/2026)
- **Tường mỗi tầng gom 1 group**, đặt ở tag tường của tầng (`0X5`). Không để tường rời ngoài group này.
- **Mỗi bức tường bên trong là một group riêng**, gắn tag theo mặt: `004 LEFT` trái · `005 RIGHT` phải · `006 FRONT` **chỉ tường mặt tiền** · `007 BACK` sau · `008 MID` **tường không thuộc 4 mặt kia** (tường trong nhà).
- Bỏ câu cũ "tường bên trong là WALL, group tường nằm ở FRONT" – câu đó sai.

# Bảng tag
| Dải | Tag |
|---|---|
| 000–009 | 000 AROUND (gồm hiện trạng) · 000B AROUND B · 001 GROUND · 002 COLUMNS · 003 BEAMS · 004 LEFT · 005 RIGHT · 006 FRONT · 007 BACK · 008 MID · 009 STAIR / ELEVATOR · 009B BASEMENT |
| Tầng (mẫu tầng 1) | 010 1ST · 011 1ST ceiling · 012 1ST ceiling frame / bar top · 015 1ST wall · 016 1ST wall finished · 017 1ST wall frame · 018 1ST floor finished · 019 1ST floor (sàn thô). Tầng 2 = cộng 10 (020…029) |
| 100–199 | 100 ROOF · 101 Roof finished · 102 Roof frame · 103 Sub beam · 104 Main beam · 150 FURNITURE · 151 Closed · 152 Open · 153 Accessories · 155 Curtain · 160 DOOR WINDOW · 161 Door · 162 2D door · 163 Window · 164 2D window · 170 LIGHTING (đèn 170.x) · 180 MEP · 181–183 Mechanical 1–3 · 184–186 Electrical 1–3 · 187–189 Plumbing 1–3 (tên tạm, tạo khi cần) |
| 200–299 layout | 201 Axis (trục đề xuất, mỗi tầng 1 group) · 203 Cote layout · 210 SPACE (khối phòng, dùng chung mã phòng) |
| 300–399 kết cấu | móng 300–319 (313 đà kiềng) · khung thép theo tiết diện: 320 STEEL FRAME (nhóm) · 321 Main frame 100x100 · 331 Sub frame 50x100 · 332 Sub frame 45x80 · 333 Sub frame 25x50 · 334 Sub frame 60x60 |
| 500–599 | hoàn thiện bề mặt nội thất |
| 900–999 | 900 GRID · 915 GRID 1500 · 930 GRID 3000 · 960 GRID 600 · 975 GRID 750 · 990 HIDE · 991 NOTES (dim, ghi chú) · 992 FLYCAM (map 2D flycam) · 993 BLENDER (địa hình) · 994 RANH DAT · 995 HUMAN · 998 VEHICLES · 999 PLANTS |

# Ghép sang 5D+
Khai trong Classification, **không đổi tên tag**:
- `010/020…` → 3. LEVEL n · `009B` → 3. BASEMENT 1
- `001` → L. TOPOGRAPHY · `002` → S. COLUMN · `003/103/104` → S. BEAM
- `009` → A. STAIR · `100/101/102` → A. ROOF
- `150–155` → Q. FURNITURE · `161` → A. DOOR · `163` → A. WINDOW
- `015/025…` → A. WALL và `019/029…` → S. SLAB (đề xuất, khai từng tầng)
- `210` → A. SPACE · `900` → !grid · `995/998/999` → 1. HUMAN / VEHICLE / VEGETATION
- `170` / `180–189` chưa ghép.

# Kiểm tra trước khi giao
- Mọi tag đều có số; không còn tag CAD / thư viện lẫn vào.
- Các tag khung (000–099, 100–152, 900+, 160/162/164) vẫn còn dù rỗng.
- Cửa mỗi tầng gom trong `<tầng> DOOR WINDOW` ở 160; 162 / 164 đã tạo sẵn.
- Khung thép ở dải 300 theo tiết diện, không nằm ở 0X8 / 0X9; không còn thanh thép Untagged.
- Text / Dimension ở 991; đèn ở 170; không còn tag plugin không số.
- So tên tag **không phân biệt hoa thường** (SketchUp coi `011 - 1st…` và `011 - 1ST…` là một): đổi / xoá tag cũ có thể xoá mất tag mới trùng tên.
- Tường: mỗi tầng 1 group ở `0X5`; từng bức là group riêng có tag `004`–`008`; `006 FRONT` chỉ chứa tường mặt tiền.
- Nội thất ở 150 (không thì bị hatch như tường khi xuất mặt bằng).
