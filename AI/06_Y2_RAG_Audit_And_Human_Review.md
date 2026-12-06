# KIỂM TRA Y2 – RAG, GEN AI, V1/V2 VÀ MINH CHỨNG THỰC TẾ

## 1. Hiện trạng được đối chiếu

- `AI/01_Prompt_RAG.txt` là **prompt tái lập**, không phải bản xuất hội thoại gốc. Không trình bày như ảnh chụp prompt đã gửi thật.
- `AI/02_AI_Generated_TestPlan_V1.md`, `AI/03_AI_Generated_TestCases_V1.csv` là bản V1 lưu trong dự án.
- `AI/04_AI_Review_And_Edits.md` mô tả các điều chỉnh V1→V2, đã được sinh viên đối chiếu lại với mã nguồn `web/main.js` và bộ 41 test case thực tế.
- `docs/04_RAG_Retrieval_Context.md` và `rag/retrieval_log.md` lưu kết quả truy xuất ngữ cảnh cục bộ phục vụ bổ sung prompt.
- Y3/Y4: JUnit 30/30 PASS, Selenium UI 11/11 PASS, tổng cộng 41/41 PASS theo báo cáo Maven Surefire và ảnh chụp Terminal.

## 2. Quy trình tạo minh chứng retrieval trên VS Code

1. Chạy script truy xuất cục bộ tại thư mục gốc dự án (chứa `pom.xml`): `node scripts/rag-retrieve.cjs --topic all`
2. Kiểm tra log truy xuất tại `rag/retrieval_log.md` (gồm BR-ID, đường dẫn tệp, số dòng mã JavaScript, mã băm SHA-256).
3. Kiểm tra prompt đã chèn ngữ cảnh tại `AI/05_Prompt_Enriched_From_Retrieval.txt`.
4. Đối chiếu đầu ra AI với mã nguồn thực tế (`web/main.js`) và bộ Test Case cuối cùng (`docs/03_Test_Cases_Final_41_PASS.xlsx`), ghi nhận quyết định chỉnh sửa tại `AI/07_AI_to_V2_Gap_Review.md`.

## 3. Nhật ký kiểm chứng thực tế của sinh viên (Đã hoàn thành ngày 06/12/2026)

| Nội dung cần kiểm tra                            | Nguồn đối chiếu                                                                             | Kết quả kiểm tra thực tế                                                                                                                                                                                                          | Quyết định của tôi                                                                                                                                                                        |
| ------------------------------------------------ | ------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Đăng ký: email, phone, password, trùng tài khoản | `BR-REG-01…06` + `handleRegisterPage()` (`web/main.js`)                                     | Email kiểm tra bằng `^[^\s@]+@[^\s@]+\.[^\s@]+$`, SĐT kiểm tra bằng `^0[0-9]{9}$`, mật khẩu tối thiểu 6 ký tự và khớp xác nhận; kiểm tra trùng username/email không phân biệt hoa thường trước khi lưu vào `YukiUsers`.           | Giữ đầy đủ các ca kiểm thử hợp lệ, sai định dạng, biên 5 ký tự và trùng tài khoản; đã kiểm chứng PASS ở cả `BusinessRuleUnitTest` và `RegistrationUiTest`.                                |
| Đăng nhập đúng/sai                               | `BR-LOGIN-01…03` + `handleLoginPage()` (`web/main.js`)                                      | Tìm kiếm theo username hoặc email (không phân biệt hoa thường) và đối chiếu mật khẩu; đăng nhập đúng lưu `YukiCurrentUser` và chuyển hướng `index.html`, sai hiển thị thông báo tại `#general-login-error`.                       | Giữ đủ 3 kịch bản UI trong `LoginUiTest` (username hợp lệ, sai mật khẩu, email viết hoa) cùng các ca Unit test; đạt PASS toàn bộ.                                                         |
| Giỏ hàng: thêm/xem/sửa/xóa                       | `BR-CART-01…04` + `addToCart()`, `updateQuantity()`, `removeFromCart()`, `renderCartPage()` | Thêm sản phẩm mới tạo `quantity = 1`, sản phẩm đã có tăng thêm 1; cập nhật số lượng chặn giá trị `< 1` (tối thiểu là 1); xóa dòng yêu cầu hộp thoại `confirm()`. Khi key `YukiCart` chưa tồn tại, hệ thống tự nạp 2 sản phẩm mẫu. | Cấu hình `BrowserTestBase.resetStorage()` chủ động gán `YukiCart = '[]'` trước mỗi test để cô lập dữ liệu; kiểm thử đầy đủ thao tác CRUD dòng giỏ hàng trong `CartCrudUiTest` (5/5 PASS). |
| Phí vận chuyển biên 299.999/300.000              | `BR-SHIP-01` + `renderCheckoutPage()`                                                       | Đơn hàng có tạm tính `< 300.000đ` tính phí vận chuyển `30.000đ`; từ `300.000đ` trở lên được miễn phí vận chuyển (`0đ`).                                                                                                           | Giữ các ca kiểm thử giá trị biên dưới (`299.999đ`) và tại ngưỡng (`300.000đ`) trong `BusinessRuleUnitTest`.                                                                               |
| Voucher YUKI20 / FREESHIP / invalid              | `BR-VOUCH-01` + `applyVoucher()`                                                            | Mã `YUKI20` giảm cố định `50.000đ`, `FREESHIP` giảm cố định `30.000đ`, mã không hợp lệ giảm `0đ`. Mã `FREESHIP` vẫn trừ `30.000đ` ngay cả khi phí vận chuyển đã bằng `0đ`.                                                        | Kiểm thử đúng theo hành vi thực tế của mã nguồn; ghi nhận hiện tượng giảm cố định của `FREESHIP` vào mục rủi ro/giới hạn thay vì tự ý sửa code Y1.                                        |
| CRUD của dòng giỏ, không phải CRUD catalog       | `ProductsPage`, `CartPage` và `web/main.js`                                                 | Dự án là website thương mại điện tử tĩnh phía client dùng `localStorage`; không có chức năng quản trị thêm/sửa/xóa danh mục sản phẩm gốc hay backend Controller.                                                                  | Xác định rõ phạm vi kiểm thử UI của Y4 là CRUD trên dòng giỏ hàng (cart item) tại `products.html` và `cart.html`, tránh nhầm lẫn sang CRUD quản trị sản phẩm.                             |

**Tuyên bố trung thực khi bảo vệ:** “Em sử dụng AI hỗ trợ đề xuất Test Plan và Test Case; dùng script Node.js truy xuất Business Rules và các đoạn mã nguồn liên quan từ dự án để làm ngữ cảnh cho prompt. Đây là quy trình truy xuất tệp cục bộ có khả năng tái lập (local context retrieval), không phải hệ thống vector RAG. Em đã tự đối chiếu thủ công các đầu ra với mã nguồn, kiểm chứng bằng JUnit 5 và Selenium WebDriver, đồng thời lưu riêng log thực thi thật.”

## 4. Giới hạn kỹ thuật nêu rõ

- Script `rag-retrieve.cjs` thực hiện truy xuất ngữ cảnh cục bộ từ mã nguồn dự án, không sử dụng vector database hay embeddings.
- Kết quả 41/41 PASS dựa trên bộ test case đã thiết kế và chạy thực tế, kèm đầy đủ báo cáo Surefire XML/TXT trong thư mục `evidence/final-test-results/` và `target/surefire-reports/`.
