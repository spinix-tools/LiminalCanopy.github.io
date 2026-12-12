const fs=require('node:fs'),assert=require('node:assert/strict');
const core=fs.readFileSync(__dirname+'/index.html','utf8').split('/* CORE START */')[1].split('/* CORE END */')[0];
const {N,SIZE,edge,audit,parse,serialize,sample}=new Function(core+';return {N,SIZE,edge,audit,parse,serialize,sample}')();
// Independent oracle: repeatedly propagate frame connectivity by scanning the whole grid, not BFS.
function connected(g,missing){const v=g.map((x,i)=>x&&edge(i)&&i!==missing);let changed=true;while(changed){changed=false;for(let r=1;r<15;r++)for(let c=1;c<15;c++){let i=r*16+c;if(g[i]&&i!==missing&&!v[i]&&(v[i-16]||v[i+16]||v[i-1]||v[i+1])){v[i]=true;changed=true}}}return v}
function oracle(g){const base=connected(g,-1),loose=g.flatMap((v,i)=>v&&!base[i]?[i]:[]),risks=[];for(let i=0;i<SIZE;i++)if(base[i]&&!edge(i)){const after=connected(g,i),lost=base.flatMap((v,j)=>v&&j!==i&&!after[j]?[j]:[]);if(lost.length)risks.push({i,lost})}risks.sort((a,b)=>b.lost.length-a.lost.length||a.i-b.i);return {loose,risks,tested:base.filter((v,i)=>v&&!edge(i)).length,worst:risks[0]?.lost.length||0}}
let seed=17;function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/2**32}
function compare(g){const a=audit(g);for(const r of a.risks)r.lost.sort((a,b)=>a-b);assert.deepEqual(a,oracle(g));assert.deepEqual(parse(serialize(g)),g)}
for(let k=0;k<100;k++){const p=.1+.8*rand();compare(Array.from({length:SIZE},(_,i)=>edge(i)||rand()<p))}
for(const g of [sample(),Array(SIZE).fill(true),Array.from({length:SIZE},(_,i)=>edge(i))])compare(g);
assert.throws(()=>parse('bad'));assert.throws(()=>parse(serialize(sample()).replace('#','.')));
console.log('103 independent oracle + roundtrip comparisons; 2 invalid inputs passed');console.log('sample',JSON.stringify({loose:audit(sample()).loose.length,critical:audit(sample()).risks.length,worst:audit(sample()).worst,tested:audit(sample()).tested}));
