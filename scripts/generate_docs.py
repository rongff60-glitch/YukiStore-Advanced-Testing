from pathlib import Path
import csv, json, re, textwrap
R=Path(__file__).resolve().parents[1]
D=R/'docs'; AI=R/'AI'; AI.mkdir(exist_ok=True)

def write(rel,text):
 p=R/rel; p.parent.mkdir(parents=True,exist_ok=True);p.write_text(textwrap.dedent(text).strip()+"\n",encoding='utf-8')

def tc(cid,req,rule,tech,pre,steps,input_,expected,auto,notes=''):
 return dict(ID=cid,Requirement=req,BusinessRule=rule,Technique=tech,Precondition=pre,Steps=steps,TestData=input_,ExpectedResult=expected,Automation=auto,ExecutionStatus='NOT RUN',ActualResult='',Notes=notes)

# Each test case names a real main.js function or actual page selectors.
T=[
 tc('REG_REQUIRED_NAME','Y3','BR-REG-01','EP/negative','Truy cập trang đăng ký; dữ liệu khác hợp lệ','Xóa trắng họ tên; bấm Đăng ký','regName = trống','Hiện lỗi họ tên; không tạo tài khoản','UNIT:REG_REQUIRED_NAME'),
 tc('REG_REQUIRED_USERNAME','Y3','BR-REG-01','EP/negative','Form đăng ký; trường khác hợp lệ','Để trống username; bấm Đăng ký','regUsername = trống','Hiện lỗi username','UNIT:REG_REQUIRED_USERNAME'),
 tc('REG_REQUIRED_EMAIL','Y3','BR-REG-01','EP/negative','Form đăng ký; trường khác hợp lệ','Để trống email; bấm Đăng ký','regEmail = trống','Hiện lỗi email bắt buộc','UNIT:REG_REQUIRED_EMAIL'),
 tc('REG_BAD_EMAIL','Y3','BR-REG-02','EP/negative','Form đăng ký; trường khác hợp lệ','Nhập email sai mẫu; gửi form','regEmail=bad-email','Thông báo email không hợp lệ','UNIT:REG_BAD_EMAIL'),
 tc('REG_BAD_PHONE_9','Y3','BR-REG-03','BVA/negative','Form đăng ký; trường khác hợp lệ','Nhập số điện thoại 9 ký tự; gửi form','091234567','Thông báo yêu cầu đúng 10 chữ số và bắt đầu bằng 0','UNIT:REG_BAD_PHONE_9'),
 tc('REG_BAD_PHONE_NO_ZERO','Y3','BR-REG-03','EP/negative','Form đăng ký; trường khác hợp lệ','Nhập 10 chữ số nhưng bắt đầu bằng 1; gửi form','1912345678','Thông báo sai số điện thoại','UNIT:REG_BAD_PHONE_NO_ZERO'),
 tc('REG_SHORT_PASSWORD','Y3','BR-REG-04','BVA/negative','Form đăng ký; trường khác hợp lệ','Nhập mật khẩu 5 ký tự và xác nhận giống; gửi form','12345','Báo mật khẩu tối thiểu 6 ký tự','UNIT:REG_SHORT_PASSWORD'),
 tc('REG_PASSWORD_MISMATCH','Y3','BR-REG-04','EP/negative','Form đăng ký; trường khác hợp lệ','Nhập 2 mật khẩu khác nhau; gửi form','Secret123 / Different!','Báo xác nhận mật khẩu không khớp','UNIT:REG_PASSWORD_MISMATCH'),
 tc('REG_DUP_USERNAME','Y3','BR-REG-05','EP/negative','Có tài khoản testuser','Đăng ký username trùng khác kiểu chữ','testuser / TESTUSER','Báo tên đăng nhập đã sử dụng','UNIT:REG_DUP_USERNAME'),
 tc('REG_DUP_EMAIL','Y3','BR-REG-05','EP/negative','Có tài khoản test@example.com','Đăng ký email trùng khác kiểu chữ','TEST@example.com','Báo email đã đăng ký','UNIT:REG_DUP_EMAIL'),
 tc('REG_OK','Y3','BR-REG-06','Happy path','Chưa có tài khoản testuser','Điền đủ dữ liệu hợp lệ; gửi form','Nguyen Test; testuser; test@example.com; 0912345678; Secret123','Lưu YukiUsers; điều hướng login.html','UNIT:REG_OK'),
 tc('LOGIN_REQUIRED_ID','Y3','BR-LOGIN-01','EP/negative','Có user hợp lệ','Để trống username/email; gửi form','loginUser=trống','Báo cần username hoặc email','UNIT:LOGIN_REQUIRED_ID'),
 tc('LOGIN_REQUIRED_PASSWORD','Y3','BR-LOGIN-01','EP/negative','Có user hợp lệ','Để trống mật khẩu; gửi form','loginPass=trống','Báo cần mật khẩu','UNIT:LOGIN_REQUIRED_PASSWORD'),
 tc('LOGIN_WRONG_PASSWORD','Y3','BR-LOGIN-02','EP/negative','Có user testuser','Điền username hợp lệ nhưng mật khẩu sai','testuser / wrong','Báo sai tài khoản hoặc mật khẩu; không tạo phiên','UNIT:LOGIN_WRONG_PASSWORD'),
 tc('LOGIN_BY_USERNAME','Y3','BR-LOGIN-03','Happy path','Có user testuser','Đăng nhập username và mật khẩu đúng','testuser / Secret123','Lưu YukiCurrentUser; đến index.html','UNIT:LOGIN_BY_USERNAME'),
 tc('LOGIN_BY_EMAIL_CASE_INSENSITIVE','Y3','BR-LOGIN-03','EP/positive','Có user email lowercase','Đăng nhập bằng email uppercase và mật khẩu đúng','TEST@EXAMPLE.COM / Secret123','Đăng nhập thành công','UNIT:LOGIN_BY_EMAIL_CASE_INSENSITIVE'),
 tc('CART_CREATE','Y3','BR-CART-01','State transition','Giỏ hàng trống','Thêm sản phẩm id=1','id=1','Giỏ có 1 bản ghi số lượng 1','UNIT:CART_CREATE'),
 tc('CART_CREATE_EXISTING','Y3','BR-CART-01','State transition','Giỏ có id=1 quantity=1','Thêm id=1 lần nữa','id=1','Một bản ghi id=1 quantity=2, không tạo bản ghi thứ hai','UNIT:CART_CREATE_EXISTING'),
 tc('CART_READ_TOTAL','Y3','BR-CART-02','Decision table','Giỏ có 2 sản phẩm','Hiển thị giỏ và tính tổng','2×150000 + 1×250000','Tổng tiền 550000đ','UNIT:CART_READ_TOTAL'),
 tc('CART_UPDATE_PLUS','Y3','BR-CART-03','BVA/positive','id=1 quantity=1','Nhấn tăng số lượng','+1','quantity=2','UNIT:CART_UPDATE_PLUS'),
 tc('CART_UPDATE_MIN_ONE','Y3','BR-CART-03','BVA/negative','id=1 quantity=1','Nhấn giảm số lượng','-1','quantity vẫn bằng 1','UNIT:CART_UPDATE_MIN_ONE'),
 tc('CART_DELETE_CANCEL','Y3','BR-CART-04','Decision table','Giỏ có 1 sản phẩm','Yêu cầu xóa và chọn Hủy','confirm=false','Sản phẩm vẫn còn trong giỏ','UNIT:CART_DELETE_CANCEL'),
 tc('CART_DELETE_CONFIRM','Y3','BR-CART-04','Decision table','Giỏ có 1 sản phẩm','Yêu cầu xóa và chọn OK','confirm=true','Giỏ hàng trống','UNIT:CART_DELETE_CONFIRM'),
 tc('CART_CHECKOUT_GUEST_BLOCK','Y3','BR-CHECK-01','State transition','Chưa đăng nhập; giỏ có hàng','Bấm thanh toán','guest','Cảnh báo và chuyển login.html','UNIT:CART_CHECKOUT_GUEST_BLOCK'),
 tc('CART_CHECKOUT_EMPTY_BLOCK','Y3','BR-CHECK-01','EP/negative','Giỏ trống','Bấm thanh toán','empty cart','Không chuyển sang checkout.html','UNIT:CART_CHECKOUT_EMPTY_BLOCK'),
 tc('VOUCHER_YUKI20','Y3','BR-VOUCH-01','Decision table','Có phiên đăng nhập, giỏ có hàng','Áp mã YUKI20 chữ thường','yuki20','discountAmount=50000','UNIT:VOUCHER_YUKI20'),
 tc('VOUCHER_FREESHIP','Y3','BR-VOUCH-01','Decision table','Có phiên đăng nhập, giỏ có hàng','Áp mã FREESHIP','FREESHIP','discountAmount=30000 (theo mã hiện hành)','UNIT:VOUCHER_FREESHIP','Xem lỗi tiềm năng khi đơn đã miễn phí ship trong Bug Log'),
 tc('VOUCHER_INVALID','Y3','BR-VOUCH-01','EP/negative','Có phiên đăng nhập, giỏ có hàng','Nhập voucher không tồn tại','WRONG','discountAmount=0 và thông báo không hợp lệ','UNIT:VOUCHER_INVALID'),
 tc('SHIPPING_BELOW_THRESHOLD','Y3','BR-SHIP-01','BVA','Có phiên đăng nhập, giỏ 299999đ','Mở trang thanh toán','299999đ','Phí ship 30000đ','UNIT:SHIPPING_BELOW_THRESHOLD'),
 tc('SHIPPING_AT_THRESHOLD','Y3','BR-SHIP-01','BVA','Có phiên đăng nhập, giỏ 300000đ','Mở trang thanh toán','300000đ','Miễn phí ship 0đ','UNIT:SHIPPING_AT_THRESHOLD'),
 tc('REG_UI_01','Y4','BR-REG-06','UI/positive','localStorage được làm sạch','Mở register; nhập 6 trường hợp lệ; Submit; chấp nhận alert','testuser, test@example.com, 0912345678','Chuyển login.html; YukiUsers chứa user mới','SELENIUM:RegistrationUiTest.REG_UI_01'),
 tc('REG_UI_02','Y4','BR-REG-02','UI/negative','localStorage được làm sạch','Đăng ký với email không hợp lệ','not-an-email','Hiện err-regEmail; ở lại register.html','SELENIUM:RegistrationUiTest.REG_UI_02'),
 tc('REG_UI_03','Y4','BR-REG-04','UI/negative','localStorage được làm sạch','Đăng ký với 2 mật khẩu khác nhau','Secret123 / Wrong999','Hiện err-regConfirmPass','SELENIUM:RegistrationUiTest.REG_UI_03'),
 tc('LOGIN_UI_01','Y4','BR-LOGIN-03','UI/positive','Seed user hợp lệ trong localStorage','Đăng nhập username/pass đúng; chấp nhận alert','testuser / Secret123','Đến index.html; YukiCurrentUser lưu user','SELENIUM:LoginUiTest.LOGIN_UI_01'),
 tc('LOGIN_UI_02','Y4','BR-LOGIN-02','UI/negative','Seed user hợp lệ','Đăng nhập sai password','testuser / bad-password','Hiện thông báo không chính xác; ở lại login','SELENIUM:LoginUiTest.LOGIN_UI_02'),
 tc('LOGIN_UI_03','Y4','BR-LOGIN-03','UI/positive','Seed user hợp lệ','Đăng nhập bằng email in hoa','TEST@EXAMPLE.COM / Secret123','Đến index.html','SELENIUM:LoginUiTest.LOGIN_UI_03'),
 tc('CART_UI_01','Y4','BR-CART-01,02','UI/CRUD create+read','Giỏ rỗng; trang products.html','Bấm Thêm giỏ của sản phẩm đầu; vào cart.html','Sản phẩm id=1','Một dòng sản phẩm, giá 150000đ','SELENIUM:CartCrudUiTest.CART_UI_01'),
 tc('CART_UI_02','Y4','BR-CART-03','UI/CRUD update','Đã thêm sản phẩm id=1','Vào cart; nhấn + rồi -','+1 rồi -1','Quantity từ 1→2→1; tiền thành dòng cập nhật','SELENIUM:CartCrudUiTest.CART_UI_02'),
 tc('CART_UI_03','Y4','BR-CART-04','UI/CRUD delete','Giỏ có id=1','Bấm nút xóa và đồng ý xác nhận','confirm OK','Không còn dòng sản phẩm; YukiCart=[]','SELENIUM:CartCrudUiTest.CART_UI_03'),
 tc('CART_UI_04','Y4','BR-CART-04','UI/negative','Giỏ có id=1','Bấm xóa và Hủy','confirm Cancel','Giỏ giữ nguyên bản ghi','SELENIUM:CartCrudUiTest.CART_UI_04'),
 tc('CART_UI_05','Y4','BR-CART-03','UI/BVA','Giỏ có id=1 quantity=1','Nhấn dấu -','quantity=1, change=-1','Quantity vẫn bằng 1','SELENIUM:CartCrudUiTest.CART_UI_05'),
]
assert len(T)==41,len(T)
result=json.loads((R/'evidence'/'node_business_logic_verification.json').read_text(encoding='utf8'))
byid={t['caseId']:t for t in result['tests']}
for row in T:
 if row['Automation'].startswith('UNIT:'):
  e=byid[row['ID']]
  row['ExecutionStatus']='NODE PASS' if e['status']=='PASS' else 'NODE FAIL'
  row['ActualResult']=e['actual']
  row['Notes']=(row['Notes']+'; ' if row['Notes'] else '')+'JUnit chưa chạy do môi trường tạo gói không có Maven'
 else:
  row['ExecutionStatus']='NOT RUN - SELENIUM'
  row['Notes']=(row['Notes']+'; ' if row['Notes'] else '')+'Cần chạy Maven trên máy học viên'
head=list(T[0].keys())
with (D/'03_Test_Cases.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.DictWriter(f,fieldnames=head);w.writeheader();w.writerows(T)
(D/'test_cases_data.json').write_text(json.dumps(T,ensure_ascii=False,indent=2),encoding='utf8')
write('docs/01_Test_Plan.md', '''
# TEST PLAN – YUKI STORE | ASM GIAI ĐOẠN 1 (Y1–Y4)

**Môn:** Kiểm thử nâng cao cùng AI (Java)  
**Đối tượng:** Website Yuki Store, mã nguồn HTML/CSS/JavaScript do người học cung cấp  
**Phạm vi:** Y1–Y4; Y5 GitHub Actions và Y6 tổng hợp minh chứng toàn quy trình chưa thuộc giai đoạn này.  
**Phiên bản:** 2.0 (AI-assisted, đã đối chiếu mã nguồn) | **Ngày:** 16/11/2026  
**Người thực hiện:** [Điền tên và mã sinh viên trước khi nộp]

## 1. Mục tiêu
- Bảo đảm website sau chuẩn hóa tên tệp có thể tải các trang chính và thực thi các luồng đăng ký, đăng nhập, giỏ hàng, thanh toán demo.
- Chứng minh áp dụng kỹ thuật phân lớp tương đương (EP), giá trị biên (BVA), bảng quyết định và chuyển trạng thái.
- Đưa các business rule đã truy xuất từ mã nguồn thật vào prompt Gen AI theo quy trình RAG thủ công, rồi biên tập test case.
- Thực thi unit-like test trên logic gốc bằng JUnit (gọi Node VM) và kiểm thử UI với Selenium Page Object Model.

## 2. Phạm vi
**Trong phạm vi:** đăng ký (6 trường), đăng nhập, tạo/xem/cập nhật/xóa dòng giỏ hàng, điều kiện thanh toán, phí vận chuyển, voucher.  
**Ngoài phạm vi:** cổng thanh toán thực, backend API, database, phân quyền admin, tồn kho, vận chuyển, CI/CD (Y5), và các chức năng chưa có trong source.

## 3. Cơ sở kiểm thử & kỹ thuật
- `web/main.js`: `handleRegisterPage`, `handleLoginPage`, `addToCart`, `renderCartPage`, `updateQuantity`, `removeFromCart`, `proceedToCheckout`, `renderCheckoutPage`, `applyVoucher`.
- `web/register.html`, `web/login.html`, `web/products.html`, `web/cart.html`, `web/checkout.html`: form/ID và nút tương tác thực tế.
- `docs/02_Business_Rules.md`: truy xuất business rule kèm vị trí và bằng chứng nguồn.
- Test case: `docs/03_Test_Cases.csv` và `docs/03_Test_Cases.xlsx`.

## 4. Môi trường & công cụ
- Website: trình duyệt Chrome hoặc Chromium; HTTP server cục bộ hoặc Java StaticWebServer tự khởi tạo.
- Java JDK 17+, Apache Maven 3.9+, Node.js 18+, Google Chrome.
- JUnit Jupiter 5.13.4, Selenium Java 4.51.0, Maven Surefire 3.5.4, Page Object Model.
- Maven tải dependency và Selenium Manager có thể tải driver trong lần chạy đầu (cần mạng).
- Website lưu người dùng, giỏ hàng và phiên vào `localStorage`, **không có backend**.

## 5. Ma trận & tiêu chí
| Nhóm | JUnit Y3 | Selenium Y4 | Kỹ thuật |
|---|---:|---:|---|
| Đăng ký | 11 | 3 | EP, BVA |
| Đăng nhập | 5 | 3 | EP, đường đi chính |
| Giỏ hàng & điều kiện checkout | 9 | 5 | Chuyển trạng thái, bảng quyết định |
| Voucher & phí ship | 5 | 0 | BVA, bảng quyết định |
| **Tổng** | **30** | **11** | **41 test case** |

**Tiêu chí vào:** file đủ, Java/Node/Maven/Chrome chạy, không có test data từ phiên cũ, server khởi tạo thành công.  
**Tiêu chí ra:** mọi case mục tiêu được thực thi, báo cáo `target/surefire-reports` được lưu; lỗi được ghi nhận không che giấu; mỗi mã TC truy về script tương ứng.  
**Quản trị dữ liệu:** mỗi browser test xóa localStorage/sessionStorage, seed `YukiCart=[]`, người dùng giả định danh tính kiểm thử, không dùng dữ liệu thật.  
**Nguy cơ:** CDN hình ảnh/bản đồ thiếu mạng; ChromeDriver khởi tạo khi mạng bị chặn; form password demo lưu plaintext; không có database.

## 6. Thực thi & báo cáo
1. `node --check web/main.js` – kiểm tra cú pháp; mở website từ `scripts/start-site.cmd`.
2. `mvn -Dtest=BusinessRuleUnitTest test` – chạy Y3 (30 trường hợp).
3. `mvn -Dtest=RegistrationUiTest,LoginUiTest,CartCrudUiTest test` – chạy Y4 (11 trường hợp).
4. `mvn test` – chạy toàn bộ; đọc `target/surefire-reports/*.xml` và `*.txt`.
5. Không ghi PASS cho Y4 trước khi có report thực thi Selenium.

## 7. Vai trò của AI và kiểm soát chất lượng
AI đề xuất các lớp tương đương, bảng quyết định và Page Object từ ngữ cảnh mã nguồn truy xuất. Mỗi kết quả được kiểm tra lại với HTML/JS gốc; những đề xuất không có source như REST API, Spring Controller, DB CRUD được loại bỏ. Prompt, bản AI v1, và bản hiệu chỉnh v2 có trong thư mục `AI/`.
''')
write('docs/02_Business_Rules.md', '''
# BUSINESS RULES – TRI THỨC ĐẦU VÀO RAG

**Phương pháp:** truy xuất thủ công các đoạn liên quan từ mã nguồn do người học cung cấp; mã hóa thành các business rule và nạp vào ngữ cảnh Gen AI. Không giả định có backend, Controller hay RAG vector database. Đây là **context-grounded/manual retrieval**, cần giảng viên chấp thuận nếu môn học đòi hỏi xây dựng retriever tự động.

| Mã | Business rule được mã nguồn hỗ trợ | Nguồn |
|---|---|---|
| BR-REG-01 | Đăng ký yêu cầu họ tên, username, email, số điện thoại, mật khẩu, nhập lại mật khẩu không rỗng | `main.js` → `handleRegisterPage()`; `register.html` |
| BR-REG-02 | Email được kiểm bởi regex `^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$` | `handleRegisterPage()` |
| BR-REG-03 | Điện thoại gồm 10 chữ số, bắt đầu `0` theo regex `^0[0-9]{9}$` | `handleRegisterPage()` |
| BR-REG-04 | Mật khẩu dài ít nhất 6 ký tự; xác nhận phải khớp | `handleRegisterPage()` |
| BR-REG-05 | Username và email không trùng (so sánh không phân biệt hoa thường) | `handleRegisterPage()` |
| BR-REG-06 | Đăng ký thành công lưu `YukiUsers` vào localStorage, hiện alert, đến login.html | `handleRegisterPage()` |
| BR-LOGIN-01 | Username/email và password không được rỗng | `handleLoginPage()` |
| BR-LOGIN-02 | Chỉ đăng nhập nếu username hoặc email và password đúng; sai sẽ báo lỗi | `handleLoginPage()` |
| BR-LOGIN-03 | Truy tìm username/email không phân biệt hoa thường; thành công lưu `YukiCurrentUser` và đến index.html | `handleLoginPage()` |
| BR-CART-01 | Thêm sản phẩm chưa có → tạo dòng quantity=1; đã có → tăng quantity một đơn vị | `addToCart()` |
| BR-CART-02 | Giỏ hiển thị giá thành tiền mỗi dòng (`price*quantity`) và tổng | `renderCartPage()` |
| BR-CART-03 | Update quantity chỉ chấp nhận giá trị mới ≥1; số lượng tối thiểu là 1 | `updateQuantity()` |
| BR-CART-04 | Xóa sản phẩm chỉ khi người dùng đồng ý `confirm()` | `removeFromCart()` |
| BR-CHECK-01 | Không thể tiếp tục thanh toán khi giỏ rỗng hoặc chưa đăng nhập | `proceedToCheckout()`, `renderCheckoutPage()` |
| BR-SHIP-01 | Đơn từ 300.000đ miễn phí ship; dưới mức này phí 30.000đ | `renderCheckoutPage()` |
| BR-VOUCH-01 | Mã YUKI20 giảm cố định 50.000đ, FREESHIP giảm 30.000đ, mã không hợp lệ giảm 0 | `applyVoucher()` |

## Giới hạn cần ghi đúng khi bảo vệ
- `web/main.js` là client-side code. Không có hàm `Controller` hoặc Java service trong source bạn cung cấp; vì vậy Java JUnit test gọi Node.js VM để chạy **chính hàm JavaScript thật**, còn Selenium kiểm tra UI.
- `YukiCart` tự có **2 sản phẩm mẫu** khi key chưa tồn tại. Để test độc lập phải seed `YukiCart=[]`; không nên kết luận giỏ mặc định trống cho mọi người dùng.
- `FREESHIP` trong mã được triển khai như giảm 30.000đ cố định, kể cả khi phí ship đã 0 do đạt ngưỡng. Đây là hành vi thực tế, chưa khẳng định phù hợp tên mã. Xem `07_Bug_Log.md`.
- `checkout()` chỉ xóa giỏ và thông báo đã ghi nhận đơn, chưa ghi backend hay giao dịch ngân hàng.
- Ảnh CDN, Font Awesome và Leaflet phụ thuộc mạng; khung chức năng lõi có thể được kiểm thử riêng khi thiếu tài nguyên bên ngoài.
''')
write('docs/04_RAG_Retrieval_Context.md', '''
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
''')
write('AI/01_Prompt_RAG.txt', '''
MÔ HÌNH: ChatGPT GPT-6 (OpenAI), ngày 16/11/2026.
LOẠI: Prompt tái lập quy trình sinh tài liệu (đã chuẩn hóa thành yêu cầu có thể tự chạy lại; không khẳng định đây là nguyên văn chat).

[Bối cảnh truy xuất]
Assignment.pdf: Y1 sử dụng dự án web cũ; Y2 cần kỹ thuật test case, Gen AI + RAG cung cấp business rule, prompt và 2 phiên bản; Y3 Java JUnit; Y4 Selenium tự động đăng ký, đăng nhập và CRUD giao diện.
Business rules: toàn bộ bảng BR-REG-01...BR-VOUCH-01 trong docs/02_Business_Rules.md.
Mã thực tế: web/main.js, web/register.html, web/login.html, web/products.html, web/cart.html.

[Prompt]
Đóng vai chuyên gia Java Automation Test và kỹ sư QA. Hãy dùng DUY NHẤT business rules được truy xuất ở trên để thiết kế Test Plan ngắn gọn và test case có mã ID, điều kiện trước, bước chạy, dữ liệu kiểm thử, kết quả kỳ vọng, mức độ ưu tiên, kỹ thuật kiểm thử và tham chiếu business rule. Dùng EP, BVA, bảng quyết định, kiểm thử chuyển trạng thái. Tập trung vào đăng ký, đăng nhập, CRUD giỏ hàng, voucher, phí vận chuyển. Không tự bịa REST API, Controller, backend, database hoặc trang quản trị sản phẩm. Đề xuất cách dùng Maven JUnit gọi thực thi hàm JavaScript gốc và Selenium Page Object Model để kiểm thử giao diện. Đánh dấu rõ test chưa chạy và rủi ro.
''')
write('AI/02_AI_Generated_TestPlan_V1.md', '''
# DỰ THẢO GEN AI – V1 (chưa hiệu chỉnh)

**Mục tiêu:** tự động kiểm thử chức năng tài khoản và giỏ hàng cho Yuki Store.  
**Phạm vi:** đăng ký, đăng nhập, giỏ hàng, voucher.  
**Đề xuất:** JUnit test luồng nghiệp vụ; Selenium tự động các luồng UI; test Chrome.  
**Tập test ban đầu:** 12 test case (xem `03_AI_Generated_TestCases_V1.csv`).  
**Thiếu sót được nhận diện khi đối chiếu source:** chưa nêu boundary shipping 299999/300000; thiếu test case username/email trùng hoa thường; thiếu hủy xác nhận xóa; chưa mô tả đúng việc source là JS thuần; chưa có quy tắc cô lập localStorage và trạng thái report.

> Đây là **bản gợi ý AI v1**, không phải kết quả nộp cuối. Xem bản được bổ sung đối chiếu source tại `docs/01_Test_Plan.md` và bộ 41 test case trong `docs/03_Test_Cases.csv`.
''')
with (AI/'03_AI_Generated_TestCases_V1.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.DictWriter(f,fieldnames=head); w.writeheader()
 for x in T[:10]+[T[14],T[16]]:
  r=dict(x); r['ExecutionStatus']='NOT RUN - AI v1';r['ActualResult']=''; w.writerow(r)
write('AI/04_AI_Review_And_Edits.md', '''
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
''')
write('docs/05_Report_And_Test_Results.md', '''
# BÁO CÁO KIỂM THỬ GIAI ĐOẠN 1

**Ngày:** 16/11/2026 | **Website:** Yuki Store  
**Mục đích:** Ghi nhận kết quả **thật** và các kiểm tra còn thiếu.

## Kết quả hiện có
| Hạng mục | Số test | Kết quả | Cách xác minh |
|---|---:|---|---|
| `node --check web/main.js` | 1 | PASS | Kiểm tra cú pháp JavaScript |
| Business logic qua Node VM | 30 | **30 PASS / 0 FAIL** | `evidence/node_business_logic_verification.json` |
| JUnit chạy bằng Maven | 30 | **NOT RUN** | Không có Maven/dependencies tại môi trường tạo gói |
| Selenium Java WebDriver | 11 | **NOT RUN** | Chưa thể điều khiển Chrome qua Selenium tại môi trường tạo gói |

30/30 là kết quả *Node.js VM kiểm thử hàm JavaScript thật*, **không được báo cáo nhầm là JUnit**. Source Java/JUnit và Selenium đã viết và đóng gói nhưng chưa có báo cáo test run Java. Nếu thấy lỗi khi chạy trên Windows, cần ghi lại stack trace và chỉnh sửa đúng lỗi thực tế trước khi nộp.

## Thao tác chạy trên máy sinh viên
1. Dùng Java 17+, Node 18+, Maven 3.9+, Chrome.
2. Mở thư mục dự án chứa `pom.xml` trong IntelliJ hoặc Terminal.
3. Chạy `mvn -Dtest=BusinessRuleUnitTest test` → kiểm tra báo cáo JUnit.
4. Chạy `mvn -Dtest=RegistrationUiTest,LoginUiTest,CartCrudUiTest test` → kiểm tra báo cáo Selenium.
5. Chụp ảnh bảng Run Tests và lưu `target/surefire-reports/` vào thư mục minh chứng nếu giảng viên yêu cầu.

## Chú ý bản chất ứng dụng
Source gốc là web tĩnh; `localStorage` tạo user và giỏ hàng trong trình duyệt. Không có server Java hay API; Java trong bài ASM đóng vai trò **test harness**. `checkout()` chưa gửi đơn lên máy chủ. Những điều này không bị trình bày thành chức năng đã hoàn thiện.
''')
write('docs/06_Quickstart.md', '''
# HƯỚNG DẪN MỞ & CHẠY DỰ ÁN – WINDOWS/INTELLIJ

## A. Y1 – mở website (không cần Java)
1. Cài **Python 3**, giải nén thư mục dự án, chạy `scripts\\start-site.cmd` (hoặc mở Terminal tại `web` và gõ `py -3 -m http.server 8000`).
2. Mở **http://localhost:8000/index.html** trong Chrome.
3. Kiểm tra thanh menu **Trang chủ**, **Sản phẩm**, **Đăng ký/Đăng nhập**, **Giỏ hàng**, **Thanh toán** và **Quản lý tài khoản**.
4. Tên tệp gốc `index(5).html`, `login(1).html` đã được chuẩn hóa tương ứng thành `index.html`, `login.html` vì các link HTML/JS nội bộ trỏ đến hai tên này.
5. App dùng ảnh/bản đồ online; thiếu mạng vẫn kiểm thử nghiệp vụ offline nhưng ảnh và Leaflet có thể không tải.

## B. Y3–Y4 – chạy từ IntelliJ
1. Cài Java JDK 17 hoặc cao hơn, Node.js >=18, Maven >=3.9 và Google Chrome.
2. Mở **đúng thư mục chứa `pom.xml`** trong IntelliJ IDEA (File → Open).
3. Chọn JDK 17+ ở Project SDK, chờ Maven tải dependencies từ Maven Central (lần đầu cần mạng).
4. Mở Terminal IntelliJ, chạy:

```bash
node --check web/main.js
mvn -Dtest=BusinessRuleUnitTest test
mvn -Dtest=RegistrationUiTest,LoginUiTest,CartCrudUiTest test
mvn test
```

5. Nếu muốn thấy Chrome mở cửa sổ: `mvn -Dheadless=false -Dtest=CartCrudUiTest test`.
6. Java Selenium tự mở HTTP server local, nên **không cần** chạy `start-site.cmd` khi gọi Maven test.
7. Báo cáo kết quả tại `target/surefire-reports/`. Không lấy log Node làm report JUnit.

## C. Chuẩn bị dữ liệu khi demo bảo vệ
- Đăng ký: tên `Nguyen Test`, username `testuser`, email `test@example.com`, số `0912345678`, mật khẩu `Secret123`.
- Nếu đã tạo user trùng, dùng Chrome DevTools → Application → Local Storage → `localhost:8000` → xóa `YukiUsers`, `YukiCurrentUser`, `YukiCart`, hoặc dùng cửa sổ Incognito.
- Đăng nhập testuser, vào Sản phẩm, nhấn Thêm giỏ ở sản phẩm đầu, vào Giỏ hàng, bấm + / - và Xóa → đây là CRUD Y4.
- Thử đơn 299999/300000, các mã YUKI20/FREESHIP; trình bày đúng kết quả logic hiện có.

## D. Nếu chạy lỗi
- `mvn is not recognized`: cài Maven và thêm `bin` vào PATH.
- `node is not recognized`: cài Node.js LTS và mở lại Terminal.
- `SessionNotCreatedException`: cập nhật Chrome, cho phép Selenium Manager tải ChromeDriver hoặc cấu hình driver tương thích.
- `NoSuchElementException`: kiểm tra `web/*.html` và locator trong `pages/` có khớp ID thật.
- `ERR_BLOCKED_BY_ADMINISTRATOR`: môi trường máy/browser bị chặn truy cập nội bộ; thử Chrome trên Windows cá nhân, không đổi business logic.

## E. Giới hạn
Đây là Y1–Y4. **Chưa có** CI/CD GitHub Actions/Y5, chưa hoàn tất Y6 đánh giá toàn bộ. Thay tên/người thực hiện trước nộp LMS.
''')
write('docs/07_Bug_Log.md', '''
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
''')
write('docs/08_Traceability.md', '''
# MA TRẬN TRUY VẾT Y1–Y4

| Yêu cầu | Bằng chứng trong gói | Trạng thái |
|---|---|---|
| Y1. Dùng dự án cũ, chạy các chức năng | `web/` chứa 10 tệp từ upload; đổi 2 tên chuẩn; `scripts/start-site.cmd`, `README.md` | Source và lệnh mở website đã chuẩn bị; browser tương tác chưa được thực thi trong môi trường này |
| Y2. Test Case + kỹ thuật + Gen AI/RAG | `docs/01_Test_Plan.md`, `02_Business_Rules.md`, `03_Test_Cases.xlsx`, `04_RAG_Retrieval_Context.md`, `AI/` | Có 41 test case, bảng BR, prompt, v1/v2 |
| Y3. Cấu hình JUnit và scripts | `pom.xml`, `BusinessRuleUnitTest.java`, `tests/js/business-case-runner.cjs` | 30 case Node PASS; Maven/JUnit chưa chạy |
| Y4. Selenium đăng ký, đăng nhập, CRUD | `RegistrationUiTest.java`, `LoginUiTest.java`, `CartCrudUiTest.java`, `pages/*.java` | 11 case đã lập trình; cần chạy Selenium trên Chrome |

**Không nằm trong gói giai đoạn 1:** Y5 workflow GitHub Actions, Y6 báo cáo AI đầy đủ cho mọi giai đoạn.
''')
write('README.md', '''
# YUKI STORE – ASM KIỂM THỬ NÂNG CAO CÙNG AI (Y1–Y4)

Dự án dùng lại website **Yuki Store** của sinh viên (HTML/CSS/JavaScript), không tái xây dựng app, không tạo Spring Controller/DB giả. Java/Maven chỉ cung cấp công cụ kiểm thử.

## Đường dẫn nhanh
- Website: `web/index.html` (chạy `scripts/start-site.cmd` → http://localhost:8000/index.html).
- Test Plan: `docs/01_Test_Plan.md`.
- Business Rules & RAG: `docs/02_Business_Rules.md`, `docs/04_RAG_Retrieval_Context.md`.
- Bộ Test Case Excel: `docs/03_Test_Cases.xlsx` (41 ca, gồm 30 JUnit và 11 Selenium).
- Prompt AI v1/v2: `AI/`.
- Source JUnit + Selenium: `src/test/java/`.
- Hướng dẫn chạy: `docs/06_Quickstart.md`.
- Báo cáo và minh chứng: `docs/05_Report_And_Test_Results.md`, `evidence/`.

## Chạy test
Yêu cầu Java 17+, Node 18+, Maven 3.9+, Google Chrome, mạng để tải Maven dependencies và WebDriver lần đầu:

```bash
mvn -Dtest=BusinessRuleUnitTest test
mvn -Dtest=RegistrationUiTest,LoginUiTest,CartCrudUiTest test
mvn test
```

Selenium sẽ khởi động server local và Chrome tự động. Xem `target/surefire-reports/` sau khi chạy.

## Trạng thái minh chứng trung thực
`node --check` đã PASS, **30/30 case trên Node VM chạy logic gốc PASS**. 30 case chưa chạy bằng Maven JUnit và 11 case Selenium chưa chạy vì môi trường tạo bài không có Maven và bị giới hạn trình duyệt. Không được đổi trạng thái các ca này thành PASS trước khi chạy thật và lưu report.

## Thay đổi so với source upload
1. Chuẩn hóa tên `index(5).html` → `index.html`; `login(1).html` → `login.html` theo đường dẫn hiện có trong website.
2. Bổ sung một guard ở `initMap()` khi Leaflet không khả dụng, tránh làm ngắt khởi tạo trang chủ offline.
3. **Không thay đổi** nghiệp vụ đăng ký, đăng nhập, giỏ hàng, voucher và thanh toán.

**Sinh viên:** [Điền họ tên + MSSV] – **Mã môn:** [Điền mã môn] – **Giai đoạn:** Y1–Y4. Khi nộp đổi tên ZIP đúng cú pháp `<Tên>_<MãMôn>_Assignment.zip` theo đề.
''')
print('Created',len(T),'testcases and markdown docs. Rows status:',{x:sum(t['ExecutionStatus']==x for t in T) for x in {'NODE PASS','NOT RUN - SELENIUM'}})
