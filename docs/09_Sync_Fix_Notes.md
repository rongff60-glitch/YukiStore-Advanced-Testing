# GHI CHÚ ĐỒNG BỘ MÃ NGUỒN (30/11/2026)

## Lý do

ZIP mà người học gửi chứa một số file cấu hình **cũ** so với các bản vá Brave/Node.js đã được người học chạy thành công (log Y3: 30/30; log toàn bộ: 41/41, ngày 25/11/2026). Mục đích: đồng bộ **cùng đúng phiên bản**. Không đổi nghiệp vụ website hoặc chuyển JUnit thành TestNG.

## Các thành phần được đồng bộ

1. `pom.xml`: bảo lưu JUnit 5 + Selenium, bổ sung tham số `browser`, `browserBinary`, `headless` cho Maven.
2. `BrowserTestBase.java`: chọn Brave (mặc định), Cốc Cốc, Edge, Chrome tùy chọn; dùng trang setup cục bộ gọn nhẹ để xóa storage trước test.
3. `StaticWebServer.java`: thêm endpoint chỉ dành cho kiểm thử `__selenium_setup__.html`, không thêm file vào website.
4. `ProductsPage.java`: locator sản phẩm 1 và explicit wait, xác nhận thêm vào localStorage.
5. `web/main.js`: **chỉ** chuyển đăng ký khởi tạo `window.onload` sang `DOMContentLoaded`; các hàm nghiệp vụ được giữ nguyên.
6. `tests/js/business-case-runner.cjs`: fixture DOM hỗ trợ `addEventListener`, không đổi 30 test case.
7. Thêm `scripts/start-site.cjs` và `.vscode` tasks; `.cmd` và `.sh` chạy bằng Node.js, không cần Python 3.
8. Cập nhật README và Quickstart để nêu rõ cách chạy trên VS Code/Brave và giới hạn minh chứng.

## Phần không thay đổi

- `web/*.html`, `web/style1.css` và nghiệp vụ JS (đăng ký, đăng nhập, giỏ hàng, voucher).
- Các file JUnit/Selenium test classes, test IDs, assertions; không thêm hoặc bỏ test.
- Tài liệu Y2, Test Plan, Test Case, báo cáo Word, file AI/RAG, minh chứng người học đã sao lưu.

## Kiểm tra tại thời điểm đóng gói

Xem `VALIDATION_RESULTS.txt` ở thư mục gốc. Môi trường đóng gói không có Maven và không có trình duyệt Brave trên Windows; chưa thể xác nhận 41/41 test Selenium chạy lại tại đây. Log lưu trong `evidence/` là log **lịch sử**, không phải kết quả tái chạy mới.

## Điểm cần lưu ý

Các file trong thư mục `target/` là output biên dịch/báo cáo cũ, nên không đưa vào ZIP mới để tránh dùng nhầm và giảm dung lượng. Bạn chỉ cần chạy lại Maven để sinh `target` mới, sau đó lấy `target/surefire-reports/` làm minh chứng.

Tài liệu cũ như `AI/` hoặc báo cáo ngày 25/11 được giữ nguyên nhằm bảo toàn hồ sơ, không tự coi là dữ liệu cập nhật mới.

## Tính nhất quán của minh chứng RAG

- `evidence/rag/retrieval_log.md` và `AI/05_Prompt_Enriched_From_Retrieval.txt`: **bản lịch sử** sinh ngày 27/11/2026, SHA-256 của `web/main.js` trước đồng bộ là `9c05d9...`. Giữ nguyên vì đã được sử dụng cho lần Generation trước.
- `evidence/rag/retrieval_log_after_sync_20261130.md`: bản truy xuất mới từ website sau khi đồng bộ, có SHA-256 hiện tại.
- `AI/10_Prompt_Enriched_After_Source_Sync_20261130.txt`: prompt mới có dữ liệu truy xuất tương ứng, **chưa gửi vào AI để Generation**; không ghi nhận là một bài test hay đầu ra AI mới.
- Vì bản sửa `main.js` chỉ thay sự kiện khởi tạo DOM, các quy tắc nghiệp vụ được giữ nguyên.
