const fs=require('node:fs'),assert=require('node:assert/strict');
const html=fs.readFileSync(__dirname+'/index.html','utf8');const {integer,parseActions,next,solve}=new Function(html.match(/<script id="core">([\s\S]*?)<\/script>/)[1]+';return {integer,parseActions,next,solve}')();
const a=parseActions('A,0:10 7:40 8:50\nB,0:10 3:90\nC,0:20 4:80');const x=solve(a,2);assert.ok(Math.abs(x.V[2][43][0]-.8)<1e-12);assert.deepEqual(x.best(2,43,0),['C']);assert.deepEqual(x.best(1,43,0),['A']);assert.equal(next(49,2,2).s,25);assert.equal(next(43,2,0).end,'out');assert.equal(next(43,2,7).end,'win');assert.equal(next(43,2,3).m,0);
for(const bad of ['', 'A,0:20','A,13:100','A,1:50 1:50','A,1:100\nA,2:100','A,1:0 2:100'])assert.throws(()=>parseActions(bad));assert.throws(()=>integer('',0,49));assert.throws(()=>integer(50,0,49));
let seed=123456;function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
// Independent recursion without memoization or calls to next()/solve().
function brute(a,n,s,m){if(s===50)return 1;if(m===3||!n)return 0;return Math.max(...a.map(row=>row.outcomes.reduce((v,o)=>{let t=s+o.k;return v+o.p*brute(a,n-1,t>50?25:t,o.k?0:m+1)},0)))}
for(let i=0;i<300;i++){let a=Array.from({length:3},(_,j)=>{let p=(1+rand(99))/100;return {name:String(j),outcomes:[{k:0,p},{k:1+rand(12),p:1-p}]}}),h=1+rand(4),s=rand(50),m=rand(3),x=solve(a,h);assert.ok(Math.abs(x.V[h][s][m]-brute(a,h,s,m))<1e-12);assert.ok(x.V[h][s][m]>=0&&x.V[h][s][m]<=1+1e-12)}
const tiny=solve(parseActions('A,0:99 5:1'),10);assert.ok(Math.abs(tiny.V[10][0][0]-1e-20)<1e-32);assert.deepEqual(tiny.best(10,0,0),['A']);
const max=solve(Array.from({length:12},(_,i)=>({name:String(i),outcomes:[{k:0,p:.5},{k:i+1,p:.5}]})),12);assert.ok(max.V[12][0][0]>0);console.log('300 recursive reference cases, sample, 8 invalid inputs, transition and maximum boundary: PASS');
