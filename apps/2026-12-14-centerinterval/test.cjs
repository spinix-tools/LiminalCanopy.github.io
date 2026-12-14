const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const src=fs.readFileSync(__dirname+'/index.html','utf8').match(/<script id="core">([\s\S]*?)<\/script>/)[1];
const C=vm.runInNewContext(src+'\nCore');let count=0;
// Independent exhaustive enumeration of every integer width in small intervals.
for(let a=1;a<=8;a++)for(let b=1;b<=8;b++)for(let ea=0;ea<=2;ea++)for(let eb=0;eb<=2;eb++)for(const t of [5000,5500,6000,7500,10000]){
 if(Math.max(0,a-ea)+Math.max(0,b-eb)===0)continue;
 let vals=[];for(let x=Math.max(0,a-ea);x<=a+ea;x++)for(let y=Math.max(0,b-eb);y<=b+eb;y++)vals.push(100*x/(x+y));
 const lo=Math.min(...vals),hi=Math.max(...vals),lim=t/100,expected=lo>=100-lim-1e-10&&hi<=lim+1e-10?'inside':hi<100-lim-1e-10||lo>lim+1e-10?'outside':'uncertain';
 const r=C.axis(a,b,ea,eb,t);assert.ok(Math.abs(r.lo-lo)<1e-10);assert.ok(Math.abs(r.hi-hi)<1e-10);assert.equal(r.status,expected);count++;
}
assert.equal(C.axis(220,180,10,10,5500).status,'uncertain');assert.equal(C.axis(220,180,0,0,5500).status,'inside');assert.equal(C.axis(300,100,10,10,5500).status,'outside');assert.equal(C.overall(['inside','uncertain','outside']),'outside');assert.equal(C.overall(['inside','uncertain']),'uncertain');assert.equal(C.overall(['inside','inside']),'inside');assert.equal(C.num('1.01'),101);
for(const x of ['', '-1','1e2','1.001','10000.01','NaN'])assert.throws(()=>C.num(x));assert.throws(()=>C.axis(1,1,1,1,5500));assert.throws(()=>C.axis(1,1,0,0,4900));
console.log(`${count} exhaustive cases; 7 fixed checks; 8 invalid checks passed`);
