# Trạm 2 · Đếm cái gì (ô 2)

0:25–0:40 (15 phút) · [`ngay-28/2-value-metric.md`](../ngay-28/2-value-metric.md)

**Hiểu.** Chọn sai đơn vị thì mọi mức giá đều sai. Mỗi cách đếm chia phần chi phí khó đoán theo một kiểu.

## Làm

1. Chấm sản phẩm trên hai trục, **theo thực tế hôm nay**:
   - Attribution: đo được việc xong là nhờ AI không? Bằng chứng nào (eval Day 21, log)?
   - Autonomy: AI tự làm từ đầu tới cuối, hay cần người?
2. Tra **2 sản phẩm thật** làm việc giống bạn. Ghi đơn vị họ đếm, giá, **link**, ngày tra (dd/mm/yyyy).
3. Chốt value metric. Viết **Decision Note 3 câu**: chọn đơn vị nào; attribution và autonomy ở mức nào, bằng chứng gì; nếu lệch khỏi gợi ý của ma trận, lý do thị trường là gì (như BIVA vẫn bán theo phút vì doanh nghiệp nhỏ quen trả theo mức dùng).
4. Nếu chọn hybrid: phần nền cố định mua được cái gì cụ thể (số ghế, hạn mức, cam kết)? Không chọn hybrid thì ghi "Không chọn hybrid".
5. Chép đơn vị đã chọn vào ô `price` B5 của file Excel.

## Prompt với AI

```text
My AI product:
- What it does: [the job it completes]
- Definition of one job: [your exact definition]
- Buyer and budget: [who pays, from which budget]
- Autonomy today: [end-to-end, or needs a human?]
- Attribution today: [can I prove the outcome was caused by my AI? what evidence?]
- My preferred value metric: [Seat / Usage / Outcome / Hybrid]

1. Recommend a value metric using the Attribution x Autonomy framework.
2. ATTACK my preferred choice: the three hardest questions a skeptical buyer would ask. Include the dispute scenario if I chose Outcome.
3. Name real products that charge for a similar job, with their value metric. If you are not sure a price is current, say so instead of guessing.
4. Describe the customer behaviour that would make my metric lose money, and how a hybrid structure would cap it.
Answer in Vietnamese.
```

**Soát lại.** AI hay bịa giá của sản phẩm khác. Mở link, tự xem trang giá, rồi mới ghi. Ghi lần dùng AI vào [AI log](../ngay-28/AI_SUPPORT_LOG.md).

## Tránh

- Chọn outcome khi chưa đo được attribution ("khách nói đăng ký vì bạn giới thiệu, không phải vì chatbot, bạn hoàn tiền à?").
- Chọn seat cho thứ có người dùng nặng gấp nhiều lần người khác.

Kẹt thì tự hỏi: "Nếu một khách dùng gấp mười lần người khác, ai gánh phần đó?"

## Xong khi

`2-value-metric.md` có điểm hai trục kèm bằng chứng, 2 sản phẩm thật có link và ngày tra, Decision Note 3 câu.

Bản 90 phút: chỉ cần 1 sản phẩm so sánh.
