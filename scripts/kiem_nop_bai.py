"""Tự kiểm HÌNH THỨC bài Lab 28 trước khi nộp.

Cách chạy:  python3 scripts/kiem_nop_bai.py              (Windows: py scripts/kiem_nop_bai.py)
            python3 scripts/kiem_nop_bai.py --ban-90-phut (khi giảng viên báo làm bản rút gọn 90 phút)
TA kiểm repo của học viên bằng bản script của repo đề:
            python3 scripts/kiem_nop_bai.py duong/dan/repo-hoc-vien

✗ = lỗi phải sửa · ! = dấu hiệu dễ mất điểm, đọc lại rồi tự quyết · ✓ = phần đó đã điền đủ.
✓ không có nghĩa là đúng hay đạt điểm: script không biết lý do của bạn có đứng được không.
Script đọc giá trị Excel đã tính lúc bạn lưu file lần cuối; nó không tự tính lại công thức.
"""
import json
import re
import sys
from pathlib import Path

THU_MUC_SCRIPT = Path(__file__).resolve().parent
sys.path.insert(0, str(THU_MUC_SCRIPT))
import _chung  # noqa: E402
from _chung import (CAN_NGUON, O_CHU, O_KIEM_DAT, O_SO, O_TU_VIET, PY, bo_comment, dinh_dang,  # noqa: E402
                    doc_md, khong_dau, mo_excel, nfc, so_chu)

GOC = _chung.GOC
NGAY = _chung.NGAY
FILE_EXCEL = _chung.FILE_EXCEL
BAN_90 = False

loi, canh_bao = [], []


def X(msg):
    loi.append(msg)
    print(f"  ✗ {msg}")


def W(msg):
    canh_bao.append(msg)
    print(f"  ! {msg}")


def OK(msg):
    print(f"  ✓ {msg}")


NGAY_THANG = r"\b\d{1,2}/\d{1,2}/\d{2,4}\b|\b(19|20)\d{2}-\d{1,2}-\d{1,2}\b"


# ---------------------------------------------------------------- đọc markdown
def lay_muc(text, tieu_de, cap=2):
    """Nội dung dưới tiêu đề cấp `cap` bắt đầu bằng `tieu_de` (so khớp bỏ dấu), tới tiêu đề cùng cấp kế tiếp.
    Không thấy tiêu đề thì trả None."""
    ra, dang, thay = [], False, False
    for dong in text.splitlines():
        m = re.match(r"^(#{1,6})\s+(.*)$", dong)
        if m and len(m.group(1)) <= cap:
            if dang:
                break
            if len(m.group(1)) == cap and khong_dau(m.group(2)).startswith(khong_dau(tieu_de)):
                dang = thay = True
            continue
        if dang:
            ra.append(dong)
    return "\n".join(ra) if thay else None


def bang(text):
    """Các dòng dữ liệu của bảng đầu tiên trong text (bỏ dòng tiêu đề và dòng ---); ô đã bỏ comment."""
    hang, da_bat_dau = [], False
    for d in (text or "").splitlines():
        s = d.strip()
        if s.startswith("|"):
            da_bat_dau = True
            if set(s) <= set("|-: "):
                continue
            hang.append([bo_comment(o).strip() for o in s.strip().strip("|").split("|")])
        elif da_bat_dau:
            break
    return hang[1:]


def nhan(text, ten):
    """Giá trị sau dòng '- ten:' (bỏ comment, bỏ **)."""
    m = re.search(rf"^\s*(?:[-*]|\d+\.)?\s*\**{re.escape(ten)}\**\s*:\**(.*)$", text or "", flags=re.M | re.I)
    return bo_comment(m.group(1)).strip(" *") if m else ""


def o(h, i):
    return h[i] if len(h) > i else ""


# ---------------------------------------------------------------- số trong văn bản
DON_VI = {"tỷ": 1e9, "tỉ": 1e9, "ty": 1e9, "ti": 1e9, "triệu": 1e6, "trieu": 1e6, "tr": 1e6,
          "nghìn": 1e3, "nghin": 1e3, "ngàn": 1e3, "ngan": 1e3, "k": 1e3}


def so_trong(text):
    """Các con số trong văn bản tiếng Việt, đã quy đơn vị (12,6 triệu → 12,6e6; 63,7% → 0,637)."""
    text = nfc(text or "")
    text = re.sub(r"[−–—](?=\s*\d)", "-", text)
    while True:                                                           # 1 265 447 → 1265447
        moi = re.sub(r"(?<=\d) (?=\d{3}(?!\d))", "", text)
        if moi == text:
            break
        text = moi
    kq = []
    mau = r"(-?\d[\d.,]*)\s*(%|tỷ|tỉ|ty|ti|triệu|trieu|tr|nghìn|nghin|ngàn|ngan|k|đồng|dong|đ|vnd)?(?![\w])"
    for m in re.finditer(mau, text, flags=re.I):
        so, dv = m.group(1).rstrip(".,"), (m.group(2) or "").lower()
        if re.fullmatch(r"-?\d{1,3}(\.\d{3})+", so):
            so = so.replace(".", "")
        elif re.fullmatch(r"-?\d{1,3}(,\d{3}){2,}(\.\d+)?", so):        # kiểu Mỹ 9,999,999
            so = so.replace(",", "")
        elif "," in so:
            so = so.replace(".", "").replace(",", ".")
        try:
            x = float(so)
        except ValueError:
            continue
        x = x / 100 if dv == "%" else x * DON_VI.get(dv, 1)
        kq.append(x)
    return kq


def gan_bang(goc, x, sai=0.03):
    if goc is None:
        return False
    if abs(goc) < 1e-9:
        return abs(x) < 1e-6
    if 0 < abs(goc) <= 1.5 and abs(x) > 1.5 and gan_bang(goc, x / 100, sai):  # "57,9" cho ô 57,9%
        return True
    return abs(x - goc) <= abs(goc) * sai or abs(x - goc) < 0.6 and abs(goc) >= 1


def in_so(x):
    if x is None:
        return "—"
    return dinh_dang(x, "%") if abs(x) <= 1.5 else dinh_dang(x) if abs(x) >= 100 else dinh_dang(x, "x")


def doi_chieu(ten, cap, f, ban_do):
    """cap: list (nhãn, giá trị chữ). ban_do: list (tiền tố nhãn bỏ dấu, [(tab, ô)]), tiền tố dài xét trước."""
    lech, chua, trong, khop = [], [], [], 0
    if not cap:
        return
    for nhan_, gia in cap:
        k = khong_dau(nhan_)
        dich = next((d for tien_to, d in sorted(ban_do, key=lambda t: -len(t[0])) if k.startswith(tien_to)), None)
        if not gia:
            trong.append(nhan_)
            continue
        if dich is None:
            chua.append(f"{nhan_} (nhãn khác mẫu)")
            continue
        if f is None:
            continue
        goc = [f[t].so(c) for t, c in dich if f[t] is not None]
        goc = [g for g in goc if g is not None]
        so = so_trong(gia)
        if not goc:
            chua.append(f"{nhan_} (ô {', '.join(t + '!' + c for t, c in dich)} chưa có số)")
        elif not so:
            chua.append(f"{nhan_} (không đọc được số)")
        elif any(gan_bang(g, x) for g in goc for x in so):
            khop += 1
        else:
            lech.append(f"{nhan_} (file: {' hoặc '.join(in_so(g) for g in goc)})")
    if trong:
        X(f"{ten}: còn trống: {', '.join(trong)}")
    if lech:
        X(f"{ten}: số không khớp file Excel: {'; '.join(lech)}")
    if chua:
        W(f"{ten}: chưa đối chiếu được: {'; '.join(chua)}")
    if not (trong or lech or chua) and f is not None:
        OK(f"{ten}: {khop}/{len(cap)} con số khớp file Excel")


# ---------------------------------------------------------------- README
def kiem_readme():
    print("README · mục 1, 2")
    text = doc_md(GOC / "README.md")
    muc1 = lay_muc(text, "1. Thông tin người nộp")
    if muc1 is None:
        X("README không còn mục '## 1. Thông tin người nộp'. Lấy lại từ repo lớp.")
        return ""
    thieu = [n for n in ("Họ và tên", "Mã học viên", "Lớp", "Bài đã chọn", "Link Google Sheet (quyền xem)")
             if not nhan(muc1, n)]
    if thieu:
        X("README mục 1 còn trống: " + ", ".join(thieu))
    bai = nhan(muc1, "Bài đã chọn")
    m = re.match(r"\s*([ABC])\b", bai)
    if bai and not m:
        X("README: 'Bài đã chọn' phải bắt đầu bằng A, B hoặc C")
    bai = m.group(1) if m else ""
    if BAN_90 and bai == "C":
        X("Bản 90 phút bắt buộc chọn bài A hoặc B")
    link = nhan(muc1, "Link Google Sheet (quyền xem)")
    if link and not re.search(r"https?://", link) and "khong dung" not in khong_dau(link):
        W("README: link Google Sheet chưa phải đường link (không dùng Google Sheets thì ghi 'Không dùng Google Sheets')")
    dong3 = [n for n in ("Dòng 1 · Ai trả tiền, trả theo cái gì", "Dòng 2 · Mỗi đơn vị có lãi không",
                         "Dòng 3 · Gặp khách ở đâu, vì sao họ tin") if so_chu(nhan(muc1, n)) < 6]
    if dong3:
        X("README: chưa viết 3 dòng trả lời nhà đầu tư: " + "; ".join(dong3))
    elif not re.search(r"\d", nhan(muc1, "Dòng 2 · Mỗi đơn vị có lãi không")):
        W("README: dòng 2 (mỗi đơn vị có lãi không) chưa có con số chứng minh")
    if not (thieu or dong3):
        OK(f"README mục 1 đủ, bài {bai}, 3 dòng trả lời nhà đầu tư")
    muc2 = lay_muc(text, "2. Test người lạ")
    if muc2 is None:
        X("README không còn mục '## 2. Test người lạ'. Lấy lại từ repo lớp.")
    else:
        hang = [h for h in bang(muc2) if o(h, 0) and o(h, 1)]
        if not nhan(muc2, "Người đọc") or not hang:
            X("README mục 2: chưa ghi người đọc, câu họ hỏi lại và bạn đã sửa gì trên ONE-PAGER")
        else:
            OK(f"README mục 2: test người lạ có {len(hang)} câu hỏi lại kèm chỗ đã sửa")
    return bai


# ---------------------------------------------------------------- Excel
def kiem_excel(bai):
    print("\nFile Excel · ngay-28/3-cost-price.xlsx")
    if not FILE_EXCEL.exists():
        cac = sorted(p.name for p in NGAY.glob("*.xlsx")) if NGAY.exists() else []
        X("Không thấy ngay-28/3-cost-price.xlsx" + (f" (đang có: {', '.join(cac)}). Đổi tên đúng như trên."
                                                    if cac else "."))
        return None
    f = mo_excel(FILE_EXCEL)
    thieu = f.thieu_sheet()
    if thieu:
        X("File thiếu tab: " + ", ".join(thieu) + ". Dùng đúng file của repo, không xoá hay đổi tên tab.")
        return None
    chua, tong = f.cong_thuc_chua_tinh()
    if tong and chua > tong * 0.5:
        X(f"{chua}/{tong} ô tự kiểm chưa có giá trị tính sẵn. Mở file bằng Excel, Google Sheets hoặc "
          "LibreOffice, lưu lại dạng .xlsx rồi chạy lại.")
        return None

    # Ô tự kiểm (xanh lá) bị gõ đè
    p = THU_MUC_SCRIPT / "o_cong_thuc.json"
    if p.exists():
        mat = [f"{t}!{r}" for t, cac_o in json.loads(p.read_text(encoding="utf-8")).items()
               for r in cac_o if f[t].cong_thuc(r) is None]
        if mat:
            X(f"{len(mat)} ô tự kiểm (xanh lá) đã bị gõ đè, mất công thức: {', '.join(mat)}. Lấy lại file gốc "
              "từ repo lớp, chép ô vàng và công thức xanh dương của bạn sang, lưu rồi chạy lại.")
        else:
            OK("Không ô tự kiểm nào bị gõ đè")

    for t in ("cost", "price", "channel"):
        b = f[t]
        # Ô vàng: số thật, không trống, không phải chữ
        trong = [r for r in O_SO[t] + O_CHU[t] if b.chu(r) == ""]
        chu = [f"{r} ('{b.chu(r)[:15]}')" for r in O_SO[t] if b.chu(r) and b.so(r) is None]
        khong_nguon = [f"D{r}" for r in CAN_NGUON[t] if b.chu(f"B{r}") and so_chu(b.chu(f"D{r}")) < 3]
        if trong:
            X(f"Tab {t}: còn ô vàng trống: {', '.join(trong)}")
        if chu:
            X(f"Tab {t}: ô số đang là chữ, công thức sẽ bỏ qua: {'; '.join(chu)}. Gõ số không có dấu chấm "
              "ngăn hàng nghìn (25000000), % gõ kèm dấu %, thập phân theo kiểu máy (0,4 hoặc 0.4).")
        if khong_nguon:
            X(f"Tab {t}: thiếu nguồn / lý do (ít nhất 3 chữ) ở {', '.join(khong_nguon)}")
        # Ô xanh dương: phải là công thức do bạn viết
        chua_viet, go_tay, khong_tro = [], [], []
        for r in O_TU_VIET[t]:
            ct = b.cong_thuc(r)
            if ct is None and b.chu(r) == "":
                chua_viet.append(r)
            elif ct is None:
                go_tay.append(r)
            elif ct != "=" and not re.search(r"(?<![A-Za-z])\$?[A-Za-z]{1,3}\$?\d+", ct):
                khong_tro.append(r)
        if chua_viet:
            X(f"Tab {t}: chưa viết công thức ở ô xanh dương: {', '.join(chua_viet)}")
        if go_tay:
            X(f"Tab {t}: ô xanh dương là số gõ tay, không phải công thức: {', '.join(go_tay)}. "
              "Mọi con số phải truy được về một phép tính.")
        if khong_tro:
            X(f"Tab {t}: công thức không trỏ về ô nào (ví dụ '=1821'): {', '.join(khong_tro)}")
        if not (trong or chu or khong_nguon or chua_viet or go_tay or khong_tro):
            OK(f"Tab {t}: đủ ô vàng, nguồn, và công thức ở {len(O_TU_VIET[t])} ô xanh dương")
        # Ô tự kiểm
        dang_chua, sai, xem = [], [], []
        for r in O_KIEM_DAT[t]:
            v = b.chu(r)
            if v == "" or v.startswith("Chưa điền"):
                dang_chua.append(r)
            elif v.startswith("Sai"):
                sai.append(f"{r} ({v})")
            elif not v.startswith("Đạt"):
                xem.append(f"{r} ({v})")
        if dang_chua:
            X(f"Tab {t}: ô tự kiểm còn 'Chưa điền': {', '.join(dang_chua)}")
        if sai:
            X(f"Tab {t}: {'; '.join(sai)}")
        if xem:
            W(f"Tab {t}: ô tự kiểm chưa Đạt: {'; '.join(xem)}. Nhập sai thì sửa; số đúng thì giữ và giải thích "
              "trong 3-cost-price.md.")
        if not (dang_chua or sai or xem):
            OK(f"Tab {t}: mọi ô tự kiểm báo Đạt")

    if bai == "C" and not re.search(NGAY_THANG, f["cost"].chu("D14") + " " + f["cost"].chu("D17")):
        W("Bài C: nguồn giá token (cost, D14 và D17) chưa có ngày kiểm tra giá. Ghi tên mô hình và ngày.")
    return f


# ---------------------------------------------------------------- Trạm 1
TUI = ("phan mem", "nhan su", "van hanh")


def kiem_tram1():
    print("\nTrạm 1 · ngay-28/1-who-pays.md")
    text = doc_md(NGAY / "1-who-pays.md")
    van_de = False
    hai_cau = bang(lay_muc(text, "Hai câu định vị"))
    du = [h for h in hai_cau if all(o(h, i) for i in range(1, 5))]
    if len(du) < 2:
        X("Hai câu định vị: chưa đủ 2 dòng, mỗi dòng có câu định vị, túi tiền, ai duyệt chi, bị so với gì")
        van_de = True
    elif any(not any(t in khong_dau(o(h, 2)) for t in TUI) for h in du):
        X("Hai câu định vị: cột túi tiền phải là phần mềm, nhân sự hoặc vận hành")
        van_de = True
    chon = lay_muc(text, "Câu được chọn") or ""
    cau = nhan(chon, "Chọn")
    ly_do = nhan(chon, "Lý do theo túi tiền")
    if not re.match(r"\s*(câu\s*)?[AB]\b", cau, flags=re.I):
        X("Câu được chọn: dòng 'Chọn' phải là A hoặc B")
        van_de = True
    if so_chu(ly_do) < 8:
        X("Câu được chọn: chưa viết lý do theo túi tiền (ít nhất một câu)")
        van_de = True
    elif not any(t in khong_dau(ly_do) for t in TUI):
        W("Câu được chọn: lý do chưa nhắc túi tiền nào (phần mềm, nhân sự, vận hành)")
    ln = bang(lay_muc(text, "Lần ngược 4 bước"))
    if len([h for h in ln if o(h, 1)]) < 4:
        X("Lần ngược 4 bước: chưa đủ 4 bước")
        van_de = True
    elif len(ln) >= 3 and not re.search(r"\d", o(ln[2], 1)):
        W("Lần ngược bước 3 (đang tốn bao nhiêu) chưa có con số")
    pv = [h for h in bang(lay_muc(text, "Phạm vi")) if o(h, 0) and o(h, 1)]
    nhan_ = [h for h in pv if "san pham nhan" in khong_dau(o(h, 1))]
    de_nguoi = [h for h in pv if "de nguoi" in khong_dau(o(h, 1))]
    if len(pv) < 3 or not nhan_ or not de_nguoi:
        X("Phạm vi: cần ít nhất 3 việc, có cả 'Sản phẩm nhận' và 'Vẫn để người'")
        van_de = True
    job = lay_muc(text, "Định nghĩa một job") or ""
    dinh_nghia = nhan(job, "Một job là")
    kiem_job = [h for h in bang(job) if o(h, 1)]
    if so_chu(dinh_nghia) < 8 or len(kiem_job) < 3:
        X("Định nghĩa job: chưa có câu định nghĩa hoặc chưa trả lời đủ 3 phép kiểm")
        van_de = True
    elif re.search(r"\b(request|api|token|lan goi)\b", khong_dau(dinh_nghia)):
        W("Định nghĩa job nghe như đơn vị kỹ thuật (request, API, token). Job phải là thứ khách coi là giá trị.")
    elif re.search(r"hai long", khong_dau(dinh_nghia)):
        W("Định nghĩa job có chữ 'hài lòng': quá rộng, khó đếm tự động")
    if not van_de:
        OK("Đủ 2 câu định vị, câu chọn kèm lý do, lần ngược 4 bước, phạm vi, định nghĩa job")


# ---------------------------------------------------------------- Trạm 2
def kiem_tram2():
    print("\nTrạm 2 · ngay-28/2-value-metric.md")
    text = doc_md(NGAY / "2-value-metric.md")
    van_de = False
    truc = bang(lay_muc(text, "Chấm hai trục"))
    muc = {}
    for h in truc:
        k = khong_dau(o(h, 0))
        ten = "attribution" if k.startswith("attribution") else "autonomy" if k.startswith("autonomy") else None
        if ten and re.match(r"(thap|trung binh|cao)\b", khong_dau(o(h, 1))) and so_chu(o(h, 2)) >= 4:
            muc[ten] = khong_dau(o(h, 1))
    if len(muc) < 2:
        X("Hai trục: mỗi trục cần mức (Thấp / Trung bình / Cao) và bằng chứng (ít nhất 4 chữ)")
        van_de = True
    sp = [h for h in bang(lay_muc(text, "Hai sản phẩm thật")) if o(h, 0)]
    thieu = [o(h, 0) for h in sp if not (re.search(r"https?://", o(h, 4)) and re.search(NGAY_THANG, o(h, 5))
                                        and o(h, 2) and o(h, 3))]
    can = 1 if BAN_90 else 2
    if thieu:
        X(f"Sản phẩm so sánh thiếu đơn vị đếm, giá, link hoặc ngày tra (dd/mm/yyyy): {', '.join(thieu)}")
        van_de = True
    if len(sp) == 0:
        X("Chưa có sản phẩm thật nào để so")
        van_de = True
    elif len(sp) < can:
        W(f"Mới có {len(sp)} sản phẩm so sánh; bản 120 phút cần 2 (bản 90 phút: 1)")
    note = lay_muc(text, "Decision Note") or ""
    cau = [bo_comment(m.group(1)) for m in re.finditer(r"^\s*\d\.\s*[^:\n]*:(.*)$", note, flags=re.M)]
    if len([c for c in cau if so_chu(c) >= 6]) < 3:
        X("Decision Note: chưa đủ 3 câu (mỗi câu ít nhất 6 chữ)")
        van_de = True
    else:
        don_vi = khong_dau(cau[0])
        if not re.search(r"seat|ghe|nguoi dung|usage|luong dung|luot|outcome|ket qua|hybrid|ket hop|job|hoi thoai",
                         don_vi):
            W("Decision Note câu 1 chưa nói rõ đơn vị: Seat / Usage / Outcome / Hybrid")
        if re.search(r"outcome|ket qua", don_vi) and not re.search(r"hybrid|ket hop", don_vi) \
                and muc.get("attribution", "").startswith("thap"):
            W("Chọn outcome khi attribution Thấp: RUBRIC §2 tối đa 6/15 nếu không có bằng chứng attribution")
    hybrid = nhan(lay_muc(text, "Nếu chọn hybrid") or "", "Phần nền cố định mua được")
    if not hybrid:
        X("Mục hybrid: ghi phần nền mua được gì, hoặc 'Không chọn hybrid'")
        van_de = True
    if not van_de:
        OK(f"Đủ hai trục có bằng chứng, {len(sp)} sản phẩm có link và ngày tra, Decision Note 3 câu")


# ---------------------------------------------------------------- Trạm 3
BAN_DO_3 = [
    ("chi phi moi job (chia", [("cost", "B40")]),
    ("gia san", [("price", "B23"), ("price", "B24")]),
    ("gia tran", [("price", "B29"), ("price", "B30")]),
    ("gia ban", [("price", "B6")]),
    ("bien lai gop", [("price", "B21")]),
    ("nguong song con", [("price", "B34")]),
    ("eval hien tai", [("price", "B33")]),
    ("chi phi ai mot job, khong cache", [("cost", "B19")]),
    ("chi phi ai mot job, co cache", [("cost", "B20")]),
    ("cache tiet kiem", [("cost", "B21")]),
    ("tong chi phi mot thang", [("cost", "B38")]),
    ("chi phi moi job thu", [("cost", "B39")]),
]


def kiem_tram3(f):
    print("\nTrạm 3 · ngay-28/3-cost-price.md")
    text = doc_md(NGAY / "3-cost-price.md")
    sau = bang(lay_muc(text, "Sáu con số"))
    if len(sau) < 7:
        X("Không thấy bảng 'Sáu con số' đủ 7 dòng. Lấy lại khung từ repo lớp.")
    else:
        doi_chieu("Sáu con số", [(o(h, 0), o(h, 1)) for h in sau], f, BAN_DO_3)
    doi_chieu("Số đi kèm", [(o(h, 0), o(h, 1)) for h in bang(lay_muc(text, "Số đi kèm"))], f, BAN_DO_3)
    hitl = lay_muc(text, "Biến thể HITL") or ""
    chon = nhan(hitl, "Chọn")
    m = re.match(r"\s*(biến thể\s*)?([AB])\b", chon, flags=re.I)
    if not m:
        X("Biến thể HITL: dòng 'Chọn' phải là A hoặc B")
    elif f is not None and f["cost"].chu("B31") and m.group(2).upper() != f["cost"].chu("B31").upper():
        X(f"Biến thể HITL: md chọn {m.group(2)} nhưng cost!B31 là {f['cost'].chu('B31')}")
    if so_chu(nhan(hitl, "Lý do (một câu)")) < 8:
        X("Biến thể HITL: chưa có lý do một câu")
    if so_chu(nhan(lay_muc(text, "Giá trần") or "", "Lý do chọn")) < 8:
        X("Giá trần: chưa nói chọn cách nào và vì sao")
    nguong = nhan(lay_muc(text, "Ngưỡng sống còn") or "", "Một câu")
    if so_chu(nguong) < 8:
        X("Ngưỡng sống còn: chưa viết câu so ngưỡng với eval hiện tại")
    elif len(re.findall(r"\d+", nguong)) < 2:
        W("Ngưỡng sống còn: câu nên có cả ngưỡng và số eval hiện tại")
    elif m and so_chu(nhan(hitl, "Lý do (một câu)")) >= 8:
        OK("Biến thể HITL, lý do chọn trần, câu ngưỡng sống còn đã viết")


# ---------------------------------------------------------------- Trạm 4
BAN_DO_4 = [
    ("doanh thu mot khach moi thang (usd)", [("channel", "B14")]),
    ("doanh thu mot khach moi thang", [("channel", "B13")]),
    ("ngan sach cac ÷", [("channel", "B17")]),
    ("ngan sach cac", [("channel", "B16")]),
    ("chi phi that", [("channel", "B6")]),
    ("bien lai gop neu chia", [("channel", "B18")]),
]
KENH = {"plg": r"\bplg\b", "sales-led": r"\bsales[- ]led\b", "partner-led": r"\bpartner[- ]led\b"}


def kenh_trong(text):
    k = khong_dau(text)
    return [ten for ten, mau in KENH.items() if re.search(mau, k)]


def kiem_tram4(f):
    print("\nTrạm 4 · ngay-28/4-channel.md")
    text = doc_md(NGAY / "4-channel.md")
    van_de = False
    pm = [h for h in bang(lay_muc(text, "Pain moment")) if o(h, 1)]
    if len(pm) < 3:
        X("Pain moment: chưa đủ 3 phần (mấy giờ, đang làm gì, đang nhìn vào app nào)")
        van_de = True
    else:
        if not re.search(r"\d", o(pm[0], 1)):
            W("Pain moment: 'Mấy giờ' chưa có giờ cụ thể (ví dụ 21h)")
        if re.search(r"khi (khach|phu huynh|nguoi dung) can", khong_dau(" ".join(o(h, 1) for h in pm))):
            W("Pain moment nghe chung chung ('khi khách cần…'): mấy giờ, ở đâu, đang nhìn vào gì?")
    diem = nhan(lay_muc(text, "Điểm nhúng") or "", "Sản phẩm nằm ở")
    if so_chu(diem) < 4:
        X("Điểm nhúng: chưa ghi sản phẩm nằm ở đâu")
        van_de = True
    elif re.search(r"\bweb(site)?\b", khong_dau(diem)) and not re.search(
            r"chung minh|khong (phai|dung|qua)[^.;]*\bweb", khong_dau(diem)):
        W("Điểm nhúng là website riêng: chứng minh khách mở nó đúng lúc đau, hoặc chọn điểm nhúng khác")
    tien = lay_muc(text, "Tiền nuôi kênh") or ""
    doi_chieu("Tiền nuôi kênh", [(o(h, 0), o(h, 1)) for h in bang(tien)], f, BAN_DO_4)
    if so_chu(nhan(tien, "Kết luận vùng chết")) < 6:
        X("Chưa viết kết luận vùng chết")
        van_de = True
    k90 = lay_muc(text, "Kênh 90 ngày") or ""
    kenh = kenh_trong(nhan(k90, "Kênh"))
    if len(kenh) != 1:
        X(f"Kênh 90 ngày: phải ghi đúng 1 kênh (PLG / Sales-led / Partner-led), đang thấy {len(kenh)}")
        van_de = True
    elif f is not None and kenh_trong(f["channel"].chu("B10")) != kenh:
        X(f"Kênh 90 ngày: md ghi {kenh[0]} nhưng channel!B10 là '{f['channel'].chu('B10')}'")
        van_de = True
    if so_chu(nhan(k90, "Lý do bằng số")) < 8 or not re.search(r"\d", nhan(k90, "Lý do bằng số")):
        X("Kênh 90 ngày: chưa có lý do bằng số")
        van_de = True
    if kenh == ["partner-led"]:
        thieu = [n for n in ("Tên công ty đối tác", "Đối tác được gì ngoài hoa hồng",
                             "Nếu họ bỏ mình ngày mai, họ mất gì")
                 if so_chu(nhan(k90, n)) < 1 or "khong ap dung" in khong_dau(nhan(k90, n))]
        if thieu:
            X("Partner-led thiếu: " + ", ".join(thieu) + " (không có tên công ty: RUBRIC §4 tối đa 8/20)")
            van_de = True
    ke_hoach = bang(lay_muc(text, "Kế hoạch 90 ngày"))
    du = [h for h in ke_hoach if re.search(r"\d", o(h, 1)) and o(h, 2) and o(h, 3)]
    if len(ke_hoach) < 3 or len(du) < 3:
        X("Kế hoạch 90 ngày: mỗi chặng cần mục tiêu bằng số, người chịu trách nhiệm, việc hoặc chỉ số")
        van_de = True
    elif re.search(r"scale|nhan rong|mo rong", khong_dau(o(ke_hoach[0], 1) + " " + o(ke_hoach[0], 3))):
        W("Tháng 1 đã đặt mục tiêu nhân rộng: tháng 1 là học sâu với ít khách, làm tận tay")
    if not van_de:
        OK(f"Pain moment 3 phần, điểm nhúng, đúng 1 kênh ({kenh[0]}), kế hoạch 90 ngày có số và người")


# ---------------------------------------------------------------- Trạm 5
def kiem_tram5():
    print("\nTrạm 5 · ngay-28/5-trust.md")
    text = doc_md(NGAY / "5-trust.md")
    van_de = False
    ba_cau = lay_muc(text, "Ba câu người duyệt mua") or ""
    ngan = []
    for i in (1, 2, 3):
        tl = bo_comment(lay_muc(ba_cau, f"{i}.", cap=3) or "")
        if so_chu(tl) < 15:
            ngan.append(f"câu {i}")
        elif re.search(r"rat chinh xac|luon chinh xac|tuyet doi|khong bao gio sai", khong_dau(tl)):
            W(f"Câu {i}: có cụm chung chung kiểu 'rất chính xác'. Viết cụ thể: số eval, quy trình, cam kết.")
    if ngan:
        X("Ba câu người duyệt mua: chưa trả lời hoặc quá ngắn (dưới 15 chữ): " + ", ".join(ngan))
        van_de = True
    bc = bang(lay_muc(text, "Bộ bằng chứng"))
    loi_bc = []
    for h in bc:
        tt, nd = khong_dau(o(h, 3)), o(h, 4)
        if tt.startswith("da co"):
            if so_chu(nd) < 5:
                loi_bc.append(f"{o(h, 0)} (đã có mà chưa ghi nội dung cụ thể)")
        elif tt.startswith("chua co"):
            if not re.search(NGAY_THANG, nd) or so_chu(re.sub(NGAY_THANG, "", nd)) < 2:
                loi_bc.append(f"{o(h, 0)} (chưa có mà thiếu người làm hoặc deadline dd/mm/yyyy)")
        else:
            loi_bc.append(f"{o(h, 0)} (trạng thái phải là 'Đã có' hoặc 'Chưa có')")
    if len(bc) < 6 or loi_bc:
        X("Bộ bằng chứng: " + ("; ".join(loi_bc) if loi_bc else "chưa đủ 6 dòng"))
        van_de = True
    bt = [h for h in bang(lay_muc(text, "Báo cáo tháng")) if o(h, 0)]
    if len(bt) < 3 or any(not re.search(r"\d", o(h, 1)) or not o(h, 2) for h in bt):
        (W if BAN_90 else X)("Báo cáo tháng: cần 3–4 con số, mỗi dòng có giá trị bằng số và vì sao người giữ tiền "
                             "quan tâm")
        van_de = True
    elif len(bt) > 4:
        W(f"Báo cáo tháng có {len(bt)} con số; đề yêu cầu 3–4")
    if any(re.search(r"do chinh xac|accuracy|\bf1\b|precision|recall", khong_dau(" ".join(h))) for h in bt):
        W("Báo cáo tháng dùng ngôn ngữ mô hình (độ chính xác, F1). Nói bằng tiền, vé, giờ công, xếp hạng.")
    if not van_de:
        OK(f"Ba câu trả lời, bộ bằng chứng 6 dòng, báo cáo tháng {len(bt)} con số")


# ---------------------------------------------------------------- Trạm 6
BAN_DO_6 = [
    ("chi phi moi job", [("cost", "B40")]),
    ("san", [("price", "B23"), ("price", "B24")]),
    ("tran", [("price", "B29"), ("price", "B30")]),
    ("gia ban", [("price", "B6")]),
    ("bien lai gop", [("price", "B21")]),
    ("nguong song con", [("price", "B34")]),
    ("eval hien tai", [("price", "B33")]),
    ("ngan sach cac", [("channel", "B16")]),
    ("chi phi that", [("channel", "B6")]),
    ("gap", [("channel", "B17")]),
]
NHAN_6 = ["Túi tiền", "Người duyệt chi", "Bị so với", "Phạm vi", "Value metric", "Vì sao", "Chi phí mỗi job", "Sàn",
          "Trần", "Giá bán", "Biên lãi gộp", "Ngưỡng sống còn", "Eval hiện tại", "Pain moment", "Điểm nhúng",
          "Kênh 90 ngày", "Ngân sách CAC", "Chi phí thật", "Gấp", "Tháng 1", "Tháng 2–3", "Tháng 4+", "Bịa",
          "Dữ liệu", "Nếu ngừng hoạt động", "Bằng chứng đã có", "Còn thiếu (deadline)",
          "Báo cáo tháng cho người giữ tiền"]


def cac_o_6(text):
    """{nhãn bỏ dấu: giá trị} từ các dòng '- Nhãn: giá trị · Nhãn: giá trị → Nhãn: giá trị'."""
    kq = {}
    for dong in text.splitlines():
        s = dong.strip()
        if not s.startswith(("-", "*")):
            continue
        for phan in re.split(r"\s+[·→]\s+", s.lstrip("-* ")):
            m = re.match(r"\**([^:?*]+?)\s*[:?]\**\s*(.*)$", phan)
            if m:
                kq[khong_dau(m.group(1))] = bo_comment(m.group(2)).strip()
    return kq


def kiem_tram6(f):
    print("\nTrạm 6 · ngay-28/ONE-PAGER.md")
    text = doc_md(NGAY / "ONE-PAGER.md")
    van_de = False
    tieu_de = next((bo_comment(d) for d in text.splitlines() if d.startswith("# ")), "")
    phan = [p.strip() for p in tieu_de.lstrip("# ").split("·")]
    if len(phan) < 3 or not phan[1] or not re.search(NGAY_THANG, phan[2]):
        X("Tiêu đề: '# MONETIZATION ONE-PAGER · Tên sản phẩm · dd/mm/yyyy' chưa đủ tên sản phẩm và ngày")
        van_de = True
    if so_chu(nhan(text, "Một câu")) < 8:
        X("Chưa có 'Một câu' (câu định vị đã chọn)")
        van_de = True
    thieu_o = [f"ô {i}" for i, t in enumerate(("1 · Ai trả tiền", "2 · Trả theo cái gì", "3 · Gặp khách ở đâu",
                                                "4 · Vì sao họ tin"), 1) if lay_muc(text, t) is None]
    if thieu_o:
        X("Thiếu tiêu đề " + ", ".join(thieu_o) + ". Giữ nguyên 4 tiêu đề '## 1 · …' đến '## 4 · …'.")
        van_de = True
    kv = cac_o_6(text)
    if not re.search(r"nhận\s+\S.*/\s*để người\s*:\s*\S", kv.get("pham vi", ""), flags=re.I):
        kv["pham vi"] = ""  # cần cả hai vế: "nhận …" và "để người: …"
    trong = [n for n in NHAN_6 if not kv.get(khong_dau(n))]
    if trong:
        X("ONE-PAGER còn trống: " + ", ".join(trong) + (" (Phạm vi cần cả 'nhận …' và 'để người: …')"
                                                         if "Phạm vi" in trong else ""))
        van_de = True
    doi_chieu("Số trên ONE-PAGER", [(n, kv.get(khong_dau(n), "")) for n in
                                    ("Chi phí mỗi job", "Sàn", "Trần", "Giá bán", "Biên lãi gộp", "Ngưỡng sống còn",
                                     "Eval hiện tại", "Ngân sách CAC", "Chi phí thật", "Gấp")
                                    if kv.get(khong_dau(n))], f, BAN_DO_6)
    if f is not None and kv.get("kenh 90 ngay") and kenh_trong(kv["kenh 90 ngay"]) != kenh_trong(
            f["channel"].chu("B10")):
        X(f"Kênh 90 ngày trên ONE-PAGER khác channel!B10 ('{f['channel'].chu('B10')}'), hoặc ghi nhiều hơn 1 kênh")
        van_de = True
    so_tu = so_chu(bo_comment(text))
    if so_tu > 550:
        X(f"ONE-PAGER dài {so_tu} chữ: không còn là một trang. Cắt xuống khoảng 450 chữ.")
        van_de = True
    elif so_tu > 450:
        W(f"ONE-PAGER dài {so_tu} chữ: in thử xem có vừa một mặt giấy không")
    if not van_de:
        OK(f"Đủ 4 ô và mọi nhãn, khoảng {so_tu} chữ")


# ---------------------------------------------------------------- AI log
def kiem_ai_log():
    print("\nAI log · ngay-28/AI_SUPPORT_LOG.md")
    p = NGAY / "AI_SUPPORT_LOG.md"
    if not p.exists():
        X("Thiếu ngay-28/AI_SUPPORT_LOG.md")
        return
    hang = [h for h in bang(bo_comment(doc_md(p))) if sum(1 for x in h[:4] if x) >= 4]
    if len(hang) < 2:
        X(f"AI log mới có {len(hang)} dòng đủ 4 cột (Prompt, AI nói, Quyết định, Vì sao). AI log một dòng: 0 điểm.")
        return
    qd = [khong_dau(o(h, 2)) for h in hang]
    nhan_ = sum(1 for q in qd if q.startswith(("chap nhan", "mot phan")))
    tu_choi = sum(1 for q in qd if q.startswith("tu choi"))
    la = [o(h, 2) for h, q in zip(hang, qd) if not q.startswith(("chap nhan", "mot phan", "tu choi"))]
    if la:
        X(f"AI log: cột Quyết định phải là Chấp nhận / Từ chối / Một phần, đang có: {', '.join(la)}")
    if not nhan_ or not tu_choi:
        X("AI log cần ít nhất một lần Chấp nhận (hoặc Một phần) và một lần Từ chối, kèm lý do")
    if len(hang) < 3:
        W(f"AI log mới có {len(hang)} dòng. Mỗi trạm có một prompt phản biện; ghi mỗi lần dùng AI.")
    if not la and nhan_ and tu_choi:
        OK(f"AI log có {len(hang)} dòng: {nhan_} chấp nhận / một phần, {tu_choi} từ chối")


def main():
    global GOC, NGAY, FILE_EXCEL, BAN_90
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    BAN_90 = "--ban-90-phut" in sys.argv
    if args:
        GOC = Path(args[0]).resolve()
        NGAY = GOC / "ngay-28"
        FILE_EXCEL = NGAY / "3-cost-price.xlsx"
        if not (GOC / "README.md").exists():
            print(f"  ✗ {GOC} không phải thư mục repo bài làm (không có README.md).")
            sys.exit(1)
        print(f"Kiểm bài Lab 28 · {GOC.name} · chỉ kiểm hình thức{' · bản 90 phút' if BAN_90 else ''}\n")
    else:
        print(f"Kiểm bài Lab 28 · chỉ kiểm hình thức{' · bản 90 phút' if BAN_90 else ''}\n")
    bai = kiem_readme()
    f = kiem_excel(bai)
    thieu = [n for n in ("1-who-pays.md", "2-value-metric.md", "3-cost-price.md", "4-channel.md", "5-trust.md",
                         "ONE-PAGER.md") if not (NGAY / n).exists()]
    for n in thieu:
        X(f"Thiếu ngay-28/{n}. Lấy lại khung từ repo lớp.")
    for ten, ham in (("1-who-pays.md", kiem_tram1), ("2-value-metric.md", kiem_tram2),
                     ("3-cost-price.md", lambda: kiem_tram3(f)), ("4-channel.md", lambda: kiem_tram4(f)),
                     ("5-trust.md", kiem_tram5), ("ONE-PAGER.md", lambda: kiem_tram6(f))):
        if ten not in thieu:
            ham()
    kiem_ai_log()
    print()
    if loi:
        print(f"Chưa sẵn sàng nộp: {len(loi)} lỗi ✗, {len(canh_bao)} cảnh báo !")
        print(f"Sửa xong, lưu lại file Excel, rồi chạy lại: {PY} scripts/kiem_nop_bai.py")
        sys.exit(1)
    print(f"Sẵn sàng nộp ({len(canh_bao)} cảnh báo ! cần đọc lại). Commit, push, rồi nộp link repo trên LMS.")


if __name__ == "__main__":
    main()
