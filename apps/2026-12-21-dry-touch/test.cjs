const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const ctx=vm.createContext({});vm.runInContext(fs.readFileSync(__dirname+'/index.html','utf8').match(/<script id="core">([\s\S]*?)<\/script>/)[1],ctx);const run=(...a)=>JSON.parse(JSON.stringify(ctx.analyze(...a)));
let n=0;const check=(fn)=>{fn();n++;};
check(()=>assert.equal(run('A,15,3,0',15,3).groups[0].status,'観測基準達成'));
check(()=>assert.equal(run('A,15,2,0',15,3).groups[0].status,'試行不足'));
check(()=>assert.equal(run('A,15,3,1',15,3).groups[0].status,'汚れあり'));
check(()=>assert.equal(run('A,20,3,0',15,3).groups[0].status,'未測定'));
check(()=>assert.equal(run('A,15,1,0\nA,15,2,0',15,3).groups[0].first,15));
check(()=>assert.equal(run('A,5,3,0\nA,10,0,3',5,3).groups[0].reversal,true));
check(()=>assert.equal(run('A,5,3,0\nA,10,2,0',5,3).groups[0].first,null));
for(const s of ['','M,1,1,0','A,0,1,0','A,1,0,0','A,1,-1,2','A,1,1.5,0','A,601,1,0','A,1,101,0','A,1,,0','A,1,1'])check(()=>assert.throws(()=>run(s,15,3)));
check(()=>assert.throws(()=>run('A,1,1,0',0,3)));check(()=>assert.throws(()=>run('A,1,1,0',1,0)));
let seed=831;const rand=k=>(seed=(Math.imul(seed,1664525)+1013904223)>>>0)%k;
for(let i=0;i<500;i++){const rows=Array.from({length:1+rand(10)},(_,j)=>({t:j+1,c:rand(6),s:rand(4)})).map(r=>r.c+r.s?r:{...r,s:1});const t=1+rand(12),m=1+rand(5);const result=run(rows.map(r=>`A,${r.t},${r.c},${r.s}`).reverse().join('\n'),t,m).groups[0];const failures=rows.filter(r=>r.s||r.c<m),lastFail=failures.length?Math.max(...failures.map(r=>r.t)):0;const expected=rows.filter(r=>r.t>lastFail)[0]?.t??null;const r=rows.find(x=>x.t===t);check(()=>{assert.equal(result.first,expected);assert.equal(result.status,!r?'未測定':r.s?'汚れあり':r.c<m?'試行不足':'観測基準達成');assert.equal(result.additional,Math.max(0,m-(r?r.c+r.s:0)));});}
console.log(`${n} cases passed`);
