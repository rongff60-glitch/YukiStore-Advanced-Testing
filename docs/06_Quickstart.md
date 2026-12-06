# HƯỚNG DẪN CHẠY YUKI STORE ASM Y1–Y4 TRÊN VS CODE (KHÔNG PYTHON)

## 1. Chuẩn bị

- Mở đúng `YukiStore_ASM_Y1_Y4` chứa `pom.xml` qua VS Code → File → Open Folder.
- Java JDK 17+, Maven, Node.js 18+, Brave (hoặc Edge / Cốc Cốc).
- Khuyến nghị cài **Extension Pack for Java** và **Maven for Java** trên VS Code.
- PowerShell kiểm tra: `java -version`, `mvn -version`, `node -v`.
- Lần đầu cần Internet để tải thư viện Maven và WebDriver; hình ảnh ngoài website cũng có thể cần mạng.

## 2. Y1 – chạy website

Mở Terminal tại thư mục chứa `pom.xml`:

```powershell
node scripts/start-site.cjs
```

Truy cập `http://127.0.0.1:8000/index.html` trong Brave; kiểm tra sản phẩm, đăng ký/đăng nhập, CRUD giỏ hàng. Dừng web server bằng Ctrl+C. Có thể chạy `scripts\start-site.cmd` thay thế.

## 3. Y3 – 30 test nghiệp vụ bằng JUnit 5 + Node.js

```powershell
mvn "-Dtest=BusinessRuleUnitTest" test
```

Kỳ vọng: `Tests run: 30, Failures: 0, Errors: 0` / `BUILD SUCCESS`. Đây là mục tiêu để kiểm tra **sau khi chạy**, không khẳng định thành công trên máy mới.

## 4. Y4 – 11 Selenium test trên Brave

**Không cần** chạy Node.js server; Java test tự mở `StaticWebServer`.

```powershell
mvn "-Dbrowser=brave" "-Dheadless=false" "-Dtest=RegistrationUiTest,LoginUiTest,CartCrudUiTest" test
```

Kiểm thử CRUD riêng:

```powershell
mvn "-Dbrowser=brave" "-Dheadless=false" "-Dtest=CartCrudUiTest" test
```

Chạy tất cả:

```powershell
mvn "-Dbrowser=brave" "-Dheadless=false" test
```

Mục tiêu 41 test (30 nghiệp vụ + 11 giao diện). Xem XML/TXT mới dưới `target/surefire-reports/`. Lưu ảnh `Tests run`, `BUILD SUCCESS` của lần chạy thật để nộp.

## 5. Trình duyệt khác

- Edge: thay `"-Dbrowser=brave"` bằng `"-Dbrowser=edge"`.
- Cốc Cốc: `"-Dbrowser=coccoc"`; có thể cần ChromeDriver phù hợp với phiên bản Chromium.
- Brave: nếu không tự dò tìm `brave.exe`, bổ sung ví dụ `"-DbrowserBinary=C:/Program Files/BraveSoftware/Brave-Browser/Application/brave.exe"` với đường dẫn thực tế.
- Selenium Manager có thể cần mạng để tải driver. Cảnh báo CDP không đồng nghĩa bài kiểm thử thất bại; căn cứ vào test và exceptions thực tế.

## 6. Đối chiếu & minh chứng

- `pom.xml`: `junit-jupiter`, `selenium-java`, `maven-surefire-plugin`.
- `src/test/java/vn/yukistore/asm/unit/BusinessRuleUnitTest.java`: `@ParameterizedTest`/assertions.
- `src/test/java/vn/yukistore/asm/ui/`: `@Test`, `@Tag`, assertions, Page Objects.
- `AI/`, `docs/`, `evidence/`: tài liệu Y2/RAG, test cases, kết quả chạy từ máy người học.

Dữ liệu trong `evidence/final-test-results` là bản sao kết quả cũ, không phải lần chạy kiểm thử mới của gói ZIP này. Khi chạy mới, lấy `target/surefire-reports` làm nguồn xác minh.

## 7. Khi lỗi

- Không nhận lệnh `mvn`/`node`: kiểm tra PATH, mở lại Terminal.
- Không tìm thấy Brave: dùng `-DbrowserBinary=...`.
- Lỗi `Timed out receiving message from renderer`: kiểm tra mạng, phiên bản Brave, tài nguyên trang web và log; test fixture đã sử dụng trang setup tối giản.
- Không tìm thấy nút Thêm giỏ: xem log/locator `ProductsPage.java` và việc render sản phẩm bằng `DOMContentLoaded`.
- Website lỗi hình ảnh: ảnh nằm trên nguồn bên ngoài, không tự suy ra lỗi nghiệp vụ.
