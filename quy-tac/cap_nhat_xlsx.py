# -*- coding: utf-8 -*-
# Cap nhat "HOT - QUY TAC TAG SKETCHUP.xlsx" tu ban 4.2 len ban 4.4 (sua tren file, giu cong thuc).
# Chay trong thu muc quy-tac/:  python cap_nhat_xlsx.py   (can openpyxl). Chi chay 1 lan tren file ban 4.2.
import os, re, copy, openpyxl
from openpyxl.formatting.formatting import ConditionalFormattingList

HERE = os.path.dirname(os.path.abspath(__file__)); FN = os.path.join(HERE, 'HOT - QUY TAC TAG SKETCHUP.xlsx')
wb = openpyxl.load_workbook(FN); ws = wb['TAG']; kt = wb['KIEM TRA']; hd = wb['HUONG DAN']
assert 'Bản 4.2' in hd['A2'].value, 'file khong phai ban 4.2 - khong chay lai'
R0, R1 = 5, ws.max_row

# ---- 1. doc cac dong tag, them 321 / 322, sua noi dung
rows = [[c.value for c in ws[r]][:9] for r in range(R0, R1 + 1)]
style = [copy.copy(c._style) for c in ws[R0 + 1]]
def keep(so):
    n = int(re.match(r'\d+', so).group()); return n < 100 or 100 <= n <= 152 or n >= 900 or n in (160, 162, 164)
new = [['321', '321 - 2ND frame', '300-399', None, 'khung thép chính tầng 2 / gác (frame)', None, None, None, 'tầng khác đặt số theo công trình, từ 320'],
       ['322', '322 - 2ND sub frame', '300-399', None, 'khung thép phụ tầng 2 / gác (sub frame)', None, None, None, 'không dùng số 0X8 / 0X9 cho khung']]
i900 = next(i for i, r in enumerate(rows) if str(r[0]).startswith('9')); rows[i900:i900] = new
for r in rows:
    so = str(r[0])
    r[5] = 'Có' if keep(so) else None
    if so == '008': r[8] = None
    if so == '160': r[4] = 'component "<TẦNG> DOOR WINDOW": gom hết cửa của 1 tầng, đặt ở tag 160'; r[8] = '5D+ không đọc 160'
    if so in ('162', '164'): r[8] = 'luôn tạo sẵn - plugin HOT "oh my everything" vẽ cửa 2D vào đây'
RN = R0 + len(rows) - 1
for k, r in enumerate(rows):
    rr = R0 + k
    for j, v in enumerate(r): c = ws.cell(rr, j + 1); c.value = v; c._style = copy.copy(style[j])   # gan .value de o trong cung duoc ghi de
    c = ws.cell(rr, 10, '=IF(COUNTIF(\'KIEM TRA\'!$A$5:$A$600,B%d)>0,"Có",IF(F%d="Có","Thiếu",""))' % (rr, rr)); c._style = copy.copy(style[9])
    ws.row_dimensions[rr].height = ws.row_dimensions[R0 + 1].height
ws.auto_filter.ref = 'A4:J%d' % RN
old = ws.conditional_formatting; ws.conditional_formatting = ConditionalFormattingList()
for cf in old:
    for rule in cf.rules: ws.conditional_formatting.add('J5:J%d' % RN, rule)

# ---- 2. KIEM TRA: doi vung tra cuu, nhan ten tu do cua dai 300
for row in kt.iter_rows():
    for c in row:
        if isinstance(c.value, str) and c.value.startswith('='):
            v = c.value.replace('$%d' % R1, '$%d' % RN).replace('J5:J%d' % R1, 'J5:J%d' % RN)
            m = re.search(r'IF\(ISNUMBER\(MATCH\(LEFT\(B(\d+),3\)', v)
            if m: n = m.group(1); v = v.replace('IF(ISNUMBER(MATCH(LEFT(B%s,3)' % n, 'IF(AND(LEFT(B%s,1)="3",LEN(B%s)=3),"ĐÚNG - dải 300 kết cấu, tên theo công trình",IF(ISNUMBER(MATCH(LEFT(B%s,3)' % (n, n, n), 1) + ')'
            c.value = v

# ---- 3. HUONG DAN
hd['A2'] = hd['A2'].value.replace('Bản 4.2', 'Bản 4.4')
for row in hd.iter_rows():
    for c in row:
        if isinstance(c.value, str) and c.value.startswith('Số chưa dùng thì không tạo tag'):
            c.value = 'Tag luôn có, không được xoá dù rỗng (cột "Giữ khi rỗng" = Có): toàn bộ 000-099 (tầng có trong công trình thì đủ 0X0-0X9), 100-152, từ 900 trở đi; thêm 160, 162, 164. Dải khác chưa dùng thì không tạo.'
        if isinstance(c.value, str) and c.value.startswith('Sửa danh sách trong quy-tac/mk_tag_xlsx.py'):
            c.value = 'Sửa bằng script trong quy-tac/ trên repo prompt-kit (cap_nhat_xlsx.py) → chép bản mới lên Drive. Không sửa tay trên bản Drive.'
r = hd.max_row + 2
for k, s in enumerate(['MỚI Ở BẢN 4.3 - 4.4 (05/12/2026)',
                       '160 - DOOR WINDOW: mỗi tầng gom hết cửa vào 1 component tên "1ST DOOR WINDOW", "2ND DOOR WINDOW"… đặt ở tag 160; cửa bên trong giữ 161 / 163.',
                       '162 - 2D door, 164 - 2D window: luôn tạo sẵn - plugin HOT "oh my everything" vẽ cửa 2D vào đó.',
                       'Khung thép frame / sub frame đặt ở dải sau 300 (321 - 2ND frame, 322 - 2ND sub frame); không dùng số 0X8 / 0X9 cho khung.',
                       'Tag 000-099, 100-152 và từ 900 trở đi luôn có trong file, không được xoá.',
                       'Chưa chốt: 0X7 wall frame, 0X2 ceiling frame, 102 Roof frame có chuyển sang dải 300 không (hiện giữ nguyên).']):
    c = hd.cell(r + k, 2, s); c._style = copy.copy(hd['B4']._style if k == 0 else hd['B5']._style)
    if k: hd.cell(r + k, 1, '•')._style = copy.copy(hd['A5']._style)
wb.save(FN); print('ok', RN - R0 + 1, 'tag, dong cuoi', RN)
