# RAG CONTEXT PACK – THÔNG TIN TRUY XUẤT

## 1. Nguồn được truy xuất (retrieval)
- `Assignment.pdf`, trang 2: Y1 dùng dự án cũ, Y2 thiết kế Test Case + Gen AI/RAG + prompt và bản chỉnh sửa, Y3 JUnit, Y4 Selenium kiểm thử đăng ký/đăng nhập/CRUD.
- `web/main.js`, các hàm: `handleRegisterPage`, `handleLoginPage`, `addToCart`, `updateQuantity`, `removeFromCart`, `renderCartPage`, `proceedToCheckout`, `renderCheckoutPage`, `applyVoucher`.
- Các trường HTML thực tế: `regName`, `regUsername`, `regEmail`, `regPhone`, `regPass`, `regConfirmPass`, `loginUser`, `loginPass`, `cart-items`, `all-products`.

## 2. Augmentation
Nạp nguyên bảng BR-REG-01…BR-VOUCH-01 từ `docs/02_Business_Rules.md` vào prompt, yêu cầu mỗi test case map BR và hàm thực thi; không thêm chức năng chưa tồn tại.

## 3. Generation
Gen AI gợi ý Test Plan v1, 12 test case mẫu và cách tổ chức Java/JUnit + Selenium. Sau đó phiên bản v2 được đối chiếu trực tiếp với JS/HTML và mở rộng thành 41 test case.

## 4. Kiểm chứng (grounding)
- Số lượng 10 chữ số bắt đầu 0: có regex ngay trong `handleRegisterPage()`.
- Điểm biên shipping 300000: có điều kiện `subTotal >= 300000 ? 0 : 30000`.
- CRUD được xác định là CRUD **dòng giỏ hàng**, không phải CRUD catalog hay database.
- Giá trị YUKI20 thực tế là 50000 (không phải 20%).

## 5. Giới hạn
Đây là quy trình truy xuất-ngữ cảnh bằng nguồn cục bộ (manual RAG), không giả mạo kết quả từ hệ thống vector retrieval. Nếu giảng viên yêu cầu tool retriever thực tế, cần triển khai bổ sung ở Y6 hoặc trình bày cách truy xuất đoạn mã cụ thể.
