const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const c=vm.createContext({assert});vm.runInContext(fs.readFileSync(__dirname+'/index.html','utf8').match(/<script id="core">([\s\S]*?)<\/script>/)[1],c);
vm.runInContext(`
let checks=0;
for(let i=0;i<200;i++){
 const frames=100+i*3,start=i%7,end=frames-i%5;
 const w=parseWav(demoWav(frames,start,end));
 assert.equal(w.frames,frames);assert.equal(w.loops[0].end,end);
 const a=audit([{name:'a',w},{name:'b',w:parseWav(demoWav(frames,start,end-1))}],'embedded',5,100);
 assert.equal(a.rows[0].length,end-start);assert.equal(a.rows[1].sync,false);assert.ok(Math.abs(a.rows[1].driftMs+12.5)<1e-8);
 assert.ok(Math.abs(a.rows[0].step-Math.abs(Math.round(6000*Math.sin(2*Math.PI*start/80))-Math.round(6000*Math.sin(2*Math.PI*(end-1)/80)))/32768*100)<1e-8);checks++;
}
const b=demoWav(80,0,80);const v=new DataView(b);v.setUint32(92,80,true);const bad=parseWav(b);
assert.ok(audit([{name:'x',w:bad}],'embedded',5,1).rows[0].error);assert.equal(audit([{name:'x',w:bad}],'full',5,1).rows[0].length,80);
assert.throws(()=>parseWav(b.slice(0,-1)));assert.throws(()=>parseWav(new ArrayBuffer(8)));assert.throws(()=>audit([],'full',NaN,1));
// Independent PCM24 stereo fixture with odd JUNK chunk; max step occurs on right channel.
const z=new ArrayBuffer(66),d=new DataView(z),tag=(p,s)=>[...s].forEach((x,i)=>d.setUint8(p+i,x.charCodeAt(0))),u=(p,x)=>d.setUint32(p,x,true),h=(p,x)=>d.setUint16(p,x,true);
tag(0,'RIFF');u(4,58);tag(8,'WAVE');tag(12,'JUNK');u(16,1);tag(22,'fmt ');u(26,16);h(30,1);h(32,2);u(34,48000);u(38,288000);h(42,6);h(44,24);tag(46,'data');u(50,12);d.setUint8(59,128);d.setUint8(65,127);d.setUint8(63,255);d.setUint8(64,255);
const w=parseWav(z);assert.equal(w.sample(0,1),-1);assert.equal(w.sample(1,1),8388607/8388608);assert.equal(w.frames,2);assert.ok(audit([{name:'z',w}],'full',5,1).rows[0].step>199.99);
assert.ok(audit([{name:'z',w}],'embedded',5,1).rows[0].error);
`,c); console.log('PASS: 200 generated cases; bounds, malformed RIFF, settings, full mode, independent stereo PCM24/odd chunk fixture.');
