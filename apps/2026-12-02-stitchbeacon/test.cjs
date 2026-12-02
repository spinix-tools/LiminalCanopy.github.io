const assert=require('node:assert/strict'), fs=require('node:fs');
const {parseGrid,solve}=new Function(fs.readFileSync(__dirname+'/index.html','utf8').match(/<script id="core">([\s\S]*?)<\/script>/)[1]+';return {parseGrid,solve}')();
let seed=381;function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}
function reference(chart,obs,tol){let all=[];for(let r=0;r+obs.length<=chart.length;r++)for(let c=0;c+obs[0].length<=chart[0].length;c++){const patch=chart.slice(r,r+obs.length).map(s=>s.slice(c,c+obs[0].length)).join('');const d=[...obs.join('')].filter((v,i)=>v!=='?'&&v!==patch[i]).length;all.push({r,c,d});}return all.sort((a,b)=>a.d-b.d||a.r-b.r||a.c-b.c);}
let checks=0;
for(let i=0;i<300;i++){
 const H=3+rand(6),W=3+rand(6),h=1+rand(H),w=1+rand(W),chart=Array.from({length:H},()=>Array.from({length:W},()=>'AB.C'[rand(4)]).join(''));
 const obs=Array.from({length:h},()=>Array.from({length:w},()=>'ABC??'[rand(5)]).join(''));obs[0]='A'+obs[0].slice(1);const t=rand(4),actual=solve(chart,obs,t),all=reference(chart,obs,t);
 assert.deepEqual(actual.candidates,all.filter(p=>p.d<=t));assert.equal(actual.min,all[0].d);
 if(actual.candidates.length>1){let options=[];for(let y=0;y<h;y++)for(let x=0;x<w;x++)if(obs[y][x]==='?'){const counts={};for(const sym of actual.symbols){const p=obs.slice();p[y]=p[y].slice(0,x)+sym+p[y].slice(x+1);counts[sym]=reference(chart,p,t).filter(v=>v.d<=t).length;checks++;}options.push({y,x,worst:Math.max(...Object.values(counts)),counts});}options.sort((a,b)=>a.worst-b.worst||a.y-b.y||a.x-b.x);assert.deepEqual(actual.next,options[0]??null);}
}
for(const [s,n,o] of [['A\nBB',80,false],['?',80,false],['A!',9,true],['',9,true],['A'.repeat(81),80,false]])assert.throws(()=>parseGrid(s,n,o));
assert.throws(()=>solve(['A'],['?'],0));assert.throws(()=>solve(['A'],['AA'],0));assert.throws(()=>solve(['A'],['A'],4));
assert.equal(solve(Array(80).fill('A'.repeat(80)),['A????????'],0).candidates.length,5760);
console.log(`300 reference cases; ${checks} next-cell answer recounts; 8 invalid cases; max grid PASS`);
