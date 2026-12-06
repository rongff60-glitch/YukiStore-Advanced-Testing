# Y4 – Khắc phục lỗi Brave Renderer Timeout (30/11/2026)

## 1. Minh chứng lỗi

- Lệnh người học đã chạy: `mvn "-Dbrowser=brave" "-Dheadless=false" test`.
- Tổng 41 ca, 40 ca không gặp lỗi, 1 ca gặp lỗi kỹ thuật (`CART_UI_05_minimumQuantityIsOne`).
- Stack trace: `BrowserTestBase.openClean()` → `driver.get(.../products.html)` báo `TimeoutException: Timed out receiving message from renderer: 29.987`.
- **Không** có bằng chứng rằng quy tắc số lượng tối thiểu sai: ca kiểm thử chưa tới bước assertion nghiệp vụ.
- Cảnh báo `CDP 158/155` có xuất hiện nhưng không phải nguyên nhân đã được chứng minh của timeout.

## 2. Phân tích nguyên nhân

Brave/Selenium dùng `PageLoadStrategy.EAGER`: lệnh `driver.get()` đợi sự kiện DOMContentLoaded. Một số trang Yuki Store tham chiếu CDN Font Awesome, Leaflet, ảnh Unsplash. Khi trình duyệt hoặc mạng phản hồi chậm, sự kiện tải trang có thể bị kéo dài. Đây là **giả thuyết phù hợp với stack trace**, chưa phải chứng minh duy nhất về nguyên nhân renderer stall.

## 3. Các thay đổi tập trung vào bộ kiểm thử

1. `BrowserTestBase.java`: dùng `PageLoadStrategy.NONE` và `waitForPage()` chờ URL, DOM và phần tử/nghiệp vụ tương ứng (`products`, `cart`, `register`, `login`); giữ cơ chế reset `localStorage`.
2. `CartCrudUiTest.java`: sau khi thêm sản phẩm, dùng `openPage("cart.html")` thay vì điều hướng không chờ.
3. `StaticWebServer.java`: thêm Content-Security-Policy cho **trang HTML phục vụ Selenium**, mặc định không nạp ảnh, icon font hoặc script từ Internet; không thay nội dung các tệp website. Ảnh/biểu tượng có thể không xuất hiện trong trình duyệt test, nhưng dữ liệu sản phẩm, form và DOM vẫn được kiểm thử.
4. `pom.xml`: tùy chọn `test.allowExternalAssets=false`. Có thể bật lại bằng `"-Dtest.allowExternalAssets=true"` để kiểm tra tài nguyên Internet; chế độ này có thể phát sinh lại timeout khi mạng chậm.

**Không sửa** các hàm nghiệp vụ trong `web/main.js`, bộ Test Case, assertions hay các trang HTML.

## 4. Các bước kiểm chứng trên máy người học

Trong VS Code mở thư mục chứa `pom.xml`, chạy lần lượt:

```powershell
mvn "-Dbrowser=brave" "-Dheadless=false" "-Dtest=CartCrudUiTest#CART_UI_05_minimumQuantityIsOne" test
mvn "-Dbrowser=brave" "-Dheadless=false" "-Dtest=CartCrudUiTest" test
mvn "-Dbrowser=brave" "-Dheadless=false" test
```

Kỳ vọng cuối: `Tests run: 41, Failures: 0, Errors: 0, Skipped: 0` và `BUILD SUCCESS`. Chỉ ghi 41/41 PASS cho **bản vá này** khi máy người học xuất log mới. Nếu tiếp tục timeout, kiểm tra khả năng chạy riêng test trên `-Dbrowser=edge` và lưu log đầy đủ để xác định lỗi khác.

## 5. Giới hạn xác minh tại thời điểm xuất ZIP

- Đã thực thi 30 ca Node.js từ chính `web/main.js`: 30/30 PASS.
- Đã biên dịch `StaticWebServer.java`, xác nhận HTTP 200 và header CSP hợp lệ.
- Chưa chạy Maven + Selenium Brave Windows trên chính ZIP mới trong môi trường đóng gói.
- XML/TXT trong `evidence/final-test-results/` là **báo cáo lịch sử**, không phải kết quả xác nhận của bản vá mới.
