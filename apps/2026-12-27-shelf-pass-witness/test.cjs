const assert=require('node:assert/strict'),fs=require('node:fs');
const audit=Function(fs.readFileSync(__dirname+'/index.html','utf8').match(/<script id="core">([\s\S]*?)<\/script>/)[1]+';return audit')();
let count=0;
// Enumerate all two nonempty-union subsequences of six distinct items.
const universe=['A','B','C','D','E','F'];
for(let i=0;i<64;i++)for(let j=0;j<64;j++){
 if(!(i|j))continue;
 const a=universe.filter((_,k)=>i&(1<<k)),b=universe.filter((_,k)=>j&(1<<k));
 const common=universe.filter((_,k)=>(i&j)&(1<<k));
 const expected=[];let last=-1;
 for(const next of [...common.map(x=>universe.indexOf(x)),6]){
  const x=universe.slice(last+1,next).filter(t=>a.includes(t)),y=universe.slice(last+1,next).filter(t=>b.includes(t));
  if(x.length||y.length)expected.push({left:universe[last]??null,right:universe[next]??null,onlyA:x,onlyB:y});last=next;
 }
 for(const rev of [false,true]){const r=audit(a.join('\n'),(rev?b.slice().reverse():b).join('\n'),rev);assert.deepEqual(r.windows,expected);assert.deepEqual(r.anchors,common);assert.equal(r.status,!common.length?'unanchored':expected.length?'difference':'match');count++}
}
assert.equal(audit('A\nB','B\nA',false).status,'conflict');
assert.throws(()=>audit('A\nA','A',false),/重複/);
assert.throws(()=>audit('','','false'),/入力/);
const max=Array.from({length:5000},(_,i)=>String(i)).join('\n');assert.equal(audit(max,max,false).common,5000);assert.throws(()=>audit(max+'\n5000','A',false),/5,000/);
assert.equal(audit(' A \r\n B','B\nA',true).status,'match');
console.log(`${count} exhaustive checks + 6 fixed checks passed`);
