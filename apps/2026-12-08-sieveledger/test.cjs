const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const ctx=vm.createContext({});vm.runInContext(fs.readFileSync(__dirname+'/index.html','utf8').match(/<script id="engine">([\s\S]*?)<\/script>/)[1],ctx);const audit=ctx.audit;
let count=0;
for(let a=0;a<=4;a++)for(let b=0;b<=4;b++)for(let c=0;c<=4;c++){
 const loss=10-a-b-c;if(loss<0)continue;
 for(let l1=0;l1<=100;l1+=20)for(let h1=l1;h1<=100;h1+=20)for(let l2=0;l2<=100;l2+=20)for(let h2=l2;h2<=100;h2+=20){
  const r=audit(10,`2,${a},${l2},${h2}\n1,${b},${l1},${h1}\n0,${c},,`);let ok=0,n=0,low1=Infinity,high1=-Infinity,low2=Infinity,high2=-Infinity;
  for(let x=0;x<=loss;x++)for(let y=0;y<=loss-x;y++){const p1=10*(c+x),p2=10*(c+b+x+y);n++;if(p1>=l1&&p1<=h1&&p2>=l2&&p2<=h2)ok++;low1=Math.min(low1,p1);high1=Math.max(high1,p1);low2=Math.min(low2,p2);high2=Math.max(high2,p2)}
  assert.equal(r.verdict,ok===0?'impossible':ok===n?'certain':'possible');assert.deepEqual([r.results[0].low,r.results[0].high,r.results[1].low,r.results[1].high],[low2,high2,low1,high1]);
  if(ok){const [p2,p1]=r.results.map(v=>v.witness);assert(p1>=l1-1e-8&&p1<=h1+1e-8&&p2>=l2-1e-8&&p2<=h2+1e-8);assert(p2-p1>=10*b-1e-8)}else assert(r.results.every(v=>v.witness===null));count++;
 }
}
const bad=['1,2,,\n0,9,,','1,1,,\n1,1,,\n0,1,,','0,1,,\n1,1,,','1,-1,,\n0,1,,','1,1,70,20\n0,1,,','1,1,,\n0,1,0,100','1,NaN,,\n0,1,,'];for(const s of bad)assert.throws(()=>audit(10,s));
assert.equal(audit(100,'2,40,0,50\n1,20,40,100\n0,20,,').verdict,'impossible');assert.equal(audit(1,'2,0.1,,\n1,0.2,,\n0,0.7,,').verdict,'certain');assert.equal(audit(100,Array.from({length:39},(_,i)=>`${39-i},1,,`).join('\n')+'\n0,61,,').results.length,39);
console.log(`${count} exhaustive reference cases; ${bad.length} invalid inputs; 3 fixed cases PASS`);
