# Chấm điểm · Ngày 28

Bài chấm **lý do và phép tính**, không chấm lựa chọn. Chọn đếm theo người, theo lượng dùng hay theo kết quả, chọn PLG, sales-led hay partner-led đều có thể đủ điểm, miễn là lý do đứng được và số truy được về file Excel. Thành thật về khoảng trống được điểm cao hơn bịa nội dung.

Làm cá nhân, chấm từng người trên repo của bạn, ở commit cuối trước 23:59 cùng ngày học. TA mở file Excel, đối chiếu 6 con số ở Trạm 3 với One-Pager.

## Thang 100 điểm

Mã (1a, 1b, …) dùng để TA ghi nhận xét; điểm từng mã giữ đúng đề bài.

### §1 · Ai trả tiền · 10 điểm · [`1-who-pays.md`](ngay-28/1-who-pays.md)

| Mã | Điểm | Đạt khi |
|---|---|---|
| 1a | 3 | Hai câu định vị, chọn theo túi tiền |
| 1b | 3 | Lần ngược 4 bước có người duyệt |
| 1c | 2 | Phạm vi nói thật |
| 1d | 2 | Job theo giá trị, đếm được |

**Không có điểm khi:** "Nền tảng AI cho…" mà không biết túi nào; job = "một request".

### §2 · Đếm cái gì · 15 điểm · [`2-value-metric.md`](ngay-28/2-value-metric.md)

| Mã | Điểm | Đạt khi |
|---|---|---|
| 2a | 5 | Chấm hai trục có bằng chứng |
| 2b | 6 | Decision Note đứng được, kể cả khi lệch ma trận |
| 2c | 4 | 2 sản phẩm thật có link, ngày tra |

**Không có điểm khi:** chọn theo cảm tính. Chọn outcome không có bằng chứng attribution: **tối đa 6/15**.

### §3 · Chi phí và giá · 25 điểm · tab `cost`, `price` và [`3-cost-price.md`](ngay-28/3-cost-price.md)

| Mã | Điểm | Đạt khi |
|---|---|---|
| 3a | 7 | Đủ 4 lớp (API, hạ tầng, HITL, retry), biến thể HITL có lý do |
| 3b | 5 | Chia cho job hoàn thành |
| 3c | 5 | Sàn và trần tính đúng, giá bán trong hành lang |
| 3d | 3 | Biên lãi gộp hợp lý |
| 3e | 5 | Ngưỡng sống còn có phép tính và so với eval |

**Trừ điểm:** retry hoặc HITL = 0 không lý do: **trừ 8**. Chia cho job thử: **trừ 5**. Biên lãi gộp trên 85% không giải thích: coi như bỏ sót chi phí.

### §4 · Gặp khách ở đâu · 20 điểm · tab `channel` và [`4-channel.md`](ngay-28/4-channel.md)

| Mã | Điểm | Đạt khi |
|---|---|---|
| 4a | 6 | Pain moment 3 phần và điểm nhúng cụ thể |
| 4b | 6 | Ngân sách CAC so với chi phí thật, có kết luận vùng chết |
| 4c | 3 | Đúng 1 kênh |
| 4d | 5 | 90 ngày có số, có người, tháng 1 là học |

**Không có điểm khi:** pain moment chung chung (0 điểm phần 4a). Nhiều hơn 1 kênh: **trừ 5**. Partner-led không có tên công ty: **tối đa 8/20**.

### §5 · Vì sao họ tin · 15 điểm · [`5-trust.md`](ngay-28/5-trust.md)

| Mã | Điểm | Đạt khi |
|---|---|---|
| 5a | 6 | Ba câu trả lời bằng văn bản, cụ thể cho sản phẩm |
| 5b | 6 | Bộ bằng chứng nối về Day 21–27, ô thiếu có deadline |
| 5c | 3 | Báo cáo tháng nói bằng ngôn ngữ người giữ tiền |

**Không có điểm khi:** câu trả lời kiểu "AI rất chính xác"; ô trống không deadline.

### §6 · One-Pager và AI log · 15 điểm · [`ONE-PAGER.md`](ngay-28/ONE-PAGER.md), README mục 2, [`AI_SUPPORT_LOG.md`](ngay-28/AI_SUPPORT_LOG.md)

| Mã | Điểm | Đạt khi |
|---|---|---|
| 6a | 6 | Một trang, đủ 4 ô, số khớp file Excel |
| 6b | 4 | Test người lạ có ghi lại và đã sửa |
| 6c | 5 | AI log có chấp nhận, từ chối kèm lý do |

**Không có điểm khi:** số trên trang khác file Excel; AI log một dòng.

## Mức

| Mức | Điểm | Ý nghĩa |
|---|---|---|
| Xuất sắc | 90–100 | Đem trang này đi gặp khách hoặc nhà đầu tư được ngay |
| Tốt | 75–89 | Trình sếp được, cần làm rõ 1–2 con số |
| Đạt | 60–74 | Hiểu khái niệm, số liệu còn yếu |
| Cần làm lại | 40–59 | Sai một khái niệm lõi: chia cho job thử, quên HITL, kênh không có số |
| Chưa đạt | dưới 40 | Chưa đủ mức tối thiểu |

## Dùng AI

Không trừ điểm vì dùng AI nhiều. Chỉ trừ khi khai thiếu, hoặc chép nguyên văn AI mà không kiểm. Số AI gợi ý đưa vào bài mà không đối chiếu bằng công thức trong file thì chấm như số không có lý do.

## Tự soi trước khi nộp

| # | Câu hỏi |
|---|---|
| 1 | Câu định vị nói được **phần việc được nhận**, không chỉ công nghệ? Tôi biết ai duyệt chi? |
| 2 | Job định nghĩa theo giá trị và đếm được? |
| 3 | Value metric có bằng chứng attribution, hoặc lý do thị trường nếu lệch khỏi ma trận? 2 sản phẩm so sánh có link? |
| 4 | Chi phí đủ 4 lớp, retry và HITL không bằng 0 vô lý? Chia cho job **hoàn thành**? |
| 5 | Biên lãi gộp nằm trong khoảng hợp lý? Trên 85% thì tôi đã tìm khoản bị quên chưa? |
| 6 | Đã tính ngưỡng sống còn và so với eval? |
| 7 | Pain moment đủ 3 phần? Đúng 1 kênh, có số chứng minh? Partner-led có tên công ty? |
| 8 | Ba câu của người duyệt mua có câu trả lời bằng văn bản? Bộ bằng chứng không ô nào trống? |
| 9 | One-Pager một trang, số khớp file Excel, đã qua test người lạ? |

`python3 scripts/kiem_nop_bai.py` (Windows: `py scripts/kiem_nop_bai.py`) kiểm **hình thức**: đủ ô, đủ nguồn, ô xanh dương là công thức chứ không phải số gõ tay, ô tự kiểm báo gì, đủ mục trong từng file `.md`, đúng 1 kênh, AI log có cả chấp nhận và từ chối, số trong `3-cost-price.md`, `4-channel.md` và ONE-PAGER khớp file Excel. Dòng `✓` chỉ nói phần đó đã điền đủ, không nói đã đạt. Script không biết lý do của bạn có đứng được không: 9 câu trên bạn tự trả lời, và TA chấm.
