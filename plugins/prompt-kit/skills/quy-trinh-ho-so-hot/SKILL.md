---
name: quy-trinh-ho-so-hot
description: Dùng khi triển khai hoặc cập nhật bộ hồ sơ bản vẽ của HOT (House on Tree) từ file SketchUp - dọn file, gắn tag, khai 5D+, tạo scene, xuất ảnh, ghép tờ A3, soát PDF - hoặc khi người dùng nói "đọc repo HOT - Hồ sơ", "triển khai hồ sơ HOT", "ra hồ sơ từ file su".
---

# Quy trình hồ sơ HOT (SketchUp + 5D+)

Luật trình bày: skill **quy-chuan-ho-so**. Luật tag: skill **quy-tac-tag-hot** (bản gốc ở `quy-tac/` của repo prompt-kit). Soát trước khi giao: skill **kiem-tra-ho-so**. File này chỉ ghi **trình tự làm** và các bẫy đã gặp.

(Các lựa chọn của người dùng — xem mục "Chỗ cần hỏi người dùng" ở cuối.)

## 0. Cách làm việc
- Trao đổi tiếng Việt, người dùng xưng "anh", Claude xưng "em". File làm ra để giao cho cấp dưới: viết rõ, ngắn.
- **Không tự mở / khởi động SketchUp.** SketchUp không phản hồi thì báo người dùng mở lại.
- **Không tự lưu .skp**; chỉ lưu khi được bảo. Thay đổi tạm đặt trong `start_operation … abort_operation`; thay đổi thật mỗi bước một `start_operation` có tên để Ctrl+Z được.
- **Không làm trên file gốc** của người vẽ. Chép ra bản `… - TEST.skp` rồi làm trên đó. Mọi lệnh Ruby mở đầu bằng kiểm tra đúng tên file đang mở.
- Không xoá gì khi chưa được chốt. Tag / khối lạ thì gom vào một thư mục chờ xử lý.
- Việc nặng (xuất cả bộ, nhiều scene): báo ước lượng trước, đề xuất chạy thử 1 tầng / 3–4 tờ.
- Mỗi lệnh Ruby gửi qua MCP nên dưới ~10 giây; việc dài cho vào `UI.start_timer`, ghi kết quả ra file rồi đọc file.

## 1. Quy chuẩn tờ (bổ sung cho quy-chuan-ho-so)
- A3 ngang 420 × 297: khung 10–410 × 10–290; vùng bản vẽ 10–340 × 10–240; vùng ghi chú 340–410 × 10–240 (ghi chú, ký hiệu, key plan); khung tên 240–290.
- Dòng vị trí tờ trong khung tên: `PHẦN KT - KIẾN TRÚC › TỜ 6/15`; nội thất: `PHẦN NT › TẦNG 1 › P. NGỦ (BR) › F1-BR-FUR03 › TỜ 2/5 CỦA MÓN`.
- Mã tờ `HM-BM-NN` (HM = mã hạng mục 2 chữ, VD `CB-KT-04`); tờ 00 = bìa phụ của phần (phần Hồ sơ chung HS không có bìa phụ).
  BM: HS KT HT CS TB KC CO DN NC NT CQ. Tầng: F1 F2 RF ST. Phòng tiếng Anh 2 chữ (LR KD CR WC BA BR SR EN TE RD), trùng thì thêm chữ thứ 3.
- Nội thất: mã món `F1-BR-FUR01`; tờ món `HM-NT-F1-BR-FUR01.02` (.01 phối cảnh, .02 mặt bằng + mặt đứng chính, .03… mặt đứng bên / mặt cắt, tối đa 2 mặt cắt một tờ).
- PDF nhẹ: ảnh 200 dpi theo khổ in, JPEG q85 (màu) / PNG xám (trắng đen); xoá ảnh ẩn của mẫu. Bookmark: Phần › Tầng › Phòng › Món › Tờ.

## 2. Trình tự
**A. Dọn file** – tắt extension không dùng (giữ 5D+, Curic); purge; bỏ khối ẩn, lưới CAD nặng; tắt bóng đổ và chuyển scene; texture ≤ 2K. Gắn tag theo quy-tac-tag-hot. **Nội thất phải ở tag 150**, nếu không sẽ bị hatch như tường khi xuất mặt bằng.

**B. Khai 5D+** – Classification theo bảng ghép trong quy-tac-tag-hot (không đổi tên tag). Levels: cao độ **tương đối so với base_level**. Grids: tab Grids → Draw (lưới sinh ở gốc toạ độ → dời vào công trình).

**C. Scene** – `AutoScene.auto_scene(hash)` dùng key symbol snake_case (`set_id`, `storey_data: {storey_cut: mm tuyệt đối}`, `scene_data: {key: 'architecturePlan' | 'interiorPlan' | 'ceilingPlan' | 'viewFront'…, type, view, style, scale}`). Đang chọn khối thì khung scene lấy theo khối → bỏ chọn trước. Mặt bằng cắt ở sàn + 1.200.

**D. Xuất ảnh + ghép tờ**
- Chọn page **trước**, rồi mới ẩn / hiện trong operation (chọn page sẽ trả lại trạng thái ẩn). Xuất phối cảnh thì tắt mặt cắt đang bật.
- Mặt bằng 3 lớp ảnh: **L** nét (RenderMode 1) · **W** mặt nạ phần bị cắt (ẩn nội thất, cửa, thang, khung thép) · **C** màu (RenderMode 2). Ghép: hatch chéo cho pixel tường, viền tường đậm → ra bản màu và bản trắng đen.
- Toạ độ model ↔ ảnh lấy bằng `view.screen_coords` của điểm đã biết. Tỷ lệ 1/75: 72 / 25.4 / 75 pt cho 1 mm.
- Ký hiệu cửa 2D vẽ vào tag 162 (cửa đi) / 164 (cửa sổ).
- Danh mục bản vẽ (Excel) và PDF khung trống sinh từ một file dữ liệu công trình (tên dự án, hạng mục, phần, tầng, phòng, món nội thất). Excel không dùng XLOOKUP / FILTER; link nội bộ dạng `#'Sheet'!A1`, có link hai chiều.

**E. Kiểm tra** – soát PDF 6 vòng theo kiem-tra-ho-so (xuất ảnh từng trang để xem, không kết luận từ chữ trích ra). Nói rõ tờ nào đã soát bằng mắt, tờ nào chưa.

## 3. Khi người vẽ gửi bản model mới
Người vẽ sửa tiếp trên file gốc của họ, nên bản mới **không có** những gì đã dựng trên bản TEST.
1. Chép ra bản TEST mới. So với bản TEST trước: đếm theo tag và theo definition; báo thêm / bớt gì.
2. Soát **tag mới người vẽ tự đặt** trước tiên. Tag lạ không gây lỗi mà chỉ làm bản vẽ **thiếu hình** (VD khung thép đặt ở tag mới thì tờ kết cấu mất thanh).
3. Dựng lại theo nhật ký của bản trước; `persistent_id` của khối mới tạo sẽ đổi → dò lại, không dùng số cũ.
4. Số liệu ghi tay trong script (cao độ trần, toạ độ nhãn, tim móng…) phải đọc lại từ model. Ưu tiên đọc ra file JSON thay vì ghi tay.
5. Sinh lại dữ liệu → xuất ảnh → ghép → soát. Sao lưu ảnh và dữ liệu bản trước vào thư mục lưu trữ.
6. Viết nhật ký: model khác gì, script sửa gì, id nào đổi, việc còn treo.

## 4. Bẫy đã gặp
- Thư mục tag bị tắt (VD thư mục cửa thư viện) → mất hết cửa 3D dù từng tag vẫn bật. Bật hết thư mục khi xuất, trả lại sau.
- Khối cơ điện đặt **bên trong** khối tầng → lên cả bản vẽ kiến trúc; phải ẩn khi xuất.
- Vật liệu gán ở **mặt sau** của mặt (sàn, tấm trần) → thống kê vật liệu sót; khi đọc mặt phải xét cả mặt sau.
- Tag đóng / mở cánh 151 / 152 lồng nhau → mỗi cánh một tag trạng thái ở cấp ngoài cùng, khối con bên trong để Untagged.
- Tên tag tra bằng `layers['tên']` không phân biệt hoa thường → đổi hoa / thường phải tìm bằng so sánh chính xác.
- Thiết bị nằm ngoài phạm vi công trình (bản thừa) làm sai số lượng thống kê → lọc theo vùng công trình.
- Update → Section Hatches của 5D+ và hatch theo tag của Curic Section từng không chạy → hatch tự ghép ở bước D.

## 5. Bộ script mẫu
Bộ script đầy đủ (xuất ảnh Ruby, ghép tờ Python, danh mục Excel, PDF khung trống, các bước dựng lại bản TEST, nhật ký) lưu trên **Google Drive của anh, thư mục `HOT - BO SCRIPT HO SO`**, mỗi lần một file `.zip` ghi ngày; lấy file mới nhất. Trong zip có `CLAUDE.md` của công trình mẫu – đọc file đó trước.
- Máy chưa có bộ script: tìm thư mục trên trong Drive (Drive for Desktop hoặc connector Google Drive), tải zip mới nhất, giải nén vào thư mục công trình. Không thấy thì hỏi anh.
- Công trình mới: chỉ đổi file dữ liệu và đường dẫn ở đầu script. Zip **không kèm** font UTM Avo, logo và PDF mẫu khung HOT – lấy từ hồ sơ cũ của văn phòng.
- Sau mỗi đợt sửa script đáng kể: nén lại, chép bản mới lên thư mục Drive đó (giữ bản cũ).
- Dữ liệu công trình **không đưa lên repo này** (repo công khai).

## 6. Gửi file tiết kiệm token
Đã có lần chỉ riêng việc gửi file đã ngốn sạch token, vì gửi qua connector Google Drive (connector bắt Claude đọc cả nội dung file).
- Máy có Drive for Desktop (ổ G:): **chép thẳng bằng lệnh** (`Copy-Item` / script `gui_drive.ps1` trong bộ script). File không đi qua Claude nên gần như không tốn token.
- Bản khác đang nằm ở thư mục đích thì chuyển vào `_cu`, không xoá. Kiểm tra bằng dung lượng file, **không mở PDF ra xem lại**.
- Không dùng connector Drive để gửi file. Chỉ khi máy không có Drive for Desktop mới dùng, và chỉ cho file nhỏ (Excel, ảnh); PDF lớn thì nhờ người dùng tự kéo vào Drive.
- Trước khi gửi: PDF đã nhẹ (mục 1); khi soát chỉ mở những tờ có thay đổi.

## Chỗ cần hỏi người dùng

Nếu người dùng chưa nói rõ, hỏi trước khi làm:

**Công trình**

- Tên công trình / hạng mục (VD: Cabin)
- Việc cần làm: chọn một trong: Triển khai bộ mới, Cập nhật theo model mới, Chỉ dọn tag, Chỉ soát hồ sơ
