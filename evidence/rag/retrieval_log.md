# Y2 – LOG TRUY XUẤT NGỮ CẢNH TỪ SOURCE (CHẠY THỰC TẾ)

- Generated at (UTC): 2026-11-27T23:11:38.317Z
- Topic: all
- Working directory: E:\SOF309\Projects\YukiStore_AdvancedTestingAI_Assignment_Y1-Y4\YukiStore_ASM_Y1_Y4
- Source: docs/02_Business_Rules.md | SHA-256: `de5fc1793c6faeab289ceaa603cd9ba2f7ffd0d96ff55d3720f0a8a0a14adb51`
- Source: web/main.js | SHA-256: `9c05d9d84e886db47804cd537d335af79c2f0b46a06e9d7d616449c99fcb8e0b`
- Method: Node.js file-based retrieval; no vector database, embeddings, or AI inference
- Scope: trích nguyên văn BR trong bảng và trích hàm có số dòng từ mã JS tại thời điểm chạy

# Retrieved business rules

| ID | Dòng nguồn | Quy tắc | Nguồn gốc BR |
|---|---|---|---|
| BR-REG-01 | docs/02_Business_Rules.md:7 | Đăng ký yêu cầu họ tên, username, email, số điện thoại, mật khẩu, nhập lại mật khẩu không rỗng | `main.js` → `handleRegisterPage()`; `register.html` |
| BR-REG-02 | docs/02_Business_Rules.md:8 | Email được kiểm bởi regex `^[^\s@]+@[^\s@]+\.[^\s@]+$` | `handleRegisterPage()` |
| BR-REG-03 | docs/02_Business_Rules.md:9 | Điện thoại gồm 10 chữ số, bắt đầu `0` theo regex `^0[0-9]{9}$` | `handleRegisterPage()` |
| BR-REG-04 | docs/02_Business_Rules.md:10 | Mật khẩu dài ít nhất 6 ký tự; xác nhận phải khớp | `handleRegisterPage()` |
| BR-REG-05 | docs/02_Business_Rules.md:11 | Username và email không trùng (so sánh không phân biệt hoa thường) | `handleRegisterPage()` |
| BR-REG-06 | docs/02_Business_Rules.md:12 | Đăng ký thành công lưu `YukiUsers` vào localStorage, hiện alert, đến login.html | `handleRegisterPage()` |
| BR-LOGIN-01 | docs/02_Business_Rules.md:13 | Username/email và password không được rỗng | `handleLoginPage()` |
| BR-LOGIN-02 | docs/02_Business_Rules.md:14 | Chỉ đăng nhập nếu username hoặc email và password đúng; sai sẽ báo lỗi | `handleLoginPage()` |
| BR-LOGIN-03 | docs/02_Business_Rules.md:15 | Truy tìm username/email không phân biệt hoa thường; thành công lưu `YukiCurrentUser` và đến index.html | `handleLoginPage()` |
| BR-CART-01 | docs/02_Business_Rules.md:16 | Thêm sản phẩm chưa có → tạo dòng quantity=1; đã có → tăng quantity một đơn vị | `addToCart()` |
| BR-CART-02 | docs/02_Business_Rules.md:17 | Giỏ hiển thị giá thành tiền mỗi dòng (`price*quantity`) và tổng | `renderCartPage()` |
| BR-CART-03 | docs/02_Business_Rules.md:18 | Update quantity chỉ chấp nhận giá trị mới ≥1; số lượng tối thiểu là 1 | `updateQuantity()` |
| BR-CART-04 | docs/02_Business_Rules.md:19 | Xóa sản phẩm chỉ khi người dùng đồng ý `confirm()` | `removeFromCart()` |
| BR-CHECK-01 | docs/02_Business_Rules.md:20 | Không thể tiếp tục thanh toán khi giỏ rỗng hoặc chưa đăng nhập | `proceedToCheckout()`, `renderCheckoutPage()` |
| BR-SHIP-01 | docs/02_Business_Rules.md:21 | Đơn từ 300.000đ miễn phí ship; dưới mức này phí 30.000đ | `renderCheckoutPage()` |
| BR-VOUCH-01 | docs/02_Business_Rules.md:22 | Mã YUKI20 giảm cố định 50.000đ, FREESHIP giảm 30.000đ, mã không hợp lệ giảm 0 | `applyVoucher()` |

# Retrieved JavaScript functions

## handleRegisterPage — web/main.js:848-932
```javascript
 848 | function handleRegisterPage(event) {
 849 |   event.preventDefault();
 850 |   clearErrors();
 851 | 
 852 |   let fullname = document.getElementById("regName").value.trim();
 853 |   let username = document.getElementById("regUsername").value.trim();
 854 |   let email = document.getElementById("regEmail").value.trim();
 855 |   let phone = document.getElementById("regPhone").value.trim();
 856 |   let password = document.getElementById("regPass").value;
 857 |   let confirmPassword = document.getElementById("regConfirmPass").value;
 858 | 
 859 |   let isValid = true;
 860 |   const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
 861 |   const phoneRegex = /^0[0-9]{9}$/;
 862 | 
 863 |   if (!fullname) {
 864 |     document.getElementById("err-regName").innerText = "Họ và tên không được để trống!";
 865 |     document.getElementById("regName").classList.add("is-invalid");
 866 |     isValid = false;
 867 |   }
 868 |   if (!username) {
 869 |     document.getElementById("err-regUsername").innerText = "Tên đăng nhập không được để trống!";
 870 |     document.getElementById("regUsername").classList.add("is-invalid");
 871 |     isValid = false;
 872 |   }
 873 |   if (!email) {
 874 |     document.getElementById("err-regEmail").innerText = "Địa chỉ email không được để trống!";
 875 |     document.getElementById("regEmail").classList.add("is-invalid");
 876 |     isValid = false;
 877 |   } else if (!emailRegex.test(email)) {
 878 |     document.getElementById("err-regEmail").innerText = "Định dạng email không hợp lệ!";
 879 |     document.getElementById("regEmail").classList.add("is-invalid");
 880 |     isValid = false;
 881 |   }
 882 |   if (!phone) {
 883 |     document.getElementById("err-regPhone").innerText = "Số điện thoại không được để trống!";
 884 |     document.getElementById("regPhone").classList.add("is-invalid");
 885 |     isValid = false;
 886 |   } else if (!phoneRegex.test(phone)) {
 887 |     document.getElementById("err-regPhone").innerText =
 888 |       "Số điện thoại phải gồm đúng 10 chữ số và bắt đầu bằng số 0 (Ví dụ: 0912345678)!";
 889 |     document.getElementById("regPhone").classList.add("is-invalid");
 890 |     isValid = false;
 891 |   }
 892 |   if (!password) {
 893 |     document.getElementById("err-regPass").innerText = "Mật khẩu không được để trống!";
 894 |     document.getElementById("regPass").classList.add("is-invalid");
 895 |     isValid = false;
 896 |   } else if (password.length < 6) {
 897 |     document.getElementById("err-regPass").innerText = "Mật khẩu phải có tối thiểu 6 ký tự!";
 898 |     document.getElementById("regPass").classList.add("is-invalid");
 899 |     isValid = false;
 900 |   }
 901 |   if (!confirmPassword) {
 902 |     document.getElementById("err-regConfirmPass").innerText = "Vui lòng nhập lại mật khẩu!";
 903 |     document.getElementById("regConfirmPass").classList.add("is-invalid");
 904 |     isValid = false;
 905 |   } else if (password !== confirmPassword) {
 906 |     document.getElementById("err-regConfirmPass").innerText = "Mật khẩu xác nhận không trùng khớp!";
 907 |     document.getElementById("regConfirmPass").classList.add("is-invalid");
 908 |     isValid = false;
 909 |   }
 910 | 
 911 |   if (isValid) {
 912 |     let emailExists = users.some((u) => u.email.toLowerCase() === email.toLowerCase());
 913 |     let usernameExists = users.some((u) => u.username.toLowerCase() === username.toLowerCase());
 914 | 
 915 |     if (usernameExists) {
 916 |       document.getElementById("err-regUsername").innerText = "Tên đăng nhập này đã được sử dụng!";
 917 |       document.getElementById("regUsername").classList.add("is-invalid");
 918 |       return;
 919 |     }
 920 |     if (emailExists) {
 921 |       document.getElementById("err-regEmail").innerText = "Email này đã được đăng ký trước đó!";
 922 |       document.getElementById("regEmail").classList.add("is-invalid");
 923 |       return;
 924 |     }
 925 | 
 926 |     users.push({ fullname, username, email, phone, password });
 927 |     localStorage.setItem("YukiUsers", JSON.stringify(users));
 928 | 
 929 |     alert("🎉 Đăng ký tài khoản thành công! Bạn sẽ được chuyển sang trang Đăng nhập.");
 930 |     window.location.href = "login.html";
 931 |   }
 932 | }
```

## handleLoginPage — web/main.js:934-977
```javascript
 934 | function handleLoginPage(event) {
 935 |   event.preventDefault();
 936 |   clearErrors();
 937 | 
 938 |   let loginInput = document.getElementById("loginUser").value.trim();
 939 |   let passwordInput = document.getElementById("loginPass").value;
 940 |   let genError = document.getElementById("general-login-error");
 941 |   if (genError) genError.style.display = "none";
 942 | 
 943 |   let isValid = true;
 944 | 
 945 |   if (!loginInput) {
 946 |     document.getElementById("err-loginUser").innerText = "Vui lòng nhập tên đăng nhập hoặc email!";
 947 |     document.getElementById("loginUser").classList.add("is-invalid");
 948 |     isValid = false;
 949 |   }
 950 |   if (!passwordInput) {
 951 |     document.getElementById("err-loginPass").innerText = "Vui lòng nhập mật khẩu!";
 952 |     document.getElementById("loginPass").classList.add("is-invalid");
 953 |     isValid = false;
 954 |   }
 955 | 
 956 |   if (isValid) {
 957 |     let user = users.find(
 958 |       (u) =>
 959 |         (u.username.toLowerCase() === loginInput.toLowerCase() ||
 960 |           u.email.toLowerCase() === loginInput.toLowerCase()) &&
 961 |         u.password === passwordInput,
 962 |     );
 963 | 
 964 |     if (user) {
 965 |       localStorage.setItem("YukiCurrentUser", JSON.stringify(user));
 966 |       alert(`🎉 Đăng nhập thành công! Chào mừng ${user.fullname}.`);
 967 |       window.location.href = "index.html";
 968 |     } else {
 969 |       if (genError) {
 970 |         genError.innerText = "❌ Tên đăng nhập hoặc mật khẩu không chính xác!";
 971 |         genError.style.display = "block";
 972 |       } else {
 973 |         alert("Tên đăng nhập hoặc mật khẩu không chính xác!");
 974 |       }
 975 |     }
 976 |   }
 977 | }
```

## addToCart — web/main.js:627-639
```javascript
 627 | function addToCart(id) {
 628 |   let product = products.find((p) => p.id === id);
 629 |   let existItem = cart.find((item) => item.id === id);
 630 | 
 631 |   if (existItem) {
 632 |     existItem.quantity += 1;
 633 |   } else {
 634 |     cart.push({ ...product, quantity: 1 });
 635 |   }
 636 | 
 637 |   saveCart();
 638 |   showToast(`Đã thêm <b>${product.name}</b> vào giỏ!`);
 639 | }
```

## updateQuantity — web/main.js:641-653
```javascript
 641 | function updateQuantity(id, change) {
 642 |   let item = cart.find((p) => p.id === id);
 643 |   if (item) {
 644 |     let newQty = item.quantity + change;
 645 |     if (newQty >= 1) {
 646 |       item.quantity = newQty;
 647 |       saveCart();
 648 |       if (document.getElementById("cart-items")) renderCartPage();
 649 |     } else {
 650 |       showToast("⚠️ Số lượng tối thiểu là 1! (Bấm nút thùng rác nếu muốn xóa)");
 651 |     }
 652 |   }
 653 | }
```

## removeFromCart — web/main.js:655-663
```javascript
 655 | function removeFromCart(id) {
 656 |   let item = cart.find((p) => p.id === id);
 657 |   if (item && confirm(`Bạn có chắc chắn muốn xóa "${item.name}" khỏi giỏ hàng?`)) {
 658 |     cart = cart.filter((p) => p.id !== id);
 659 |     saveCart();
 660 |     if (document.getElementById("cart-items")) renderCartPage();
 661 |     showToast("Đã xóa sản phẩm khỏi giỏ hàng.");
 662 |   }
 663 | }
```

## renderCartPage — web/main.js:665-727
```javascript
 665 | function renderCartPage() {
 666 |   let cartBox = document.getElementById("cart-items");
 667 |   let actionsBox = document.getElementById("cart-actions");
 668 |   if (!cartBox) return;
 669 | 
 670 |   if (cart.length === 0) {
 671 |     cartBox.innerHTML = `
 672 |       <div style="text-align:center; padding: 70px 0; background:var(--card-bg); border-radius:8px; box-shadow:var(--box-shadow);">
 673 |         <i class="fas fa-box-open" style="font-size:65px; color:#cbd5e1; margin-bottom:20px;"></i>
 674 |         <p style="font-size:16px; color:#64748b;">Giỏ hàng của bạn đang trống.</p>
 675 |         <a href="products.html" class="btn btn-primary" style="margin-top: 20px;">MUA SẮM NGAY</a>
 676 |       </div>`;
 677 |     if (actionsBox) actionsBox.style.display = "none";
 678 |     return;
 679 |   }
 680 | 
 681 |   if (actionsBox) actionsBox.style.display = "flex";
 682 |   let html = `<table>
 683 |     <tr>
 684 |       <th style="text-align:left;">Sản phẩm</th>
 685 |       <th>Đơn giá</th>
 686 |       <th>Số lượng</th>
 687 |       <th>Thành tiền</th>
 688 |       <th>Thao tác</th>
 689 |     </tr>`;
 690 | 
 691 |   let total = 0;
 692 |   cart.forEach((item) => {
 693 |     let tt = item.price * item.quantity;
 694 |     total += tt;
 695 |     html += `
 696 |       <tr>
 697 |         <td style="text-align:left; display:flex; align-items:center; gap:15px;">
 698 |           <img src="${item.img}" width="70" style="border-radius:4px; border:1px solid #edf2f7;">
 699 |           <span style="font-weight:600;">${item.name}</span>
 700 |         </td>
 701 |         <td style="font-weight:600;">${formatMoney(item.price)}</td>
 702 |         <td>
 703 |           <div style="display:inline-flex; border:1px solid #cbd5e1; border-radius:4px; overflow:hidden;">
 704 |             <button style="border:none; padding:6px 12px; cursor:pointer;" onclick="updateQuantity(${item.id}, -1)">-</button>
 705 |             <span style="padding:6px 14px; font-weight:bold;">${item.quantity}</span>
 706 |             <button style="border:none; padding:6px 12px; cursor:pointer;" onclick="updateQuantity(${item.id}, 1)">+</button>
 707 |           </div>
 708 |         </td>
 709 |         <td style="font-weight:800; color:var(--primary-color);">${formatMoney(tt)}</td>
 710 |         <td>
 711 |           <button class="btn" style="background:transparent; color:#ef4444; font-size:18px; padding:6px;" onclick="removeFromCart(${item.id})" title="Xóa sản phẩm">
 712 |             <i class="fas fa-trash-alt"></i>
 713 |           </button>
 714 |         </td>
 715 |       </tr>
 716 |     `;
 717 |   });
 718 | 
 719 |   html += `</table>
 720 |     <div style="font-size: 22px; font-weight: 800; color: var(--primary-color); text-align: right; margin-top: 25px;">
 721 |       Tổng tiền giỏ hàng: ${formatMoney(total)}
 722 |     </div>`;
 723 | 
 724 |   cartBox.innerHTML = html;
 725 | }
 726 | 
 727 | // Chặn thanh toán nếu chưa đăng nhập từ trang Giỏ hàng
```

## proceedToCheckout — web/main.js:728-744
```javascript
 728 | function proceedToCheckout() {
 729 |   if (cart.length === 0) {
 730 |     showToast("⚠️ Giỏ hàng của bạn đang trống!");
 731 |     return;
 732 |   }
 733 | 
 734 |   let currentUser = JSON.parse(localStorage.getItem("YukiCurrentUser"));
 735 |   if (!currentUser) {
 736 |     alert("⚠️ Bạn cần đăng nhập tài khoản trước khi tiến hành thanh toán!");
 737 |     window.location.href = "login.html";
 738 |     return;
 739 |   }
 740 | 
 741 |   window.location.href = "checkout.html";
 742 | }
 743 | 
 744 | // Trang Thanh Toán có bảo vệ đăng nhập và tự điền form
```

## renderCheckoutPage — web/main.js:745-798
```javascript
 745 | function renderCheckoutPage() {
 746 |   let checkInfo = document.getElementById("checkout-info");
 747 |   if (!checkInfo) return;
 748 | 
 749 |   let currentUser = JSON.parse(localStorage.getItem("YukiCurrentUser"));
 750 |   if (!currentUser) {
 751 |     alert("⚠️ Vui lòng đăng nhập tài khoản để vào trang thanh toán!");
 752 |     window.location.href = "login.html";
 753 |     return;
 754 |   }
 755 | 
 756 |   if (cart.length === 0) {
 757 |     checkInfo.innerHTML =
 758 |       "<p style='padding:20px; color:#888;'>Giỏ hàng rỗng, không có sản phẩm để thanh toán.</p>";
 759 |     return;
 760 |   }
 761 | 
 762 |   // Tự động điền thông tin người nhận hàng từ tài khoản
 763 |   let cusName = document.getElementById("cusName");
 764 |   let cusEmail = document.getElementById("cusEmail");
 765 |   let cusPhone = document.getElementById("cusPhone");
 766 |   if (cusName && !cusName.value) cusName.value = currentUser.fullname || "";
 767 |   if (cusEmail && !cusEmail.value) cusEmail.value = currentUser.email || "";
 768 |   if (cusPhone && !cusPhone.value) cusPhone.value = currentUser.phone || "";
 769 | 
 770 |   let subTotal = 0;
 771 |   let html = `<table><tr><th style="text-align:left;">Sản phẩm</th><th>Đơn giá</th><th>SL</th><th>Thành tiền</th></tr>`;
 772 |   cart.forEach((item) => {
 773 |     let tt = item.price * item.quantity;
 774 |     subTotal += tt;
 775 |     html += `
 776 |       <tr>
 777 |         <td style="text-align:left; font-size:13.5px; font-weight:600;">${item.name}</td>
 778 |         <td style="font-size:13px;">${formatMoney(item.price)}</td>
 779 |         <td style="font-weight:bold;">${item.quantity}</td>
 780 |         <td style="font-weight:bold; color:var(--primary-color); font-size:13.5px;">${formatMoney(tt)}</td>
 781 |       </tr>
 782 |     `;
 783 |   });
 784 |   html += `</table>`;
 785 | 
 786 |   let shippingFee = subTotal >= 300000 ? 0 : 30000;
 787 |   let finalTotal = Math.max(0, subTotal + shippingFee - discountAmount);
 788 | 
 789 |   html += `
 790 |     <div class="price-summary-box">
 791 |       <div class="price-row"><span>Tạm tính tiền hàng:</span> <b>${formatMoney(subTotal)}</b></div>
 792 |       <div class="price-row"><span>Phí vận chuyển:</span> <b>${shippingFee === 0 ? '<span style="color:#2ecc71;">Miễn phí (Freeship)</span>' : formatMoney(shippingFee)}</b></div>
 793 |       <div class="price-row"><span>Giảm giá voucher:</span> <b style="color:#e74c3c;">-${formatMoney(discountAmount)}</b></div>
 794 |       <div class="price-row total-row"><span>Tổng thanh toán:</span> <span>${formatMoney(finalTotal)}</span></div>
 795 |     </div>
 796 |   `;
 797 |   checkInfo.innerHTML = html;
 798 | }
```

## applyVoucher — web/main.js:800-817
```javascript
 800 | function applyVoucher() {
 801 |   let code = document.getElementById("voucherInput").value.trim().toUpperCase();
 802 |   let msgEl = document.getElementById("voucherMsg");
 803 |   if (code === "YUKI20") {
 804 |     discountAmount = 50000;
 805 |     msgEl.style.color = "#2ecc71";
 806 |     msgEl.innerText = "🎉 Áp dụng mã YUKI20: Giảm ngay 50.000 đ!";
 807 |   } else if (code === "FREESHIP") {
 808 |     discountAmount = 30000;
 809 |     msgEl.style.color = "#2ecc71";
 810 |     msgEl.innerText = "🚚 Áp dụng mã FREESHIP: Miễn phí vận chuyển!";
 811 |   } else {
 812 |     discountAmount = 0;
 813 |     msgEl.style.color = "#ef4444";
 814 |     msgEl.innerText = "❌ Mã voucher không hợp lệ!";
 815 |   }
 816 |   renderCheckoutPage();
 817 | }
```

# Retrieved UI files (existence check)

- web/register.html: FOUND
- web/login.html: FOUND
- web/products.html: FOUND
- web/cart.html: FOUND
- web/checkout.html: FOUND

## Giới hạn minh chứng
- Log này chứng minh bước truy xuất nguồn cục bộ. Nó KHÔNG chứng minh Gen AI đã chạy, không phải câu trả lời AI và không khẳng định đã triển khai vector RAG.
- Muốn chứng minh bước Generation, hãy lưu prompt gửi thật, kết quả AI nhận thật và bản người học kiểm chứng/sửa riêng.
- Nếu source bị sửa sau khi tạo log, chạy lại script để cập nhật dòng và SHA-256.
