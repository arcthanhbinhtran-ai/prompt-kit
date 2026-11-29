---
name: ra-soat-skill
description: Dùng khi muốn kiểm tra định kỳ (hằng tuần) toàn bộ skill / prompt của văn phòng — tìm skill trùng nhau, mô tả mơ hồ, luật lỗi thời, skill lâu không dùng — hoặc khi người dùng nói "rà skill", "kiểm kê skill", "dọn skill".
---

# Rà soát chất lượng bộ skill

Phỏng theo skill `skill-stocktake` của ECC (MIT).

(Các lựa chọn của người dùng — xem mục "Chỗ cần hỏi người dùng" ở cuối.)

## Chế độ

- **Nhanh:** chỉ rà file trong `prompts/` đã đổi từ lần rà trước (xem `git log` hoặc ngày
  trong `bai-hoc.md`).
- **Toàn bộ:** rà mọi skill trong prompt-kit và skill riêng trong tài khoản Claude.

## Chấm từng skill theo 6 tiêu chí

| # | Tiêu chí | Đạt khi |
|---|---|---|
| 1 | Mô tả kích hoạt | `description` nói rõ **khi nào** dùng, có từ khoá người dùng hay nói |
| 2 | Không trùng | Không có skill khác làm cùng việc; nếu chồng lấn thì ranh giới rõ |
| 3 | Dẫn về quy chuẩn | Không chép lại luật đã có trong quy-chuan-ho-so |
| 4 | Còn đúng | Đường dẫn, tên phần mềm, phiên bản, tên thư mục còn đúng |
| 5 | Có bước tự kiểm tra | Có checklist hoặc gọi skill kiem-tra-ho-so trước khi giao |
| 6 | Gọn | Không có đoạn giải thích thừa; dài quá ~300 dòng thì nên tách |

Mỗi skill xếp một trong: **Giữ** / **Sửa nhẹ** / **Gộp với …** / **Bỏ**.

## Cách làm

1. Lập danh sách skill (tên, mô tả, số dòng, ngày sửa cuối).
2. Chấm từng skill theo bảng trên. Rà theo lô 5–8 skill để đỡ tốn token.
3. Đọc `bai-hoc.md`: bài học nào đã lặp từ 2 lần mà chưa được đưa vào skill → ghi đề xuất.
4. Xuất báo cáo, **chưa sửa gì**. Chỉ sửa sau khi người dùng duyệt từng mục.

## Báo cáo

```
RÀ SOÁT SKILL — <ngày> — chế độ <Nhanh/Toàn bộ>
Giữ: n   Sửa nhẹ: n   Gộp: n   Bỏ: n

| Skill | Kết quả | Lý do (1 dòng) | Việc cần làm |
...

Bài học chờ đưa vào skill: ...
```

Cuối báo cáo ghi một dòng vào `bai-hoc.md`: `<ngày> | rà soát skill | <tóm tắt kết quả>`.

## Chỗ cần hỏi người dùng

Nếu người dùng chưa nói rõ, hỏi trước khi làm:

**Rà soát**

- Chế độ: chọn một trong: Nhanh, Toàn bộ
