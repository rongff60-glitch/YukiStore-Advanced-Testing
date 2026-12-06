# TEST PLAN – YUKI STORE | ASM GIAI ĐOẠN 1 (Y1–Y4)

**Môn:** Kiểm thử nâng cao cùng AI (Java)  
**Đối tượng:** Website Yuki Store, mã nguồn HTML/CSS/JavaScript do người học cung cấp  
**Phạm vi:** Y1–Y4; Y5 GitHub Actions và Y6 tổng hợp minh chứng toàn quy trình chưa thuộc giai đoạn này.  
**Phiên bản:** 2.0 (AI-assisted, đã đối chiếu mã nguồn) | **Ngày:** 16/11/2026  
**Người thực hiện:** [Điền tên và mã sinh viên trước khi nộp]

## 1. Mục tiêu
- Bảo đảm website sau chuẩn hóa tên tệp có thể tải các trang chính và thực thi các luồng đăng ký, đăng nhập, giỏ hàng, thanh toán demo.
- Chứng minh áp dụng kỹ thuật phân lớp tương đương (EP), giá trị biên (BVA), bảng quyết định và chuyển trạng thái.
- Đưa các business rule đã truy xuất từ mã nguồn thật vào prompt Gen AI theo quy trình RAG thủ công, rồi biên tập test case.
- Thực thi unit-like test trên logic gốc bằng JUnit (gọi Node VM) và kiểm thử UI với Selenium Page Object Model.

## 2. Phạm vi
**Trong phạm vi:** đăng ký (6 trường), đăng nhập, tạo/xem/cập nhật/xóa dòng giỏ hàng, điều kiện thanh toán, phí vận chuyển, voucher.  
**Ngoài phạm vi:** cổng thanh toán thực, backend API, database, phân quyền admin, tồn kho, vận chuyển, CI/CD (Y5), và các chức năng chưa có trong source.

## 3. Cơ sở kiểm thử & kỹ thuật
- `web/main.js`: `handleRegisterPage`, `handleLoginPage`, `addToCart`, `renderCartPage`, `updateQuantity`, `removeFromCart`, `proceedToCheckout`, `renderCheckoutPage`, `applyVoucher`.
- `web/register.html`, `web/login.html`, `web/products.html`, `web/cart.html`, `web/checkout.html`: form/ID và nút tương tác thực tế.
- `docs/02_Business_Rules.md`: truy xuất business rule kèm vị trí và bằng chứng nguồn.
- Test case: `docs/03_Test_Cases.csv` và `docs/03_Test_Cases.xlsx`.

## 4. Môi trường & công cụ
- Website: trình duyệt Chrome hoặc Chromium; HTTP server cục bộ hoặc Java StaticWebServer tự khởi tạo.
- Java JDK 17+, Apache Maven 3.9+, Node.js 18+, Google Chrome.
- JUnit Jupiter 5.13.4, Selenium Java 4.51.0, Maven Surefire 3.5.4, Page Object Model.
- Maven tải dependency và Selenium Manager có thể tải driver trong lần chạy đầu (cần mạng).
- Website lưu người dùng, giỏ hàng và phiên vào `localStorage`, **không có backend**.

## 5. Ma trận & tiêu chí
| Nhóm | JUnit Y3 | Selenium Y4 | Kỹ thuật |
|---|---:|---:|---|
| Đăng ký | 11 | 3 | EP, BVA |
| Đăng nhập | 5 | 3 | EP, đường đi chính |
| Giỏ hàng & điều kiện checkout | 9 | 5 | Chuyển trạng thái, bảng quyết định |
| Voucher & phí ship | 5 | 0 | BVA, bảng quyết định |
| **Tổng** | **30** | **11** | **41 test case** |

**Tiêu chí vào:** file đủ, Java/Node/Maven/Chrome chạy, không có test data từ phiên cũ, server khởi tạo thành công.  
**Tiêu chí ra:** mọi case mục tiêu được thực thi, báo cáo `target/surefire-reports` được lưu; lỗi được ghi nhận không che giấu; mỗi mã TC truy về script tương ứng.  
**Quản trị dữ liệu:** mỗi browser test xóa localStorage/sessionStorage, seed `YukiCart=[]`, người dùng giả định danh tính kiểm thử, không dùng dữ liệu thật.  
**Nguy cơ:** CDN hình ảnh/bản đồ thiếu mạng; ChromeDriver khởi tạo khi mạng bị chặn; form password demo lưu plaintext; không có database.

## 6. Thực thi & báo cáo
1. `node --check web/main.js` – kiểm tra cú pháp; mở website từ `scripts/start-site.cmd`.
2. `mvn -Dtest=BusinessRuleUnitTest test` – chạy Y3 (30 trường hợp).
3. `mvn -Dtest=RegistrationUiTest,LoginUiTest,CartCrudUiTest test` – chạy Y4 (11 trường hợp).
4. `mvn test` – chạy toàn bộ; đọc `target/surefire-reports/*.xml` và `*.txt`.
5. Không ghi PASS cho Y4 trước khi có report thực thi Selenium.

## 7. Vai trò của AI và kiểm soát chất lượng
AI đề xuất các lớp tương đương, bảng quyết định và Page Object từ ngữ cảnh mã nguồn truy xuất. Mỗi kết quả được kiểm tra lại với HTML/JS gốc; những đề xuất không có source như REST API, Spring Controller, DB CRUD được loại bỏ. Prompt, bản AI v1, và bản hiệu chỉnh v2 có trong thư mục `AI/`.
