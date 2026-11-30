const fs=require('fs'),vm=require('vm'),assert=require('node:assert/strict');
const code=fs.readFileSync(__dirname+'/index.html','utf8').match(/<script id="core">([\s\S]*?)<\/script>/)[1];const ctx=vm.createContext({});vm.runInContext(code+'\nthis.api={parseCSV,audit};',ctx);const {parseCSV,audit}=ctx.api;const clean=x=>JSON.parse(JSON.stringify(x));let fixed=0;
function test(fn){fn();fixed++}const p=(s,d=',',q=true)=>clean(parseCSV(s,d,q));
test(()=>assert.deepEqual(p('a,b\r\nc,d\r\n'),[{start:1,end:1,cells:['a','b']},{start:2,end:2,cells:['c','d']} ]));
test(()=>assert.deepEqual(p('"a\r\nb",c\n"d""e",'),[{start:1,end:2,cells:['a\r\nb','c']},{start:3,end:3,cells:['d"e','']} ]));
test(()=>assert.deepEqual(p('\uFEFFa,,\n\n'),[{start:1,end:1,cells:['a','','']},{start:2,end:2,cells:['']} ]));
test(()=>assert.throws(()=>p('a"b,c')));test(()=>assert.throws(()=>p('"a"x,b')));test(()=>assert.throws(()=>p('"a')));test(()=>assert.throws(()=>p('')));
test(()=>assert.equal(p('"a,b"',',',false)[0].cells.length,2));
test(()=>{const r=audit('a;b,c\nd;e,f',{d:';',q:true},{d:',',q:true},2);assert.equal(r.changed,2);assert.equal(r.A.bad,0);assert.equal(r.B.bad,0)});
test(()=>{const r=audit('"a\nb",c',{d:',',q:true},{d:',',q:false},2);assert.equal(r.diff[0].kind,'境界変更');assert.equal(r.diff[1].kind,'Bのみ')});
test(()=>{const r=audit('"a"x,b',{d:',',q:true},{d:',',q:false},2);assert.equal(r.comparable,false);assert.equal(r.changed,0)});
test(()=>assert.equal(p(Array(2000).fill('a,b').join('\n')).length,2000));test(()=>assert.throws(()=>p(Array(2001).fill('a').join('\n'))));test(()=>assert.throws(()=>p(Array(101).fill('a').join(','))));test(()=>assert.throws(()=>audit('a',{d:',',q:true},{d:',',q:true},0)));
let seed=123456;const random=n=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)%n);const chars=['a','日',';',',','|','\t','"','\n','\r',''];for(let i=0;i<500;i++){const d=[',',';','\t','|'][i%4];const rows=Array.from({length:1+random(8)},()=>Array.from({length:1+random(6)},()=>Array.from({length:random(9)},()=>chars[random(chars.length)]).join('')));const s=rows.map(r=>r.map(v=>'"'+v.replaceAll('"','""')+'"').join(d)).join('\r\n');assert.deepEqual(p(s,d).map(r=>r.cells),rows)}
console.log(`${fixed} fixed + 500 round-trip cases passed`);
