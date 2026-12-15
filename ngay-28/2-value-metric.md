# Trạm 2 · Đếm cái gì (ô 2)

Cách làm: [docs/04](../docs/04-tram-2-dem-cai-gi.md). Giữ nguyên các tiêu đề `##`, cột đầu của bảng và chữ trước dấu `:`.

## Chấm hai trục

Theo thực tế hôm nay, không theo kế hoạch.

| Trục | Mức (Thấp / Trung bình / Cao) | Bằng chứng (eval Day 21, log, …) |
|---|---|---|
| Attribution: đo được việc xong là nhờ AI không? | Trung bình | Đo được trực tiếp số bài `VIẾT` sạch và lịch hẹn giờ trong `post_jobs` (`v2` Day 21 đạt `24/28 = 85,7%` `case_pass`, `0 CF1–CF5`), nhưng chưa đo được đơn hàng/doanh thu phát sinh từ bài (`G2` ở Day 27 còn `XÁM` vì chưa nối POS/inbox). |
| Autonomy: AI tự làm từ đầu tới cuối, hay cần người? | Trung bình | Ở Mức 1 (Day 23 `3-lo-trinh-ba-tang.md`), AI tự chạy kiểm tồn, phân loại và soạn nháp `T1–T5`, nhưng vẫn cần `HITL Cao`: nhân viên shop xử lý `100%` dòng `ĐÁNH DẤU` và bấm duyệt trước xuất bản (`14,3%` ca eval `v2` vẫn trượt/cần người). |

## Hai sản phẩm thật để so

Mở link, tự xem trang giá, rồi mới ghi. AI hay bịa giá của sản phẩm khác. Ngày tra ghi dạng dd/mm/yyyy.

| Sản phẩm | Làm việc gì giống bạn | Đơn vị đếm | Giá | Link trang giá | Ngày tra |
|---|---|---|---|---|---|
| Buffer (Essentials / Team) | Lên lịch và quản lý đăng bài hàng loạt lên Fanpage Facebook và mạng xã hội | Seat / Kênh (mỗi kênh kết nối / tháng) | $6/kênh/tháng (Essentials trả tháng) hoặc $5/kênh/tháng (trả năm) cho 1–10 kênh; gói Team $12/kênh/tháng | https://buffer.com/pricing | 15/12/2026 |
| Predis.ai (Core / Rise) | Dùng AI tạo bài đăng mạng xã hội kèm caption và lên lịch xuất bản | Usage (credit AI mỗi tháng) | $32/tháng (Core: 1.300 credits, chưa auto-post) hoặc $79/tháng (Rise: 3.200 credits, có auto-post) | https://predis.ai/pricing | 15/12/2026 |

## Decision Note (3 câu)

1. Đơn vị chọn: Usage — tính tiền theo từng bài VIẾT hoàn thành được duyệt hẹn giờ (`700đ / bài`), thay thế gói Hybrid `99.000đ + 300đ/vượt` của Day 24 vì mức vượt `300đ` thấp hơn giá sàn `3×` mới (`512đ`) khi tính đủ 4 lớp chi phí; chọn `700đ` thay vì `600đ` để phần thực thu sau chia 25% cho Pancake (`525đ`) không rơi xuống dưới giá sàn.
2. Attribution và autonomy, bằng chứng: Cả Attribution và Autonomy hôm nay đều ở mức **Trung bình** (eval `v2` Day 21 đạt `85,7%` `case_pass`, `0 CF1–CF5`, nhưng `G2` đo đơn hàng từ bài ở Day 27 còn `XÁM` và vẫn cần `HITL Cao` xử lý `14,3%` ca lỗi/gắn cờ), nên chưa đủ căn cứ bán theo Outcome (số đơn hàng) mà khớp với **Usage** đếm theo bài hoàn thành.
3. Lệch khỏi gợi ý của ma trận, lý do thị trường: Không lệch khỏi gợi ý của ma trận (`Attribution Trung bình × Autonomy Trung bình → Usage`); đồng thời vì shop thường (`120` dòng/tháng) và shop dùng nhiều (`1.200` dòng/tháng) chênh nhau `10×` (Day 24 `2_Định giá`), tính theo bài hoàn thành giúp shop nhỏ chỉ trả `~72.000đ/tháng` dễ dùng thử mà shop lớn không ăn mòn biên lãi.

## Nếu chọn hybrid

- Phần nền cố định mua được: Không chọn hybrid (chọn Usage thuần theo bài `VIẾT` hoàn thành để mọi mức dùng đều nằm trên giá sàn `512đ` và tránh lỗ ở nhóm shop dùng nhiều; đồng thời khóa copy hàng loạt nháp `T4–T5` để chống dùng chùa bước lọc `T1–T2`, và sẽ thử nghiệm mức tối thiểu `60.000đ/tháng` tại cổng Ngày 60 nếu >40% shop chỉ đăng ≤120 bài/tháng làm lãi gộp ròng sau chia đối tác quá mỏng).
