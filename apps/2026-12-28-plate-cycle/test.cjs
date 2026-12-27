const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const c=vm.createContext({});vm.runInContext(fs.readFileSync(__dirname+'/index.html','utf8').split('<script>')[1].split('</script>')[0],c);
const {parse,solve}=c;let checks=0;function check(v){assert.ok(v);checks++;}
// Independent reference: enumerate assignments by appending each unused item to any ordered plate, or a new plate.
function brute(n,edges,cap){let best=n;function go(mask,plates){if(plates.length>=best)return;if(mask===(1<<n)-1){best=plates.length;return;}for(let i=0;i<n;i++)if(!(mask&(1<<i))){for(const p of plates){if(p.length>=cap||edges.some(([a,b])=>a===i&&p.includes(b)))continue;p.push(i);go(mask|(1<<i),plates);p.pop();}plates.push([i]);go(mask|(1<<i),plates);plates.pop();}}go(0,[]);return best;}
let state=12345;function rand(n){state=(Math.imul(1664525,state)+1013904223)>>>0;return Math.floor(state/4294967296*n);}
for(let t=0;t<200;t++){const n=1+rand(6),ids=Array.from({length:n},(_,i)=>'P'+i),edges=[],cap=1+rand(n);for(let i=0;i<n;i++)for(let j=0;j<n;j++)if(i!==j&&rand(5)<2)edges.push([i,j]);const r=solve({ids,edges,cap});check(r.minimum===brute(n,edges,cap)&&r.plates.length===r.minimum&&new Set(r.plates.flat()).size===n&&r.plates.flat().length===n&&r.plates.every(p=>p.length<=cap&&edges.every(([i,j])=>!p.includes(ids[i])||!p.includes(ids[j])||p.indexOf(ids[i])<p.indexOf(ids[j]))));}
check(solve(parse('A\nB\nC','A>B\nB>C\nC>A',3)).minimum===2);
check(solve(parse('A\nB','A>B\nB>A',2)).minimum===2);
check(solve(parse('A\nB','A>B',2)).minimum===1);
const ids=Array.from({length:12},(_,i)=>'P'+i);check(solve({ids,edges:[],cap:5}).minimum===3);
for(const args of [['A\nA','',2],['A','A>A',1],['A','A>B',1],['A','',0],['A','',1.5],['','',2],['<script>','',2]]){assert.throws(()=>parse(...args));checks++;}
console.log(`${checks} checks passed (200 independent exhaustive comparisons + 11 fixed/invalid).`);
