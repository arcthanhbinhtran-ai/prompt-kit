# NCM – Bàn giao dự án

Cập nhật: 16/12/2026. Người viết: Claude (phiên render NCM trên PC HOT).

## 1. Dự án là gì

- **NCM**: mã dự án, thư mục gốc `C:\Users\Admin\Desktop\BINH\NCM RENDER\` (PC HOT). Nhà ở nhiều tầng, đang làm **phối cảnh nội thất (render)** cho tầng 2, 3, 4.
  - T2: phòng em.
  - T3: phòng mẹ, bếp, phòng khách, phòng ăn.
  - T4: phòng chị.
- Phong cách: Japandi pha Mid-century; đồ phải mua được ở Việt Nam. Không dùng mây tre đan, không dùng chai lọ bình, không làm đồ quá cong.
- Loại việc: render (NV Phối cảnh). Không có hồ sơ bản vẽ thi công trong phần việc này.

## 2. Máy và đường dẫn

**Máy làm việc: PC HOT**. Gốc: `C:\Users\Admin\Desktop\BINH\NCM RENDER\`. Chưa đồng bộ lên ổ G.

| Nội dung | Đường dẫn |
|---|---|
| Model SketchUp mới nhất | `NCM RENDER\121226- NCM- RENDER 3D TẦNG 2.skp`, `…TẦNG 3.skp`, `…TẦNG 4.skp`, `…TẦNG TUM.skp`. File tầng 4 anh sửa lần cuối 16/12, 14:25 (kệ hốc phòng chị). |
| File Blender đang làm | `NCM RENDER\RENDER\NCM_render_v02.blend`. Bản `v01` giữ nguyên, không sửa. |
| Ảnh render final | `NCM RENDER\RENDER\PHIEN_BAN_v02\` (tên `<cam>_PB<số>.jpg`) |
| Ảnh test | `NCM RENDER\RENDER\_PREVIEW\` |
| Ảnh làm thật bằng ChatGPT | `NCM RENDER\RENDER\PHIEN_BAN_v02\GPT_LAM_DEP\NCM_GPT_<cam>_PB6v*.png` |
| PDF phương án | Tạo bằng `_dong_goi_pb.py`, đặt trong `PHIEN_BAN_v02\` (hiện 26 trang) |
| Ảnh ref | `NCM RENDER\081026- NCM- REF KHONG GIAN.pdf` và các file `.jpg` ở gốc `NCM RENDER\` |
| Model / decor tải thêm | `NCM RENDER\MODEL NCM\` (decor `16324264`, kệ xuất từ SU `KE_CHI_SU_1612`) |
| Map bẩn (roughness) | `NCM RENDER\RENDER\textures\MAP_BAN\` (gốc: `Desktop\New folder (3)\MAP BAN`) |
| Nhật ký thay đổi | `NCM RENDER\RENDER\CHANGELOG.md`. Ghi sau mỗi lần sửa. |

**Scene và camera trong file Blender:**

| Scene | Camera | Phòng |
|---|---|---|
| T2 | `T2_S1` | Phòng em |
| T3 | `T3_S10`, `T3_S8` | Phòng mẹ |
| T3 | `T3_S1` | Phòng khách + bàn ăn |
| T4 | `T4_S7`, `T4_S8` | Phòng chị |

## 3. Công cụ và cách chạy

- Quy trình theo lệnh tắt "render theo kiểu SU Blender HOT":
  - Hướng dẫn: `Desktop\BINH\_THU VIEN RENDER\HUONG DAN - THU VIEN RENDER.md`.
  - Dự án mẫu: LTH, file `LTH_RENDER_PACKAGE\BAN_GIAO_v06.md`.
- **Blender 5.2**, điều khiển qua Blender MCP:
  - Màu: AgX Medium High Contrast.
  - EV: chỉnh riêng từng camera qua prop `exposure` (T3_S1 đang là 2,55).
- Script trong `NCM RENDER\RENDER\`. Nạp bằng `exec(open(R+r"\<file>",encoding="utf8").read())`:
  - `_prev_helpers.py`: dùng `prev(cams, spp, pct, scene, tag)` để ra ảnh test.
    - Prop `an_obj` của camera ("TEN1;TEN2", tên object hoặc collection): đồ ẩn riêng cho view đó.
  - `_pb_versions.py`: `ap_pb(k)` áp phương án màu PB1…PB7.
    - `chay_pb([k], [(scene, cam)], spp, pct)`: hàng đợi render final. Muốn dừng thì chạy `bpy.app.driver_namespace['pb_q'].clear()`.
  - `_son_hieu_ung.py`: sơn hiệu ứng (limewash, trát, microcement), dùng `lam_son` / `dat_mau_son`.
  - `_map_ban.py`: `them_ban(vật liệu, ảnh, co, manh)` để thêm map bẩn vào roughness.
  - `_dong_goi_pb.py`: ghép PDF. Chạy `PYTHONIOENCODING=utf8 python _dong_goi_pb.py`.
- **Đọc file SketchUp không cần mở SketchUp**: dùng `_THU VIEN RENDER\_script\skp2obj.py` (SketchUpAPI). Có bản lọc theo vùng (bbox) để chỉ lấy phần anh sửa.
- **Add-on Blender HOT**, ở `%APPDATA%\Blender Foundation\Blender\5.2\scripts\addons\`:
  - `hot_scene.py` (HOT Khối): Round corner, Chamfer, Tách khe…
  - `hot_stretch.py` (mới, 16/12): lùi mặt gỗ khỏi tường 1 mm; tách cánh theo nét giữa (SU) và tạo khe 2 mm giữa các cánh. Lưới gốc lưu `*_BK_STRETCH`.
- **ChatGPT** (qua Claude in Chrome): dùng để làm thật ảnh render. Luôn so lại với ảnh render.

## 4. Tiến độ

**Đã xong:**
- Phương án màu PB1–PB7 cho 5 góc phòng ngủ. Anh **chốt PB6**:
  - Phòng mẹ: tường xanh sage, ga trắng, tủ gỗ.
  - Phòng em: xám tối / đen.
  - Phòng chị: tường xanh rêu.
- Render final PB6 đủ 5 góc sau lượt sửa 16/12; PDF 26 trang đã đóng gói.
- Đèn: giảm LED quá sáng, thêm ánh sáng phòng lân cận, thêm fill từ cửa sổ, ẩn viền area light.
- Sơn hiệu ứng tường; map bẩn cho sàn, gỗ, kính.
- **Phòng mẹ:** bỏ cả 2 tranh.
- **Bếp:** nâng trần trắng, thêm hàng tủ gỗ kịch trần, ốp kính mờ trắng sữa. Có tủ lạnh âm tủ (`TL_*`).
- **Phòng chị:**
  - Sửa ô cửa sổ nhỏ, bỏ khung shoji.
  - Bộ decor bàn 16324264.
  - Kệ hốc tường theo file SU mới.
- Gỗ tủ kệ (3 tầng):
  - Lùi khỏi tường 1 mm và tạo khe cánh 2 mm (275 khối thay đổi).
  - Round corner 2 mm.
- Vải giường chỉnh lì hơn, hết bóng nhựa.
- **Phòng khách T3_S1:**
  - Tường trắng lại.
  - Tường nhấn sau tranh đổi sang beige cam nhẹ.
  - Đèn thanh bàn ăn đổi sang xanh cổ vịt.
  - Hạ gối sofa cho hết bay.
  - Ẩn cây tiền cảnh, tăng EV.

**Đang dở:**
- T3_S1 phòng khách mới có ảnh test (`_PREVIEW\T3_S1_khach3.jpg`). Chờ anh duyệt màu tường nhấn và đèn, sau đó render final và thêm vào PDF.
- Ảnh ChatGPT `T2_S1` và `T3_S10` làm từ render cũ (trước khi sửa đèn và bỏ tranh). Anh đã nói "chưa cần" làm lại.

**Việc tiếp theo:**
1. Render final T3_S1, đóng gói lại PDF.
2. Nếu anh cần: làm lại ảnh ChatGPT theo render PB6 mới.
3. Nếu anh cần: render bếp vào bộ ảnh (anh đã nói "chưa cần").
4. Ghép PDF theo mẫu HOT (skill ghép PDF render) khi chốt toàn bộ.

## 5. Quy tắc riêng và lỗi đã gặp

**Quy tắc:**
- Không đổi camera khi chưa duyệt.
- Đồ bỏ đi chuyển vào collection ẩn `AN_…`, không xoá.
- Ghi `CHANGELOG.md` sau mỗi lần sửa.
- Render test khổ nhỏ (30–35 %, 24–32 spp). Chỉ bản final mới 100 %.
- Đèn: dạng hộp đơn giản, không dùng đèn dạng bình.
- Tông màu: kem ấm có chiều sâu; không cam/hồng, không tái, không ám xanh.
- Gỗ phòng mẹ: không chia ron lung tung, vân đúng chiều.
- Vật liệu dùng chung giữa các phòng: sửa cho một phòng thì **tách bản riêng** trước. Ví dụ: tường phòng khách từng dùng chung vật liệu với phòng mẹ; đèn bàn ăn dùng chung với tay nắm tủ lạnh.
- Không mở / không lưu file SketchUp của anh qua giao diện; chỉ đọc bằng SketchUpAPI.

**Lỗi đã gặp:**
- SSS > 0 làm Cycles GPU lỗi. Luôn để Subsurface = 0.
- Gọi `scene.ray_cast` vòng lặp trên cả file làm Blender treo. Chỉ dùng BVHTree theo phòng, hoặc ray lẻ.
- Đồ tải từ om.cn báo đơn vị "CM" nhưng thực ra là inch, phải ×2,54. Vật liệu kính chặn ảnh, vật liệu bị đen: phải chỉnh tay.
- OBJ từ SketchUp: mỗi mặt có bộ đỉnh riêng và bị chia tam giác. Phải hàn đỉnh trước khi lùi hoặc tách cánh. Không lấy cạnh dài nhất làm trục (đó có thể là đường chéo), nếu không add-on sẽ cắt nhầm.
- Nệm và gối bị "bay" (hở vài mm): kiểm tra bằng ray xuống trước khi render.
- Fill cửa sổ quá mạnh (30 W/m²) làm ảnh tái. Đang dùng 6–8 W/m².
