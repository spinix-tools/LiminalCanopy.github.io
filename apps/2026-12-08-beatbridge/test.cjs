const assert=require('node:assert/strict'),B=require('./core.js');
let valid=0,invalid=0;
// Independent periodic landing-count oracle and explicit arrival sets.
for(let n=1;n<=4;n++)for(let k=0;k<5**n;k++){
 let x=k,a=[];for(let i=0;i<n;i++){a.push(x%5);x=Math.floor(x/5);}
 const counts=Array(n).fill(0);a.forEach((h,i)=>counts[(i+h)%n]++);
 const ok=counts.every(v=>v===1)&&a.some(Boolean),s=a.join('');
 if(!ok){assert.throws(()=>B.pattern(s));invalid++;continue;}
 const p=B.pattern(s);valid++;
 for(let i=0;i<n;i++){
  const arrivals=[];for(let t=-12;t<0;t++){const h=a[((i+t)%n+n)%n];if(t+h>=0)arrivals.push(t+h);}
  assert.equal(p.states[i],arrivals.reduce((m,v)=>m+2**v,0));assert.equal(arrivals.length,p.balls);
  assert.equal(B.step(p.states[i],a[i]),p.states[(i+1)%n]);
 }
}
// Reference graph: sets of scheduled arrival offsets, not bit arithmetic.
function reference(start,allowed){
 const key=(s,p)=>s.reduce((v,x)=>v+2**x,0)*2+p;
 const s=Array.from({length:9},(_,i)=>i).filter(i=>start&(1<<i));
 const q=[[s,0,0]],seen=new Map([[key(s,0),0]]);
 for(let i=0;i<q.length;i++){
  const [a,p,d]=q[i];for(const h of allowed){const now=a.includes(0);if(h===0?now:!now||a.includes(h))continue;
   const next=a.filter(x=>x>0);if(h)next.push(h);const b=next.map(x=>x-1).sort((x,y)=>x-y),k=key(b,1-p);
   if(!seen.has(k)){seen.set(k,d+1);q.push([b,1-p,d+1]);}
  }
 }return seen;
}
let comparisons=0,graphs=0;for(let m=1;m<512;m+=7)for(const a of [[0,1,2,3,4,5,6,7,8,9],[0,2,3,5],[1,4,7],[0],[9]]){
 const t=B.search(m,a),r=reference(m,a);graphs++;
 for(let k=0;k<1024;k++){assert.equal(t.dist[k],r.get(k)??-1);comparisons++;}
 for(let k=0;k<1024;k++)if(t.dist[k]>=0){const path=B.route(t,k>>1,k&1?'opposite':'same');assert.equal(path.throws.length,t.dist[k]);assert.equal(path.states.at(-1),k>>1);assert.equal(path.states[0],m);path.throws.forEach((h,i)=>{assert(a.includes(h));assert.equal(B.step(path.states[i],h),path.states[i+1]);});}
}
assert.deepEqual(B.solve('3','51','01234','any').matrix[0].map(r=>r?.throws??null),[[4],null]);
assert.deepEqual(B.solve('3','51','01234','same').matrix[0][0].throws,[3,4]);
assert.equal(B.solve('3','3','3','any').matrix[0][0].throws.length,0);
assert.equal(B.solve('3','3','3','opposite').matrix[0][0].throws.length,1);
assert.throws(()=>B.solve('3','4','0123','any'));assert.throws(()=>B.solve('3','51','x','any'));
console.log({valid,invalid,graphs,comparisons,fixed:6});
