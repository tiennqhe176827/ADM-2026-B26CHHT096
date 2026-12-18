# Bike Sharing • nguồn dùng xuyên suốt Lab 01–04

Chọn **phương án A** trong hướng dẫn Lab 01. Tệp đầu vào là dữ liệu mô phỏng có sẵn trong ADM Local Spark Starter, tạo bằng scripts/generate_data.py (Python random, seed 2026). Dữ liệu dùng để học kỹ thuật, không đại diện cho lượt thuê xe quan sát ngoài thực tế.

| Thuộc tính | Giá trị |
|---|---|
| Đường dẫn | data/raw/hour.csv (UTF-8, phân cách bằng dấu phẩy, có header) |
| Phạm vi | 01/01/2011 00h đến 31/12/2012 23h, mỗi giờ một dòng |
| Kích thước | 17.544 dòng dữ liệu × 17 cột, 1.260.317 byte |
| Mốc thời gian | Tệp trong Starter có thời điểm sửa cuối 06/12/2026. Nhận và kiểm tra lại ngày 18/12/2026 (UTC+7). Không có thông tin riêng về ngày sinh bản gốc. |
| Xác minh | Tạo lại trong thư mục tạm ngày 18/12/2026 bằng Python 3.11.9. SHA-256 trùng bản kèm đề. |
| SHA-256 | 82d75562815c6f1f1be4c8e254bcb7182317bb34bde8dbeb770aba7c452b57c8 |
| Biến mục tiêu | cnt = casual + registered, đơn vị lượt thuê mỗi giờ |
| Biến đổi | Giữ nguyên CSV. Lab 01 chỉ đọc, khảo sát và tổng hợp. Không lọc sửa bản gốc. |

**Tái tạo ngoại tuyến** từ thư mục gốc bằng lệnh sau. Trình sinh tự tạo thư mục và giữ nguyên tệp đã tồn tại nếu không có cờ ép ghi.

~~~powershell
$env:PYTHONUTF8 = "1"
.\.venv\Scripts\python.exe scripts\generate_data.py
Get-FileHash data\raw\hour.csv -Algorithm SHA256
~~~

**Giấy phép và trích dẫn.** Starter không ghi giấy phép riêng cho CSV mô phỏng. Kho dùng trình sinh của bài thực hành để tái tạo dữ liệu, không phát hành lại CSV. Bộ dữ liệu tham chiếu cho cấu trúc cột là Fanaee-T, H. (2013), [Bike Sharing](https://archive.ics.uci.edu/dataset/275/bike-sharing-dataset), UCI Machine Learning Repository, [DOI 10.24432/C5W894](https://doi.org/10.24432/C5W894), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Giấy phép này áp dụng cho dữ liệu UCI. Lab này không dùng 17.379 quan sát thực của UCI.

**Đặc điểm mô phỏng.** Mùa 1 là tháng 12, 1, 2. Chủ nhật mã 0. Ngày lễ mô phỏng là ngày đầu tháng 1, 5, 9. Ngày làm việc loại trừ thứ Bảy, Chủ nhật và ngày lễ. Hiệu ứng đi làm, giải trí và tăng theo năm được gán trong mã sinh. Không dùng kết quả để suy luận hành vi thật. Bản sao scale_demo ở Lab 02 chỉ dành cho thử tải.
