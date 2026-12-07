# Kiểm toán dự án trước khi hoàn thiện

Đối chiếu repo với rubric trong hai PDF của giảng viên. Các bản tải xuống có cùng SHA-256 với hai tài liệu đã đọc trước đó. Rubric ưu tiên câu hỏi và phương pháp có căn cứ, giải thích kỹ thuật, bằng chứng trực quan, và khả năng viết, trình bày, bảo vệ.

- **Giữ:** dữ liệu gốc, một câu hỏi nghiên cứu, OLS bốn mô hình lồng nhau cùng mẫu, hai cách đọc mức đóng góp của khối, hệ số thô và chuẩn hóa, HC3, phân tích độ nhạy và CV bổ trợ. Không cần thêm mô hình dự đoán.
- **Cần sửa:** lượt kiểm tra venv sạch trước đây từng dừng khi `statsmodels.api` nạp mô-đun ngoài phạm vi bài. Font và PDF metadata có thể làm hình tái tạo khác tệp gốc. README thiếu lệnh dựng bài và slide.
- **Cần nâng cấp:** biến lời giải thích OLS thành ví dụ thấy được phần dư và tiêu chí tối ưu, làm rõ quy trình từ CSV đến bằng chứng, và nối chẩn đoán với giới hạn suy luận. Box plot EDA cần hiển thị cả các điểm ngoài râu.
- **Cần xác minh:** tài liệu tham khảo, giấy phép và nguồn gốc dữ liệu, độ nhất quán giữa bảng và con số đã báo cáo. Thang điểm và quy trình lấy mẫu là các điểm cần nêu rõ nếu nguồn không giải thích.
- **Phạm vi:** giữ phân tích và cấu trúc bài đã có, cải thiện tài liệu hướng dẫn và slide để người trình bày có thể giải thích chính xác những gì mô hình làm.

## Ma trận câu hỏi và bằng chứng

| Mục tiêu | Biến và phương pháp | Bằng chứng | Giới hạn diễn giải |
| --- | --- | --- | --- |
| Xem mẫu hình ban đầu | Điểm thi, chuyên cần, số giờ học, phụ huynh. Đồ thị phân bố và quan hệ hai biến | EDA, scatter chuyên cần | Mối liên hệ chưa điều chỉnh |
| Ước lượng liên hệ có điều kiện | Các biến dự báo và kiểm soát. OLS đa biến, CI HC3 | Forest plot hệ số thô và chuẩn hóa | Phụ thuộc cách mã hóa, biến đưa vào mô hình và cấu trúc mẫu |
| So sánh nhóm và kiểm tra độ bền | Các mô hình lồng nhau, bỏ từng khối, chẩn đoán, refit và CV | Biểu đồ mức giảm R², phần dư và bảng độ nhạy | R² trong mẫu, thứ tự đưa khối, lỗi lớn và nguồn dữ liệu chưa rõ |
