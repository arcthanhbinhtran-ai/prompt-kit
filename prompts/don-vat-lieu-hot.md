---
title: Dọn vật liệu SketchUp HOT (bản 1)
description: Quy tắc dọn vật liệu SketchUp của văn phòng HOT: giữ vật liệu tiếng Việt, gộp trùng màu, vật liệu chuẩn (SECTION CUT WALL, NHÔM, KÍNH, cây), sửa lỗi mặt. Đọc TRƯỚC khi dọn hoặc gán vật liệu cho model SketchUp của HOT.
tags: [sketchup, vat-lieu, material, hot, quy-chuan]
skill: true
---

# Dọn vật liệu SketchUp HOT – bản 1 (04/12/2026)

Rút ra từ lần dọn file `NỘI THẤT TẦNG 1.skp` (271 → 116 vật liệu). Làm SAU khi đã dọn tag theo `quy-tac-tag-hot`.

## 1. Nguyên tắc

- **Vật liệu tên tiếng Việt luôn giữ**: không xoá, không đổi tên, không gộp vào vật liệu tên tiếng Anh — kể cả khi không dùng. Nhận diện cả chữ HOA có dấu (`MÀI`, `ĐỤC`) và tên tiếng Việt không dấu (`GACH BEP`, `betong`).
- Khi gộp, **vật liệu tiếng Việt luôn là đích**; nhóm không có tên tiếng Việt thì lấy vật liệu dùng nhiều nhất làm đích.
- Mỗi lần dọn là **một thao tác** (start/commit operation) để Ctrl+Z một lần là hoàn tác. Không tự lưu file .skp.

## 2. Thứ tự dọn

1. **Gộp vật liệu trùng màu**
   - Màu trơn: trùng RGB + độ trong.
   - Có texture: chỉ gộp khi cùng file ảnh, cùng kích thước, cùng độ trong (màu texture chỉ là màu trung bình, không gộp theo màu).
2. **Gộp vật liệu tiếng Việt giống hệt nhau** (VD `GỖ NỘI THẤT1` → `GỖ NỘI THẤT`). Tên đích ưu tiên tên không có số đuôi kiểu bản sao (`…1`, `…2`); **kích thước trong tên như `150x150` không phải số đuôi**.
3. **Gộp trắng / đen gần giống**: chỉ vật liệu màu trơn, không texture, không trong suốt.
   - Trắng (mọi kênh ≥ 225, lệch ≤ 20) → vật liệu trắng tiếng Việt (VD `TƯỜNG SƠN TRẮNG`).
   - Đen (mọi kênh ≤ 45) → vật liệu đen tiếng Việt (VD `Sắt sơn đen`).
   - Hỏi trước nếu nhóm có vật liệu của thư viện cửa/nhà cung cấp (NamO_…), vì gộp xong không tách lại để bóc khối lượng được.
4. **Xoá vật liệu không dùng** có tên không phải tiếng Việt.

## 3. Vật liệu chuẩn

| Vật liệu | Dùng cho |
|---|---|
| `SECTION CUT WALL` | mặt đỉnh tường / đầu tường (tô đặc khi xem mặt bằng) |
| `NHÔM` – xám 160,160,160 | khung cửa nhôm, cánh, phụ kiện, gioăng (cửa NamO đen → NHÔM) |
| `KÍNH` – trong suốt | mặt kính cửa |
| vật liệu xanh có sẵn trong file | cây (tag 999 - PLANTS) |

- **Cửa: khung nhôm, mặt kính** — tấm có tên "Kính" hoặc tấm mỏng (dày ≤ 12 mm, hai cạnh còn lại ≥ 150 mm) → `KÍNH`; còn lại → `NHÔM`. Gioăng không tính là kính. Gỡ vật liệu phủ ở cấp group để màu nằm trên mặt.
- **Cây**: tô một vật liệu xanh cho mọi mặt, **cả hai phía**; gỡ vật liệu phủ ở cấp group.

## 4. Lỗi mặt

- **Vật liệu tô ở mặt trong** (chỉ có `back_material`): chép sang mặt ngoài, giữ mặt trong.
- Đồ đã gán vật liệu (cửa, cây): tô cả hai phía để mặt bị lật vẫn đúng màu.
- Mặt chỉ tô phía trước là bình thường; mặt hiện xanh xám là mặt bị lật → Reverse Faces, không tô thêm.

## 5. Lưu ý kỹ thuật (Ruby / MCP)

- Đếm "đang dùng" theo đồ **đặt trong model** (`definition.count_used_instances > 0`); file có hàng nghìn definition thư viện chưa dùng.
- Tránh quét toàn bộ definition nhiều lần trong một lệnh — dễ quá thời gian chờ MCP. Quét một lần, gom kết quả vào Hash.
- `Sketchup.undo` gọi từ script không chắc chạy; nếu cần quay lại, báo người dùng Ctrl+Z trong SketchUp.
- Component dùng chung: tô trong definition thì mọi bản sao đổi theo — báo người dùng.
