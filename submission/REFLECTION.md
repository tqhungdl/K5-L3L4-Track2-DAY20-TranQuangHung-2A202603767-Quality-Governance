# Phản tư kỹ thuật

| Nội dung | Ghi nhận |
|---|---|
| Một quyết định kỹ thuật đã đổi sau phép kiểm. Ghi tên phép kiểm và thay đổi. | Sau khi đối chiếu ca `test_conflict_checked_before_row_rules`, cách xử lý Silver được chọn là so payload nguồn trước khi lọc lỗi từng hàng. Cùng khóa nhưng số tiền một bên là chuỗi và bên kia là số nguyên phải cách ly cả nhóm, để cổng validity không làm mất dấu xung đột. |
| Một giới hạn còn lại và tình huống ảnh hưởng đến kết quả. | Detector span dựa vào mẫu định dạng. Ghi chú chứa họ tên hoặc địa chỉ tự do vẫn có thể nhận diện khách hàng dù không khớp email, điện thoại hay số định danh. Kết quả 78/78 span của fixture chỉ đo các mẫu có nhãn trong bộ kiểm công khai. |
| Mức dùng AI theo RULES, công cụ và phần đã dùng nếu có, cùng cách tự kiểm. | Codex hỗ trợ đọc quy định, sinh SQL, Python và bước CI cho CP1–CP5, chạy và gỡ lỗi phép kiểm, rồi soạn báo cáo và phản tư CP6. Kiểm chứng bằng các phép kiểm checkpoint, test tích hợp, lượt chạy `run.py all` và `evaluate.py`, đồng thời đối chiếu số liệu với JSON, JUnit, audit và dòng nguồn được dẫn trong báo cáo. |
