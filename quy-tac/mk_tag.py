# encoding: utf-8
import sys, os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import mk_pdf as M, pymupdf as fitz
M.SUBLINE='QUY ĐỊNH NỘI BỘ HOT - BẢN 4.7 (11/12/2026) - ĐÃ HỌP CHỐT'
txt=M.txt; G=M.G; GR=M.GR
HD=(0.87,0.89,0.85)
def table(pg,x,y,cw,rows,sz=9,rh=None,hdr=True):
    rh=rh or sz*1.9; W_=sum(cw)
    for i,r in enumerate(rows):
        yy=y+i*rh
        if i==0 and hdr: pg.draw_rect(fitz.Rect(x,yy,x+W_,yy+rh),color=None,fill=HD)
        xx=x
        for j,(v,w) in enumerate(zip(r,cw)):
            txt(pg,xx+4,yy+rh*0.68,v,'arb' if (i==0 and hdr) or j==0 else 'ar',sz,maxw=w-8,minsz=5.5); xx+=w
        pg.draw_line((x,yy+rh),(x+W_,yy+rh),color=GR,width=0.3)
    xx=x
    for w in [0]+cw: xx+=w; pg.draw_line((xx,y),(xx,y+rh*len(rows)),color=GR,width=0.3)
    pg.draw_rect(fitz.Rect(x,y,x+W_,y+rh*len(rows)),color=G,width=0.6)
    return y+rh*len(rows)
def h(pg,x,y,s): txt(pg,x,y,s,'avob',13); pg.draw_line((x,y+4),(x+60,y+4),color=G,width=1.2); return y+22
def bullets(pg,x,y,items,w,sz=9.5):
    for b,t in items:
        txt(pg,x,y,'•','arb',sz); txt(pg,x+10,y,b,'arb',sz)
        bw=M.FO['arb'].text_length(b,fontsize=sz)+14
        # wrap
        words=t.split(' '); line=''; xx=x+10+bw; lw=w-bw-10
        for wd in words:
            if M.FO['ar'].text_length(line+' '+wd,fontsize=sz)>lw:
                txt(pg,xx,y,line.strip(),'ar',sz); y+=sz*1.45; line=wd; xx=x+10; lw=w-10
            else: line+=' '+wd
        txt(pg,xx,y,line.strip(),'ar',sz); y+=sz*1.9
    return y

M.doc=fitz.open(); doc=M.doc
def page(n,code,small,big):
    M.LOC=f'QUY TẮC TAG SKETCHUP HOT  ›  TỜ {n}/3'
    pg=M.newpage(); M.frame(pg,n,code,small,big,'KHÔNG TỶ LỆ'); return pg
# ================= TRANG 1
pg=page(1,'HOT-QT-TAG-01','TAG - NGUYÊN TẮC, 000-019','NGUYÊN TẮC - 000-019')
y=h(pg,50,62,'1. NGUYÊN TẮC CHUNG')
y=bullets(pg,50,y,[('Tag gắn cho group / component.','Mặt và cạnh luôn để Untagged (Layer0).'),
 ('Lồng bằng component:','010 gán cho 1 component chứa nguyên tầng 1, chia 3 phần (4 nếu phức tạp): kết cấu 300 - STRUCTURE (tag chung cả file) · tường + cửa 015 · hoàn thiện + nội thất 014. Trong 015 mỗi hướng 1 group chứa cả tường lẫn cửa, gắn 004-008.'),
 ('Bóc lớp:','tắt tag thì phần phía trên tắt đi để lớp bên dưới lộ dần ra. VD tắt 101 (hoàn thiện mái) thì thấy 102 (khung mái).'),
 ('Tag trông như trùng','nhưng khi kết hợp với component sẽ hợp lý: một vật hiện khi mọi tag chứa nó đều bật.'),
 ('Tag không có số là lỗi','(tag CAD, thư viện, tạm): gom về tag có số hoặc xoá. Tag do plugin tự sinh (VD thư mục tag của plugin cửa) gộp về Untagged. Trừ folder REF (tag vật liệu "1. …") và tag 5D+.'),
 ('Tag luôn có, không được xoá:','toàn bộ 000-099 (tầng có trong công trình thì đủ 0X0-0X9), 100-152, từ 900 trở đi; thêm 160, 162, 164, 154, 156, 300. Dải khác chưa dùng thì không tạo.'),
 ('Cửa đi / cửa sổ:','bậu cách sàn > 150 mm là cửa sổ (163), còn lại cửa đi (161). Tên component cửa không ghi "Vẽ tay".')],520,8.8)
y=h(pg,50,y+4,'2. DẢI SỐ')
y=table(pg,50,y,[70,150,300],[('Dải','Nhóm','Ghi chú'),('000-009','Quản lý xem','bao cảnh, cột, dầm, hướng, thang - VIẾT HOA'),('0X0-0X9','Tầng X','0X0 cả tầng · 0X4 hoàn thiện · 0X5 tường + cửa'),
 ('100-199','Kiến trúc, nội thất, cơ điện','mái, dầm, nội thất, cửa, cơ, điện, nước'),('200-299','Làm layout','201 - trục đề xuất · 210 - SPACE'),('300-399','Kết cấu','300 STRUCTURE (chung) · móng · khung thép'),
 ('500-599','Hoàn thiện bề mặt nội thất','dành riêng'),('900-999','Phụ trợ','lưới, camera, người, xe, cây - VIẾT HOA')],8.5,19)
y=h(pg,50,y+18,'3. CÁCH VIẾT TÊN')
y=bullets(pg,50,y,[('VIẾT HOA:','000-009, số tròn (010, 150, 160…), 900 trở đi. VD 010 - 1ST, 150 - FURNITURE, 960 - GRID 600.'),
 ('Viết thường:','tag con (011-019, 151-159…) viết thường như file. VD 011 - 1ST ceiling, 151 - Closed.'),
 ('Dạng tên:','NNN - Nội dung: 3 chữ số, dấu " - ", rồi chữ. Riêng 000B, 009B.'),
 ('Tên tầng:','1ST, 2ND, 3RD, 4TH…; hầm BM; mái RF.'),
 ('Bản gốc:','Excel "HOT - QUY TAC TAG SKETCHUP.xlsx" trên repo prompt-kit (có sheet KIEM TRA tag model).')],520,8.8)
x2=640; y=h(pg,x2,62,'4. DẢI 000-009')
y=table(pg,x2,y,[130,350],[('Tag','Chứa gì'),('000 - AROUND','bao cảnh xung quanh khu đất, hiện trạng'),('000B - AROUND B','bao cảnh lớp 2 (xa hơn)'),('001 - GROUND','địa hình, nền đất'),
 ('002 - COLUMNS','cột'),('003 - BEAMS','dầm'),('004 - LEFT','group tường + cửa mặt trái'),('005 - RIGHT','group tường + cửa mặt phải'),('006 - FRONT','group tường + cửa mặt tiền (tắt để mở mặt tiền)'),
 ('007 - BACK','group tường + cửa mặt sau'),('008 - MID','group tường + cửa không thuộc 4 mặt kia (trong nhà)'),('009 - STAIR / ELEVATOR','cầu thang, thang máy'),('009B - BASEMENT','tầng hầm')],8.5,19)
y=h(pg,x2,y+18,'5. MẪU MỘT TẦNG: 010-019 (TẦNG 1)')
y=table(pg,x2,y,[190,290],[('Tag','Chứa gì'),('010 - 1ST','component chứa nguyên tầng 1'),('011 - 1ST ceiling','trần hoàn thiện'),
 ('012 - 1ST ceiling frame / bar top','khung trần; công trình có bar hoặc trần giật xuống mới đặt bar top'),('014 - 1ST finished','component hoàn thiện: sàn hoàn thiện 018 + nội thất 150'),('015 - 1ST wall','component tường + cửa; mỗi hướng 1 group 004-008; tường bên trong 015'),
 ('016 - 1ST wall finished','lớp hoàn thiện tường'),('017 - 1ST wall frame','khung tường'),('018 - 1ST floor finished','sàn hoàn thiện, 1 component (ý tưởng: tô màu sàn BT)'),('019 - 1ST floor','sàn bê tông (sàn thô)')],8.5,19)
txt(pg,x2,y+16,'Tầng khác cộng 10: 020 - 2ND, 021 - 2ND ceiling … 029 - 2ND floor; 030 - 3RD …','arb',8.5)
# ================= TRANG 2
pg=page(2,'HOT-QT-TAG-02','TAG - 100-199, 200-599, 900+','100-199 - 200-599 - 900-999')
y=h(pg,50,62,'6. DẢI 100-199')
rows=[('Tag','Chứa gì','Trạng thái'),('100 - ROOF','mái (cả cụm)','đã có'),('101 - Roof finished','lớp hoàn thiện mái','chốt'),('102 - Roof frame','khung mái, thấy khi tắt 101','chốt'),
 ('103 - Sub beam','dầm phụ','chốt'),('104 - Main beam','dầm chính','chốt'),('150 - FURNITURE','nội thất','đã có'),('151 - Closed','cánh cửa, cánh tủ đóng','chốt'),('152 - Open','cánh cửa, cánh tủ mở','chốt'),
 ('153 - Accessories','nệm, gối - đồ mua, không đóng sản xuất','chốt'),('154 - 2D furniture','ký hiệu 2D giường, tủ trên MB','mới 4.7'),('155 - Curtain','rèm','chốt'),('156 - 2D sanitary','ký hiệu 2D thiết bị WC trên MB','mới 4.7'),('160 - DOOR WINDOW','tag chung cửa; từ 4.7 cửa nằm trong group hướng','chốt'),('161 - Door','cửa đi (5D+: A. DOOR)','chốt'),('162 - 2D door','ký hiệu cửa đi 2D trên MB - luôn tạo','chốt'),('163 - Window','cửa sổ, vách kính (5D+: A. WINDOW)','chốt'),('164 - 2D window','ký hiệu cửa sổ 2D trên MB - luôn tạo','chốt'),
 ('170 - LIGHTING','đèn; mỗi loại đèn 1 tag con 170.x, không gộp','chốt'),('180 - MEP','cơ điện (cả cụm)','chốt'),('181 · 182 · 183','Mechanical 1 · 2 · 3: máy lạnh, quạt hút…','tên tạm'),('184 · 185 · 186','Electrical: VD 184 Switch · 185 Socket · 186 CB','tên tạm'),('187 · 188 · 189','Plumbing 1 · 2 · 3: cấp, thoát, TB vệ sinh','tên tạm')]
NOTE_184='181-189 nằm trong 180 - MEP, tên tạm - đặt lại theo công trình, chỉ tạo khi cần. Mỗi loại thiết bị một tag riêng (công tắc, ổ cắm, CB…), không gộp.'
y=table(pg,50,y,[175,215,130],rows,8.5,18.5); txt(pg,50,y+16,NOTE_184,'ar',8.5,maxw=520)
x2=640; y=h(pg,x2,62,'7. DẢI 200-599')
y=table(pg,x2,y,[150,330],[('Dải','Dùng cho'),('200-299','làm layout'),('201 - Axis','trục đề xuất của HOT, mỗi tầng 1 group'),('203 - Cote layout','cao độ (cote) trên layout'),('210 - SPACE','khối phòng: tên + diện tích; dùng chung mã phòng (LR, KD, BR…)'),('300-399','kết cấu: móng 301-319 (313 đà kiềng) · khung thép từ 320'),('300 - STRUCTURE','component kết cấu mỗi tầng - tag chung cả file (mới 4.7)'),('320 - STEEL FRAME','nhóm chứa khung thép; thép chia theo TIẾT DIỆN, không theo tầng'),('321 - Main frame 100x100','khung chính; tiết diện khác thêm 322, 323…'),('331 - Sub frame 50x100','khung phụ; 332 - 45x80 · 333 - 25x50 · 334 - 60x60; khác thêm 335…'),('500-599','hoàn thiện bề mặt nội thất')],8.5,19.5)
y=h(pg,x2,y+18,'8. DẢI 900-999 (VIẾT HOA)')
rows=[('Tag','Chứa gì','Trạng thái'),('900 - GRID','lưới chung','đã có'),('915 - GRID 1500','lưới 1500 mm','đã có'),
 ('930 - GRID 3000','lưới 3000 mm','đã có'),('960 - GRID 600','lưới 600 mm','đã có'),('975 - GRID 750','lưới 750 mm','đã có'),('990 - HIDE','ẩn tạm','chốt'),('991 - NOTES','dim và ghi chú','chốt'),('992 - FLYCAM','map 2D chụp bằng flycam','chốt'),('993 - BLENDER','địa hình xuất từ Blender','chốt'),('994 - RANH DAT','ranh đất','chốt'),('995 - HUMAN','người','đã có'),('998 - VEHICLES','xe','đã có'),('999 - PLANTS','cây','đã có')]
table(pg,x2,y,[150,210,120],rows,8.5,19.5)
# ================= TRANG 3
pg=page(3,'HOT-QT-TAG-03','TAG - 5D+, TRỤC, ĐÃ CHỐT','5D+ - TRỤC - ĐÃ CHỐT')
y=h(pg,50,62,'9. GHÉP VỚI 5D+  (khai trong cài đặt 5D+, KHÔNG đổi tên tag)')
y=table(pg,50,y,[115,155,250],[('Tag HOT','Tag 5D+','Nghĩa (5D+ dùng để làm gì)'),('010 · 020 · 030 · 040','3. LEVEL 1 · 2 · 3 · 4','tầng: cao độ, cắt mặt bằng từng tầng'),
 ('009B','3. BASEMENT 1','tầng hầm'),('001','L. TOPOGRAPHY','địa hình'),('002','S. COLUMN','cột kết cấu'),('003 · 103 · 104','S. BEAM','dầm kết cấu'),('009','A. STAIR','cầu thang'),
 ('100 · 101 · 102','A. ROOF','mái'),('150 · 151-155','Q. FURNITURE','nội thất, đồ rời (thống kê)'),('161 · 163','A. DOOR · A. WINDOW','cửa đi · cửa sổ (160 là cụm, 5D+ không đọc)'),('015 · 025 … (wall)','A. WALL','tường - khai từng tầng (đề xuất)'),('019 · 029 … (floor)','S. SLAB','sàn thô - khai từng tầng (đề xuất)'),
 ('210','A. SPACE','khối phòng: tên + diện tích phòng'),('170 · 180-189','chưa ghép','tra danh sách cơ điện của 5D+'),('994','2. PROPERTY BOUNDARY','ranh đất'),('900','!grid','lưới trục 5D+ (dấu ! = tag hệ thống)'),
 ('995 · 998 · 999','1. HUMAN · VEHICLE · VEGETATION','người · xe · cây'),('000, 004-008, 0X1-0X9 còn lại, 99x','—','5D+ không đọc, chỉ dùng để xem')],8.5,20)
txt(pg,50,y+18,'Chữ đầu tag 5D+: A = kiến trúc · S = kết cấu · L = cảnh quan · Q = nội thất, thiết bị · số 1 / 2 / 3 = phụ trợ / khu đất / tầng.','ar',8.5,maxw=520)
x2=600; y=h(pg,x2,62,'10. NGUYÊN TẮC ĐẶT TRỤC')
y=bullets(pg,x2,y,[('Vị trí:','trục đặt tại mặt ngoài tường bao; cột, trụ đặt theo MÉP cột (không đặt tim), chọn mép cho khoảng cách tròn số.'),
 ('Đánh số:','phương dài dùng số 1, 2, 3…; phương ngắn dùng chữ A, B, C… (bỏ I, O). Đầu trục tròn ở hai đầu, nét gạch chấm.'),
 ('Khoảng cách tròn số','(VD 3000 / 6000). Tường lệch vài mm thì dời trục về lưới tròn, giữ nguyên tường.'),
 ('Trong model:','trục đề xuất trên tag 201, mỗi tầng một group "TRUC DE XUAT - <tầng>", chỉ hiện ở scene mặt bằng tầng đó.')],520,9)
y=h(pg,x2,y+8,'11. ĐÃ CHỐT (04-11/12/2026)')
for i,s_ in enumerate(['Bỏ 110-112, 114-115, 130-131 và 901.','Hiện trạng dùng 000 AROUND.','Bản 4.4: tag 000-099, 100-152 và từ 900 trở đi luôn có trong file, không được xoá dù rỗng. Số ngoài danh sách thì không tạo.',
 'Dải 99x: 990 HIDE · 991 NOTES (dim, ghi chú) · 992 FLYCAM · 993 BLENDER · 995 HUMAN · 998 VEHICLES · 999 PLANTS.','Mã phòng tiếng Anh 2 chữ dùng chung cho 210 SPACE và mã nội thất.','Trục đề xuất dùng tag 201.','Bản 4.3 (bỏ ở 4.7): gom cửa theo tầng vào "1ST DOOR WINDOW" ở 160 - nay cửa nằm trong group hướng.',
 'Folder tag: REF (vật liệu "1. …") · 170 - LIGHTING (đèn 170.x) · 5D+ (đề xuất). Bản 4.5: tag plugin tự sinh gộp về Untagged.',
 'Cơ điện (05/12): 170 LIGHTING · 180 MEP gồm Mechanical / Electrical / Plumbing 181-189.',
 '900 - GRID · 203 - Cote layout · 994 - RANH DAT.','Bản 4.3: frame, sub frame kết cấu đặt ở dải sau 300, không dùng số 0X8 / 0X9.','Bản 4.3: tag 162 / 164 luôn tạo sẵn - plugin HOT "oh my everything" sẽ vẽ cửa 2D vào đó.',
 'Bản 4.5: khung thép chia theo tiết diện (320 / 321 / 331-334), tag gắn ở từng thanh; không để thanh thép Untagged.',
 'Bản 4.5: mái tách theo tầng - xương mái tầng 1 ở 102 - Roof frame; thanh mái tầng trên tính khung chính.',
 'Bản 4.5: móng 300-319, đà kiềng 313, dầm bê tông 003 là kết cấu; đá / gạch ốp chân nhà là kiến trúc.',
 'Bản 4.5: Text, Dimension trong model để ở 991 - NOTES; đèn ở 170, không đặt ở 160 hay 181.',
 'Bản 4.6: tường mỗi tầng gom 1 group ở 0X5. FRONT chỉ là mặt tiền, MID là tường không thuộc 4 mặt kia.',
 'Bản 4.7: tầng 0X0 chia kết cấu 300 - STRUCTURE (chung cả file) · tường + cửa 0X5 · hoàn thiện + nội thất 0X4; group hướng 004-008 chứa cả tường lẫn cửa.',
 'Bản 4.7: tag mới 154 - 2D furniture, 156 - 2D sanitary; cây gom 1 group ở 999.',
 'So tên tag không phân biệt hoa thường: đổi / xoá tag cũ có thể làm mất tag mới trùng tên.']):
    txt(pg,x2,y,f'{i+1}.','arb',9); txt(pg,x2+16,y,s_,'ar',8.5,maxw=520,minsz=6); y+=15
doc.set_toc([[1,'HOT-QT-TAG-01 Nguyên tắc - 000-019',1],[1,'HOT-QT-TAG-02 100-199 - 200-599 - 900-999',2],[1,'HOT-QT-TAG-03 5D+ - trục - đã chốt',3]])
out=os.path.join(HERE,'..','HOT - QUY TAC TAG SKETCHUP - A3 hop.pdf')
doc.save(out,garbage=3,deflate=True); print('ok')
