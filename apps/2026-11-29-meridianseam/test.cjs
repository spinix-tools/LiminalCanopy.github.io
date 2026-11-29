const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const code=fs.readFileSync(__dirname+'/index.html','utf8').match(/<script id="core">([\s\S]*?)<\/script>/)[1];const ctx=vm.createContext({});vm.runInContext(code,ctx);const convert=x=>JSON.parse(JSON.stringify(ctx.convert(x))),line=coordinates=>({type:'LineString',coordinates});
const eq=(a,b)=>assert.deepEqual(a,b);
eq(convert(line([[170,0],[-170,10]])).output.coordinates,[[[170,0],[180,5]],[[-180,5],[-170,10]]]);
eq(convert(line([[-170,0,10],[170,10,30]])).output.coordinates,[[[-170,0,10],[-180,5,20]],[[180,5,20],[170,10,30]]]);
eq(convert(line([[170,0],[180,1],[-170,2]])).output.coordinates,[[[170,0],[180,1]],[[-180,1],[-170,2]]]);
eq(convert(line([[180,0],[-180,1],[-170,2]])).output.coordinates,[[[180,0],[180,1]],[[-180,1],[-170,2]]]);
eq(convert(line([[10,0],[20,1]])).output,line([[10,0],[20,1]]));
const f={type:'Feature',id:9,bbox:[0,0,1,1],properties:{bbox:'attribute'},geometry:line([[170,0],[-170,0]])};const r=convert(f);eq(r.output.properties,f.properties);eq(r.output.id,9);assert(!('bbox'in r.output));
for(const p of [[[0,0],[180,0]],[[181,0],[0,0]],[[0,91],[0,0]],[[0,0,1],[1,1]],[[0,0]]])assert.throws(()=>convert(line(p)));
const fc={type:'FeatureCollection',features:[f,{type:'Feature',properties:null,geometry:{type:'MultiLineString',coordinates:[[[1,2],[2,3]],[[179,2],[-179,3]]]}}]};eq(convert(fc).output.features[1].geometry.coordinates.length,3);
assert.throws(()=>convert({type:'Polygon',coordinates:[]}));assert.throws(()=>convert({...line([[0,0],[1,1]]),crs:{}}));
assert.throws(()=>convert(line(Array.from({length:20001},()=>[0,0]))));eq(convert(line(Array.from({length:20000},()=>[0,0]))).report.vertices,20000);
eq(convert(line([[179.99999999999997,0],[-179.99999999999997,2]])).output.coordinates,[[[179.99999999999997,0],[180,1]],[[-180,1],[-179.99999999999997,2]]]);
let seed=412;const rand=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/2**32);for(let k=0;k<500;k++){const pts=Array.from({length:8},()=>[rand()*360-180,rand()*180-90,rand()*100]);const res=convert(line(pts));const lengths=parts=>parts.reduce((s,p)=>s+p.slice(1).reduce((t,b,i)=>{const a=p[i],dx=Math.abs(b[0]-a[0]);return t+Math.hypot(Math.min(dx,360-dx),b[1]-a[1],b[2]-a[2])},0),0);assert(Math.abs(lengths([pts])-lengths(res.after))<1e-8);for(const p of res.after){assert(p.length>=2);for(let i=1;i<p.length;i++)assert(Math.abs(p[i][0]-p[i-1][0])<=180)}eq(convert(res.output).output,res.output)}
console.log('Fixed: 17 cases; generated: 500/500 (length, no jump, idempotence)');
