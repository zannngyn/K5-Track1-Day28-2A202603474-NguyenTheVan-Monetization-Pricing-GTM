# Bước 0 · Chọn bài

Gộp vào 10 phút mở đầu. Chọn **một** bài và dùng xuyên suốt. Ghi lựa chọn ở README mục 1, dòng **Bài đã chọn**.

| Lựa chọn | Sản phẩm | Khi nào chọn |
|---|---|---|
| A. Trợ lý tư vấn buổi tối cho trung tâm tiếng Anh | Chatbot trên Zalo OA và fanpage | Đúng ví dụ "thử với sản phẩm khác" trong buổi present. Nên chọn nếu muốn chắc làm xong |
| B. Harbor Docs · biên bản họp AI cho doanh nghiệp | Bán theo ghế cho công ty | Nối tiếp bài B của lab Day 27 |
| C. Sản phẩm AI của chính bạn | tự chốt | Khi đã có chi phí mỗi việc từ Day 24 và dashboard từ Day 27 |

Nếu chọn C: không dùng dữ liệu thật của khách, repo để Public. Thiếu số nào thì tự đặt giả định và **ghi rõ là giả định**, kèm lý do. Giá API ghi tên mô hình và ngày kiểm tra.

Bản 90 phút: bắt buộc chọn A hoặc B.

Mọi con số trong bài A và B là **tình huống giả định**. Ở cột D (nguồn / lý do) ghi `Đề bài A: …` hoặc `Đề bài B: …`. Đổi số của đề được chấp nhận nếu ghi lý do.

## Bài A · Trợ lý tư vấn buổi tối cho trung tâm tiếng Anh

Một startup làm trợ lý AI trả lời tin nhắn tư vấn (học phí, lịch khai giảng, kiểm tra trình độ, đặt lịch học thử) trên Zalo OA và fanpage của các trung tâm tiếng Anh. Ca khó, hoặc phụ huynh muốn gặp người, thì chuyển cho tư vấn viên của trung tâm. *Tình huống giả định.*

**Một trung tâm cỡ vừa, một tháng**

| Mục | Số |
|---|---|
| Cuộc hội thoại tư vấn | 3.000 · 45% rơi vào 18h–23h và cuối tuần |
| Trợ lý tự trả lời xong, không cần người (containment, đo bằng eval và chạy thử) | 70% · tức 2.100 cuộc; 900 cuộc chuyển tư vấn viên |
| Lịch học thử được đặt qua trợ lý | 180 |
| Tỷ lệ học thử → đăng ký khóa · học phí trung bình một khóa | 30% · 6.000.000đ |
| Hiện tại trung tâm trả cho ca tối và cuối tuần | 2 tư vấn viên · 9.000.000đ/người/tháng |

**Chi phí của startup**

| Mục | Số |
|---|---|
| Một cuộc hội thoại | 8 lượt. Mỗi lượt 5.000 token đầu vào, trong đó 4.000 là hướng dẫn và bảng học phí, lịch học (cache được); 250 token đầu ra |
| Giá mô hình (tham khảo: một mô hình nhỏ, nhanh) | Đầu vào 1,00 USD / 1 triệu token · ghi cache 1,25 USD (1 lần mỗi hội thoại) · đọc cache 0,10 USD · đầu ra 5,00 USD |
| Retry (gọi lại khi lỗi, timeout) | 8% chi phí mô hình |
| Hạ tầng (máy chủ, kết nối Zalo OA và fanpage, lưu log) | 1.200.000đ / trung tâm / tháng |
| Kiểm tra chất lượng nội bộ | Đọc lại 5% số hội thoại, 3 phút mỗi cuộc, 60.000đ/giờ |
| Nếu startup tự nhận phần chuyển người (dịch vụ trọn gói) | 6 phút mỗi cuộc chuyển, 60.000đ/giờ |

**Kênh**

| Mục | Số |
|---|---|
| Chi phí để chốt một trung tâm qua người đi bán (lương, đi lại, demo, chạy thử) | khoảng 25.000.000đ |
| Một phần mềm quản lý trung tâm (tên giả: EduManager) | 1.200 trung tâm đang dùng, đề nghị nhận 30% doanh thu từ trung tâm họ giới thiệu |

**Ô · gõ vào (bài A).** Chỉ là số của đề; công thức ở ô xanh dương bạn tự viết.

| Tab | Ô · gõ vào |
|---|---|
| `cost` | B6 `3000` · B7 `70%` · B10 `8` · B11 `5000` · B12 `4000` · B13 `250` · B14 `1` · B15 `1,25` · B16 `0,1` · B17 `5` · B18 `0` |
| `cost` | B24 `8%` · B25 `1200000` · B26 `5%` · B27 `3` · B28 `0` · B29 `60000` · B30 `6` · B31 `A` hoặc `B` (bạn chọn) |
| `price` | B10: chi phí hai tư vấn viên ca tối · B11: giá trị lịch học thử tạo ra (lịch × tỷ lệ đăng ký × học phí) · B5, B6, B7, B16, B32, B33: bạn quyết |
| `channel` | B6 `25000000` · B7 `30%` (đề nghị của EduManager) · B10, B11: bạn quyết |

## Bài B · Harbor Docs (B2B, nối tiếp Day 27)

Harbor Docs ghi âm cuộc họp, viết biên bản, gửi cho người tham dự. Bán cho doanh nghiệp theo ghế, hợp đồng năm. *Tình huống giả định, cùng số với lab Day 27.*

**Một khách điển hình, một tháng**

| Mục | Số |
|---|---|
| Giá hiện tại | 120.000đ / ghế / tháng · 40 ghế |
| Cách dùng | 22 ghế dùng bình thường (8 cuộc họp/tháng) · 4 ghế dùng nặng (40 cuộc họp/tháng) · 14 ghế không dùng |
| Một cuộc họp | trung bình 45 phút · khoảng 85% biên bản được mở hoặc chia sẻ |
| Giá trị cho khách | mỗi cuộc họp tiết kiệm khoảng 30 phút ghi chép · chi phí giờ công văn phòng khoảng 150.000đ/giờ |

**Chi phí của Harbor Docs**

| Mục | Số |
|---|---|
| Chuyển giọng nói thành chữ (xử lý sau họp, không cần trực tiếp) | 0,0025 USD / phút |
| Mô hình viết biên bản | khoảng 0,02 USD / cuộc họp |
| Retry | 5% chi phí AI |
| Hạ tầng (lưu ghi âm, máy chủ) · kiểm tra chất lượng nội bộ | 400.000đ · 200.000đ / khách / tháng |

**Bán hàng (từ lab Day 27)**

| Mục | Số |
|---|---|
| CAC (người bán, demo, chạy thử) · công triển khai | 35.000.000đ · 12.000.000đ mỗi khách |
| Chu kỳ bán · tiền còn đủ chạy | 14 tuần · 9 tháng |
| Hợp đồng chết ở bước duyệt an toàn, phòng mua hàng | 2 trên 7 |

**Ô · gõ vào (bài B).** Harbor Docs không tính chi phí AI theo token: dòng token và giá token (`cost` B10–B17) nhập `0`, ghi lý do; chi phí AI mỗi cuộc họp nhập ở B18.

| Tab | Ô · gõ vào |
|---|---|
| `cost` | B6: số cuộc họp một tháng (gõ được `=22*8+4*40`) · B7 `85%` · B10–B17 `0` · B18: chuyển giọng nói 45 phút × 0,0025 USD + mô hình 0,02 USD (gõ được công thức) |
| `cost` | B24 `5%` · B25 `400000` · B26 `0%` · B27 `0` · B28 `200000` (QA khoán) · B29 `150000` · B30 `0` (không có ca chuyển người) · B31 bạn chọn |
| `price` | B7: số ghế của một khách · B10, B11: chi phí ghi chép thủ công, giá trị thời gian tiết kiệm (bạn tự dựng từ số của đề) · B5, B6, B16, B32, B33: bạn quyết |
| `channel` | B6: CAC + công triển khai (gõ được `=35000000+12000000`) · B7, B10, B11: bạn quyết |

Ở bài B, biến làm gãy mô hình có thể không phải containment: hãy nhìn số ghế dùng nặng. Vùng nháp (cột G trở đi) dùng cho các phép tính phụ như chi phí một ghế dùng nặng.

## Bài C · Sản phẩm AI của chính bạn

- Dùng "1 việc", chi phí mỗi việc từ file Day 24 và chỉ số từ dashboard Day 27 nếu có. Ghi tên file ở cột D.
- Sản phẩm không tính theo token, hoặc có thêm khoản AI khác (chuyển giọng nói, OCR, tìm kiếm): dùng dòng `cost` B18.
- Containment hoặc tỷ lệ việc xong lấy từ eval (Day 21). Chưa có eval thì ghi `Giả định: … vì … · sẽ đo bằng …`.
- Không đưa dữ liệu khách thật, tên khách thật, số điện thoại vào repo hay vào công cụ AI công cộng.
