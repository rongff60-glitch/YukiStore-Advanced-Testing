/**
 * Black-box-like logic runner for the REAL web/main.js, launched by JUnit.
 * Each invocation uses an isolated browser-storage/DOM fixture.
 * stdout = actual result only; exit status != 0 = harness failure.
 * No production JavaScript logic is duplicated or reimplemented here.
 */
'use strict';
const vm = require('node:vm');
const fs = require('node:fs');
const path = require('node:path');

const code = fs.readFileSync(path.join(__dirname, '..', '..', 'web', 'main.js'), 'utf8');
class StorageMock {
  constructor(seed = {}) { this.data = new Map(Object.entries(seed)); }
  getItem(key) { return this.data.has(key) ? this.data.get(key) : null; }
  setItem(key, value) { this.data.set(key, String(value)); }
  removeItem(key) { this.data.delete(key); }
  clear() { this.data.clear(); }
}
function elem(id = '') {
  let classes = new Set();
  return {
    id, value: '', innerText: '', innerHTML: '', style: {}, children: [],
    classList: {
      add(v) { classes.add(v); },
      remove(v) { classes.delete(v); },
      contains(v) { return classes.has(v); },
      toggle(v) { if (classes.has(v)) { classes.delete(v); return false; } classes.add(v); return true; },
    },
    appendChild(child) { this.children.push(child); },
    remove() {},
    setAttribute() {},
  };
}
const ids = [
  'regName','regUsername','regEmail','regPhone','regPass','regConfirmPass',
  'loginUser','loginPass','general-login-error',
  'profFullname','profUsername','profEmail','profPhone','profPassword',
  'voucherInput','voucherMsg','checkout-info','cusName','cusEmail','cusPhone',
  'cart-count','cart-items','cart-actions',
  'err-regName','err-regUsername','err-regEmail','err-regPhone','err-regPass','err-regConfirmPass',
  'err-loginUser','err-loginPass',
  'err-profFullname','err-profUsername','err-profEmail','err-profPhone','err-profPassword',
];
const known = new Map(ids.map(id => [id, elem(id)]));
function create(seed = {}) {
  const localStorage = new StorageMock({YukiCart:'[]', YukiWishlist:'[]', YukiUsers:'[]', ...seed});
  const sessionStorage = new StorageMock();
  const alerts = [];
  let confirmDecision = true;
  const document = {
    body: elem('body'),
    // The actual storefront now registers its startup with DOMContentLoaded.
    // Unit tests invoke business functions directly, so registration is modeled
    // without firing the event (same behavior as the old window.onload fixture).
    addEventListener(type, callback) {
      if (type !== 'DOMContentLoaded') return;
    },
    getElementById(id) { return known.get(id) || null; },
    createElement() { return elem(); },
    querySelectorAll(selector) {
      if (selector === '.error-text') return [...known.values()].filter(el => el.id.startsWith('err-'));
      if (selector === '.form-control') return [...known.values()].filter(el => !el.id.startsWith('err-'));
      return [];
    },
  };
  const window = {location: {href: ''}};
  const ctx = vm.createContext({
    document, window, localStorage, sessionStorage,
    alert: msg => alerts.push(String(msg)),
    confirm: () => confirmDecision,
    setInterval: () => 0, setTimeout: () => 0,
    console: {log() {}, warn() {}, error() {}},
  });
  vm.runInContext(code, ctx, {filename: 'web/main.js', timeout: 4000});
  return {
    localStorage, sessionStorage, alerts, window, known,
    set(id,value) { known.get(id).value = value; },
    text(id) { return known.get(id).innerText; },
    html(id) { return known.get(id).innerHTML; },
    eval(exp) { return vm.runInContext(exp,ctx,{timeout:4000}); },
    setConfirm(value) { confirmDecision=value; },
    submit(fn) { vm.runInContext(`${fn}({preventDefault(){}})`,ctx,{timeout:4000}); },
  };
}
const USER = {fullname:'Nguyen Test', username:'testuser', email:'test@example.com',phone:'0912345678',password:'Secret123'};
function withRegistration(values = {}) {
  const f = create();
  const v = {regName:'Nguyen Test',regUsername:'testuser',regEmail:'test@example.com',regPhone:'0912345678',regPass:'Secret123',regConfirmPass:'Secret123',...values};
  for (const [id,value] of Object.entries(v)) f.set(id,value);
  return f;
}
function withLogin(values = {}) {
  const f = create({YukiUsers:JSON.stringify([USER])});
  const v = {loginUser:'testuser',loginPass:'Secret123',...values};
  for (const [id,value] of Object.entries(v)) f.set(id,value);
  return f;
}
function withCart(items = []) {
  return create({YukiCart:JSON.stringify(items)});
}
function withVoucher(code, price) {
  const f = create({
    YukiCart:JSON.stringify([{id:1,name:'Sample',price,quantity:1,img:'mock.jpg'}]),
    YukiCurrentUser:JSON.stringify(USER),
  });
  f.set('voucherInput',code);
  f.eval('applyVoucher()');
  return f;
}
const actions = {
  REG_REQUIRED_NAME() { let f=withRegistration({regName:'  '});f.submit('handleRegisterPage');return f.text('err-regName'); },
  REG_REQUIRED_USERNAME() { let f=withRegistration({regUsername:''});f.submit('handleRegisterPage');return f.text('err-regUsername'); },
  REG_REQUIRED_EMAIL() { let f=withRegistration({regEmail:''});f.submit('handleRegisterPage');return f.text('err-regEmail'); },
  REG_BAD_EMAIL() { let f=withRegistration({regEmail:'bad-email'});f.submit('handleRegisterPage');return f.text('err-regEmail'); },
  REG_BAD_PHONE_9() { let f=withRegistration({regPhone:'091234567'});f.submit('handleRegisterPage');return f.text('err-regPhone'); },
  REG_BAD_PHONE_NO_ZERO() { let f=withRegistration({regPhone:'1912345678'});f.submit('handleRegisterPage');return f.text('err-regPhone'); },
  REG_SHORT_PASSWORD() { let f=withRegistration({regPass:'12345',regConfirmPass:'12345'});f.submit('handleRegisterPage');return f.text('err-regPass'); },
  REG_PASSWORD_MISMATCH() { let f=withRegistration({regConfirmPass:'Different!'});f.submit('handleRegisterPage');return f.text('err-regConfirmPass'); },
  REG_DUP_USERNAME() { let f=withRegistration();f.localStorage.setItem('YukiUsers',JSON.stringify([USER]));f.eval('users.push({fullname:"X",username:"TESTUSER",email:"other@example.com",phone:"0912345678",password:"123456"})');f.submit('handleRegisterPage');return f.text('err-regUsername'); },
  REG_DUP_EMAIL() { let f=withRegistration();f.eval('users.push({fullname:"X",username:"other",email:"TEST@example.com",phone:"0912345678",password:"123456"})');f.submit('handleRegisterPage');return f.text('err-regEmail'); },
  REG_OK() { let f=withRegistration();f.submit('handleRegisterPage');return JSON.parse(f.localStorage.getItem('YukiUsers'))[0].username+'|'+f.window.location.href; },
  LOGIN_REQUIRED_ID() { let f=withLogin({loginUser:''});f.submit('handleLoginPage');return f.text('err-loginUser'); },
  LOGIN_REQUIRED_PASSWORD() { let f=withLogin({loginPass:''});f.submit('handleLoginPage');return f.text('err-loginPass'); },
  LOGIN_WRONG_PASSWORD() { let f=withLogin({loginPass:'wrong'});f.submit('handleLoginPage');return f.text('general-login-error'); },
  LOGIN_BY_USERNAME() { let f=withLogin();f.submit('handleLoginPage');return JSON.parse(f.localStorage.getItem('YukiCurrentUser')).username+'|'+f.window.location.href; },
  LOGIN_BY_EMAIL_CASE_INSENSITIVE() { let f=withLogin({loginUser:'TEST@EXAMPLE.COM'});f.submit('handleLoginPage');return JSON.parse(f.localStorage.getItem('YukiCurrentUser')).username+'|'+f.window.location.href; },
  CART_CREATE() { let f=withCart();f.eval('addToCart(1)');return JSON.parse(f.localStorage.getItem('YukiCart')).map(x=>x.id+':'+x.quantity).join(','); },
  CART_CREATE_EXISTING() { let f=withCart([{id:1,name:'A',price:150000,quantity:1}]);f.eval('addToCart(1)');return JSON.parse(f.localStorage.getItem('YukiCart')).map(x=>x.id+':'+x.quantity).join(','); },
  CART_READ_TOTAL() { let f=withCart([{id:1,name:'A',price:150000,quantity:2,img:'x'},{id:2,name:'B',price:250000,quantity:1,img:'x'}]);f.eval('renderCartPage()');return (f.html('cart-items').includes('550.000')?'550000':'OTHER'); },
  CART_UPDATE_PLUS() { let f=withCart([{id:1,name:'A',price:150000,quantity:1}]);f.eval('updateQuantity(1, 1)');return JSON.parse(f.localStorage.getItem('YukiCart'))[0].quantity; },
  CART_UPDATE_MIN_ONE() { let f=withCart([{id:1,name:'A',price:150000,quantity:1}]);f.eval('updateQuantity(1, -1)');return JSON.parse(f.localStorage.getItem('YukiCart'))[0].quantity; },
  CART_DELETE_CANCEL() { let f=withCart([{id:1,name:'A',price:150000,quantity:1}]);f.setConfirm(false);f.eval('removeFromCart(1)');return JSON.parse(f.localStorage.getItem('YukiCart')).length; },
  CART_DELETE_CONFIRM() { let f=withCart([{id:1,name:'A',price:150000,quantity:1}]);f.eval('removeFromCart(1)');return JSON.parse(f.localStorage.getItem('YukiCart')).length; },
  CART_CHECKOUT_GUEST_BLOCK() { let f=withCart([{id:1,name:'A',price:150000,quantity:1}]);f.eval('proceedToCheckout()');return f.window.location.href; },
  CART_CHECKOUT_EMPTY_BLOCK() { let f=withCart();f.eval('proceedToCheckout()');return f.window.location.href||'BLOCKED'; },
  VOUCHER_YUKI20() { let f=withVoucher('yuki20',150000);return f.eval('discountAmount'); },
  VOUCHER_FREESHIP() { let f=withVoucher('FREESHIP',150000);return f.eval('discountAmount'); },
  VOUCHER_INVALID() { let f=withVoucher('WRONG',150000);return f.eval('discountAmount'); },
  SHIPPING_BELOW_THRESHOLD() { let f=withVoucher('',299999);return f.html('checkout-info').includes('30.000 đ')?'30000':'OTHER'; },
  SHIPPING_AT_THRESHOLD() { let f=withVoucher('',300000);return f.html('checkout-info').includes('Miễn phí (Freeship)')?'0':'OTHER'; },
};
const id = process.argv[2];
if (!Object.hasOwn(actions,id)) {
  process.stderr.write(`Unknown ID: ${id}\n`); process.exit(2);
}
try { process.stdout.write(String(actions[id]())); }
catch(err) { process.stderr.write(err.stack + '\n'); process.exit(1); }
