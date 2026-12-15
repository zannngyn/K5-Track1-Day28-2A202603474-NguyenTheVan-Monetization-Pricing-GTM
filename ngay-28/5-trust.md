# Trạm 5 · Vì sao họ tin (ô 4)

Cách làm: [docs/07](../docs/07-tram-5-vi-sao-ho-tin.md). Giữ nguyên các tiêu đề và cột đầu của bảng.

## Ba câu người duyệt mua luôn hỏi

Trả lời bằng văn bản, cụ thể cho sản phẩm của bạn. Không viết "AI của chúng tôi rất chính xác". Thành thật về khoảng trống được điểm cao hơn bịa nội dung.

### 1. AI có bịa không, nói sai với khách thì sao?

VPOST chặn sai dữ kiện bằng 2 lớp kiểm soát cứng bằng code (`T1–T2` kiểm thiếu giá, giá sàn tệ `× 13.500`, hết tồn kho/ảnh; `T5` `verify_post` chặn giá lệch quá `2%`, cụm cấm và ưu đãi không có trong file), đạt `24/28 = 85,7%` (`0` lỗi `CF1–CF5`) trên bộ đề `v2` Day 21. **Khoảng trống hiện tại:** AI vẫn còn rủi ro bịa thuộc tính mềm ngoài input (như "chất thun mát" khi catalog trống `chat_lieu` ở ca `N02/V02`). Vì vậy hệ thống không tự đăng bài mà chỉ đẩy vào hàng chờ `published=false` (`HITL Cao`), bắt buộc nhân viên shop bấm `Duyệt` trước giờ đăng ít nhất 4 giờ và có nút rút bài hàng loạt khi tỷ lệ sửa/huỷ `O3 > 5,5%`.

### 2. Dữ liệu có bị dùng để huấn luyện mô hình không?

Không. Kiến trúc `T1–T5` tách biệt hai lớp dữ liệu: **giá nhập gốc (`gia_te`) và mã khóa Fanpage (`pages.json`) giữ hoàn toàn tại backend nội bộ** (mã hóa AES-256 khi lưu, TLS 1.3 khi truyền, tách dữ liệu từng shop), **không bao giờ gửi sang mô hình AI**. Chỉ phần nội dung công khai tối thiểu để soạn bài (`ten_sp`, `gia_ban`, size/màu còn tồn, `chat_lieu`, giọng page) đi qua OpenAI API trả phí (điều khoản API doanh nghiệp không dùng huấn luyện lại; OpenAI lưu log chống lạm dụng tối đa 30 ngày trừ khi kích hoạt Zero Data Retention). VPOST xóa log nháp sau 90 ngày theo NĐ 356/2025 Đ.4.

### 3. Công ty bạn ngừng hoạt động thì dữ liệu ở đâu, lấy lại thế nào?

Toàn bộ dữ liệu sản phẩm, tồn kho và lịch sử bài đã duyệt nằm trong bảng `post_jobs` và file chuẩn CSV/JSON mà chủ shop có thể nhấn **Xuất toàn bộ (CSV/JSON)** bất kỳ lúc nào trong giao diện quản trị không khóa định dạng. Nếu VPOST ngừng vận hành, chúng tôi cam kết thông báo trước tối thiểu 30 ngày, hỗ trợ shop tải trọn vẹn kho bài viết, ngắt quyền Page Access Token trên Meta Business Suite và cấp biên bản hủy sạch dữ liệu trong 7 ngày sau khi kết thúc; đồng thời mô hình kinh tế mới đạt biên gộp `75,6%` (`67,5%` sau chia đối tác) và ngưỡng sống còn `52,3%` (`69,7%` sau chia đối tác) đều thấp hơn mức eval `85,7%`.

## Bộ bằng chứng

Cột "Trạng thái" ghi `Đã có` hoặc `Chưa có`. Đã có: ghi nội dung cụ thể. Chưa có: ghi người làm và deadline (dd/mm/yyyy). Không ô nào trống.

| Tài sản | Trả lời câu gì | Nguồn trong khóa | Trạng thái | Nội dung cụ thể, hoặc người làm + deadline |
|---|---|---|---|---|
| Báo cáo eval | Đúng bao nhiêu %, ca nào chuyển người | Day 21 | Đã có | `ngay-21/4-analysis.md` & `5-decision.md`: `v2` đạt `24/28 (85,7%)`, `C1 = 26/28 (92,9%)`, `0` lỗi `CF1–CF5`, đã tách ca `ĐÁNH DẤU`; đang mở rộng bộ đề `31 → ≥ 500` ca (hạn 23/01/2027). |
| Rủi ro và trách nhiệm | Ai chịu khi sai, quyền dừng ở đâu | Day 22 | Đã có | `ngay-22/2-industry-snapshot.md`, `3-case-1.md` (Rytr), `4-case-2.md` (Lovo), `6-bang-tong-hop-ban.md`: quy định `HITL Cao` chủ shop duyệt xuất bản & kiểm soát NĐ 356/2025 Đ.4; còn thiếu sơ đồ luồng dữ liệu + DPA/ZDR gửi IT Security (Kỹ sư Backend hoàn thiện trước 14/01/2027). |
| Chuỗi cổng, luật dừng | Sai thì rút lại thế nào | Day 23 | Đã có | `ngay-23/3-lo-trinh-ba-tang.md` & `4-ra-soat.md`: lộ trình Mức 0→1→2→3, cổng 30/60/90 ngày và luật lùi Mức 0 khi sửa `≥ 10%` hoặc `≥ 1` lỗi `CF1–CF5`; hồ sơ Đ.9/Đ.11 Luật AI chốt hạn 14/01/2027. |
| Kinh tế đơn vị | Bạn có sống đủ lâu để phục vụ tôi không | Day 24, Trạm 3 hôm nay | Đã có | Day 24 `CS9_Workshop.xlsx` + Day 28 `3-cost-price.xlsx`: chi phí `171đ/bài` hoàn thành, giá bán `700đ`, biên `75,6%` (`67,5%` sau chia đối tác 25%), ngưỡng sống còn `52,3%` (`69,7%` sau chia) `< eval 85,7%`. |
| Operating dashboard | Bạn có biết mình đang tốt hay xấu không | Day 27 | Đã có | `ngay-27/2-metrics.csv`, `3-thresholds.md`, `4-rules.md`, `5-dashboard.md`: 8 chỉ số (đèn bật trước `L1`), 5 luật ngừng (`Luật 3 ⏹` dừng ads CAC `700k`), 3 cổng 30/60/90 ngày. |
| Báo cáo cho người giữ tiền | Họ thấy giá trị bằng ngôn ngữ của họ | Hôm nay | Chưa có | Đã phác khung 4 chỉ số ở bảng dưới; Nguyễn Thế Văn (PM) hoàn thiện mẫu xuất tự động hàng tháng từ `post_jobs` trước 15/01/2027. |

## Báo cáo tháng gửi người giữ tiền

Phác thảo 3–4 con số, nói bằng ngôn ngữ của người giữ tiền (như BIVA: vé, tiền, xếp hạng so với nhân viên), không phải độ chính xác mô hình.

| Con số | Giá trị mẫu một tháng | Vì sao người giữ tiền quan tâm |
|---|---|---|
| Số bài đăng sạch đã duyệt lên lịch Fanpage | 242 bài / tháng | Đo trực tiếp sản lượng đầu ra sẵn sàng kéo tương tác và đơn hàng cho các Fanpage trong tháng. |
| Giờ công soạn bài tiết kiệm được (12 phút/bài) | 48,3 giờ (≈ 2.900.000đ quy đổi ở mức 60k/giờ) | Cho thấy thời gian nhân viên trực page được giải phóng để tập trung chốt đơn inbox thay vì copy-paste bài. |
| Chi phí VPOST thực trả tháng này (700đ/bài) | 169.172 đ / tháng (bằng 5,6% lương CTV 3 triệu) | Giúp chủ shop so trực tiếp khoản chi VPOST với 3.000.000đ lương CTV đang trả hằng tháng. |
| Số sự cố sai giá/tồn kho phải rút bài sau hẹn giờ | 0 ca nghiêm trọng CF1–CF5 (sửa muộn < 2%) | Chứng minh lịch đăng tự động không gây mất uy tín hay lỗ đơn vì báo nhầm giá, hết size trên Fanpage. |
