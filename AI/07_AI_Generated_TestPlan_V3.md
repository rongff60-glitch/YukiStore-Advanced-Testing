# AI-GENERATED TEST PLAN V3 — YUKI STORE
**Môn:** Kiểm thử nâng cao cùng AI (Java) · **Phạm vi:** ASM Y1–Y4  
**Trạng thái:** BẢN AI SINH NGÀY 28/11/2026; CHỜ SINH VIÊN DUYỆT (không thay thế V2 đã kiểm thử)  
**Mô hình dùng cho bước Generation:** ChatGPT GPT-6  
**Đầu vào:** `05_Prompt_Enriched_From_Retrieval.txt`, `retrieval_log.md`, và bộ 41 ID V2 để đối chiếu.

## 1. Mục tiêu
Đánh giá các quy tắc nghiệp vụ hiện hữu của website Yuki Store, xác nhận các đường đi thành công và thất bại của đăng ký, đăng nhập, CRUD **dòng giỏ hàng** và điều kiện thanh toán bằng kỹ thuật EP, BVA, bảng quyết định, chuyển trạng thái. Duy trì khả năng truy vết mỗi test case về `BR-ID` và `web/main.js:<dòng>`.

## 2. Phạm vi và ngoài phạm vi
- **Trong phạm vi:** 6 trường đăng ký, chống trùng username/email, xác thực bằng username/email, tạo/xem/tăng giảm/xóa dòng giỏ hàng, yêu cầu đăng nhập trước thanh toán, ngưỡng vận chuyển 300.000đ, voucher YUKI20 và FREESHIP.
- **Ngoài phạm vi:** backend/API, Controller, cơ sở dữ liệu, cổng thanh toán thực tế, quản lý sản phẩm trên database, hiệu năng và CI/CD (Y5). Không suy đoán các chức năng này có tồn tại.
- **Giao diện Y4:** kiểm thử trên `register.html`, `login.html`, `products.html`, `cart.html`. `checkout.html` dùng làm cơ sở kiểm tra nghiệp vụ, không đưa vào CRUD của Y4.

## 3. Test basis / Retrieval
- **16 Business Rules**: BR-REG (6), BR-LOGIN (3), BR-CART (4), BR-CHECK (1), BR-SHIP (1), BR-VOUCH (1).
- **9 hàm JavaScript**: `handleRegisterPage` (848–932), `handleLoginPage` (934–977), `addToCart` (627–639), `updateQuantity` (641–653), `removeFromCart` (655–663), `renderCartPage` (665–727), `proceedToCheckout` (728–744), `renderCheckoutPage` (745–798), `applyVoucher` (800–817).
- **5 file UI có tồn tại:** `register.html`, `login.html`, `products.html`, `cart.html`, `checkout.html`. Log chỉ xác nhận tồn tại, **chưa cung cấp vị trí dòng HTML**.
- Hash SHA-256 nguồn đã ghi trong `retrieval_log_INPUT.md`; khi source thay đổi, phải truy xuất lại.

## 4. Chiến lược thiết kế
| Kỹ thuật | Cách áp dụng |
|---|---|
| EP | Rỗng/không rỗng, đúng/sai định dạng, tài khoản đúng/sai, voucher hợp lệ/không hợp lệ |
| BVA | Mật khẩu 5/6 ký tự, số điện thoại 9/10/11 chữ số, ngưỡng ship 299999/300000/300001 |
| Bảng quyết định | Xác nhận/hủy xóa; giỏ rỗng hay có sản phẩm × có đăng nhập hay chưa; mã voucher |
| Chuyển trạng thái | Giỏ rỗng → thêm → tăng/giảm → xóa; chưa đăng nhập → đăng nhập thành công |

## 5. Phân tầng kiểm thử
- **Y3:** JUnit Jupiter (Java) gọi Node.js VM để chạy hàm trong **web/main.js** thực tế, tránh viết lại giả lập nghiệp vụ bằng Java.
- **Y4:** Selenium WebDriver Java + Page Object Model trên Brave (Chromium), mỗi case mở trình duyệt với dữ liệu tách biệt.
- **Tách dữ liệu:** clear storage và seed `YukiCart=[]` vì trang hiện có thể khởi tạo sẵn hai sản phẩm khi key vắng mặt; dùng tài khoản giả định, không dữ liệu người thật.
- Chỉ xác nhận trạng thái thực thi bằng kết quả Maven Surefire; không biến dự thảo AI thành kết quả PASS.

## 6. Phân bố và mục tiêu
| Nhóm | Y3 | Y4 |
|---|---:|---:|
| Đăng ký | 11 | 3 |
| Đăng nhập | 5 | 3 |
| Giỏ hàng và điều kiện checkout | 9 | 5 |
| Voucher, phí vận chuyển | 5 | 0 |
| **Tổng số ID tương ứng bộ V2** | **30** | **11** |

Mục tiêu bản V3 là thiết kế và đối chiếu **41 mã test đã tồn tại**, cùng **8 đề xuất mở rộng chưa chạy** trong sheet `Gap_Proposals`. Các mã được giữ giống V2 để việc đối chiếu dễ kiểm chứng; đây không phải 41 test hoàn toàn mới độc lập.

## 7. Tiêu chí vào/ra và báo cáo
- **Entry:** code HTML/JS khởi động được; Maven, Java 17+, Node.js và Brave hợp lệ; test fixture chuẩn bị được; rule và nguồn còn khớp hash.
- **Exit:** toàn bộ ca được chọn đã thực thi, mỗi case có PASS/FAIL/ERROR/SKIP từ log; lưu XML/TXT Surefire; lưu ảnh tổng 30 và 41 case; nhật ký sửa lỗi.
- **Phân biệt kết quả:** 41/41 PASS là kết quả **bộ V2** theo log người học ngày 25/11/2026; tập V3 trong tài liệu này là **AI design draft**, chưa thực thi riêng lần nào.

## 8. Rủi ro và giới hạn
1. `YukiUsers` lưu mật khẩu plaintext (`web/main.js:926–927`): không phù hợp ứng dụng production.
2. FREESHIP trừ cố định 30.000đ kể cả khi `shippingFee=0` theo ngưỡng (`web/main.js:786–787, 807–810`): cần xác nhận chính sách thương mại trước khi coi là bug.
3. Ảnh và tài nguyên CDN có thể khiến UI Selenium timeout; tránh dùng việc tải hình ảnh làm điều kiện chờ.
4. Selenium CDP có thể cảnh báo lệch phiên bản Chromium nhưng cảnh báo đơn lẻ không phải FAIL nếu assert vẫn đạt.
5. Đây là **file-based retrieval + prompt augmentation**, không phải vector DB/embedding/agent retriever; không gọi là hệ thống RAG đầy đủ khi bảo vệ.

## 9. Công việc cần sinh viên duyệt
Đọc `AI/07_AI_to_V2_Gap_Review.md`, quyết định có thêm 8 đề xuất hay không, tự xác nhận baseline V2 và lưu ảnh/log thực thi tại máy. Không ghi “sinh viên đã tự chỉnh sửa” cho phần do AI tạo nếu chưa thực hiện.
