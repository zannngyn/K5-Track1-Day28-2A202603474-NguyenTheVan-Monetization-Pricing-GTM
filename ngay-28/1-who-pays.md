# Trạm 1 · Ai trả tiền (ô 1)

Cách làm: [docs/03](../docs/03-tram-1-ai-tra-tien.md). Giữ nguyên các tiêu đề `##`, cột đầu của mỗi bảng và chữ trước dấu `:` để script kiểm được.

## Hai câu định vị

| Kiểu | Câu định vị | Túi tiền (phần mềm / nhân sự / vận hành) | Ai duyệt chi | Khách đem bạn ra so với |
|---|---|---|---|---|
| Câu A · công cụ, nền tảng | Nền tảng AI tự động viết bài và quản lý lịch đăng đa Fanpage cho shop thời trang. | Phần mềm | Chủ shop hoặc người quản lý marketing | ChatGPT Plus (~520.000đ/tháng), Buffer ($6/kênh/tháng), Canva Pro |
| Câu B · nhận một phần việc đang có người làm | Trợ lý trực soạn bài và kiểm tra giá sàn, tồn kho từ file hàng hóa lên nháp Fanpage mỗi tối cho shop thời trang. | Nhân sự | Chủ shop thời trang (người trả lương CTV / nhân viên trực page) | Lương CTV viết nội dung bán thời gian (3.000.000đ/tháng) hoặc giờ công nhân viên trực page (60.000đ/giờ) |

## Câu được chọn

- Chọn: B
- Lý do theo túi tiền: Chọn Câu B để đi vào túi **nhân sự** do chủ shop đang trực tiếp chi 3.000.000đ/tháng thuê CTV viết nội dung bán thời gian (nguồn Day 24 `CS9_Workshop.xlsx`, `2_Định giá` B26); nếu đi vào túi **phần mềm** (Câu A), khách sẽ đem VPOST so với ChatGPT miễn phí/20 USD và công cụ hẹn giờ giá rẻ, trong khi ở túi nhân sự mức chi ~145.000đ/tháng chỉ bằng 4,8% lương CTV nên chủ shop dễ gật đầu hơn nhiều.

## Lần ngược 4 bước

Cho câu đã chọn.

| Bước | Câu trả lời |
|---|---|
| 1. Việc nào | Nhận bảng Excel/CSV sản phẩm nhập mới, kiểm tra giá sàn tệ (`× 13.500`), tồn kho và ảnh (`T1–T2`), phân loại `VIẾT`/`ĐÁNH DẤU` (`T3`), soạn bài đúng giọng từng Fanpage (`T4`) và hậu kiểm dữ kiện (`T5`) để đưa vào hàng chờ duyệt hẹn giờ. |
| 2. Hôm nay ai làm | Nhân viên trực page hoặc CTV viết nội dung bán thời gian copy từng dòng hàng sang ChatGPT rồi chỉnh tay và dán lên Fanpage (Day 21 `1-task.md`). |
| 3. Đang tốn bao nhiêu (tiền, giờ công, khách mất) | Lương CTV bán thời gian 3.000.000đ/tháng (Day 24 `2_Định giá` B26); soạn thủ công ~15 phút/bài (với 282 dòng/tháng tốn ~70,5 giờ công) và hay trễ khung giờ đăng tối hoặc sai giá/size/tồn kho gây khiếu nại đổi trả. |
| 4. Ai duyệt khoản đó | Chủ shop thời trang (trực tiếp tuyển, giao việc và chuyển khoản trả lương CTV hoặc phân ca nhân viên trực page). |

## Phạm vi: nói thật

Liệt kê việc người đang làm. Cột 2 ghi đúng một trong hai: `Sản phẩm nhận` hoặc `Vẫn để người`.

| Việc người đang làm | Sản phẩm nhận / Vẫn để người | Ghi chú |
|---|---|---|
| Đọc file Excel/CSV, kiểm tra giá sàn, tồn kho theo size/màu và kiểm ảnh (`T1–T2`) | Sản phẩm nhận | Chạy tự động bằng luật code (`check_product`, `check_stock`, `check_images`) |
| Phân loại dòng sạch/lỗi (`T3`), soạn bài đúng giọng từng Fanpage (`T4`) và hậu kiểm dữ kiện (`T5`) | Sản phẩm nhận | Chỉ viết từ dữ kiện có thật trong dòng và phần tồn kho còn hàng |
| Đẩy bài đã qua `T5` vào hàng chờ hẹn giờ `published=false` (`≥ 4` giờ trước giờ đăng) | Sản phẩm nhận | Không tự xuất bản công khai khi chưa có nút bấm duyệt của người |
| Bổ sung dữ liệu thiếu/mâu thuẫn cho các dòng bị `ĐÁNH DẤU` (thiếu `gia_ban`, thiếu `chat_lieu`, hết hàng) | Vẫn để người | Chỉ shop mới có bảng giá nhập và tình trạng hàng thực tế từ nhà cung cấp |
| Bấm `Duyệt` chốt lịch đăng cuối cùng (`HITL Cao`), chỉnh bài theo chiến dịch sale đột xuất và chốt đơn inbox | Vẫn để người | Giữ kiểm soát trách nhiệm thương mại và tránh rủi ro bịa thuộc tính mềm |

## Định nghĩa một job

- Một job là: Một dòng sản phẩm đi qua T1–T5 cho ra một bài đăng Facebook VIẾT hoàn chỉnh đúng giá, size, màu, tồn kho và được nhân viên bấm Duyệt hẹn giờ thành công mà không phải sửa lại dữ kiện.

| Phép kiểm | Trả lời |
|---|---|
| Khách có coi đó là giá trị không (không phải "một lần gọi API")? | Có — mỗi bài đăng sạch lên lịch đúng khung giờ giúp shop bán hàng trên Fanpage mà không cần thuê CTV viết tay. |
| Đếm tự động được không? Đếm bằng gì? | Có — đếm tự động qua log bảng `post_jobs` (Day 27 `2-metrics.csv` O1/L2): tổng lượt bấm `schedule_post` thành công trên dòng `VIẾT` không phát sinh chỉnh sửa dữ kiện giá/size/màu/chất liệu. |
| Viết thành câu chặt được không? | Có — "Sau khi T5 đưa bài nháp VIẾT vào hàng chờ, nhân viên bấm Duyệt hẹn giờ và không phải sửa bất kỳ dữ kiện nào của sản phẩm." |
