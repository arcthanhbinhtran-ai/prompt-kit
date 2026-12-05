# encoding: utf-8
# Sinh "HOT - QUY TAC TAG SKETCHUP.xlsx" tu danh sach tag ben duoi.
# Cap nhat quy tac: sua bang TAGS / FOLDERS / MAP5D o day roi chay: python quy-tac/mk_tag_xlsx.py
import os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule

BAN='Bản 4.2 - 05/12/2026'
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'HOT - QUY TAC TAG SKETCHUP.xlsx')

# (so, ten chuan, dai, tag cha, chua gi, giu khi rong, tag 5D+, folder, ghi chu)
TAGS=[
('000','000 - AROUND','000-009','','bao cảnh xung quanh khu đất, hiện trạng','Có','','',''),
('000B','000B - AROUND B','000-009','','bao cảnh lớp 2 (xa hơn)','','','',''),
('001','001 - GROUND','000-009','','địa hình, nền đất','Có','L. TOPOGRAPHY','',''),
('002','002 - COLUMNS','000-009','','cột','','S. COLUMN','',''),
('003','003 - BEAMS','000-009','','dầm','','S. BEAM','',''),
('004','004 - LEFT','000-009','','mảng tường hướng trái','','','',''),
('005','005 - RIGHT','000-009','','mảng tường hướng phải','','','',''),
('006','006 - FRONT','000-009','','mảng tường hướng trước (tắt cả mặt tiền)','','','',''),
('007','007 - BACK','000-009','','mảng tường hướng sau','','','',''),
('008','008 - MID','000-009','','tường giữa, tắt khi xem nội thất','','','','chỉ tạo khi cần'),
('009','009 - STAIR / ELEVATOR','000-009','','cầu thang, thang máy','','A. STAIR','',''),
('009B','009B - BASEMENT','000-009','','tầng hầm','','3. BASEMENT 1','',''),
]
for k,fl in enumerate(['1ST','2ND','3RD','4TH'],1):
    b=f'0{k}'
    TAGS+=[
    (b+'0',f'{b}0 - {fl}','Tầng','',f'component chứa nguyên tầng {fl}','Có' if k==1 else '',f'3. LEVEL {k}','',''),
    (b+'1',f'{b}1 - {fl} ceiling','Tầng',f'{b}0','trần hoàn thiện','','A. FINISHING CEILING','',''),
    (b+'2',f'{b}2 - {fl} ceiling frame','Tầng',f'{b}0','khung trần','','','','có bar / trần giật: "… ceiling frame / bar top"'),
    (b+'5',f'{b}5 - {fl} wall','Tầng',f'{b}0','tường','','A. WALL','','5D+: đề xuất, khai từng tầng'),
    (b+'6',f'{b}6 - {fl} wall finished','Tầng',f'{b}0','lớp hoàn thiện tường','','','',''),
    (b+'7',f'{b}7 - {fl} wall frame','Tầng',f'{b}0','khung tường','','','',''),
    (b+'8',f'{b}8 - {fl} floor finished','Tầng',f'{b}0','lớp hoàn thiện sàn','','','',''),
    (b+'9',f'{b}9 - {fl} floor','Tầng',f'{b}0','sàn thô','','S. SLAB','','5D+: đề xuất, khai từng tầng'),
    ]
TAGS+=[
('100','100 - ROOF','100-199','','mái (cả cụm)','Có','A. ROOF','',''),
('101','101 - Roof finished','100-199','100','lớp hoàn thiện mái','Có','A. ROOF','',''),
('102','102 - Roof frame','100-199','100','khung mái, thấy khi tắt 101','Có','A. ROOF','',''),
('103','103 - Sub beam','100-199','','dầm phụ','','S. BEAM','',''),
('104','104 - Main beam','100-199','','dầm chính','','S. BEAM','',''),
('150','150 - FURNITURE','100-199','','nội thất','','Q. FURNITURE','',''),
('151','151 - Closed','100-199','150','cánh cửa, cánh tủ đóng','','Q. FURNITURE','',''),
('152','152 - Open','100-199','150','cánh cửa, cánh tủ mở','','Q. FURNITURE','',''),
('153','153 - Accessories','100-199','150','nệm, gối - đồ mua, không đóng sản xuất','','Q. FURNITURE','',''),
('155','155 - Curtain','100-199','150','rèm','','Q. FURNITURE','',''),
('160','160 - DOOR WINDOW','100-199','','cửa đi, cửa sổ (cả cụm)','','','','5D+ không đọc 160'),
('161','161 - Door','100-199','160','cửa đi (bậu ≤ 150 mm so với sàn)','','A. DOOR','NamO',''),
('162','162 - 2D door','100-199','160','ký hiệu cửa đi mở 2D trên mặt bằng','','','',''),
('163','163 - Window','100-199','160','cửa sổ, vách kính (bậu > 150 mm so với sàn)','','A. WINDOW','NamO',''),
('164','164 - 2D window','100-199','160','ký hiệu cửa sổ 2D trên mặt bằng','','','',''),
('170','170 - LIGHTING','100-199','','đèn; loại đèn là tag con 170.x','','','170 - LIGHTING','5D+ chưa ghép'),
('180','180 - MEP','100-199','','cơ điện (cả cụm): cơ, điện, nước','','','','5D+ chưa ghép'),
('181','181 - Mechanical 1','100-199','180','cơ, điện lạnh: máy lạnh, cục nóng, quạt hút…','','','','tên tạm, đặt lại theo công trình'),
('182','182 - Mechanical 2','100-199','180','cơ - nhóm 2','','','','tên tạm'),
('183','183 - Mechanical 3','100-199','180','cơ - nhóm 3','','','','tên tạm'),
('184','184 - Electrical 1','100-199','180','điện: ổ cắm, công tắc, tủ điện…','','','','tên tạm, đặt lại theo công trình'),
('185','185 - Electrical 2','100-199','180','điện - nhóm 2','','','','tên tạm'),
('186','186 - Electrical 3','100-199','180','điện - nhóm 3','','','','tên tạm'),
('187','187 - Plumbing 1','100-199','180','nước: cấp, thoát, thiết bị vệ sinh…','','','','tên tạm, đặt lại theo công trình'),
('188','188 - Plumbing 2','100-199','180','nước - nhóm 2','','','','tên tạm'),
('189','189 - Plumbing 3','100-199','180','nước - nhóm 3','','','','tên tạm'),
('201','201 - Axis','200-299','','trục đề xuất HOT, mỗi tầng 1 group','','','',''),
('203','203 - Cote layout','200-299','','cao độ (cote) trên layout','','','',''),
('210','210 - SPACE','200-299','','khối phòng: tên + diện tích, dùng chung mã phòng','','A. SPACE','',''),
('900','900 - GRID','900-999','','lưới chung','','!grid','',''),
('915','915 - GRID 1500','900-999','','lưới 1500 mm','','','',''),
('930','930 - GRID 3000','900-999','','lưới 3000 mm','','','',''),
('960','960 - GRID 600','900-999','','lưới 600 mm','','','',''),
('975','975 - GRID 750','900-999','','lưới 750 mm','','','',''),
('990','990 - HIDE','900-999','','ẩn tạm','','','',''),
('991','991 - NOTES','900-999','','dim và ghi chú','','','',''),
('992','992 - FLYCAM','900-999','','map 2D chụp bằng flycam','','','',''),
('993','993 - BLENDER','900-999','','địa hình xuất từ Blender','','','',''),
('994','994 - RANH DAT','900-999','','ranh đất','','2. PROPERTY BOUNDARY','',''),
('995','995 - HUMAN','900-999','','người','','1. HUMAN','',''),
('998','998 - VEHICLES','900-999','','xe','','1. VEHICLE','',''),
('999','999 - PLANTS','900-999','','cây','','1. VEGETATION','',''),
]
DAI=[('000-009','Quản lý xem','bao cảnh, cột, dầm, hướng, thang','VIẾT HOA'),
('0X0-0X9','Tầng X','0X0 = component cả tầng; 0X1-0X9 phần phụ của tầng. Tầng: 1ST 2ND 3RD 4TH…, hầm BM, mái RF','0X0 HOA, con thường'),
('100-199','Kiến trúc, nội thất, cơ điện','mái, dầm, nội thất, cửa, cơ, điện, nước','số tròn HOA, con thường'),
('200-299','Làm layout','201 trục · 203 cote · 210 SPACE','con thường, 210 HOA'),
('300-399','Kết cấu','dành riêng',''),('500-599','Hoàn thiện bề mặt nội thất','dành riêng',''),
('900-999','Phụ trợ','lưới, ẩn, ghi chú, flycam, ranh đất, người, xe, cây','VIẾT HOA')]
FOLDERS=[('REF','tag tham chiếu vật liệu tên "1. …" - gom vào folder, không xoá','đã chốt'),
('NamO','tag thư viện cửa NamO - giữ nguyên tên, gom vào folder','đã chốt'),
('170 - LIGHTING','các loại đèn 170.x','đã chốt'),
('5D+','tag Classification của 5D+ (A., S., L., Q., 1./2./3., !grid)','đề xuất - chờ thử 5D+')]
RULES=['Tag gắn cho group / component; mặt và cạnh để Untagged.',
'Lồng bằng component: 010 = component cả tầng 1, bên trong nhiều tag khác. Group tường bên trong là WALL nhưng có thể nằm ở FRONT để tắt cả mặt tiền.',
'Bóc lớp: tắt tag trên thì lớp dưới lộ ra (tắt 101 thấy 102).',
'Tag không số là lỗi (trừ folder REF, NamO, tag 5D+).',
'Số chưa dùng thì không tạo tag. Riêng tag khung (cột "Giữ khi rỗng" = Có) luôn giữ: 000, 001, 0X0, 100, 101, 102.',
'Viết HOA: 000-009, số tròn (010, 150, 160…), 900+. Tag con viết thường, chữ đầu hoa.',
'Cửa đi / cửa sổ: bậu cách sàn > 150 mm là cửa sổ (163), còn lại cửa đi (161). Tên component cửa không ghi "Vẽ tay".',
'5D+: khai ở Classification, không đổi tên tag trong model.']

F=lambda b=False,c='000000',s=10: Font(name='Arial',bold=b,color=c,size=s)
HD=PatternFill('solid',fgColor='DDE3D6'); INP=PatternFill('solid',fgColor='FFF2CC')
th=Side(style='thin',color='999999'); BD=Border(left=th,right=th,top=th,bottom=th)
WR=Alignment(wrap_text=True,vertical='center'); CT=Alignment(horizontal='center',vertical='center',wrap_text=True)
def hdr(ws,r,names,w):
    for i,(n,x) in enumerate(zip(names,w),1):
        c=ws.cell(r,i,n); c.font=F(True); c.fill=HD; c.border=BD; c.alignment=CT
        ws.column_dimensions[c.column_letter].width=x
def title(ws,t,sub):
    ws['A1']=t; ws['A1'].font=F(True,s=14); ws['A2']=sub; ws['A2'].font=F(False,'666666',9)

wb=Workbook()
# ---- HUONG DAN
hd=wb.active; hd.title='HUONG DAN'; title(hd,'QUY TẮC TAG SKETCHUP - HOT',BAN+' · bản gốc trên repo prompt-kit (quy-tac/), bản chép trên Google Drive')
hd.column_dimensions['A'].width=4; hd.column_dimensions['B'].width=120
r=4
for s in ['NGUYÊN TẮC']+RULES+['','CÁCH DÙNG',
 'TAG: mỗi tag một dòng - bấm nút lọc theo dải, tag cha, tag 5D+. Cột "Có trong model" tự đánh dấu sau khi dán danh sách ở KIEM TRA.',
 'KIEM TRA: trong SketchUp mở Ruby Console, chạy:  puts Sketchup.active_model.layers.map(&:name).sort  → copy kết quả, dán vào cột A (ô vàng) sheet KIEM TRA. Cột D báo ĐÚNG / SỬA TÊN / LỖI.',
 'TAG (lọc "Thiếu"): tag khung bắt buộc mà model chưa có sẽ tô đỏ.',
 '','CẬP NHẬT QUY TẮC',
 'Sửa danh sách trong quy-tac/mk_tag_xlsx.py trên repo prompt-kit → chạy lại để sinh file này → chép bản mới lên Drive. Không sửa tay trên bản Drive.']:
    c=hd.cell(r,2,s); c.alignment=WR
    c.font=F(True,s=11) if s in ('NGUYÊN TẮC','CÁCH DÙNG','CẬP NHẬT QUY TẮC') else F()
    if s in RULES: hd.cell(r,1,'•').font=F()
    r+=1
# ---- TAG
t=wb.create_sheet('TAG'); title(t,'DANH SÁCH TAG CHUẨN','Tên ở cột B là tên đúng tuyệt đối (chữ hoa / thường, dấu cách). Lọc bằng nút ở hàng tiêu đề.')
cols=['Số','Tên tag chuẩn','Dải','Tag cha','Chứa gì','Giữ khi rỗng','Tag 5D+','Folder tag','Ghi chú','Có trong model']
hdr(t,4,cols,[7,32,10,8,42,9,22,14,32,11])
for i,row in enumerate(TAGS,5):
    for j,v in enumerate(row,1):
        c=t.cell(i,j,v); c.font=F(j==2); c.border=BD; c.alignment=WR if j in (2,5,9) else CT
        if j==1: c.number_format='@'
    c=t.cell(i,10,f'=IF(COUNTIF(\'KIEM TRA\'!$A$5:$A$600,B{i})>0,"Có",IF(F{i}="Có","Thiếu",""))'); c.border=BD; c.alignment=CT; c.font=F()
N=4+len(TAGS)
t.auto_filter.ref=f'A4:J{N}'; t.freeze_panes='C5'
t.conditional_formatting.add(f'J5:J{N}',FormulaRule(formula=['$J5="Thiếu"'],fill=PatternFill('solid',fgColor='F4CCCC')))
t.conditional_formatting.add(f'J5:J{N}',FormulaRule(formula=['$J5="Có"'],fill=PatternFill('solid',fgColor='D9EAD3')))
# ---- DAI SO
d=wb.create_sheet('DAI SO'); title(d,'DẢI SỐ','')
hdr(d,4,['Dải','Nhóm','Dùng cho','Cách viết'],[10,28,70,22])
for i,row in enumerate(DAI,5):
    for j,v in enumerate(row,1): c=d.cell(i,j,v); c.font=F(j==1); c.border=BD; c.alignment=WR
# ---- FOLDER
fo=wb.create_sheet('FOLDER'); title(fo,'FOLDER TAG','Folder chỉ để gom cho gọn, không đổi tên tag.')
hdr(fo,4,['Folder','Chứa','Trạng thái'],[18,70,22])
for i,row in enumerate(FOLDERS,5):
    for j,v in enumerate(row,1): c=fo.cell(i,j,v); c.font=F(j==1); c.border=BD; c.alignment=WR
# ---- 5D+
m=wb.create_sheet('5D+'); title(m,'GHÉP VỚI 5D+','Khai trong cài đặt 5D+ (Classification). Chữ đầu (suy từ tên): A kiến trúc · S kết cấu · L cảnh quan · Q nội thất, thiết bị · 1/2/3 phụ trợ / khu đất / tầng.')
hdr(m,4,['Tag 5D+','Tag HOT ghép vào','Nghĩa'],[24,40,46])
m5={}
for row in TAGS:
    if row[6]: m5.setdefault(row[6],[]).append(row[0])
MEAN={'L. TOPOGRAPHY':'địa hình','S. COLUMN':'cột kết cấu','S. BEAM':'dầm kết cấu','A. STAIR':'cầu thang','3. BASEMENT 1':'tầng hầm','A. FINISHING CEILING':'trần hoàn thiện',
 'A. WALL':'tường','S. SLAB':'sàn','A. ROOF':'mái','Q. FURNITURE':'nội thất, đồ rời','A. DOOR':'cửa đi','A. WINDOW':'cửa sổ','A. SPACE':'khối phòng: tên + diện tích',
 '!grid':'lưới trục 5D+ (! = tag hệ thống)','2. PROPERTY BOUNDARY':'ranh đất','1. HUMAN':'người','1. VEHICLE':'xe','1. VEGETATION':'cây'}
for i,(k,v) in enumerate(m5.items(),5):
    for j,x in enumerate([k,' · '.join(v),MEAN.get(k,'tầng: cao độ, cắt mặt bằng' if 'LEVEL' in k else '')],1):
        c=m.cell(i,j,x); c.font=F(j==1); c.border=BD; c.alignment=WR
M5N=4+len(m5)
# ---- KIEM TRA
k=wb.create_sheet('KIEM TRA'); title(k,'KIỂM TRA TAG CỦA MODEL','Dán tên tag (mỗi dòng một tag) vào cột A từ dòng 5. Ruby: puts Sketchup.active_model.layers.map(&:name).sort')
hdr(k,4,['Tên tag trong model (dán vào)','Số','Tên chuẩn','Kết quả'],[36,8,32,44])
k['F4']='Tổng hợp'; k['F4'].font=F(True)
for i,(lb,f) in enumerate([('Số tag đã dán','=COUNTA(A5:A600)'),('Đúng','=COUNTIF(D5:D600,"ĐÚNG")'),('Cần sửa tên','=COUNTIF(D5:D600,"SỬA TÊN*")'),
  ('Lỗi','=COUNTIF(D5:D600,"LỖI*")'),('Folder / 5D+','=COUNTIF(D5:D600,"→*")'),('Tag khung còn thiếu',f"=COUNTIF(TAG!J5:J{N},\"Thiếu\")")],5):
    k.cell(i,6,lb).font=F(); k.cell(i,7,f).font=F(True)
k.column_dimensions['F'].width=20; k.column_dimensions['G'].width=8
for i in range(5,601):
    a=f'A{i}'
    k.cell(i,1).fill=INP
    k.cell(i,2,f'=IF({a}="","",IFERROR(LEFT({a},FIND(" - ",{a})-1),""))')
    k.cell(i,3,f'=IF(B{i}="","",IFERROR(INDEX(TAG!$B$5:$B${N},MATCH(B{i},TAG!$A$5:$A${N},0)),""))')
    k.cell(i,4,(f'=IF({a}="","",IF(ISNUMBER(MATCH({a},\'5D+\'!$A$5:$A${M5N},0)),"→ tag 5D+ (folder 5D+)",'
                f'IF(MID({a},2,2)=". ","→ folder REF",IF(B{i}="","LỖI: không số",'
                f'IF(C{i}<>"",IF(EXACT({a},C{i}),"ĐÚNG","SỬA TÊN → "&C{i}),'
                f'IF(ISNUMBER(MATCH(LEFT(B{i},3),TAG!$A$5:$A${N},0)),"→ tag con của "&LEFT(B{i},3),"LỖI: số không có trong quy tắc"))))))'))
k.freeze_panes='A5'
k.conditional_formatting.add('D5:D600',FormulaRule(formula=['LEFT($D5,3)="LỖI"'],fill=PatternFill('solid',fgColor='F4CCCC')))
k.conditional_formatting.add('D5:D600',FormulaRule(formula=['LEFT($D5,3)="SỬA"'],fill=PatternFill('solid',fgColor='FCE5CD')))
k.conditional_formatting.add('D5:D600',FormulaRule(formula=['$D5="ĐÚNG"'],fill=PatternFill('solid',fgColor='D9EAD3')))
for ws in wb.worksheets: ws.sheet_view.showGridLines=ws.title=='KIEM TRA'
wb.save(OUT); print(OUT, len(TAGS),'tag')
