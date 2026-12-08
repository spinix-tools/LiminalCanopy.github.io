const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');const ctx={module:{exports:{}}};vm.runInNewContext(fs.readFileSync(__dirname+'/index.html','utf8').match(/<script id="core">([\s\S]*?)<\/script>/)[1],ctx);const {plan}=ctx.module.exports;
const init={base:1,ratio:1,lo:1.2,hi:1.4,nds:[0,2,3,4,6,10],budget:180,over:8,min:5,max:120,ev:1,pairs:2};const close=(a,b)=>assert.ok(Math.abs(a-b)<=1e-9*Math.max(1,Math.abs(b)),`${a} != ${b}`);
let seed=42;const rand=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/2**32);
for(let i=0;i<500;i++){
 const x={...init,base:.1+rand()*8,ratio:1+rand()*2,lo:1+rand()*.4,hi:1.4+rand()*.6,budget:1+rand()*4000,over:rand()*30,min:rand()*25,max:30+rand()*2000,ev:.2+rand()*2,pairs:i%6};const out=plan(x),valid=[];
 for(const nd of x.nds)for(let k=0;k<=x.pairs;k++){
  let total=0,low=0,peak=0,center=0;for(let j=-k;j<=k;j++){const t=Math.exp(Math.log(x.base)+2*Math.log(x.ratio)+(nd+j*x.ev)*Math.LN2),a=t*Math.exp(Math.max(0,Math.log(t))*(x.lo-1)),b=t*Math.exp(Math.max(0,Math.log(t))*(x.hi-1));total+=b+x.over;low+=a+x.over;peak=Math.max(peak,b);if(!j)center=a;}
  const c=out.candidates.find(v=>v.nd===nd&&v.k===k);close(c.high,total);close(c.low,low);const ok=center>=x.min&&peak<=x.max&&total<=x.budget;assert.equal(c.reasons.length===0,ok);if(ok)valid.push({nd,k,total});
 }
 valid.sort((a,b)=>b.k-a.k||a.total-b.total||a.nd-b.nd);assert.equal(out.best?.nd,valid[0]?.nd);assert.equal(out.best?.k,valid[0]?.k);
}
let r=plan(init);console.log('sample',r.best.nd,r.best.shots.length,r.best.high,r.best.slack);assert.equal(r.best.nd,2);assert.equal(r.best.shots.length,5);assert.equal(plan({...init,budget:1}).best,null);assert.equal(plan({...init,nds:[0,0],min:0}).candidates.length,3);r=plan({...init,base:.5,nds:[0],min:0,pairs:0});close(r.best.shots[0].high,.5);assert.equal(plan({...init,base:1,nds:[0],min:1,max:1,budget:9,pairs:0}).best.high,9);
for(const bad of [{lo:1.9,hi:1.1},{nds:[]},{nds:[21]},{pairs:1.5},{base:NaN},{min:200,max:100}])assert.throws(()=>plan({...init,...bad}));console.log('500 randomized reference comparisons + 12 fixed/boundary checks passed');
