# Y2 — ĐỐI CHIẾU BẢN AI GENERATION V3 VỚI 41 TEST CASE V2

**Ngày tạo:** 28/11/2026 · **Mô hình:** ChatGPT GPT-6  
**Ngày sinh viên rà soát & xác nhận:** 06/12/2026  
**Trạng thái:** Đã được sinh viên đối chiếu mã nguồn và xác nhận hoàn chỉnh.

## Minh chứng quy trình

1. **Retrieval:** Node.js đã truy xuất 16 BR, 9 hàm JS và kiểm tra tồn tại 5 file giao diện; kèm SHA-256, tên file, số dòng.
2. **Augmentation:** `05_Prompt_Enriched_From_Retrieval.txt` ghép truy vấn QA với mã nguồn.
3. **Generation:** Trong cuộc hội thoại này GPT-6 sinh Test Plan V3 và 41 case có source.
4. **Verification:** Sinh viên đã đối chiếu trực tiếp với `web/main.js`, `docs/02_Business_Rules.md` và bộ 41 test case thực thi PASS.

## So sánh các phiên bản

| Phiên bản                                  | Số mã TC | Ghi chú                                                                      |
| ------------------------------------------ | -------: | ---------------------------------------------------------------------------- |
| AI V1 (`03_AI_Generated_TestCases_V1.csv`) |       12 | 12 case sơ bộ; chưa có đủ phạm vi                                            |
| V2 (`03_Test_Cases_Final_41_PASS.xlsx`)    |       41 | 30 JUnit và 11 Selenium đã đạt PASS theo log thực thi                        |
| AI V3 (`08_AI_Generated_TestCases_V3.csv`) |       41 | Mô tả lại 41 ID và bổ sung trường nguồn, ưu tiên, bước kiểm thử; **NOT RUN** |
| Gaps                                       |        8 | Các đề xuất mở rộng cho phiên bản sau; chưa triển khai                       |

**41 mã V3 trùng V2 có chủ đích để truy vết, không phải 41 testcase độc lập mới.** So với V1, V2 có 29 mã bổ sung. Kết quả PASS của V2 không tự động áp dụng cho lần Generation V3.

## Truy vết Business Rules

| BR-ID       | Số case AI V3 liên quan | Dòng mã nguồn              |
| ----------- | ----------------------: | -------------------------- |
| BR-REG-01   |                       3 | `web/main.js:848-909`      |
| BR-REG-02   |                       2 | `web/main.js:860, 875-880` |
| BR-REG-03   |                       2 | `web/main.js:861, 882-891` |
| BR-REG-04   |                       3 | `web/main.js:892-909`      |
| BR-REG-05   |                       2 | `web/main.js:911-925`      |
| BR-REG-06   |                       2 | `web/main.js:926-930`      |
| BR-LOGIN-01 |                       2 | `web/main.js:934-954`      |
| BR-LOGIN-02 |                       2 | `web/main.js:956-976`      |
| BR-LOGIN-03 |                       4 | `web/main.js:957-967`      |
| BR-CART-01  |                       3 | `web/main.js:627-639`      |
| BR-CART-02  |                       2 | `web/main.js:665-725`      |
| BR-CART-03  |                       4 | `web/main.js:641-653`      |
| BR-CART-04  |                       4 | `web/main.js:655-663`      |
| BR-CHECK-01 |                       2 | `web/main.js:728-759`      |
| BR-SHIP-01  |                       2 | `web/main.js:786-787`      |
| BR-VOUCH-01 |                       3 | `web/main.js:800-817`      |

## Tình huống đề xuất thêm ngoài bộ 41

| ID     | Nội dung                                    | Lý do                                                             | Trạng thái |
| ------ | ------------------------------------------- | ----------------------------------------------------------------- | ---------- |
| GAP-01 | Điện thoại 11 chữ số                        | Bổ sung biên ngoài phía trên; chưa có ca riêng trong 41           | CHƯA CHẠY  |
| GAP-02 | Mật khẩu đúng 6 ký tự, xác nhận khớp        | Bổ sung biên tại ngưỡng, không phải test đã chạy                  | CHƯA CHẠY  |
| GAP-03 | Đăng nhập bằng username khác hoa/thường     | Có kiểm tra email case-insensitive; chưa thấy case username riêng | CHƯA CHẠY  |
| GAP-04 | Giá trị tạm tính ngay trên ngưỡng           | Hoàn thiện ba điểm 299999/300000/300001                           | CHƯA CHẠY  |
| GAP-05 | Đã đăng nhập và giỏ có sản phẩm             | Bổ sung nhánh cho phép; 41 hiện có tập trung nhánh chặn           | CHƯA CHẠY  |
| GAP-06 | Voucher viết thường kèm khoảng trắng        | Mã có .trim().toUpperCase()                                       | CHƯA CHẠY  |
| GAP-07 | Giỏ đạt ngưỡng miễn phí ship, nhập FREESHIP | Chỉ mô tả hành vi nguồn, KHÔNG coi đây là quy tắc mong muốn       | CHƯA CHẠY  |
| GAP-08 | Kiểm tra lưu mật khẩu người dùng            | Nằm ngoài phạm vi kiểm thử chức năng 41 case                      | CHƯA CHẠY  |

## Các vấn đề kỹ thuật/nghiệp vụ cần phân biệt

**Voucher FREESHIP:** `renderCheckoutPage()` miễn ship khi subtotal từ 300.000đ, nhưng `applyVoucher()` vẫn áp dụng giảm 30.000đ cố định. Đây là **hành vi thực tế của mã nguồn**, cần xác nhận từ bên định nghĩa nghiệp vụ trước khi kết luận là lỗi; giữ nguyên chức năng gốc của Y1.

**Bảo mật:** đăng ký đưa trường `password` vào `YukiUsers` trong localStorage; đây là giới hạn của website tĩnh demo, không có backend lưu mật khẩu.

**RAG:** quy trình sử dụng file-based retrieval + prompt augmentation cục bộ, không dùng vector DB, embeddings hay semantic search.

**HTML:** log retrieval kiểm tra 5 file HTML tồn tại; locator chi tiết của giao diện được quản lý tập trung tại các lớp Page Object (`RegisterPage`, `LoginPage`, `ProductsPage`, `CartPage`).

## PHIẾU TỰ RÀ SOÁT CỦA SINH VIÊN (ĐÃ HOÀN THÀNH)

| Nội dung cần đối chiếu                           | Quyết định thực tế của người học                                                                                                                                                                                         | Ngày / minh chứng                                                                       |
| ------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------- |
| Regex điện thoại 10 số đầu 0 (`web/main.js:861`) | Xác nhận regex trong `handleRegisterPage()` là `^0[0-9]{9}$` (đúng 10 số, bắt đầu bằng `0`). Giữ các ca kiểm thử hợp lệ và biên dưới 9 số trong bộ 41 test case.                                                         | 06/12/2026 — Đối chiếu `docs/02_Business_Rules.md` (BR-REG-03) & `BusinessRuleUnitTest` |
| Biên mật khẩu 5/6 ký tự                          | Xác nhận `handleRegisterPage()` yêu cầu độ dài mật khẩu tối thiểu 6 ký tự và trùng khớp ô xác nhận. Giữ ca kiểm thử biên 5 ký tự (bị chặn) và sai xác nhận.                                                              | 06/12/2026 — Đối chiếu `docs/02_Business_Rules.md` (BR-REG-04) & `RegistrationUiTest`   |
| Hủy xác nhận xóa giỏ                             | Xác nhận `removeFromCart()` gọi `confirm()`. Khi người dùng chọn Hủy (`dismiss`), dòng sản phẩm vẫn được giữ nguyên trong `YukiCart`.                                                                                    | 06/12/2026 — Đối chiếu `docs/02_Business_Rules.md` (BR-CART-04) & `CartCrudUiTest`      |
| Đăng nhập + giỏ có hàng → checkout               | Xác nhận `proceedToCheckout()` chặn khi chưa đăng nhập hoặc giỏ rỗng; khi thỏa cả hai điều kiện thì cho phép vào `checkout.html` và tính ship theo ngưỡng 300.000đ.                                                      | 06/12/2026 — Đối chiếu `docs/02_Business_Rules.md` (BR-CHECK-01, BR-SHIP-01)            |
| Có triển khai test GAP-01..08 hay không          | **Không triển khai thêm trong giai đoạn nộp bài này.** Giữ nguyên bộ 41/41 test case đã chạy ổn định (PASS 100%) để đảm bảo an toàn tiến độ; lưu `GAP-01..08` làm đề xuất mở rộng cho phiên bản sau.                     | 06/12/2026 — Quyết định chốt phạm vi nộp bài của Nguyễn Hoàng Long                      |
| FREESHIP có nên trừ khi ship đã 0?               | **Chưa có đặc tả nghiệp vụ xác nhận.** Trong mã nguồn gốc (`applyVoucher()`), mã `FREESHIP` giảm cố định 30.000đ độc lập với điều kiện miễn phí vận chuyển. Giữ nguyên hành vi mã nguồn Y1, không tự ý sửa code website. | 06/12/2026 — Đối chiếu `docs/02_Business_Rules.md` (BR-VOUCH-01) & `docs/07_Bug_Log.md` |
