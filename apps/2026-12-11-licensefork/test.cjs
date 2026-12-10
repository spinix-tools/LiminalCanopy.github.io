const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const box={module:{exports:{}}};vm.runInNewContext(fs.readFileSync(__dirname+'/index.html','utf8').match(/<script id="engine">([\s\S]*?)<\/script>/)[1],box);const L=box.module.exports;
const eq=(a,b)=>assert.equal(JSON.stringify(a),JSON.stringify(b));
eq(L.parse('A OR B AND C'),[['A'],['B','C']]);eq(L.parse('(A OR B) AND C'),[['A','C'],['B','C']]);eq(L.parse('A WITH E OR A+'),[['A WITH E'],['A+']]);eq(L.parse('A OR A'),[['A']]);eq(L.parse('A AND A'),[['A']]);
for(const s of ['','A AND','(A OR B','A B','(A) WITH E','NONE OR A','A WITH E+','A OR OR B','A / B'])assert.throws(()=>L.parse(s));
for(const p of ['allow A\ndeny A','allow A OR B','allow NONE','ignore A'])assert.throws(()=>L.policy(p));
let x=L.audit('c\tA OR B','allow A\nallow B','allow B\ndeny A')[0];assert.equal(x.A.status,'ok');assert.equal(x.B.status,'ok');eq(x.lost,[['A']]);
assert.equal(L.audit('c\tA AND B','allow A','allow A')[0].B.status,'review');assert.equal(L.audit('c\tA AND B','','deny A')[0].B.status,'blocked');assert.equal(L.audit('c\tNOASSERTION','','')[0].B.status,'review');assert.throws(()=>L.audit('x\tA\nx\tB','',''));assert.throws(()=>L.parse(Array.from({length:11},(_,i)=>`(A${i} OR B${i})`).join(' AND ')));
assert.equal(L.parse(Array.from({length:10},(_,i)=>`(A${i} OR B${i})`).join(' AND ')).length,1024);
assert.equal(L.audit(Array.from({length:100},(_,i)=>`c${i}\tA`).join('\n'),'allow A','').length,100);
// Independent truth table: positive expressions true under allowed/unknown sets.
let seed=7182;const rnd=n=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)>>>8)%n;
function tree(d){if(!d||rnd(3)===0)return 'ABCD'[rnd(4)];return [rnd(2)?'AND':'OR',tree(d-1),tree(d-1)]}
function str(t){return typeof t==='string'?t:`(${str(t[1])} ${t[0]} ${str(t[2])})`}
function truth(t,yes){return typeof t==='string'?yes.has(t):t[0]==='AND'?truth(t[1],yes)&&truth(t[2],yes):truth(t[1],yes)||truth(t[2],yes)}
for(let i=0;i<1000;i++){let t=tree(4),m=new Map(),allow=new Set(),possible=new Set();for(const a of 'ABCD'){let k=rnd(3);if(k===0){m.set(a,'allow');allow.add(a);possible.add(a)}else if(k===1)m.set(a,'deny');else possible.add(a)}const expected=truth(t,allow)?'ok':truth(t,possible)?'review':'blocked';assert.equal(L.evaluate(L.parse(str(t)),m).status,expected)}
console.log('PASS: fixed checks, malformed input, 1024 options, 100 components, 1000 independent truth-table comparisons');
