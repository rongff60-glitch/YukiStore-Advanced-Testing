/**
 * Evidence-first local source retriever for Yuki Store ASM Y2.
 * Node.js only; no AI model, vector DB, external packages or network.
 * Run at project root: node scripts/rag-retrieve.cjs --topic all
 * Creates evidence/rag/retrieval_log.md and AI/05_Prompt_Enriched_From_Retrieval.txt
 * It retrieves real project content; users must submit prompt to an AI model themselves.
 */
'use strict';
const fs = require('node:fs');
const path = require('node:path');
const crypto = require('node:crypto');

const ROOT = process.cwd();
const allowed = ['all', 'register', 'login', 'cart', 'checkout'];
const pos = process.argv.indexOf('--topic');
const topic = pos < 0 ? 'all' : (process.argv[pos + 1] || '').toLowerCase();
if (!allowed.includes(topic)) {
  console.error(`Sai topic '${topic}'. Dùng: ${allowed.join(' | ')}`);
  process.exit(2);
}
const docsRel = 'docs/02_Business_Rules.md';
const jsRel = 'web/main.js';
for (const rel of [docsRel, jsRel]) {
  if (!fs.existsSync(path.join(ROOT, rel))) {
    console.error(`Không tìm thấy ${rel}. Hãy mở Terminal tại thư mục chứa pom.xml.`);
    process.exit(2);
  }
}
const read = (rel) => fs.readFileSync(path.join(ROOT, rel), 'utf8');
const hash = (txt) => crypto.createHash('sha256').update(txt).digest('hex');
const brText = read(docsRel);
const jsText = read(jsRel);
const jsLines = jsText.split(/\r?\n/);
const rules = [];
for (const [ix, ln] of brText.split(/\r?\n/).entries()) {
  const m = ln.match(/^\|\s*(BR-(?:REG|LOGIN|CART|CHECK|SHIP|VOUCH)-\d+)\s*\|\s*(.*?)\s*\|\s*(.*?)\s*\|\s*$/);
  if (m) rules.push({id:m[1], rule:m[2], source:m[3], line:ix+1});
}
if (!rules.length) {
  console.error(`Không phát hiện BR theo bảng Markdown trong ${docsRel}. Dừng để tránh tạo log sai.`);
  process.exit(2);
}
const T = {
  register: { prefixes:['BR-REG-'], functions:['handleRegisterPage'], pages:['web/register.html'] },
  login: { prefixes:['BR-LOGIN-'], functions:['handleLoginPage'], pages:['web/login.html'] },
  cart: { prefixes:['BR-CART-'], functions:['addToCart','updateQuantity','removeFromCart','renderCartPage'], pages:['web/products.html','web/cart.html'] },
  checkout: { prefixes:['BR-CHECK-','BR-SHIP-','BR-VOUCH-'], functions:['proceedToCheckout','renderCheckoutPage','applyVoucher'], pages:['web/checkout.html'] }
};
const groups = topic === 'all' ? Object.values(T) : [T[topic]];
const prefixes = groups.flatMap(g=>g.prefixes);
const fns = [...new Set(groups.flatMap(g=>g.functions))];
const pages = [...new Set(groups.flatMap(g=>g.pages))];
const selected = rules.filter(r=>prefixes.some(p=>r.id.startsWith(p)));

// Function locator: include code from one top-level function declaration to next.
// Keep excerpts bounded; report truncation explicitly. Line numbers refer to the project file.
function excerpt(name) {
  const start = jsLines.findIndex(line=>new RegExp(`^\\s*function\\s+${name}\\s*\\(`).test(line));
  if (start < 0) return {name,found:false};
  let end = jsLines.findIndex((line,i)=>i>start && /^\s*function\s+[A-Za-z_$][\w$]*\s*\(/.test(line));
  if (end < 0) end = jsLines.length;
  while (end>start+1 && !jsLines[end-1].trim()) end--;
  const maxLines = 110;
  const truncated = end - start > maxLines;
  const shownEnd = truncated ? start + maxLines : end;
  const lines = jsLines.slice(start,shownEnd).map((line,i)=>`${String(start+i+1).padStart(4,' ')} | ${line}`);
  return {name,found:true,start:start+1,end:shownEnd,truncated,lines};
}
const extracts = fns.map(excerpt);
const now = new Date().toISOString();
let log = [
  '# Y2 – LOG TRUY XUẤT NGỮ CẢNH TỪ SOURCE (CHẠY THỰC TẾ)',
  '',
  `- Generated at (UTC): ${now}`,
  `- Topic: ${topic}`,
  `- Working directory: ${ROOT}`,
  `- Source: ${docsRel} | SHA-256: \`${hash(brText)}\``,
  `- Source: ${jsRel} | SHA-256: \`${hash(jsText)}\``,
  `- Method: Node.js file-based retrieval; no vector database, embeddings, or AI inference`,
  '- Scope: trích nguyên văn BR trong bảng và trích hàm có số dòng từ mã JS tại thời điểm chạy',
  '', '# Retrieved business rules', '',
  '| ID | Dòng nguồn | Quy tắc | Nguồn gốc BR |',
  '|---|---|---|---|',
  ...selected.map(r=>`| ${r.id} | ${docsRel}:${r.line} | ${r.rule.replace(/\|/g,'\\|')} | ${r.source.replace(/\|/g,'\\|')} |`),
  '', '# Retrieved JavaScript functions', ''
];
for (const e of extracts) {
  if (!e.found) { log.push(`## ${e.name}: KHÔNG TÌM THẤY – cần xác minh source`, ''); continue; }
  log.push(`## ${e.name} — ${jsRel}:${e.start}-${e.end}${e.truncated ? ' (TRÍCH ĐOẠN; chưa đủ toàn bộ hàm)' : ''}`,
    '```javascript', ...e.lines, '```', '');
}
log.push('# Retrieved UI files (existence check)', '',
  ...pages.map(f=>`- ${f}: ${fs.existsSync(path.join(ROOT,f))?'FOUND':'MISSING'}`),
  '', '## Giới hạn minh chứng',
  '- Log này chứng minh bước truy xuất nguồn cục bộ. Nó KHÔNG chứng minh Gen AI đã chạy, không phải câu trả lời AI và không khẳng định đã triển khai vector RAG.',
  '- Muốn chứng minh bước Generation, hãy lưu prompt gửi thật, kết quả AI nhận thật và bản người học kiểm chứng/sửa riêng.',
  '- Nếu source bị sửa sau khi tạo log, chạy lại script để cập nhật dòng và SHA-256.', '');
const logText = log.join('\n');
const aiPrompt = [
  'PROMPT DÙNG ĐỂ TƯƠNG TÁC THẬT VỚI AI — BẢN ĐƯỢC GẮN NGỮ CẢNH TRUY XUẤT',
  `Ngày tạo file: ${now}. Topic: ${topic}.`,
  'Lưu ý: file này chỉ do script tạo; không tự nhận đã gửi prompt vào AI.',
  '',
  'Bạn là QA Engineer. Hãy đề xuất TEST PLAN ngắn và TEST CASE dựa DUY NHẤT trên Business Rules và bằng chứng mã nguồn bên dưới.',
  'Mỗi test case phải có ID, BR-ID, kỹ thuật (EP, BVA, bảng quyết định, chuyển trạng thái), tiền điều kiện, bước, test data, expected, nguồn (tên file + dòng).',
  'Không suy đoán backend/Controller/database. Đánh dấu nơi không đủ chứng cứ. Không ghi PASS khi chưa có log chạy test.',
  'Sau đó đề xuất các lỗi/thiếu sót cần người học đối chiếu trước khi đưa vào bản V2.',
  '',
  '=== NGỮ CẢNH ĐƯỢC TRUY XUẤT ===',
  logText,
  '',
  '=== HẾT NGỮ CẢNH ==='
].join('\n');
const outLog = path.join(ROOT,'evidence','rag','retrieval_log.md');
const outPrompt = path.join(ROOT,'AI','05_Prompt_Enriched_From_Retrieval.txt');
fs.mkdirSync(path.dirname(outLog),{recursive:true});
fs.mkdirSync(path.dirname(outPrompt),{recursive:true});
fs.writeFileSync(outLog,logText,'utf8');
fs.writeFileSync(outPrompt,aiPrompt,'utf8');
console.log(`Retrieved ${selected.length} BR, ${extracts.filter(x=>x.found).length}/${fns.length} functions, ${pages.length} UI files; topic=${topic}`);
console.log('Created:',path.relative(ROOT,outLog));
console.log('Created:',path.relative(ROOT,outPrompt));
if (extracts.some(e=>!e.found) || pages.some(f=>!fs.existsSync(path.join(ROOT,f)))) {
  console.warn('Có source chưa tìm được; kiểm tra lại log trước khi dùng.');
  process.exitCode=1;
}
