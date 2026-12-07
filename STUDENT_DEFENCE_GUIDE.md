# Hướng dẫn bảo vệ Beyond Grades

## Câu chuyện và thời lượng

Dẫn từ điểm thi ghi nhận trong Kaggle đến ba nhóm yếu tố, rồi cho thấy vì sao cần điều chỉnh các yếu tố đồng thời. Câu hỏi là các yếu tố liên quan đến thói quen học, gia đình, và môi trường xã hội liên hệ thế nào với kết quả học tập. Đọc đồ thị chuyên cần trước khi diễn giải hệ số đã điều chỉnh.

- **10 phút:** đi theo `\note` ở 12 slide chính. Dừng ở hình OLS để chỉ chấm thật, chấm dự báo và khoảng cách dọc. Ở kết quả, đọc một hệ số cụ thể rồi chuyển sang đóng góp theo nhóm và giới hạn.
- **5 phút nếu cần:** slide 1–3 khoảng 35 giây, slide 4–5 khoảng 50 giây, slide 6–7 khoảng 65 giây, slide 8–9 khoảng 70 giây, slide 10–12 khoảng 80 giây. Với slide 11, gói giới hạn nguồn dữ liệu và suy luận trong một câu.
- Giữ slide phụ lục cho phần hỏi đáp. Tập diễn giải hình bằng lời của mình, rồi kiểm tra câu trả lời bằng bảng gốc.

## Hiểu dữ liệu và mô hình

- **Dữ liệu:** Kaggle ghi CC0, 6.607 dòng, 20 cột. `Exam_Score` là điểm thi cuối kỳ, còn `Previous_Scores` là điểm các kỳ thi trước theo mô tả. Không có thông tin đủ để xác minh quy trình lấy mẫu, sinh dữ liệu, thời điểm đo của mọi biến hoặc thang điểm chính thức. CV trong cùng file không kiểm tra được những điều đó.
- **Xử lý:** kiểm tra trùng và thiếu kết quả. Giữ điểm 101 trong mô hình chính, thử giới hạn 0–100 riêng. Điền mã trung vị đã làm tròn cho các biến thứ bậc thiếu và thêm chỉ báo thiếu, rồi thử lại trên các dòng đầy đủ. Mã 0/1/2 áp đặt khoảng cách đều giữa các bậc. Biến có/không dùng mốc No. Nữ và trường tư là mốc cho hai biến chỉ báo tương ứng.
- **Nhóm biến:** kiểm soát điểm trước đó, giới và tình trạng khuyết tật học tập để tạo mốc. Ba nhóm còn lại phản ánh hành vi học, điều kiện gia đình và môi trường học. Gia sư và động lực nằm trong nhóm học tập như chỉ dấu tham gia. Nguồn lực học được xem là hỗ trợ gia đình, còn Internet được xem là hạ tầng học. Đây là cách phân nhóm có thể tranh luận. Xem [từ điển biến](tables/variable_dictionary.csv).
- **OLS:** trong ví dụ minh họa, một điểm quan sát 62 và dự báo 61,5 cho phần dư +0,5, bình phương bằng 0,25. Cộng bình phương cả ba phần dư cho đường ngang được 6, còn đường OLS được 1,5. Với nhiều biến, ý tưởng vẫn là tối thiểu hóa tổng bình phương phần dư, nhưng giá trị dự báo dùng tất cả biến trong mô hình.
- **Hệ số và CI:** tăng từ 80% lên 90% chuyên cần là 10 điểm phần trăm. Chênh lệch đó đi cùng khoảng +1,99 điểm thi, CI HC3 95% [1,95; 2,03], khi giữ cố định các biến khác. Khoảng tin cậy mô tả độ bất định của ước lượng. p-value đo mức độ dữ liệu bất thường dưới giả thuyết không và các giả định kiểm định. Hệ số nhỏ vẫn có thể có p-value nhỏ. Nếu CSV in p bằng 0 do giới hạn số học, diễn đạt là rất nhỏ.
- **R²:** 0,727 là tỷ lệ phương sai điểm được mô hình đầy đủ giải thích trong mẫu. ΔR² tuần tự so với mô hình ngay trước đó. Mức giảm khi bỏ một khối so với mô hình đầy đủ, trong khi các khối khác vẫn có mặt. Bỏ nhóm học tập giảm khoảng 58,2 điểm phần trăm, gia đình 8,3 và xã hội/trường học 3,2. Đây là độ phù hợp trong mẫu theo cách mã hóa và phân nhóm hiện tại.

## Đọc hình và chẩn đoán

| Hình hoặc bảng | Cách giải thích khi được hỏi |
| --- | --- |
| Sơ đồ trong paper | Kaggle → quyết định về mẫu và mã hóa → bốn mô hình lồng nhau → hệ số, so sánh khối và kiểm tra độ tin cậy. |
| EDA và chuyên cần | Các cặp điểm trùng được gộp bằng chấm lớn trong scatter. Mẫu hình này chưa điều chỉnh. Điểm hiếm ở phía trên giúp dự đoán vấn đề phần dư. |
| Hai đường minh họa OLS | Cùng ba điểm giả định. Chấm trống là dự báo và đoạn cam là phần dư. Bình phương giúp sai số âm và dương không triệt tiêu. |
| Forest plot và mức giảm R² | Đọc chiều và đơn vị tương phản trước khi đọc khoảng tin cậy. Hình hệ số chuẩn hóa dùng SD để tạo thang chung, nhưng vẫn phụ thuộc cách mã hóa và độ phổ biến của nhóm. Hình mức giảm R² so sánh cả khối. |
| Chẩn đoán | Phần dư lớn nhất khoảng 30 điểm. Q–Q lệch rõ phía đuôi trên. VIF tối đa 1,01 cho thấy ít đa cộng tuyến trong đặc tả này. Breusch–Pagan có p=0,803, nên kiểm định không phát hiện phương sai thay đổi. Cook’s D tối đa 0,0466 và 50 dòng vượt ngưỡng sàng lọc 4/n, cần đọc cùng kết quả refit. |
| Độ nhạy và CV | Complete-case R²=0,721, giới hạn điểm R²=0,731. Bỏ 67 phần dư tuyệt đối lớn nhất cho R²=0,991 trên mẫu đã chọn. Các tương phản đang trình bày giữ dấu. CV dao động 0,589–0,897, phản ánh độ ổn định dự báo nội bộ. |

Kiểm tra đồ thị phần dư để tìm cong, thay đổi độ phân tán và điểm lớn. HC3 điều chỉnh cách ước lượng sai số chuẩn khi phương sai không đồng nhất, còn dạng mô hình, đuôi nặng và sự phụ thuộc giữa học sinh vẫn cần cân nhắc. File thiếu mã trường nên không kiểm tra được phân cụm. Không suy ra khảo sát thật hay dữ liệu tổng hợp chỉ từ R² sau khi bỏ các phần dư lớn.

## Câu hỏi giảng viên có thể hỏi

| Câu hỏi | Trả lời tiếng Việt | English answer |
| --- | --- | --- |
| Vì sao nghiên cứu câu hỏi này? | Để biết yếu tố nào đi cùng điểm thi trong một mô hình có xét đồng thời các nhóm yếu tố. | I wanted to compare how different student factors relate to exam scores after adjustment. |
| Vì sao chia nhóm như vậy? | Ba nhóm bám câu hỏi nghiên cứu và có lý do theo nội dung biến. Internet và tài nguyên học có thể nằm ở ranh giới. | The blocks represent distinct domains in the research question, although some measures span domains. |
| Vì sao OLS? | Điểm là biến số, hệ số có đơn vị rõ và mục tiêu là mô tả liên hệ có điều kiện. Mô hình phức tạp hơn không trực tiếp giải quyết mục tiêu này. | The outcome is numeric, and OLS gives interpretable conditional associations in score units. |
| OLS tính thế nào? | Tính dự báo từng dòng, lấy điểm thật trừ dự báo, bình phương rồi cộng. OLS chọn hệ số làm tổng đó nhỏ nhất. | OLS selects coefficients that minimise the sum of squared differences between observed and fitted scores. |
| Đọc hệ số, CI và p-value ra sao? | Phải nói rõ mức tăng và các biến giữ cố định. CI mô tả bất định, p-value được đọc dưới giả thuyết không. | A coefficient is a fitted difference for a stated contrast. The interval quantifies uncertainty under the fitted model. |
| Vì sao mô hình lồng nhau và R²? | Dùng cùng mẫu để xem mỗi khối thêm gì, rồi bỏ từng khối để kiểm tra đóng góp khi đã có các khối còn lại. | Nested models show sequential gains on a common sample. Drop-one comparisons condition on the other blocks. |
| Mô hình đáng tin tới đâu? | Các dấu của tương phản chính ổn định qua các refit. Đuôi dương lớn và CV dao động khiến kết luận dự báo cần thận trọng. | The displayed associations retained their direction, while the positive residual tail and variable held-out fit limit confidence. |
| Vì sao dùng các biểu đồ này? | Scatter cho mẫu hình thô, forest plot cho hệ số và bất định, đồ thị phần dư chỉ ra nơi mô hình sai. | Each figure answers a different question about observed patterns, adjusted estimates, or model errors. |
| Có thể kết luận nhân quả không? | Không. Các biến có thể bị nhiễu, thứ tự thời gian chưa xác minh, và chưa có thiết kế can thiệp hay dữ liệu độc lập. | The estimates are conditional associations. The data and design do not identify intervention effects. |
| Có tái lập được không? | Cài requirements, chạy notebook từ đầu để xuất CSV và hình, rồi chạy Tectonic theo README. | The README documents the environment, notebook execution and LaTeX builds. The notebook exports the evidence used in the deliverables. |
