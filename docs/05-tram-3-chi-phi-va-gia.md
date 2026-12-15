# Trạm 3 · Chi phí và giá (ô 2, phần số) · trạm nặng nhất

0:40–1:10 (30 phút) · Tab `cost` và `price` của [`3-cost-price.xlsx`](../ngay-28/3-cost-price.xlsx) · [`ngay-28/3-cost-price.md`](../ngay-28/3-cost-price.md)

**Hiểu.** Giá sàn đi từ chi phí của bạn. Giá trần đi từ thứ khách đang chi. Giá bán nằm giữa. Và mô hình nào cũng có một biến mà nếu tụt dưới ngưỡng thì gãy.

Ô vàng là đầu vào (cột B) và nguồn (cột D). Ô **xanh dương** là chỗ bạn **tự viết công thức**; cột E có gợi ý cách tính bằng lời. Ô xanh lá tự kiểm cho bạn.

## Làm

1. **Chi phí AI cho một job** (`cost` dòng 6–22). Nhập số lượt, token, giá; viết công thức cho hai phương án: không cache (B19) và có cache (B20). Ghi % tiết kiệm (B21). Quy ra đồng ở B22.
2. **Cộng đủ 4 lớp** cho một tháng: API, hạ tầng, HITL, retry (`cost` dòng 24–38). Không ô nào bằng 0 mà không có lý do. Retry chưa đo thì dùng 5–10% và ghi là ước tính.
3. **Chọn biến thể HITL** (`cost` B31) và viết một câu lý do (cột D và `3-cost-price.md`):
   - Biến thể A: khách tự xử lý ca chuyển người, chỉ QA nội bộ vào chi phí của bạn.
   - Biến thể B: bạn bán dịch vụ trọn gói hoặc bán theo kết quả, phần chuyển người vào thẳng chi phí của bạn.

   Dòng 36 tính chi phí chuyển người **nếu** bạn nhận về, để bạn thấy hai biến thể chênh bao nhiêu; dòng 37 chỉ đưa khoản đó vào tổng khi chọn B.
4. **Chia cho số job hoàn thành**, không phải số job thử. Ghi cả hai con số (B39 và B40) để thấy chênh bao nhiêu (B41).
5. **Giá sàn** = 3 × chi phí mỗi job (`price` B23; quy ra đơn vị tính tiền ở B24).
6. **Giá trần**, tính cả hai cách (`price` dòng 10–16, 25–30):
   - Theo nhân công: 50–70% chi phí người đang làm việc đó.
   - Theo giá trị: 10–25% giá trị tạo ra.

   Nếu hai cách chênh nhau nhiều, chọn cách **khách dễ tự kiểm nhất**, vì đó là cái họ sẽ dùng để so (B16).
7. **Giá bán đề xuất** (B6) và **biên lãi gộp** (B21). Mục tiêu từ 60% trở lên; dưới 50% là nguy hiểm; trên 85% thì gần như chắc bạn quên một khoản.
8. **Ngưỡng sống còn** (B32–B34). Giải: containment (hoặc tỷ lệ việc xong) tối thiểu bao nhiêu để biên lãi gộp ≥ 60% ở giá bạn chọn? So với số eval hiện tại (B33). Nếu đang dưới ngưỡng, viết một câu: tăng containment, tăng giá, hay đổi biến thể HITL?
9. Lưu file, chạy `python3 scripts/tom_tat.py`, chép số vào `3-cost-price.md`.

**Bắt buộc có 6 con số** (bảng "Sáu con số" trong `3-cost-price.md`):

```
Chi phí mỗi job (chia cho job hoàn thành)  = ______
Giá sàn (3 ×)                             = ______
Giá trần (cách bạn chọn)                   = ______
Giá bán đề xuất                            = ______
Biên lãi gộp                               = ______ %
Ngưỡng sống còn                            = ______ %   (eval hiện tại: ______ %)
```

## Prompt với AI

Dán bảng giả định của bạn vào cuối.

```text
Act as a ruthless CFO and a skeptical infrastructure engineer. Review the cost-per-job model below.
Do NOT rewrite my numbers. Stress test it:
1. MISSING COSTS: which categories did I omit or underestimate for this product type (retry, human-in-the-loop and who bears it, logging, eval runs, storage growth)?
2. DENOMINATOR: am I dividing by jobs attempted or jobs completed? Recalculate with completed jobs only.
3. TOKEN MATH: recompute my model cost per job from my token counts and prices. Flag any arithmetic error. How much does caching save?
4. BREAKEVEN: solve for the minimum containment rate that gives 60% gross margin at my proposed price. Show the algebra. Then show gross margin at 50%, 60%, 70%, 80%, 90%.
5. THE ONE NUMBER THAT KILLS ME: the single input that, if wrong by 2x, breaks the model.
Use my numbers, show your arithmetic, answer in Vietnamese. Do not be encouraging.
[paste your assumptions]
```

**Soát lại.** AI tính sai số học khá thường. Mọi con số AI đưa ra, đối chiếu lại bằng công thức trong file (vùng nháp từ cột G trở đi). Phép tính nào lệch, ghi vào AI log.

## Tránh

- Chỉ tính tiền API.
- Chia cho job thử (ô tự kiểm `cost` B51 báo `Sai: đang chia cho job THỬ`).
- Retry = 0.
- Neo giá theo ChatGPT 20 đô.
- Gõ số tay vào ô xanh dương: số đó không truy được về phép tính nào.

Kẹt thì tự hỏi: "Bạn chia cho số cuộc thử hay số cuộc xong?" và "Containment tụt 10 điểm thì biên lãi gộp còn bao nhiêu?"

## Xong khi

File có đủ phép tính (ô xanh dương là công thức, ô xanh lá báo `Đạt` hoặc bạn đã giải thích chỗ `Xem lại`), `3-cost-price.md` có 6 con số, biến thể HITL kèm lý do, và một câu về ngưỡng sống còn.
