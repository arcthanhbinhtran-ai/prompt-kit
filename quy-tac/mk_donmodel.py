# encoding: utf-8
# "Quy trinh don model SketchUp truoc khi chay ho so" - BAN 4 DE XUAT (11/12/2026), theo cac buoc anh de xuat.
# To 1 = so do cau truc 1 tang + trinh tu lam. To 2 = bang tich (DUNG / KIEM).
# Chay: uv run --no-project --with pymupdf --with pillow --with openpyxl python mk_donmodel.py
import sys, os; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import mk_pdf as M, pymupdf as fitz

BAN = 'BẢN 4 (11/12/2026) - QUY TẮC TAG 4.7'
OUT = os.path.join(HERE, '..', 'HOT - QUY TRINH DON MODEL SU - A3 (ban 4 - 11-12).pdf')
txt = M.txt; G = M.G; GR = M.GR; FO = M.FO
WHITE = (1, 1, 1); DO = (0.78, 0.12, 0.12)
C_KC = (0.86, 0.86, 0.86)      # ket cau
C_TU = (0.98, 0.89, 0.80)      # tuong + cua
C_HT = (0.91, 0.86, 0.78)      # hoan thien + noi that (nau nhat)
C_NG = (0.88, 0.93, 0.86)      # ngoai khoi tang
CHO = 'CHỜ CHỐT'
XAMC = (0.45, 0.45, 0.45)


def wrap(s, f, sz, w):
    out, cur = [], ''
    for word in s.split(' '):
        t = (cur + ' ' + word).strip()
        if FO[f].text_length(t, fontsize=sz) <= w: cur = t
        else: out.append(cur); cur = word
    if cur: out.append(cur)
    return out


def para(pg, x, y, s, f='ar', sz=8.6, w=300, lh=None, col=G):
    lh = lh or sz * 1.32
    for i, l in enumerate(wrap(s, f, sz, w)): txt(pg, x, y + i * lh, l, f, sz, col=col)
    return y + len(wrap(s, f, sz, w)) * lh


def box(pg, x0, y0, x1, y1, fill=None, col=G, w=0.6, dash=None):
    pg.draw_rect(fitz.Rect(x0, y0, x1, y1), color=col, fill=fill, width=w, dashes=dash)


def chip(pg, x, y, tag, ten, fill=WHITE, cho=False):
    """o nho: so tag dam + ten; tra ve x ke tiep"""
    a = FO['arb'].text_length(tag, fontsize=8.4); b = FO['ar'].text_length(ten, fontsize=6.8) if ten else -4
    w = a + b + 16
    box(pg, x, y, x + w, y + 17, fill=fill, col=DO if cho else G, w=0.9 if cho else 0.5)
    txt(pg, x + 5, y + 12, tag, 'arb', 8.4, col=DO if cho else G)
    if ten: txt(pg, x + 9 + a, y + 12, ten, 'ar', 6.8, col=XAMC)
    return x + w + 6


def page(n, tot, code, small, big):
    M.LOC = 'QUY TRÌNH DỌN MODEL SKETCHUP  ›  TỜ %d/%d' % (n, tot)
    pg = M.newpage(); M.frame(pg, n, code, small, big, 'KHÔNG TỶ LỆ'); return pg


# ================================================================= TO 1
def to1():
    pg = page(1, 2, 'HOT-QT-DM-01', 'CẤU TRÚC TẦNG + TRÌNH TỰ', 'DỌN MODEL SU - 1')
    txt(pg, 50, 56, 'QUY TRÌNH DỌN MODEL SKETCHUP TRƯỚC KHI CHẠY HỒ SƠ', 'avob', 14)
    txt(pg, 50, 72, 'Mỗi tầng là một component, chia 3 phần (công trình phức tạp 4 phần). Tắt tag phần nào thì phần đó ẩn, phần dưới lộ ra. '
        'Tag mới ở bản 4.7 (chữ đỏ): 300 - STRUCTURE (chung cả file), 014, 154, 156.', 'ar', 8.8)

    # ---------------- A. so do 1 tang
    X0, X1 = 50, 650
    txt(pg, X0, 96, 'A. CẤU TRÚC MỘT TẦNG (ví dụ tầng 1, tầng 2 cộng 10: 020, 025…)', 'arb', 10)
    y = 104
    box(pg, X0, y, X1, y + 26, fill=G); txt(pg, X0 + 10, y + 17, '010 - 1ST', 'arb', 11, col=WHITE)
    txt(pg, X0 + 90, y + 17, 'component cả tầng  ·  tên 1ST FLOOR', 'ar', 9, col=WHITE)
    sx = X0 + 14; y0 = y + 26; y += 36

    def part(y, h, so, ten, tag, fill, cho=False, dash=None):
        pg.draw_line((sx, y + 12), (X0 + 34, y + 12), color=G, width=0.8)
        box(pg, X0 + 34, y, X1, y + h, fill=fill, dash=dash)
        txt(pg, X0 + 42, y + 15, so, 'arb', 11); txt(pg, X0 + 62, y + 15, ten, 'arb', 10)
        txt(pg, X1 - 8, y + 15, tag, 'arb', 9, al='r', col=DO if cho else G)
        return y + h + 9

    # (1) ket cau
    h = 58; yy = y
    y = part(y, h, '1', 'KẾT CẤU', 'component kết cấu · 300 - STRUCTURE (tag chung cả file)', C_KC, cho=True)
    x = X0 + 62
    for t, n in (('002 - COLUMNS', 'cột'), ('003 - BEAMS', 'dầm'), ('019 - 1ST floor', 'sàn bê tông'), ('009 - STAIR / ELEVATOR', 'thang bê tông')): x = chip(pg, x, yy + 24, t, n)
    txt(pg, X0 + 62, yy + 49, 'Khung thép: từng thanh theo tiết diện 321 - Main frame 100x100 · 331…334 - Sub frame.', 'ar', 7.6, col=(0.35, 0.35, 0.35))

    # (2) tuong + cua
    h = 168; yy = y
    y = part(y, h, '2', 'TƯỜNG XÂY + CỬA', 'component tổng · 015 - 1ST wall', C_TU)
    txt(pg, X0 + 62, yy + 31, 'Mỗi hướng gom 1 group / component chứa cả tường và cửa của mặt đó, gắn tag hướng:', 'ar', 8)
    dirs = (('006', 'FRONT', 'mặt tiền'), ('007', 'BACK', 'mặt sau'), ('004', 'LEFT', 'mặt trái'),
            ('005', 'RIGHT', 'mặt phải'), ('008', 'MID', 'tường bên trong'))
    bw = (X1 - 8 - (X0 + 62)) / 5.0
    for i, (t, n, g) in enumerate(dirs):
        bx = X0 + 62 + i * bw; by = yy + 40
        box(pg, bx, by, bx + bw - 6, by + 96, fill=WHITE)
        box(pg, bx, by, bx + bw - 6, by + 20, fill=(0.93, 0.74, 0.56), col=G, w=0.5)
        txt(pg, bx + 6, by + 14, '%s - %s' % (t, n), 'arb', 9)
        txt(pg, bx + 6, by + 32, g, 'ar', 6.8, col=XAMC)
        for k, (a, b) in enumerate((('015 - 1ST wall', 'tường'), ('161 - Door', 'cửa đi'), ('163 - Window', 'cửa sổ'))):
            txt(pg, bx + 6, by + 50 + k * 15, a, 'arb', 8.4); txt(pg, bx + 6 + FO['arb'].text_length(a, fontsize=8.4) + 4, by + 50 + k * 15, b, 'ar', 6.4, col=XAMC, maxw=bw - 22 - FO['arb'].text_length(a, fontsize=8.4), minsz=5.5)
    txt(pg, X0 + 62, yy + 152, 'Tường không thuộc 4 mặt ngoài → 008 - MID. Cửa nằm cùng group với bức tường chứa nó, không gom riêng.', 'ar', 7.6, col=XAMC)
    txt(pg, X0 + 62, yy + 164, 'Cửa dựng bằng plugin: đặt lại tên + tag sau khi dựng.', 'ar', 7.6, col=XAMC)

    # (3) hoan thien + noi that
    h = 78; yy = y
    y = part(y, h, '3', 'HOÀN THIỆN + NỘI THẤT', 'component hoàn thiện · 014 - 1ST finished', C_HT, cho=True)
    x = chip(pg, X0 + 62, yy + 24, '018 - 1ST floor finished', 'sàn hoàn thiện, 1 component')
    txt(pg, x + 2, yy + 36, 'Phase ý tưởng: chưa dựng, tô màu mặt sàn bê tông.', 'ar', 6.8, col=XAMC)
    x = X0 + 62
    for t, n in (('150 - FURNITURE', 'từng món'), ('151 - Closed', 'đóng'), ('152 - Open', 'mở'), ('153 - Accessories', 'đồ mua'), ('155 - Curtain', 'rèm')): x = chip(pg, x, yy + 47, t, n)
    txt(pg, X0 + 62, yy + 74, 'Nội thất group lại hoặc không đều được, nhưng từng món phải ở tag nội thất (không thì bị hatch như tường).', 'ar', 6.8, col=XAMC)

    # (4) phuc tap
    h = 30; yy = y
    y = part(y, h, '4', 'PHẦN THÊM (công trình phức tạp)', '', WHITE, dash='[4 3] 0')
    txt(pg, X0 + 62, yy + 26, 'VD 011 - 1ST ceiling · 012 - 1ST ceiling frame · 016 - 1ST wall finished · 017 - 1ST wall frame.', 'ar', 8.2)
    pg.draw_line((sx, y0), (sx, yy + 12), color=G, width=0.8)

    # ngoai khoi tang
    y += 4
    txt(pg, X0, y + 8, 'NGOÀI KHỐI TẦNG', 'arb', 10); y += 15
    box(pg, X0, y, X1, y + 50, fill=C_NG)
    x = X0 + 8
    for t, n in (('999 - PLANTS', 'cây, 1 group'), ('201 - Axis', 'trục, mỗi tầng 1 group'), ('994 - RANH DAT', 'ranh đất'), ('991 - NOTES', 'ghi chú, kích thước')): x = chip(pg, x, y + 7, t, n)
    x = X0 + 8
    for t, n, c in (('162 - 2D door', 'cửa đi', False), ('164 - 2D window', 'cửa sổ', False), ('154 - 2D furniture', 'giường, tủ', True), ('156 - 2D sanitary', 'thiết bị WC', True)):
        x = chip(pg, x, y + 28, t, n, cho=c)

    # ---------------- B. trinh tu
    BX0, BX1 = 678, 1140
    txt(pg, BX0, 96, 'B. TRÌNH TỰ LÀM', 'arb', 10)
    steps = [
        ('Lưu bản mới, dọn file', 'Purge · xoá khối ẩn, lưới CAD, khối trùng · texture ≤ 2K · tắt extension thừa', '–'),
        ('Gom mỗi tầng 1 component', 'Trong mỗi tầng tách 3 phần (4 nếu phức tạp)', '010 - 1ST · 020 - 2ND'),
        ('Kết cấu tầng', 'Mỗi tầng 1 component, tag chung cả file: cột, dầm, sàn, thang BT', '300 - STRUCTURE'),
        ('Hoàn thiện sàn', '1 component, trong 014 - 1ST finished; ý tưởng: tô màu sàn bê tông', '018 - 1ST floor finished'),
        ('Tường + cửa', 'Component tổng; mỗi hướng 1 group gồm tường + cửa mặt đó', '015 - 1ST wall › 004…008'),
        ('Tag trong từng hướng', 'Tường · cửa đi · cửa sổ, vách kính', '015 - 1ST wall · 161 - Door · 163 - Window'),
        ('Nội thất', 'Từng món; group hay không đều được', '150 - FURNITURE · 151…155'),
        ('Cây', 'Gom 1 group', '999 - PLANTS'),
        ('Tạo trục', 'Mỗi tầng 1 group; trục biên ở mặt ngoài tường bao', '201 - Axis'),
        ('Ghi chú ranh đất', 'Ranh đất + chữ ghi chú, kích thước', '994 - RANH DAT · 991 - NOTES'),
        ('Kiểm ký hiệu cửa 2D', 'Đủ cửa, đúng chiều mở, đúng tầng', '162 - 2D door · 164 - 2D window'),
        ('Ký hiệu 2D giường, WC', 'Giường, tủ, bồn cầu, lavabo, sen tắm', '154 - 2D furniture · 156 - 2D sanitary'),
    ]
    y = 104; hh = 41
    for i, (t, d, tg) in enumerate(steps):
        box(pg, BX0, y, BX1, y + hh - 5, fill=WHITE)
        pg.draw_circle((BX0 + 16, y + (hh - 5) / 2), 10, color=G, fill=G)
        txt(pg, BX0 + 16, y + (hh - 5) / 2 + 3.5, str(i), 'arb', 9.5, al='c', col=WHITE)
        txt(pg, BX0 + 34, y + 14, t, 'arb', 9.4)
        txt(pg, BX0 + 34, y + 28, d, 'ar', 7, maxw=BX1 - BX0 - 50, minsz=6, col=XAMC)
        txt(pg, BX1 - 8, y + 14, tg, 'arb', 8.6, al='r', maxw=BX1 - BX0 - 60 - FO['arb'].text_length(t, fontsize=9.4), minsz=6.5)
        if i < len(steps) - 1: pg.draw_line((BX0 + 16, y + hh - 5), (BX0 + 16, y + hh), color=G, width=0.8)
        y += hh
    txt(pg, BX0, y + 6, 'Làm xong tích bảng ở tờ 2, giao file kèm bảng tích.', 'ar', 8.4)

    # thay doi
    y += 16
    box(pg, BX0, y, BX1, 668, col=DO, w=0.8)
    txt(pg, BX0 + 8, y + 14, 'THAY ĐỔI SO VỚI BẢN 08/12 (QUY TẮC TAG 4.6 → 4.7)', 'arb', 8.6, col=DO)
    yy = y + 28
    for s in ('Cửa không còn gom theo tầng vào 160 - DOOR WINDOW: cửa nằm trong group hướng cùng tường.',
              '004 - LEFT … 008 - MID gắn cho group (tường + cửa) của mỗi mặt, không gắn từng bức tường.',
              'Tag mới: 300 - STRUCTURE (chung cả file) · 014 - 1ST finished · 154 - 2D furniture · 156 - 2D sanitary.'):
        yy = para(pg, BX0 + 8, yy, '• ' + s, sz=8, w=BX1 - BX0 - 16) + 2


# ================================================================= TO 2
ROWS = [
    ('0', 'CHUẨN BỊ', [
        ('Lưu thành bản mới, không ghi đè bản đã gửi', 'NGÀY - CÔNG TRÌNH - SỐ BẢN.skp'),
        ('Purge; xoá khối ẩn, lưới CAD nặng, khối trùng', 'Khối trùng = đếm gấp đôi'),
        ('Texture ≤ 2K; tắt bóng đổ, tắt chuyển scene', ''),
        ('Gộp tag không số / tag CAD / tag plugin', 'Về tag có số hoặc Untagged')]),
    ('1', 'GOM TẦNG', [
        ('Mỗi tầng 1 component: 010 - 1ST · 020 - 2ND …', 'mái: 100 - ROOF'),
        ('Trong tầng chỉ có 3 phần (4 nếu phức tạp), không khối rời', 'Outliner: mở tầng chỉ thấy 3-4 dòng')]),
    ('2', 'KẾT CẤU', [
        ('002 - COLUMNS · 003 - BEAMS · 019 - 1ST floor · 009 - STAIR / ELEVATOR', 'trong 300 - STRUCTURE'),
        ('Khung thép: tag từng thanh theo tiết diện', '321 - Main frame · 331…334 - Sub frame')]),
    ('3', 'HOÀN THIỆN SÀN', [
        ('018 - 1ST floor finished: 1 component, trong 014 - 1ST finished', 'ý tưởng: tô màu mặt sàn bê tông')]),
    ('4-5', 'TƯỜNG + CỬA', [
        ('Component tổng tường + cửa: 015 - 1ST wall', ''),
        ('Mỗi hướng 1 group: 006 - FRONT · 007 - BACK · 004 - LEFT · 005 - RIGHT', '006 - FRONT chỉ là mặt tiền'),
        ('Tường bên trong: 008 - MID', ''),
        ('Trong group hướng: 015 - 1ST wall · 161 - Door · 163 - Window', 'tắt 006 - FRONT: mất cả tường + cửa mặt tiền'),
        ('Tên bộ cửa đúng mẫu, số khớp kích thước thật', 'CỬA ĐI - Lùa - Hệ 93 - 2100x2250')]),
    ('6', 'NỘI THẤT', [
        ('Từng món 150 - FURNITURE; cánh, ngăn kéo 151 - Closed / 152 - Open', 'không ở 150 = bị hatch như tường'),
        ('153 - Accessories · 155 - Curtain; tên món có mã món', 'VD F1-BR-FUR01')]),
    ('7', 'CÂY', [('Cây gom 1 group: 999 - PLANTS', 'người 995 - HUMAN · xe 998 - VEHICLES')]),
    ('8', 'TRỤC', [('201 - Axis, mỗi tầng 1 group', 'trục biên: mặt ngoài tường bao')]),
    ('9', 'RANH ĐẤT', [('994 - RANH DAT · 991 - NOTES', 'ranh đất · ghi chú, kích thước')]),
    ('10', 'CỬA 2D', [('162 - 2D door · 164 - 2D window: đủ, đúng chiều mở', 'so số cửa 2D với số cửa 3D')]),
    ('11', '2D GIƯỜNG, WC', [('154 - 2D furniture · 156 - 2D sanitary', 'giường, tủ · thiết bị WC')]),
    ('', 'CUỐI CÙNG', [
        ('Không còn khối Untagged ở cấp ngoài; tag nào cũng có số', ''),
        ('Tên vật liệu là tên thật, không Material1 / Color A05', ''),
        ('Lưu, ghi 3-5 dòng thay đổi so với bản trước', '')]),
]


def to2():
    pg = page(2, 2, 'HOT-QT-DM-02', 'BẢNG TÍCH', 'DỌN MODEL SU - 2')
    txt(pg, 50, 56, 'BẢNG TÍCH - DỌN MODEL', 'avob', 13)
    txt(pg, 260, 56, 'Công trình: ............................................   File: ..................................................   Ngày: ...........', 'ar', 9.4)
    txt(pg, 50, 72, 'Người dựng tích cột DỰNG trước khi giao; người chạy hồ sơ tích cột KIỂM khi nhận.   V = đạt  ·  X = chưa đạt  ·  gạch ngang = công trình không có.', 'ar', 8.8)
    cw = (34, 100, 400, 170, 42, 42)       # buoc, muc, viec, luu y, dung, kiem  = 788
    X = 50; heads = ('BƯỚC', 'MỤC', 'VIỆC', 'LƯU Ý', 'DỰNG', 'KIỂM')
    y = 84; rh = 18.8
    box(pg, X, y, X + sum(cw), y + 18, fill=G)
    xx = X
    for w, s in zip(cw, heads): txt(pg, xx + (w / 2 if w < 50 else 5), y + 12.5, s, 'arb', 8, al='c' if w < 50 else 'l', col=WHITE); xx += w
    y += 18
    for so, muc, items in ROWS:
        y_top = y
        for j, (v, l) in enumerate(items):
            box(pg, X + cw[0] + cw[1], y, X + sum(cw), y + rh, col=GR, w=0.4)
            xx = X + cw[0] + cw[1]
            for w in cw[2:-1]: xx += w; pg.draw_line((xx, y), (xx, y + rh), color=GR, width=0.4)
            txt(pg, X + cw[0] + cw[1] + 5, y + 13, v, 'ar', 8.6, maxw=cw[2] - 8, minsz=6.5)
            txt(pg, X + cw[0] + cw[1] + cw[2] + 5, y + 13, l, 'ar', 7, maxw=cw[3] - 8, minsz=6,
                col=XAMC)
            for k in (4, 5):
                bx = X + sum(cw[:k]) + cw[k] / 2
                box(pg, bx - 5, y + rh / 2 - 5, bx + 5, y + rh / 2 + 5, col=G, w=0.6)
            y += rh
        box(pg, X, y_top, X + cw[0], y, fill=(0.92, 0.92, 0.92), col=GR, w=0.4)
        box(pg, X + cw[0], y_top, X + cw[0] + cw[1], y, col=GR, w=0.4)
        txt(pg, X + cw[0] / 2, (y_top + y) / 2 + 3.5, so, 'arb', 10, al='c')
        txt(pg, X + cw[0] + 5, (y_top + y) / 2 + 3, muc, 'arb', 8.2, maxw=cw[1] - 8)
    print('  day bang to 2:', round(y))

    # cot phai: so do nhanh + ky
    RX0, RX1 = 862, 1140
    txt(pg, RX0, 96, 'KIỂM NHANH TRONG OUTLINER', 'arb', 9.4)
    tree = [(0, '010 - 1ST', 'arb'), (1, '300 - STRUCTURE', 'ar'), (2, '002 - COLUMNS · 003 - BEAMS', 'ar'), (2, '019 - 1ST floor · 009 - STAIR', 'ar'),
            (1, '015 - 1ST wall', 'ar'), (2, '006 - FRONT › 015 · 161 · 163', 'ar'), (2, '007 - BACK · 004 - LEFT', 'ar'),
            (2, '005 - RIGHT · 008 - MID', 'ar'), (1, '014 - 1ST finished', 'ar'), (2, '018 - 1ST floor finished', 'ar'),
            (2, '150 - FURNITURE', 'ar'), (0, '020 - 2ND …', 'arb'), (0, '999 - PLANTS · 201 - Axis', 'arb'), (0, '994 - RANH DAT · 991 - NOTES', 'arb'),
            (0, '162 - 2D door · 164 - 2D window', 'arb'), (0, '154 - 2D furniture · 156 - 2D sanitary', 'arb')]
    y2 = 108
    box(pg, RX0, y2 - 4, RX1, y2 + len(tree) * 15 + 6, fill=(0.97, 0.97, 0.97), col=GR, w=0.4)
    for lv, s, f in tree:
        txt(pg, RX0 + 10 + lv * 16, y2 + 10, ('└ ' if lv else '') + s, f, 8.4); y2 += 15
    y2 += 18
    for s in ('Tắt từng tag hướng 004 - LEFT … 008 - MID: mặt đó mất cả tường lẫn cửa.',
              'Tắt 150 - FURNITURE: không còn món nội thất nào.',
              'Tắt 010 - 1ST: cả tầng 1 ẩn, không còn khối sót.',
              'Untagged chỉ là mặt, cạnh bên trong group.'):
        y2 = para(pg, RX0, y2, '• ' + s, sz=8.2, w=RX1 - RX0) + 3
    y2 += 10
    box(pg, RX0, y2, RX1, y2 + 60, col=G, w=0.6)
    txt(pg, RX0 + 6, y2 + 14, 'GHI CHÚ / CHỖ LỆCH', 'arb', 8.4)
    for k in (1, 2): pg.draw_line((RX0 + 6, y2 + 16 + k * 19), (RX1 - 6, y2 + 16 + k * 19), color=GR, width=0.4)
    y2 += 70; h = 58; ww = (RX1 - RX0) / 3.0
    for k, lab in enumerate(('NGƯỜI DỰNG', 'NGƯỜI KIỂM', 'KẾT LUẬN')):
        x0 = RX0 + k * ww
        box(pg, x0, y2, x0 + ww, y2 + h); txt(pg, x0 + ww / 2, y2 + 13, lab, 'arb', 8.2, al='c')
        txt(pg, x0 + ww / 2, y2 + h - 6, 'khoanh một' if k == 2 else 'ký, ngày', 'ar', 7.2, al='c', col=GR)
    txt(pg, RX0 + ww * 2.5, y2 + 34, 'ĐẠT / KHÔNG', 'ar', 8.6, al='c')
    print('  day cot phai to 2:', round(y2 + h))


# ================================================================= EXCEL BANG TICH (cung noi dung to 2)
def excel(path):
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
    from openpyxl.worksheet.datavalidation import DataValidation
    from openpyxl.formatting.rule import FormulaRule
    F0 = 'Arial'; th = Side(style='thin', color='A6A6A6'); BD = Border(left=th, right=th, top=th, bottom=th)
    DEN = PatternFill('solid', fgColor='262626'); XAM = PatternFill('solid', fgColor='E7E6E6'); VANG = PatternFill('solid', fgColor='FFF2CC')

    def st(c, bold=False, fill=None, color='000000', sz=10, al='left'):
        c.font = Font(name=F0, bold=bold, size=sz, color=color); c.border = BD
        c.alignment = Alignment(horizontal=al, vertical='center', wrap_text=True)
        if fill: c.fill = fill
    wb = Workbook(); ws = wb.active; ws.title = 'BANG TICH'
    ws['A1'] = 'BẢNG TÍCH - DỌN MODEL SKETCHUP TRƯỚC KHI CHẠY HỒ SƠ'; ws['A1'].font = Font(name=F0, bold=True, size=14)
    ws['A2'] = BAN + ' · đi kèm tờ in HOT-QT-DM-01 (cấu trúc tầng + trình tự)'; ws['A2'].font = Font(name=F0, size=9, color='7F7F7F')
    for r, (a, b) in enumerate((('Công trình', 'File SketchUp'), ('Người dựng', 'Người kiểm')), 3):
        for k, lab in enumerate((a, b)):
            c0 = ws.cell(r, 2 + k * 2, lab); st(c0, True, XAM); c1 = ws.cell(r, 3 + k * 2); st(c1, fill=VANG)
    ws['A6'] = 'Người dựng tích cột DỰNG trước khi giao; người chạy hồ sơ tích cột KIỂM khi nhận.  V = đạt · X = chưa đạt · - = công trình không có.'
    ws['A6'].font = Font(name=F0, size=9, color='7F7F7F')
    R0 = 10
    for k, h in enumerate(('BƯỚC', 'MỤC', 'VIỆC', 'LƯU Ý', 'DỰNG', 'KIỂM')):
        st(ws.cell(R0 - 1, k + 1, h), True, DEN, 'FFFFFF', 9, 'center')
    dv = DataValidation(type='list', formula1='"V,X,-"', allow_blank=True); ws.add_data_validation(dv)
    r = R0
    for so, muc, items in ROWS:
        r1 = r
        for v, l in items:
            st(ws.cell(r, 3, v), sz=10); st(ws.cell(r, 4, l), sz=8, color='595959')
            for col in (5, 6): st(ws.cell(r, col), True, al='center', sz=12); dv.add(ws.cell(r, col))
            ws.row_dimensions[r].height = 21; r += 1
        ws.cell(r1, 1, so); ws.cell(r1, 2, muc)
        if r - 1 > r1: ws.merge_cells(start_row=r1, start_column=1, end_row=r - 1, end_column=1); ws.merge_cells(start_row=r1, start_column=2, end_row=r - 1, end_column=2)
        for rr in range(r1, r):
            st(ws.cell(rr, 1), True, XAM, sz=11, al='center'); st(ws.cell(rr, 2), True, sz=9)
    last = r - 1; rg = lambda c: '$%s$%d:$%s$%d' % (c, R0, c, last); n = last - R0 + 1
    ws['A7'] = ('="Tổng %d việc   ·   DỰNG: đạt "&COUNTIF({e},"V")&", chưa đạt "&COUNTIF({e},"X")&", không có "&COUNTIF({e},"-")'
                '&"   ·   KIỂM: đạt "&COUNTIF({f},"V")&", chưa đạt "&COUNTIF({f},"X")&", không có "&COUNTIF({f},"-")').replace('%d', str(n)).format(e=rg('E'), f=rg('F'))
    ws['A8'] = ('="KẾT LUẬN: "&IF(COUNTIF({f},"X")>0,"KHÔNG ĐẠT - còn việc tích X",IF(COUNTIF({f},"V")+COUNTIF({f},"-")={n},"ĐẠT","CHƯA KIỂM XONG"))').format(f=rg('F'), n=n)
    ws['A7'].font = Font(name=F0, size=10); ws['A8'].font = Font(name=F0, size=12, bold=True)
    for col in ('E', 'F'):
        ws.conditional_formatting.add('%s%d:%s%d' % (col, R0, col, last), FormulaRule(formula=['%s%d="X"' % (col, R0)], fill=PatternFill('solid', bgColor='F8CBAD')))
        ws.conditional_formatting.add('%s%d:%s%d' % (col, R0, col, last), FormulaRule(formula=['%s%d="V"' % (col, R0)], fill=PatternFill('solid', bgColor='C6E0B4')))
    r = last + 2
    ws.cell(r, 2, 'GHI CHÚ / CHỖ LỆCH').font = Font(name=F0, bold=True, size=10)
    for k in range(1, 4): ws.merge_cells(start_row=r + k, start_column=2, end_row=r + k, end_column=6); [st(ws.cell(r + k, c)) for c in range(2, 7)]
    for col, w in zip('ABCDEF', (7, 16, 62, 40, 9, 9)): ws.column_dimensions[col].width = w
    ws.freeze_panes = 'A%d' % R0
    ws.page_setup.orientation = 'portrait'; ws.page_setup.paperSize = 9; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True; ws.print_title_rows = '%d:%d' % (R0 - 1, R0 - 1)
    wb.save(path)


if __name__ == '__main__':
    M.SUBLINE = 'QUY ĐỊNH NỘI BỘ HOT - ' + BAN
    M.doc = fitz.open()
    to1(); to2()
    M.doc.set_toc([[1, 'HOT-QT-DM-01 Cấu trúc tầng + trình tự', 1], [1, 'HOT-QT-DM-02 Bảng tích', 2]])
    M.doc.save(OUT, garbage=3, deflate=True)
    XL = os.path.join(HERE, '..', 'HOT - QUY TRINH DON MODEL SU - BANG TICH (ban 4 - 11-12).xlsx'); excel(XL); print('ok', os.path.abspath(XL))
    print('ok', os.path.abspath(OUT))
