const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const src=fs.readFileSync(__dirname+'/index.html','utf8').match(/<script id="core">([\s\S]*?)<\/script>/)[1];
const solve=vm.runInNewContext(src+'\nsolve');
const plain=x=>JSON.parse(JSON.stringify(x));
const r=[[16,16],[100,60],[24,24],[100,60]],l=[true,false,true,false],sizes=[[320,160],[160,90],[96,64]];
const sample=plain(solve(r,l,sizes));assert.equal(sample.factor,2/3);assert.deepEqual(sample.repaired,[[16,16],[66.666666,40],[24,24],[66.666666,40]]);assert.equal(sample.originalFactors[2],64/84);
assert.equal(solve(r,[true,true,true,true],sizes).repaired,null);assert.equal(solve([[0,0],[0,0],[0,0],[0,0]],l,[[1,1]]).factor,1);assert.throws(()=>solve([[0,1],...r.slice(1)],l,sizes));assert.throws(()=>solve(r,l,[]));assert.throws(()=>solve(r,l,Array(21).fill([100,100])));assert.throws(()=>solve(r,l,[[0,1]]));assert.throws(()=>solve(r,l,[[1.5,2]]));
let seed=42;const rand=n=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)%n);
const fits=(r,s)=>s.every(([w,h])=>r[0][0]+r[1][0]<=w+1e-8&&r[2][0]+r[3][0]<=w+1e-8&&r[0][1]+r[3][1]<=h+1e-8&&r[1][1]+r[2][1]<=h+1e-8);
for(let i=0;i<1000;i++){const r=Array.from({length:4},()=>rand(6)?[rand(150)+1,rand(150)+1]:[0,0]),l=Array.from({length:4},()=>rand(3)===0),s=Array.from({length:1+rand(5)},()=>[rand(300)+1,rand(300)+1]);const z=solve(r,l,s),at=k=>r.map((p,j)=>l[j]?p:p.map(x=>x*k));if(!fits(at(0),s)){assert.equal(z.repaired,null);continue}let lo=0,hi=1;for(let j=0;j<45;j++){const m=(lo+hi)/2;if(fits(at(m),s))lo=m;else hi=m}assert.ok(Math.abs(z.factor-lo)<1e-7);assert.ok(fits(z.repaired,s));l.forEach((v,j)=>{if(v)assert.deepEqual(plain(z.repaired[j]),r[j])});z.originalFactors.forEach((f,j)=>{assert.ok(fits(r.map(p=>p.map(x=>x*f)),[s[j]]));if(f<1-1e-7)assert.ok(!fits(r.map(p=>p.map(x=>x*(f+1e-7))),[s[j]]))})}
console.log('PASS: sample, 7 boundary/invalid checks, 1000 seeded cases vs bisection');
