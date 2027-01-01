const fs=require('node:fs'),assert=require('node:assert/strict'),vm=require('node:vm');
const core=fs.readFileSync(__dirname+'/index.html','utf8').match(/<script id="core">([\s\S]*?)<\/script>/)[1];
const {parse,pack,repair,example,targetTicks,vlq}=vm.runInThisContext(core+';({parse,pack,repair,example,targetTicks,vlq})');
let n=0;function test(f){f();n++}
const b=example(),a=parse(b);test(()=>{assert.equal(a.eot,1440);assert.equal(a.off,1440);assert.equal(a.ppq,480);assert.equal(a.count,6);assert.equal(a.held,0)});
let seed=43;const rnd=k=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%k};
// Independent VLQ encoding by base-128 string digits and independent decoding from suffix.
function ref(x){const r=[];do{r.unshift(x&127);x>>>=7}while(x);return r.map((v,i)=>i===r.length-1?v:v|128)}
for(let i=0;i<300;i++)test(()=>{const ppq=1+rnd(32767),notes=1+rnd(20),events=[];let tick=0;for(let j=0;j<notes;j++){const wait=rnd(300),dur=1+rnd(20000),p=rnd(128);events.push(...ref(wait),0x90,p,90,...ref(dur),p,0);tick+=wait+dur}const rest=rnd(100000),dest=rnd(100000),raw=pack(Uint8Array.from(events),ppq,rest),info=parse(raw),newb=repair(raw,info,tick+dest,true),newa=parse(newb);assert.equal(info.eot,tick+rest);assert.equal(newa.eot,tick+dest);assert.equal(newa.off,tick);assert.deepEqual([...newb.slice(22,newa.pos)],events);assert.deepEqual([...newb.slice(newa.pos)], [...ref(dest),255,47,0]);assert.equal(new DataView(newb.buffer).getUint32(18),newb.length-22);});
test(()=>assert.throws(()=>repair(b,a,1439,true),/イベント/));test(()=>assert.throws(()=>repair(repair(b,a,1920,false),parse(repair(b,a,1920,false)),1440,false),/短縮/));
test(()=>assert.throws(()=>parse(b.slice(0,-1))));test(()=>assert.throws(()=>parse(pack(Uint8Array.from([0,60,80]),480,0)),/ランニング/));test(()=>{const x=pack(Uint8Array.from([0,144,60,80]),480,0);assert.throws(()=>repair(x,parse(x),480,true),/不整合/)});
test(()=>{const x=pack(Uint8Array.from([0,144,60,80,0,144,60,80,0,128,60,0,0,128,60,0]),480,0);assert.throws(()=>repair(x,parse(x),480,true),/不整合/)});
test(()=>{const x=pack(Uint8Array.from([0,176,64,127,0,255,1,1,65,0,240,1,247,0,176,123,0]),480,0),i=parse(x);assert(i.pedals&&i.system&&i.mode);assert.equal(i.count,4);});
test(()=>assert.throws(()=>targetTicks(.125,100),/PPQ/));test(()=>assert.equal(targetTicks(3.5,480),1680));test(()=>assert.deepEqual([...repair(b,a,a.eot,false)],[...b]));test(()=>{const x=pack(Uint8Array.from([]),480,0);assert.equal(parse(x).off,null);assert.equal(parse(repair(x,parse(x),480,false)).eot,480)});test(()=>assert.deepEqual(vlq(0xfffffff),[255,255,255,127]));
console.log(n+'/'+n+' passed');
