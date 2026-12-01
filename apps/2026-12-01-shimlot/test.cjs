const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const ctx=vm.createContext({});vm.runInContext(fs.readFileSync(__dirname+'/index.html','utf8').match(/<script id="core">([\s\S]*?)<\/script>/)[1],ctx);
const {solve,parse,integer}=ctx;
const sample=solve([[340,5],[260,5],[100,5],[500,5]],[[200,5,1],[280,5,1]],50,150);assert.equal(sample.matched,3);assert.equal(sample.baseline,2);assert.equal(sample.rows[0].shim.t,280);assert.equal(sample.rows[1].shim.t,200);
let seed=123;const rnd=n=>(seed=(Math.imul(seed,1664525)+1013904223)>>>0)%n;
function brute(g,p,lo,hi,i=0,used=0){if(i===g.length)return 0;let [v,e]=g[i],best=brute(g,p,lo,hi,i+1,used);if(v-e>=lo&&v+e<=hi)return 1+best;for(let j=0;j<p.length;j++){let [t,s]=p[j];if(!(used>>j&1)&&v-e-t-s>=lo&&v+e-t+s<=hi)best=Math.max(best,1+brute(g,p,lo,hi,i+1,used|(1<<j)))}return best}
for(let k=0;k<500;k++){let g=Array.from({length:1+rnd(6)},()=>[20+rnd(400),rnd(10)]),p=Array.from({length:rnd(7)},()=>[20+rnd(300),rnd(10)]),lo=rnd(100),hi=lo+rnd(130),r=solve(g,p.map(x=>[...x,1]),lo,hi);assert.equal(r.matched,brute(g,p,lo,hi));assert.ok(r.matched>=r.baseline);let ids=new Set();for(let x of r.rows)if(x.shim){assert.ok(x.range[0]>=lo&&x.range[1]<=hi);if(x.shim.lot){assert.ok(!ids.has(x.shim.id));ids.add(x.shim.id)}}}
for(let f of [()=>integer('1.5'),()=>integer(''),()=>parse('1,2,3',2,100),()=>solve([[1,2]],[],0,1),()=>solve([[10,0]],[[1,1,1]],0,1),()=>solve([[10,0]],[[1,0,201]],0,1),()=>solve([[10,0]],[],2,1)])assert.throws(f);
assert.equal(solve(Array.from({length:100},()=>[100,0]),[[90,0,200]],10,10).matched,100);console.log('PASS: sample 4 assertions; 500 exhaustive-reference cases; 7 invalid inputs; 100 gaps / 200 shims');
