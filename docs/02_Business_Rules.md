# BUSINESS RULES – TRI THỨC ĐẦU VÀO RAG

**Phương pháp:** truy xuất thủ công các đoạn liên quan từ mã nguồn do người học cung cấp; mã hóa thành các business rule và nạp vào ngữ cảnh Gen AI. Không giả định có backend, Controller hay RAG vector database. Đây là **context-grounded/manual retrieval**, cần giảng viên chấp thuận nếu môn học đòi hỏi xây dựng retriever tự động.

| Mã | Business rule được mã nguồn hỗ trợ | Nguồn |
|---|---|---|
| BR-REG-01 | Đăng ký yêu cầu họ tên, username, email, số điện thoại, mật khẩu, nhập lại mật khẩu không rỗng | `main.js` → `handleRegisterPage()`; `register.html` |
| BR-REG-02 | Email được kiểm bởi regex `^[^\s@]+@[^\s@]+\.[^\s@]+$` | `handleRegisterPage()` |
| BR-REG-03 | Điện thoại gồm 10 chữ số, bắt đầu `0` theo regex `^0[0-9]{9}$` | `handleRegisterPage()` |
| BR-REG-04 | Mật khẩu dài ít nhất 6 ký tự; xác nhận phải khớp | `handleRegisterPage()` |
| BR-REG-05 | Username và email không trùng (so sánh không phân biệt hoa thường) | `handleRegisterPage()` |
| BR-REG-06 | Đăng ký thành công lưu `YukiUsers` vào localStorage, hiện alert, đến login.html | `handleRegisterPage()` |
| BR-LOGIN-01 | Username/email và password không được rỗng | `handleLoginPage()` |
| BR-LOGIN-02 | Chỉ đăng nhập nếu username hoặc email và password đúng; sai sẽ báo lỗi | `handleLoginPage()` |
| BR-LOGIN-03 | Truy tìm username/email không phân biệt hoa thường; thành công lưu `YukiCurrentUser` và đến index.html | `handleLoginPage()` |
| BR-CART-01 | Thêm sản phẩm chưa có → tạo dòng quantity=1; đã có → tăng quantity một đơn vị | `addToCart()` |
| BR-CART-02 | Giỏ hiển thị giá thành tiền mỗi dòng (`price*quantity`) và tổng | `renderCartPage()` |
| BR-CART-03 | Update quantity chỉ chấp nhận giá trị mới ≥1; số lượng tối thiểu là 1 | `updateQuantity()` |
| BR-CART-04 | Xóa sản phẩm chỉ khi người dùng đồng ý `confirm()` | `removeFromCart()` |
| BR-CHECK-01 | Không thể tiếp tục thanh toán khi giỏ rỗng hoặc chưa đăng nhập | `proceedToCheckout()`, `renderCheckoutPage()` |
| BR-SHIP-01 | Đơn từ 300.000đ miễn phí ship; dưới mức này phí 30.000đ | `renderCheckoutPage()` |
| BR-VOUCH-01 | Mã YUKI20 giảm cố định 50.000đ, FREESHIP giảm 30.000đ, mã không hợp lệ giảm 0 | `applyVoucher()` |

## Giới hạn cần ghi đúng khi bảo vệ
- `web/main.js` là client-side code. Không có hàm `Controller` hoặc Java service trong source bạn cung cấp; vì vậy Java JUnit test gọi Node.js VM để chạy **chính hàm JavaScript thật**, còn Selenium kiểm tra UI.
- `YukiCart` tự có **2 sản phẩm mẫu** khi key chưa tồn tại. Để test độc lập phải seed `YukiCart=[]`; không nên kết luận giỏ mặc định trống cho mọi người dùng.
- `FREESHIP` trong mã được triển khai như giảm 30.000đ cố định, kể cả khi phí ship đã 0 do đạt ngưỡng. Đây là hành vi thực tế, chưa khẳng định phù hợp tên mã. Xem `07_Bug_Log.md`.
- `checkout()` chỉ xóa giỏ và thông báo đã ghi nhận đơn, chưa ghi backend hay giao dịch ngân hàng.
- Ảnh CDN, Font Awesome và Leaflet phụ thuộc mạng; khung chức năng lõi có thể được kiểm thử riêng khi thiếu tài nguyên bên ngoài.
