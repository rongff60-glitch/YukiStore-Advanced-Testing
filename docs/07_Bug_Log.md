# BUG LOG – GIỚI HẠN VÀ RỦI RO

| ID | Mức độ | Vấn đề xác định qua code | Hướng xử lý |
|---|---|---|---|
| BUG-01 | Trung bình | Trong `renderCheckoutPage()`, đơn ≥300.000đ đã có phí ship 0; áp `FREESHIP` vẫn trừ thêm 30.000đ qua `discountAmount`. Có thể sai so với ý nghĩa miễn phí vận chuyển. | Giữ nguyên source vì chưa có đặc tả khác; làm rõ yêu cầu với giảng viên. Nếu sửa, điều chỉnh case và quy tắc. |
| RISK-02 | Cao (nếu triển khai thật) | `YukiUsers` lưu mật khẩu thuần văn bản trong localStorage. | Chỉ dùng dữ liệu giả trong ASM; dự án thực cần backend + password hashing + session security. |
| RISK-03 | Trung bình | `checkout()` không lưu đơn hàng ra database/API; chỉ clear cart và alert. | Không mô tả là giao dịch thật; ngoài scope Y1–Y4. |
| RISK-04 | Thấp | Ảnh sản phẩm và bản đồ Leaflet tải CDN, có thể trống khi offline. | Đã bổ sung guard `typeof L === "undefined"` để bản đồ không chặn phần khởi tạo trang chủ. |
| RISK-05 | Thấp | Nếu key `YukiCart` không có, website tự hiển thị hai sản phẩm mẫu. | Test bắt buộc đặt `YukiCart=[]` trước mỗi test. |
| RISK-06 | Trung bình | Các ô tìm kiếm/DOM dùng innerHTML với nội dung người dùng trong một số luồng. | Không nhập dữ liệu nhạy cảm; kiến nghị escape HTML khi nâng cấp bảo mật. |

**Không phát minh stack trace**: chưa chạy Selenium trên máy Windows của người học, nên chưa có log lỗi Selenium thực. Có thể bổ sung bằng log thực tế từ `target/surefire-reports` ở lần chạy sau.
