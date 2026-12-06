const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const html=fs.readFileSync(__dirname+'/index.html','utf8');
const {audit,parse}=vm.runInNewContext(html.match(/<script id="core">([\s\S]*?)<\/script>/)[1]+'\n;({audit,parse})');
const near=(a,b)=>assert.ok(Math.abs(a-b)<1e-7,`${a} != ${b}`);
const row=(a,b)=>[a,a,a,b,b,b];
let r=audit([row(100,200),row(110,220),row(120,240),row(130,260)],0);near(r.extra,0);near(r.candidate,1200);assert.ok(r.common);
r=audit([row(100,100),row(100,200),row(100,100),row(100,100)],0);assert.equal(r.common,null);near(r.extra,600);near(r.candidate,600);
for(const d of [[],[row(100,100)],Array(4).fill([0,1,2,3,4,5]),Array(4).fill([1,2]),Array(17).fill(row(100,100)),Array(4).fill([100,100,100,100,100,NaN])])assert.throws(()=>audit(d,0));
assert.throws(()=>audit(Array(4).fill(row(100,100)),21));assert.ok(Number.isNaN(parse('1,,3')[0][1]));
let seed=412;const rnd=()=>((seed=Math.imul(seed,1664525)+1013904223|0)>>>0)/2**32;
for(let k=0;k<500;k++){
 const d=Array.from({length:4+Math.floor(rnd()*4)},()=>Array.from({length:6},()=>100+Math.floor(rnd()*100)));const p=rnd()*2;r=audit(d,p);
 const intervals=d.map(a=>{const b=a.slice(0,3),c=a.slice(3);return [1200*Math.log2((Math.min(...c)-p)/(Math.max(...b)+p)),1200*Math.log2((Math.max(...c)+p)/(Math.min(...b)-p))]});
 const objective=x=>Math.max(...intervals.map(([a,b])=>Math.max(0,a-x,x-b)));
 const endpoints=intervals.flat(),candidates=endpoints.flatMap(x=>endpoints.map(y=>(x+y)/2));near(r.extra,Math.min(...candidates.map(objective)));near(objective(r.candidate),r.extra);assert.equal(!!r.common,r.extra===0);
 for(const [key,offset] of [['beforeSpread',0],['afterSpread',3]]){const bounds=d.map(a=>{const s=a.slice(offset,offset+3);return [Math.min(...s)-p,Math.max(...s)+p]});let max=0;for(let mask=0;mask<2**d.length;mask++){const v=bounds.map((b,i)=>b[(mask>>i)&1]);max=Math.max(max,1200*Math.log2(Math.max(...v)/Math.min(...v)))}near(r[key].max,max);const z=bounds.map(([a,b])=>Math.min(b,Math.max(a,Math.max(...bounds.map(x=>x[0])))));near(r[key].min,1200*Math.log2(Math.max(...z)/Math.min(...z)));}
}
console.log('PASS: 2 fixed scenarios, 8 validation checks, 500 randomized minimax and spread comparisons.');
