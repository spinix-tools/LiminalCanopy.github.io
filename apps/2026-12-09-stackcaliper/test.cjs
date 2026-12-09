const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');const source=fs.readFileSync(__dirname+'/index.html','utf8').match(/<script id="core">([\s\S]*?)<\/script>/)[1];const {analyze,vertices,bounds,capacity,mm}=vm.runInNewContext(source+'\n;({analyze,vertices,bounds,capacity,mm})');
let r=analyze('20,12,0.5\n100,55,1','65','2','115');console.log('sample',JSON.stringify(r));assert.equal(r.status,'uncertain');
r=analyze('10,5,0\n20,10,0','12','2','20');assert.equal(r.sure,20);assert.equal(r.maybe,20);assert.equal(r.status,'fit');assert.equal(r.lo.v/r.lo.d,10000);assert.equal(r.hi.v/r.hi.d,10000);
r=analyze('10,5,0\n20,10,0','12','2','21');assert.equal(r.status,'no');
r=analyze('10,1,0\n20,1,0','1','0','2000');assert.equal(r.sure,2000);assert.equal(r.maybe,2000);
for(const args of [['10,5,0\n20,2,0','10','0','1'],['10,5,0\n10,5,0','10','0','1'],['10,5,0\n20,10,0','1','2','1'],['10,5,0\n20,10,0','10','0','0'],['10,5,0\n20,10,0','1e2','0','1'],['10,5,0\n20,10,0','10','-1','1']])assert.throws(()=>analyze(...args));
assert.equal(mm('0.001'),1);
// Compare binary search to a direct capacity scan (shared bounds function);
// general rational cases: compare binary-search result to direct enumeration of all n.
let seed=371;const rand=n=>(seed=(Math.imul(seed,1664525)+1013904223)>>>0)%n;
for(let i=0;i<300;i++){const a=rand(100),b=1+rand(100),rows=[1,2+rand(10),15+rand(10)].map(n=>({n,t:a+b*n,u:rand(60)}));const vs=vertices(rows);assert.ok(vs.length);const space=rand(10000);let l=0,h=0;for(let n=1;n<=2000;n++){const [lo,hi]=bounds(vs,n);if(hi.v<=space*hi.d)l=n;if(lo.v<=space*lo.d)h=n}assert.equal(capacity(vs,space,1),l);assert.equal(capacity(vs,space,0),h);const n=1+rand(2000),[lo,hi]=bounds(vs,n);assert.ok(lo.v<=(a+b*n)*lo.d);assert.ok(hi.v>=(a+b*n)*hi.d)}
// Exact model from two noiseless distinct counts; check against a direct formula.
for(let i=0;i<300;i++){const a=rand(100),b=1+rand(100),vs=vertices([3,11].map(n=>({n,t:a+b*n,u:0})));const space=rand(10000),want=Math.min(2000,Math.max(0,Math.floor((space-a)/b)));assert.equal(capacity(vs,space,1),want);assert.equal(capacity(vs,space,0),want)}
console.log('PASS: fixed cases, 6 invalid inputs, 300 capacity scans and 300 exact-model checks');
