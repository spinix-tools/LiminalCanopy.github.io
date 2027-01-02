const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const ctx=vm.createContext({});vm.runInContext(fs.readFileSync(__dirname+'/index.html','utf8').match(/<script id="core">([\s\S]*?)<\/script>/)[1],ctx);
const solve=s=>vm.runInContext(`solve(${JSON.stringify(s)})`,ctx);
let seed=7281;const rand=n=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)%n);
function near(a,b){assert.ok(Math.abs(a-b)<1e-7,`${a} != ${b}`)}
function check(s){const r=solve(s);near(r.roots[0],0);near(r.roots.at(-1),0);let realized=0;for(let i=0;i<r.edges.length;i++)for(const v of r.edges[i].common)realized=Math.max(realized,Math.abs(v.d+r.roots[i+1]-r.roots[i]));near(realized,r.M);assert.ok(r.M<=r.fixed+1e-7);
// Independent interval reachability on root offsets, binary search for feasible bound.
function feasible(m){let a=0,b=0;for(const e of r.edges){let l=-Infinity,h=Infinity;for(const c of e.common){l=Math.max(l,-m-c.d);h=Math.min(h,m-c.d)}if(l>h+1e-12)return false;a+=l;b+=h}return a<=1e-12&&b>=-1e-12}let a=0,b=100;for(let i=0;i<60;i++){let m=(a+b)/2;if(feasible(m))b=m;else a=m}near(r.M,b);return r}
let r=check('C Am Dm G C');near(r.M,1200*Math.log2(81/80)/4);near(r.fixed,1200*Math.log2(6/5)-300);check('C C');check('C F Dm Am C');check('Db Bbm Gb Db');check('C Cm');
const names=['C','C#','D','D#','E','F','F#','G','G#','A','A#','B'].flatMap(n=>[n,n+'m']);let sets=names.map(n=>Object.keys(solve(n+' '+n).chords[0].offsets));for(let i=0;i<500;i++){let ix=rand(24),seq=[names[ix]],len=2+rand(15);while(seq.length<len){let choices=names.map((_,j)=>j).filter(j=>sets[ix].some(v=>sets[j].includes(v)));ix=choices[rand(choices.length)];seq.push(names[ix])}check(seq.join(' '))}
for(const s of ['', 'C','C7 C','c C','C D','C '.repeat(17)])assert.throws(()=>solve(s));console.log('511 cases passed: 500 generated, 5 fixed, 6 invalid');
