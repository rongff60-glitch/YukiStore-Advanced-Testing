# BÁO CÁO KIỂM THỬ GIAI ĐOẠN 1

**Ngày:** 16/11/2026 | **Website:** Yuki Store  
**Mục đích:** Ghi nhận kết quả **thật** và các kiểm tra còn thiếu.

## Kết quả hiện có
| Hạng mục | Số test | Kết quả | Cách xác minh |
|---|---:|---|---|
| `node --check web/main.js` | 1 | PASS | Kiểm tra cú pháp JavaScript |
| Kiểm tra tệp/liên kết tĩnh | 8 trang | PASS | `evidence/static_y1_check.json` |
| Mở tệp qua HTTP local | 10 tệp | PASS (HTTP 200) | `evidence/static_http_check.json` |
| Business logic qua Node VM | 30 | **30 PASS / 0 FAIL** | `evidence/node_business_logic_verification.json` |
| JUnit chạy bằng Maven | 30 | **NOT RUN** | Không có Maven/dependencies tại môi trường tạo gói |
| Selenium Java WebDriver | 11 | **NOT RUN** | Chưa thể điều khiển Chrome qua Selenium tại môi trường tạo gói |

30/30 là kết quả *Node.js VM kiểm thử hàm JavaScript thật*, **không được báo cáo nhầm là JUnit**. Source Java/JUnit và Selenium đã viết và đóng gói nhưng chưa có báo cáo test run Java. Nếu thấy lỗi khi chạy trên Windows, cần ghi lại stack trace và chỉnh sửa đúng lỗi thực tế trước khi nộp.

## Thao tác chạy trên máy sinh viên
1. Dùng Java 17+, Node 18+, Maven 3.9+, Chrome.
2. Mở thư mục dự án chứa `pom.xml` trong IntelliJ hoặc Terminal.
3. Chạy `mvn -Dtest=BusinessRuleUnitTest test` → kiểm tra báo cáo JUnit.
4. Chạy `mvn -Dtest=RegistrationUiTest,LoginUiTest,CartCrudUiTest test` → kiểm tra báo cáo Selenium.
5. Chụp ảnh bảng Run Tests và lưu `target/surefire-reports/` vào thư mục minh chứng nếu giảng viên yêu cầu.

## Chú ý bản chất ứng dụng
Source gốc là web tĩnh; `localStorage` tạo user và giỏ hàng trong trình duyệt. Không có server Java hay API; Java trong bài ASM đóng vai trò **test harness**. `checkout()` chưa gửi đơn lên máy chủ. Những điều này không bị trình bày thành chức năng đã hoàn thiện.
