const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const src=fs.readFileSync(__dirname+'/index.html','utf8').match(/<script>([\s\S]*?)<\/script>/)[1];
vm.runInNewContext(src+`
let count=0;const check=(x,m)=>{assert.ok(x,m);count++};
const p=i=>position(presets[i][2]);
const a=i=>assess(p(i));
check(a(0).best===2,'order max');check(a(0).rows.find(m=>m.die===2).ok,'small entry');check(!a(0).rows.find(m=>m.die===5).ok,'big entry trap');
check(a(1).best===1,'one die');check(a(1).rows.find(m=>m.die===5).ok&&!a(1).rows.find(m=>m.die===2).ok,'higher required');
check(a(2).best===2,'doubles blocked');check(p(2).d.length===4,'double expansion');
const hit=a(3).rows.find(m=>m.t===6);check(play(p(3),hit).hits===1&&play(p(3),hit).b[6]===0,'hit');
check(a(4).rows.some(m=>m.f===3&&m.die===6&&m.t===0),'oversize');check(!a(4).rows.some(m=>m.f===2&&m.die===6),'oversize denied');check(a(5).best===0,'pass');
for(const raw of [{own:{1:16},opp:{},bar:0,dice:[1,2]},{own:{1:1},opp:{1:1},bar:0,dice:[1,2]},{own:{},opp:{},bar:0,dice:[0,2]}]){let bad=false;try{position(raw)}catch{bad=true}check(bad,'reject invalid')}
for(let i=0;i<presets.length;i++){const s=p(i),r=assess(s);for(const m of r.rows){const t=play(s,m);check(t.a.reduce((a,b)=>a+b,t.bar+t.off)===15,'conserve');check(t.d.length===s.d.length-1,'die consumed');check(t.a.every((x,j)=>!x||!t.b[j]),'no overlap');if(m.ok)check(maximum(t)===r.best-1,'optimal continuation')}}
console.log(count+' assertions passed');`,{assert,console});
