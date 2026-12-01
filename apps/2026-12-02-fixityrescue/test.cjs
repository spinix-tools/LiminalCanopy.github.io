const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const src=fs.readFileSync(__dirname+'/index.html','utf8').match(/<script id="core">([\s\S]*?)<\/script>/)[1];
const ctx=vm.createContext({});vm.runInContext(src,ctx);const {parse,audit,risk}=ctx;
const h=n=>String(n).repeat(64), m=a=>parse(a.map(([p,n])=>h(n)+'\t'+p).join('\n'));
let seed=42;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n};
for(let t=0;t<300;t++){
 const b=m(Array.from({length:5},(_,i)=>['p'+i,rnd(4)]));
 const reps=Array.from({length:3},()=>m(Array.from({length:8},(_,i)=>['p'+i,rnd(4)]).filter(()=>rnd(3)>0)));
 const domains=Array.from({length:3},()=>String(rnd(3))),r=audit(b,reps,domains);
 for(const row of r.rows){const expected=[];for(let i=0;i<3;i++){const paths=[...reps[i]].filter(e=>e[1]===row.hash);if(paths.length){expected.push(domains[i]);assert.equal(row.sources.find(s=>s.replica===i).count,paths.length);assert.equal(reps[i].get(row.sources.find(s=>s.replica===i).path),row.hash)}else assert(!row.sources.some(s=>s.replica===i));assert.equal(row.states[i],reps[i].has(row.path)?reps[i].get(row.path)===row.hash?'ok':'different':'missing')}
 assert.equal(JSON.stringify(row.groups),JSON.stringify([...new Set(expected)]));}
 for(const loss of ['','0','1','2'])assert.equal(risk(r,loss),[...b.values()].filter(hash=>!reps.some((x,i)=>domains[i]!==loss&&[...x.values()].includes(hash))).length);
}
for(const s of ['bad',h(1)+'\t../x',h(1)+'\t/a',h(1)+'\tx\\y',h(1)+'\tx\n'+h(2)+'\tx',h(1)+'\tx\n'+h(2)+'\tx/y',h(1)+'\tC:/x'])assert.throws(()=>parse(s));
assert.throws(()=>audit(m([]),[m([]),m([]),m([])],['a','b','c']));
const max=m(Array.from({length:1000},(_,i)=>['file/'+i,1]));assert.equal(audit(max,[max,max,max],['a','a','b']).rows.length,1000);assert.equal(risk(audit(max,[max,max,max],['a','a','a']),'a'),1000);
console.log('300 randomized oracle cases (1500 rows, 1200 loss scenarios); 8 invalid cases; 1000-file boundary: PASS');

const crypto=require('node:crypto');for(const n of [0,1,3,55,56,57,63,64,65,127,128,129,1024,65537]){const b=Uint8Array.from({length:n},(_,i)=>(i*17+3)%256);assert.equal(ctx.sha256(b.buffer),crypto.createHash('sha256').update(b).digest('hex'))}console.log('14 SHA-256 vectors vs Node crypto: PASS');
