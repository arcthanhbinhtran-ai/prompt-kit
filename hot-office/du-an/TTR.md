# Bàn giao dự án TTR

Cập nhật: 16/12/2026. Người viết: phiên Claude Code làm hồ sơ P2 TTR trên PC HOT.

## 1. Dự án
- **TTR**: mã dự án nội bộ của khu đua xe go kart. Hạng mục chính là **nhà xe go kart 2 tầng**, mái tấm poly trên khung sắt, ốp gỗ.
- Giai đoạn hiện tại: **P2 – Hồ sơ thiết kế chi tiết** (Phase 2 – Design Development), làm theo cách của hồ sơ DND KS P2.
- Góp ý chuyên môn: anh Thông, qua Google Doc trên Drive (`151226 - TTR FEEDBACK`).

## 2. Máy và đường dẫn
Làm trên **PC HOT** (`C:\Users\Admin\Desktop\BINH\`). Gốc Drive: `G:\My Drive\00.WORK\TTR\`.

| Thứ | Đường dẫn |
|---|---|
| Model mới nhất | `Desktop\BINH\TTR\141226 - TTR 07.3 - THÔNG.skp` (bản anh Thông sửa, chép từ Drive 16/12) |
| Bản sao để xuất ảnh | `TTR\_nguon\ttr_model.skp` (= bản 07.3; bản 07.2 cất ở `TTR\_layout\OLD\_nguon\`) |
| Script + ảnh xuất | `TTR\_layout\` (ảnh trong `img\`, số liệu quét `ttr_quet*.json`) |
| Hồ sơ PDF hiện tại | `TTR\_layout\TTR - P2 - BO THU 02.pdf` (44 tờ); bản cũ ở `_layout\OLD\` |
| Hồ sơ trên Drive | `G:\My Drive\00.WORK\TTR\151226 - TTR - HỒ SƠ THIẾT KẾ (THỬ 02).pdf` |
| Hồ sơ mẫu tham khảo | `TTR\201126 - TTR - HỒ SƠ THI CÔNG NHÀ XE GOKART..pdf` |
| Render / ảnh ref | Chưa có thư mục render riêng; phối cảnh trong hồ sơ là ảnh SketchUp (`img\PC_01.png`, `PC_02.png`) |

## 3. Công cụ và cách chạy
Không dùng 5D+/LayOut: bộ hồ sơ ghép bằng **Python (PyMuPDF)** từ ảnh SketchUp xuất qua MCP.

1. **SketchUp MCP**: mở model, bật MCP. Mỗi cửa sổ SketchUp một cổng (9877, 9878, 9879…). Gửi lệnh bằng `python _layout\su.py "<ruby>"`; script kiểm tên model trước khi chạy.
2. **Quét số liệu** (`ttr_quet.rb`, `ttr_quet2.rb`, `ttr_quet4/5/6.rb`): cấu kiện, cây đối tượng, ghi chú, đèn – công tắc – ổ cắm → `ttr_quet*.json`.
3. **Xuất ảnh**: `python ttr_jobs.py` tạo `img\_jobs.json`; trong SketchUp chạy `load 'ttrx.rb'; TTRX.nen('…/img/_jobs.json')`, chờ file `_jobs.json.done`. Mọi thay đổi nằm trong một operation rồi abort; kiểm số đối tượng trước = sau.
4. **Ghép PDF**: `python ttr_ghep.py <số bản>` → `TTR - P2 - BO THU <nn>.pdf`. Danh mục tờ nằm duy nhất ở `ttr_data.py`.
5. Luôn chạy Python với `PYTHONIOENCODING=utf-8`.

## 4. Tiến độ
**Đã xong**
- Bộ thử 02 (44 tờ): kiến trúc, hoàn thiện (sàn màu + trắng đen hatch, tường, trần, thống kê VL), kết cấu (cột, móng – đà kiềng, dầm, khung mái chính/phụ, chi tiết đà 1/10, phối cảnh đà), nội thất. Đã chép Drive.
- 16/12: chuyển nguồn sang file 07.3; map tên component mới theo vị trí (25 cột T1, 25 móng, 2 đà kiềng, 2 dầm, 5 cửa khớp bản cũ); danh mục mới 66 tờ (thêm C – CHIẾU SÁNG, G – ĐIỆN, trích đoạn khu A/D 1/50, MĐ/MC phóng to tách 2 tờ); xuất lại 53 ảnh.

**Đang dở** (9 mục feedback anh Thông)
1. MB mái: cote theo đường mép mái (mép thấp F, mép cao B) + độ dốc.
2. + 6. Tên phân khu lấy đúng ghi chú cote sàn trong model (tag `203 - Cote layout`, chữ 3D → xuất ảnh để đọc).
3. Chữ dim / ghi chú to hơn, không chồng.
4. Trích đoạn khu A, D mọi bộ môn (ảnh `ZA_*`, `ZD_*` đã xuất; chưa viết phần ghép).
5. MB chiếu sáng + điện từ tag 170 / 044 / 045 (quét sâu `ttr_quet6.rb` chưa xong); chạy lại `ttr_quet3.rb` cho vật liệu.
7. MĐ trước: cote bị che / cắt.
8. MĐ, MC phóng to (đã đổi trong danh mục + job; chưa ghép).
9. Leader phối cảnh đà sắt chỉ đúng cấu kiện: chiếu điểm 3D qua camera.

**Tiếp theo**: viết phần ghép tờ mới → bộ thử 03 → soát 6 vòng (skill kiem-tra-ho-so) → báo anh → chép Drive khi anh duyệt.

## 5. Quy tắc riêng và lỗi đã gặp
**Quy tắc**
- Nêu kế hoạch, chờ anh đồng ý mới sửa / xuất / chép. Chỉ ra lại cả bộ khi anh nói. Bản cũ cất vào `OLD`.
- Không mở / đóng / lưu đè file SKP của anh; chỉ xuất từ bản sao `_nguon`.
- Tên file giao: `ddmmyy - TTR - …`. Hỏi trước khi chép Drive.
- Bản vẽ: MB KT không cắt nội thất; cote trong phòng, trên sàn, không trên mép; trục + dim ngoài lô, dim tính tim trục; đường cao độ nét chấm gạch; tường hatch chéo, cột đen đặc; tick dim nhỏ; leader 2 đoạn; mặt cắt có cote âm móng, trục kéo qua móng; tờ KT không nhãn cửa; MB tường có nét sàn + cửa; phối cảnh có đèn thả cây phải có gốc cây; MB tách lớp mái → khung sắt → dưới mái → cắt tường; khung mái chia chính / phụ; không chữ nội bộ (model, chưa, GROUP#, KHÔNG TỶ LỆ).

**Lỗi đã gặp**
- PDF đang mở thì không ghi đè được → ghi tên khác rồi đổi tên.
- `DisplayColorByLayer` của job trước rò sang job sau → đặt lại mỗi job; job đổi màu / thêm cây chạy cuối.
- File 07.3 đổi tên toàn bộ component (VD cột `Component#281` → `#411`), móng chuyển sang tag `002`, tag `004 - racetrack` không còn → mọi tên cứng phải map lại.
- Model đang mở trùng file nguồn → SketchUp báo "into itself"; lỗi trong operation làm abort mất tác dụng, model bị sửa (đã đóng không lưu, mở lại). Đã sửa `ttrx.rb`: so nội dung file, trùng thì đọc thẳng model đang mở trong operation, không gọi load.
