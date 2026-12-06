const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const ctx=vm.createContext({});vm.runInContext(fs.readFileSync(__dirname+'/index.html','utf8').match(/<script id="core">([\s\S]*?)<\/script>/)[1],ctx);const solve=ctx.solve;
let seed=61;const rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
for(let i=0;i<500;i++){
 const raw=Array.from({length:rand(45)},()=>String(rand(3600)/10)).join(' ');const r=solve(24+rand(13),15+rand(86),rand(61),rand(3)/10,raw);
 const anchors=r.original.length?r.original:[0];let expected=r.original.length?0:1;
 for(let j=0;j<anchors.length;j++){const gap=(anchors[j+1]??anchors[0]+3600)-anchors[j];let rem=gap;while(rem>r.step){expected++;rem-=r.step}}
 assert.equal(r.add.length,expected);assert.equal(new Set(r.all).size,r.all.length);assert.ok(r.original.every(t=>r.all.includes(t)));assert.ok(r.maxGap<=r.step);assert.ok(r.minimumOverlap+1e-9>=r.overlap);assert.ok(r.all.every(t=>Number.isInteger(t)&&t>=0&&t<3600));
}
const sample=solve(24,35,30,1,'0 24 48 72 120 144 168 192 216 240 264 288 336');assert.deepEqual([...sample.add],[960,3120]);assert.equal(solve(24,35,30,1,sample.all.map(t=>t/10).join(' ')).add.length,0);assert.equal(solve(24,35,30,1,'0 0.0').duplicates,1);assert.ok(solve(24,35,30,1,'359.9').maxGap<=sample.step);for(const raw of ['360','-1','1.23','hello','Infinity'])assert.throws(()=>solve(24,35,30,1,raw));assert.throws(()=>solve(24,35,30,20,''));assert.throws(()=>solve(NaN,35,30,1,''));console.log('500 generated cases + 11 fixed assertions passed');console.log(JSON.stringify(sample));
