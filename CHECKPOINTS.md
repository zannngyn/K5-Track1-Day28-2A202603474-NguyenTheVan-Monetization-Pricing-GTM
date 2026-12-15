# Các chặng và điểm tự kiểm · Ngày 28

Mỗi chặng có một điểm kiểm tra. Chưa qua thì ghi lại chỗ vướng và làm tiếp. Script chỉ dùng thư viện chuẩn Python 3.9+; trên Windows dùng `py` thay `python3` và chạy `$env:PYTHONUTF8 = "1"` trước. **Script đọc số lúc bạn lưu file Excel lần cuối:** sửa xong thì lưu rồi mới chạy.

| Giờ | Chặng | Ra được | Điểm kiểm tra |
|---|---|---|---|
| Trước buổi | Chuẩn bị | Repo đã tạo và clone; file Excel mở được; cửa sổ Chat Phản biện | `python3 check_setup.py` in `Sẵn sàng` |
| 0:00–0:10 | [Bước 0 · Chọn bài](docs/02-ba-bai.md) | README mục 1: bài đã chọn | Dòng "Bài đã chọn" bắt đầu bằng A, B hoặc C |
| 0:10–0:25 | [Trạm 1 · Ai trả tiền](docs/03-tram-1-ai-tra-tien.md) | `1-who-pays.md` | Nói được: ai ký séc, từ túi nào, bị so với cái gì; job đếm được tự động |
| 0:25–0:40 | [Trạm 2 · Đếm cái gì](docs/04-tram-2-dem-cai-gi.md) | `2-value-metric.md`; `price` B5 | 2 sản phẩm có link đã tự mở; Decision Note 3 câu |
| 0:40–1:10 | [Trạm 3 · Chi phí và giá](docs/05-tram-3-chi-phi-va-gia.md) | Tab `cost`, `price`; `3-cost-price.md` | Ô xanh dương là công thức; `cost` B51 (mẫu số) báo `Đạt`; ô tự kiểm `price` dòng 37–43 đã đọc; 6 con số đã chép |
| 1:10–1:30 | [Trạm 4 · Gặp khách ở đâu](docs/06-tram-4-gap-khach-o-dau.md) | Tab `channel`; `4-channel.md` | Pain moment có giờ, việc, app; `channel` B21–B23 báo `Đạt`; đúng 1 kênh |
| 1:30–1:45 | [Trạm 5 · Vì sao họ tin](docs/07-tram-5-vi-sao-ho-tin.md) | `5-trust.md` | Bộ bằng chứng 6 dòng, dòng "Chưa có" nào cũng có người làm và deadline |
| 1:45–2:00 | [Trạm 6 · One-Pager](docs/08-tram-6-one-pager-va-nop.md) | `ONE-PAGER.md`; README mục 1–2; AI log | Người lạ đọc 2 phút trả lời được 3 câu; `python3 scripts/tom_tat.py` ra đúng số trên trang |
| Trước 23:59 | Hoàn thiện, nộp | Phần còn dở | `python3 scripts/kiem_nop_bai.py` in `Sẵn sàng nộp` (không dùng Python: tự soát 9 câu cuối [RUBRIC](RUBRIC.md#tự-soi-trước-khi-nộp)) |

`tom_tat.py` in ra các con số chính của file: chi phí AI một job có và không cache, bốn lớp chi phí, chi phí mỗi job thử và hoàn thành, sáu con số của Trạm 3, ngân sách CAC, vùng chết, biên sau chia đối tác, trạng thái các ô tự kiểm. Dùng nó khi viết `3-cost-price.md`, `4-channel.md` và ONE-PAGER. Script chỉ đọc, không sửa file.

`kiem_nop_bai.py` chỉ kiểm **hình thức**:
- **File Excel:** đủ ô vàng và nguồn; ô xanh dương là công thức (không phải số gõ tay); ô tự kiểm không bị gõ đè và báo gì.
- **Các file `.md`:** đủ mục trong từng file; đúng 1 kênh; partner-led có tên công ty; bộ bằng chứng có trạng thái và deadline.
- **Số và AI log:** số trong `3-cost-price.md`, `4-channel.md` và ONE-PAGER khớp file Excel; ONE-PAGER không quá một trang; AI log có cả chấp nhận và từ chối.

Cách đọc kết quả:
- Dòng `✗` là lỗi phải sửa.
- Dòng `!` là dấu hiệu dễ mất điểm: đọc lại rồi tự quyết.
- Dòng `✓` chỉ nói phần đó đã điền đủ, không nói đã đạt.

Script không biết lý do của bạn có đứng được hay giả định có hợp lý. Phần đó bạn tự kiểm, và TA chấm.

Bản 90 phút: `python3 scripts/kiem_nop_bai.py --ban-90-phut` chấp nhận 1 sản phẩm so sánh ở Trạm 2 và không bắt buộc báo cáo tháng ở Trạm 5.
