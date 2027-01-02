const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const c=vm.createContext({});vm.runInContext(fs.readFileSync(__dirname+'/index.html','utf8').match(/<script id="core">([\s\S]*?)<\/script>/)[1],c);
let x=125;const rnd=n=>{x=(Math.imul(x,1664525)+1013904223)>>>0;return x%n};
let count=0;for(let k=0;k<400;k++){
 const s=[{role:'A',v:1+rnd(127)},{role:'G',v:1+rnd(127)},{role:'A',v:1+rnd(127)},{role:'G',v:1+rnd(127)}],r=rnd(64),g=1+rnd(100),d=c.design(s,r,g);
 const valid=Math.min(s[0].v,s[2].v)-Math.max(s[1].v,s[3].v)>=g;assert.equal(!!d.safe,valid);
 if(valid){let best=-1;for(let a=1;a<=127;a++)for(let b=1;b<=127;b++){if(a-b<g)continue;let total=0,ok=true;for(let n of s){let l=Math.max(1,n.v-r,n.role==='A'?a:1),h=Math.min(127,n.v+r,n.role==='G'?b:127);if(n.v<l||n.v>h){ok=false;break}total+=h-l}if(ok)best=Math.max(best,total)}assert.equal(d.span,best);assert.ok(d.safeGap>=g);for(let i=0;i<20;i++){let t=c.sample(d.safe,i);assert.ok(Math.min(...t.filter(n=>n.role==='A').map(n=>n.value))-Math.max(...t.filter(n=>n.role==='G').map(n=>n.value))>=g)}}count++;
}
for(const args of [[[],1,1],[[{role:'A',v:0},{role:'G',v:20}],1,1],[[{role:'A',v:90},{role:'G',v:20}],64,1]]){assert.throws(()=>c.design(...args));count++}
let m=Buffer.from(c.midi([{i:0,value:90},{i:15,value:44}],100));assert.equal(m.toString('ascii',0,4),'MThd');assert.equal(m.readUInt32BE(18),m.length-22);assert.deepEqual([...m.slice(22,29)],[0,255,81,3,9,39,192]);assert.ok(m.includes(90));assert.ok(m.includes(44));count++;
console.log(`${count} cases passed`);
const d=c.design([100,55,63,0,94,58,0,65,102,0,62,57,96,66,54,0].map((v,i)=>({v,role:v?(i%4===0?'A':'G'):'-'})),22,20);console.log(JSON.stringify({rawGap:d.rawGap,safeGap:d.safeGap,span:d.span,rawSpan:d.raw.reduce((a,s)=>a+s.hi-s.lo,0),t:d.t}));
