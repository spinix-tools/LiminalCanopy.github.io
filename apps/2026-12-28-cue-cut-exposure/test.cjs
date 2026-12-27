const assert=require('node:assert/strict'), fs=require('node:fs'), vm=require('node:vm');
const ctx=vm.createContext({});vm.runInContext(fs.readFileSync(__dirname+'/index.html','utf8').match(/<script>([\s\S]*?)<\/script>/)[1],ctx);
const {parseKeep,parseSrt,audit,draft,report,stamp}=ctx;let count=0;
function test(f){f();count++}
const plain=x=>JSON.parse(JSON.stringify(x));
// Exhaustive independent millisecond reference on a tiny timeline.
for(let mask=1;mask<256;mask++){
 const kept=Array.from({length:8},(_,i)=>i).filter(i=>mask&(1<<i));
 const ranges=parseKeep(kept.map(i=>`${i},${i+1}`).join('\n'));
 for(let a=0;a<8;a++)for(let b=a+1;b<=8;b++)test(()=>{
  const r=audit([{id:'1',a,b,text:'x'}],ranges)[0];const cells=kept.filter(i=>a<=i&&i<b);assert.equal(r.kept,cells.length);assert.equal(r.lost,b-a-cells.length);assert.equal(r.state,cells.length===b-a?'full':cells.length?'partial':'removed');
  const actual=r.fragments.flatMap(f=>Array.from({length:f.b-f.a},(_,i)=>[f.a+i,f.outA+i]));assert.deepEqual(plain(actual),cells.map(i=>[i,kept.indexOf(i)]));
 });
}
for(const s of ['','1,1','2,1','0,3\n2,4','3,4\n0,2','1.5,2','0,360000000',Array(501).fill('0,1').join('\n')])test(()=>assert.throws(()=>parseKeep(s)));
const sample='1\n00:00:01,000 --> 00:00:03,000\nこんにちは\n\n2\n00:00:04,000 --> 00:00:08,000\npartial\n\n3\n00:00:05,200 --> 00:00:06,800\nremoved\n\n4\n00:00:09,000 --> 00:00:11,000\nclosing';
for(const s of ['','1\n00:00:61,000 --> 00:01:03,000\nx','1\n00:00:02,000 --> 00:00:01,000\nx','1\n00:00:01,000 --> 00:00:03,000\n','x\n00:00:01,000 --> 00:00:03,000\nx',sample+'\n\n'+sample])test(()=>assert.throws(()=>parseSrt(s)));
test(()=>{const ranges=parseKeep('0,5000\n7000,12000'), rows=audit(parseSrt('\uFEFF'+sample.replaceAll('\n','\r\n')),ranges);assert.deepEqual(plain(rows.map(r=>r.state)),['full','partial','removed','full']);assert.equal(rows[1].lost,2000);assert.equal(rows[3].fragments[0].outA,7000);assert.equal(parseSrt(draft(rows)).length,2);assert(!JSON.stringify(report(rows,ranges)).includes('こんにちは'));assert(!draft(rows).includes('partial'))});
test(()=>assert.equal(stamp(359999999),'99:59:59,999'));
test(()=>{const s=Array.from({length:5000},(_,i)=>`${i+1}\n00:00:00,000 --> 00:00:00,001\nx`).join('\n\n');const c=parseSrt(s),r=parseKeep(Array.from({length:500},(_,i)=>`${i*2},${i*2+1}`).join('\n'));assert.equal(audit(c,r).length,5000);assert.throws(()=>parseSrt(s+'\n\n5001\n00:00:00,000 --> 00:00:00,001\nx'))});
console.log(`${count}/${count} passed`);
