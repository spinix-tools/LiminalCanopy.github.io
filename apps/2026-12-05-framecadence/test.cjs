const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const c=vm.createContext({});vm.runInContext(fs.readFileSync(__dirname+'/index.html','utf8').split('<script id="engine">')[1].split('</script>')[0],c);const convert=c.convert,parse=c.parseHolds;
let r=convert(Array(12).fill(2),'24','30');assert.equal(r.independent.total,36);assert.equal(r.cumulative.total,30);assert.equal(r.preserved.total,30);assert.equal(r.preserved.maxMs,1000/60);
r=convert(Array(8).fill(1),'60','24');assert.equal(r.total,3);assert.equal(r.preserved,null);assert.equal(r.extraFrames,5);
r=convert([1,1,8],'60','24');assert.ok(r.preserved.holds.every(x=>x>=1));
for(const s of ['', '0','-1','1.5','10001','a'])assert.throws(()=>parse(s));
let seed=42;const rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
const rr={'12':[12,1],'24':[24,1],'30':[30,1],'23.976':[24000,1001],'29.97':[30000,1001]};const keys=Object.keys(rr);
for(let k=0;k<400;k++){const a=Array.from({length:1+rand(5)},()=>1+rand(3)),s=keys[rand(keys.length)],t=keys[rand(keys.length)], [sn,sd]=rr[s],[tn,td]=rr[t],p=sd*tn,q=sn*td;let acc=0;const ideal=a.map(h=>(acc+=h)*p);const total=Math.floor(ideal.at(-1)/q+0.5);r=convert(a,s,t);assert.equal(r.total,total);assert.equal(r.cumulative.total,total);if(total<a.length){assert.equal(r.preserved,null);continue}let best=Infinity;function visit(i,prev,max){if(i===a.length-1){best=Math.min(best,Math.max(max,Math.abs(total*q-ideal[i])));return}for(let end=prev+1;end<=total-(a.length-i-1);end++)visit(i+1,end,Math.max(max,Math.abs(end*q-ideal[i])))}visit(0,0,0);assert.equal(r.preserved.maxNumerator,best);assert.equal(r.preserved.total,total);assert.ok(r.preserved.holds.every(x=>x>=1))}
r=convert(Array(500).fill(10000),'23.976','59.94');assert.equal(r.total,12500000);assert.equal(r.preserved.maxNumerator,0);console.log('PASS: 400 exhaustive comparisons, fixed cases, 6 invalid inputs, 500-row limit');
