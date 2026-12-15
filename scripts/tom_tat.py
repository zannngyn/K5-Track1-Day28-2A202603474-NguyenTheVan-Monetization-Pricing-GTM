"""In các con số chính trong ngay-28/3-cost-price.xlsx, để chép vào 3-cost-price.md, 4-channel.md và ONE-PAGER.

Cách chạy:  python3 scripts/tom_tat.py            (Windows: py scripts/tom_tat.py)
            python3 scripts/tom_tat.py duong/dan/file.xlsx

Script chỉ đọc, không sửa file. Số in ra là số Excel đã tính lúc bạn lưu file lần cuối:
sửa ô nào thì mở lại bằng Excel / Google Sheets / LibreOffice và lưu, rồi chạy lại.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _chung import FILE_EXCEL, PY, dinh_dang as d, mo_excel  # noqa: E402


def dong(nhan, gia, o="", rong=50):
    print(f"  {nhan:<{rong}} {gia:>22}   {o}")


def main():
    duong = Path(sys.argv[1]) if len(sys.argv) > 1 else FILE_EXCEL
    f = mo_excel(duong)
    if f.thieu_sheet():
        print("  ✗ Thiếu tab: " + ", ".join(f.thieu_sheet()) + ". Dùng đúng file 3-cost-price.xlsx của repo.")
        sys.exit(1)
    chua, tong = f.cong_thuc_chua_tinh()
    if tong and chua > tong * 0.5:
        print(f"  ! {chua}/{tong} ô tự kiểm chưa có giá trị tính sẵn. Mở file bằng Excel, Google Sheets "
              "hoặc LibreOffice, lưu lại (Google Sheets: Tải xuống → .xlsx) rồi chạy lại.\n")
    c, p, k = f["cost"], f["price"], f["channel"]

    def so(b, ref, kieu="so", don_vi=""):
        v = b.so(ref)
        if v is None:
            return b.chu(ref) or "(trống)"
        return d(v, kieu) + (f" {don_vi}" if don_vi else "")

    print(f"Tóm tắt số · {duong.name}\n")
    print("TAB cost · Chi phí mỗi job")
    dong("Job thử / job hoàn thành mỗi tháng", f"{so(c, 'B6')} / {so(c, 'B8')}", "B6, B8")
    dong("Chi phí AI một job: không cache", so(c, "B19", "usd", "USD"), "B19")
    dong("Chi phí AI một job: có cache", so(c, "B20", "usd", "USD"), "B20")
    dong("Cache tiết kiệm", so(c, "B21", "%"), "B21")
    dong("Lớp 1 · API", so(c, "B32", "so", "đ"), "B32")
    dong("Lớp 2 · Retry", so(c, "B33", "so", "đ"), "B33")
    dong("Lớp 3 · Hạ tầng", so(c, "B34", "so", "đ"), "B34")
    dong("Lớp 4 · HITL (QA + chuyển người, biến thể " + (c.chu("B31") or "?") + ")",
         d((c.so("B35") or 0) + (c.so("B37") or 0)) + " đ", "B35 + B37")
    dong("TỔNG chi phí một tháng", so(c, "B38", "so", "đ"), "B38")
    dong("Chi phí mỗi job THỬ (chỉ để so)", so(c, "B39", "so", "đ"), "B39")
    dong("CHI PHÍ MỖI JOB (chia cho job hoàn thành)", so(c, "B40", "so", "đ"), "B40")
    dong("Chia nhầm cho job thử thì thấp hơn", so(c, "B41", "%"), "B41")

    print("\nTAB price · Sáu con số của Trạm 3")
    dong("Chi phí mỗi job (chia cho job hoàn thành)", so(p, "B22", "so", "đ"), "price B22 = cost B40")
    dong("Giá sàn (3 ×) mỗi job / mỗi đơn vị", f"{so(p, 'B23')} / {so(p, 'B24')} đ", "B23 / B24")
    dong(f"Giá trần ({p.chu('B16') or '?'}) một tháng / mỗi đơn vị", f"{so(p, 'B29')} / {so(p, 'B30')} đ",
         "B29 / B30")
    dong("Giá bán đề xuất (đ / đơn vị tính tiền)", so(p, "B6", "so", "đ"), "B6")
    print(f"    đơn vị tính tiền (B5): {p.chu('B5') or '(trống)'}")
    dong("Biên lãi gộp", so(p, "B21", "%"), "B21")
    nguong, hien_tai = p.so("B34"), p.so("B33")
    kieu = "%" if nguong is not None and abs(nguong) <= 1.5 else "x"
    dong(f"Ngưỡng sống còn ({p.chu('B32') or 'biến?'})", so(p, "B34", kieu), "B34")
    dong("Giá trị hiện tại (eval)", so(p, "B33", kieu), "B33")
    dong("Khoảng cách: hiện tại − ngưỡng", so(p, "B44", kieu), "B44")
    dong("Doanh thu / lãi gộp một tháng (một khách)", f"{so(p, 'B18')} / {so(p, 'B20')} đ", "B18 / B20")
    print("  Mốc trần: nhân công " + f"{so(p, 'B25', 'trieu')} – {so(p, 'B26', 'trieu')}"
          + f" · giá trị {so(p, 'B27', 'trieu')} – {so(p, 'B28', 'trieu')} (một tháng)")

    print("\nTAB channel · Tiền nuôi kênh")
    dong("Doanh thu một khách mỗi tháng", f"{so(k, 'B13', 'so', 'đ')} ≈ {so(k, 'B14', 'x', 'USD')}", "B13, B14")
    dong("Ngân sách CAC", so(k, "B16", "so", "đ"), "B16")
    dong("Chi phí thật để có một khách bằng người đi bán", so(k, "B6", "so", "đ"), "B6")
    dong("Ngân sách CAC ÷ chi phí thật", so(k, "B17", "x", "lần"), "B17")
    dong(f"Biên lãi gộp nếu chia {so(k, 'B7', '%')} cho đối tác", so(k, "B18", "%"), "B18")
    dong("Kênh đã chọn", k.chu("B10") or "(trống)", "B10")
    for r in ("B24", "B25", "B26"):
        print(f"  → {k.chu(r)}")

    print("\nTự kiểm (ô xanh lá)")
    for b, hang in ((c, range(44, 52)), (p, range(37, 44)), (k, range(21, 24))):
        for r in hang:
            print(f"  {b.ten:<8} {b.chu(f'A{r}')[:46]:<46} {b.chu(f'B{r}')}")

    print(f"\nKiểm hình thức trước khi nộp: {PY} scripts/kiem_nop_bai.py")


if __name__ == "__main__":
    main()
