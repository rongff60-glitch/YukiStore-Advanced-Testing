# DỰ THẢO GEN AI – V1 (chưa hiệu chỉnh)

**Mục tiêu:** tự động kiểm thử chức năng tài khoản và giỏ hàng cho Yuki Store.  
**Phạm vi:** đăng ký, đăng nhập, giỏ hàng, voucher.  
**Đề xuất:** JUnit test luồng nghiệp vụ; Selenium tự động các luồng UI; test Chrome.  
**Tập test ban đầu:** 12 test case (xem `03_AI_Generated_TestCases_V1.csv`).  
**Thiếu sót được nhận diện khi đối chiếu source:** chưa nêu boundary shipping 299999/300000; thiếu test case username/email trùng hoa thường; thiếu hủy xác nhận xóa; chưa mô tả đúng việc source là JS thuần; chưa có quy tắc cô lập localStorage và trạng thái report.

> Đây là **bản gợi ý AI v1**, không phải kết quả nộp cuối. Xem bản được bổ sung đối chiếu source tại `docs/01_Test_Plan.md` và bộ 41 test case trong `docs/03_Test_Cases.csv`.
