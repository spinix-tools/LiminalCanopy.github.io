const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const html=fs.readFileSync(__dirname+'/index.html','utf8');
for(const m of html.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g))new vm.Script(m[1]);
const {cost,ceiling,calculate}=vm.runInNewContext(html.match(/<script id="core">([\s\S]*?)<\/script>/)[1]+'\n;({cost,ceiling,calculate})');
const l={name:'x',status:'active',currency:'JPY',bid:100,fx:150,step:1,threshold:100,p1:20,p2:10,taxBase:'none',tax:10,shipping:5};
assert.equal(cost(l,100,0),125);assert.equal(cost(l,200,0),235);assert.equal(cost({...l,taxBase:'premium'},200,0),238);assert.equal(cost({...l,taxBase:'all'},200,0),258);assert.equal(cost({...l,currency:'FX'},100,10),19805);
assert.equal(ceiling(l,4,0),null);assert.equal(ceiling(l,5,0),0);assert.equal(ceiling(l,125,0),100);
const plan={...l,status:'planned'},lost={...l,status:'lost'},won={...l,status:'won'};
let r=calculate([l,plan,lost,won],300,20);assert.equal(r.worst,250);assert.equal(r.planned,125);assert.equal(r.remaining,50);assert.equal(r.rows[1].cap,37);assert.equal(r.rows[2].cap,null);
assert.throws(()=>calculate([{...l,p1:-1}],300,0));assert.throws(()=>calculate([l],NaN,0));assert.throws(()=>calculate([l],300,101));assert.equal(calculate([],0,0).remaining,0);
// Independent enumeration: integer rates, integral FX and tax disabled; exact integer arithmetic using BigInt.
let seed=1729;function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}
for(let i=0;i<500;i++){let x={...l,currency:rand(2)?'JPY':'FX',fx:1+rand(5),step:1+rand(10),threshold:rand(100),p1:rand(101),p2:rand(101),shipping:rand(30)};let budget=rand(1200),stress=rand(2)*100;let fx=x.currency==='JPY'?1:x.fx*(1+stress/100);const ref=b=>Number((BigInt((b*100+Math.min(b,x.threshold)*x.p1+Math.max(0,b-x.threshold)*x.p2)*fx)+99n)/100n)+x.shipping;let expected=null;for(let b=0;b<=budget;b+=x.step){if(ref(b)<=budget)expected=b;}assert.equal(ceiling(x,budget,stress),expected,JSON.stringify({x,budget,stress}));}
console.log('PASS: syntax, 17 fixed assertions and 500 independent ceiling comparisons');
