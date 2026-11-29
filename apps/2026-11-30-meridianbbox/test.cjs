const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const code=fs.readFileSync(__dirname+'/index.html','utf8').match(/<script id="core">([\s\S]*?)<\/script>/)[1];
const ctx=vm.createContext({});vm.runInContext(code+'\nthis.api={parse,audit,contains,split,width,U,H,C}',ctx);const {parse,audit,contains,split,width,U,H,C}=ctx.api;
const eq=(a,b)=>assert.deepEqual(JSON.parse(JSON.stringify(a)),b);const get=(p,b='')=>audit(parse(p,b));
let r=get('177,-20\n179,-18\n-178,-16','-178,-20,177,-16');eq(r.recommended,[177,-20,-178,-16]);assert.equal(r.naiveWidth,357);assert.equal(r.recommendedWidth,5);eq(r.candidate.missingRows,[2]);eq(r.queryBoxes,[[177,-20,180,-16],[-180,-20,-178,-16]]);
r=get('180,1\n-180,2');assert.equal(r.recommendedWidth,0);eq(r.queryBoxes,[[-180,1,-180,2],[180,1,180,2]]);
r=get('0,0\n180,1');assert.equal(r.ties,2);eq(r.recommended,[-180,0,0,1]);
r=get('1,2','-180,-90,180,90');assert.equal(r.candidate.excessLongitude,360);
r=get('{"type":"FeatureCollection","bbox":[10,0,20,5],"features":[{"type":"Feature","geometry":{"type":"MultiPoint","coordinates":[[10,1],[20,3]]}}]}');eq(r.recommended,[10,1,20,3]);eq(r.candidate.missingRows,[]);
for(const x of ['', '1,90','1,2,3','181,0','1.1234567,0','{"type":"LineString","coordinates":[[1,2],[2,3]]}'])assert.throws(()=>get(x));assert.throws(()=>get('1,2','0,20,4,10'));
let seed=1234567;const rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
for(let t=0;t<500;t++){let points=Array.from({length:1+rand(15)},()=>[(rand(361)-180)*U,(rand(179)-89)*U]);let x=audit({p:points,b:null});let best=Infinity;for(const [w] of points)for(const [e] of points){const delta=(a,b)=>((b-a)%C+C)%C;const span=delta(w,e);if(points.every(p=>delta(w,p[0])<=span))best=Math.min(best,span);}assert.equal(x.recommendedWidth,best/U);let boxes=x.queryBoxes.map(b=>b.map(a=>Math.round(a*U)));for(const p of points)assert.ok(boxes.some(b=>p[0]>=b[0]&&p[0]<=b[2]&&p[1]>=b[1]&&p[1]<=b[3]));}
r=get(Array.from({length:5000},(_,i)=>`${i%359-179},0`).join('\n'));assert.equal(r.pointCount,5000);assert.throws(()=>get('0,0\n'.repeat(5001)));console.log('Fixed checks + 500 exhaustive endpoint comparisons + 5000-point boundary: PASS');
