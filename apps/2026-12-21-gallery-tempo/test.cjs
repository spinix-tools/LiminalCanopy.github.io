const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const html=fs.readFileSync(__dirname+'/index.html','utf8');const core=vm.runInNewContext(html.match(/<script id="core">([\s\S]*?)<\/script>/)[1]+'\nCore');const c={js:400,es:150,jb:180,eb:180,pause:5};
let seed=17;function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function reference(rows,c){let best=null;function walk(i,j,e,p,n,mask,k){if(j>c.jb||e>c.eb)return;if(i===rows.length){const a=[p,n,-j-e,-mask];if(!best||a.some((v,i)=>v!==best.a[i]&&a.slice(0,i).every((x,k)=>x===best.a[k])&&v>best.a[i]))best={a,j,e,points:p,n,mask};return}const x=rows[i],dj=Math.floor((x.ja*60+c.js-1)/c.js)+c.pause,de=Math.floor((x.en*60+c.es-1)/c.es)+c.pause;if(x.required)walk(i+1,j+dj,e+de,p+x.points,n,mask,k);else{walk(i+1,j,e,p,n,mask,k+1);walk(i+1,j+dj,e+de,p+x.points,n+1,mask+2**k,k+1)}}walk(0,0,0,0,0,0,0);return best&&[best.j,best.e,best.points,best.n,best.mask]}
for(let t=0;t<500;t++){const rows=Array.from({length:1+rand(10)},(_,i)=>({id:String(i),ja:rand(500),en:rand(120),required:rand(5)===0,points:rand(12)}));const cfg={...c,jb:rand(400),eb:rand(400),pause:rand(12),js:100+rand(600),es:50+rand(200)};const b=core.solve(rows,cfg).best;assert.deepEqual(b&&[b.j,b.e,b.points,b.n,b.mask],reference(rows,cfg))}
assert.equal(core.solve(core.parse('A|0|0|1|0'),{...c,jb:0,eb:0,pause:0}).best.points,0);
assert.equal(core.solve(core.parse('A|1|0|1|0'),{...c,jb:0}).best,null);
assert.equal(core.solve(core.parse(Array.from({length:16},(_,i)=>i+'|0|0|0|1').join('\n')),{...c,pause:0}).count,65536);
assert.equal(core.solve(core.parse('A|60|0|0|1\nB|60|0|0|1'),{...c,js:60,jb:60,pause:0}).selected[0],'A');
for(const bad of ['','A||1|0|0','A|1|-1|0|0','A|1|1|2|0','A|1|1|0|0\nA|1|1|0|0',Array.from({length:17},(_,i)=>i+'|0|0|0|0').join('\n')])assert.throws(()=>core.parse(bad));assert.throws(()=>core.solve(core.parse('A|0|0|1|0'),{...c,js:0}));
console.log('PASS: 500 independent recursive comparisons; 11 fixed/invalid checks');
