const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const ctx={};vm.createContext(ctx);vm.runInContext(fs.readFileSync(__dirname+'/index.html','utf8').match(/<script id="core">([\s\S]*?)<\/script>/)[1],ctx);
const {solve,parseConstraints}=ctx;
// Reference: enumerate all height sequences for tiny cases, calculate gradients only at the leaf.
function brute(n,start,end,change,cs){let best=Infinity;function walk(a){if(a.length===n){a=[...a,end];if(cs.some(([i,l,h])=>a[i]<l||a[i]>h))return;const ds=[0,...a.slice(1).map((v,i)=>v-a[i]),0];if(ds.slice(1).some((v,i)=>Math.abs(v-ds[i])>change))return;best=Math.min(best,...[Math.max(...ds.map(Math.abs))]);return;}for(let h=0;h<=5;h++)walk([...a,h]);}walk([start]);return best===Infinity?null:best;}
function check(r,n,start,end,change,cs){if(!r.plan)return;const p=r.plan;assert.equal(p.heights.length,n+1);assert.equal(p.heights[0],start);assert.equal(p.heights[n],end);for(const [i,l,h] of cs)assert.ok(p.heights[i]>=l&&p.heights[i]<=h);const ds=[0,...p.heights.slice(1).map((v,i)=>v-p.heights[i]),0];assert.equal(p.peak,Math.max(...ds.map(Math.abs)));assert.ok(ds.slice(1).every((v,i)=>Math.abs(v-ds[i])<=change));}
let seed=12345;const rand=n=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)>>>8)%n;
for(let k=0;k<400;k++){const n=2+rand(5),s=rand(6),e=rand(6),c=rand(4),cs=[];for(let i=1;i<n;i++){const a=rand(6),b=rand(6);cs.push([i,Math.min(a,b),Math.max(a,b)]);}const r=solve(n,100,s,e,c,cs);assert.equal(r.plan?.peak??null,brute(n,s,e,c,cs),`case ${k}`);check(r,n,s,e,c,cs);}
let sample=solve(16,250,0,0,4,[[8,55,65]]);assert.equal(sample.plan.peakGrade,3.6);check(sample,16,0,0,4,[[8,55,65]]);
assert.equal(solve(2,250,0,0,0,[[1,1,10]]).plan,null);
assert.equal(solve(2,250,0,0,4,[[0,1,1]]).plan,null);
assert.equal(solve(2,250,0,0,4,[[1,0,2],[1,3,5]]).plan,null);
assert.equal(solve(2,250,0,0,4,[[1,2,2]]).plan.peakGrade,.8);
assert.equal(solve(2,250,5,5,0,[]).plan.peak,0);
assert.throws(()=>solve(25,250,0,0,4,[]));assert.throws(()=>solve(3,250,0,0,4,[[4,0,1]]));assert.throws(()=>parseConstraints('1,,3'));assert.throws(()=>parseConstraints('1,3.1,5'));
const big=solve(24,100,0,150,20,[]);assert.ok(big.plan);check(big,24,0,150,20,[]);
console.log('400 exhaustive comparisons + 11 fixed/invalid/boundary cases passed; sample peak 3.6%');
