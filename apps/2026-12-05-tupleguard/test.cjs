const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const context=vm.createContext({});vm.runInContext(fs.readFileSync(__dirname+'/index.html','utf8').match(/<script id="core">([\s\S]*?)<\/script>/)[1],context);
const {parse,audit}=vm.runInContext('({parse,audit})',context),plain=x=>JSON.parse(JSON.stringify(x));
assert.deepEqual(plain(parse('\uFEFFg,a,b\r\nA,"x,y","a""b"\r\nA,"x\ny",\r\n')), {header:['g','a','b'],rows:[['A','x,y','a"b'],['A','x\ny','']]});
assert.deepEqual(plain(parse('a\tb\n001\t ', '\t')).rows,[['001',' ']]);
for(const s of ['', 'a,a\n1,2','a,b\n1','a\n"bad','a\n"x"z','a\nx"y'])assert.throws(()=>parse(s));
const t=rows=>({header:['g','a','b','c'],rows:rows.map(r=>['G',...r])});
const parity=p=>Array.from({length:8},(_,i)=>[i&1,(i>>1)&1,(i>>2)&1]).filter(r=>r.reduce((s,v)=>s+v,0)%2===p).map(r=>r.map(String));
const tri=audit(t(parity(0)),t(parity(1)),'g',['a','b','c']).groups[0];assert.equal(tri.status,'relation');assert.deepEqual(plain(tri.minimal),[['a','b','c']]);assert.equal(tri.removed,4);
assert.equal(audit(t([['1','2','3'],['1','2','3']]),t([['1','2','3']]),'g',['a']).groups[0].status,'count');
assert.equal(audit(t([['1','2','3']]),t([['1','2','3']]),null,['c']).groups[0].status,'equal');
assert.throws(()=>audit(t([]),t([]),'g',['g']));
// Independent reference: compare sorted arrays of projected tuples, enumerate ALL subsets.
let seed=341;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
const norm=(r,ids)=>r.map(x=>JSON.stringify(ids.map(i=>x[i]))).sort().join('\n');
for(let z=0;z<400;z++){const n=1+rnd(6),cols=Array.from({length:n},(_,i)=>'c'+i),head=['g',...cols],mk=()=>Array.from({length:rnd(15)},()=>['G'+rnd(3),...cols.map(()=>['','0','01','a,b','"','\n'][rnd(6)])]);const a=mk(),b=z%4===0?a.slice().reverse():mk();const out=audit({header:head,rows:a},{header:head,rows:b},'g',cols);
 for(const g of out.groups){const x=a.filter(r=>r[0]===g.group),y=b.filter(r=>r[0]===g.group),bad=[];for(let mask=0;mask<(1<<n);mask++){const ids=cols.map((_,i)=>i+1).filter(i=>mask&(1<<(i-1)));if(norm(x,ids)!==norm(y,ids))bad.push(mask)}const expected=bad.filter(m=>!bad.some(k=>k!==m&&(m&k)===k)).map(m=>cols.filter((_,i)=>m&(1<<i)));assert.deepEqual(plain(g.minimal),expected);const remain=y.map(r=>JSON.stringify(r.slice(1)));let lost=0;for(const r of x){const i=remain.indexOf(JSON.stringify(r.slice(1)));if(i<0)lost++;else remain.splice(i,1)}assert.equal(g.removed,lost);assert.equal(g.added,remain.length);assert.equal(g.status,!bad.length?'equal':expected[0].length===0?'count':expected.some(x=>x.length===1)?'value':'relation');}
}
const big='g,a,b,c,d,e,f\n'+Array.from({length:5000},(_,i)=>`G,${i},b,c,d,e,f`).join('\n');const big2=big.replace('G,4999,b,c,d,e,f','G,4999,b,c,d,e,X');assert.equal(audit(parse(big),parse(big2),'g',['a','b','c','d','e','f']).groups[0].removed,1);
console.log('PASS: 400 generated cases, triple-only parity, duplicates, parser, invalid input, 5,000 rows × 6 columns');
