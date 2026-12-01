---
title: Rút quy chuẩn từ bộ hồ sơ mẫu
description: Dùng khi có một bộ hồ sơ cũ đạt chuẩn (PDF / DWG / LayOut) của công ty hoặc chủ đầu tư và muốn rút ra luật trình bày để AI làm theo — bố cục, khung tên, font, cỡ chữ, nét, ký hiệu, cách đặt tên tờ. Cũng dùng khi người dùng nói "học theo hồ sơ mẫu", "làm giống bộ này".
tags: [quy-chuan, ho-so-mau, phan-tich]
skill: true
---

# Rút quy chuẩn từ bộ hồ sơ mẫu

Phỏng theo skill `inherit-legacy-style` của ECC (MIT): thay "quét codebase" bằng "quét bộ hồ sơ mẫu".

{{bang_tich}}

## Cách làm

1. **Chọn trang tiêu biểu.** Không đọc cả bộ. Lấy 5–8 trang đại diện: bìa, danh mục,
   mặt bằng, mặt đứng, mặt cắt, chi tiết, phối cảnh, bảng thống kê. Xuất ảnh ≈150 dpi.
2. **Đo và ghi lại** cho từng nhóm (mỗi luật ghi kèm trang làm bằng chứng):
   - Khổ giấy, lề, vị trí và kích thước khung tên, các ô trong khung tên.
   - Font, cỡ chữ in ra (tên tờ, tên hình, ghi chú, số kích thước).
   - Kiểu nét: trục, khuất, cắt, hiện trạng; độ dày tương đối.
   - Kiểu đầu kích thước, kiểu ghi chú (góc leader, chấm đầu, vị trí chữ).
   - Ký hiệu: mặt cắt, chi tiết, cao độ, hướng bắc, trục.
   - Cách đặt mã tờ và tên tờ; thứ tự các phần hồ sơ.
3. **Tìm "file vàng".** Chọn 1–2 trang làm mẫu chuẩn nhất để sau này so trực tiếp.
4. **Giải quyết mâu thuẫn.** Chỗ nào trong bộ mẫu làm không thống nhất (hai trang hai kiểu),
   hoặc khác với quy-chuan-ho-so → **hỏi người dùng từng cái một**, kèm ảnh hai trang để chọn.
5. **Viết kết quả** thành một prompt mới trong `prompts/`, tên `quy-chuan-{{ten_don_vi}}.md`:
   - Mở đầu: "Quy chuẩn riêng của {{ten_don_vi}}, ưu tiên hơn quy-chuan-ho-so."
   - Chỉ ghi **phần khác** hoặc **phần thêm** so với quy-chuan-ho-so.
   - Mục "File vàng": tên file, số trang.
   - Mục "KHÔNG làm": những lỗi bộ mẫu tránh.
6. Gửi người dùng duyệt, rồi chạy `python3 scripts/build_skills.py`.

## Không làm

- Không đoán số khi không đo được — ghi "cần đo lại" và hỏi.
- Không chép nội dung thiết kế của dự án mẫu, chỉ lấy cách trình bày.

```bang-tich
# Bộ mẫu
ten_don_vi | Tên đơn vị / bộ chuẩn | chữ | VD: hot, quang-duc
duong_dan_mau | Đường dẫn bộ hồ sơ mẫu | chữ | VD: G:\My Drive\00.WORK\...\mau.pdf
nhom_can_rut | Cần rút những nhóm nào | nhiều | Khung tên, Font và cỡ chữ, Nét, Kích thước và ghi chú, Ký hiệu, Đặt tên tờ
```
