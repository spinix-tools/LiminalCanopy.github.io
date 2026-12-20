const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const ctx={module:{exports:{}}};vm.runInNewContext(fs.readFileSync(__dirname+'/index.html','utf8').split('<script>')[1].split('</script>')[0],ctx);const {analyze}=ctx.module.exports;
const csv=a=>a.map(r=>r.map(x=>x===null?'-':x).join(',')).join('\n');
let seed=20261221;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
for(let z=0;z<500;z++){
 const n=2+rnd(7),seq=Array.from({length:1+rnd(150)},()=>rnd(n));
 const a=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>i===j?0:rnd(5)===0?null:rnd(1001)));
 const b=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>i===j?0:rnd(3)===0?null:rnd(1001)));
 const expected={count:0,knownA:0,knownB:0,compared:0,totalA:0,totalB:0,delta:0};const counts=Array.from({length:n},()=>Array(n).fill(0));
 for(let k=1;k<seq.length;k++){let i=seq[k-1],j=seq[k];if(i===j)continue;counts[i][j]++;expected.count++;let x=a[i][j],y=b[i][j]??x;if(x!==null){expected.knownA++;expected.totalA+=x}if(y!==null){expected.knownB++;expected.totalB+=y}if(x!==null&&y!==null){expected.compared++;expected.delta+=x-y}}
 for(const [mode,input] of [['sequence',seq.join(' ')],['counts',csv(counts)]]){const r=analyze(n,mode,input,csv(a),csv(b));for(const k in expected)assert.equal(r[k],expected[k]);assert.equal(JSON.stringify(r.counts),JSON.stringify(counts));}
}
let a='0,450\n120,0',b='0,300\n100,0';const run=(seq,x=a,y=b)=>analyze(2,'sequence',seq,x,y);
assert.equal(run('0 1 0').delta,170);assert.equal(run('T0 T0 T1 T1').count,1);assert.equal(run('0').count,0);assert.equal(run('0 1','0,-\n120,0').compared,0);assert.equal(run('0 1','0,-\n120,0').knownB,1);assert.equal(run('0 1',a,'0,0\n-,0').delta,450);assert.equal(run('0 1',a,'0,500\n-,0').delta,-50);
for(const bad of ['', '0 2','0 -1','0 1.5','0 T','0 1,'])assert.throws(()=>run(bad));assert.throws(()=>run('0 1','0,\n120,0'));assert.throws(()=>run('0 1','1,450\n120,0'));assert.throws(()=>run('0 1','0,450'));assert.throws(()=>analyze(2,'counts','0,100000\n1,0',a,b));assert.equal(analyze(2,'counts','0,100000\n0,0',a,b).count,100000);assert.throws(()=>run(Array(100001).fill(0).join(' ')));assert.equal(run(Array(100000).fill(0).join(' ')).count,0);
console.log('PASS: 500 generated scenarios × 2 input modes; 20 fixed/boundary assertions.');
