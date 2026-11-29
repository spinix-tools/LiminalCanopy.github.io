const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const C=vm.runInNewContext(fs.readFileSync(__dirname+'/index.html','utf8').split('<script id="core">')[1].split('</script>')[0]+'\nCore');
const A=C.example(false),B=C.example(true);
assert.equal(C.analyze(A,'both').estimable,0);assert.equal(C.analyze(B,'both').estimable,3);assert.equal(C.analyze(A,'none').estimable,3);assert.equal(C.analyze(A,'row').estimable,3);assert.equal(C.analyze(A,'edge').estimable,0);assert.equal(C.analyze(B,'edge').estimable,3);
assert.throws(()=>C.parse('A B'));assert.throws(()=>C.parse(C.format(A).replace('A','<x>')));assert.throws(()=>C.search(A,'both',-1));assert.throws(()=>C.analyze(A,'invalid'));
const a=A.slice();for(let i=0;i<96;i+=7)a[i]='-';const p=C.search(a,'both',2026),q=C.search(a,'both',2026);assert.equal(JSON.stringify(p),JSON.stringify(q));assert.equal(p.best.grid.slice().sort().join(),a.slice().sort().join());assert.ok(a.every((v,i)=>(v==='-')===(p.best.grid[i]==='-')));assert.ok(p.best.estimable>=p.before.estimable);
const edgeOnly=Array.from({length:96},(_,i)=>C.edge(i)?'A':'B');assert.equal(C.analyze(edgeOnly,'both').estimable,1);assert.equal(C.analyze(edgeOnly,'edge').estimable,0);
console.log('16 fixed assertions passed');
let s=98765;const rand=()=>((s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296);const out=[];
for(let i=0;i<300;i++){const k=2+Math.floor(rand()*7),kind=i%5;let g=Array.from({length:96},(_,j)=>rand()<0.25?'-':String.fromCharCode(65+(kind===0?Math.floor(j/12)%k:kind===1?(j%12)%k:kind===2?Number(C.edge(j)):Math.floor(rand()*k))));if(new Set(g.filter(x=>x!=='-')).size<2){g[0]='A';g[1]='B'}out.push(C.analyze(g,['none','row','col','both','edge'][Math.floor(rand()*5)]))}
if(process.argv.includes('--cases'))console.log(JSON.stringify(out));
