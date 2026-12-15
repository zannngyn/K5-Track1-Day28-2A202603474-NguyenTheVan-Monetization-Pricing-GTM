# Trạm 3 · Chi phí và giá (ô 2, phần số)

Cách làm: [docs/05](../docs/05-tram-3-chi-phi-va-gia.md). Mọi số chép từ [`3-cost-price.xlsx`](3-cost-price.xlsx), tab `cost` và `price`. Chạy `python3 scripts/tom_tat.py` (Windows: `py scripts/tom_tat.py`) để in số. Giữ nguyên chữ ở cột "Con số" để script đối chiếu được.

## Sáu con số

| Con số | Giá trị | Ở đâu trong file |
|---|---|---|
| Chi phí mỗi job (chia cho job hoàn thành) | 171 đ | cost, B40 |
| Giá sàn (3 ×) | 512 đ | price, B23 (mỗi job) hoặc B24 (mỗi đơn vị tính tiền) |
| Giá trần (cách bạn chọn) | 8.689 đ/bài (2.100.000 đ/tháng) | price, B29 (một tháng) hoặc B30 (mỗi đơn vị tính tiền) |
| Giá bán đề xuất | 700 đ | price, B6 |
| Biên lãi gộp | 75,6% | price, B21 |
| Ngưỡng sống còn | 52,3% | price, B34 |
| Eval hiện tại | 85,7% | price, B33 |

## Số đi kèm

| Con số | Giá trị | Ở đâu trong file |
|---|---|---|
| Chi phí AI một job, không cache (USD) | 0,0010 USD | cost, B19 |
| Chi phí AI một job, có cache (USD) | 0,00093 USD | cost, B20 |
| Cache tiết kiệm | 8,8% | cost, B21 |
| Tổng chi phí một tháng | 41.260 đ | cost, B38 |
| Chi phí mỗi job thử | 146 đ | cost, B39 |

## Biến thể HITL

- Chọn: A
- Lý do (một câu): Nhân viên shop tự xử lý các dòng `ĐÁNH DẤU` (thiếu giá nhập, thiếu `chat_lieu`, hết hàng) vì chỉ shop có dữ liệu kho gốc, nên startup chỉ tính chi phí QA nội bộ 5% (`14.100đ/tháng`) vào giá vốn thay vì gánh thêm `120.978đ/tháng` chuyển người ở Biến thể B.

## Giá trần: chọn cách nào

- Lý do chọn: Trần theo nhân công (`50–70%` lương CTV `3.000.000đ/tháng` từ Day 24) ra `1,5 – 2,1 triệu đ/tháng`, còn trần theo giá trị (`10–25%` giá trị `2.900.088đ/tháng` từ `12` phút tiết kiệm/bài × `60.000đ/giờ`) ra `290.009 – 725.022đ/tháng` (chênh nhau `2,9` lần ở mức cao); chọn **Nhân công (`2.100.000đ/tháng` ≈ `8.689đ/bài`)** vì chủ shop dễ tự kiểm nhất qua khoản tiền chuyển khoản trả CTV hằng tháng.

## Ngưỡng sống còn

- Một câu: Ngưỡng sống còn containment là `52,3%` (biên trực tiếp ≥ 60%), thấp hơn eval hiện tại `v2` Day 21 (`85,7%`, chỉ `28` ca, khoảng tin cậy 95% `68,5–94,3%`) đúng `33,4` điểm %; nếu tính sau chia `25%` doanh thu cho đối tác Pancake (`525đ/bài` thực thu, vẫn trên giá sàn `512đ`) thì ngưỡng sống còn nâng lên `69,7%` (dư `16,0` điểm %) và đầu vào nhạy cảm nhất là hạ tầng mỗi shop `L3 = 20.000đ/tháng` (tăng `2×` sẽ đẩy giá sàn lên `760đ > 700đ`).
