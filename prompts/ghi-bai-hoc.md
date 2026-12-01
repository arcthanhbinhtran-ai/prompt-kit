---
title: Ghi bài học sau khi sửa lỗi
description: Dùng ngay sau khi người dùng chỉ ra một lỗi Claude làm sai trong bản vẽ / hồ sơ / quy trình (VD "sai rồi", "lần sau đừng…", "nhớ là…"), hoặc khi kiểm tra hồ sơ thấy lỗi lặp lại. Ghi bài học vào bai-hoc.md và đề xuất đưa vào quy chuẩn hay skill khi lỗi lặp từ 2 lần.
tags: [bai-hoc, bao-tri, quy-chuan]
skill: true
---

# Ghi bài học sau khi sửa lỗi

Phỏng theo skill `continuous-learning` của ECC (MIT): mỗi lần bị sửa là một "bài học";
bài học lặp lại thì nâng thành luật, để người khác trong văn phòng không gặp lại.

## Sổ bài học

File `bai-hoc.md` ở gốc repo prompt-kit. Mỗi bài học một dòng:

```
<ngày> | <việc / skill liên quan> | <lỗi> → <cách đúng> | lần: n
```

## Cách làm

1. **Viết bài học** dạng mệnh lệnh, có số cụ thể nếu có.
   Sai: "chú ý ghi chú". Đúng: "Leader song song; cắt nhau thì kéo một số sang trái."
2. **Tìm trùng** trong `bai-hoc.md`. Đã có thì tăng `lần` lên 1 và cập nhật ngày, không thêm dòng mới.
3. **Nâng cấp khi `lần` ≥ 2:**
   - Luật trình bày dùng chung → đề xuất thêm vào **quy-chuan-ho-so**.
   - Riêng một việc (Rhino, LayOut, PDF…) → đề xuất thêm vào skill của việc đó.
   - Chuỗi bước mới chưa có skill nào → đề xuất tạo skill mới (theo `_TEMPLATE.md`).
   Sau khi người dùng duyệt và đã sửa, đánh dấu dòng đó `→ đã đưa vào <tên file>`.
4. Báo người dùng **một dòng**: đã ghi gì, có đề xuất nâng cấp không.

## Không ghi

- Lỗi máy móc một lần (mất kết nối MCP, file đang mở) — trừ khi có cách tránh rõ ràng.
- Thông tin riêng của một dự án (số liệu, tên khách) — ghi vào hồ sơ dự án, không vào đây.
- Thông tin nhạy cảm hoặc mật khẩu.
