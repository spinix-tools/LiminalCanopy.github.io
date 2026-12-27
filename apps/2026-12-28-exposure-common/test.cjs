const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const html=fs.readFileSync(__dirname+'/index.html','utf8');const ctx=vm.createContext({});vm.runInContext(html.match(/<script id="engine">([\s\S]*?)<\/script>/)[1],ctx);const analyze=(raw,n)=>JSON.parse(JSON.stringify(ctx.analyze(raw,n)));let count=0;
function check(fn){fn();count++;}
check(()=>assert.deepEqual(analyze('A,80,P,P\nB,80,P,P',1).common,[80]));
check(()=>assert.deepEqual(analyze('A,80,P,P\nB,90,P,P',1).pending,[80,90]));
check(()=>assert.equal(analyze('A,80,P,P\nA,80,F,?',1).rows[0].status,'F'));
check(()=>assert.equal(analyze('A,80,P,P\nA,80,?,P',1).rows[0].status,'?'));
check(()=>assert.deepEqual(analyze('A,80,P,P\nA,80.000,P,P',2).common,[80]));
check(()=>assert.equal(analyze('A,80,P,P',2).rows[0].status,'?'));
check(()=>assert.deepEqual(analyze('A,10,P,P\nA,2,P,P',1).common,[2,10]));
for(const [raw,n] of [['',1],['A,0,P,P',1],['A,3601,P,P',1],['A,1.0001,P,P',1],['A,1,Y,P',1],['A,1,P',1],['A,1,P,P',0],['A,1,P,P',1.5],['A,1,P,P',21]])check(()=>assert.throws(()=>analyze(raw,n)));
// Exhaustively compare two setups with two possible observations each (absent, PP, FP, ?P).
const opts=[null,['P','P'],['F','P'],['?','P']];
for(const a of opts)for(const b of opts)for(const c of opts)for(const d of opts)for(const min of [1,2]){
 const sets=[[a,b],[c,d]];const lines=['A,2,P,P','B,2,P,P'];sets.forEach((v,i)=>v.forEach(x=>{if(x)lines.push(`${i?'B':'A'},1,${x.join(',')}`)}));
 if(![a,b,c,d].some(Boolean))continue;
 check(()=>{const row=analyze(lines.join('\n'),min).rows[0];const expected=sets.map(s=>{const v=s.filter(Boolean);return !v.length?'—':v.some(x=>x[0]==='F')?'F':v.length>=min&&v.every(x=>x[0]==='P')?'P':'?'});assert.deepEqual(row.cells.map(x=>x.status),expected);assert.equal(row.status,expected.includes('F')?'F':expected.every(x=>x==='P')?'P':'?');});
}
check(()=>assert.throws(()=>analyze(Array.from({length:101},(_,i)=>`A,${i+1},P,P`).join('\n'),1)));
check(()=>assert.throws(()=>analyze(Array.from({length:31},(_,i)=>`A${i},1,P,P`).join('\n'),1)));
check(()=>assert.equal(analyze(Array.from({length:1000},(_,i)=>`A${i%10},${Math.floor(i/10)+1},P,P`).join('\n'),1).common.length,100));
console.log(`${count}/${count} checks passed`);
