const fs=require('node:fs'),assert=require('node:assert/strict'),vm=require('node:vm');
const html=fs.readFileSync(__dirname+'/index.html','utf8');const core=html.match(/<script id="core">([\s\S]*?)<\/script>/)[1];
vm.runInThisContext(core);let cases=0,edgeChecks=0;
for(let mask=0;mask<64;mask++)for(let jump=1;jump<=5;jump++){
 const strings=Array.from({length:6},(_,s)=>s).filter(s=>mask>>s&1),r=plan(strings,jump),m=coverage(r.loops),expected=new Set();
 for(let a=0;a<12;a++)for(let b=0;b<12;b++)if(strings.includes(a>>1)&&strings.includes(b>>1)&&(a%2!==b%2)&&(a>>1)!==(b>>1)&&Math.abs((a>>1)-(b>>1))<=jump)expected.add(a+','+b);
 assert.equal(m.size,expected.size);assert.equal(r.edges.length,expected.size);for(const e of expected){assert.equal(m.get(e),1);edgeChecks++;}
 // Independent reachability count on the expected graph; each nonempty component needs one circuit.
 const remaining=new Set([...expected].map(e=>Number(e.split(',')[0])));let components=0;
 while(remaining.size){components++;const q=[remaining.values().next().value];remaining.delete(q[0]);for(let i=0;i<q.length;i++)for(let b=0;b<12;b++)if(remaining.has(b)&&expected.has(q[i]+','+b)){remaining.delete(b);q.push(b);}}
 assert.equal(r.loops.length,components);for(const a of r.loops)assert.equal(a.length%2,0);assert.deepEqual(r.isolated,strings.filter(s=>![...expected].some(e=>Number(e.split(',')[0])>>1===s)));cases++;
}
for(const args of [[[-1],1],[[0,0],1],[[0,1],0],[[0,1],6]])assert.throws(()=>plan(...args));
assert.equal(plan([0,1,2,3,4,5],1).loops.length,2);assert.equal(plan([0,1,2,3,4,5],2).loops.length,1);assert.match(tab([0,3]),/D--U--/);
console.log(`${cases} graph cases, ${edgeChecks} edge checks, 7 fixed/invalid checks passed`);
