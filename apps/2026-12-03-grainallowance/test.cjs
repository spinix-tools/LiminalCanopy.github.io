const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const ctx={module:{exports:{}}};vm.runInNewContext(fs.readFileSync(__dirname+'/index.html','utf8').split('<script id="core">')[1].split('</script>')[0],ctx);const G=ctx.module.exports;
const base={width:800,current:8,dry:6,wet:12,coef:.3,preferred:400,lo:0,hi:800,points:[[100,6,3],[400,2,2],[700,1,4]]};const near=(a,b,t=1e-8)=>assert.ok(Math.abs(a-b)<=t,`${a} != ${b}`);
let r=G.solve(base);assert.ok(r.feasible);near(r.range[0],1600/3);near(r.range[1],1700/3);near(r.anchor,1600/3);near(r.maxBefore,.8);near(r.maxAfter,0);near(r.widthDry,795.2);near(r.widthWet,809.6);
r=G.solve({...base,points:[[0,0,0],[800,0,0]]});assert.ok(!r.feasible);near(r.anchor,400);near(r.extra,4.8);
r=G.solve({...base,coef:0});assert.ok(r.feasible);near(r.anchor,400);
r=G.solve({...base,dry:8,wet:8});assert.ok(r.feasible);near(r.anchor,400);
r=G.solve({...base,lo:100,hi:100});near(r.anchor,100);assert.ok(!r.feasible);
for(const bad of [{width:0},{dry:5},{wet:15},{current:20},{coef:-1},{lo:900},{points:[]},{points:[[900,1,1]]},{points:[[100,-1,0]]}])assert.throws(()=>G.solve({...base,...bad}));for(const bad of ['','1,2','1,2,','1,2,NaN','<b>,2,3'])assert.throws(()=>G.parse(bad));
let seed=123456;const rand=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/2**32);
// independent exact minimax: upper envelope of all affine shortage lines; its min occurs at an endpoint or intersection.
for(let t=0;t<300;t++){const width=100+rand()*900,lo=rand()*width*.4,hi=width-rand()*width*.4,preferred=rand()*width,dry=6,current=6+rand()*8,wet=14,coef=rand()*.6,points=Array.from({length:1+Math.floor(rand()*8)},()=>[rand()*width,rand()*5,rand()*5]);const o={width,lo,hi,preferred,dry,current,wet,coef,points},q=G.solve(o);const lines=[[0,0]],d=coef/100*(current-dry),w=coef/100*(wet-current);for(const [x,L,R] of points)lines.push([-d,d*x-L],[w,-w*x-L],[-w,w*x-R],[d,-d*x-R]);const f=a=>Math.max(...lines.map(([m,b])=>m*a+b));const xs=[lo,hi];for(let i=0;i<lines.length;i++)for(let j=0;j<i;j++){const [m,b]=lines[i],[n,c]=lines[j];if(m===n)continue;const x=(c-b)/(m-n);if(x>=lo&&x<=hi)xs.push(x);}const opt=Math.min(...xs.map(f));near(q.maxAfter,opt);near(q.extra,opt);assert.ok(q.anchor>=lo-1e-8&&q.anchor<=hi+1e-8);assert.equal(q.feasible,opt<=1e-9);near(q.maxAfter,f(q.anchor));if(q.feasible){near(q.anchor,Math.max(q.range[0],Math.min(q.range[1],preferred)));near(f(q.range[0]),0);near(f(q.range[1]),0);}}
console.log('PASS: 300 independent affine-envelope checks, 5 fixed cases, 14 invalid inputs');
