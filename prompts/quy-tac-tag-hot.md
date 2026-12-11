---
title: Quy tắc tag SketchUp HOT (bản 4.7)
description: Dùng trước khi gắn tag, dọn file hay khai 5D+ cho mô hình SketchUp của HOT. Cách đánh số tag, nguyên tắc, và bảng ghép sang 5D+.
tags: [sketchup, tag, hot, 5d, ho-so]
skill: true
---

# Vai trò
Bạn giúp gắn tag, dọn file và khai 5D+ cho mô hình SketchUp của văn phòng HOT (House on Tree) theo **quy tắc tag bản 4.7 (chốt 11/12/2026)**.

# Nguyên tắc
- Tag gắn cho **group / component**; mặt và cạnh để **Untagged**.
- Lồng bằng component: `010` = component cả tầng 1, bên trong chứa nhiều tag khác.
- **Cấu trúc tầng (4.7):** component tầng `0X0` chia 3 phần (4 nếu phức tạp): kết cấu `300 - STRUCTURE` (tag chung cả file) · tường + cửa `0X5` (group hướng `004`–`008` chứa cả tường lẫn cửa) · hoàn thiện + nội thất `0X4`. Xem mục "Mới ở bản 4.7".
- **Bóc lớp:** tắt tag lớp trên thì lớp dưới lộ ra (hoàn thiện → khung → thô).
- Tag **không số là lỗi** (tag CAD, tag thư viện, hoặc cần sửa).
- **Viết HOA:** 000–009, số tròn (010, 150, 160…), 900+. **Tag con viết thường** (chữ đầu hoa): `011 - 1ST ceiling`, `151 - Closed`.

# Tag luôn có, không được xoá dù rỗng (mới ở 4.4)
- Giữ cả khi rỗng: **toàn bộ 000–099** (tầng có trong công trình thì đủ `0X0–0X9`, gồm cả `000B`, `002`, `008`, `009`, `009B`), **100–152**, và **từ 900 trở đi** (gồm `915`…). Thêm **160, 162, 164, 154, 156, 300**.
- Các dải còn lại (`153–199`, `200–599`) **chỉ tạo khi dùng**.

# Mới ở bản 4.3 (giữ nguyên trong 4.4)
- ~~**160 DOOR WINDOW:** mỗi tầng gom hết cửa vào 1 component `1ST DOOR WINDOW`… ở tag 160~~ – **bỏ ở 4.7**: cửa nằm trong group hướng cùng tường. Tag 160 vẫn giữ (luôn có).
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

# Mới ở bản 4.6 (chốt 08/12/2026) – phần tag hướng đã thay ở 4.7
- **Tường mỗi tầng gom 1 group**, đặt ở tag tường của tầng (`0X5`). Không để tường rời ngoài group này.
- **Mỗi bức tường bên trong là một group riêng**, gắn tag theo mặt: `004 LEFT` trái · `005 RIGHT` phải · `006 FRONT` **chỉ tường mặt tiền** · `007 BACK` sau · `008 MID` **tường không thuộc 4 mặt kia** (tường trong nhà).
- Bỏ câu cũ "tường bên trong là WALL, group tường nằm ở FRONT" – câu đó sai.

# Mới ở bản 4.7 (chốt 11/12/2026)
Component tầng `0X0` (`010 - 1ST`) chia **3 phần**, công trình phức tạp **4 phần**:
1. **Kết cấu** – mỗi tầng 1 component, gắn tag **chung cả file** `300 - STRUCTURE` (kết cấu không có tag riêng theo tầng): cột `002 - COLUMNS`, dầm `003 - BEAMS`, thang bê tông `009 - STAIR / ELEVATOR` (tag chung); riêng sàn bê tông giữ theo tầng `019 - 1ST floor`, `029 - 2ND floor`… Khung thép vẫn gắn từng thanh theo tiết diện (dải 300).
2. **Tường xây + cửa** – component tổng ở `0X5` (`015 - 1ST wall`). **Mỗi hướng 1 group / component chứa cả tường lẫn cửa** của mặt đó, gắn tag hướng: `006 FRONT` (chỉ mặt tiền) · `007 BACK` · `004 LEFT` · `005 RIGHT` · `008 MID` (tường không thuộc 4 mặt ngoài). Bên trong: tường `0X5`, cửa đi `161`, cửa sổ / vách kính `163`. Tắt `006` thì mất cả tường lẫn cửa mặt tiền.
3. **Hoàn thiện + nội thất** – component ở `0X4` (`014 - 1ST finished`): sàn hoàn thiện 1 component ở `0X8` (phase ý tưởng chưa dựng, tô màu mặt sàn bê tông) · nội thất từng món ở `150`–`155` (group lại hay không tuỳ).
4. **Phần thêm** (công trình phức tạp) – vd trần `0X1` / `0X2`, hoàn thiện tường `0X6`, khung tường `0X7`.

Ngoài khối tầng: cây gom 1 group ở `999` · trục `201` (mỗi tầng 1 group) · ranh đất `994` · ghi chú, kích thước `991` · cửa 2D `162` / `164` · **mới:** `154 - 2D furniture` (giường, tủ 2D) · `156 - 2D sanitary` (thiết bị WC 2D).

Thay luật cũ: cửa **không** gom theo tầng vào 160 nữa (4.3); tag hướng gắn cho **group tường + cửa** của mỗi mặt, không gắn từng bức tường (4.6).
Trình tự dọn model (tờ in `HOT - QUY TRINH DON MODEL SU - A3`): dọn file → gom tầng → kết cấu → hoàn thiện sàn → tường + cửa → nội thất → cây → trục → ranh đất → kiểm cửa 2D → 2D giường / WC.

# Bảng tag
| Dải | Tag |
|---|---|
| 000–009 | 000 AROUND (gồm hiện trạng) · 000B AROUND B · 001 GROUND · 002 COLUMNS · 003 BEAMS · 004 LEFT · 005 RIGHT · 006 FRONT · 007 BACK · 008 MID · 009 STAIR / ELEVATOR · 009B BASEMENT |
| Tầng (mẫu tầng 1) | 010 1ST · 011 1ST ceiling · 012 1ST ceiling frame / bar top · 014 1ST finished · 015 1ST wall · 016 1ST wall finished · 017 1ST wall frame · 018 1ST floor finished · 019 1ST floor (sàn thô). Tầng 2 = cộng 10 (020…029) |
| 100–199 | 100 ROOF · 101 Roof finished · 102 Roof frame · 103 Sub beam · 104 Main beam · 150 FURNITURE · 151 Closed · 152 Open · 153 Accessories · 154 2D furniture · 155 Curtain · 156 2D sanitary · 160 DOOR WINDOW · 161 Door · 162 2D door · 163 Window · 164 2D window · 170 LIGHTING (đèn 170.x) · 180 MEP · 181–183 Mechanical 1–3 · 184–186 Electrical 1–3 · 187–189 Plumbing 1–3 (tên tạm, tạo khi cần) |
| 200–299 layout | 201 Axis (trục đề xuất, mỗi tầng 1 group) · 203 Cote layout · 210 SPACE (khối phòng, dùng chung mã phòng) |
| 300–399 kết cấu | **300 STRUCTURE** (component kết cấu mỗi tầng, tag chung) · móng 301–319 (313 đà kiềng) · khung thép theo tiết diện: 320 STEEL FRAME (nhóm) · 321 Main frame 100x100 · 331 Sub frame 50x100 · 332 Sub frame 45x80 · 333 Sub frame 25x50 · 334 Sub frame 60x60 |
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
- Các tag khung (000–099, 100–152, 900+, 160/162/164, 154/156) vẫn còn dù rỗng.
- Mỗi tầng: component `0X0` chỉ có 3–4 phần (`300 - STRUCTURE` kết cấu · `0X5` tường + cửa · `0X4` hoàn thiện + nội thất); 162 / 164 đã tạo sẵn.
- Khung thép ở dải 300 theo tiết diện, không nằm ở 0X8 / 0X9; không còn thanh thép Untagged.
- Text / Dimension ở 991; đèn ở 170; không còn tag plugin không số.
- So tên tag **không phân biệt hoa thường** (SketchUp coi `011 - 1st…` và `011 - 1ST…` là một): đổi / xoá tag cũ có thể xoá mất tag mới trùng tên.
- Tường + cửa: mỗi hướng 1 group ở `004`–`008` chứa cả tường (`0X5`) và cửa (`161` / `163`); `006 FRONT` chỉ là mặt tiền; tắt từng tag hướng thì mặt đó mất cả tường lẫn cửa.
- Nội thất ở 150 (không thì bị hatch như tường khi xuất mặt bằng).
