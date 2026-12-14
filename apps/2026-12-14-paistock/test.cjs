const assert=require('node:assert/strict');
const {types,target,plan,total}=require('./core.js');
const at=id=>types.findIndex(t=>t.id===id),blank=()=>types.map(()=>0);
assert.equal(types.length,37);assert.equal(new Set(types.map(t=>t.id)).size,37);
for(let m=0;m<=4;m++)for(let p=0;p<=4;p++)for(let s=0;s<=4;s++)assert.equal(total(target('4',[m,p,s])),136);
for(let p=0;p<=4;p++)for(let s=0;s<=4;s++)assert.equal(total(target('3',[0,p,s])),108);
let goals=[target('4',[1,1,1]),target('4',[1,1,1])],a=goals[0].slice(),b=goals[1].slice(),s=blank();
a[at('1m')]--;a[at('2m')]++;b[at('2m')]--;b[at('1m')]++;a[at('rp')]--;a[at('5p')]++;b[at('9s')]--;b[at('東')]++;s[at('rp')]=1;
const n=x=>total(x.map(v=>v.count));let r=plan(goals,[a,b,s],true);
assert.deepEqual(r.totals,[136,136,1]);assert.deepEqual(r.knownShort,[2,2]);assert.equal(n(r.moves),3);assert.equal(n(r.purchases),1);assert.equal(r.purchases[0].tile,'9s');assert.equal(n(plan(goals,[a,b,s],false).purchases),4);
let u=s.slice();u[0]=null;r=plan(goals,[a,b,u],true);assert.equal(r.unknown,1);assert.equal(r.final,null);assert.deepEqual(r.purchases,[]);
let cases=0;for(let g0=0;g0<=4;g0++)for(let g1=0;g1<=4;g1++)for(let c0=0;c0<=5;c0++)for(let c1=0;c1<=5;c1++)for(let c2=0;c2<=3;c2++){
 let g=[blank(),blank()],c=[blank(),blank(),blank()];g[0][0]=g0;g[1][0]=g1;c[0][0]=c0;c[1][0]=c1;c[2][0]=c2;
 // Independent enumeration of possible final allocations of all original tiles, with purchases added only for residual deficits.
 let best=Infinity;for(let x=0;x<=c0+c1+c2;x++)for(let y=0;y<=c0+c1+c2-x;y++)best=Math.min(best,Math.max(0,g0-x)+Math.max(0,g1-y));
 const p=plan(g,c,true);assert.equal(n(p.purchases),best);assert.ok(p.final[0][0]>=g0&&p.final[1][0]>=g1);assert.equal(p.final[0][0]+p.final[1][0]+p.final[2][0],c0+c1+c2+best);assert.ok(p.final[2][0]>=0);cases++;
}
for(const bad of [-1,1000,1.2,NaN,'4']){let v=s.slice();v[0]=bad;assert.throws(()=>plan(goals,[a,b,v],true));}assert.throws(()=>target('3',[1,0,0]));assert.throws(()=>target('4',[5,0,0]));assert.throws(()=>plan(goals,[a,b,s],1));
console.log(`PASS: 150 target profiles, sample/unknown/compatibility, ${cases} independent allocation cases, 8 invalid cases`);
