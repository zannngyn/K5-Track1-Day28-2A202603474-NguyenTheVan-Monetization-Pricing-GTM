# Trạm 3 · Chi phí và giá (ô 2, phần số)

Cách làm: [docs/05](../docs/05-tram-3-chi-phi-va-gia.md). Mọi số chép từ [`3-cost-price.xlsx`](3-cost-price.xlsx), tab `cost` và `price`. Chạy `python3 scripts/tom_tat.py` (Windows: `py scripts/tom_tat.py`) để in số. Giữ nguyên chữ ở cột "Con số" để script đối chiếu được.

## Sáu con số

| Con số | Giá trị | Ở đâu trong file |
|---|---|---|
| Chi phí mỗi job (chia cho job hoàn thành) | <!-- Điền --> | cost, B40 |
| Giá sàn (3 ×) | <!-- Điền --> | price, B23 (mỗi job) hoặc B24 (mỗi đơn vị tính tiền) |
| Giá trần (cách bạn chọn) | <!-- Điền --> | price, B29 (một tháng) hoặc B30 (mỗi đơn vị tính tiền) |
| Giá bán đề xuất | <!-- Điền --> | price, B6 |
| Biên lãi gộp | <!-- Điền --> | price, B21 |
| Ngưỡng sống còn | <!-- Điền --> | price, B34 |
| Eval hiện tại | <!-- Điền --> | price, B33 |

## Số đi kèm

| Con số | Giá trị | Ở đâu trong file |
|---|---|---|
| Chi phí AI một job, không cache (USD) | <!-- Điền --> | cost, B19 |
| Chi phí AI một job, có cache (USD) | <!-- Điền --> | cost, B20 |
| Cache tiết kiệm | <!-- Điền --> | cost, B21 |
| Tổng chi phí một tháng | <!-- Điền --> | cost, B38 |
| Chi phí mỗi job thử | <!-- Điền --> | cost, B39 |

## Biến thể HITL

- Chọn: <!-- TODO: A hoặc B, khớp cost!B31 -->
- Lý do (một câu): <!-- TODO: ai xử lý ca chuyển người, vì sao khoản đó nằm (hoặc không nằm) trong chi phí của bạn -->

## Giá trần: chọn cách nào

- Lý do chọn: <!-- TODO: theo nhân công ra bao nhiêu, theo giá trị ra bao nhiêu, chênh bao nhiêu; chọn cách khách dễ tự kiểm nhất, vì sao -->

## Ngưỡng sống còn

- Một câu: <!-- TODO: ngưỡng bao nhiêu, eval hiện tại bao nhiêu, dư hay thiếu mấy điểm. Nếu đang dưới ngưỡng: tăng containment, tăng giá, hay đổi biến thể HITL? -->
