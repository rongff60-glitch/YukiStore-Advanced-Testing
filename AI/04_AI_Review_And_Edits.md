# SO SÁNH BẢN AI V1 VÀ BẢN HIỆU CHỈNH V2

| Mục | Đề xuất AI v1 | Bản hiệu chỉnh v2 có căn cứ |
|---|---|---|
| Nền tảng dự án | Mô tả chung website | Xác định HTML/CSS/JS thuần, không Controller/DB từ mã nguồn |
| CRUD Y4 | Chưa gắn màn hình | Chọn giỏ hàng; thao tác Create từ products.html, Read/Update/Delete tại cart.html |
| Test data | Chưa cách ly | Mỗi case có storage fixture; Selenium xóa storage trước khi chạy |
| BVA đăng ký | Thiếu biên | 5 ký tự mật khẩu, 9 số điện thoại, kiểm tra số đầu khác 0 |
| BVA vận chuyển | Thiếu biên | Giá trị 299.999 và 300.000đ |
| Bảng quyết định | Chưa phân rẽ | Nhánh confirm OK/Cancel và voucher valid/invalid |
| Kỹ thuật | JUnit chung chung | JUnit Java `@ParameterizedTest` gọi Node VM thực thi `web/main.js` |
| Selenium | Script rời rạc | Page Object `RegisterPage`, `LoginPage`, `ProductsPage`, `CartPage` |
| Minh chứng | Chưa tách kết quả | Lưu log Node 30/30; UI Selenium giữ NOT RUN đến khi Maven chạy thật |
| Rủi ro | Chưa chỉ ra | Mật khẩu plaintext, CDN map, voucher FREESHIP có khả năng giảm thừa |

**Về tác giả chỉnh sửa:** V2 do trợ lý AI rà soát và sửa theo source. Đây là tài liệu để sinh viên **tự xem lại, cá nhân hóa và xác nhận** trước khi nộp; không trình bày như đã được chính sinh viên chỉnh sửa nếu chưa thực hiện.

**Minh chứng cho Page Object:** gợi ý AI ban đầu là đặt lệnh WebDriver trực tiếp vào từng test; bản cuối tách locator và hành động vào `src/test/java/vn/yukistore/asm/pages/` và giữ assertions trong `ui/*Test.java`. Đây là một cách AI-assisted review; không có Cursor AI thực tế trong phiên làm việc này.
