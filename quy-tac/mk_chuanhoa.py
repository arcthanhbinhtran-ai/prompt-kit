# encoding: utf-8
# PDF A3 "Chuan hoa model truoc khi chay ho so" - danh cho nguoi trien khai (nguoi dung model SketchUp).
# Chay: uv run --no-project --with pymupdf --with pillow --with openpyxl python mk_chuanhoa.py
import sys, os; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import mk_pdf as M, pymupdf as fitz
M.SUBLINE = 'QUY ĐỊNH NỘI BỘ HOT - BẢN 1 (08/12/2026) - ĐÃ DUYỆT'
txt = M.txt; G = M.G; GR = M.GR
SZ = 8.8; LH = SZ * 1.42
def h(pg, x, y, s): txt(pg, x, y, s, 'avob', 12.5); pg.draw_line((x, y + 4), (x + 60, y + 4), color=G, width=1.2); return y + 21
def wrap(pg, x, y, b, t, w, box=False):
    """1 dong quy dinh: chu dam b + noi dung t, tu xuong dong trong be rong w. box = ve o danh dau thay cho cham."""
    if box: pg.draw_rect(fitz.Rect(x, y - 7, x + 7, y), color=G, width=0.6)
    else: txt(pg, x, y, '•', 'arb', SZ)
    xx = x + 12; first = True; line = ''
    if b:
        txt(pg, xx, y, b, 'arb', SZ); xx += M.FO['arb'].text_length(b + ' ', fontsize=SZ)
    lw = x + w - xx
    for wd in t.split(' '):
        cand = (line + ' ' + wd).strip()
        if M.FO['ar'].text_length(cand, fontsize=SZ) > lw and line:
            txt(pg, xx, y, line, 'ar', SZ); y += LH; line = wd; xx = x + 12; lw = w - 12
        else: line = cand
    if line: txt(pg, xx, y, line, 'ar', SZ)
    return y + LH * 1.28
def sec(pg, x, y, title, items, w=525, box=False):
    y = h(pg, x, y, title)
    for b, t in items: y = wrap(pg, x, y, b, t, w, box)
    return y + 9

M.doc = fitz.open(); doc = M.doc
def page(n, code, small, big):
    M.LOC = 'CHUẨN HOÁ MODEL TRƯỚC KHI CHẠY HỒ SƠ  ›  TỜ %d/2' % n
    pg = M.newpage(); M.frame(pg, n, code, small, big, 'KHÔNG TỶ LỆ'); return pg

X1, X2 = 50, 625
# ================= TRANG 1
pg = page(1, 'HOT-QT-CH-01', 'CHUẨN HOÁ - FILE, TAG, CỬA', 'CHUẨN HOÁ MODEL - 1')
txt(pg, X1, 56, 'Dành cho người dựng model SketchUp. Làm đủ các mục dưới đây TRƯỚC khi giao file để chạy hồ sơ (bản vẽ + bảng thống kê tự động).', 'ar', 9.2)
txt(pg, X1, 69, 'Hồ sơ đọc thẳng từ model: tên khối, tag, vật liệu, kích thước. Model đặt sai tên / sai tag thì bản vẽ thiếu hình và bảng thống kê đếm sai.', 'ar', 9.2)
y = sec(pg, X1, 94, '1. FILE', [
 ('Tên file:', 'NGÀY - CÔNG TRÌNH - SỐ BẢN (VD 071226 - LTH 20.2.skp). Mỗi lần gửi là một số bản mới, không ghi đè bản đã gửi.'),
 ('Ghi thay đổi:', 'kèm 3-5 dòng "bản này sửa gì so với bản trước" (thêm, bớt, dời). Không có thì người chạy hồ sơ phải dò cả model.'),
 ('Một file gốc:', 'chỉ một người sửa file gốc. Người chạy hồ sơ làm trên bản copy, không sửa ngược vào file gốc.'),
 ('Dọn file:', 'Purge; xoá khối ẩn, lưới CAD nặng; texture không quá 2K; tắt bóng đổ và hiệu ứng chuyển scene.'),
 ('Trước khi lưu:', 'thoát hết chế độ sửa group / component (click ra ngoài) và bật lại các thư mục tag. Lưu khi đang mở group thì hình xuất bị nét đứt rối; thư mục tag tắt thì mất cả nhóm (VD mất hết cửa).'),
 ('Vật ngoài công trình:', 'bảng mẫu nội thất, bản tách tầng, thiết bị để tạm… đặt cách xa nhà, không để lẫn trong phạm vi nhà - nếu không sẽ bị đếm vào thống kê.')])
y = sec(pg, X1, y, '2. TAG (theo QUY TẮC TAG HOT bản 4.5)', [
 ('Mọi tag đều có số.', 'Tag CAD, tag thư viện, tag plugin tự sinh: gộp về tag có số hoặc Untagged.'),
 ('Tag gắn cho group / component;', 'mặt và cạnh bên trong để Untagged.'),
 ('Tag luôn có:', '000-099 (tầng có thì đủ 0X0-0X9), 100-152, 160, 162, 164, từ 900 trở đi - rỗng vẫn giữ, không xoá.'),
 ('Không để khối Untagged ở cấp ngoài:', 'khối nào cũng phải thuộc một tag có số. Khối Untagged sẽ không lên bản vẽ đúng chỗ và không được đếm.'),
 ('Không đổi tên, không gộp tag đã thống nhất.', 'Cần tag mới thì thêm số kế tiếp trong đúng dải và báo lại.'),
 ('Hoa / thường:', 'SketchUp coi "011 - 1st ceiling" và "011 - 1ST ceiling" là một. Sửa tên tag cũ, không tạo tag mới trùng tên rồi xoá tag cũ.'),
 ('Chữ và kích thước', 'vẽ trong model để ở 991 - NOTES. Người, xe, cây ở 995 / 998 / 999.')])
y = sec(pg, X2, 94, '3. CẤU TRÚC KHỐI', [
 ('Mỗi tầng một component', 'ở tag 0X0 (010 - 1ST, 020 - 2ND…), mái ở 100 - ROOF. Bên trong mới chia trần, tường, sàn theo 0X1-0X9.'),
 ('Cơ điện để ngoài khối tầng:', 'đèn, công tắc, ổ cắm, máy lạnh, ống nước gom thành cụm riêng, không lồng trong khối kiến trúc của tầng.'),
 ('Khối dùng chung:', 'hai tầng dùng chung một component mà khác nhau thì Make Unique. Sửa một bên sẽ đổi cả bên kia.'),
 ('Mặt đúng chiều:', 'mặt trước quay ra ngoài; vật liệu gán ở mặt trước. Gán ở mặt sau thì bảng vật liệu không đọc được.'),
 ('Cao độ:', '±0,000 = mặt sàn hoàn thiện tầng 1. Sàn thô, sàn hoàn thiện, trần, đỉnh mái dựng đúng cao độ thật - mặt cắt lấy cao độ từ model.'),
 ('Khối chồng nhau:', 'không để hai khối trùng vị trí (copy dư). Bảng thống kê sẽ đếm gấp đôi.'),
 ('Kích thước tròn:', 'theo mô-đun công trình (25, 50, 150…). Lệch vài mm làm kích thước trên bản vẽ ra số lẻ.')])
y = sec(pg, X2, y, '4. CỬA', [
 ('Gom cửa theo tầng:', 'mỗi tầng một component "1ST DOOR WINDOW", "2ND DOOR WINDOW"… ở tag 160. Từng bộ cửa bên trong ở 161 - Door hoặc 163 - Window.'),
 ('Cửa đi / cửa sổ:', 'bậu cách sàn trên 150 mm là cửa sổ (163), còn lại là cửa đi (161). Vách kính cố định tính là cửa sổ.'),
 ('Tên bộ cửa:', '"CỬA ĐI - Kiểu mở - Hệ - RỘNGxCAO" hoặc "CỬA SỔ - …" (VD CỬA ĐI - Lùa - Hệ 93 - 2100x2250). Bảng cửa đọc kiểu, hệ, kích thước từ tên này.'),
 ('Tên phải khớp hình:', 'đổi kích thước cửa thì đổi luôn số trong tên.'),
 ('Dựng lại cửa bằng plugin:', 'khối mới sinh ra mang tên mặc định của plugin và không có tag. Phải đặt lại tên và gắn lại tag 161 / 163, nếu không bộ cửa đó biến mất khỏi bảng cửa.'),
 ('Ký hiệu 2D:', 'để ở 162 - 2D door và 164 - 2D window, không vẽ lẫn vào khối cửa 3D.')])

# ================= TRANG 2
pg = page(2, 'HOT-QT-CH-02', 'CHUẨN HOÁ - NT, VL, MEP', 'CHUẨN HOÁ MODEL - 2')
y = sec(pg, X1, 62, '5. NỘI THẤT', [
 ('Mỗi món một component ở 150 - FURNITURE,', 'tên là mã món: TẦNG-PHÒNG-FURnn (VD F1-BR-FUR01). Món không ở 150 sẽ bị tô hatch như tường trên mặt bằng.'),
 ('Giữ mã cũ:', 'món đã có mã thì không đánh lại. Thêm món thì lấy số kế tiếp; bỏ món thì bỏ luôn số đó.'),
 ('Cánh, ngăn kéo:', 'mỗi cánh một tag trạng thái ở cấp ngoài cùng - 151 - Closed hoặc 152 - Open. Cánh đóng và cánh mở dùng cùng component để bản vẽ ra nét chữ V hướng mở.'),
 ('Đồ mua:', 'nệm, gối, đồ trang trí ở 153 - Accessories; rèm ở 155 - Curtain.'),
 ('Thiết bị bếp, vệ sinh:', 'đặt tên theo đúng món (Bồn cầu, Lavabo, Bộ sen tắm…). Không để tên mặc định kiểu Component#12, skp8487. Đã đặt tên thì giữ nguyên qua các bản.')])
y = sec(pg, X1, y, '6. VẬT LIỆU', [
 ('Đặt tên vật liệu theo vật liệu thật,', 'không để Material1, Metal2, Color A05… Bảng vật liệu hoàn thiện lấy tên và diện tích từ đây.'),
 ('Một vật liệu thật = một tên.', 'Không để hai tên cho cùng một loại, cũng không dùng một tên cho hai loại.'),
 ('Gán vào mặt', '(mặt trước), không gán vào cả group nếu trong group có nhiều vật liệu.'),
 ('Nhịp, mạch:', 'thanh gỗ, mạch gạch cần ghi kích thước trên bản vẽ thì dựng bằng hình khối, không chỉ bằng texture.')])
y = sec(pg, X1, y, '7. KẾT CẤU', [
 ('Thép chia theo tiết diện,', 'tag gắn ở từng thanh: 321 khung chính 100x100, 331-334 khung phụ. Không để thanh thép Untagged - sẽ thiếu trên tờ kết cấu.'),
 ('Móng, đà kiềng, dầm bê tông:', 'móng 300-319, đà kiềng 313, dầm 003. Mỗi móng một khối riêng để đo được kích thước và vị trí.'),
 ('Mái:', 'xương mái tầng 1 ở 102 - Roof frame; lớp hoàn thiện ở 101.')])
y = sec(pg, X2, 62, '8. ĐIỆN - ĐÈN - NƯỚC', [
 ('Mỗi loại thiết bị một tag riêng:', 'đèn 170.x theo từng loại; công tắc, ổ cắm, CB, máy lạnh, ống nước mỗi loại một số trong 181-189. Không gộp để còn tắt / bật và đếm riêng.'),
 ('Tên component là tên thiết bị', '(DOWNLIGHT 3W, DOUBLE SOCKET, INDOOR UNIT 1.5…), giữ nguyên qua các bản. Bảng thiết bị đếm theo tên.'),
 ('Bộ công tắc:', '1 bộ = 1 hộp chờ âm + 1 mặt nạ + n nhân. Nhân 1 chiều vẽ hai nét chụm, nhân 2 chiều vẽ dấu X.'),
 ('Tia sáng của đèn', '(khối minh hoạ hướng chiếu): không vẽ trong model làm hồ sơ. Nếu cần giữ thì gom vào một tag riêng để tắt được - để lẫn với đèn sẽ hiện thành thanh màu trên mặt đứng, mặt cắt.'),
 ('Đủ các tầng:', 'tầng nào có thiết bị thì đặt đủ ở tầng đó, đúng cao độ lắp.')])
y = sec(pg, X2, y, '9. TRỤC - PHÒNG - 5D+', [
 ('Trục:', 'đặt theo mục 10 của quy tắc tag (trục biên ở mặt ngoài tường bao, khoảng cách tròn số). Trong model để ở 201 - Axis, mỗi tầng một group.'),
 ('Phòng:', 'mỗi phòng một khối ở 210 - SPACE, tên là mã phòng 2 chữ (LR, KD, BR, WC…) - dùng chung với mã nội thất.'),
 ('5D+:', 'khai Classification theo bảng ghép của quy tắc tag; Levels nhập cao độ tương đối so với tầng gốc.')])
y = sec(pg, X2, y, '10. KIỂM TRA TRƯỚC KHI GIAO FILE', [
 ('', 'Đã thoát chế độ sửa group, đã bật các thư mục tag, đã Purge.'),
 ('', 'Không còn tag không số; các tag luôn có vẫn còn đủ.'),
 ('', 'Không còn khối Untagged ở cấp ngoài (nhất là cửa vừa dựng lại và thanh thép).'),
 ('', 'Cửa: đủ tên theo mẫu, tên khớp kích thước, nằm trong "<TẦNG> DOOR WINDOW".'),
 ('', 'Nội thất: đủ mã, không trùng mã, ở tag 150; cánh có 151 / 152.'),
 ('', 'Vật liệu, thiết bị: không còn tên mặc định.'),
 ('', 'Không còn khối trùng vị trí, không còn vật lạ trong phạm vi nhà.'),
 ('', 'Cao độ sàn, trần, mái đúng; ±0,000 ở mặt sàn hoàn thiện tầng 1.'),
 ('', 'Đã ghi 3-5 dòng thay đổi so với bản trước và các chỗ còn chờ chốt.')], box=True)
doc.set_toc([[1, 'HOT-QT-CH-01 File - tag - khối - cửa', 1], [1, 'HOT-QT-CH-02 Nội thất - vật liệu - MEP - kiểm tra', 2]])
out = os.path.join(HERE, '..', 'HOT - CHUAN HOA MODEL TRUOC KHI CHAY HO SO - A3.pdf')
doc.save(out, garbage=3, deflate=True); print('ok')
