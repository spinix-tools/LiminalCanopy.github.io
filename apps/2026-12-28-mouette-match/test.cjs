const fs=require('node:fs'),assert=require('node:assert/strict'),vm=require('node:vm');const code=fs.readFileSync(__dirname+'/index.html','utf8').match(/<script id="core">([\s\S]*?)<\/script>/)[1];const box={module:{exports:{}}};vm.runInNewContext(code,box);const {parse,choose,compare}=box.module.exports;let count=0;function test(f){f();count++}
function score(xs,t){return xs.length?[Math.max(...xs.map(x=>x.age))-Math.min(...xs.map(x=>x.age)),xs.reduce((s,x)=>s+Math.abs(x.age-t),0)]:[0,0]}
function brute(gs,t){let best=[Infinity,Infinity];function visit(i,p){if(i===gs.length){const z=score(p,t);if(z[0]<best[0]||z[0]===best[0]&&z[1]<best[1])best=z;return}if(!gs[i].length)visit(i+1,p);else for(const x of gs[i])visit(i+1,[...p,x])}visit(0,[]);return best}
for(let mask=0;mask<4096;mask++){const gs=Array.from({length:3},(_,i)=>Array.from({length:4},(_,j)=>({age:j,id:i})).filter((x,j)=>mask&(1<<(i*4+j))));for(const t of [0,2,4])test(()=>{const got=choose(gs,t);assert.equal(got.length,gs.filter(x=>x.length).length);assert.deepEqual(score(got,t),brute(gs,t))})}
const p=(s,l,a='5,30,60',t='3',w='2')=>parse(s,l,a,t,w);
test(()=>{const r=compare(p('A,0\nB,2','A,4,5\nA,7,4\nB,9,3\nA,60,0\nB,62,1'));assert.equal(r.rows[0].width,0);assert.equal(r.rows[0].picks[0].age,7);assert.equal(r.rows[1].status,'missing');assert.equal(r.rows[2].picks[0].rating,0);assert.equal(r.audit[0].status,'alternate')});
test(()=>assert.equal(compare(p('A,0\nB,0','A,2,1\nB,8,2')).rows[0].status,'wide'));
test(()=>assert.equal(compare(p('A,0','A,5,1')).rows[0].status,'single'));
test(()=>assert.equal(compare(p('A,0','A,20,1')).audit[0].status,'outside'));
for(const args of [['A,0\nA,1',''],['A,0','B,5,1'],['A,5','A,4,1'],['A,0','A,5,6'],['A,0','A,5,1\nA,5,2'],['A,0','','5,11'],['A,0','','5,5','0'],['A,0','','5','-1'],['A,0','','5','3',''],['',''],['A,0','A,5,1,2'],['<x>,0',''],['A,0','A,5.1,1']])test(()=>assert.throws(()=>p(...args)));
test(()=>{const samples=Array.from({length:20},(_,i)=>'S'+i+',0').join('\n'),logs=Array.from({length:500},(_,i)=>'S'+(i%20)+','+Math.floor(i/20)+',1').join('\n');const r=compare(p(samples,logs,'12','12','0'));assert.equal(r.rows[0].picks.length,20);assert.equal(r.rows[0].width,0)});
console.log(count+' cases passed');
