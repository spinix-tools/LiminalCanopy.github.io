const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const core=fs.readFileSync(__dirname+'/index.html','utf8').match(/<script id="core">([\s\S]*?)<\/script>/)[1];
vm.runInNewContext(core+`
assert.equal(P.length,100);assert.equal(new Set(ids).size,100);
assert.deepEqual([1,2,3,4,5,6].map(n=>P.filter(x=>x.p.length===n).length).join(','),'7,42,37,6,2,6');
for(const x of P)assert.equal(prefix(x.id,ids),x.p);
let seed=94;function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/2**32}
function ref(id,pool){let s=byId.get(id),max=0;for(const j of pool){if(j===id)continue;let k=0,t=byId.get(j);while(k<s.length&&s[k]===t[k])k++;max=Math.max(max,k)}return s.slice(0,max+1)}
for(let k=0;k<500;k++){const f=ids.filter(()=>rand()<.5),r=ids.filter(()=>rand()<.5),a=inspect(f,r);for(const x of a.rows){assert.equal(x.full,ref(x.id,a.all));assert.equal(x.local,ref(x.id,a.live));assert.equal(x.risk,x.blockers.length>0);assert.ok(x.full.length>=x.local.length)}if(a.all.length){let t=transition(f,r,a.all[0]),b=inspect(f,[...r,t.id]);assert.equal(t.changes.length,b.rows.filter(x=>a.rows.find(y=>y.id===x.id).full!==x.full).length)}}
const a=inspect([2,87]);assert.equal(a.rows[0].local,'は');assert.equal(a.rows[0].full,'はるす');assert.ok(a.rows[0].blockers.includes(67));assert.equal(transition([2],[9,96],67).changes[0].after,'は');assert.equal(inspect([2],ids).rows.length,0);
for(const s of ['','0','101','2 2','1.2','x'])assert.throws(()=>parseField(s));
console.log('PASS: 100 initial prefixes, 500 generated states, 6 invalid inputs, fixed cases');`,{assert,console});
