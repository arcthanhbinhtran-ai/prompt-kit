# Câu lệnh nạp dự án vào văn phòng AI HOT

Dán nguyên khối dưới đây vào **phiên đang làm dự án** (chat hoặc Claude Code), cũ hay mới đều được. Chỉ sửa dòng đầu.

```
NẠP DỰ ÁN VÀO VĂN PHÒNG AI HOT
Mã dự án: <MÃ, viết hoa không dấu, 2–12 ký tự, ví dụ TTR, NCM, DND>

1. Viết file bàn giao hot-office/du-an/<MÃ>.md trong repo GitHub arcthanhbinhtran-ai/prompt-kit, gồm:
   - Tên đầy đủ dự án, mã viết tắt nghĩa là gì, giai đoạn hiện tại
   - Link Google Drive của thư mục dự án (bắt buộc, dạng https://drive.google.com/drive/folders/...)
   - Máy làm việc (PC HOT hay PC Bình) và đường dẫn đầy đủ: model mới nhất, hồ sơ/PDF, ảnh render, ảnh ref, feedback
   - Công cụ và script đang dùng (5D+, HOME, LayOut, Rhino, Blender, Flow…) và cách chạy
   - Đã xong gì, đang dở gì, việc tiếp theo, hạn
   - Quy tắc riêng của dự án, lỗi đã gặp, quyết định sếp đã chốt
   Làm trên nhánh tk1/nap-<mã> rồi mở pull request, không đẩy thẳng vào main.

2. Ghi tiến độ lên Văn phòng ảo HOT (artifact 4e123b6d-6661-4e7e-9bf5-770d65a2481c), tài liệu du_an/<MÃ>, các trường:
   ten, giai_doan, link_drive, link_chat (link phiên này nếu biết; không thì để sếp dán trên trang), buoc_hien_tai, tien_do (0–100 nếu đo được), tien_do_mo_ta, viec_tiep, can_sep, may, cap_nhat_luc (giờ UTC ISO).
   Phiên nào không có công cụ artifact thì bỏ bước này, ghi rõ trong file bàn giao để Friday làm.

3. Trả lời ngắn: link pull request, và các thông tin còn thiếu cần sếp bổ sung.
```

Sau đó sếp duyệt PR, rồi nhắn Friday: **"Friday, nhận việc mới"**. Dự án mới sẽ tự hiện ở cột trái của văn phòng ảo khi có tài liệu `du_an/<MÃ>`.
