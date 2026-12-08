# encoding: utf-8
# "Chuan hoa model truoc khi chay ho so" - BAN 3 (08/12/2026)
# To 1 = BANG THONG TIN DU AN (dien truoc). To 2, 3 = BANG TICH, tu nap theo thong tin du an
# (so tang -> ten tag, component cua; phong -> ma phong, ma noi that; muc cong trinh khong co -> tu loai).
#
#   python mk_chuanhoa.py                 -> Excel mau trong + PDF mau trong (de in, dien tay)
#   python mk_chuanhoa.py "<file>.xlsx"   -> doc sheet THONG TIN da dien, ra PDF da nap san, dat canh file do
#
# Excel: sheet THONG TIN (chi dien o vang) + sheet BANG TICH (cong thuc tu nap, tich V / X / -).
# Chay: uv run --no-project --with pymupdf --with pillow --with openpyxl python mk_chuanhoa.py
import sys, os; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import mk_pdf as M, pymupdf as fitz
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule

BAN = 'BẢN 3 (08/12/2026)'
ORD = ['1ST', '2ND', '3RD', '4TH', '5TH', '6TH']
NF, NR = 6, 16                           # so dong tang, so dong phong
T = "'THONG TIN'!"

# ---------------------------------------------------------------- o nhap cua sheet THONG TIN
CHUNG = [  # (khoa, nhan, goi y)
 ('ten', 'Tên công trình', ''),
 ('prj', 'Mã công trình', 'viết tắt, VD ABC'),
 ('hm', 'Hạng mục', 'VD Nhà chính, Cabin'),
 ('mahm', 'Mã hạng mục (2 chữ)', 'dùng trong mã tờ, VD CB'),
 ('file', 'Tên file SketchUp', 'NGÀY - CÔNG TRÌNH - SỐ BẢN.skp'),
 ('ban', 'Số bản', 'VD 20.2'),
 ('ngay', 'Ngày gửi', ''),
 ('dung', 'Người dựng model', ''),
 ('kiem', 'Người kiểm / chạy hồ sơ', ''),
 ('modun', 'Mô-đun kích thước (mm)', 'VD 150'),
 ('sotang', 'Số tầng (không kể mái, hầm)', '1 đến 6'),
]
R_CHUNG = 4                              # dong dau cua CHUNG, cot C
R_TANG = R_CHUNG + len(CHUNG) + 3        # dong dau bang tang (18)
CO = [
 ('thep', 'Khung thép'),
 ('betong', 'Bê tông (móng, đà kiềng, dầm)'),
 ('nt', 'Nội thất'),
 ('dien', 'Điện - đèn'),
 ('nuoc', 'Nước'),
 ('co', 'Máy lạnh / thông gió'),
 ('plugin', 'Cửa dựng bằng plugin'),
 ('d5', 'Khai 5D+'),
 ('ham', 'Tầng hầm'),
]
R_CO = R_TANG + NF + 3                   # 27
R_PH = R_CO + len(CO) + 3                # 39
CELL = {k: 'C%d' % (R_CHUNG + i) for i, (k, _, _) in enumerate(CHUNG)}
CELL.update({k: 'C%d' % (R_CO + i) for i, (k, _) in enumerate(CO)})


def join_f(col, r0, n, sep, tail=''):
    """cong thuc Excel noi cac o khong rong trong 1 cot (khong dung TEXTJOIN)"""
    s = '%s%s%d' % (T, col, r0)
    for r in range(r0 + 1, r0 + n):
        s += '&IF(%s%s%d<>"","%s"&%s%s%d,"")' % (T, col, r, sep, T, col, r)
    return s + ('&"%s"' % tail if tail else '')


def F(k): return T + CELL[k]


# ---------------------------------------------------------------- noi dung bang tich
# (phan, ten muc, [(viec, vi du chung, khoa noi dung theo cong trinh hoac None, khoa ap dung hoac None)])
P1 = 'PHẦN I - QUY TẮC (model phải đúng)'
P2 = 'PHẦN II - CÔNG VIỆC DỌN FILE (làm theo thứ tự)'
SECS = [
 (P1, 'TAG (quy tắc tag HOT)', [
  ('Tag nào cũng có số', 'Tag không số là lỗi', None, None),
  ('Tag gắn cho group / component', 'Mặt, cạnh bên trong để Untagged', None, None),
  ('Đủ các tag luôn có, rỗng vẫn giữ', '000-099, 100-152, 160, 162, 164, 900+', 'tagco', None),
  ('Không có khối Untagged ở cấp ngoài', 'Khối Untagged không được đếm', None, None),
  ('Không đổi tên, không gộp tag đã chốt', 'Cần thêm: lấy số kế tiếp, báo lại', None, None),
  ('Chữ, kích thước ở 991 - NOTES', 'Người 995 · xe 998 · cây 999', None, None)]),
 (P1, 'CẤU TRÚC KHỐI', [
  ('Mỗi tầng một component ở tag 0X0', '010 - 1ST · 020 - 2ND · mái 100 - ROOF', 'tagtang', None),
  ('Tầng hầm ở tag 009B - BASEMENT', '', None, 'ham'),
  ('Cơ điện nằm ngoài khối tầng', 'Đèn, công tắc, ổ cắm, ống nước', None, None),
  ('Mặt trước quay ra ngoài', 'Vật liệu gán ở mặt trước', None, None),
  ('±0,000 = mặt sàn hoàn thiện tầng 1', 'Sàn, trần, mái đúng cao độ thật', 'caodo', None),
  ('Kích thước tròn theo mô-đun', '25, 50, 150…', 'modun', None)]),
 (P1, 'TƯỜNG', [
  ('Tường mỗi tầng gom 1 group, ở tag tường tầng', '015 - 1ST wall · 025 - 2ND wall', 'tuong', None),
  ('Mỗi bức tường bên trong là một group riêng', 'Không để mặt, cạnh rời', None, None),
  ('Từng bức tường gắn tag theo hướng', '004 LEFT · 005 RIGHT · 006 FRONT · 007 BACK', None, None),
  ('Tường không thuộc 4 mặt kia: 008 - MID', '006 - FRONT chỉ chứa tường mặt tiền', None, None)]),
 (P1, 'CỬA', [
  ('Mỗi tầng gom cửa vào 1 component, tag 160', '1ST DOOR WINDOW, 2ND DOOR WINDOW', 'cua', None),
  ('Từng bộ cửa: 161 cửa đi hoặc 163 cửa sổ', 'Bậu trên 150 mm, vách kính: 163', None, None),
  ('Tên bộ cửa đúng mẫu', 'CỬA ĐI - Lùa - Hệ 93 - 2100x2250', None, None),
  ('Số trong tên khớp kích thước thật', 'Đổi cửa thì đổi luôn tên', None, None),
  ('Ký hiệu 2D ở 162 / 164', 'Không vẽ lẫn vào khối 3D', None, None)]),
 (P1, 'NỘI THẤT', [
  ('Mỗi món một component ở 150 - FURNITURE', 'Không ở 150 = bị hatch như tường', None, 'nt'),
  ('Tên món kết thúc bằng mã món', 'F1-BR-FUR01 (dùng dấu gạch)', 'mamon', 'nt'),
  ('Không trùng mã; mã khớp bảng thống kê', 'Thêm món: lấy số kế tiếp', 'tongmon', 'nt'),
  ('Mỗi cánh, ngăn kéo có tag 151 hoặc 152', '151 đóng · 152 mở', None, 'nt'),
  ('Đồ mua ở 153, rèm ở 155', 'Nệm, gối, đồ trang trí', None, 'nt'),
  ('Thiết bị bếp, vệ sinh có tên thật', 'Không để Component#12', None, 'nt')]),
 (P1, 'VẬT LIỆU', [
  ('Tên vật liệu là tên thật', 'Không để Material1, Color A05', None, None),
  ('Một vật liệu thật = một tên', '', None, None),
  ('Gán vào mặt trước, không gán cả group', '', None, None),
  ('Nhịp gỗ, mạch gạch dựng bằng hình khối', 'Khi cần ghi kích thước', None, None)]),
 (P1, 'KẾT CẤU', [
  ('Thép: tag ở từng thanh, chia theo tiết diện', '321 khung chính · 331-334 khung phụ', None, 'thep'),
  ('Móng 300-319, đà kiềng 313, dầm 003', 'Mỗi móng một khối riêng', None, 'betong'),
  ('Xương mái ở 102, hoàn thiện mái ở 101', '', None, None)]),
 (P1, 'ĐIỆN - ĐÈN - NƯỚC', [
  ('Mỗi loại thiết bị một tag riêng', 'Đèn 170.x · cơ điện 181-189', None, 'mep'),
  ('Tên component là tên thiết bị', 'DOWNLIGHT 3W, DOUBLE SOCKET', None, 'mep'),
  ('Bộ công tắc: hộp âm + mặt nạ + n nhân', '1 chiều: 2 nét chụm · 2 chiều: dấu X', None, 'dien'),
  ('Tia sáng đèn: không vẽ hoặc gom tag riêng', 'Để tắt được khi xuất bản vẽ', None, 'dien'),
  ('Ống nước: mỗi loại ống một tag', 'Cấp lạnh, cấp nóng, thoát', None, 'nuoc'),
  ('Máy lạnh, quạt hút có tên thiết bị', 'INDOOR UNIT 1.5…', None, 'co'),
  ('Thiết bị đặt đủ từng tầng, đúng cao độ', '', None, 'mep')]),
 (P1, 'TRỤC - PHÒNG - 5D+', [
  ('Trục ở 201 - Axis, mỗi tầng một group', 'Trục biên: mặt ngoài tường bao', 'truc', None),
  ('Mỗi phòng một khối ở 210, tên là mã phòng', 'LR, KD, BR, WC…', 'phong', None),
  ('Classification theo bảng ghép 5D+', 'Xem quy tắc tag', None, 'd5'),
  ('Levels: cao độ tương đối so với tầng gốc', '', None, 'd5')]),
 (P2, 'TRƯỚC KHI DỌN', [
  ('Lưu thành bản mới, không ghi đè bản đã gửi', 'NGÀY - CÔNG TRÌNH - SỐ BẢN.skp', 'file', None),
  ('Ghi 3-5 dòng thay đổi so với bản trước', 'Thêm, bớt, dời gì', None, None)]),
 (P2, 'DỌN FILE', [
  ('Dời vật để tạm ra xa nhà', 'Bảng mẫu nội thất, bản tách tầng', None, None),
  ('Xoá khối ẩn, lưới CAD nặng', '', None, None),
  ('Xoá khối trùng vị trí', 'Copy dư = đếm gấp đôi', None, None),
  ('Gộp tag không số, tag CAD, tag plugin', 'Về tag có số hoặc Untagged', None, None),
  ('Sửa tên tag sai: đổi tên, không tạo mới', 'SketchUp không phân biệt hoa thường', None, None),
  ('Gắn tag cho khối còn Untagged', 'Nhất là cửa, thanh thép', None, None),
  ('Gom tường từng tầng, gắn tag hướng', 'Theo mục 3', None, None),
  ('Cửa dựng bằng plugin: đặt lại tên + tag', 'Không thì mất khỏi bảng cửa', None, 'plugin'),
  ('Khối dùng chung mà khác: Make Unique', 'Sửa một bên sẽ đổi cả bên kia', None, None),
  ('Đổi tên vật liệu, thiết bị còn tên mặc định', 'Material1, Component#12', None, None),
  ('Giảm texture xuống không quá 2K', '', None, None),
  ('Tắt bóng đổ, hiệu ứng chuyển scene', '', None, None),
  ('Purge', 'Làm sau cùng', None, None),
  ('Sau Purge: tạo lại tag luôn có bị mất', 'Purge xoá tag rỗng', 'tagco', None)]),
 (P2, 'LƯU VÀ GIAO FILE', [
  ('Thoát hết chế độ sửa group', 'Click ra ngoài rồi mới Ctrl+S', None, None),
  ('Bật lại các thư mục tag', 'Thư mục tắt = mất cả nhóm cửa, đèn…', None, None),
  ('Soát lại Phần I, không còn ô X', 'Còn X thì chưa giao', None, None),
  ('Ghi các chỗ còn chờ chốt', '', None, None),
  ('Người kiểm mở file kiểm lại và ký', '', None, None)]),
]

# cong thuc Excel cho cot "THEO CONG TRINH NAY"
FX = {
 'file': '=IF({f}="","",{f})'.format(f=F('file')),
 'ban': '=IF({b}="","","Bản này: "&{b})'.format(b=F('ban')),
 'tagco': '=IF({n}="","","000-0"&{n}&"9"&IF({h}="Có", ", 009B","")&", 100-152, 160, 162, 164, 900+")'.format(n=F('sotang'), h=F('ham')),
 'tagtang': '=IF(%s="","",%s)' % (F('sotang'), join_f('D', R_TANG, NF, ' · ', ' · 100 - ROOF')),
 'caodo': '=IF(%sF%d="","",%s)' % (T, R_TANG, join_f('G', R_TANG, NF, ' · ')),
 'tuong': '=IF(%s="","",%s)' % (F('sotang'), join_f('H', R_TANG, NF, ' · ')),
 'modun': '=IF({m}="","","Bội số của "&{m}&" mm")'.format(m=F('modun')),
 'cua': '=IF(%s="","",%s)' % (F('sotang'), join_f('E', R_TANG, NF, ', ')),
 'mamon': '=IF(%sG%d="","",%sG%d)' % (T, R_PH, T, R_PH),
 'tongmon': '=IF(%sF%d=0,"","Tổng "&%sF%d&" món theo bảng phòng")' % (T, R_PH + NR, T, R_PH + NR),
 'truc': '=IF({n}="","",{n}&" group, mỗi tầng một")'.format(n=F('sotang')),
 'phong': '=IF(%sD%d="","",%s)' % (T, R_PH, join_f('D', R_PH, NR, ', ')),
}


def ap_fx(k):
    if k is None: return 'Có'
    if k == 'mep': return '=IF(AND(%s="Không",%s="Không",%s="Không"),"Không","Có")' % (F('dien'), F('nuoc'), F('co'))
    return '=IF(%s="Không","Không","Có")' % F(k)


# ---------------------------------------------------------------- doc thong tin da dien (cho PDF)
def read_info(path):
    ws = load_workbook(path, data_only=False)['THONG TIN']
    v = lambda a: ws[a].value if ws[a].value is not None else ''
    info = {k: v(c) for k, c in CELL.items()}
    info['caodo'] = [str(v('F%d' % (R_TANG + i))) for i in range(NF)]
    info['phong'] = [(str(v('C%d' % r)), str(v('D%d' % r)), str(v('E%d' % r)), v('F%d' % r)) for r in range(R_PH, R_PH + NR)]
    return info


def ntang(info):
    try: return max(0, min(NF, int(info.get('sotang') or 0)))
    except (TypeError, ValueError): return 0


def dyn(info):
    """noi dung theo cong trinh, tinh giong cong thuc Excel"""
    if not info: return {}
    n = ntang(info); d = {}
    if info['file']: d['file'] = str(info['file'])
    if info['ban']: d['ban'] = 'Bản này: %s' % info['ban']
    if info['modun']: d['modun'] = 'Bội số của %s mm' % info['modun']
    if n:
        d['tagco'] = '000-0%d9%s, 100-152, 160, 162, 164, 900+' % (n, ', 009B' if info['ham'] == 'Có' else '')
        d['tagtang'] = ' · '.join('0%d0 - %s' % (i + 1, ORD[i]) for i in range(n)) + ' · 100 - ROOF'
        d['cua'] = ', '.join('%s DOOR WINDOW' % ORD[i] for i in range(n))
        d['tuong'] = ' · '.join('0%d5 - %s wall' % (i + 1, ORD[i]) for i in range(n))
        d['truc'] = '%d group, mỗi tầng một' % n
        cd = ['F%d %s' % (i + 1, c) for i, c in enumerate(info['caodo'][:n]) if c]
        if cd and info['caodo'][0]: d['caodo'] = ' · '.join(cd)
    ph = [p for p in info['phong'] if p[1]]
    if ph and info['phong'][0][1]: d['phong'] = ', '.join(p[1] for p in ph)
    p0 = info['phong'][0]
    if p0[1] and p0[3]: d['mamon'] = mamon(p0)
    tong = sum(int(p[3] or 0) for p in ph)
    if tong: d['tongmon'] = 'Tổng %d món theo bảng phòng' % tong
    return d


def mamon(p):
    k = int(p[3] or 0)
    if not (p[1] and k > 0): return ''
    return '%s-%s-FUR01' % (p[0], p[1]) + (' → FUR%02d' % k if k > 1 else '')


def apdung(info, k):
    if not info or k is None: return True
    if k == 'mep': return not all(info[x] == 'Không' for x in ('dien', 'nuoc', 'co'))
    return info[k] != 'Không'


# ================================================================= EXCEL
F0 = 'Arial'
thin = Side(style='thin', color='A6A6A6'); BD = Border(left=thin, right=thin, top=thin, bottom=thin)
VANG = PatternFill('solid', fgColor='FFF2CC'); DEN = PatternFill('solid', fgColor='262626'); XAM = PatternFill('solid', fgColor='E7E6E6')


def st(c, bold=False, fill=None, color='000000', sz=10, al='left', wrap=True):
    c.font = Font(name=F0, bold=bold, size=sz, color=color); c.border = BD
    c.alignment = Alignment(horizontal=al, vertical='center', wrap_text=wrap)
    if fill: c.fill = fill


def hdr(ws, r, cols, vals):
    for c, v in zip(cols, vals):
        ws[c + str(r)] = v; st(ws[c + str(r)], True, DEN, 'FFFFFF', 9, 'center')


def excel(path):
    wb = Workbook(); ws = wb.active; ws.title = 'THONG TIN'
    ws['B1'] = 'THÔNG TIN DỰ ÁN - ĐIỀN TRƯỚC KHI CHUẨN HOÁ MODEL'; ws['B1'].font = Font(name=F0, bold=True, size=14)
    ws['B2'] = 'Chỉ điền ô tô vàng. Các ô còn lại và sheet BANG TICH tự nạp theo.  ' + BAN; ws['B2'].font = Font(name=F0, size=9, color='7F7F7F')
    hdr(ws, R_CHUNG - 1, 'BCD', ['A. THÔNG TIN CHUNG', 'ĐIỀN', 'GỢI Ý'])
    for i, (k, lab, goi) in enumerate(CHUNG):
        r = R_CHUNG + i
        ws['B%d' % r] = lab; st(ws['B%d' % r], True)
        st(ws['C%d' % r], fill=VANG); ws['D%d' % r] = goi; st(ws['D%d' % r], color='7F7F7F', sz=9)
    dv = DataValidation(type='whole', operator='between', formula1='1', formula2=str(NF), allow_blank=True)
    ws.add_data_validation(dv); dv.add(CELL['sotang'])
    # tang
    hdr(ws, R_TANG - 1, 'BCDEFGH', ['B. TẦNG', 'MÃ TẦNG', 'TAG CỦA TẦNG', 'COMPONENT CỬA', 'CAO ĐỘ SÀN HOÀN THIỆN (điền)', 'GHÉP', 'TAG TƯỜNG'])
    for i in range(NF):
        r = R_TANG + i; c = '%d<=%s' % (i + 1, '$C$%d' % (R_CHUNG + len(CHUNG) - 1))
        ws['B%d' % r] = 'Tầng %d' % (i + 1)
        ws['C%d' % r] = '=IF(%s,"F%d","")' % (c, i + 1)
        ws['D%d' % r] = '=IF(%s,"0%d0 - %s","")' % (c, i + 1, ORD[i])
        ws['E%d' % r] = '=IF(%s,"%s DOOR WINDOW","")' % (c, ORD[i])
        ws['G%d' % r] = '=IF(AND(%s,F%d<>""),"F%d "&F%d,"")' % (c, r, i + 1, r)
        ws['H%d' % r] = '=IF(%s,"0%d5 - %s wall","")' % (c, i + 1, ORD[i])
        for col in 'BCDEGH': st(ws[col + str(r)], col == 'B')
        st(ws['F%d' % r], fill=VANG); ws['G%d' % r].font = Font(name=F0, size=9, color='7F7F7F')
    # co gi
    hdr(ws, R_CO - 1, 'BCD', ['C. CÔNG TRÌNH CÓ GÌ', 'CÓ / KHÔNG', 'GHI CHÚ'])
    dv2 = DataValidation(type='list', formula1='"Có,Không"', allow_blank=True); ws.add_data_validation(dv2)
    for i, (k, lab) in enumerate(CO):
        r = R_CO + i
        ws['B%d' % r] = lab; st(ws['B%d' % r], True); st(ws['C%d' % r], fill=VANG, al='center'); st(ws['D%d' % r])
        dv2.add('C%d' % r)
    ws['D%d' % R_CO] = 'Chọn "Không" thì các việc liên quan trong bảng tích tự loại'; ws['D%d' % R_CO].font = Font(name=F0, size=9, color='7F7F7F')
    # phong
    hdr(ws, R_PH - 1, 'BCDEFG', ['D. PHÒNG', 'TẦNG (F1…)', 'MÃ PHÒNG (2 chữ)', 'TÊN PHÒNG', 'SỐ MÓN NỘI THẤT', 'MÃ MÓN (tự ra)'])
    for i in range(NR):
        r = R_PH + i
        ws['B%d' % r] = i + 1; st(ws['B%d' % r], al='center')
        for col in 'CDEF': st(ws[col + str(r)], fill=VANG, al='center' if col != 'E' else 'left')
        ws['G%d' % r] = '=IF(AND(D{r}<>"",N(F{r})>0),C{r}&"-"&D{r}&"-FUR01"&IF(F{r}>1," → FUR"&TEXT(F{r},"00"),""),"")'.format(r=r)
        st(ws['G%d' % r])
    r = R_PH + NR
    ws['E%d' % r] = 'Tổng số món'; st(ws['E%d' % r], True, al='right'); ws['F%d' % r] = '=SUM(F%d:F%d)' % (R_PH, r - 1); st(ws['F%d' % r], True, al='center')
    for col, w in zip('ABCDEFGH', (2, 34, 30, 32, 30, 28, 30, 22)): ws.column_dimensions[col].width = w
    ws.freeze_panes = 'A3'

    # ---- BANG TICH
    wt = wb.create_sheet('BANG TICH')
    wt['A1'] = 'BẢNG TÍCH - CHUẨN HOÁ MODEL TRƯỚC KHI CHẠY HỒ SƠ'; wt['A1'].font = Font(name=F0, bold=True, size=14)
    wt['A2'] = '="Công trình: "&{a}&"   ·   Hạng mục: "&{b}&"   ·   File: "&{c}&"   ·   Ngày: "&TEXT({d},"dd/mm/yyyy")'.format(a=F('ten'), b=F('hm'), c=F('file'), d=F('ngay'))
    wt['A3'] = '="Người dựng: "&{a}&"   ·   Người kiểm: "&{b}'.format(a=F('dung'), b=F('kiem'))
    wt['A4'] = 'Người dựng tích cột DỰNG trước khi giao file; người chạy hồ sơ tích cột KIỂM khi nhận.  V = đạt · X = chưa đạt · - = không có.  Dòng xám: công trình này không áp dụng.'
    for a in ('A2', 'A3'): wt[a].font = Font(name=F0, size=10, bold=True)
    wt['A4'].font = Font(name=F0, size=9, color='7F7F7F')
    R0 = 8
    hdr(wt, R0 - 1, 'ABCDEFG', ['TT', 'QUY TẮC / CÔNG VIỆC', 'VÍ DỤ / LƯU Ý', 'THEO CÔNG TRÌNH NÀY', 'ÁP DỤNG', 'DỰNG', 'KIỂM'])
    dv3 = DataValidation(type='list', formula1='"V,X,-"', allow_blank=True); wt.add_data_validation(dv3)
    r = R0; pcur = None
    for n, (part, title, items) in enumerate(SECS, 1):
        if part != pcur:
            pcur = part; wt['A%d' % r] = part; wt.merge_cells('A%d:G%d' % (r, r)); st(wt['A%d' % r], True, DEN, 'FFFFFF', 11)
            wt.row_dimensions[r].height = 24; r += 1
        wt['A%d' % r] = '%d. %s' % (n, title); wt.merge_cells('A%d:G%d' % (r, r)); st(wt['A%d' % r], True, XAM, sz=11)
        for col in 'BCDEFG': wt[col + str(r)].border = BD
        r += 1
        for i, (a, b, dk, ak) in enumerate(items, 1):
            wt['A%d' % r] = '%d.%d' % (n, i); st(wt['A%d' % r], al='center', sz=9, color='7F7F7F')
            wt['B%d' % r] = a; st(wt['B%d' % r], True)
            wt['C%d' % r] = b; st(wt['C%d' % r], sz=9)
            wt['D%d' % r] = FX[dk] if dk else ''; st(wt['D%d' % r], sz=9)
            wt['E%d' % r] = ap_fx(ak); st(wt['E%d' % r], al='center', sz=9)
            for col in 'FG': st(wt[col + str(r)], True, al='center', sz=12); dv3.add(col + str(r))
            wt.row_dimensions[r].height = 22
            r += 1
    last = r - 1; rg = lambda c: '$%s$%d:$%s$%d' % (c, R0, c, last)
    ap = 'COUNTIF(%s,"Có")' % rg('E')
    wt['A5'] = ('="Áp dụng "&{ap}&" việc   ·   DỰNG: đạt "&COUNTIFS({e},"Có",{f},"V")&", chưa đạt "&COUNTIFS({e},"Có",{f},"X")'
                '&"   ·   KIỂM: đạt "&COUNTIFS({e},"Có",{g},"V")&", chưa đạt "&COUNTIFS({e},"Có",{g},"X")').format(ap=ap, e=rg('E'), f=rg('F'), g=rg('G'))
    wt['A6'] = ('="KẾT LUẬN: "&IF(COUNTIFS({e},"Có",{g},"X")>0,"KHÔNG ĐẠT - còn việc tích X",'
                'IF(COUNTIFS({e},"Có",{g},"V")+COUNTIFS({e},"Có",{g},"-")={ap},"ĐẠT","CHƯA KIỂM XONG"))').format(ap=ap, e=rg('E'), g=rg('G'))
    wt['A5'].font = Font(name=F0, size=10); wt['A6'].font = Font(name=F0, size=12, bold=True)
    area = 'A%d:G%d' % (R0, last)
    wt.conditional_formatting.add(area, FormulaRule(formula=['$E%d="Không"' % R0], font=Font(name=F0, color='BFBFBF', strike=True)))
    wt.conditional_formatting.add('F%d:G%d' % (R0, last), FormulaRule(formula=['F%d="X"' % R0], fill=PatternFill('solid', bgColor='F8CBAD')))
    wt.conditional_formatting.add('F%d:G%d' % (R0, last), FormulaRule(formula=['F%d="V"' % R0], fill=PatternFill('solid', bgColor='C6E0B4')))
    for col, w in zip('ABCDEFG', (6, 44, 38, 52, 10, 9, 9)): wt.column_dimensions[col].width = w
    wt.freeze_panes = 'A%d' % R0
    wt.page_setup.orientation = 'landscape'; wt.page_setup.paperSize = 9; wt.page_setup.fitToWidth = 1; wt.page_setup.fitToHeight = 0
    wt.sheet_properties.pageSetUpPr.fitToPage = True; wt.print_title_rows = '%d:%d' % (R0 - 1, R0 - 1)
    wb.save(path)


# ================================================================= PDF
txt = M.txt; G = M.G; GR = M.GR
NHAT = (0.74, 0.74, 0.74); BAND = (0.90, 0.90, 0.90)
SZ = 9.6; RH = 20
CW = (24, 222, 199, 40, 40)
X1, X2 = 50, 625; WW = 525


def grid(pg, x, y, ws, rows, rh=21, head=None, bold0=True, sz=9.4):
    """bang don gian: head = dong tieu de den; rows = list dong, moi o la chuoi"""
    if head:
        pg.draw_rect(fitz.Rect(x, y, x + sum(ws), y + rh), color=G, fill=G, width=0.6)
        xx = x
        for w, s in zip(ws, head): txt(pg, xx + 5, y + rh - 7, s, 'arb', 8.2, col=(1, 1, 1), maxw=w - 8); xx += w
        y += rh
    for row in rows:
        pg.draw_rect(fitz.Rect(x, y, x + sum(ws), y + rh), color=GR, width=0.4)
        xx = x
        for k, (w, s) in enumerate(zip(ws, row)):
            if k: pg.draw_line((xx, y), (xx, y + rh), color=GR, width=0.4)
            if s == '[]':                                   # 2 o Co / Khong
                for j, lab in enumerate(('Có', 'Không')):
                    bx = xx + 10 + j * 58
                    pg.draw_rect(fitz.Rect(bx, y + rh / 2 - 5, bx + 10, y + rh / 2 + 5), color=G, width=0.8); txt(pg, bx + 15, y + rh - 7, lab, 'ar', sz)
            elif s.startswith('[x]'):
                txt(pg, xx + 5, y + rh - 7, s[3:], 'arb', sz)
            elif s:
                txt(pg, xx + 5, y + rh - 7, s, 'arb' if (k == 0 and bold0) else 'ar', sz, maxw=w - 8, minsz=6.5)
            xx += w
        y += rh
    return y + 12


def page(n, tot, code, small, big):
    M.LOC = 'CHUẨN HOÁ MODEL TRƯỚC KHI CHẠY HỒ SƠ  ›  TỜ %d/%d' % (n, tot)
    pg = M.newpage(); M.frame(pg, n, code, small, big, 'KHÔNG TỶ LỆ'); return pg


def to_thongtin(info):
    pg = page(1, 3, 'HOT-QT-CH-01', 'THÔNG TIN DỰ ÁN', 'CHUẨN HOÁ MODEL - 1')
    txt(pg, X1, 56, 'THÔNG TIN DỰ ÁN - ĐIỀN TRƯỚC', 'avob', 13)
    txt(pg, X1, 72, 'Điền bảng này trước. Bảng tích ở tờ 2 và 3 lấy theo thông tin ở đây: tag từng tầng, tag tường, component cửa, mã phòng, mã nội thất; việc nào công trình không có thì loại.', 'ar', 8.8)
    g = lambda k: str(info[k]) if info and info[k] != '' else ''
    if info and hasattr(info['ngay'], 'strftime'): info = dict(info, ngay=info['ngay'].strftime('%d/%m/%Y'))
    y = grid(pg, X1, 88, (190, 335), [(lab, g(k) if info else '') for k, lab, _ in CHUNG], head=('A. THÔNG TIN CHUNG', 'ĐIỀN' if not info else ''))
    rows = []
    for k, lab in CO:
        v = g(k)
        rows.append((lab, '[x]' + v if v else '[]', {'plugin': 'Có: phải đặt lại tên + tag sau khi dựng', 'ham': 'Có: thêm tag 009B'}.get(k, '')))
    y = grid(pg, X1, y, (190, 135, 200), rows, head=('C. CÔNG TRÌNH CÓ GÌ', 'CÓ / KHÔNG', 'GHI CHÚ'))
    n = ntang(info) if info else 0
    rows = []
    for i in range(NF):
        on = (not info) or i < n
        rows.append(('Tầng %d' % (i + 1), 'F%d' % (i + 1) if on else '', '0%d0 - %s' % (i + 1, ORD[i]) if on else '',
                     '%s DOOR WINDOW' % ORD[i] if on else '', info['caodo'][i] if info and on else ''))
    y = grid(pg, X2, 88, (70, 60, 110, 150, 135), rows, head=('B. TẦNG', 'MÃ', 'TAG CỦA TẦNG', 'COMPONENT CỬA', 'CAO ĐỘ SÀN HT'))
    if not info: txt(pg, X2, y - 3, 'Gạch bỏ tầng không có. Mái luôn là 100 - ROOF.', 'ar', 8, col=GR); y += 10
    rows = []
    for i in range(NR):
        p = info['phong'][i] if info else ('', '', '', '')
        rows.append((str(i + 1), p[0], p[1], p[2], str(p[3]) if p[3] != '' else '', mamon(p) if info else ''))
    grid(pg, X2, y, (28, 52, 70, 170, 60, 145), rows, rh=19.5, head=('D.', 'TẦNG', 'MÃ PHÒNG', 'TÊN PHÒNG', 'SỐ MÓN', 'MÃ MÓN NỘI THẤT'), bold0=False)


def head(pg, x, y, info, part):
    pg.draw_rect(fitz.Rect(x, y, x + WW, y + RH), color=G, fill=G, width=0.6)
    xx = x
    for w, s in zip(CW, ('TT', part.split(' (')[0], 'THEO CÔNG TRÌNH NÀY' if info else 'VÍ DỤ / LƯU Ý', 'DỰNG', 'KIỂM')):
        txt(pg, xx + w / 2, y + RH - 7, s, 'arb', 8.2, al='c', col=(1, 1, 1)); xx += w
    return y + RH


def sec(pg, x, y, n, info, D):
    part, title, items = SECS[n - 1]
    pg.draw_rect(fitz.Rect(x, y, x + WW, y + RH), color=G, fill=BAND, width=0.6)
    txt(pg, x + 6, y + RH - 6, '%d. %s' % (n, title), 'avob', 9.8)
    y += RH
    for i, (a, b, dk, ak) in enumerate(items, 1):
        on = apdung(info, ak); col = G if on else NHAT
        pg.draw_rect(fitz.Rect(x, y, x + WW, y + RH), color=GR, width=0.4)
        xx = x
        for w in CW[:-1]:
            xx += w; pg.draw_line((xx, y), (xx, y + RH), color=GR, width=0.4)
        by = y + RH - 6.5
        txt(pg, x + CW[0] / 2, by, '%d.%d' % (n, i), 'ar', 7.6, al='c', col=GR)
        txt(pg, x + CW[0] + 4, by, a, 'arb', SZ, col=col, maxw=CW[1] - 8, minsz=6.5)
        s = D.get(dk, b) if on else 'Công trình này không có'
        txt(pg, x + CW[0] + CW[1] + 4, by, s, 'arb' if (on and dk in D) else 'ar', SZ, col=col, maxw=CW[2] - 8, minsz=6)
        for k in (3, 4):
            cx = x + sum(CW[:k]) + CW[k] / 2
            if on: pg.draw_rect(fitz.Rect(cx - 5.5, y + RH / 2 - 5.5, cx + 5.5, y + RH / 2 + 5.5), color=G, width=0.8)
            else: pg.draw_line((cx - 5, y + RH / 2), (cx + 5, y + RH / 2), color=NHAT, width=1)
        y += RH
    return y + 7


def pdf(out, info=None):
    M.SUBLINE = 'QUY ĐỊNH NỘI BỘ HOT - %s - THÔNG TIN DỰ ÁN + BẢNG TÍCH' % BAN
    M.doc = fitz.open(); doc = M.doc
    D = dyn(info)
    to_thongtin(info)
    tieu = ''
    if info: tieu = '%s - %s - %s' % (info['ten'], info['hm'], info['file'])
    for no, (L, R_) in enumerate((((1, 2, 3), (4, 5, 6)), ((7, 8, 9), (10, 11, 12))), 2):
        pg = page(no, 3, 'HOT-QT-CH-%02d' % no, 'BẢNG TÍCH - ' + ('QUY TẮC 1-6' if no == 2 else 'DỌN FILE'), 'CHUẨN HOÁ MODEL - %d' % no)
        txt(pg, X1, 56, 'BẢNG TÍCH' + ('  -  ' + tieu if tieu else ''), 'avob', 11.5, maxw=1090)
        txt(pg, X1, 71, 'Phần I là quy tắc model phải đúng; Phần II là việc phải làm khi dọn file, theo thứ tự.  Người dựng tích cột DỰNG, người chạy hồ sơ tích cột KIỂM.  Ghi  V = đạt  ·  X = chưa đạt  ·  gạch ngang = công trình không có.', 'ar', 8.8)
        for x, ss in ((X1, L), (X2, R_)):
            y = head(pg, x, 84, info, SECS[ss[0] - 1][0])
            for n in ss: y = sec(pg, x, y, n, info, D)
            if x == X1: yl = y
        if no == 3:
            y = yl + 6; X2_ = X1
            pg.draw_rect(fitz.Rect(X2_, y, X2_ + WW, y + 62), color=G, width=0.6)
            txt(pg, X2_ + 6, y + 14, 'CÁC CHỖ CÒN CHỜ CHỐT / THAY ĐỔI SO VỚI BẢN TRƯỚC', 'arb', 8.6)
            for k in range(1, 3): pg.draw_line((X2_ + 6, y + 16 + k * 19), (X2_ + WW - 6, y + 16 + k * 19), color=GR, width=0.4)
            y += 70; h = 54
            for k, lab in enumerate(('NGƯỜI DỰNG MODEL', 'NGƯỜI KIỂM', 'KẾT LUẬN')):
                x0 = X2_ + k * WW / 3
                pg.draw_rect(fitz.Rect(x0, y, x0 + WW / 3, y + h), color=G, width=0.6); txt(pg, x0 + WW / 6, y + 13, lab, 'arb', 8.6, al='c')
            if info:
                txt(pg, X2_ + WW / 6, y + 32, str(info['dung']), 'ar', 9.5, al='c'); txt(pg, X2_ + WW / 2, y + 32, str(info['kiem']), 'ar', 9.5, al='c')
            txt(pg, X2_ + WW * 5 / 6, y + 34, 'ĐẠT   /   KHÔNG ĐẠT', 'ar', 9.5, al='c')
            txt(pg, X2_ + WW / 6, y + h - 6, 'ký, ngày', 'ar', 7.4, al='c', col=GR); txt(pg, X2_ + WW / 2, y + h - 6, 'ký, ngày', 'ar', 7.4, al='c', col=GR)
            txt(pg, X2_ + WW * 5 / 6, y + h - 6, 'khoanh một ô', 'ar', 7.4, al='c', col=GR)
            print('  day to 3:', round(y + h))
    doc.set_toc([[1, 'HOT-QT-CH-01 Thông tin dự án', 1], [1, 'HOT-QT-CH-02 Bảng tích: quy tắc 1-6', 2],
                 [1, 'HOT-QT-CH-03 Bảng tích: quy tắc 7-9, công việc dọn file', 3]])
    doc.save(out, garbage=3, deflate=True)


if __name__ == '__main__':
    if len(sys.argv) > 1:
        src = sys.argv[1]; info = read_info(src)
        out = os.path.splitext(src)[0] + '.pdf'
        pdf(out, info); print('ok', out)
    else:
        base = os.path.join(HERE, '..')
        excel(os.path.join(base, 'HOT - CHUAN HOA MODEL - THONG TIN DU AN + BANG TICH (mau).xlsx'))
        pdf(os.path.join(base, 'HOT - CHUAN HOA MODEL TRUOC KHI CHAY HO SO - A3.pdf'))
        print('ok mau;', sum(len(v[2]) for v in SECS), 'viec')
