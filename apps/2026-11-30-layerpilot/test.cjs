const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const html=fs.readFileSync(__dirname+'/index.html','utf8');
const ctx=vm.createContext({});vm.runInContext(html.match(/<script id="core">([\s\S]*?)<\/script>/)[1],ctx);
const {parse,audit,winners,perms}=ctx;const p=(rules,goals='',after='b,a')=>parse('a,b',after,rules,goals);const win=(rules,order=['a','b'])=>winners(p(rules).groups,order).get('x').value;
const checks=[
()=>assert.equal(win('x|a|normal|9,9,9|A\nx|b|normal|0,0,0|B'),'B'),
()=>assert.equal(win('x|a|important|0,0,0|A\nx|b|important|9,9,9|B'),'A'),
()=>assert.equal(win('x|a|normal|9,9,9|A\nx|-|normal|0,0,0|B'),'B'),
()=>assert.equal(win('x|a|important|0,0,0|A\nx|-|important|9,9,9|B'),'A'),
()=>assert.equal(win('x|-|important|0,0,0|A\nx|b|normal|9,9,9|B'),'A'),
()=>assert.equal(win('x|a|normal|1,0,0|A\nx|a|normal|0,999,999|B'),'A'),
()=>assert.equal(win('x|a|normal|1,1,0|A\nx|a|normal|1,1,0|B'),'B'),
()=>assert.equal(win('x|a|normal|0,0,0|A\nx|b|normal|0,0,0|B',['b','a']),'A'),
()=>assert.equal(audit(p('x|a|normal|0,0,0|A\nx|b|normal|0,0,0|B','x|A')).feasible,1),
()=>assert.equal(audit(p('x|a|normal|0,0,0|A','x|C')).feasible,0),
()=>{const r=audit(p('x|a|normal|0,0,0|A\nx|b|normal|0,0,0|A')).current.rows[0];assert.equal(r.changed,false);assert.equal(r.switched,true)},
()=>assert.throws(()=>p('x|bad|normal|0,0,0|A')),
()=>assert.throws(()=>p('x|a|normal|0,0,0|A','','b,b')),
()=>assert.throws(()=>p('x|a|normal|0,0,0|A','missing|A')),
()=>assert.throws(()=>p('x|a|normal|0,0,0|A','x|A\nx|A')),
()=>{const layers=['a','b','c','d','e','f'];const m=parse(layers.join(','),layers.join(','),Array.from({length:300},(_,i)=>`g${i%50}|${layers[i%6]}|normal|0,0,0|v${i}`).join('\n'),'');const r=audit(m);assert.equal(r.plans.length,720);assert.equal(r.feasible,720);assert.equal(r.plans[0].collateral,0);assert.equal(r.plans[0].inversions,0);assert.equal(new Set([...perms(layers)].map(x=>x.join())).size,720)}
];checks.forEach(f=>f());console.log(`${checks.length}/${checks.length} fixed test groups passed`);
