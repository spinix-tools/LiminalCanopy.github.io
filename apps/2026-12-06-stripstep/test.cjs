const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const c={};vm.createContext(c);vm.runInContext(fs.readFileSync(__dirname+'/index.html','utf8').match(/<script id="core">([\s\S]*?)<\/script>/)[1],c);
const sample={base:4,step:1/3,count:6,tick:1,min:2,offset:0,tol:.1};
let r=c.solve(sample);assert.equal(r.cumOK,false);assert.equal(r.indOK,true);assert.ok(Math.abs(r.naiveError-1/3)<1e-8);
assert.equal(c.solve({...sample,min:1,tick:.1}).cumOK,true);assert.throws(()=>c.solve({...sample,tick:0}));assert.throws(()=>c.solve({...sample,count:2.5}));assert.throws(()=>c.solve({...sample,base:600,count:12,step:2}));
// Independent enumeration of allowed integer timer settings; recursively enumerate cumulative totals with memoization.
function oracle(p){const goals=Array.from({length:p.count},(_,i)=>p.base*2**(p.step*i)),cap=Math.ceil((goals.at(-1)*2**p.tol+p.count*Math.abs(p.offset))/p.tick)+2;
 const valid=k=>k*p.tick>=p.min-1e-10&&k*p.tick+p.offset>1e-10;
 const fit=(v,i)=>v>0&&Math.abs(Math.log2(v/goals[i]))<=p.tol+1e-9;
 let reachable=new Set([0]);for(let i=0;i<p.count;i++){let next=new Set();for(let t of reachable)for(let k=1;k<=cap-t;k++)if(valid(k)&&fit((t+k)*p.tick+(i+1)*p.offset,i))next.add(t+k);reachable=next;}
 return [reachable.size>0,goals.every((_,i)=>Array.from({length:cap},(_,j)=>j+1).some(k=>valid(k)&&fit(k*p.tick+p.offset,i)))];}
let seed=20261206;const rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n};
for(let i=0;i<400;i++){let p={base:1+rand(7),step:[.25,1/3,.5,1][rand(4)],count:2+rand(4),tick:[.25,.5,1,2][rand(4)],min:[.5,1,2,3][rand(4)],offset:[-.5,-.25,0,.25,.5][rand(5)],tol:[0,.05,.1,.2,.5][rand(5)]},r=c.solve(p),expected=oracle(p);assert.deepEqual([r.cumOK,r.indOK],expected,JSON.stringify(p));for(let x of r.rows){for(let [s,e] of [[x.cumSet,x.cumEff],[x.indSet,x.indEff]])if(s!==null){assert.ok(s>=p.min-1e-8&&s+p.offset>0);assert.ok(Math.abs(s/p.tick-Math.round(s/p.tick))<1e-8);assert.ok(Math.abs(Math.log2(e/x.goal))<=p.tol+1e-8);}}}
r=c.solve({base:1,step:.5,count:12,tick:.01,min:.01,offset:-.02,tol:.1});assert.equal(r.rows.length,12);assert.equal(r.cumOK,true);console.log('fixed checks, 400 reference cases, max 12 zones: PASS');
