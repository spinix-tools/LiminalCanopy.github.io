const fs=require('node:fs'),assert=require('node:assert/strict');
const code=fs.readFileSync(__dirname+'/index.html','utf8').match(/<script id="core">([\s\S]*?)<\/script>/)[1];
eval(code+`\nconst source=parse(sample(44100,22050,[4410,13229]));
const target=parse(sample(48000,24000,[4410,13229]));
const r=plan(source,target,0);assert.deepEqual([r.start,r.end],[4800,14399]);
const data=x=>x.a.slice(x.d.p+8,x.d.p+8+x.d.n);
const out=parse(patch(source,target,r));assert.deepEqual(out.loop,{start:4800,end:14399,count:0});assert.deepEqual(data(out),data(target));
const noLoop=parse(sample(48000,24000,null));assert.deepEqual(parse(patch(source,noLoop,plan(source,noLoop,0))).loop,out.loop);
assert.throws(()=>plan(source,target,-5000));assert.throws(()=>plan(source,target,1.5));assert.throws(()=>parse(target.a.slice(0,-1)));assert.throws(()=>plan(noLoop,target,0));
const odd=new Uint8Array(target.a.length+10);odd.set(target.a);put(odd,target.a.length,'JUNK');new DataView(odd.buffer).setUint32(target.a.length+4,1,true);odd[odd.length-2]=42;odd[odd.length-1]=99;new DataView(odd.buffer).setUint32(4,odd.length-8,true);const o=parse(odd),z=parse(patch(source,o,plan(source,o,0)));assert.deepEqual(z.a.slice(-10),odd.slice(-10));
let seed=13;const rand=n=>(seed=(Math.imul(seed,1664525)+1013904223)>>>0)%n;const rates=[8000,22050,44100,48000,96000,192000];let valid=0,collapsed=0;
for(let i=0;i<400;i++){let a=rates[rand(6)],b=rates[rand(6)],start=rand(80),end=start+rand(80),offset=rand(20),s=parse(sample(a,200,[start,end])),t=parse(sample(b,Math.ceil(200*b/a)+offset+1,null));let round=x=>Number((2n*BigInt(x)*BigInt(b)+BigInt(a))/(2n*BigInt(a)))+offset;let l=round(start),h=round(end+1)-1;if(h<l){assert.throws(()=>plan(s,t,offset));collapsed++;continue}let r=plan(s,t,offset);assert.deepEqual([r.start,r.end],[l,h]);assert.ok(Math.abs(r.startErrorMs)<=500/b+1e-10&&Math.abs(r.endErrorMs)<=500/b+1e-10);let p=parse(patch(s,t,r));assert.deepEqual(p.loop,{start:l,end:h,count:0});assert.deepEqual(data(p),data(t));valid++}
console.log('Fixed checks PASS; randomized 400/400, valid='+valid+', collapsed='+collapsed);
`);
