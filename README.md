# YUKI STORE – ASM KIỂM THỬ NÂNG CAO CÙNG AI (Y1–Y4)

**Bản ổn định điều hướng Selenium trên Brave, cập nhật ngày 30/11/2026.** Dựa trên ZIP dự án người học gửi và các bản sửa lỗi đã được người học chạy trước đây. Website giữ nguyên HTML/CSS/JavaScript, không thêm backend hay thay đổi nghiệp vụ. **JUnit 5 là testing framework**; Selenium WebDriver điều khiển trình duyệt; Maven Surefire ghi kết quả PASS/FAIL; Node.js chạy business logic thật.

## Mở đúng thư mục

Trong VS Code: **File → Open Folder → `YukiStore_ASM_Y1_Y4`** (thư mục có `pom.xml`). Máy cần Java JDK 17+, Maven 3.9+, Node.js 18+, **Brave**. Không cần Python hoặc Google Chrome để chạy với Brave. Cần mạng lần đầu để Maven/Selenium Manager tải dependencies/driver.

## Khởi động website Y1

Mở PowerShell trong thư mục dự án:

```powershell
node scripts/start-site.cjs
```

Hoặc chạy `scripts\start-site.cmd`. Truy cập <http://127.0.0.1:8000/index.html>. Dừng server bằng `Ctrl+C`.

## Chạy JUnit Y3 và Selenium Y4

```powershell
# 30 ca nghiệp vụ (JUnit gọi JavaScript gốc qua Node.js)
mvn "-Dtest=BusinessRuleUnitTest" test

# 11 ca kiểm thử giao diện trên Brave
mvn "-Dbrowser=brave" "-Dheadless=false" "-Dtest=RegistrationUiTest,LoginUiTest,CartCrudUiTest" test

# Toàn bộ 41 ca
mvn "-Dbrowser=brave" "-Dheadless=false" test
```

**Bản sửa timeout cuối ngày 30/11:** Selenium hiện dùng `PageLoadStrategy.NONE` kết hợp `WebDriverWait` để xác nhận đúng phần tử trên từng trang; Java test server mặc định chặn ảnh/font/CDN bên ngoài **chỉ trong phiên Selenium** để tránh treo renderer vì mạng. Website chạy riêng bằng Node.js giữ nguyên các tài nguyên và giao diện. Nếu cần kiểm tra cả tài nguyên ngoài, chạy thêm `"-Dtest.allowExternalAssets=true"` (khi đó timeout tải mạng có thể xuất hiện trở lại). Chi tiết: `docs/10_Brave_Renderer_Timeout_Fix.md`.

Selenium tự khởi động server Java trên một cổng ngẫu nhiên; **không cần** mở server Node.js khi chạy Maven. Các lần Selenium chạy đều tạo phiên trình duyệt riêng và reset localStorage.

Trường hợp cần đổi trình duyệt: `-Dbrowser=edge` hoặc `-Dbrowser=coccoc`. Nếu Brave không tìm thấy exe: thêm `"-DbrowserBinary=C:/Program Files/BraveSoftware/Brave-Browser/Application/brave.exe"` với đường dẫn thực tế.

Kết quả kiểm thử sinh mới tại `target/surefire-reports/`. Bạn có thể dùng Terminal → Run Task trong VS Code nhờ `.vscode/tasks.json`.

## Hồ sơ ASM

- `AI/`: prompt, AI Generation, tự rà soát / RAG.
- `docs/`: Test Plan, Business Rules, Excel 41 test, báo cáo Word.
- `evidence/`: kết quả chạy mà người học đã sao lưu trước đó (mang tính **lịch sử**).
- `src/test/java/`: JUnit 5, Selenium Page Object, Java static server.
- `tests/js/`: môi trường Node.js cho 30 case.
- `web/`: nguyên website.
- `docs/06_Quickstart.md`: hướng dẫn chi tiết chạy trên VS Code.
- `docs/09_Sync_Fix_Notes.md`: tóm tắt đồng bộ và giới hạn kiểm tra.

**Lưu ý quan trọng:** các file XML/TXT cũ trong `evidence/final-test-results/` là kết quả đã được lưu từ những lần chạy trước; chúng **không tự xác nhận kết quả khi giải nén bản ZIP này**. Khi chạy lại, xem báo cáo mới trong `target/surefire-reports/`.

Y2 minh chứng Retrieval–Augmentation–Generation theo truy xuất tệp cục bộ, không phải vector RAG. Y5/GitHub Actions không thuộc phạm vi sửa này. JUnit 5 được giữ nguyên, không chuyển sang TestNG.
