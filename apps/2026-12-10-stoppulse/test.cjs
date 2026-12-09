const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const box={module:{exports:{}}};vm.runInNewContext(fs.readFileSync(__dirname+'/index.html','utf8').match(/<script>([\s\S]*?)<\/script>/)[1],box);const {plan}=box.module.exports;
let seed=42;function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed/4294967296*n)}
function brute(o){let best=Infinity;function go(a,prev,e){if(a===o.count){best=Math.min(best,e);return}for(let t=prev+o.minimum;t<=o.cap-(o.count-a-1)*o.minimum;t++){const target=o.base*2**(o.step*a);go(a+1,t,Math.max(e,Math.abs(Math.log(t*o.tick/1000/target)/Math.LN2)))}}go(0,0,0);return best}
for(let i=0;i<400;i++){const o={base:(rand(50)+1)/10,step:[.25,1/3,.5,1][rand(4)],count:2+rand(4),tick:100+rand(10)*100,minimum:1+rand(3),cap:1+rand(13)},b=brute(o),r=plan(o);assert.equal(r.feasible,Number.isFinite(b));if(r.feasible){assert.ok(Math.abs(r.maxError-b)<1e-11);assert.equal(r.rows.length,o.count);assert.ok(r.ticks.at(-1)<=o.cap);assert.ok(r.rows.every(a=>a.pulseTicks>=o.minimum));assert.ok(Math.abs(Math.max(...r.rows.map(a=>Math.abs(a.error)))-b)<1e-11)}}
const sample={base:2,step:1/3,count:6,tick:500,minimum:2,cap:30};const r=plan(sample);assert.ok(r.feasible);assert.equal(r.naiveOK,false);assert.ok(Math.abs(r.maxError-brute(sample))<1e-11);
const exact=plan({base:1,step:1,count:4,tick:1000,minimum:1,cap:8});assert.equal(exact.maxError,0);assert.equal(JSON.stringify(exact.ticks),'[1,2,4,8]');assert.equal(exact.naiveOK,true);
for(const bad of [{base:0},{step:0},{count:21},{tick:1.5},{minimum:0},{cap:10001}])assert.throws(()=>plan({...sample,...bad}));
assert.equal(plan({...sample,cap:11}).feasible,false);assert.equal(plan({...sample,count:20,cap:10000}).rows.length,20);
console.log('400 brute-force cases + sample, exact, 6 invalid, infeasible and maximum passed');console.log(JSON.stringify(r));
