const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const core=fs.readFileSync(__dirname+'/index.html','utf8').split('<script id="core">')[1].split('</script>')[0];
const {parse,evaluate,optimize}=vm.runInNewContext(core+'\n;({parse,evaluate,optimize})');
function brute(m){let best=Infinity;function walk(order,left){if(!left.length){let time=0;const ends=[];for(const i of order){time+=m.boxes[i].minutes;ends[i]=time}let score=0;for(const t of m.tasks){let end=0;for(let i=0;i<ends.length;i++)if(t.mask&(1<<i))end=Math.max(end,ends[i]);score+=t.weight*end}best=Math.min(best,score);return}for(const i of left)walk([...order,i],left.filter(j=>j!==i))}walk([],m.boxes.map((_,i)=>i));return best}
let seed=4388;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
for(let k=0;k<250;k++){const n=1+rnd(7),m={boxes:Array.from({length:n},(_,i)=>({id:'B'+i,minutes:1+rnd(20)})),tasks:Array.from({length:1+rnd(10)},(_,i)=>({id:'T'+i,weight:1+rnd(10),mask:1+rnd((1<<n)-1)}))};const r=optimize(m);assert.equal(r.score,brute(m));assert.equal(new Set(r.order).size,n);assert.equal(evaluate(m,r.order).score,r.score)}
const m=parse('A,5\nB,2\nC,3','Display,3,A,B\nTools,5,C\nSign,1,A');const b=evaluate(m,[0,1,2]),o=optimize(m);assert.equal(b.score,76);assert.equal(o.score,53);
for(const [a,b] of [['A,0','T,1,A'],['A,1\nA,2','T,1,A'],['A,1','T,1,B'],['A,1','T,1,A,A'],['A,1','T,0,A'],['A,1','T,1,A\nT,1,A'],['','T,1,A'],['A,1','']])assert.throws(()=>parse(a,b));
const big=parse(Array.from({length:15},(_,i)=>'B'+i+',1000').join('\n'),Array.from({length:60},(_,i)=>'T'+i+',1000,B'+(i%15)).join('\n'));assert.equal(optimize(big).score,480000000);
assert.equal(optimize(parse('A,1','__proto__,1,A')).ready.__proto__,1);
console.log('PASS: 250 exhaustive comparisons; sample, 8 invalid inputs, maximum size, special ID.');console.log('sample',b.score,o.score,o.steps);
