# -*- coding: utf-8 -*-
"""Soát máy PDF hồ sơ HOT trước khi soát bằng mắt (agent kiem-duyet-ho-so, bước 1).

Không tốn token: chỉ in tóm tắt lỗi. Cần: pip install pymupdf

  python kiem_pdf.py HOSO.pdf                          # soát 1 bản
  python kiem_pdf.py HOSO_v21.pdf --so-voi HOSO_v20.pdf  # + liệt kê trang thay đổi
  python kiem_pdf.py HOSO.pdf --json _tmp/kiem_pdf.json  # ghi kết quả đầy đủ ra file
  python kiem_pdf.py HOSO.pdf --anh 3,7,12 --ra _tmp/soat [--vung 10,10,200,150] [--dpi 150]

Trang đánh số từ 1. --vung tính bằng mm từ góc trên trái của tờ.
"""
import argparse
import json
import os
import re
import sys

try:
    import pymupdf as fitz
except ImportError:
    try:
        import fitz  # PyMuPDF bản cũ
    except ImportError:
        sys.exit("Thieu thu vien: pip install pymupdf")

MM = 72 / 25.4
A3 = (420 * MM, 297 * MM)
FONT_OK = ("utmavo", "arial", "helvetica")
# Mã tờ: CB-KT-04, CB-NT-F1-BR-FUR01.02, PA1-PC-01 … (phần cuối là số)
MA_TO = re.compile(r"\b[A-ZĐ][A-ZĐ0-9]{1,3}(?:-[A-ZĐ0-9]{1,6}){1,4}\.?\d{0,2}\b")
LECH_TOI_DA = 2.0  # chênh lệch độ xám trung bình (0–255) coi là "không đổi" – bỏ qua nén ảnh
DPI_NANG = 260  # ảnh in ra dày hơn mức này là nặng (chuẩn 200 dpi)


def ten_font(raw):
    n = raw.split("+", 1)[-1]  # bỏ tiền tố subset ABCDEF+
    return re.sub(r"[^a-z]", "", n.lower())


def font_hop_le(raw):
    n = ten_font(raw)
    return any(n.startswith(k) for k in FONT_OK)


def van_tay(page, w=160, h=113):
    """Ảnh xám nhỏ cố định kích thước để so trang, chịu được nén ảnh."""
    z = fitz.Matrix(w / page.rect.width, h / page.rect.height)
    return page.get_pixmap(matrix=z, colorspace=fitz.csGRAY).samples


def lech(a, b):
    if len(a) != len(b):
        return 255.0
    return sum(abs(x - y) for x, y in zip(a, b)) / len(a)


def chuan_chu(text):
    return text.replace("\xad", "-").replace("\u2011", "-").replace("\xa0", " ")


def trang_co_bookmark(doc):
    co = set()
    for lv, title, pno, *_ in doc.get_toc(simple=False):
        if pno and pno > 0:
            co.add(pno)
    return co


def soat(path):
    doc = fitz.open(path)
    n = doc.page_count
    kq = {"file": os.path.basename(path), "so_trang": n,
          "dung_luong_mb": round(os.path.getsize(path) / 1e6, 1), "loi": [], "trang": []}
    bm = trang_co_bookmark(doc)
    ma_gap = {}
    for i in range(n):
        p = doc[i]
        t = {"trang": i + 1}
        w, h = p.rect.width, p.rect.height
        if not (abs(w - A3[0]) < 3 and abs(h - A3[1]) < 3):
            t["kho"] = "%.0fx%.0f mm" % (w / MM, h / MM)
            kq["loi"].append((i + 1, 2, "Không phải A3 ngang: " + t["kho"]))
        fonts = sorted({f[3] for f in p.get_fonts(full=True)})
        la = [f for f in fonts if not font_hop_le(f)]
        if la:
            kq["loi"].append((i + 1, 4, "Font ngoài quy chuẩn: " + ", ".join(sorted({ten_font(x) for x in la}))))
        text = chuan_chu(p.get_text())
        up = text.upper()
        # mã tờ chỉ lấy trong dải khung tên (y ≥ 235 mm), tránh mã cửa / nội thất trong bảng
        kt = chuan_chu(p.get_text(clip=fitz.Rect(0, 235 * MM, w, h)))
        ma = sorted({m.group(0) for m in MA_TO.finditer(kt) if re.search(r"\d$", m.group(0))})
        if not ma:
            kq["loi"].append((i + 1, 2, "Không đọc được mã tờ trong khung tên"))
        for m in ma:
            if "Đ" in m:
                kq["loi"].append((i + 1, 2, "Mã tờ có chữ có dấu (%s) – quy chuẩn dùng mã không dấu" % m))
        t["ma"] = ma
        for m in ma:
            ma_gap.setdefault(m, []).append(i + 1)
        co_ty_le = "TỶ LỆ" in up or "TỈ LỆ" in up
        t["khong_ty_le"] = "KHÔNG TỶ LỆ" in up or "KHÔNG TỈ LỆ" in up
        if not co_ty_le:
            kq["loi"].append((i + 1, 2, "Không thấy ô Tỷ lệ / chữ KHÔNG TỶ LỆ"))
        if "�" in text:
            kq["loi"].append((i + 1, 4, "Có ký tự lỗi (ô vuông) – kiểm dấu tiếng Việt"))
        if (i + 1) not in bm:
            kq["loi"].append((i + 1, 6, "Trang không có bookmark"))
        nang = []
        for info in p.get_image_info(xrefs=True):
            bw = info["bbox"][2] - info["bbox"][0]
            if bw <= 0 or not info.get("width"):
                continue
            dpi = info["width"] / (bw / 72)
            if dpi > DPI_NANG:
                nang.append(int(dpi))
        if nang:
            t["anh_nang_dpi"] = nang
            kq["loi"].append((i + 1, 6, "Ảnh nặng %d dpi (chuẩn 200)" % max(nang)))
        t["van_tay"] = van_tay(p)
        kq["trang"].append(t)
    if not doc.get_toc():
        kq["loi"].append((0, 6, "PDF không có bookmark"))
    for m, ps in ma_gap.items():
        if len(set(ps)) > 1 and not m.endswith("-00"):
            kq["loi"].append((ps[0], 2, "Mã %s xuất hiện ở nhiều trang: %s" % (m, ps)))
    kq["loi"].sort()
    return doc, kq


def so_sanh(kq_moi, path_cu):
    _, kq_cu = soat(path_cu)
    cu = [t["van_tay"] for t in kq_cu["trang"]]
    doi = [t["trang"] for t in kq_moi["trang"]
           if min([lech(t["van_tay"], c) for c in cu] or [255]) > LECH_TOI_DA]
    return {"ban_truoc": kq_cu["file"], "so_trang_truoc": kq_cu["so_trang"], "trang_thay_doi": doi}


def xuat_anh(doc, trang, ra, dpi, vung):
    os.makedirs(ra, exist_ok=True)
    out = []
    for s in trang:
        p = doc[s - 1]
        clip = None
        if vung:
            x0, y0, x1, y1 = [v * MM for v in vung]
            clip = fitz.Rect(x0, y0, x1, y1)
        f = os.path.join(ra, "trang_%03d.png" % s)
        p.get_pixmap(dpi=dpi, clip=clip).save(f)
        out.append(f)
    return out


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    ap = argparse.ArgumentParser(description="Soat may PDF ho so HOT")
    ap.add_argument("pdf")
    ap.add_argument("--so-voi", help="PDF ban truoc, de liet ke trang thay doi")
    ap.add_argument("--json", help="ghi ket qua day du ra file JSON")
    ap.add_argument("--anh", help="xuat anh cac trang, VD 3,7,12")
    ap.add_argument("--ra", default="_soat", help="thu muc anh")
    ap.add_argument("--dpi", type=int, default=150)
    ap.add_argument("--vung", help="x0,y0,x1,y1 mm")
    a = ap.parse_args()

    doc, kq = soat(a.pdf)
    if a.anh:
        trang = [int(x) for x in a.anh.split(",") if x.strip()]
        vung = [float(v) for v in a.vung.split(",")] if a.vung else None
        for f in xuat_anh(doc, trang, a.ra, a.dpi, vung):
            print(f)
        return
    if a.so_voi:
        kq["so_sanh"] = so_sanh(kq, a.so_voi)
    for t in kq["trang"]:
        t.pop("van_tay", None)
    if a.json:
        os.makedirs(os.path.dirname(os.path.abspath(a.json)), exist_ok=True)
        json.dump(kq, open(a.json, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

    print("SOAT MAY — %s — %d trang — %.1f MB" % (kq["file"], kq["so_trang"], kq["dung_luong_mb"]))
    if "so_sanh" in kq:
        s = kq["so_sanh"]
        print("So voi %s (%d trang): %d trang thay doi: %s" % (
            s["ban_truoc"], s["so_trang_truoc"], len(s["trang_thay_doi"]), s["trang_thay_doi"]))
    gom = {}
    for tr, vong, msg in kq["loi"]:
        gom.setdefault((vong, re.sub(r"\d+ dpi", "N dpi", msg)), []).append(tr)
    if not gom:
        print("Khong thay loi bang script (van phai soat bang mat).")
    for (vong, msg), ps in sorted(gom.items()):
        ps = sorted(set(ps))
        ds = ", ".join(map(str, ps[:15])) + (" …(+%d)" % (len(ps) - 15) if len(ps) > 15 else "")
        print("[vong %d] %s — trang %s" % (vong, msg, ds))


if __name__ == "__main__":
    main()
