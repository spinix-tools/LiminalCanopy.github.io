const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const html=fs.readFileSync(__dirname+'/index.html','utf8');const solve=vm.runInNewContext(html.match(/<script id="core">([\s\S]*?)<\/script>/)[1]+'\nsolve');
assert.equal(solve('A,N\nB,?','A,B,opposite').rows[1].pole,'S');
assert.equal(solve('A,N\nB,N','A,B,opposite').witness.length,3);
assert.equal(solve('A,?','A,A,opposite').witness.length,1);
assert.equal(solve('A,?\nB,?','').free,2);
assert.throws(()=>solve('A,?\nA,N',''));
assert.throws(()=>solve('A,?','A,B,same'));
let seed=123456;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed/4294967296*n);}
for(let trial=0;trial<1000;trial++){
 const n=1+rnd(8),fixed=Array.from({length:n},()=>rnd(3)-1),edges=Array.from({length:rnd(15)},()=>[rnd(n),rnd(n),rnd(2)]);
 const p=fixed.map((v,i)=>'P'+i+','+['?','N','S'][v+1]).join('\n'),l=edges.map(([a,b,k])=>`P${a},P${b},${k?'opposite':'same'}`).join('\n');
 const valid=m=>fixed.every((v,i)=>v<0||v===((m>>i)&1))&&edges.every(([a,b,k])=>(((m>>a)^(m>>b))&1)===k);
 let count=0;for(let m=0;m<1<<n;m++)if(valid(m))count++;
 const r=solve(p,l);assert.equal(r.ok,count>0);if(r.ok){assert.equal(count,2**r.free);assert.ok(valid(r.rows.reduce((m,x,i)=>m|(Number(x.pole==='S')<<i),0)));}else{const ids=r.witness.map(x=>x.match(/^(接続面|関係) (\d+)行/));const fp=ids.filter(x=>x[1]==='接続面').map(x=>Number(x[2])-1),ep=ids.filter(x=>x[1]==='関係').map(x=>Number(x[2])-1);for(let m=0;m<1<<n;m++)assert.ok(!fp.every(i=>fixed[i]===((m>>i)&1))||!ep.every(i=>{const[a,b,k]=edges[i];return (((m>>a)^(m>>b))&1)===k;}));}
}
const large=solve(Array.from({length:200},(_,i)=>'P'+i+',?').join('\n'),Array.from({length:500},(_,i)=>`P${i%200},P${(i+1)%200},opposite`).join('\n'));assert.equal(large.ok,true);assert.equal(large.free,1);
console.log('PASS: 6 fixed, 1000 exhaustive cross-checks including contradiction witnesses, 200 ports/500 relations');
