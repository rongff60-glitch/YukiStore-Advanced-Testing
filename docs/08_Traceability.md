# MA TRẬN TRUY VẾT Y1–Y4

| Yêu cầu | Bằng chứng trong gói | Trạng thái |
|---|---|---|
| Y1. Dùng dự án cũ, chạy các chức năng | `web/` chứa 10 tệp từ upload; đổi 2 tên chuẩn; `scripts/start-site.cmd`, `README.md` | Source và lệnh mở website đã chuẩn bị; browser tương tác chưa được thực thi trong môi trường này |
| Y2. Test Case + kỹ thuật + Gen AI/RAG | `docs/01_Test_Plan.md`, `02_Business_Rules.md`, `03_Test_Cases.xlsx`, `04_RAG_Retrieval_Context.md`, `AI/` | Có 41 test case, bảng BR, prompt, v1/v2 |
| Y3. Cấu hình JUnit và scripts | `pom.xml`, `BusinessRuleUnitTest.java`, `tests/js/business-case-runner.cjs` | 30 case Node PASS; Maven/JUnit chưa chạy |
| Y4. Selenium đăng ký, đăng nhập, CRUD | `RegistrationUiTest.java`, `LoginUiTest.java`, `CartCrudUiTest.java`, `pages/*.java` | 11 case đã lập trình; cần chạy Selenium trên Chrome |

**Không nằm trong gói giai đoạn 1:** Y5 workflow GitHub Actions, Y6 báo cáo AI đầy đủ cho mọi giai đoạn.
