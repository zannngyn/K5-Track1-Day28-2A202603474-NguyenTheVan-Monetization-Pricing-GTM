# Lab Ngày 28 · Monetization One-Pager: từ chạy được đến bán được

120 phút · Làm cá nhân · Nộp link repo GitHub trước 23:59 cùng ngày học

Không cần code. Cần Excel hoặc Google Sheets, và một công cụ chat AI (ChatGPT, Claude hoặc Gemini, bản miễn phí là đủ) để **phản biện** bài của bạn. Dùng AI thoải mái, miễn là khai trong AI log. Không dán dữ liệu khách hàng thật hay thông tin mật vào công cụ AI công cộng.

## Đề bài

Sáng nay bạn nghe câu chuyện BIVA: một sản phẩm chạy tốt, demo ai cũng khen, mà năm đầu không bán được. Chỉ sau khi trả lời đúng bốn câu hỏi, BIVA mới có người ký. Chiều nay, một nhà đầu tư (hoặc sếp của bạn) hỏi:

> "Sản phẩm chạy rồi. Em nói xem: ai trả tiền, trả theo cái gì, gặp khách ở đâu, và vì sao họ tin? Một trang thôi."

Trong 120 phút, bạn viết **Monetization One-Pager** cho một sản phẩm AI, đúng bốn ô như trang của BIVA trên slide. Mỗi con số trên trang phải truy được về một phép tính trong file Excel của bạn.

Bạn đi qua 6 trạm. Trạm 1–5 mỗi trạm làm ra một phần của trang, trạm 6 ráp lại:

```
1 Ai trả tiền  →  2 Đếm cái gì  →  3 Chi phí và giá  →  4 Gặp khách ở đâu  →  5 Vì sao họ tin  →  6 Ráp One-Pager
   (ô 1)            (ô 2)            (ô 2, phần số)       (ô 3)                  (ô 4)                (một trang)
```

| Phần | Bạn làm gì | File | Điểm |
|---|---|---|---|
| §1 Ai trả tiền | Hai câu định vị, túi tiền, người duyệt chi, định nghĩa "một việc" (job) | `1-who-pays.md` | 10 |
| §2 Đếm cái gì | Value metric có lý do theo Attribution × Autonomy, 2 sản phẩm thật để so, có link | `2-value-metric.md` | 15 |
| §3 Chi phí và giá | Chi phí mỗi việc đủ 4 lớp, chia cho việc **hoàn thành**, giá sàn, giá trần, biên lãi gộp, ngưỡng sống còn | Tab `cost`, `price`; `3-cost-price.md` | 25 |
| §4 Gặp khách ở đâu | Pain moment đủ 3 phần, điểm nhúng cụ thể, đúng 1 kênh có số chứng minh, kế hoạch 90 ngày | Tab `channel`; `4-channel.md` | 20 |
| §5 Vì sao họ tin | Trả lời 3 câu của người duyệt mua, bộ bằng chứng nối về Day 21–27, ô thiếu có deadline | `5-trust.md` | 15 |
| §6 One-Pager và AI log | Một trang đủ 4 ô, qua bài test người lạ, AI log có chấp nhận và từ chối | `ONE-PAGER.md`, README mục 2, `AI_SUPPORT_LOG.md` | 15 |

Mọi file bài làm nằm trong [`ngay-28/`](../ngay-28/). Bài chấm **lý do và phép tính**, không chấm lựa chọn. Chọn đếm theo người, theo lượng dùng hay theo kết quả đều có thể đủ điểm, miễn là lý do đứng được. Thang điểm chi tiết: [RUBRIC](../RUBRIC.md).

Một nguyên tắc cho cả bài:

> Mọi con số trên trang phải trả lời được câu "vì sao là con số này, không phải con số khác?". Số không có lý do là số ảo.

## Thuật ngữ cần nhớ (từ video và buổi present)

| Thuật ngữ | Nghĩa | Nguồn |
|---|---|---|
| Ngân sách phần mềm / nhân sự / vận hành | Ba túi tiền trong công ty khách. Túi quyết định bạn bị so với cái gì | Video 02, present Chương 1 |
| Job | Một đơn vị việc mà **khách coi là giá trị** và bạn đếm được tự động | Present Chương 2 |
| Value metric | Đơn vị bạn đếm để thu tiền: seat, usage, outcome, hybrid | Video 03, present Chương 2 |
| Attribution × Autonomy | Đo được kết quả là nhờ AI không × AI tự làm hay cần người | Present Chương 2 |
| Cost per job | Tổng chi phí để AI làm xong một việc: API, hạ tầng, HITL, retry | Day 24, present Chương 2 |
| HITL | Human in the loop: phần việc người phải làm khi máy không làm xong | Present Chương 2 |
| Giá sàn / giá trần | Sàn ≥ 3 × chi phí mỗi việc · trần = giá trị của cách làm cũ | Present Chương 2 |
| Containment rate | % việc AI tự làm xong, không cần chuyển người. Đến từ eval | Day 21 |
| Pain moment | Lúc khách vướng nhất + nơi họ đang nhìn vào đúng lúc đó | Video 04, present Chương 3 |
| PLG / Sales-led / Partner-led | Ba đường đưa sản phẩm tới tay khách | Video 04, present Chương 3 |
| Vùng chết | Quá đắt để khách tự mua, quá rẻ để nuôi người đi bán | Present Chương 3 |
| Evidence pack | Bộ văn bản trả lời người duyệt mua khi bạn không có mặt | Video 05, present Chương 4 |

## Chuẩn bị (trước giờ lab, 5 phút)

- Tạo repo theo [SUBMISSION](../SUBMISSION.md) ngay từ đầu, chạy `python3 check_setup.py`.
- Mở file [`ngay-28/3-cost-price.xlsx`](../ngay-28/3-cost-price.xlsx) bằng Excel, hoặc tải lên Google Drive và mở bằng Google Sheets. File đã có ba tab `cost`, `price`, `channel` dựng sẵn khung. Mọi phép tính làm trong file, không bấm máy tính rồi chép tay.
- Mở một cửa sổ chat AI, đặt tên **Chat Phản biện**. Bạn làm trước, rồi dán vào cho nó soi. Prompt giữ tiếng Anh để không lệch nghĩa.
- Tỷ giá giả định trong bài: **26.000đ / USD** (đã điền sẵn ở `cost!B5`).
- Giá API trong bài là giá tham khảo. Nếu làm sản phẩm của chính bạn, mở trang giá của nhà cung cấp và **ghi ngày kiểm tra** cạnh mỗi giá (cột D).

## Cách dùng file Excel

| Bạn thấy | Làm gì |
|---|---|
| Ô **vàng** (cột B và cột D) | Nhập đầu vào ở cột B, ghi **nguồn / lý do** ở cột D cùng dòng. Vài ô có sẵn mốc của bài (tỷ giá, 60%, 50–70%, 10–25%, 12 tháng, 50–1.000 USD): giữ nguyên trừ khi có lý do và ghi lý do. Ô vàng cũng nhận công thức (ví dụ `=2*9000000`) |
| Ô **xanh dương** | **Bạn tự viết công thức**, bắt đầu bằng `=`, trỏ về các ô khác (kể cả tab khác: `=cost!B40`). Gõ số tay vào ô xanh dương là lỗi: script báo ✗ |
| Ô **xanh lá** | Tự kiểm, đã có công thức và đã khoá. Chỉ đọc |
| Chữ xám ở cột E "Gợi ý" | Cách lấy số và cách tính bằng lời. Không phải đáp án |
| `Chưa điền` | Còn ô vàng hoặc ô xanh dương trống. Đừng đọc kết quả |
| `Xem lại …`, `Nguy hiểm …` | Câu hỏi để soát: nhập sai thì sửa; số đúng thì giữ và giải thích trong `3-cost-price.md` |
| `Sai: đang chia cho job THỬ` | Lỗi mẫu số, phải sửa |
| Cột G trở đi | Vùng nháp tự do: thêm dòng tính phụ nếu sản phẩm của bạn cần |

**Đơn vị.**
- Mọi số tiền tính bằng **đồng**, trừ dòng ghi USD (giá token, chi phí AI một job, mốc vùng chết). 25 triệu gõ `25000000`. Không gõ chữ "triệu", không gõ dấu chấm phân cách hàng nghìn.
- Phần trăm gõ kèm `%`, ví dụ `70%`. Số thập phân theo kiểu số của máy: `0,1` (kiểu Việt) hoặc `0.1` (kiểu Mỹ). Google Sheets không theo máy mà theo **từng file**: Tệp → Cài đặt → Ngôn ngữ (Việt Nam: gõ `0,1`; Hoa Kỳ: gõ `0.1`).
- Ô số nhận đúng thì chữ số **dồn sang phải**; dồn sang trái là ô đang hiểu thành chữ, công thức sẽ bỏ qua. `kiem_nop_bai.py` báo ✗ cho ô số bị hiểu thành chữ.

**Nguồn.** Mỗi ô vàng có số thì cột D cùng dòng có nguồn hoặc lý do, ít nhất 3 chữ:
- dùng đề: `Đề bài A: 3.000 cuộc hội thoại / tháng` (thêm lý do nếu bạn đổi số của đề);
- số tự đặt: `Giả định: … vì … · sẽ đo bằng …`;
- giá API tự tra: tên mô hình, link, **ngày kiểm tra**;
- ô bằng 0 thì ghi vì sao bằng 0. Bỏ trống không có nghĩa là miễn phí.

**Bố cục ba tab.** Ô hay dùng nhất:

| Tab | Ô | Là gì |
|---|---|---|
| `cost` | B8 · B19 · B20 · B21 | Job hoàn thành · chi phí AI một job không cache, có cache (USD) · % cache tiết kiệm |
| `cost` | B32–B37 · B38 | Bốn lớp chi phí một tháng · **tổng** |
| `cost` | B39 · **B40** | Chi phí mỗi job thử (để so) · **chi phí mỗi job hoàn thành** |
| `price` | B6 · B18 · **B21** | Giá bán · doanh thu một tháng · **biên lãi gộp** |
| `price` | **B23** / B24 · **B29** / B30 | **Giá sàn** mỗi job / mỗi đơn vị · **giá trần** một tháng / mỗi đơn vị |
| `price` | B33 · **B34** | Giá trị hiện tại (eval) · **ngưỡng sống còn** |
| `channel` | B13 · B14 · **B16** · B17 · B18 | Doanh thu một khách (đ, USD) · **ngân sách CAC** · so với chi phí thật · biên sau chia đối tác |

**Lưu file.** Làm bằng Excel, LibreOffice hoặc Google Sheets, theo [bảng trong SUBMISSION](../SUBMISSION.md). Giữ đúng tên `ngay-28/3-cost-price.xlsx` và tên ba tab. Script đọc số đã tính lúc lưu: sửa xong thì lưu rồi mới chạy `python3 scripts/tom_tat.py`.

Các phần nối vào nhau:

```
Job (Trạm 1) → Value metric (Trạm 2) → Chi phí mỗi job, giá, biên, ngưỡng (Trạm 3, tab cost + price)
                                                          ↓
      ONE-PAGER (Trạm 6) ← Bộ bằng chứng (Trạm 5) ← Ngân sách CAC, 1 kênh (Trạm 4, tab channel)
```

## Phản biện bằng AI

Mỗi trạm có một prompt mẫu (tiếng Anh, yêu cầu AI trả lời bằng tiếng Việt). Quy tắc chung: bạn làm trước, dán số **của bạn**, để AI tấn công chỗ yếu. AI hay bịa giá của sản phẩm khác và tính sai số học: mở link tự xem, đối chiếu mọi con số bằng công thức trong file. Quyết định chấp nhận, từ chối hay chấp nhận một phần là của bạn, ghi vào [AI log](08-tram-6-one-pager-va-nop.md#ai-log).
