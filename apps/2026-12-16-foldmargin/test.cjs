const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const ctx=vm.createContext({});vm.runInContext(fs.readFileSync(__dirname+'/index.html','utf8').match(/<script id="core">([\s\S]*?)<\/script>/)[1],ctx);
const base={stock:'0.25\n0.10\n0.10\n0.10\n0.10,0.55,0.65\n0.10',unc:'20',step:'0.1',outer:'3.2',inner:'4',minO:'3',minI:'3',over:'3,3.05,4\n11,3.2,3.3'};
let a=ctx.audit(base);assert.equal(a.rows.filter(r=>r.shift!==null).length,5);assert.equal(a.rows.filter(r=>r.linearOK).length,4);assert.equal(a.rows[1].shift,300);assert.equal(a.rows[5].L,600);assert.equal(a.rows[5].U,300);
a=ctx.audit({...base,over:'3,3.05,4'});assert.equal(a.rows.filter(r=>r.shift!==null).length,6);assert.equal(a.rows.filter(r=>r.linearOK).length,5);
let seed=9181;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};let count=0;
for(let k=0;k<600;k++){
 const n=1+rnd(8),t=Array.from({length:n},()=>1+rnd(15)),unc=rnd(101),q=1+rnd(10),mo=rnd(35),mi=rnd(35),m=Array.from({length:n*4},()=>[rnd(60),rnd(60)]),measured=t.map(()=>rnd(3)===0?[rnd(50),50+rnd(30)]:null),str=x=>(x/100).toFixed(2);
 const v={stock:t.map((x,j)=>[x,...(measured[j]||[])].map(str).join(',')).join('\n'),unc:String(unc),step:str(q),outer:'0',inner:'0',minO:str(mo),minI:str(mi),over:m.map((x,j)=>[j+1,...x.map(str)].join(',')).join('\n')};
 const r=ctx.audit(v);const folded=Array.from({length:n},(_,j)=>[2*j+1,2*j+2,4*n-2*j-1,4*n-2*j]);let cumulative=0;
 for(let j=0;j<n;j++){
  const ps=folded[j],row=r.rows[j];assert.deepEqual(Array.from(row.pages).sort((a,b)=>a-b),ps.sort((a,b)=>a-b));const high=measured[j]?measured[j][1]*10:Math.ceil(cumulative*10*(100+unc)/100),low=measured[j]?measured[j][0]*10:Math.floor(cumulative*10*(100-unc)/100);assert.equal(row.high,high);assert.equal(row.low,low);
  let expected=null;for(let s=0;s<=600;s+=q*10){if(ps.every(p=>m[p-1][0]*10-high+s>=mo*10&&m[p-1][1]*10-s>=mi*10)){expected=s;break;}}
  assert.equal(row.shift,expected);assert.equal(row.linearOK,ps.every(p=>m[p-1][0]*10-high+row.linear>=mo*10&&m[p-1][1]*10-row.linear>=mi*10));cumulative+=t[j];count++;
 }
 assert.equal(new Set(r.rows.flatMap(x=>x.pages)).size,4*n);
}
const invalid=[{stock:''},{stock:'0'},{stock:'0.1,0.2'},{stock:'0.1,0.3,0.2'},{step:'0'},{unc:'101'},{unc:''},{over:'25,1,1'},{over:'1,1,1\n1,1,1'},{outer:'1.0001'},{inner:'-1'},{stock:Array(101).fill('0.1').join('\n')}];for(const v of invalid)assert.throws(()=>ctx.audit({...base,...v}));
a=ctx.audit({...base,stock:Array(100).fill('0.1').join('\n'),over:''});assert.equal(a.n,100);assert.equal(new Set(a.rows.flatMap(x=>x.pages)).size,400);assert.equal(ctx.csvText(a).trim().split('\n').length,101);
console.log(`PASS: 600 random jobs / ${count} sheets vs enumeration, 12 invalid inputs, 100-sheet boundary, examples and CSV`);
