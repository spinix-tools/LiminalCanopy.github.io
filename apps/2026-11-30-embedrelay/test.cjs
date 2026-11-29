const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const core=fs.readFileSync(__dirname+'/index.html','utf8').match(/<script id="core">([\s\S]*?)<\/script>/)[1];
const {parseFont,decode,evaluate,compare}=vm.runInNewContext(core+';({parseFont,decode,evaluate,compare})',{ArrayBuffer,DataView});
let count=0;function eq(a,b){assert.equal(a,b);count++;}
// Independent truth table for every 16-bit flag, six versions and six scenarios.
const matrix={0:[true,true,true],2:[false,false,false],4:[true,false,false],8:[true,true,false]};
let exhaustive=0;
for(let version=0;version<=5;version++)for(let flags=0;flags<65536;flags++){
 const low=flags%16,active=[2,4,8].filter(v=>Math.floor(low/v)%2===1),reserved=low%2||version>=2&&Array.from({length:16},(_,i)=>i).some(i=>i>=4&&i!==8&&i!==9&&Math.floor(flags/2**i)%2===1),invalid=reserved||version>=3&&active.length>1;
 const level=active.length?Math.max(...active):0;
 for(let i=0;i<3;i++)for(const style of ['subset','full']){
  const allowed=matrix[level][i]&&!(version>=2&&Math.floor(flags/512)%2)&&!(version>=2&&style==='subset'&&Math.floor(flags/256)%2);
  assert.equal(evaluate({version,flags},['read','edit','install'][i],style).status,invalid?'unknown':allowed?'clear':'blocked');exhaustive++;
 }
}
function fixture(version,flags,kind=0x10000){let b=new ArrayBuffer(128),d=new DataView(b);d.setUint32(0,kind);d.setUint16(4,1);d.setUint32(12,0x4f532f32);d.setUint32(20,28);d.setUint32(24,100);d.setUint16(28,version);d.setUint16(36,flags);return b;}
let a=fixture(4,8),b=fixture(4,260,0x4f54544f);eq(parseFont(a)[0].flags,8);eq(parseFont(b)[0].flags,260);eq(parseFont(b)[0].version,4);
let t=new ArrayBuffer(276),d=new DataView(t);d.setUint32(0,0x74746366);d.setUint32(4,0x10000);d.setUint32(8,2);d.setUint32(12,20);d.setUint32(16,148);for(const [i,f] of [a,b].entries()){let p=20+i*128;new Uint8Array(t,p,128).set(new Uint8Array(f));d.setUint32(p+20,p+28);}eq(parseFont(t).length,2);eq(parseFont(t)[1].flags,260);
let bad=fixture(4,0);new DataView(bad).setUint32(20,1000);eq(!!parseFont(bad)[0].error,true);bad=fixture(4,0);new DataView(bad).setUint32(24,9);eq(!!parseFont(bad)[0].error,true);bad=fixture(4,0);new DataView(bad).setUint32(12,0);eq(!!parseFont(bad)[0].error,true);eq(!!decode({version:6,flags:0}).error,true);eq(compare(parseFont(a)[0],parseFont(b)[0]).filter(r=>r.change==='regression').length,3);eq(compare(parseFont(b)[0],parseFont(a)[0]).filter(r=>r.change==='improvement').length,3);eq(compare(parseFont(a)[0],{error:'bad'})[0].change,'unknown');
console.log(`${exhaustive} exhaustive evaluations, ${count} fixed assertions passed`);
