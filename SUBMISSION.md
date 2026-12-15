# Nộp bài · Ngày 28

**Làm cá nhân.** Mỗi người một repo, tự làm file Excel và các file `.md`, tự nộp link trên LMS. Hạn nộp: **23:59 cùng ngày học**. TA chấm commit cuối cùng trước hạn.

1. Từ repo lớp [VinUni-AI20k/K5-Track1-Day28-Monetization-Pricing-GTM](https://github.com/VinUni-AI20k/K5-Track1-Day28-Monetization-Pricing-GTM), chọn **Use this template → Create a new repository**. Tạo repo **Public** tên `K5-Track1-Day28-MaHocVien-HoVaTen-Monetization-Pricing-GTM` (thêm tên lab vào cuối), viết không dấu, không cách; ví dụ `K5-Track1-Day28-2501234-NguyenVanAn-Monetization-Pricing-GTM`. Không có nút template thì tạo repo riêng rồi sao chép nội dung repo lớp. Clone về máy và chạy `python3 check_setup.py` (Windows: `py check_setup.py`).
2. Làm trên nhánh `main` của repo bạn. Không mở pull request vào repo đề bài.
3. **Làm file Excel** bằng một trong các cách dưới. Cách nào cũng phải giữ **đúng tên và chỗ** `ngay-28/3-cost-price.xlsx`, và đúng tên ba tab `cost`, `price`, `channel`.

| Cách | Mở | Lưu lại vào repo |
|---|---|---|
| Excel (Windows, Mac) | Mở thẳng file trong thư mục repo | **Ctrl/Cmd + S**, giữ dạng `.xlsx` |
| LibreOffice | Mở thẳng file | Lưu, chọn **Keep current format** (giữ `.xlsx`) |
| Google Sheets | Tải file lên Drive, mở bằng Google Sheets. Trước khi gõ: **Tệp → Cài đặt → Ngôn ngữ** = Việt Nam (gõ `0,4`) hoặc Hoa Kỳ (gõ `0.4`). Bật **Chia sẻ → Bất kỳ ai có đường liên kết → Người xem**, dán link vào README mục 1 | **Tệp → Tải xuống → Microsoft Excel (.xlsx)**, đổi tên thành `3-cost-price.xlsx`, chép đè vào `ngay-28/` (hoặc **Add file → Upload files** trên GitHub) |
| Mac không có Excel | Dùng Google Sheets hoặc LibreOffice. **Đừng mở bằng Numbers** (bấm đúp file `.xlsx` trên Mac thường mở Numbers): chuột phải → **Open With** | như dòng tương ứng |

   Google Sheets và LibreOffice có thể không khoá ô xanh lá: **đừng gõ vào ô xanh lá**, kể cả khi phần mềm cho gõ. Link Google Sheets chỉ để TA xem thêm: vẫn phải nộp file `.xlsx` trong repo, không nộp file Numbers, PDF hay ảnh chụp thay cho file `.xlsx`. Đóng Excel trước khi commit để không đẩy nhầm file khoá `~$3-cost-price.xlsx`.
4. Viết 6 file `.md` trong `ngay-28/`, README mục 1–2 và `AI_SUPPORT_LOG.md` bằng lời của bạn.
5. Trước khi đẩy lần cuối: **mở file Excel, lưu lại, đóng**, rồi chạy:

```bash
python3 scripts/tom_tat.py
python3 scripts/kiem_nop_bai.py
```

Windows (PowerShell):

```powershell
$env:PYTHONUTF8 = "1"
py scripts/tom_tat.py
py scripts/kiem_nop_bai.py
```

6. Dán link repo vào bài **Lab Submission** của ngày 28 trên LMS (ngay sau bài lab), trước 23:59 cùng ngày học. Link có dạng `https://github.com/ten-github-cua-ban/K5-Track1-Day28-2501234-NguyenVanAn-Monetization-Pricing-GTM`.

## Lối chỉ dùng trình duyệt (không cài gì)

Dùng khi máy không có Git hay Python. Lối này không chạy được script: tự soát các ô tự kiểm (xanh lá) trong file và 9 câu cuối [RUBRIC](RUBRIC.md#tự-soi-trước-khi-nộp).

1. Ở repo lớp, bấm **Use this template → Create a new repository**, đặt tên như bước 1, chọn **Public**.
2. Trong repo của bạn, mở thư mục `ngay-28/`, bấm `3-cost-price.xlsx`, rồi bấm nút **Download raw file** (mũi tên tải xuống, góc phải).
3. Làm file bằng Excel hoặc Google Sheets như bảng trên. Lưu dạng `.xlsx`, tên đúng `3-cost-price.xlsx`.
4. Quay lại repo, **vào thư mục `ngay-28/` trước**, rồi bấm **Add file → Upload files**, kéo file vào, bấm **Commit changes**. Nếu tải lên ở thư mục gốc, repo sẽ có hai file và TA chấm file trong `ngay-28/`.
5. Sửa `README.md` và các file `.md` trong `ngay-28/` ngay trên web: mở file, bấm biểu tượng **bút chì (Edit)**, sửa, rồi **Commit changes**.
6. Nộp link repo trên LMS như bước 6.

Cấu trúc sau khi làm xong:

```
K5-Track1-Day28-2501234-NguyenVanAn-Monetization-Pricing-GTM/
├── README.md                 ← mục 1: họ tên, mã HV, lớp, bài đã chọn (A/B/C), link Google Sheet (quyền xem),
│                               3 dòng trả lời nhà đầu tư · mục 2: test người lạ
└── ngay-28/
    ├── ONE-PAGER.md          ← §6 một trang, 4 ô
    ├── 1-who-pays.md         ← §1
    ├── 2-value-metric.md     ← §2
    ├── 3-cost-price.md       ← §3 sáu con số, biến thể HITL, ngưỡng sống còn
    ├── 3-cost-price.xlsx     ← §3, §4 tab cost, price, channel
    ├── 4-channel.md          ← §4
    ├── 5-trust.md            ← §5
    └── AI_SUPPORT_LOG.md     ← §6
```

Mở link repo (và link Google Sheet) bằng cửa sổ ẩn danh trước khi nộp để chắc chắn giảng viên đọc được. Repo Public: không đưa dữ liệu khách hàng thật, số điện thoại hay thông tin cá nhân của người khác. Mã học viên chỉ ghi của bạn.
