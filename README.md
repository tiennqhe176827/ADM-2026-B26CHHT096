# ADM 2026 • Lab 01 • Spark local và Bike Sharing

**Nguyễn Quốc Tiến · B26CHHT096**
Học phần cao học Khai phá dữ liệu nâng cao · Ngày thực hành 18/12/2026

[Báo cáo PDF](reports/lab1/ADM_B26CHHT096_Lab01.pdf) · [Ảnh toàn màn hình](reports/lab1/evidence/) · [JSON, CSV và đầu ra Spark](reports/lab1/results/) · [Sơ đồ và biểu đồ](reports/lab1/figures/) · [Nguồn dữ liệu](data/PROVENANCE.md)

Kho dùng chung cho bốn Lab. Tag **lab01** đánh dấu bài nộp đầu tiên. Các tệp Lab 02–04 trong Starter được giữ để dùng sau. Chỉ Lab 01 được chạy và kiểm chứng ở phiên bản này.

## Tái lập trên Windows PowerShell

Máy thực hành dùng Windows 11 x64, i7-12700H (14 nhân, 20 luồng), RAM 15,71 GiB. Python 3.11.9 x64, Temurin 17.0.21.1+2, PySpark 3.5.10, NumPy 1.26.4, pandas 2.2.3 và scikit-learn 1.5.2. Dự kiến cần tối thiểu 8 GB RAM và 6 GB trống. Đứng ở thư mục gốc dự án.

1. Cài Python 3.11 và JDK 17. Đặt JAVA_HOME tới thư mục gốc JDK và thêm bin vào PATH của phiên chạy. Có thể giải nén [Temurin 17 x64](https://adoptium.net/temurin/releases/?version=17) vào .venv\jdk17 sau khi tạo môi trường. common.py tự nhận JDK cục bộ ở vị trí này.
2. Chạy các lệnh sau. Với máy đã có môi trường và thư viện, bỏ qua bước tạo venv và cài pip. Không cần kích hoạt venv. Trong các ảnh, L: là bí danh tạm của thư mục gốc và python trỏ vào .venv\Scripts.

~~~powershell
$env:PYTHONUTF8 = "1"
py -3.11 --version
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
if (Test-Path .\.venv\jdk17\bin\java.exe) {
    $env:JAVA_HOME = (Resolve-Path .\.venv\jdk17).Path
    $env:Path = "$env:JAVA_HOME\bin;$env:Path"
}
java -version
$env:JAVA_HOME
where.exe java
.\.venv\Scripts\python.exe -c "import pyspark; print(pyspark.__version__)"
~~~

3. Tạo lại dữ liệu nếu chưa có. Chương trình không ghi đè tệp có sẵn theo mặc định. Chạy thử 10 nhóm rồi quay về mặc định 5 nhóm. E1 và E2 có mã riêng.

~~~powershell
$env:PYTHONUTF8 = "1"
.\.venv\Scripts\python.exe scripts\generate_data.py
Get-FileHash .\data\raw\hour.csv -Algorithm SHA256
Get-Content .\data\raw\hour.csv -TotalCount 6
.\.venv\Scripts\python.exe scripts\lab1_smoke.py --groups 10
.\.venv\Scripts\python.exe scripts\lab1_smoke.py
Get-Content .\reports\lab1_environment.json
.\.venv\Scripts\python.exe scripts\lab1_explore.py
.\.venv\Scripts\python.exe scripts\lab1_e1.py
.\.venv\Scripts\python.exe scripts\lab1_e2.py
~~~

Các lệnh cập nhật đầu ra trực tiếp trong reports/. Bản minh chứng gốc nằm riêng ở reports/lab1/ và được giữ nguyên khi chạy lại. Với Ubuntu, dùng python3.11 -m venv .venv rồi thay đường dẫn python.exe bằng .venv/bin/python. Dùng JDK 17 của hệ điều hành.

## Dữ liệu và kết quả

Chọn nguồn A trong hướng dẫn. Trình sinh trong Starter dùng seed 2026 để tạo 17.544 giờ của năm 2011–2012. Đối chiếu thành công SHA-256 giữa bản tạo lại và CSV đi kèm. Kho cung cấp trình sinh để tái tạo tệp. Bộ tham chiếu [UCI Bike Sharing](https://doi.org/10.24432/C5W894) của Fanaee-T (2013) có giấy phép CC BY 4.0. Starter không nêu giấy phép riêng cho tệp mô phỏng. Xem [PROVENANCE](data/PROVENANCE.md) để biết cách mã hóa.

| Phép kiểm | Kết quả trên máy thực hành | Đầu ra trong reports/ |
|---|---|---|
| Smoke test | local[2], 2 phân vùng đầu vào, 5 nhóm × 2.000 dòng | lab1_environment.json |
| Thay đổi k | 10 nhóm × 1.000 dòng, kiểm cả khóa và số đếm | lab1_groups10.json |
| Khảo sát | 17.544 × 17, trung bình 143,0926 lượt/giờ, 0 dòng sai tổng | lab1_explore.json |
| E1 | 8 phân vùng cố định, 2 lượt làm nóng và 5 lượt đo từng cấu hình. Trung vị 861,728 ms và 519,446 ms | lab1_e1_1.json, lab1_e1_2.json |
| E2 | 519 ngày làm việc, trung bình 256,83 lượt/giờ lúc 8h và 161,74 lúc 12h. Python xác nhận 10/10 nhóm | lab1_e2.json, lab1_e2.csv |

**Giới hạn.** Spark local chạy trên một máy. E1 dùng hai triệu số nguyên và tổng hợp giá trị băm. Tỷ số 1,659 lần phụ thuộc tải máy và phép tính. E2 phản ánh quy tắc tăng nhu cầu giờ đi làm trong dữ liệu mô phỏng. Khi dự báo cnt, loại hai thành phần đồng thời casual và registered để tránh lộ mục tiêu. Chỉ dùng thông tin đã biết trước thời điểm dự báo.

**Sự cố đã kiểm tra.** Java ban đầu chưa có trong PATH nên dùng JDK 17 riêng của dự án. Đặt PYTHONUTF8=1 để tránh lỗi in tiếng Việt qua luồng cp1252. Cảnh báo winutils và thư viện Hadoop native xuất hiện nhưng chương trình vẫn trả đúng kết quả bằng các lớp Java. SparkStringUtils rút gọn mô tả kế hoạch, không làm mất cột đầu ra. Không cài winutils không rõ nguồn.

## Phạm vi đóng góp và AI

- Starter cung cấp scripts/common.py, lab1_smoke.py ban đầu, generate_data.py, bộ thư viện và mã Lab sau. Xem [README gốc](README_STARTER.md).
- Bài làm mở rộng bộ kiểm thử, thêm lựa chọn số nhóm, so sánh khóa và số lượng, tách JSON, khảo sát theo mẫu đề, xác minh tổng lượt thuê, đo E1 và xây dựng E2 kèm phép kiểm độc lập từ ngày dương lịch.
- OpenAI Codex hỗ trợ triển khai và chỉnh mã, chạy thực nghiệm, thu minh chứng, soạn tài liệu, vẽ biểu đồ và quản lý kho. Học viên cung cấp thông tin định danh và hỗ trợ hiển thị cửa sổ chạy. Ảnh chụp giữ nguyên toàn màn hình và các cảnh báo.
- [Commit mã thực nghiệm](https://github.com/tiennqhe176827/ADM-2026-B26CHHT096/commit/24534052f1e921913af589f8298d87af43a0016e) được ghi trong báo cáo. Lấy mã đầy đủ của bản nộp có cả PDF và minh chứng bằng lệnh git rev-parse lab01.
