const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const plan=vm.runInNewContext(fs.readFileSync(__dirname+'/index.html','utf8').match(/<script id="engine">([\s\S]*?)<\/script>/)[1]+'\nBranch.plan');
const sample='A ROOT 2 100 180\nB A 2 100 300\nC A 5 100 300\nD B 2 100 300';
const s=plan(sample,10,120,320);assert.equal(s.stockUsed,100);assert.equal(s.waterUsed,310);assert.equal(s.extra,10);assert.equal(s.over,1);assert.equal(s.rows[0].short,20);assert.equal(s.feasible,false);assert.equal(plan(sample.replace('180','200'),10,120,320).feasible,true);assert.equal(plan(sample,10,99,309).stockShort,1);assert.equal(plan(sample,10,99,309).waterShort,1);
let seed=718;const rand=n=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)%n);
// Independent exhaustive search over all transfer multiples 1..8 for 1..4 nodes.
for(let trial=0;trial<300;trial++){
 const n=1+rand(4),q=1+rand(3),nodes=Array.from({length:n},(_,i)=>({id:'N'+i,parent:rand(i+1)-1,f:2+rand(3),r:1+rand(5),c:1+rand(35)}));
 const src=nodes.map(x=>[x.id,x.parent<0?'ROOT':'N'+x.parent,x.f,x.r,x.c].join(' ')).join('\n');const stock=rand(25),water=rand(50),p=plan(src,q,stock,water);let found=false,min=Array(n).fill(Infinity),minStock=Infinity,minWater=Infinity;
 function enumerate(a){if(a.length<n){for(let k=1;k<=8;k++)enumerate([...a,k*q]);return}const out=Array(n).fill(0);let st=0,wa=0;for(let i=0;i<n;i++){const x=nodes[i];if(x.parent<0)st+=a[i];else out[x.parent]+=a[i];wa+=(x.f-1)*a[i]}if(nodes.some((x,i)=>a[i]*x.f-out[i]<x.r))return;for(let i=0;i<n;i++)min[i]=Math.min(min[i],a[i]);minStock=Math.min(minStock,st);minWater=Math.min(minWater,wa);if(st<=stock&&wa<=water&&nodes.every((x,i)=>a[i]*x.f<=x.c))found=true;}
 enumerate([]);assert.deepEqual(Array.from(p.rows,r=>r.transfer),min);assert.equal(p.stockUsed,minStock);assert.equal(p.waterUsed,minWater);assert.equal(p.feasible,found);assert.equal(p.stockUsed+p.waterUsed,p.rows.reduce((sum,r)=>sum+r.left,0));
}
const invalid=['','A A 2 1 10','A ROOT 1 1 10','A ROOT 2 0 10','A ROOT 2 1 0','A ROOT 2 1 10\nA ROOT 2 1 10','ROOT ROOT 2 1 10','<x> ROOT 2 1 10'];for(const src of invalid)assert.throws(()=>plan(src,1,10,10));assert.throws(()=>plan(sample,0,120,320));assert.throws(()=>plan(sample,10,-1,320));
const big=plan(Array.from({length:40},(_,i)=>`N${i} ${i?'N'+(i-1):'ROOT'} 2 1000000 1000000`).join('\n'),1000,1000000,1000000);assert.equal(big.rows.length,40);assert.equal(big.stockUsed+big.waterUsed,big.rows.reduce((sum,r)=>sum+r.left,0));
console.log('PASS: sample, 300 exhaustive comparisons, 10 invalid inputs, 40-node boundary');
