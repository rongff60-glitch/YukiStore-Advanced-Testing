'use strict';
/** Y1 link/reference and JS syntax smoke check (no browser or network). */
const fs = require('node:fs');
const path = require('node:path');
const cp = require('node:child_process');
const root=path.join(__dirname,'..');
const web=path.join(root,'web');
const pages=fs.readdirSync(web).filter(n=>n.endsWith('.html'));
const errors=[];
const found=[];
for (const name of pages) {
 const html=fs.readFileSync(path.join(web,name),'utf8');
 const targets=[...html.matchAll(/(?:href|src)\s*=\s*["']([^"']+)["']/g)].map(m=>m[1]);
 for(const p of targets){
  if(p.startsWith('#') || /^(https?:|javascript:|mailto:|tel:|data:)/.test(p))continue;
  const rel=p.split('?')[0].split('#')[0];
  if(!rel)continue;
  const target=path.resolve(web,rel);
  if(!target.startsWith(web+path.sep)|| !fs.existsSync(target)) errors.push(`${name}: missing ${rel}`);
 }
 found.push({page:name, references:targets.length});
}
try { cp.execFileSync('node',['--check',path.join(web,'main.js')],{stdio:'pipe'}); }
catch(e){errors.push('main.js syntax error: '+e.message);}
const result={time:'2026-11-16', pageCount:pages.length, scanned:found, errors, status:errors.length?'FAIL':'PASS'};
fs.writeFileSync(path.join(root,'evidence','static_y1_check.json'),JSON.stringify(result,null,2));
console.log(JSON.stringify(result,null,2));
process.exitCode=errors.length?1:0;
