# Tổng duyệt dự án

## Quyết định và kết quả đã kiểm tra

- **Giữ nguyên:** câu hỏi, CSV, mẫu chính 6.607 dòng, điểm 101, mã hóa, xử lý thiếu, phân nhóm, bốn mô hình OLS, HC3, độ nhạy và CV. Bản CSV tải lại qua Kaggle trùng SHA-256 với file gốc. Metadata ghi CC0 và định nghĩa các trường, còn quy trình lấy mẫu và thang điểm chính thức chưa được xác minh.
- **Sửa và nâng cấp:** ghi đúng đơn vị giờ học theo tuần, hiển thị điểm ngoài râu trong EDA, thêm sơ đồ so hai đường OLS trên điểm minh họa, làm rõ luồng phân tích và xuất các chẩn đoán đã tính vào CSV. Chỉ thay cách nhập Q–Q và cấu hình xuất hình trong notebook, cùng dependency được xác minh trong venv sạch.
- **Bằng chứng chính:** chuyên cần cao hơn 10 điểm phần trăm đi cùng khoảng +1,99 điểm thi (CI HC3 95% [1,95; 2,03]). Khi bỏ khối học tập, R² giảm khoảng 58,2 điểm phần trăm, so với 8,3 và 3,2 ở hai khối còn lại. Các hệ số trình bày giữ dấu trong các lần kiểm tra độ nhạy.
- **Giới hạn:** mô hình chính có R²=0,727, nhưng có phần dư dương gần 30 điểm và R² theo fold từ 0,589 đến 0,897. R²=0,991 trên mẫu đã chọn theo phần dư chỉ là kết quả độ nhạy. Không xác minh được tính độc lập theo trường, quá trình sinh dữ liệu hoặc nhân quả. Cách gán nhóm và mã hóa thứ bậc có ảnh hưởng đến diễn giải.

## Đánh giá dự kiến theo từng tiêu chí

Đây là tự đánh giá thận trọng về hồ sơ và mức chuẩn bị. Điểm nói và vấn đáp thực tế phụ thuộc vào buổi bảo vệ.

| Tiêu chí | Điểm dự kiến | Bằng chứng và điểm còn yếu |
| --- | ---: | --- |
| Câu hỏi nghiên cứu | 9/10 | Một câu hỏi trả lời được bằng dữ liệu, có ma trận nối với phương pháp. Exam score chỉ đại diện cho một khía cạnh kết quả học. |
| Dữ liệu và phương pháp | 13/15 | Kiểm tra cùng mẫu, HC3, hai so sánh khối, refit và CV rõ vai trò. Nguồn dữ liệu và cụm trường chưa xác minh được. |
| Hiểu kỹ thuật | 13/15 | Công thức, ví dụ RSS, phần dư, hệ số và giới hạn suy luận nhất quán. Chưa có bài kiểm tra trực tiếp khả năng giải thích của sinh viên. |
| Giải thích kỹ thuật | 9/10 | Hai đường trên cùng ba điểm và liên hệ với hồi quy đa biến. Cần chỉ và đọc hình khi nói. |
| Thiết kế trực quan | 8/10 | Thang, khoảng tin cậy, đơn vị, dấu và màu đã đối chiếu. Hình hệ số chuẩn hóa vẫn dày và phù hợp hơn với phụ lục. |
| Bằng chứng trực quan | 9/10 | Phân bố, quan sát chồng điểm, hệ số, mức giảm R² và đuôi phần dư đều thấy được. Kiểm tra giả định vẫn giới hạn bởi cấu trúc dữ liệu. |
| Kể chuyện bằng hình | 8/10 | Từ bối cảnh đến mẫu hình, cách khớp, kết quả và giới hạn. Cần tập chuyển từ biểu đồ thô sang kết quả đã điều chỉnh. |
| Viết học thuật | 4/5 | Bài IEEE có nguồn đối chiếu, mô tả phương pháp và giới hạn. Phần diễn giải thực tiễn chịu giới hạn bởi thông tin về nguồn dữ liệu. |
| Trình bày | 8/10 | Có 12 slide chính, 4 phụ lục, ghi chú tổng 10 phút và đường rút gọn. Thời lượng thực tế chưa được diễn tập. |
| Vấn đáp | 4/5 | Có ví dụ và câu hỏi song ngữ gắn số liệu. Điểm này phụ thuộc khả năng giải thích một cách độc lập. |
| **Tổng dự kiến** | **85/100** | Đánh giá chuẩn bị, không phải điểm của giảng viên. |

## Kiểm tra tái lập và nộp bài

- [x] Tạo venv Python 3.14.5 mới, cài `requirements.txt`, chạy `pip check` và thực thi đủ 15 ô mã. Có 22 CSV và 14 hình. Giá trị số trong các CSV cũ không đổi. Bảng tương phản chỉ đổi nhãn đơn vị; `diagnostic_checks.csv` là bảng mới từ phép kiểm tra đã có.
- [x] Biên dịch paper và slide từ hình mới. Paper có 6 trang và khoảng 2.980 từ trước References theo văn bản trích xuất từ PDF. Slide có 16 trang, tỷ lệ 16:9. Đã kiểm tra tham chiếu, ví dụ OLS và các trang render trọng yếu.
- [x] Đối chiếu metadata nguồn và các nguồn trích dẫn. Hai video minh họa chưa đọc được, đã dùng ví dụ độc lập và đánh dấu là giả định.
- [x] Điền tên, lớp, mã sinh viên và giảng viên vào paper và slide tiêu đề. Biên dịch lại cả hai PDF.
- [ ] Sinh viên kiểm tra tuyên bố sử dụng AI, tập nói và thử trả lời câu hỏi ngoài kịch bản.
- [ ] Đóng gói paper, slide và repo tái lập theo cổng nộp. Hai tài liệu đã đọc yêu cầu paper, slide và công việc tái lập. Chưa thấy yêu cầu nộp Power BI.
