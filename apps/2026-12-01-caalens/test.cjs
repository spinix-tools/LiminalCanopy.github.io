const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const C=vm.runInNewContext(fs.readFileSync(__dirname+'/index.html','utf8').match(/<script id="core">([\s\S]*?)<\/script>/)[1]+'\nCAA');
const q=(s,n='a.example.test',ca='ca.example')=>C.check(C.snapshot(s),n,ca);
const parent='example.test | 0 | issue | ca.example';
const cases=[
['a.example.test | empty\n'+parent,'a.example.test','allow'],
[parent,'a.example.test','unknown'],
['a.example.test | error\n'+parent,'a.example.test','unknown'],
['a.example.test | 0 | issue | other.example\n'+parent,'a.example.test','deny'],
['a.example.test | 0 | iodef | https://example.invalid\n'+parent,'a.example.test','allow'],
['a.example.test | 0 | issuewild | other.example','a.example.test','allow'],
['a.example.test | 0 | issuewild | other.example\n'+parent,'*.a.example.test','deny'],
['a.example.test | empty\n'+parent,'*.a.example.test','allow'],
['a.example.test | 0 | issue | ;','a.example.test','deny'],
['a.example.test | 0 | issue | ;\na.example.test | 0 | issue | ca.example','a.example.test','allow'],
['a.example.test | 0 | issue | ca.example; accounturi=x','a.example.test','unknown'],
['a.example.test | 128 | future | x','a.example.test','unknown'],
['a.example.test | 0 | future | x','a.example.test','unknown'],
['a.example.test | empty\nexample.test | empty\ntest | empty','a.example.test','allow'],
['a.example.test | 1 | ISSUE | CA.EXAMPLE.','a.example.test','allow'],
['a.example.test | 0 | issue | ?','a.example.test','unknown']];
for(const [s,n,want] of cases)assert.equal(q(s,n).status,want,s);
for(const s of ['a.test | empty\na.test | 0 | issue | x.test','a.test | 256 | issue | x.test','*.a.test | empty','a.test | error\na.test | empty'])assert.throws(()=>C.snapshot(s));
assert.throws(()=>C.requests('x | ca.test | a.test,a.test'));
const rs=C.requests('bundle | ca.example | a.example.test,b.example.test');
const b=C.snapshot('a.example.test | empty\nb.example.test | empty\n'+parent);
const a=C.snapshot('a.example.test | 0 | issue | other.example\nb.example.test | error');
const r=C.audit(b,a,rs)[0];assert.equal(r.before,'allow');assert.equal(r.after,'deny');assert.equal(r.names[1].after.status,'unknown');
// Exhaustive basic RRset combinations, independent set-membership oracle.
let total=0;const choices=['none','ca.example','other.example',';'];
for(const normal of choices)for(const wildcard of choices)for(const wild of [false,true])for(const ca of ['ca.example','other.example']){const rows=[normal==='none'?'':`a.example.test | 0 | issue | ${normal}`,wildcard==='none'?'':`a.example.test | 0 | issuewild | ${wildcard}`].filter(Boolean);if(!rows.length)rows.push('a.example.test | 0 | iodef | https://example.invalid');const expected=wild&&wildcard!=='none'?wildcard:normal;assert.equal(q(rows.join('\n'),(wild?'*.':'')+'a.example.test',ca).status,expected==='none'||expected===ca?'allow':'deny');total++}
console.log(`PASS ${cases.length} known cases, 5 invalid inputs, 1 multi-SAN case, ${total} policy combinations`);
