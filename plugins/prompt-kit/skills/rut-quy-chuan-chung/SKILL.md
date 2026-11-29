---
name: rut-quy-chuan-chung
description: Dùng khi muốn rà các skill / prompt để tìm luật trình bày bị chép lặp ở nhiều nơi (font, tỷ lệ, nét, ghi chú, khung tên…) và gom về file quy-chuan-ho-so, hoặc khi người dùng nói "gom luật", "dọn quy chuẩn", "rút luật chung".
---

# Gom luật lặp lại vào quy chuẩn chung

Phỏng theo skill `rules-distill` của ECC (MIT), chỉnh cho hồ sơ kiến trúc.

## Nguồn cần rà

1. Tất cả file trong `prompts/` của repo prompt-kit (trừ file bắt đầu bằng `_`).
2. Các skill riêng của người dùng trong tài khoản Claude (nếu đọc được bản đồng bộ).
3. File `prompts/quy-chuan-ho-so.md` — đích để gom vào.

(Các lựa chọn của người dùng — xem mục "Chỗ cần hỏi người dùng" ở cuối.)

## Cách làm

1. **Lập bảng luật.** Đọc từng nguồn, rút mỗi luật trình bày thành một dòng:
   `luật | nguồn | chung hay riêng đơn vị`.
2. **Tìm trùng.** Gom các dòng cùng ý (khác chữ vẫn tính là trùng).
   - Xuất hiện ở **từ 2 nguồn trở lên** và không gắn với một đơn vị cụ thể → ứng viên luật chung.
   - Gắn với một đơn vị (Quang Đức, HOT…) → giữ trong skill của đơn vị đó.
3. **Tìm mâu thuẫn.** Hai nguồn nói khác nhau về cùng một việc (VD: mũi tên hay tick) →
   liệt kê riêng, **hỏi người dùng từng cái một**, đưa 2 phương án để chọn. Không tự quyết.
4. **Đề xuất thay đổi**, trình bày cho người dùng duyệt trước khi sửa:
   - Thêm vào quy-chuan-ho-so: luật nào, mục nào.
   - Xoá bản chép trong skill nào, thay bằng câu "Theo quy chuẩn hồ sơ, mục X."
5. **Sửa sau khi được duyệt.** Chạy `python3 scripts/build_skills.py` để sinh lại skill.

## Không làm

- Không gom luật chỉ xuất hiện một lần (chưa đủ bằng chứng là luật chung).
- Không đổi số liệu khi gom (2.5 mm vẫn là 2.5 mm).
- Không xoá phần kỹ thuật riêng của skill (mã Rhino, lỗi đã gặp) — chỉ gom phần quy chuẩn trình bày.

## Báo cáo cuối

Bảng ngắn: số luật đã gom, số bản chép đã xoá, các mâu thuẫn còn chờ quyết định.

## Chỗ cần hỏi người dùng

Nếu người dùng chưa nói rõ, hỏi trước khi làm:

**Phạm vi**

- Rà những nguồn nào: chọn một hoặc nhiều trong: prompts trong prompt-kit, Skill riêng trong tài khoản Claude, File quy chuẩn do người dùng gửi
