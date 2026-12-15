# Trạm 4 · Gặp khách ở đâu (ô 3)

Cách làm: [docs/06](../docs/06-tram-4-gap-khach-o-dau.md). Giữ nguyên các tiêu đề `##`, cột đầu của bảng và chữ trước dấu `:`.

## Pain moment

Đủ 3 phần. Đạt: "23h, lập trình viên vừa đẩy code, không ai review. Họ đang ở GitHub." Chưa đạt: "khi khách cần hỗ trợ".

| Phần | Của bạn |
|---|---|
| Mấy giờ | 21h30 tối (sau giờ chốt ca CTV, chuẩn bị lịch đăng sáng hôm sau) |
| Khách đang làm gì | Vừa cập nhật giá, tồn kho lô hàng thời trang mới về để soạn 5–10 bài đăng lên các Fanpage, nhưng phải copy tay sang ChatGPT và dễ sai giá/size/hết hàng |
| Đang nhìn vào app, kênh nào | Màn hình danh sách sản phẩm & tồn kho trong phần mềm quản lý bán hàng **Pancake POS** trên máy tính (cùng tab Meta Business Suite) |

## Điểm nhúng

- Sản phẩm nằm ở: Tiện ích **"Tạo nháp bài đăng AI"** gắn trực tiếp trong màn hình danh sách sản phẩm của **Pancake POS** (đọc sẵn `ma_sp, gia_ban, size, mau, ton_kho, anh` từ POS qua `T1–T5` và đẩy bài sạch sang hàng chờ hẹn giờ Fanpage).

## Tiền nuôi kênh

Chép từ tab `channel`. Giữ nguyên chữ ở cột "Con số".

| Con số | Giá trị | Ở đâu trong file |
|---|---|---|
| Doanh thu một khách mỗi tháng | 169.172 đ | channel, B13 |
| Doanh thu một khách mỗi tháng (USD) | 6,5 USD | channel, B14 |
| Ngân sách CAC | 1.534.945 đ | channel, B16 |
| Chi phí thật để có một khách bằng người đi bán | 3.000.000 đ | channel, B6 |
| Ngân sách CAC ÷ chi phí thật (lần) | 0,51 lần | channel, B17 |
| Biên lãi gộp nếu chia doanh thu cho đối tác | 67,5% | channel, B18 |

- Kết luận vùng chết: Doanh thu bình quân `6,5 USD/tháng` nằm **ngoài vùng chết (phía dưới mốc 50–1.000 USD/tháng)**, nghĩa là giá trị đơn hàng quá nhỏ để nuôi nhân viên đi bán trực tiếp (`ngân sách CAC 12 tháng 1.534.945đ` chỉ bằng `0,51×` chi phí `3.000.000đ` của người đi bán, và như Day 24/27 đã chứng minh, ngay cả chạy quảng cáo `CAC = 700.000đ` cũng lỗ vì vượt ngưỡng hoà vốn `360.582đ`).

## Kênh 90 ngày

Đúng 1 kênh.

- Kênh: Partner-led
- Lý do bằng số: Với doanh thu `169.172đ/tháng` (`6,5 USD`) và ngân sách CAC 12 tháng trước chia `1.534.945đ` (`0,51×` chi phí sales `3.000.000đ`, còn nếu trừ chia 25% đối tác ở biên `67,5%` thì ngân sách CAC ròng chỉ còn `1.027.430đ` ≈ `0,34×`, và ads CAC `700.000đ` ở Day 24–27 đã vượt ngưỡng hòa vốn `360.582đ`), VPOST không thể tự đi bán lẻ; phân phối qua đối tác POS giữ biên `67,5%` và đặt sản phẩm ngay tại màn hình tồn kho lúc `21h30`.
- Tên công ty đối tác: Pancake (Công ty CP Công nghệ Pancake)
- Đối tác được gì ngoài hoa hồng: Tăng mức độ gắn bó (retention) của chủ shop trên hệ sinh thái Pancake POS/Chat nhờ khép kín vòng tồn kho → bài đăng sạch không sai giá/size → kéo inbox chốt đơn về Pancake Chat, bù mảnh ghép AI soạn bài chuẩn kiểm soát `T1–T5`.
- Nếu họ bỏ mình ngày mai, họ mất gì: Mất tiện ích tạo bài tự động kiểm soát tồn kho `0` lỗi `CF1–CF5` đang giữ chân nhóm shop thời trang đa Fanpage dùng hằng ngày (và mất nguồn thu chia sẻ định kỳ 25% trên mỗi shop hoạt động); trong khi VPOST giữ nguyên lõi độc lập nhận file CSV/Excel để chuyển sang đối tác kế tiếp (như Sapo hoặc Haravan) và kiểm chứng nhanh trong 14 ngày đầu bằng luồng xuất CSV tồn kho từ Pancake nếu chưa mở kịp UI slot.

## Kế hoạch 90 ngày

Ba chặng. Mỗi chặng có số và có người chịu trách nhiệm. Tháng 1 là học, chưa phải scale.

| Chặng | Mục tiêu bằng số | Người chịu trách nhiệm | Làm gì, thu dữ liệu hay chỉ số gì |
|---|---|---|---|
| Tháng 1 · học sâu với ít khách, làm tận tay | 5–10 shop thời trang (≥ 300 bài chạy thật qua `T1–T5`); kiểm chứng bác bỏ trong 14 ngày đầu (`≥ 50%` shop chạy ≥ 5 bài/tuần) | Nguyễn Thế Văn (PM) & Kỹ sư tích hợp | Tuần 1–2 xác nhận với BD Pancake khả năng mở UI slot/API và cài tay cho 5–10 shop dùng file xuất CSV tồn kho từ Pancake lúc 21h30, đo `L1/L2`, log CS9 thật, sửa lỗi `chat_lieu` |
| Tháng 2–3 · nhân rộng qua kênh đã chọn | 50–80 shop trả phí qua tiện ích Pancake; `CAC ≤ 360.582đ`, `L1 ≥ 85%`, `L2 ≥ 91%` | Trưởng nhóm Growth & Kỹ sư Backend | Mở tích hợp 1-click trên kho tiện ích/cộng đồng người dùng Pancake, theo dõi đèn báo sớm Day 27 (`L1`, `L2`, `L3`, `O3 < 2,0%`) và kiểm cổng Ngày 60 |
| Tháng 4 trở đi · chỉ mở rộng sau khi thắng rõ một ngách | Mở đối tác thứ 2 (Sapo/Haravan) đạt ≥ 200 shop khi qua cổng Ngày 90 | Ban lãnh đạo sản phẩm & PM | Chỉ mở rộng sang nền tảng POS khác khi tại Pancake đạt `G1 (LTV ÷ CAC) ≥ 3,0`, biên sau chia `≥ 60%`, `0` lỗi `CF1–CF5` trên `≥ 1.000` bài |
