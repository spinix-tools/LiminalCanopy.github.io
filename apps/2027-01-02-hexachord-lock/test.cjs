const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const c={module:{exports:{}}};vm.runInNewContext(fs.readFileSync(__dirname+'/index.html','utf8').split('<script>')[1].split('</script>')[0],c);const {parse,solve}=c.module.exports;
let tests=0;const check=(f)=>{f();tests++};
const all=Array.from({length:12},(_,i)=>i), combos=[];
function choose(a,start){if(a.length===6){combos.push(a);return}for(let i=start;i<12;i++)choose([...a,i],i+1)}choose([],0);
let seed=1234;function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/2**32}
for(const k of ['T','I'])for(let n=0;n<12;n++)for(let t=0;t<11;t++)check(()=>{const order=all.slice();for(let i=11;i>0;i--){let j=Math.floor(rand()*(i+1));[order[i],order[j]]=[order[j],order[i]]}const row=t===0?all.map(()=>null):order.map(x=>rand()<.45?x:null);const tx=x=>k==='T'?(x+n)%12:(n-x+12)%12;const expected=combos.filter(a=>row.every((x,i)=>x===null||a.includes(x)===(i<6))&&a.every(x=>!a.includes(tx(x))));const got=solve(row,k,n);assert.equal(got.length,expected.length);const keys=a=>a.join(',');assert.equal(Array.from(got,r=>keys(r.a)).sort().join('|'),expected.map(keys).sort().join('|'));for(const r of got){assert.equal(new Set(r.row).size,12);assert(row.every((x,i)=>x===null||x===r.row[i]));assert(r.trans.every((x,i)=>x===tx(r.row[i])));assert.equal(new Set([...r.row.slice(0,6),...r.trans.slice(0,6)]).size,12);const perm=m=>Array.from({length:m},(_,i)=>i+1).reduce((s,x)=>s*x,1);assert.equal(r.count,perm(row.slice(0,6).filter(x=>x===null).length)*perm(row.slice(6).filter(x=>x===null).length))}});
check(()=>{const r=solve(parse('0 - 4 - - - 6 - - - - 11'),'T',6);assert.equal(r.length,8);assert.equal(r.reduce((s,x)=>s+x.count,0),4608)});
for(const s of ['','0 0 - - - - - - - - - -','12 - - - - - - - - - - -','x - - - - - - - - - - -'])check(()=>assert.throws(()=>parse(s)));
for(const [k,n] of [['X',0],['T',12],['I',1.5]])check(()=>assert.throws(()=>solve(all,k,n)));
console.log(`${tests} cases passed`);
