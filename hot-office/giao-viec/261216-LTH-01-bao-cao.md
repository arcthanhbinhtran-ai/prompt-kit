# Báo cáo kiểm tra tag – 261216-LTH-01

- Model: `101226 - LTH 21.0.skp`, đường dẫn đang mở: `E:\00.WORK\02. HOT\LTH\101226 - LTH 21.0.skp` (**khác đường dẫn trong phiếu** `G:\My Drive\00.WORK\LTH HỒ SƠ\…` – cùng tên file; cần xác nhận đây là bản đúng).
- Quy tắc dùng: `quy-tac/HOT - QUY TAC TAG SKETCHUP.xlsx`, **bản 4.7 – 11/12/2026**, các sheet TAG (danh sách chuẩn, cột "Giữ khi rỗng"), HUONG DAN, DAI SO, FOLDER, 5D+.
- Chỉ đọc: model không bị sửa, không lưu (`modified? = false` trước và sau khi đọc).
- Cách đếm: "số đối tượng" = số entity dùng tag trong model.entities + mỗi definition đếm một lần; "(n inst)" = tổng số instance group/component mang tag đó ở mọi cấp. Mặt/cạnh đếm theo definition (chưa nhân số lần đặt).

## 1. Tóm tắt

1. 121 tag (không kể Untagged/Layer0) trong 6 thư mục: REF, 170 - LIGHTING, 160 - DOOR WINDOW, NamO Door, 5D+, ZZ - TAG THUA.
2. Lỗi tên: 4 tag không số (`Tag`, `Tag1`, `HIDE`, + `990.1` không có trong quy tắc) · 2 sai số/sai tên (`300 - FOUNDATION`, `041 - WATER IN`) · 18 lỗi nhẹ hoa thường / ngoài bảng (5 tag móng 301–313, 13 tag đèn 170.x).
3. Tag khung thiếu: 7 (`014`, `024`, `034`, `044` finished · `154 - 2D furniture` · `156 - 2D sanitary` · `300 - STRUCTURE`); tag rỗng ngoài danh sách giữ: 2 (`Tag1`, `990.1 - extra bedroom later`).
4. Hình học: 958 mặt/cạnh nằm trực tiếp trên tag (848 nếu bỏ 110 mặt mẫu vật liệu REF), nặng nhất `000 - AROUND` 417 và `185 - Socket / Standby power` 244; 19/95 group/component ở cấp ngoài cùng để Untagged, trong đó có khung thép, sàn, khung mái, MEP của cabin.
5. Mức độ: **chưa sạch**. Phần lớn tên tag theo chuẩn, nhưng cấu trúc theo bản 4.7 chưa có (thiếu 300 - STRUCTURE và 0X4). Còn nhiều group/component cấp ngoài cùng chưa gắn tag, nên chưa nên ra hồ sơ Phase 3 khi chưa dọn.

## 2. Bảng tag

| Số | Tên | Thư mục | Số đối tượng | Đánh giá |
|---|---|---|---|---|
| 000 | 000 - AROUND | — | 443 (26 inst) | Đúng; 417 mặt/cạnh nằm trên tag |
| 000B | 000B - AROUND B | — | 0 | Đúng · rỗng |
| 001 | 001 - GROUND | — | 4 | Đúng · đang tắt |
| 002 | 002 - COLUMNS | — | 0 | Đúng · rỗng |
| 003 | 003 - BEAMS | — | 1 | Đúng |
| 004 | 004 - LEFT | — | 5 | Đúng |
| 005 | 005 - RIGHT | — | 10 | Đúng |
| 006 | 006 - FRONT | — | 6 | Đúng |
| 007 | 007 - BACK | — | 9 | Đúng |
| 008 | 008 - MID | — | 0 | Đúng · rỗng |
| 009 | 009 - STAIR / ELEVATOR | — | 0 | Đúng · rỗng |
| 009B | 009B - BASEMENT | — | 0 | Đúng · rỗng |
| 010 | 010 - 1ST | — | 2 | Đúng |
| 011 | 011 - 1ST ceiling | — | 10 | Đúng |
| 012 | 012 - 1ST ceiling frame / bar top | — | 0 | Đúng (biến thể "/ bar top" ghi trong quy tắc) · rỗng |
| 015 | 015 - 1ST wall | — | 4 | Đúng |
| 016 | 016 - 1ST wall finished | — | 0 | Đúng · rỗng |
| 017 | 017 - 1ST wall frame | — | 2 | Đúng |
| 018 | 018 - 1ST floor finished | — | 4 | Đúng |
| 019 | 019 - 1ST floor | — | 0 | Đúng · rỗng |
| 020 | 020 - 2ND | — | 76 (22 inst) | Đúng; 54 mặt/cạnh nằm trên tag |
| 021 | 021 - 2ND ceiling | — | 2 | Đúng |
| 022 | 022 - 2ND ceiling frame / bar top | — | 0 | Đúng (biến thể "/ bar top" ghi trong quy tắc) · rỗng |
| 025 | 025 - 2ND wall | — | 0 | Đúng · rỗng |
| 026 | 026 - 2ND wall finished | — | 0 | Đúng · rỗng |
| 027 | 027 - 2ND wall frame | — | 0 | Đúng · rỗng |
| 028 | 028 - 2ND floor finished | — | 2 | Đúng |
| 029 | 029 - 2ND floor | — | 2 | Đúng |
| 030 | 030 - 3RD | — | 1 | Đúng |
| 031 | 031 - 3RD ceiling | — | 0 | Đúng · rỗng |
| 032 | 032 - 3RD ceiling frame / bar top | — | 0 | Đúng (biến thể "/ bar top" ghi trong quy tắc) · rỗng |
| 035 | 035 - 3RD wall | — | 0 | Đúng · rỗng |
| 036 | 036 - 3RD wall finished | — | 0 | Đúng · rỗng |
| 037 | 037 - 3RD wall frame | — | 0 | Đúng · rỗng |
| 038 | 038 - 3RD floor finished | — | 0 | Đúng · rỗng |
| 039 | 039 - 3RD floor | — | 0 | Đúng · rỗng |
| 040 | 040 - 4TH | — | 1 | Đúng |
| 041 | 041 - 4TH ceiling | — | 0 | Đúng · rỗng |
| 041 | 041 - WATER IN | — | 10 | Lỗi: sai số – 041 là `041 - 4TH ceiling` (đã có); nước thuộc 187–189 |
| 042 | 042 - 4TH ceiling frame / bar top | — | 0 | Đúng (biến thể "/ bar top" ghi trong quy tắc) · rỗng |
| 045 | 045 - 4TH wall | — | 0 | Đúng · rỗng |
| 046 | 046 - 4TH wall finished | — | 0 | Đúng · rỗng |
| 047 | 047 - 4TH wall frame | — | 0 | Đúng · rỗng |
| 048 | 048 - 4TH floor finished | — | 0 | Đúng · rỗng |
| 049 | 049 - 4TH floor | — | 0 | Đúng · rỗng |
| 100 | 100 - ROOF | — | 5 | Đúng · đang tắt |
| 101 | 101 - Roof finished | — | 2 | Đúng |
| 102 | 102 - Roof frame | — | 81 | Đúng · đang tắt |
| 103 | 103 - Sub beam | — | 21 | Đúng · đang tắt |
| 104 | 104 - Main beam | — | 0 | Đúng · rỗng · đang tắt |
| 150 | 150 - FURNITURE | — | 143 | Đúng |
| 151 | 151 - Closed | — | 118 (83 inst) | Đúng; 35 mặt/cạnh nằm trên tag |
| 152 | 152 - Open | — | 85 (83 inst) | Đúng; 2 mặt/cạnh nằm trên tag · đang tắt |
| 153 | 153 - Accessories | — | 2 | Đúng |
| 160 | 160 - DOOR WINDOW | 160 - DOOR WINDOW | 9 | Đúng |
| 161 | 161 - Door | 160 - DOOR WINDOW | 34 | Đúng |
| 162 | 162 - 2D door | 160 - DOOR WINDOW | 11 | Đúng |
| 163 | 163 - Window | 160 - DOOR WINDOW | 40 | Đúng |
| 164 | 164 - 2D window | 160 - DOOR WINDOW | 9 | Đúng |
| 170 | 170 - LIGHTING | — | 23 | Đúng |
| 170.1 | 170.1 - downlight 3w | 170 - LIGHTING | 101 | Lỗi nhẹ: chữ đầu thường (tag con) – hỏi có áp cho 170.x không |
| 170.2 | 170.2 - downlight 1w | 170 - LIGHTING | 7 | Lỗi nhẹ: chữ đầu thường (tag con) – hỏi có áp cho 170.x không |
| 170.3 | 170.3 - pendant 1 | 170 - LIGHTING | 4 | Lỗi nhẹ: chữ đầu thường (tag con) – hỏi có áp cho 170.x không |
| 170.4 | 170.4 - pendant 2 | 170 - LIGHTING | 6 | Lỗi nhẹ: chữ đầu thường (tag con) – hỏi có áp cho 170.x không |
| 170.5 | 170.5 - ceilingfanlight | 170 - LIGHTING | 2 | Lỗi nhẹ: chữ đầu thường (tag con) – hỏi có áp cho 170.x không |
| 170.6 | 170.6 - led furniture | 170 - LIGHTING | 42 (2 inst) | Lỗi nhẹ: chữ đầu thường; 40 mặt/cạnh nằm trên tag |
| 170.7 | 170.7 - gimbaldownlight 3w | 170 - LIGHTING | 35 | Lỗi nhẹ: chữ đầu thường (tag con) – hỏi có áp cho 170.x không |
| 170.8 | 170.8 - readinglight | 170 - LIGHTING | 2 | Lỗi nhẹ: chữ đầu thường (tag con) – hỏi có áp cho 170.x không |
| 170.9 | 170.9 - downlight 6w | 170 - LIGHTING | 3 | Lỗi nhẹ: chữ đầu thường (tag con) – hỏi có áp cho 170.x không |
| 170.10 | 170.10 - solar light | 170 - LIGHTING | 11 | Lỗi nhẹ: chữ đầu thường (tag con) – hỏi có áp cho 170.x không |
| 170.11 | 170.11 - walllight | 170 - LIGHTING | 4 | Lỗi nhẹ: chữ đầu thường (tag con) – hỏi có áp cho 170.x không |
| 170.12 | 170.12 - gimbaldownlight 1w | 170 - LIGHTING | 22 | Lỗi nhẹ: chữ đầu thường (tag con) – hỏi có áp cho 170.x không |
| 170.13 | 170.13 - ledmirror light | 170 - LIGHTING | 5 | Lỗi nhẹ: chữ đầu thường (tag con) – hỏi có áp cho 170.x không |
| 180 | 180 - MEP | — | 4 | Đúng |
| 181 | 181 - Mechanical 1 | — | 10 | Đúng |
| 184 | 184 - Switch | — | 34 | Đúng (181–189 tên tạm, đặt lại theo công trình) |
| 185 | 185 - Socket / Standby power | — | 262 (18 inst) | Đúng (tên theo công trình); 244 mặt/cạnh nằm trên tag |
| 186 | 186 - CB | — | 2 | Đúng (tên theo công trình) |
| 187 | 187 - Plumbing 1 | — | 5 | Đúng |
| 188 | 188 - Plumbing 2 | — | 1 | Đúng |
| 203 | 203 - Cote layout | — | 2 | Đúng |
| 300 | 300 - FOUNDATION | — | 1 | Lỗi: sai tên – bản 4.7 là `300 - STRUCTURE` |
| 301 | 301 - móng option 1 | — | 4 | Lỗi nhẹ: chữ đầu thường → `301 - Móng option 1` |
| 310 | 310 - MÓNG | — | 1 | Lỗi nhẹ: không có tên trong bảng (dải móng 301–319 cho phép); trùng nghĩa 300/301 |
| 311 | 311 - móng đơn | — | 37 | Lỗi nhẹ: chữ đầu thường → `311 - Móng đơn` |
| 312 | 312 - móng kim cương | — | 19 | Lỗi nhẹ: chữ đầu thường → `312 - Móng kim cương` |
| 313 | 313 - đà kiềng | — | 1 | Lỗi nhẹ: chữ đầu thường → `313 - Đà kiềng` |
| 320 | 320 - STEEL FRAME | — | 45 | Đúng |
| 321 | 321 - Main frame 100x100 | — | 90 | Đúng |
| 331 | 331 - Sub frame 50x100 | — | 234 | Đúng |
| 332 | 332 - Sub frame 45x80 | — | 4 | Đúng |
| 333 | 333 - Sub frame 25x50 | — | 3 | Đúng |
| 334 | 334 - Sub frame 60x60 | — | 1 | Đúng |
| 900 | 900 - GRID | — | 1 | Đúng · đang tắt |
| 915 | 915 - GRID 1500 | — | 0 | Đúng · rỗng |
| 930 | 930 - GRID 3000 | — | 544 | Đúng · đang tắt |
| 960 | 960 - GRID 600 | — | 1961 | Đúng · đang tắt |
| 975 | 975 - GRID 750 | — | 420 | Đúng · đang tắt |
| 990 | 990 - HIDE | — | 34 (14 inst) | Đúng; 20 mặt/cạnh nằm trên tag · đang tắt |
| 990.1 | 990.1 - extra bedroom later | ZZ - TAG THUA | 0 | Lỗi: không có trong quy tắc, rỗng, thư mục ZZ không được duyệt |
| 991 | 991 - NOTES | — | 75 (4 inst) | Đúng · đang tắt |
| 992 | 992 - FLYCAM | — | 2 | Đúng |
| 993 | 993 - BLENDER | — | 1 | Đúng · đang tắt |
| 994 | 994 - RANH DAT | — | 2 | Đúng |
| 995 | 995 - HUMAN | — | 72 (71 inst) | Đúng; 1 cạnh ở cấp ngoài cùng nằm trên tag |
| 998 | 998 - VEHICLES | — | 2 | Đúng |
| 999 | 999 - PLANTS | — | 342 | Đúng |
| — | 1. da mai | REF | 1 | Đúng (REF); 1 mặt/cạnh mẫu vật liệu |
| — | 1. da roi | REF | 0 | Đúng (REF, giữ dù rỗng) |
| — | 1. gach 300X300 | REF | 18 | Đúng (REF); 18 mặt/cạnh mẫu vật liệu |
| — | 1. go ngang | REF | 71 | Đúng (REF); 71 mặt/cạnh mẫu vật liệu |
| — | 1. go van | REF | 18 | Đúng (REF); 18 mặt/cạnh mẫu vật liệu |
| — | 1. san da | REF | 2 | Đúng (REF); 2 mặt/cạnh mẫu vật liệu |
| — | A. FIN - WALL.INSIDE | 5D+ | 2 | Chấp nhận (thư mục 5D+); không có trong bảng ghép 5D+ – hỏi |
| — | A. FIN - WALL.OUTSIDE | 5D+ | 2 | Chấp nhận (thư mục 5D+); không có trong bảng ghép 5D+ – hỏi |
| — | Cửa - Khung | NamO Door | 4 | Đúng (tag thư viện NamO) |
| — | Cửa - Kính | NamO Door | 1 | Đúng (tag thư viện NamO) |
| — | Cửa - Phụ kiện | NamO Door | 2 | Đúng (tag thư viện NamO) |
| — | HIDE | — | 1 | Lỗi: không số – trùng nghĩa `990 - HIDE` |
| — | Tag | ZZ - TAG THUA | 35 | Lỗi: không số, tag thừa; 35 mặt/cạnh nằm trên tag |
| — | Tag1 | ZZ - TAG THUA | 0 | Lỗi: không số, tag thừa, rỗng |

Ghi chú: Untagged (`Layer0`) có 789.433 entity (784.408 mặt/cạnh, đúng quy tắc) và 5.012 instance lồng bên trong. Không kiểm từng instance lồng (ngoài phạm vi, model nặng); xem mục 3.7 cho cấp ngoài cùng.

## 3. Lỗi theo nhóm

### 3.1 Tag không số (4)
- `Tag` (thư mục ZZ - TAG THUA): 35 mặt/cạnh.
- `Tag1` (ZZ - TAG THUA): rỗng.
- `HIDE` (gốc): 1 đối tượng. Trùng nghĩa với `990 - HIDE`.
- Tag không số nhưng được phép: 6 tag `1. …` trong REF, 3 tag `Cửa - …` trong NamO Door, 2 tag `A. FIN - …` trong 5D+.

### 3.2 Không có trong quy tắc
- `990.1 - extra bedroom later` (ZZ - TAG THUA, rỗng): quy tắc không có tag con 990.x.
- `310 - MÓNG`: dải 301–319 cho móng được phép nhưng bảng không có tên 310, và trùng nghĩa với `300 - FOUNDATION` / `301`.
- `301`, `311`, `312`: thuộc dải móng, không có tên trong bảng (chấp nhận số, xem 3.3 về hoa thường).
- `A. FIN - WALL.INSIDE`, `A. FIN - WALL.OUTSIDE`: nằm trong thư mục 5D+ nhưng không có trong sheet 5D+.
- Thư mục `ZZ - TAG THUA` và `160 - DOOR WINDOW` không có trong sheet FOLDER. Thư mục `NamO Door` khác tên `NamO` trong quy tắc.

### 3.3 Sai số / sai tên / sai hoa thường (tên đúng đề xuất)
| Tag hiện tại | Lỗi | Đề xuất |
|---|---|---|
| `300 - FOUNDATION` | sai tên (4.7) | `300 - STRUCTURE`. Móng đã có 301–319 |
| `041 - WATER IN` | sai số, dùng trùng số với `041 - 4TH ceiling` | `189 - Water in`, hoặc gom vào `187 - Plumbing 1` / `188 - Plumbing 2` (hỏi sếp) |
| `HIDE` | không số | gộp vào `990 - HIDE` |
| `301 - móng option 1` | chữ đầu thường | `301 - Móng option 1` |
| `311 - móng đơn` | chữ đầu thường | `311 - Móng đơn` |
| `312 - móng kim cương` | chữ đầu thường | `312 - Móng kim cương` |
| `313 - đà kiềng` | chữ đầu thường | `313 - Đà kiềng` |
| `170.1` … `170.13` (13 tag) | chữ đầu thường (nếu áp luật tag con) | ví dụ `170.1 - Downlight 3w` (hỏi sếp) |

Các tên khác với bảng nhưng đúng:
- `012/022/032/042 - … ceiling frame / bar top`: quy tắc có ghi biến thể này.
- `184 - Switch`, `185 - Socket / Standby power`, `186 - CB`: dải 181–189 là tên tạm, đặt lại theo công trình.

Không có tag nào chỉ sai hoa thường so với tên chuẩn (đã so bằng casefold).

### 3.4 Tag khung bị thiếu (7). Tính theo cột "Giữ khi rỗng" = Có, công trình có 4 tầng (010–040 đều có đối tượng)
- `014 - 1ST finished`, `024 - 2ND finished`, `034 - 3RD finished`, `044 - 4TH finished` (mới ở 4.7)
- `154 - 2D furniture`, `156 - 2D sanitary` (mới ở 4.7)
- `300 - STRUCTURE`: hiện mang tên `300 - FOUNDATION`, nên chỉ cần đổi tên.

### 3.5 Tag rỗng ngoài danh sách được giữ (2)
- `Tag1`, `990.1 - extra bedroom later`.
- `1. da roi` (REF) cũng rỗng, nhưng quy tắc nói REF không xoá.
- Các tag rỗng khác (000B, 002, 008, 009, 009B, 0X2, 0X5–0X9, 104, 915…) nằm trong danh sách giữ, nên đúng.

### 3.6 Mặt/cạnh gắn tag khác Untagged (958; đếm theo definition)
| Tag | Mặt/cạnh |
|---|---|
| 000 - AROUND | 417 |
| 185 - Socket / Standby power | 244 |
| 1. … (REF, 5 tag) | 110 (có thể là mẫu vật liệu cố ý; hỏi) |
| 020 - 2ND | 54 |
| 170.6 - led furniture | 40 |
| 151 - Closed | 35 |
| Tag | 35 |
| 990 - HIDE | 20 |
| 152 - Open | 2 |
| 995 - HUMAN | 1 (cạnh ở cấp ngoài cùng) |

### 3.7 Group/component cấp ngoài cùng để Untagged (19/95)
- Phần cabin: `CABIN TACH - khung thep tang 1` (Component#336), `CABIN TACH - san tang 1` (Component#440), `CABIN TACH - khung mai` (Group#2313), `CABIN - MEP` (Group#355), `Component#445 - BAN TACH TANG`.
- `ĐỊNH VỊ TRỤC` ×3.
- Khác: `Sumele`, Component#414, Component#150, Group#134, #538, #65, #53, #582, #584, #581, #579.
- Cũng ở cấp ngoài cùng: 1 SectionPlane để Untagged (bình thường) và 1 Image trên 992 (đúng).

### Ghi nhận khác (không phải lỗi tên)
- Tag đang tắt: 001, 100, 102, 103, 104, 152, 900, 930, 960, 975, 990, 991, 993.
- Tag `100 - ROOF` đang tắt nhưng `101 - Roof finished` đang bật.

## 4. Đề xuất sửa (chưa làm), theo ưu tiên
1. **Gắn tag cho 19 group/component cấp ngoài cùng.** Trước hết là khung thép, sàn, khung mái, MEP và BAN TACH TANG của cabin (nằm trong `300 - STRUCTURE`, `0X0`, `100`, `180` theo 4.7). Trục `ĐỊNH VỊ TRỤC` đưa về `201 - Axis` hoặc `900 - GRID` (hỏi). Kiểm thêm thép lồng bên trong có tag 32x/33x chưa (bài học 07/12).
2. Đổi tên `300 - FOUNDATION` thành `300 - STRUCTURE`, đổi tên thay vì xoá và tạo lại.
3. Tạo đủ tag khung còn thiếu: `014`, `024`, `034`, `044`, `154`, `156`.
4. Đổi `041 - WATER IN` sang dải 18x (giải phóng số 041). Gộp `HIDE` vào `990 - HIDE`.
5. Đưa 848 mặt/cạnh trên tag về Untagged: bọc vào group mang tag, hoặc đổi tag mặt/cạnh về Untagged. Làm trước ở `000 - AROUND` và `185`.
6. Dọn `Tag`, `Tag1`, `990.1` và thư mục `ZZ - TAG THUA`. `Tag` có 35 mặt/cạnh, cần chuyển sang tag đúng trước khi xoá.
7. Sửa chữ đầu hoa cho tag móng 301–313. Xử lý `310 - MÓNG` (gộp hay giữ). Sửa 170.x nếu sếp chốt.
8. Đổi tên thư mục `NamO Door` thành `NamO` nếu sếp muốn khớp quy tắc.

Mọi sửa làm bằng script Ruby lưu lại, Save As `LTH 21.1`, bản 21.0 để vào `_cu`.

## 5. Câu hỏi cho sếp
1. File đang mở ở `E:\00.WORK\02. HOT\LTH\`, còn phiếu ghi `G:\My Drive\00.WORK\LTH HỒ SƠ\`. Bản nào là bản chuẩn? (A) bản E: là bản làm việc, đúng; (B) cần mở lại bản G: rồi kiểm lại.
2. Tag "nước vào" (`041 - WATER IN`) đặt ở đâu? (A) đặt tên công trình cho một tag trong dải 187–189, ví dụ `189 - Water in`; (B) gộp vào `187 - Plumbing 1`.
3. Luật "tag con chữ đầu hoa" có áp cho đèn 170.x và tag móng tiếng Việt không? Tên tag có được dùng dấu tiếng Việt (MÓNG, đà kiềng) không? (A) có, sửa hết; (B) 170.x và tag móng giữ như hiện tại.
4. `310 - MÓNG` và `300 - FOUNDATION` nên xử lý thế nào? (A) 300 đổi thành STRUCTURE, 310 làm tag cha móng (bổ sung vào bảng); (B) bỏ 310, móng chỉ dùng 301–319.
5. Mặt mẫu vật liệu trên tag REF (110 mặt/cạnh) có được phép giữ không? (A) có, REF là ngoại lệ; (B) bọc vào group.
6. Tag 5D+ `A. FIN - WALL.INSIDE/OUTSIDE` không có trong sheet 5D+. (A) bổ sung vào bảng; (B) bỏ.
7. Thư mục `160 - DOOR WINDOW` (chứa 160–164) có duyệt vào sheet FOLDER không?
