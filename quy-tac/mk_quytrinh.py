# encoding: utf-8
# HOT - QUY TRINH THIET KE (cap nhat 08/12/2026)
# Phase 0, 1, 2: giu nguyen theo Google Sheet "Quy trinh thiet ke | T12/26".
# Phase 3: cap nhat theo danh muc ban ve da chot khi lam ho so cabin (ma phan A, B, C..., ma to, to thong ke).
# Chay: uv run --no-project --with openpyxl python mk_quytrinh.py
import os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), 'HOT - QUY TRINH THIET KE - cap nhat 08-12-2026.xlsx')
NGAY = '08/12/2026'
MOI = 'Cập nhật ' + NGAY

RANH = ('. tọa độ công trình\n. thể hiện ranh giới đất\n. chỉ giới xây dựng\n'
        '. khoảng lùi\n. mật độ xây dựng\n. chiều cao')
SKP = '. tag\n. cao độ đất\n. around'

ROWS = []   # (kind, [B..J])  kind: P phase, S bo mon, '' thuong, N dong moi 08/12


def r(B='', C='', D='', E='', F='', G='', H='', I='', J='', k=''):
    if not k:
        k = 'P' if B else ('S' if C else '')
    ROWS.append((k, [B, C, D, E, F, G, H, I, J]))


def gap():
    ROWS.append(('', [''] * 9))


# ---------------------------------------------------------------- PHASE 0
r(B='PHASE 0\nCHUẨN BỊ')
r(C='YÊU CẦU THIẾT KẾ', D='Sổ đất')
r(D='Quy hoạch định hướng', F=RANH)
r(D='Yêu cầu thiết kế (brief)')
gap()
r(C='QUY HOẠCH', G='Phân tích yêu cầu thiết kế')
r(D='Hiện trạng', E='Ranh đất', F=RANH, G='Hiện trạng', H='File SketchUp', I=SKP)
r(E='Đồng mức', G='Ảnh chụp', H='Flycam')
r(E='Cây lớn', H='Ảnh chụp hiện trạng')
r(E='Công trình hiện hữu', H='Báo cáo khảo sát')
r(E='Đấu nối hạ tầng')
gap()
r(C='KIẾN TRÚC', G='Phân tích yêu cầu thiết kế')
r(D='Hiện trạng', E='Ranh đất', F=RANH, G='Hiện trạng', H='File SketchUp', I=SKP)
r(E='Cây lớn', G='Ảnh chụp', H='Flycam')
r(E='Công trình hiện hữu', H='Ảnh chụp hiện trạng')
r(E='Khảo sát địa chất', H='Báo cáo khảo sát')
gap()

# ---------------------------------------------------------------- PHASE 1
r(B='PHASE 1\nTHIẾT KẾ Ý TƯỞNG\n(CONCEPT DESIGN)')
r(C='QUY HOẠCH', E='Họa đồ tổng thể', F='tỉ lệ 1:2000', G='Layout')
r(E='Quy hoạch hướng cấp, trữ và thoát nước')
r(E='Giao thông')
r(E='Công trình chính và phụ')
r(E='Cây xanh')
r(G='Phối cảnh')
r(G='Đề xuất / Moodboard')
gap()
r(C='KIẾN TRÚC', E='Danh mục bản vẽ')
r(D='Mặt bằng', E='Mặt bằng trục kết cấu', G='Layout')
r(E='Mặt bằng kiến trúc', G='Phối cảnh')
r(E='Mặt bằng xây thô', G='Đề xuất / Moodboard')
r(D='Mặt đứng', G='Vật liệu')
gap()
r(C='NỘI THẤT', E='Danh mục bản vẽ', G='Layout')
r(D='Hồ sơ thiết kế nội thất', E='Mặt bằng bố trí nội thất', G='Phối cảnh')
r(E='Mặt đứng bố trí nội thất', G='Đề xuất / Moodboard')
r(E='Rèm', G='Vật liệu')
gap()

# ---------------------------------------------------------------- PHASE 2
r(B='PHASE 2\nTHIẾT KẾ CHI TIẾT\n(DETAILED DESIGN)\nHỒ SƠ CƠ SỞ\n(BASIC DESIGN DOCUMENT)')
r(C='QUY HOẠCH', E='Họa đồ tổng thể', F='tỉ lệ 1:2000', G='Layout')
r(E='Các họa đồ chi tiết', F='tỉ lệ 1:1000 và 1:500')
r(E='Thiết kế hệ thống cung cấp điện', F='Điện nhà nước, điện mặt trời')
r(E='Thiết kế hệ thống cấp nước', F='Nước thủy cục\nNước ngầm\nNước mưa')
r(E='Thiết kế hệ thống thoát nước tổng thể', F='mương đào, hố ga, hố thu nước, khe và rãnh thoát nước cục bộ')
r(E='San lấp, thiết kế đường', F='lối đi chính, lối đi phụ, vỉa hè')
r(E='Thiết kế mặt mái thoát nước cục bộ theo từng khu')
r(E='Thiết kế hệ thống thu gom và xử lý rác')
r(E='Thiết kế cây che bóng')
r(E='Thiết kế bố trí công trình phụ trợ')
r(E='Thiết kế bố trí công trình nông nghiệp, chăn nuôi')
r(E='Thiết kế hệ thống chiếu sáng')
r(G='Phối cảnh')
gap()
r(C='KIẾN TRÚC', E='Danh mục bản vẽ')
r(D='Hồ sơ chung / Ghi chú / Ký hiệu', G='Layout')
r(D='Mặt bằng', E='Mặt bằng trục kết cấu', G='Phối cảnh')
r(E='Mặt bằng kiến trúc', G='Đề xuất / Moodboard')
r(E='Mặt bằng xây thô', G='Vật liệu')
r(D='Mặt đứng')
r(D='Mặt cắt')
gap()
r(C='HOÀN THIỆN', G='Layout')
r(G='Phối cảnh')
r(C='KẾT CẤU', D='sơ bộ')
r(C='ĐIỆN NƯỚC', D='sơ bộ')
r(C='NỘI THẤT', G='Layout')
r(G='Phối cảnh')
r(G='Đề xuất / Moodboard')
r(G='Vật liệu')
gap()
r(C='XPXD', D='Sơ đồ vị trí', F='. tỉ lệ 1/50 – 1/500\n' + RANH)
r(D='Phần kiến trúc', E='Mặt bằng công trình trên lô đất', F='tỉ lệ 1/50 – 1/200')
r(E='Mặt bằng các tầng')
r(E='Mặt đứng')
r(E='Mặt cắt chủ yếu')
r(D='Phần kết cấu', E='Mặt bằng móng', F='tỉ lệ 1/50 – 1/200')
r(E='Cấu tạo móng / Mặt cắt móng', F='tỉ lệ 1/50')
r(E='Cấu tạo hầm cầu', F='tỉ lệ 1/50')
r(D='Phần điện - nước', E='Sơ đồ hệ thống', F='Bản vẽ ở cấp độ điểm đấu nối hạ tầng kỹ thuật')
r(E='Cấp điện')
r(E='Cấp nước')
r(E='Thoát nước mưa')
r(E='Xử lý nước thải / Hầm cầu')
r(E='Thông tin liên lạc')
r(D='Biện pháp thi công (nếu có)', E='Bản vẽ và biện pháp thi công tầng hầm')
r(D='PCCC (nếu có)', E='Hồ sơ PCCC')
gap()

# ---------------------------------------------------------------- PHASE 3
r(B='PHASE 3\nHỒ SƠ THI CÔNG\n(CONSTRUCTION DOCUMENT)', J=MOI + ': chia phần A, B, C…, có mã tờ, tờ thống kê, bìa phụ từng phần. Xem sheet "PHASE 3 - MA TO".')

r(C='CHUẨN BỊ MODEL', D='Chuẩn hoá model trước khi chạy hồ sơ', F='Làm trên bản copy, không làm trên file gốc',
  G='File SketchUp', H='Gắn tag theo quy tắc tag HOT', I='PDF "HOT - QUY TAC TAG SKETCHUP"', J=MOI + ' (bước mới)')
r(D='Đặt tên, gắn mã', E='Cửa: tên bắt đầu "CỬA", tag 161 / 163', F='Thiếu tên hoặc tag thì cửa không vào bảng thống kê',
  H='Dọn file: purge, xoá khối ẩn, texture ≤ 2K', I='PDF "HOT - CHUAN HOA MODEL TRUOC KHI CHAY HO SO"', k='N')
r(E='Nội thất: tên kết thúc bằng mã F1-BR-FUR01, tag 150', F='Nội thất không ở tag 150 sẽ bị hatch như tường',
  H='Khai 5D+: Classification, Levels, Grids', k='N')
r(E='Phòng: khối phòng ở tag 210, dùng chung mã phòng', H='Scene mặt bằng, mặt đứng, mặt cắt, từng món nội thất', k='N')
gap()

r(C='QUY HOẠCH', E='Họa đồ tổng thể', F='tỉ lệ 1:2000')
r(E='Các họa đồ chi tiết', F='tỉ lệ 1:1000 và 1:500')
r(E='Thiết kế hệ thống cung cấp điện', F='Điện nhà nước, điện mặt trời')
r(E='Thiết kế hệ thống cấp nước', F='Nước thủy cục\nNước ngầm\nNước mưa')
r(E='Thiết kế hệ thống thoát nước tổng thể', F='mương đào, hố ga, hố thu nước, khe và rãnh thoát nước cục bộ')
r(E='San lấp, thiết kế đường', F='lối đi chính, lối đi phụ, vỉa hè')
r(E='Thiết kế mặt mái thoát nước cục bộ theo từng khu')
r(E='Thiết kế hệ thống thu gom và xử lý rác')
r(E='Thiết kế cây che bóng')
r(E='Thiết kế bố trí công trình phụ trợ')
r(E='Thiết kế bố trí công trình nông nghiệp, chăn nuôi')
r(E='Thiết kế hệ thống chiếu sáng')
r(E='Thiết kế hệ thống biển báo và chỉ dẫn (nếu có)')
r(E='Kiểm tra khối lượng đào đắp')
r(E='Kiểm tra phát sinh hệ thống đồi và hồ')
r(E='Kiểm tra dự toán', F='Tính suất đầu tư')
gap()

r(C='HỒ SƠ CHUNG (GE)', D='Bìa chính', J=MOI + ': tách khỏi phần Kiến trúc, không đánh chữ, không có bìa phụ')
r(D='Danh mục bản vẽ', F='Danh mục toàn bộ tờ, có link sang Excel', G='Thống kê', k='N')
r(D='Ghi chú chung - Ký hiệu', F='Ghi chú chung, ký hiệu vật liệu, ký hiệu bản vẽ', k='N')
r(D='Bảng mã - Hướng dẫn tra mã', F='Cấu trúc mã tờ, mã tầng, mã phòng, mã nội thất', G='Thống kê', k='N')

r(C='A - KIẾN TRÚC (AR)', D='Bìa phụ', E='Tờ 00', J=MOI + ': mã tờ HM-AR-NN')
r(D='Mặt bằng', E='Mặt bằng tổng thể định vị công trình', F='1/200 – trục, cote sân')
r(E='Mặt bằng trục kết cấu từng tầng', F='1/50 – trục, kích thước trục, cột')
r(E='Mặt bằng kiến trúc từng tầng', F='1/50 – tường, cửa, kích thước, tên phòng, cote. Mặt cắt ngang ở sàn +1.500')
r(E='Mặt bằng xây thô từng tầng', F='1/50 – kích thước tường thô, lỗ mở')
r(E='Mặt bằng mái', F='1/50 – độ dốc, thoát nước mái, vật liệu')
r(D='Mặt đứng', E='Trước / Sau / Trái / Phải', F='1/50 – trục, cote, vật liệu')
r(D='Mặt cắt', E='A-A, B-B, C-C…', F='1/50 – có vết cắt trên key plan')

r(C='B - HOÀN THIỆN (FI)', D='Bìa phụ', E='Tờ 00', J=MOI + ': mã tờ HM-FI-NN')
r(D='Hoàn thiện sàn', E='Mặt bằng hoàn thiện sàn từng tầng', F='1/50 – mã vật liệu sàn, hướng lát, cote')
r(D='Hoàn thiện tường', E='Mặt bằng hoàn thiện tường từng tầng', F='1/75 – vật liệu tường trong + ngoài')
r(E='Khai triển tường từng phòng', F='1/50 (khu vệ sinh 1/25)')
r(D='Hoàn thiện trần', E='Mặt bằng trần từng tầng', F='1/50 – cao độ trần, vật liệu, đèn')
r(E='Chi tiết trần', F='1/10 – mặt cắt trần, khe đèn')
r(D='Cửa đi và cửa sổ', E='Mặt bằng bố trí cửa từng tầng', F='1/50 – mã cửa D / S')
r(E='Thống kê cửa đi - cửa sổ', F='Mã, loại, kích thước, số lượng, vật liệu', G='Thống kê')
r(E='Chi tiết cửa đi / cửa sổ', F='1/20 – mặt đứng, mặt cắt từng mã')
r(D='Cầu thang', E='Mặt bằng, mặt cắt, chi tiết', F='1/25, chi tiết 1/10')
r(D='Khu vệ sinh', E='Mặt bằng, khai triển', F='1/25 – ốp lát, thiết bị, thoát sàn')
r(D='Ngoại thất / Mặt tiền', E='Vật liệu mặt đứng', F='1/75 – mã vật liệu mặt ngoài')
r(D='Mái / Sân thượng', E='Chi tiết mái', F='1/10 – diềm mái, máng xối')
r(D='Thống kê vật liệu hoàn thiện', F='Mã, tên, vị trí, khối lượng', G='Thống kê', k='N')

r(C='C - CHIẾU SÁNG (LI)', D='Bìa phụ', E='Tờ 00', J=MOI + ': mã tờ HM-LI-NN')
r(D='Đèn', E='Mặt bằng đèn trần từng tầng', F='1/50 – vị trí, mã đèn, cụm công tắc')
r(E='Đèn tường + đèn sàn', F='1/50 – vị trí, cao độ lắp')
r(E='Đèn nội thất + đèn trang trí', F='1/50 – đèn hắt, đèn tủ')
r(E='Đèn ngoại thất - sân', F='1/100 – đèn hiên, sân, lối đi')
r(E='Thống kê đèn', F='Mã, loại, công suất, số lượng', G='Thống kê')

r(C='D - THIẾT BỊ (EQ)', D='Bìa phụ', E='Tờ 00', J=MOI + ': mã tờ HM-EQ-NN')
r(D='Công tắc', E='Mặt bằng công tắc từng tầng', F='1/50 – vị trí, cao độ, nhóm điều khiển. Ký hiệu 1 chiều / 2 chiều', G='Thống kê')
r(D='Ổ cắm', E='Mặt bằng ổ cắm từng tầng', F='1/50 – vị trí, cao độ, loại ổ')
r(D='Thiết bị bếp', E='Mặt bằng, mặt đứng', F='1/25', G='Bếp nấu (gas / điện / từ)')
r(G='Bồn rửa')
r(G='Tủ lạnh')
r(G='Phụ kiện tủ bếp')
r(G='Thiết bị khác:\n. Máy rửa chén\n. Lò nướng âm tủ\n. Lọc nước\n. Hút mùi\n. Bình gas\n. Bể tách mỡ')
r(G='Thiết bị rời:\n. Lò vi sóng\n. Lò nướng\n. Nồi cơm điện\n. Nồi chiên không dầu\n. Xay sinh tố')
r(D='Thiết bị vệ sinh', E='Mặt bằng, mặt đứng', F='1/25', G='Bồn cầu')
r(G='Vòi xịt')
r(G='Bồn rửa tay / Bộ xả')
r(G='Vòi rửa tay')
r(G='Gương')
r(G='Sen tắm / Tắm âm trần')
r(G='Vòi sàn')
r(G='Thoát sàn')
r(G='Thiết bị khác:\n. Bồn tắm\n. Bồn tiểu nam\n. Máy nước nóng\n. Van chia nước')
r(G='Phụ kiện:\n. Kệ\n. Giá treo\n. Móc giấy vệ sinh')
r(D='Thiết bị điện lạnh', E='Vị trí lắp, ống đồng, thoát nước', F='1/50', G='Máy lạnh')
r(G='Cục nóng')
r(G='Quạt hút')
r(D='Thống kê thiết bị', F='Mã, tên, model, số lượng', G='Thống kê', k='N')

r(C='E - KẾT CẤU (ST)', D='Bìa phụ', E='Tờ 00', J=MOI + ': mã tờ HM-ST-NN')
r(D='Chỉ dẫn kỹ thuật', E='Ghi chú chung kết cấu', F='mác bê tông, loại thép, yêu cầu thi công')
r(D='Hệ chịu lực', E='Cọc', G='Thống kê')
r(E='Đài móng / Mặt bằng móng, chi tiết móng', F='1/50, chi tiết 1/20')
r(E='Cột / Dầm / Sàn', F='1/50, chi tiết 1/20')
r(E='Kết cấu mái', F='1/50 – kèo, xà gồ')
r(E='Thang', F='1/20')
r(D='Hệ thống nước thải', E='Bể phốt')
r(E='Hố ga')
r(D='Kích thước và cao độ cấu kiện', F='kiểm tra đồng bộ với bản vẽ kiến trúc')
r(D='Cốt thép', F='đường kính, số lượng, khoảng cách, yêu cầu chi tiết')
r(D='Thống kê thép - cấu kiện', F='Đường kính, số lượng, khối lượng', G='Thống kê', k='N')

r(C='F - CƠ (ME)', D='Bìa phụ', E='Tờ 00', J=MOI + ': mã tờ HM-ME-NN')
r(D='Điều hòa không khí và thông gió (HVAC)', E='Mặt bằng từng tầng, chi tiết lắp đặt', F='1/50, chi tiết 1/10')
r(D='Phòng cháy chữa cháy (PCCC)', E='Bình chữa cháy, báo khói', F='1/50')
r(D='Khí gas LPG, khí nén', F='và các hệ thống kỹ thuật chuyên biệt khác – chỉ làm khi công trình có')
r(D='Thống kê vật tư cơ', G='Thống kê', k='N')

r(C='G - ĐIỆN (EL)', D='Bìa phụ', E='Tờ 00', J=MOI + ': mã tờ HM-EL-NN')
r(D='Sơ đồ nguyên lý cấp điện', F='Tủ tổng, CB, tuyến cáp', G='Sơ đồ nguyên lý')
r(D='Mặt bằng phân khu', E='Mặt bằng cấp điện từng tầng', F='1/50 – tuyến dây, ổ, đèn')
r(D='Hệ thống cung cấp và phân phối điện')
r(D='Hệ thống tủ điện, cáp điện và busway', E='Tủ điện - sơ đồ tủ')
r(D='Hệ thống chiếu sáng', E='Mặt bằng điều khiển chiếu sáng', F='1/50 – nhóm đèn - công tắc')
r(D='Hệ thống điều khiển và tự động hóa')
r(D='Hệ thống điện nhẹ (ELV)', F='camera giám sát\nmạng dữ liệu\nkiểm soát ra vào\nâm thanh thông báo')
r(D='Chống sét', F='1/100 – kim thu, dây dẫn, tiếp địa')
r(D='Thống kê thiết bị điện từng tầng', F='Công tắc, ổ cắm, tủ điện, CB', G='Thống kê', k='N')
r(D='Thống kê vật tư điện', F='Dây, CB, ống', G='Thống kê', k='N')

r(C='H - NƯỚC (PL)', D='Bìa phụ', E='Tờ 00', J=MOI + ': mã tờ HM-PL-NN. Cấp thoát nước (P&S) đặt ở phần này, không đặt ở phần Cơ')
r(D='Sơ đồ nguyên lý', E='Cấp nước / Thoát nước', G='Sơ đồ nguyên lý')
r(D='Trữ và xử lý nước (lọc)', E='Bể nước ngầm, bể mái\nXử lý nước sinh hoạt', F='chi tiết 1/20')
r(D='Hệ thống cấp nước', E='Cấp nước sinh hoạt (lạnh + nóng)', F='1/50 – tuyến ống, van, thiết bị')
r(E='Thiết bị tăng áp')
r(D='Hệ thống thoát nước', E='Thoát nước thải', F='1/50 – thu gom và dẫn nước đến hệ thống xử lý hoặc hạ tầng thoát nước bên ngoài công trình')
r(E='Thoát nước mưa', F='1/50 – máng xối, ống đứng, rãnh')
r(E='Bơm cấp nước / bơm thoát nước')
r(D='Chi tiết lắp đặt khu vệ sinh', F='1/20 – cao độ chờ ống', k='N')
r(D='Thống kê vật tư nước', F='Ống, phụ kiện, thiết bị', G='Thống kê', k='N')

r(C='I - NỘI THẤT (IN)', D='Bìa phụ', E='Tờ 00', J=MOI + ': mã tờ chung HM-IN-NN, tờ món HM-IN-F1-BR-FUR01.02')
r(D='Hồ sơ thiết kế nội thất', E='Mặt bằng định vị + mã nội thất từng tầng', F='1/50 – nội thất nét mảnh, hatch nâu nhạt')
r(E='Mặt đứng bố trí nội thất từng phòng', F='1/50 (WC, tắm 1/25)')
r(E='Rèm', F='1/50 – vị trí, loại rèm, ray')
r(E='Thống kê nội thất', F='Mã, tên, kích thước, vật liệu, số lượng, cột mua hàng', G='Thống kê')
r(D='Hồ sơ thi công nội thất', E='Nội thất cố định / âm tường', F='Mỗi món 3 tờ:\n.01 phối cảnh (không tỷ lệ)\n.02 mặt bằng + các mặt đứng\n.03 các mặt cắt',
  G='Phối cảnh từng món', H='Góc 3/4, có cánh mở / đóng, âm tường thấy hộc')
r(E='Nội thất rời', F='Như trên. Món mua sẵn: ghi thương hiệu, mã, giá ở bảng thống kê')
r(E='Phụ kiện nội thất')

r(C='J - CẢNH QUAN / SÂN VƯỜN (LA)', D='Bìa phụ', E='Tờ 00', J=MOI + ': mã tờ HM-LA-NN. Làm khi hợp đồng có')
r(D='Cảnh quan', E='Mặt bằng bố trí cảnh quan tổng thể', F='1/200 – sân, lối đi, mảng xanh')
r(D='Cây xanh', E='Mặt bằng định vị cây bóng mát', F='1/200 – vị trí, tên cây, kích thước tán')
gap()

r(C='THỐNG KÊ + GIAO HỒ SƠ', D='Excel bảng thống kê', E='Điện, Bếp, Vệ sinh, Nội thất, Cửa, Đèn, Vật liệu', F='Có cột mua hàng: thương hiệu, mã hàng, đơn giá, ghi chú',
  G='Excel', J=MOI + ' (bước mới)')
r(D='Excel danh mục bản vẽ', E='Tổng hợp tiến độ, danh mục, sheet từng phần, tra cứu nội thất', F='Trạng thái từng tờ: Chưa làm / Đang làm / Chờ duyệt / Xong', G='Excel', k='N')
r(D='PDF hồ sơ', E='Một tập, có bookmark Phần › Tầng › Phòng › Món › Tờ', F='A3 ngang; ảnh 200 dpi; tách phần chỉ khi được yêu cầu', G='PDF', k='N')
r(D='Kiểm tra trước khi giao', E='Soát PDF 6 vòng', F='đủ tờ, khung tên, tỷ lệ, font, kích thước, file giao', k='N')

# ---------------------------------------------------------------- style
F0 = 'Arial'
thin = Side(style='thin', color='BFBFBF')
BD = Border(left=thin, right=thin, top=thin, bottom=thin)
FILL_H = PatternFill('solid', fgColor='1F1F1F')
FILL_P = PatternFill('solid', fgColor='404040')
FILL_S = PatternFill('solid', fgColor='E7E6E6')
FILL_N = PatternFill('solid', fgColor='FFF2CC')
WRAP = Alignment(wrap_text=True, vertical='top')


def sheet_quytrinh(wb):
    ws = wb.active
    ws.title = 'QUY TRINH'
    head = ['', 'GIAI ĐOẠN', 'NỘI DUNG', '2D', '', '', 'KHÁC', '', '', 'GHI CHÚ']
    ws.append(head)
    ws.merge_cells('D1:F1')
    ws.merge_cells('G1:I1')
    for c in range(2, 11):
        x = ws.cell(1, c)
        x.font = Font(name=F0, bold=True, color='FFFFFF', size=10)
        x.fill = FILL_H
        x.alignment = Alignment(horizontal='center', vertical='center')
    ws.row_dimensions[1].height = 22
    for kind, vals in ROWS:
        ws.append([''] + vals)
        n = ws.max_row
        for c in range(2, 11):
            x = ws.cell(n, c)
            x.alignment = WRAP
            x.border = BD
            x.font = Font(name=F0, size=9)
        if kind == 'P':
            for c in range(2, 11):
                x = ws.cell(n, c)
                x.fill = FILL_P
                x.font = Font(name=F0, size=10, bold=True, color='FFFFFF')
        elif kind == 'S':
            for c in range(3, 11):
                ws.cell(n, c).fill = FILL_S
            ws.cell(n, 3).font = Font(name=F0, size=9, bold=True)
        elif kind == 'N':
            for c in range(4, 10):
                if ws.cell(n, c).value:
                    ws.cell(n, c).fill = FILL_N
        if vals[8].startswith(MOI):
            ws.cell(n, 10).fill = FILL_N
    for col, w in zip('ABCDEFGHIJ', (2, 24, 26, 30, 38, 40, 26, 30, 30, 46)):
        ws.column_dimensions[col].width = w
    ws.freeze_panes = 'D2'
    ws.sheet_view.zoomScale = 90
    ws.page_setup.orientation = 'landscape'
    ws.page_setup.paperSize = 8   # A3
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.print_title_rows = '1:1'


def table(ws, title, head, rows, widths=None):
    ws.append([])
    ws.append([title])
    ws.cell(ws.max_row, 1).font = Font(name=F0, bold=True, size=11)
    ws.append(head)
    for c in range(1, len(head) + 1):
        x = ws.cell(ws.max_row, c)
        x.font = Font(name=F0, bold=True, color='FFFFFF', size=9)
        x.fill = FILL_H
        x.border = BD
        x.alignment = Alignment(wrap_text=True, vertical='center')
    for rw in rows:
        ws.append(list(rw))
        for c in range(1, len(head) + 1):
            x = ws.cell(ws.max_row, c)
            x.font = Font(name=F0, size=9)
            x.border = BD
            x.alignment = WRAP


def sheet_ma(wb):
    ws = wb.create_sheet('PHASE 3 - MA TO')
    ws.append(['PHASE 3 – MÃ PHẦN, MÃ TỜ, MÃ NỘI THẤT (cập nhật ' + NGAY + ')'])
    ws.cell(1, 1).font = Font(name=F0, bold=True, size=13)
    table(ws, '1. Phần của hồ sơ', ['Chữ', 'Mã', 'Phần', 'Tiếng Anh', 'Bìa phụ (tờ 00)', 'Ghi chú'], [
        ('', 'GE', 'HỒ SƠ CHUNG', 'GENERAL', 'Không', 'Danh mục, ghi chú chung, bảng mã'),
        ('A', 'AR', 'KIẾN TRÚC', 'ARCHITECTURE', 'Có', ''),
        ('B', 'FI', 'HOÀN THIỆN', 'FINISHES', 'Có', 'Sàn, tường, trần, cửa, thang, khu vệ sinh, mặt tiền, mái'),
        ('C', 'LI', 'CHIẾU SÁNG', 'LIGHTING', 'Có', ''),
        ('D', 'EQ', 'THIẾT BỊ', 'EQUIPMENT', 'Có', 'Công tắc, ổ cắm, bếp, vệ sinh, điện lạnh'),
        ('E', 'ST', 'KẾT CẤU', 'STRUCTURE', 'Có', ''),
        ('F', 'ME', 'CƠ', 'MECHANICAL', 'Có', 'HVAC, PCCC; khí gas / khí nén khi công trình có'),
        ('G', 'EL', 'ĐIỆN', 'ELECTRICAL', 'Có', ''),
        ('H', 'PL', 'NƯỚC', 'PLUMBING', 'Có', ''),
        ('I', 'IN', 'NỘI THẤT', 'INTERIOR', 'Có', ''),
        ('J', 'LA', 'CẢNH QUAN / SÂN VƯỜN', 'LANDSCAPE', 'Có', 'Làm khi hợp đồng có'),
    ])
    table(ws, '2. Cấu trúc mã', ['Loại', 'Cấu trúc', 'Ví dụ', 'Giải thích', '', ''], [
        ('Mã tờ', 'HM-BM-NN', 'CB-AR-04', 'HM = mã hạng mục (2 chữ) · BM = mã phần · NN = số tờ, 00 là bìa phụ', '', ''),
        ('Mã tầng', 'F1, F2, RF, ST', 'F1', 'F1 tầng 1 · F2 tầng 2 · RF mái · ST tổng thể / sân', '', ''),
        ('Mã phòng', '2 chữ tiếng Anh', 'BR', 'LR khách · KD bếp ăn · CR hành lang · WC · BA tắm · BR ngủ · SR kho · EN lối vào · TE hiên · RD đọc sách. Trùng thì thêm chữ thứ 3', '', ''),
        ('Mã nội thất', 'Tầng-Phòng-FURnn', 'F1-BR-FUR01', 'Dùng dấu gạch, không dùng dấu chấm. Tên khối trong model kết thúc bằng mã này', '', ''),
        ('Mã tờ món nội thất', 'HM-IN-<mã nội thất>.NN', 'CB-IN-F1-BR-FUR01.02', '.01 phối cảnh · .02 mặt bằng + mặt đứng · .03 mặt cắt', '', ''),
        ('Dòng vị trí tờ', 'PHẦN › TỜ n/N', 'PHẦN A - KIẾN TRÚC (AR) › TỜ 6/15', 'Nội thất: PHẦN I › TẦNG 1 › P. NGỦ (BR) › F1-BR-FUR03 › TỜ 2/3 CỦA MÓN', '', ''),
    ])
    table(ws, '3. Khổ giấy và khung tên', ['Mục', 'Quy định', '', '', '', ''], [
        ('Khổ giấy', 'A3 ngang 420 × 297; khung 10–410 × 10–290', '', '', '', ''),
        ('Vùng bản vẽ', '10–340 × 10–240', '', '', '', ''),
        ('Vùng ghi chú', '340–410 × 10–240: ghi chú, ký hiệu, key plan', '', '', '', ''),
        ('Khung tên', '240–290. Ô "Tỷ lệ" chỉ có ở tờ có tỷ lệ; phối cảnh ghi KHÔNG TỶ LỆ. Không có ô phiên bản', '', '', '', ''),
        ('Font', 'UTM Avo / Arial / Helvetica. Số tròn (25, 30, 50…). Kích thước đầu tick. Trục nét gạch chấm', '', '', '', ''),
    ])
    table(ws, '4. Trình tự làm Phase 3', ['Bước', 'Việc', 'Kết quả', 'Người kiểm', '', ''], [
        (1, 'Chuẩn hoá model: tag, tên cửa, mã nội thất, khối phòng, dọn file', 'Model đạt tờ "Chuẩn hoá model trước khi chạy hồ sơ"', 'Người triển khai tự soát, trưởng nhóm duyệt', '', ''),
        (2, 'Lập danh mục bản vẽ (Excel) theo sheet QUY TRINH, bỏ tờ công trình không có', 'Excel danh mục + PDF khung trống có mã, bookmark', 'Trưởng phòng duyệt danh mục', '', ''),
        (3, 'Khai 5D+ (Classification, Levels, Grids), tạo scene', 'Scene mặt bằng, mặt đứng, mặt cắt, từng món', '', '', ''),
        (4, 'Xuất ảnh, ghép tờ, ra bảng thống kê', 'PDF một tập + Excel bảng thống kê', '', '', ''),
        (5, 'Phòng mua hàng điền thương hiệu, mã hàng, giá vào Excel; cập nhật lại hồ sơ', 'Bảng thống kê trong PDF khớp Excel', '', '', ''),
        (6, 'Soát PDF 6 vòng: đủ tờ, khung tên, tỷ lệ, font, kích thước, file giao', 'ĐẠT / KHÔNG ĐẠT', 'Trưởng phòng', '', ''),
    ])
    for col, w in zip('ABCDEF', (20, 46, 40, 60, 18, 50)):
        ws.column_dimensions[col].width = w


def sheet_thaydoi(wb):
    ws = wb.create_sheet('THAY DOI 08-12')
    ws.append(['THAY ĐỔI SO VỚI BẢN "Quy trình thiết kế | T12/26"'])
    ws.cell(1, 1).font = Font(name=F0, bold=True, size=13)
    table(ws, 'Phase 0, 1, 2 giữ nguyên nội dung. Phase 3 cập nhật như sau (ô tô vàng trong sheet QUY TRINH):',
          ['STT', 'Mục', 'Bản T12/26', 'Bản ' + NGAY], [
        (1, 'Chuẩn bị model', 'Chưa có', 'Thêm bước chuẩn hoá model trước khi chạy hồ sơ'),
        (2, 'Hồ sơ chung', 'Nằm trong phần Kiến trúc', 'Tách thành phần riêng GE, không đánh chữ, không bìa phụ'),
        (3, 'Tên phần', 'KIẾN TRÚC, HOÀN THIỆN…', 'Đánh chữ A–J và mã tiếng Anh: A - KIẾN TRÚC (AR)…'),
        (4, 'Mã tờ', 'Chưa có', 'HM-BM-NN, tờ 00 là bìa phụ của phần'),
        (5, 'Tờ thống kê', 'Ghi "Thống kê" ở vài mục', 'Mỗi phần có tờ thống kê riêng; thêm thống kê vật liệu hoàn thiện, thiết bị, thép, vật tư cơ / điện / nước'),
        (6, 'Cấp thoát nước (P&S)', 'Có ở cả phần Cơ và phần Nước', 'Chỉ đặt ở phần H - NƯỚC'),
        (7, 'Khí gas, khí nén', 'Mục thường xuyên của phần Cơ', 'Chỉ làm khi công trình có'),
        (8, 'Nội thất', 'Cố định / phụ kiện / rời', 'Thêm mã món, mỗi món 3 tờ (.01 phối cảnh, .02 MB + MĐ, .03 mặt cắt)'),
        (9, 'Sân vườn', 'SÂN VƯỜN', 'J - CẢNH QUAN / SÂN VƯỜN (LA), làm khi hợp đồng có'),
        (10, 'Giao hồ sơ', 'Chưa có', 'Thêm Excel bảng thống kê, Excel danh mục, PDF một tập, soát 6 vòng'),
        (11, 'Chính tả', '"công trinh phụ trợ"', 'Sửa thành "công trình phụ trợ"'),
    ])
    for col, w in zip('ABCD', (8, 30, 46, 70)):
        ws.column_dimensions[col].width = w


wb = Workbook()
sheet_quytrinh(wb)
sheet_ma(wb)
sheet_thaydoi(wb)
wb.save(OUT)
print('OK', OUT, len(ROWS), 'dong')
