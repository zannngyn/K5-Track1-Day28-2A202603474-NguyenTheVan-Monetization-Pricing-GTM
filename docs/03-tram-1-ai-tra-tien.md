# Trạm 1 · Ai trả tiền (ô 1)

0:10–0:25 (15 phút) · [`ngay-28/1-who-pays.md`](../ngay-28/1-who-pays.md)

**Hiểu.** Cùng một sản phẩm, đóng gói khác nhau thì rơi vào túi tiền khác nhau. Túi tiền quyết định bạn bị so với cái gì và ai gật đầu.

## Làm

1. Viết **hai câu định vị** cho sản phẩm (bảng "Hai câu định vị"):
   - Câu A, kiểu công cụ hay nền tảng ("Nền tảng chatbot AI cho trung tâm…").
   - Câu B, kiểu nhận một phần việc đang có người làm ("Tư vấn viên trực tin nhắn buổi tối…").
2. Với mỗi câu, ghi: khách xếp vào túi nào (phần mềm, nhân sự, vận hành), ai duyệt chi, khách sẽ đem bạn ra so với cái gì.
3. Chọn một câu. Viết lý do **theo túi tiền** ở mục "Câu được chọn".
4. **Lần ngược 4 bước** cho câu bạn chọn: việc nào → hôm nay ai làm → đang tốn bao nhiêu (tiền, giờ công, khách mất) → ai duyệt khoản đó.
5. **Nói thật phạm vi:** liệt kê việc người đang làm, đánh dấu phần sản phẩm nhận (`Sản phẩm nhận`) và phần vẫn để người (`Vẫn để người`).
6. **Định nghĩa một job.** Kiểm bằng ba câu: khách có coi đó là giá trị không (không phải "một lần gọi API")? Đếm tự động được không? Viết thành câu chặt được không, kiểu Intercom: "sau câu trả lời cuối, khách không hỏi thêm"?

## Tránh

- Chọn câu "nền tảng" vì nghe sang.
- Định nghĩa job theo kỹ thuật ("một request") hoặc quá rộng ("một phụ huynh hài lòng").

Kẹt thì tự hỏi: "Ai ký séc? Người đó đang trả tiền cho việc này bằng túi nào?"

## Xong khi

`1-who-pays.md` có hai câu định vị, câu được chọn kèm lý do **theo túi tiền**, bảng lần ngược, bảng phạm vi, và định nghĩa job.

Giữ nguyên tiêu đề `##`, cột đầu của mỗi bảng và chữ trước dấu `:` trong file: `kiem_nop_bai.py` dựa vào đó để kiểm. Job bạn định nghĩa ở đây là mẫu số của Trạm 3 (`cost` B6, B8): giữ cùng một đơn vị trong cả bài.
