# Trạm 6 · Ráp One-Pager, test người lạ, nộp

1:45–2:00 (15 phút) · [`ngay-28/ONE-PAGER.md`](../ngay-28/ONE-PAGER.md) · README mục 1–2 · [`AI_SUPPORT_LOG.md`](../ngay-28/AI_SUPPORT_LOG.md)

## Làm

1. Ráp `ONE-PAGER.md` theo khung dưới. **Một trang**, in ra vừa một mặt giấy (khoảng 450 chữ). Mọi con số phải khớp file Excel.
2. **Bài test người lạ (5 phút):** đưa trang cho một bạn khác đọc 2 phút. Bạn ấy phải trả lời được, không hỏi lại quá 3 câu: bạn bán gì, cho ai, tính tiền theo đơn vị nào; mỗi đơn vị có lãi không, con số nào chứng minh; gặp khách ở đâu, vì sao kênh đó. Ghi lại câu bạn ấy hỏi lại và bạn đã sửa gì vào **README mục 2**.
3. Chạy prompt kiểm tra cuối (tùy chọn nếu còn giờ).
4. Viết README **3 dòng trả lời nhà đầu tư** (mục 1).

```
MONETIZATION ONE-PAGER · [Tên sản phẩm] · [ngày]
Một câu: [câu định vị đã chọn]

1 · AI TRẢ TIỀN
Túi tiền: …  ·  Người duyệt chi: …  ·  Bị so với: …
Phạm vi: nhận … / để người: …

2 · TRẢ THEO CÁI GÌ
Value metric: …  ·  Vì sao: (attribution …, autonomy …, thói quen thị trường …)
Chi phí mỗi job: …  ·  Sàn: …  ·  Trần: …  ·  Giá bán: …  ·  Biên lãi gộp: … %
Ngưỡng sống còn: containment ≥ … %  (eval hiện tại … %)

3 · GẶP KHÁCH Ở ĐÂU
Pain moment: [giờ] + [đang làm gì] + [ở đâu]  →  Điểm nhúng: …
Kênh 90 ngày: …  ·  Ngân sách CAC … so với chi phí thật … (… lần)
Tháng 1: …  ·  Tháng 2–3: …  ·  Tháng 4+: …

4 · VÌ SAO HỌ TIN
Bịa? … · Dữ liệu? … · Nếu ngừng hoạt động? …
Bộ bằng chứng: đã có … · còn thiếu … (deadline …)
Báo cáo tháng cho người giữ tiền: [3–4 con số]
```

File `ONE-PAGER.md` trong repo đã dựng sẵn khung này dưới dạng markdown, mỗi ý có nhãn riêng (`Chi phí mỗi job:`, `Sàn:`, `Eval hiện tại:`, `Chi phí thật:`, `Gấp:`, `Bằng chứng đã có:`, `Còn thiếu (deadline):` …). **Giữ nguyên các nhãn**: script đọc giá trị sau nhãn và đối chiếu với file Excel.

## Prompt với AI (kiểm tra cuối)

```text
Here is my Monetization One-Pager: "[paste]"
Read it like a Series A investor who has seen 50 of these today.
1. List every number whose reason is unclear.
2. Check the arithmetic: do cost per job, price, gross margin and the breakeven rate agree with each other?
3. Does the channel follow from the revenue per customer and the pain moment, or were they decided separately?
4. Which sentences are so generic that a competitor could copy them unchanged?
5. Suggest ONE edit that would make this page much more defensible.
Answer in Vietnamese.
```

## Xong khi

One-Pager một trang đủ 4 ô, số khớp file Excel, đã qua test người lạ (README mục 2), README 3 dòng.

## AI log

Ghi vào [`ngay-28/AI_SUPPORT_LOG.md`](../ngay-28/AI_SUPPORT_LOG.md) mỗi lần dùng AI: prompt nào, AI nói gì, bạn **chấp nhận**, **từ chối** hay **chấp nhận một phần**, và vì sao. Cột "Quyết định" ghi đúng một trong ba chữ `Chấp nhận`, `Từ chối`, `Một phần`. Ví dụ:

| Prompt | AI nói | Quyết định | Vì sao |
|---|---|---|---|
| CFO stress test | "Bạn chia cho 3.000 cuộc, phải chia 2.100" | Chấp nhận | Đúng, chi phí mỗi job tăng 43% |
| CFO stress test | "Retry thực tế phải 20%" | Từ chối | Không có căn cứ; giữ 8% theo log chạy thử, ghi là ước tính |
| Value metric | "Nên bán theo lịch học thử" | Một phần | Ghi là hướng sau 6 tháng, khi đo được attribution |

Không trừ điểm vì dùng AI nhiều. Chỉ trừ khi khai thiếu, hoặc chép nguyên văn AI mà không kiểm.

## Nộp bài (trước 23:59 cùng ngày học)

1. Hoàn thiện phần còn dở.
2. **Mở file Excel, lưu, đóng** (Google Sheets: Tệp → Tải xuống → Microsoft Excel, chép đè vào `ngay-28/3-cost-price.xlsx`). Rồi chạy:

```bash
python3 scripts/tom_tat.py
python3 scripts/kiem_nop_bai.py
```

   Windows: `$env:PYTHONUTF8 = "1"` rồi `py scripts/tom_tat.py` và `py scripts/kiem_nop_bai.py`.
3. Sửa hết dòng `✗`. Đọc từng dòng `!` và tự quyết sửa hay giữ. Tự trả lời 9 câu [tự soi trước khi nộp](../RUBRIC.md#tự-soi-trước-khi-nộp).
4. Commit, push, mở repo bằng cửa sổ ẩn danh, rồi dán link repo vào LMS. Chi tiết: [SUBMISSION](../SUBMISSION.md).

## Mang về sau khóa học

- One-Pager là giả thuyết. Sau mỗi 30 ngày, đặt nó cạnh operating dashboard của Day 27: túi tiền, value metric, kênh, mỗi cái cần một đèn báo sớm và một cổng. Giá đổi được, và GitHub cũng đã đổi.
- Giữ một dòng "ngày kiểm tra giá" cho mọi giá API. Giá AI đổi theo tháng.
- Khi đi gặp khách thật, mang bộ bằng chứng theo, đừng để nó nằm trong Google Drive.
