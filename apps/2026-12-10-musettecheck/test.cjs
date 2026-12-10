const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const html=fs.readFileSync(__dirname+'/index.html','utf8');const ctx=vm.createContext({});vm.runInContext(html.match(/<script id="core">([\s\S]*?)<\/script>/)[1],ctx);const solve=(a,b)=>JSON.parse(JSON.stringify(ctx.solve(a,b)));
const pairs=[[0,1],[0,2],[1,2]],orders=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];let seed=17;const rand=n=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)%n);
for(let t=0;t<600;t++){
 const b=Array.from({length:3},()=>{let x=1+rand(6);return [x,x+rand(5)]}),p=Array.from({length:3},()=>{let x=rand(5);return rand(4)===0?null:[x,x+rand(4)]});
 const got=solve(b,p),expected=[];
 for(const o of orders){const a=[];for(let x=b[0][0];x<=b[0][1];x++)for(let y=b[1][0];y<=b[1][1];y++)for(let z=b[2][0];z<=b[2][1];z++){let v=[x,y,z];if(v[o[0]]<=v[o[1]]&&v[o[1]]<=v[o[2]]&&pairs.every(([i,j],k)=>!p[k]||(Math.abs(v[i]-v[j])>=p[k][0]&&Math.abs(v[i]-v[j])<=p[k][1])))a.push(v)}if(a.length){const lim=vs=>[Math.min(...vs),Math.max(...vs)];expected.push({order:o.map(i=>'ABC'[i]).join(' ≤ '),ranges:b.map((_,i)=>lim(a.map(v=>v[i]))),beatRanges:pairs.map(([i,j])=>lim(a.map(v=>Math.abs(v[i]-v[j]))))});const m=got.models.find(x=>x.order===expected.at(-1).order);assert.ok(m&&a.some(v=>v.every((x,i)=>x===m.example[i])));}}
 assert.deepEqual(got.models.map(({example,...x})=>x),expected);
}
const b=[[440000,440000],[435000,445000],[435000,445000]],p=[[2000,2000],[3000,3000],null];let r=solve(b,p);assert.equal(r.models.length,4);assert.deepEqual(r.beatUnions[2],[[1000,1000],[5000,5000]]);assert.equal(solve(b,[...p.slice(0,2),[2000,2000]]).models.length,0);assert.equal(solve(b,[...p.slice(0,2),[1000,1000]]).models.length,2);assert.equal(solve([[1,1],[1,1],[1,1]],[null,null,null]).models.length,6);assert.throws(()=>solve([[0,1],b[1],b[2]],p));assert.throws(()=>solve(b,[[2,1],null,null]));console.log('PASS: 600 brute-force cases + 6 fixed checks');
