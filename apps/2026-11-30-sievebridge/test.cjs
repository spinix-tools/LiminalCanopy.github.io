const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');const box={module:{exports:{}}};vm.runInNewContext(fs.readFileSync(__dirname+'/index.html','utf8').match(/<script id="engine">([\s\S]*?)<\/script>/)[1],box);const {parse,audit,MAX}=box.module.exports;const a=(m,s)=>audit(parse(m,false),parse(s,true));let n=0;function check(fn){fn();n++}
check(()=>assert.equal(a('1,0\n4,100','2,70,90\n3,10,60').status,'impossible'));
check(()=>assert.equal(a('1,0\n4,100','2,70,90\n3,10,60').rows.every(r=>r.status==='unknown'),true));
check(()=>assert.equal(a('1,20\n4,80','2,20,80').status,'guaranteed'));
check(()=>assert.equal(a('1,20\n4,80','2,30,60').status,'uncertain'));
check(()=>assert.equal(a('1,20\n4,80','2,81,100').status,'impossible'));
check(()=>assert.equal(a('4,80\n1,20','1,20,20').rows[0].exact,true));
check(()=>assert.equal(a('1,20\n4,80','0.5,0,20\n5,80,100').status,'guaranteed'));
check(()=>assert.equal(a('1,33.3333','1,33.3333,33.3333').status,'guaranteed'));
for(const bad of ['1,20\n2,10','1,20\n1.0,20','0,20','1,101','1,NaN','1,0.00001','1,2,3','1,,20'])check(()=>assert.throws(()=>parse(bad,false)));
check(()=>assert.throws(()=>parse('1,30,20',true)));
check(()=>assert.equal(a(Array.from({length:200},(_,i)=>`${i+1},50`).join('\n'),Array.from({length:200},(_,i)=>`${i+1},50,50`).join('\n')).status,'guaranteed'));
let seed=12345;const rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n};
// Exhaustive independent oracle: all nondecreasing vectors of length 5 with values 0..4. Endpoints and limits on this grid make enumeration exact for feasibility and guarantee.
const vectors=[];function gen(v){if(v.length===5){vectors.push(v);return}for(let i=v.at(-1)||0;i<=4;i++)gen([...v,i])}gen([]);
for(let t=0;t<500;t++){const actual=vectors[rand(vectors.length)],m=[],s=[];for(let i=0;i<5;i++){if(rand(3)===0)m.push({x:i+1,lo:actual[i]*MAX/4,hi:actual[i]*MAX/4});else if(rand(3)!==0){const l=rand(5),h=rand(5);s.push({x:i+1,lo:Math.min(l,h)*MAX/4,hi:Math.max(l,h)*MAX/4})}}if(!m.length)m.push({x:1,lo:actual[0]*MAX/4,hi:actual[0]*MAX/4});if(!s.length)s.push({x:3,lo:0,hi:MAX});const possible=vectors.filter(v=>m.every(r=>v[r.x-1]*MAX/4===r.lo)),valid=possible.filter(v=>s.every(r=>v[r.x-1]*MAX/4>=r.lo&&v[r.x-1]*MAX/4<=r.hi));const res=audit(m,s);assert.equal(res.status,!valid.length?'impossible':valid.length===possible.length?'guaranteed':'uncertain');for(const r of res.rows){const vals=possible.map(v=>v[r.x-1]*MAX/4);assert.equal(r.lo,Math.min(...vals));assert.equal(r.hi,Math.max(...vals));if(valid.length)assert.ok(valid.some(v=>res.rows.every(q=>q.witness===v[q.x-1]*MAX/4)))} }
console.log(`${n} fixed checks + 500 exhaustive-oracle cases passed`);
