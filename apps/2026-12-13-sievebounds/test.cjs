const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const c=vm.createContext({});vm.runInContext(fs.readFileSync(__dirname+'/index.html','utf8').split('<script id="core">')[1].split('</script>')[0],c);
const {parseSample,bounds,compare,percent}=c;
const a=parseSample('20','300,800','2,14,3.8'),b=parseSample('20','400,700,1000','3,10,5,1.8');
const x=bounds(a,300,800),y=bounds(b,300,800);assert.equal(x.min,1400);assert.equal(x.max,1420);assert.equal(y.min,1000);assert.equal(y.max,1820);assert.equal(compare(x,y,a.t,b.t).verdict,'順序は確定できない');
// Independent discrete enumeration: integer particle sizes 0..6; each unit mass can independently occupy any size in its observed bin. For missing units, all sizes are possible.
let count=0;for(let m0=0;m0<=2;m0++)for(let m1=0;m1<=2;m1++)for(let m2=0;m2<=2;m2++)for(let loss=0;loss<=2;loss++){
 const t=m0+m1+m2+loss;if(!t)continue;const s={t,c:[2,4],w:[m0,m1,m2]};for(let l=0;l<6;l++)for(let h=l+1;h<=6;h++){
  let possible=new Set([0]);for(const [mass,sizes] of [[m0,[0,1]],[m1,[2,3]],[m2,[4,5,6]],[loss,[0,1,2,3,4,5,6]]])for(let j=0;j<mass;j++){const next=new Set();for(const q of possible)for(const k of sizes)next.add(q+Number(k>=l&&k<h));possible=next}
  const r=bounds(s,l,h);assert.equal(r.min,Math.min(...possible));assert.equal(r.max,Math.max(...possible));count++;
 }}
let pairs=0;for(let ta=1;ta<=5;ta++)for(let tb=1;tb<=5;tb++)for(let l=0;l<=ta;l++)for(let h=l;h<=ta;h++)for(let p=0;p<=tb;p++)for(let q=p;q<=tb;q++){
 const actual=compare({min:l,max:h},{min:p,max:q},ta,tb),v=[];for(let i=l;i<=h;i++)for(let j=p;j<=q;j++)v.push(i*tb-j*ta);assert.equal(actual.low,Math.min(...v));assert.equal(actual.high,Math.max(...v));assert.equal(actual.verdict,v.every(k=>k>0)?'A が必ず多い':v.every(k=>k<0)?'B が必ず多い':v.every(k=>k===0)?'必ず同率':'順序は確定できない');pairs++}
const invalid=[['0','300','0,0'],['1','300','1,1'],['1','300,200','0,0,1'],['1','300,300','0,0,1'],['1','300','1'],['1.001','300','0,0'],['1','0','0,1'],['1','300','-1,1'],['1','300','0,NaN']];for(const args of invalid)assert.throws(()=>parseSample(...args));assert.throws(()=>bounds(a,800,300));assert.equal(percent(-1,3),'-33.4');assert.equal(percent(-1,3,true),'-33.3');
console.log(`OK: ${count} independent bounds, ${pairs} independent differences, ${invalid.length+1} invalid cases; fixed sample and rounding passed`);
