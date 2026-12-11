const fs=require('node:fs'),assert=require('node:assert/strict');
const h=fs.readFileSync(__dirname+'/index.html','utf8');
const {analyze,predict,solveAngle}=new Function(h.match(/<script id="core">([\s\S]*?)<\/script>/)[1]+';return {analyze,predict,solveAngle}')();
const base={r:6,a1:20,p1:43.02,a2:40,p2:15.64,a3:30,p3:25.32,tol:.2,err:.5,targets:[20,25,30,35,40]};
const close=(a,b,t=1e-8)=>assert.ok(Math.abs(a-b)<t,`${a} != ${b}`);
const sample=analyze(base);assert.equal(sample.pass,false);close(sample.residual,.35614513358782673);assert.equal(analyze({...base,p3:24.96}).pass,true);
let seed=710;const rand=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/2**32);
for(let i=0;i<500;i++){const r=2+rand()*12,d=8+rand()*20,w=rand()*3,a1=15+rand()*10,a2=45+rand()*15,a3=30+rand()*8;const p=a=>d/Math.tan(a*Math.PI/180)+r/Math.sin(a*Math.PI/180)-w;const y=analyze({...base,r,a1,a2,a3,p1:p(a1),p2:p(a2),p3:p(a3),targets:[a1,a3,a2]});close(y.model.d,d);close(y.model.w,w);assert.equal(y.pass,true);for(const row of y.rows){close(row.p,p(row.a));assert.ok(row.low<=row.a&&row.high>=row.a);close(p(row.low),row.p+.5);close(p(row.high),row.p-.5);close(solveAngle(y.model,p(row.a)),row.a)}}
for(const change of [{r:0},{a2:22},{a3:20},{err:-1},{targets:[]},{targets:[90]},{p1:0,p2:99},{p1:NaN}])assert.throws(()=>analyze({...base,...change}));
const edge=analyze({...base,targets:[85,5,30,30]});assert.equal(edge.rows.length,3);assert.equal(edge.rows[0].inside,false);assert.equal(edge.rows[2].valid,false);assert.equal(analyze({...base,a3:50}).checkInside,false);assert.equal(analyze({...base,targets:Array.from({length:60},(_,i)=>i+10)}).rows.length,60);
console.log('500 synthetic calibration/inversion cases, 8 invalid cases, sample and boundary checks: PASS');
