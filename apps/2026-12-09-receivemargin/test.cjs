const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const src=fs.readFileSync(__dirname+'/index.html','utf8').match(/<script id="core">([\s\S]*?)<\/script>/)[1];
const {analyze,example,standard}=vm.runInNewContext(src+'\n;({analyze,example,standard})');
assert.equal(analyze(example,15).nominal,20);assert.equal(analyze(example,15).worst,-10);assert.equal(analyze(example,15).limit,10);assert.equal(analyze(example,10).worst,0);assert.ok(analyze(standard,100).worst>=0);assert.equal(analyze(example,0).pairs.length,9);
for(const [r,e] of [[[],1],[example,-1],[example,101],[example,.5],[[[3,2,0,1],...example.slice(1)],0],[example.map(r=>[NaN,...r.slice(1)]),1]]) assert.throws(()=>analyze(r,e));
let seed=7721;const random=n=>(seed=(Math.imul(seed,1664525)+1013904223)>>>0)%n;
for(let t=0;t<300;t++){
 const rows=Array.from({length:6},()=>{let l=random(1001)-50,y=random(1001)-50;return [l,l+random(100),y,y+random(100)];}),e=random(6),r=analyze(rows,e);
 const pairs=[[0,1,0],[0,2,0],[1,2,0],[3,4,0],[3,5,0],[4,5,0],[0,3,2],[1,4,2],[2,5,2]];
 for(const [a,b,d] of pairs){let lo=Infinity,hi=-Infinity;for(let x=-e;x<=e;x++)for(let y=-e;y<=e;y++){let z=(rows[b][d+1]+y)-(rows[a][d]+x);lo=Math.min(lo,z);hi=Math.max(hi,z);}let p=r.pairs.find(p=>p.a===a&&p.b===b&&p.axis===d);assert.equal(p.low,lo);assert.equal(p.high,hi);}
 for(let i=0;i<6;i++){let lo=Infinity,hi=-Infinity;let [a,b,c,d]=rows[i];for(let x=-e;x<=e;x+=.5)for(let y=-e;y<=e;y+=.5){let z=Math.min(a+x,900-b-x,c+y,900-d-y);lo=Math.min(lo,z);hi=Math.max(hi,z);}assert.equal(r.edges[i].low,lo);assert.equal(r.edges[i].high,hi);}
 assert.equal(r.worst,Math.min(...r.pairs.map(p=>p.low),...r.edges.map(p=>p.low)));
}
console.log('PASS: 300 random scenarios; 9 pair and 6 boundary ranges per scenario; 6 fixed checks; 6 invalid checks');
