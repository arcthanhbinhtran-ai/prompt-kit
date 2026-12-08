# encoding: utf-8
# PDF A3 "Chuan hoa model truoc khi chay ho so" - BANG TICH danh cho nguoi dung model SketchUp.
# Ban 2 (08/12/2026): doi tu dang doan van sang bang tich (viec - vi du - o Dung - o Kiem). Ban 1 luu o ..\_cu.
# Chay: uv run --no-project --with pymupdf --with pillow --with openpyxl python mk_chuanhoa.py
import sys, os; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import mk_pdf as M, pymupdf as fitz
M.SUBLINE = 'QUY ĐỊNH NỘI BỘ HOT - BẢN 2 (08/12/2026) - BẢNG TÍCH'
txt = M.txt; G = M.G; GR = M.GR
SZ = 10.2; RH = 23                      # co chu, cao dong
CW = (24, 222, 199, 40, 40)              # STT | viec | vi du | dung | kiem  = 525
BAND = (0.90, 0.90, 0.90)
SMALL = []                               # dong bi thu nho chu (de soat)

SECS = {
 1: ('FILE', [
  ('Tên file: NGÀY - CÔNG TRÌNH - SỐ BẢN', '071226 - ABC 20.2.skp'),
  ('Mỗi lần gửi là một số bản mới', 'Không ghi đè bản đã gửi'),
  ('Kèm 3-5 dòng thay đổi so với bản trước', 'Thêm, bớt, dời gì'),
  ('Purge; xoá khối ẩn, lưới CAD nặng', 'Texture không quá 2K'),
  ('Tắt bóng đổ, hiệu ứng chuyển scene', ''),
  ('Thoát hết chế độ sửa group trước khi lưu', 'Click ra ngoài rồi mới Ctrl+S'),
  ('Bật lại các thư mục tag trước khi lưu', 'Thư mục tắt = mất cả nhóm cửa, đèn…'),
  ('Vật để tạm đặt cách xa nhà', 'Bảng mẫu nội thất, bản tách tầng')]),
 2: ('TAG (quy tắc tag HOT bản 4.5)', [
  ('Tag nào cũng có số', 'Tag CAD, plugin: gộp hoặc Untagged'),
  ('Tag gắn cho group / component', 'Mặt, cạnh bên trong để Untagged'),
  ('Đủ các tag luôn có, rỗng vẫn giữ', '000-099, 100-152, 160, 162, 164, 900+'),
  ('Không còn khối Untagged ở cấp ngoài', 'Khối Untagged không được đếm'),
  ('Không đổi tên, không gộp tag đã chốt', 'Cần thêm: lấy số kế tiếp, báo lại'),
  ('Sửa tên tag cũ, không tạo mới rồi xoá cũ', 'SketchUp không phân biệt hoa thường'),
  ('Chữ, kích thước ở 991 - NOTES', 'Người 995 · xe 998 · cây 999')]),
 3: ('CẤU TRÚC KHỐI', [
  ('Mỗi tầng một component ở tag 0X0', '010 - 1ST · 020 - 2ND · mái 100 - ROOF'),
  ('Cơ điện nằm ngoài khối tầng', 'Đèn, công tắc, ổ cắm, ống nước'),
  ('Khối dùng chung mà khác: Make Unique', 'Sửa một bên sẽ đổi cả bên kia'),
  ('Mặt trước quay ra ngoài', 'Vật liệu gán ở mặt trước'),
  ('±0,000 = mặt sàn hoàn thiện tầng 1', 'Sàn, trần, mái đúng cao độ thật'),
  ('Không có khối trùng vị trí', 'Copy dư = đếm gấp đôi'),
  ('Kích thước tròn theo mô-đun', '25, 50, 150…')]),
 4: ('CỬA', [
  ('Mỗi tầng gom cửa vào 1 component, tag 160', '1ST DOOR WINDOW, 2ND DOOR WINDOW'),
  ('Từng bộ cửa: 161 cửa đi hoặc 163 cửa sổ', 'Bậu trên 150 mm, vách kính: 163'),
  ('Tên bộ cửa đúng mẫu', 'CỬA ĐI - Lùa - Hệ 93 - 2100x2250'),
  ('Số trong tên khớp kích thước thật', 'Đổi cửa thì đổi luôn tên'),
  ('Cửa dựng lại bằng plugin: đặt lại tên + tag', 'Không thì mất khỏi bảng cửa'),
  ('Ký hiệu 2D ở 162 / 164', 'Không vẽ lẫn vào khối 3D')]),
 5: ('NỘI THẤT', [
  ('Mỗi món một component ở 150 - FURNITURE', 'Không ở 150 = bị hatch như tường'),
  ('Tên món kết thúc bằng mã món', 'F1-BR-FUR01 (dùng dấu gạch)'),
  ('Không trùng mã; mã khớp bảng thống kê', 'Thêm món: lấy số kế tiếp'),
  ('Mỗi cánh, ngăn kéo có tag 151 hoặc 152', '151 đóng · 152 mở'),
  ('Đồ mua ở 153, rèm ở 155', 'Nệm, gối, đồ trang trí'),
  ('Thiết bị bếp, vệ sinh có tên thật', 'Không để Component#12')]),
 6: ('VẬT LIỆU', [
  ('Tên vật liệu là tên thật', 'Không để Material1, Color A05'),
  ('Một vật liệu thật = một tên', ''),
  ('Gán vào mặt trước, không gán cả group', ''),
  ('Nhịp gỗ, mạch gạch dựng bằng hình khối', 'Khi cần ghi kích thước')]),
 7: ('KẾT CẤU', [
  ('Thép: tag ở từng thanh, chia theo tiết diện', '321 khung chính · 331-334 khung phụ'),
  ('Móng 300-319, đà kiềng 313, dầm 003', 'Mỗi móng một khối riêng'),
  ('Xương mái ở 102, hoàn thiện mái ở 101', '')]),
 8: ('ĐIỆN - ĐÈN - NƯỚC', [
  ('Mỗi loại thiết bị một tag riêng', 'Đèn 170.x · cơ điện 181-189'),
  ('Tên component là tên thiết bị', 'DOWNLIGHT 3W, DOUBLE SOCKET'),
  ('Bộ công tắc: hộp âm + mặt nạ + n nhân', '1 chiều: 2 nét chụm · 2 chiều: dấu X'),
  ('Tia sáng đèn: không vẽ hoặc gom tag riêng', 'Để tắt được khi xuất bản vẽ'),
  ('Thiết bị đặt đủ từng tầng, đúng cao độ', '')]),
 9: ('TRỤC - PHÒNG - 5D+', [
  ('Trục ở 201 - Axis, mỗi tầng một group', 'Trục biên: mặt ngoài tường bao'),
  ('Mỗi phòng một khối ở 210, tên là mã phòng', 'LR, KD, BR, WC…'),
  ('Classification theo bảng ghép 5D+', 'Xem quy tắc tag'),
  ('Levels: cao độ tương đối so với tầng gốc', '')]),
 10: ('GIAO FILE', [
  ('Không còn ô nào tích X ở các mục trên', 'Còn X thì chưa giao'),
  ('Đã ghi các chỗ còn chờ chốt', ''),
  ('Người kiểm đã mở file kiểm lại và ký', '')]),
}


def cell(pg, x, y, w, s, f='ar'):
    if M.FO[f].text_length(s, fontsize=SZ) > w - 8: SMALL.append(s)
    txt(pg, x + 4, y, s, f, SZ, maxw=w - 8, minsz=6.5)


def head(pg, x, y):
    """dong tieu de cot, tra ve y moi"""
    pg.draw_rect(fitz.Rect(x, y, x + sum(CW), y + RH), color=G, fill=G, width=0.6)
    xx = x
    for w, s in zip(CW, ('TT', 'VIỆC PHẢI LÀM', 'VÍ DỤ / LƯU Ý', 'DỰNG', 'KIỂM')):
        txt(pg, xx + w / 2, y + RH - 6, s, 'arb', 8.2, al='c', col=(1, 1, 1)); xx += w
    return y + RH


def sec(pg, x, y, n):
    title, items = SECS[n]
    W = sum(CW)
    pg.draw_rect(fitz.Rect(x, y, x + W, y + RH), color=G, fill=BAND, width=0.6)
    txt(pg, x + 6, y + RH - 7, '%d. %s' % (n, title), 'avob', 10.2)
    txt(pg, x + W - 6, y + RH - 6, '%d việc' % len(items), 'ar', 7.6, al='r', col=GR)
    y += RH
    for i, (a, b) in enumerate(items, 1):
        pg.draw_rect(fitz.Rect(x, y, x + W, y + RH), color=GR, width=0.4)
        xx = x
        for w in CW[:-1]:
            xx += w; pg.draw_line((xx, y), (xx, y + RH), color=GR, width=0.4)
        by = y + RH - 8
        txt(pg, x + CW[0] / 2, by, '%d.%d' % (n, i), 'ar', 7.6, al='c', col=GR)
        cell(pg, x + CW[0], by, CW[1], a, 'arb')
        cell(pg, x + CW[0] + CW[1], by, CW[2], b)
        for k in (3, 4):                                   # o tich
            cx = x + sum(CW[:k]) + CW[k] / 2
            pg.draw_rect(fitz.Rect(cx - 5.5, y + RH / 2 - 5.5, cx + 5.5, y + RH / 2 + 5.5), color=G, width=0.8)
        y += RH
    return y + 9


def field(pg, x, y, lab, w):
    txt(pg, x, y, lab, 'arb', 9)
    x0 = x + M.FO['arb'].text_length(lab + ' ', fontsize=9)
    pg.draw_line((x0, y + 2), (x + w - 12, y + 2), color=GR, width=0.5)
    return x + w


M.doc = fitz.open(); doc = M.doc


def page(n, code, small, big):
    M.LOC = 'CHUẨN HOÁ MODEL TRƯỚC KHI CHẠY HỒ SƠ  ›  TỜ %d/2' % n
    pg = M.newpage(); M.frame(pg, n, code, small, big, 'KHÔNG TỶ LỆ'); return pg


X1, X2 = 50, 625
# ================= TRANG 1
pg = page(1, 'HOT-QT-CH-01', 'BẢNG TÍCH - FILE, TAG, CỬA', 'CHUẨN HOÁ MODEL - 1')
x = X1
for lab, w in (('Công trình:', 230), ('File:', 300), ('Người dựng:', 200), ('Người kiểm:', 200), ('Ngày:', 170)):
    x = field(pg, x, 58, lab, w)
txt(pg, X1, 76, 'Người dựng model tích cột DỰNG trước khi giao file; người chạy hồ sơ tích cột KIỂM khi nhận.  Ghi  V = đạt  ·  X = chưa đạt  ·  gạch ngang = công trình không có.', 'ar', 8.8)
Y0 = 90
y = head(pg, X1, Y0); y = sec(pg, X1, y, 1); y = sec(pg, X1, y, 2)
y = head(pg, X2, Y0); y = sec(pg, X2, y, 3); y = sec(pg, X2, y, 4)
txt(pg, X2, y + 8, 'Vì sao phải làm: hồ sơ đọc thẳng từ model (tên khối, tag, vật liệu, kích thước).', 'ar', 8.6, col=GR)
txt(pg, X2, y + 20, 'Sai tên hoặc sai tag thì bản vẽ thiếu hình, bảng thống kê đếm sai.', 'ar', 8.6, col=GR)

# ================= TRANG 2
pg = page(2, 'HOT-QT-CH-02', 'BẢNG TÍCH - NT, VL, MEP', 'CHUẨN HOÁ MODEL - 2')
Y0 = 58
y = head(pg, X1, Y0); y = sec(pg, X1, y, 5); y = sec(pg, X1, y, 6); y = sec(pg, X1, y, 7)
y = head(pg, X2, Y0); y = sec(pg, X2, y, 8); y = sec(pg, X2, y, 9); y = sec(pg, X2, y, 10)
# o ghi chu + ky
W = sum(CW); y += 4
pg.draw_rect(fitz.Rect(X2, y, X2 + W, y + 96), color=G, width=0.6)
txt(pg, X2 + 6, y + 14, 'CÁC CHỖ CÒN CHỜ CHỐT / THAY ĐỔI SO VỚI BẢN TRƯỚC', 'arb', 8.6)
for k in range(1, 5): pg.draw_line((X2 + 6, y + 14 + k * 19), (X2 + W - 6, y + 14 + k * 19), color=GR, width=0.4)
y += 106
h = 62
for k, lab in enumerate(('NGƯỜI DỰNG MODEL', 'NGƯỜI KIỂM', 'KẾT LUẬN')):
    x0 = X2 + k * W / 3
    pg.draw_rect(fitz.Rect(x0, y, x0 + W / 3, y + h), color=G, width=0.6)
    txt(pg, x0 + W / 6, y + 13, lab, 'arb', 8.6, al='c')
txt(pg, X2 + W * 5 / 6, y + 36, 'ĐẠT   /   KHÔNG ĐẠT', 'ar', 9.5, al='c')
txt(pg, X2 + W / 6, y + h - 6, 'ký, ghi tên, ngày', 'ar', 7.4, al='c', col=GR)
txt(pg, X2 + W / 2, y + h - 6, 'ký, ghi tên, ngày', 'ar', 7.4, al='c', col=GR)
txt(pg, X2 + W * 5 / 6, y + h - 6, 'khoanh một ô', 'ar', 7.4, al='c', col=GR)

doc.set_toc([[1, 'HOT-QT-CH-01 Bảng tích: file - tag - khối - cửa', 1], [1, 'HOT-QT-CH-02 Bảng tích: nội thất - vật liệu - kết cấu - MEP - giao file', 2]])
out = os.path.join(HERE, '..', 'HOT - CHUAN HOA MODEL TRUOC KHI CHAY HO SO - A3.pdf')
doc.save(out, garbage=3, deflate=True)
print('ok', sum(len(v[1]) for v in SECS.values()), 'viec; thu nho chu:', SMALL)
