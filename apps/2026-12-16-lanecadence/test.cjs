const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const ctx={};vm.createContext(ctx);vm.runInContext(fs.readFileSync(__dirname+'/index.html','utf8').match(/<script id="engine">([\s\S]*?)<\/script>/)[1],ctx);const plan=ctx.plan;
// Independent exhaustive enumeration of sorted partitions and allowed integer intervals.
function brute(t,l,h,s,c){t=[...t].sort((a,b)=>a-b);let best=null;function rec(i,n,sum){if(i===t.length){if(!best||n<best[0]||n===best[0]&&sum<best[1])best=[n,sum];return;}for(let j=i+1;j<=Math.min(t.length,i+c);j++){let candidate=null;for(let k=0;k<=900;k+=s)if(t.slice(i,j).every(x=>k-x>=l&&k-x<=h)){candidate=k;break;}if(candidate!==null)rec(j,n+1,sum+candidate);}}rec(0,0,0);return best;}
let seed=98;const rnd=n=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296*n|0);let feasible=0;
for(let i=0;i<500;i++){const t=Array.from({length:1+rnd(8)},()=>1+rnd(40)),l=rnd(8),h=l+rnd(16),s=1+rnd(8),c=1+rnd(5),a=1+rnd(5);const p=plan(t,l,h,s,c,a),b=brute(t,l,h,s,c);assert.deepEqual(p.solution?[p.solution.count,p.solution.total]:null,b);if(p.solution){feasible++;const ids=[];for(const g of p.solution.groups){assert(g.members.length<=c);assert.equal(g.interval%s,0);for(const m of g.members){ids.push(m.id);assert.equal(m.t,t[m.id-1]);assert(m.rest>=l&&m.rest<=h);assert.equal(m.rest,g.interval-m.t);}}assert.deepEqual(ids.sort((a,b)=>a-b),t.map((_,i)=>i+1));assert.equal(p.extra,Math.max(0,p.solution.count-a));}}
for(const t of [[],[0],[1.2],Array(61).fill(10),[601],[NaN]])assert.throws(()=>plan(t,10,20,5,4,3));
assert.throws(()=>plan([30],20,10,5,4,3));assert.throws(()=>plan([30],0,10,0,4,3));assert.throws(()=>plan([30],0,10,5,0,3));assert.throws(()=>plan([30],0,10,5,4,0));
assert.equal(plan(Array(60).fill(50),10,20,5,12,4).solution.count,5);
assert.equal(plan([41],0,0,5,4,3).solution,null);
console.log('500 exhaustive comparisons passed; feasible='+feasible+'; 10 invalid inputs and 2 boundary cases passed');console.log(JSON.stringify(plan([45,47,49,52,54,58,60,63,66],10,20,5,4,3)));
