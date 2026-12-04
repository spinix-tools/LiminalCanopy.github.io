const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const html=fs.readFileSync(__dirname+'/index.html','utf8');
const ctx=vm.createContext({});
vm.runInContext(html.match(/<script id="core">([\s\S]*?)<\/script>/)[1]+'\nthis.api={mod,integer,parse,advance,options,plan,sequential}',ctx);
const {plan,sequential,parse,integer}=ctx.api;
const D=(len,phase)=>({len,phase});
let sample=[D(250,0),D(250,32),D(250,0),D(250,32)],stock=[D(520,0),D(520,32)],fresh=D(1000,0);
assert.equal(plan(sample,stock,fresh,64).bought,0);
assert.equal(sequential(sample,stock,fresh,64).bought,1);
assert.equal(plan([D(10,2)],[],D(10,0),3),null);
assert.equal(plan([D(10,2)],[D(10,2)],D(1,0),3).bought,0);
for(const f of [()=>parse('2,4',10,4),()=>parse('2,-1',10,4),()=>parse('2,1,3',10,4),()=>parse('',10,4),()=>integer('1.5',1,10),()=>integer('',1,10)])assert.throws(f);
function reference(ds,ss,f,r){
  // Enumerate each permutation of cut assignments, independent of subset DP.
  for(let k=0;k<=ds.length;k++){
    let rolls=[...ss,...Array(k).fill(f)],pos=rolls.map(()=>0);
    function visit(mask){
      if(mask===(1<<ds.length)-1)return true;
      for(let i=0;i<ds.length;i++)if(!(mask&(1<<i)))for(let j=0;j<rolls.length;j++){
        let at=pos[j];while((rolls[j].phase+at)%r!==ds[i].phase)at++;
        if(at+ds[i].len>rolls[j].len)continue;
        let old=pos[j];pos[j]=at+ds[i].len;
        if(visit(mask|(1<<i)))return true;pos[j]=old;
      }
      return false;
    }
    if(visit(0))return k;
  }return null;
}
function verify(p,ds,ss,f,r){if(!p)return;let seen=[];for(const o of p.rolls){let orig=o.kind==='stock'?ss[o.index-1]:f;assert.equal(o.len,orig.len);assert.equal(o.phase,orig.phase);let pos=0;for(const c of o.cuts){assert.equal(c.start,pos+c.gap);assert.ok(c.gap>=0&&c.gap<r);assert.equal(c.end-c.start,ds[c.drop-1].len);assert.equal((o.phase+c.start)%r,ds[c.drop-1].phase);assert.ok(c.end<=o.len);pos=c.end;seen.push(c.drop)}}assert.equal(seen.sort((a,b)=>a-b).join(','),ds.map((_,i)=>i+1).join(','));assert.equal(p.rolls.filter(o=>o.kind==='new').length,p.bought)}
let seed=1729;const rnd=n=>(seed=(Math.imul(seed,1664525)+1013904223)>>>0)%n;
for(let t=0;t<150;t++){let r=1+rnd(5),ds=Array.from({length:1+rnd(4)},()=>D(1+rnd(9),rnd(r))),ss=Array.from({length:rnd(3)},()=>D(1+rnd(12),rnd(r))),f=D(1+rnd(12),rnd(r)),p=plan(ds,ss,f,r);assert.equal(p?.bought??null,reference(ds,ss,f,r));verify(p,ds,ss,f,r)}
let ds=Array.from({length:10},(_,i)=>D(250,i%2*32)),ss=Array.from({length:8},(_,i)=>D(520,i%2*32));let big=plan(ds,ss,fresh,64);assert.equal(big.bought,0);verify(big,ds,ss,fresh,64);
console.log('PASS: 150 independent exhaustive cases, 4 fixed, 6 invalid, maximum 10 drops / 8 stock');
