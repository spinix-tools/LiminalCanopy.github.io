const fs=require('node:fs'),assert=require('node:assert/strict');const {solve,PRESETS,candidates,pos}=new Function('module',fs.readFileSync(__dirname+'/index.html','utf8').match(/<script id="core">([\s\S]*?)<\/script>/)[1]+'\nreturn module.exports')({exports:{}});
const base={inst:'violin',length:328,tol:15,stop:24,span:75,shift:65,penalty:35,mode:'both',notes:[88,86,84,83,81,79,81,84,88]};let count=0;function test(f){f();count++;}
test(()=>{const c=candidates(79,{...base,mode:'natural'}).find(c=>c.open===55&&c.n===4);assert.equal(c.x,82);assert.equal(c.cents,0);});
test(()=>{const c=candidates(88,base).find(c=>c.open===62&&c.type==='A');assert.ok(Math.abs(c.x-pos(328,2))<1e-9);assert.ok(Math.abs(c.span-(328-c.x)/4)<1e-9);});
test(()=>{const c=candidates(83,{...base,mode:'natural'}).find(c=>c.open===55&&c.n===5);assert.ok(c.cents<0&&c.cents>-14);assert.ok(!candidates(83,{...base,mode:'natural',tol:10}).some(c=>c.open===55&&c.n===5));});
test(()=>assert.equal(solve({...base,notes:[0]}).failure,0));
test(()=>assert.equal(solve({...base,notes:[88,89],shift:0,mode:'artificial'}).failure,1));
test(()=>assert.throws(()=>solve({...base,notes:[]})));
test(()=>assert.throws(()=>solve({...base,tol:NaN})));
test(()=>assert.throws(()=>solve({...base,notes:[128]})));
let seed=3951;const random=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/2**32);const pick=a=>a[Math.floor(random()*a.length)];
// Independently enumerate all paths for small cases; compare prefix reachability and best objective.
for(let t=0;t<300;t++)test(()=>{const inst=pick(Object.keys(PRESETS)),o={...base,inst,length:PRESETS[inst].length,notes:Array.from({length:1+Math.floor(random()*5)},()=>Math.floor(55+random()*47)),shift:pick([0,15,45,100,300]),penalty:pick([0,20,100]),mode:pick(['both','natural','artificial']),tol:pick([0,5,15,25]),span:pick([25,75,150])};const r=solve(o);let paths=[{last:null,cost:0}],last=0,best=0;for(let i=0;i<r.layers.length;i++){const next=[];const hits=new Set();r.layers[i].forEach((c,j)=>{for(const p of paths){const d=p.last===null?0:Math.abs(c.x-p.last.x);if(d>o.shift+1e-9)continue;next.push({last:c,cost:p.cost+d+(p.last!==null&&c.s!==p.last.s?o.penalty:0)});hits.add(j);}});assert.deepEqual(r.reachable[i],r.layers[i].map((_,j)=>hits.has(j)));paths=next;if(paths.length){last=i+1;best=Math.min(...paths.map(p=>p.cost));}}assert.equal(r.path.length,last);assert.ok(Math.abs(r.cost-best)<1e-7);});
test(()=>assert.equal(solve({...base,notes:Array(80).fill(88)}).path.length,80));
console.log(count+' tests passed');console.log(JSON.stringify(solve(base),null,0).slice(-1800));
