const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const src=fs.readFileSync(__dirname+'/index.html','utf8').split('<script>')[1].split('const $=')[0];
const ctx=vm.createContext({TextEncoder});vm.runInContext(src,ctx);const {parse,audit}=ctx;
const cue=(id,start,end)=>({id:String(id),start,end});
assert.equal(parse('\uFEFF1\r\n00:00:00,000 --> 00:00:01,000\r\n文字')[0].end,1000);
for(const s of ['', '1\n00:00:00,000 --> 00:00:00,000\nx','1\n00:00:60,000 --> 00:01:01,000\nx'])assert.throws(()=>parse(s));
assert.throws(()=>audit([cue(1,0,1)],[cue(1,0,1)],-1,1));
const r=audit([cue(1,0,10)],[cue(1,0,6),cue(2,4,8),cue(3,10,11)],0,2);assert.equal(r.both,8);assert.equal(r.onlyA,2);assert.equal(r.onlyB,1);assert.equal(r.rows[0].hits.length,2);assert.equal(r.rows[0].risk,true);
let seed=123456;const rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
for(let i=0;i<500;i++){const make=()=>Array.from({length:1+rand(8)},(_,j)=>{const s=rand(40);return cue(j,s,s+1+rand(10))});const a=make(),b=make(),offset=rand(5),th=1+rand(9),r=audit(a,b,offset,th),bb=b.map(x=>({...x,start:x.start+offset,end:x.end+offset}));const cover=(xs,t)=>xs.some(x=>x.start<=t&&t<x.end);let both=0,onlyA=0,onlyB=0;for(let t=0;t<60;t++){const x=cover(a,t),y=cover(bb,t);both+=x&&y?1:0;onlyA+=x&&!y?1:0;onlyB+=y&&!x?1:0}assert.deepEqual([r.both,r.onlyA,r.onlyB],[both,onlyA,onlyB]);for(const x of r.rows){const other=x.track==='A'?bb:a;let n=0;for(let t=x.start;t<x.end;t++)if(!cover(other,t))n++;assert.equal(x.uncovered,n);assert.equal(x.risk,n>=th);assert.equal(x.hits.length,other.filter(y=>x.start<y.end&&y.start<x.end).length)}}
const max=Array.from({length:500},(_,i)=>cue(i,0,1000));assert.equal(audit(max,max,0,1).both,1000);console.log('PASS: 500 generated cases, fixed parser/overlap checks, 500×500 dense case');
