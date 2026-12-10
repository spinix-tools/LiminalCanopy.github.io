const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const c=vm.createContext({});vm.runInContext(fs.readFileSync(__dirname+'/index.html','utf8').split('<script id="core">')[1].split('</script>')[0],c);
const {parse,solve,matching,classify,tenth}=c;
const b=parse('B1,A,100,100\nB2,A,99,99\nB3,B,80,80.2'),l=parse('L1,A,98.2,98.2\nL2,A,99.2,99.2\nL3,B,79.4,79.6');const s=solve(b,l,5,25,1);
assert.deepEqual([s.greedy.length,s.certain.length,s.possible.length],[1,2,3]);
assert.equal(classify(b[0],l[0],5,25,1).min,16);assert.equal(classify(b[0],l[2],5,25,1).type,'other');
function brute(m,maybe,i=0,used=0){if(i===m.length)return 0;let best=brute(m,maybe,i+1,used);for(let j=0;j<m[i].length;j++)if(!(used&(1<<j))&&(m[i][j].type==='ok'||maybe&&m[i][j].type==='maybe'))best=Math.max(best,1+brute(m,maybe,i+1,used|(1<<j)));return best;}
let seed=9127;const rand=n=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)%n);
for(let k=0;k<500;k++){const m=Array.from({length:1+rand(6)},()=>Array.from({length:6},()=>({type:['ok','maybe','no','other'][rand(97)%4]})));for(const mode of [false,true]){const p=matching(m,mode);assert.equal(p.length,brute(m,mode));assert.equal(new Set(p.map(x=>x[0])).size,p.length);assert.equal(new Set(p.map(x=>x[1])).size,p.length);for(const [i,j] of p)assert.ok(m[i][j].type==='ok'||mode&&m[i][j].type==='maybe');}}
for(let k=0;k<500;k++){const b={group:'A',min:100+rand(20),max:130+rand(20)},l={group:'A',min:90+rand(20),max:120+rand(20)},e=rand(5);const x=classify(b,l,0,30,e),g=[];for(const p of [b.min-e,b.max+e])for(const q of [l.min-e,l.max+e])g.push(p-q);assert.equal(x.min,Math.min(...g));assert.equal(x.max,Math.max(...g));assert.equal(x.type,g.every(v=>v>=0&&v<=30)?'ok':g.every(v=>v<0)||g.every(v=>v>30)?'no':'maybe');}
for(const x of ['', 'A,A,0,1','A,A,2,1','A,A,1,2\nA,A,1,2','<x>,A,1,2','A,A,1.23,2','A,A,1e1,20'])assert.throws(()=>parse(x));assert.throws(()=>solve(b,l,30,10,0));assert.throws(()=>tenth('1001'));assert.equal(matching(Array.from({length:50},()=>Array.from({length:50},()=>({type:'ok'})))).length,50);
console.log('PASS: sample, 1000 matching comparisons, 500 interval comparisons, 9 invalid inputs, 50x50');
