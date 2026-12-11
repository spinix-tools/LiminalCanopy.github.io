const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const code=fs.readFileSync(__dirname+'/index.html','utf8').match(/<script id="core">([\s\S]*?)<\/script>/)[1];
const {parseGames,policy,tableScore,analyze}=vm.runInNewContext(code+'\n;({parseGames,policy,tableScore,analyze})');
const games=parseGames('1,A,40000,B,40000,C,15000,D,5000\n2,C,35000,D,34000,B,16000,A,15000',100000);
const a=policy(30000,'50000,10000,-10000,-30000','seat'),b={...a,tie:'split'};
const r=analyze(games,a,b,2);assert.equal(r.changed,2);assert.equal(r.totalA,0);assert.equal(r.totalB,0);assert.equal(r.rows.find(x=>x.id==='A').AStatus,'通過');assert.equal(r.rows.find(x=>x.id==='B').BStatus,'通過');
// Independent rank allocation: count strictly higher and equal scores; average the occupied bonuses.
let count=0;for(let i=0;i<4;i++)for(let j=0;j<4;j++)for(let k=0;k<4;k++)for(let l=0;l<4;l++){const raw=[i,j,k,l];const g={round:1,players:raw.map((v,seat)=>({id:'ABCD'[seat],seat,raw:v*100}))};for(const p of [a,b,{base:7,bonus:[17,4,-2,-13],tie:'split'}]){const out=tableScore(g,p);for(const x of out){const above=raw.filter((v,n)=>v>raw[x.seat]||(p.tie==='seat'&&v===raw[x.seat]&&n<x.seat)).length;const n=p.tie==='seat'?1:raw.filter(v=>v===raw[x.seat]).length;let expected=0;for(let q=0;q<n;q++)expected+=p.bonus[above+q]*12/n;assert.equal(x.bonus,expected);assert.equal(x.score,(x.raw-p.base)*12+expected)}assert.equal(out.reduce((s,x)=>s+x.bonus,0),p.bonus.reduce((s,x)=>s+x,0)*12);count++}}
const equal=parseGames('1,A,25000,B,25000,C,25000,D,25000',100000);assert.equal(analyze(equal,b,b,2).rows.filter(x=>x.AStatus==='境界同点').length,4);assert.equal(analyze(equal,a,b,4).changed,0);
let invalid=0;for(const f of [()=>parseGames('',100000),()=>parseGames('1,A,1,A,2,C,3,D,4',10),()=>parseGames('1,A,1,B,2,C,3,D,4',11),()=>parseGames('1,xx,1,B,2,C,3,D,4',10),()=>policy(3,'1,2,3,4','seat'),()=>policy(3,'1,0,-1','split'),()=>analyze(games,a,b,5)]){assert.throws(f);invalid++}
const max=parseGames(Array.from({length:200},(_,i)=>`${i+1},A,25000,B,25000,C,25000,D,25000`).join('\n'),100000);assert.equal(analyze(max,b,b,2).detail.length,800);
console.log(`PASS: ${count} table/policy combinations; 7 invalid; sample, ties, conservation and 200-table boundary`);
