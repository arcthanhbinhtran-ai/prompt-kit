# -*- coding: utf-8 -*-
# Cap nhat "HOT - QUY TAC TAG SKETCHUP.xlsx" tu ban 4.4 len 4.7 (gop 4.5, 4.6, 4.7; sua tren file, giu cong thuc).
# Chay trong quy-tac/: uv run --no-project --with openpyxl python cap_nhat_xlsx_47.py  - chi chay 1 lan tren file 4.4.
import os, re, copy, openpyxl
from openpyxl.formatting.formatting import ConditionalFormattingList

HERE = os.path.dirname(os.path.abspath(__file__)); FN = os.path.join(HERE, 'HOT - QUY TAC TAG SKETCHUP.xlsx')
wb = openpyxl.load_workbook(FN); ws = wb['TAG']; kt = wb['KIEM TRA']; hd = wb['HUONG DAN']; ds = wb['DAI SO']
assert 'Bản 4.4' in hd['A2'].value, 'file khong phai ban 4.4 - khong chay lai'
R0, R1 = 5, ws.max_row
rows = [[c.value for c in ws[r]][:9] for r in range(R0, R1 + 1)]
style = [copy.copy(c._style) for c in ws[R0 + 1]]
ORD = {'1': '1ST', '2': '2ND', '3': '3RD', '4': '4TH'}
HUONG = {'004': 'trái', '005': 'phải', '006': 'mặt tiền (chỉ mặt tiền)', '007': 'sau'}
out = []
for r in rows:
    so = str(r[0])
    if so in HUONG: r[4] = 'group tường + cửa của mặt %s (nằm trong 0X5)' % HUONG[so]; r[8] = 'tắt tag: mất cả tường lẫn cửa mặt đó'
    if so == '008': r[4] = 'group tường + cửa không thuộc 4 mặt ngoài (tường trong nhà)'; r[8] = 'tắt khi xem nội thất'
    m = re.fullmatch(r'0([1-4])([0-9])', so)
    if m:
        f, k = m.groups(); par = '0%s0' % f
        if k == '2':
            out.append(r)
            for kk, nm, ch, n5 in (('4', 'finished', 'component hoàn thiện + nội thất tầng: sàn hoàn thiện 0X8, nội thất 150-155', 'Q. (theo tag con)'),):
                out.append(['0%s%s' % (f, kk), '0%s%s - %s %s' % (f, kk, ORD[f], nm), 'Tầng', par, ch, 'Có', None, None, 'mới ở 4.7'])
            continue
        if k == '5': r[4] = 'component tường + cửa của tầng; bên trong group hướng 004-008; tường trong group hướng cũng ở 0X5'
        if k == '8': r[3] = '0%s4' % f; r[4] = 'sàn hoàn thiện - 1 component (phase ý tưởng: tô màu mặt sàn bê tông)'
        if k == '9': r[3] = '300'; r[4] = 'sàn bê tông (sàn thô)'
    if so == '160': r[4] = 'tag chung cửa (luôn có). Từ 4.7 cửa nằm trong group hướng 004-008 cùng tường, không gom theo tầng'; r[8] = '5D+ không đọc 160'
    if so in ('161', '163'): r[3] = '004-008'
    if so in ('321', '322'): continue
    if so == '991': r[4] = 'dim và ghi chú (Text, Dimension trong model)'
    if so == '999': r[4] = 'cây - gom 1 group'
    out.append(r)
    if so == '153':
        out.append(['154', '154 - 2D furniture', '100-199', '150', 'ký hiệu 2D giường, tủ trên mặt bằng', 'Có', None, None, 'mới ở 4.7'])
    if so == '155':
        out.append(['156', '156 - 2D sanitary', '100-199', '150', 'ký hiệu 2D thiết bị vệ sinh (bồn cầu, lavabo, sen) trên mặt bằng', 'Có', None, None, 'mới ở 4.7'])
    if so == '210':
        for t in (['300', '300 - STRUCTURE', '300-399', None, 'component kết cấu mỗi tầng (tag chung cả file): cột 002, dầm 003, sàn bê tông 0X9, thang bê tông 009', 'Có', None, None, 'mới ở 4.7; móng 301-319'],
                  ['320', '320 - STEEL FRAME', '300-399', None, 'nhóm chứa khung thép; thép chia theo TIẾT DIỆN, không theo tầng', None, None, None, 'móng 301-319, đà kiềng 313'],
                  ['321', '321 - Main frame 100x100', '300-399', '320', 'khung chính; tiết diện khác thêm 322, 323…', None, None, None, 'tag gắn ở từng thanh'],
                  ['331', '331 - Sub frame 50x100', '300-399', '320', 'khung phụ 50x100', None, None, None, 'khung phụ khác thêm 335…'],
                  ['332', '332 - Sub frame 45x80', '300-399', '320', 'khung phụ 45x80', None, None, None, None],
                  ['333', '333 - Sub frame 25x50', '300-399', '320', 'khung phụ 25x50', None, None, None, None],
                  ['334', '334 - Sub frame 60x60', '300-399', '320', 'khung phụ 60x60', None, None, None, None]): out.append(t)
RN = R0 + len(out) - 1
for k, r in enumerate(out):
    rr = R0 + k
    for j, v in enumerate(r): c = ws.cell(rr, j + 1); c.value = v; c._style = copy.copy(style[j])
    c = ws.cell(rr, 10, '=IF(COUNTIF(\'KIEM TRA\'!$A$5:$A$600,B%d)>0,"Có",IF(F%d="Có","Thiếu",""))' % (rr, rr)); c._style = copy.copy(style[9])
    ws.row_dimensions[rr].height = ws.row_dimensions[R0 + 1].height
for rr in range(RN + 1, ws.max_row + 1):
    for j in range(1, 11): ws.cell(rr, j).value = None
ws.auto_filter.ref = 'A4:J%d' % RN
old = ws.conditional_formatting; ws.conditional_formatting = ConditionalFormattingList()
for cf in old:
    for rule in cf.rules: ws.conditional_formatting.add('J5:J%d' % RN, rule)
for row in kt.iter_rows():
    for c in row:
        if isinstance(c.value, str) and c.value.startswith('='):
            c.value = c.value.replace('$%d' % R1, '$%d' % RN).replace('J5:J%d' % R1, 'J5:J%d' % RN)

# ---- HUONG DAN
hd['A2'] = 'Bản 4.7 - 11/12/2026 · bản gốc trên repo prompt-kit (quy-tac/), bản chép trên Google Drive'
for row in hd.iter_rows():
    for c in row:
        v = c.value
        if not isinstance(v, str): continue
        if v.startswith('Lồng bằng component'):
            c.value = 'Lồng bằng component: 010 = component cả tầng 1, chia 3 phần (4 nếu phức tạp): kết cấu 300 - STRUCTURE (tag chung) · tường + cửa 015 · hoàn thiện + nội thất 014.'
        if v.startswith('Tag luôn có'): c.value = v.replace('thêm 160, 162, 164.', 'thêm 160, 162, 164, 154, 156, 300.')
        if v.startswith('160 - DOOR WINDOW: mỗi tầng gom'): c.value = '(Bỏ ở 4.7) 160 - DOOR WINDOW gom cửa theo tầng - nay cửa nằm trong group hướng cùng tường. Tag 160 vẫn giữ.'
        if v.startswith('Khung thép frame / sub frame'): c.value = 'Khung thép ở dải 300 (4.5: chia theo tiết diện, xem dưới); không dùng số 0X8 / 0X9 cho khung.'
        if v.startswith('Sửa bằng script'): c.value = 'Sửa bằng script trong quy-tac/ trên repo prompt-kit (cap_nhat_xlsx*.py) → chép bản mới lên Drive. Không sửa tay trên bản Drive.'
r = hd.max_row + 2
sec = [('MỚI Ở BẢN 4.5 (07/12/2026)', ['Khung thép chia theo TIẾT DIỆN, không theo tầng: 320 STEEL FRAME · 321 Main frame 100x100 · 331-334 Sub frame. Tag gắn ở từng thanh, không để thép Untagged.',
                                       'Mái tầng 1 ở 102 Roof frame; thanh mái tầng trên tính khung chính. Móng 300-319, đà kiềng 313, dầm bê tông 003 là kết cấu.',
                                       'Text, Dimension ở 991; đèn ở 170; tag plugin tự sinh gộp về Untagged.']),
       ('MỚI Ở BẢN 4.6 (08/12/2026)', ['Tường mỗi tầng gom 1 group ở 0X5. FRONT chỉ là mặt tiền, MID là tường không thuộc 4 mặt kia.']),
       ('MỚI Ở BẢN 4.7 (11/12/2026)', ['Component tầng 0X0 chia 3 phần (4 nếu phức tạp): kết cấu 300 - STRUCTURE (tag chung cả file, không tag theo tầng) · tường + cửa 0X5 · hoàn thiện + nội thất 0X4 (014 - 1ST finished).',
                                       'Tường + cửa: mỗi hướng 1 group chứa cả tường lẫn cửa, gắn 004 / 005 / 006 / 007 / 008; bên trong tường 0X5, cửa đi 161, cửa sổ 163. Cửa không gom vào 160 nữa.',
                                       'Sàn hoàn thiện 1 component 0X8 trong 0X4 (phase ý tưởng: tô màu mặt sàn bê tông); sàn bê tông vẫn theo tầng 0X9, nằm trong component kết cấu 300.',
                                       'Tag mới: 154 - 2D furniture (giường, tủ 2D) · 156 - 2D sanitary (thiết bị WC 2D). Cây gom 1 group ở 999.',
                                       'Trình tự dọn model: tờ in HOT - QUY TRINH DON MODEL SU - A3 (bản 4).'])]
for t, items in sec:
    c = hd.cell(r, 2, t); c._style = copy.copy(hd['B4']._style); r += 1
    for s in items:
        hd.cell(r, 1, '•')._style = copy.copy(hd['A5']._style); c = hd.cell(r, 2, s); c._style = copy.copy(hd['B5']._style); r += 1
    r += 1
for row in ds.iter_rows():
    if row[0].value == '300-399': row[2].value = '300 STRUCTURE (component kết cấu, tag chung) · móng 301-319 (313 đà kiềng) · khung thép theo tiết diện 320-334'
    if isinstance(row[0].value, str) and row[0].value.startswith('0X0'): row[2].value = '0X0 = component cả tầng; 0X4 hoàn thiện + nội thất · 0X5 tường + cửa; 0X1-0X9 phần phụ của tầng'
wb.save(FN); print('ok', RN - R0 + 1, 'tag, dong cuoi', RN)
