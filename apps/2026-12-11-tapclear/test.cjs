const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const html=fs.readFileSync(__dirname+'/index.html','utf8');const c=vm.createContext({});vm.runInContext(html.match(/<script id="core">([\s\S]*?)<\/script>/)[1]+'\nthis.api={parse,audit,compare,hits};',c);const {parse,audit,compare,hits}=c.api;
const status=s=>Array.from(audit(parse(s)),x=>x.status).join(',');
assert.equal(status('a,0,0,16,16\nb,24,0,16,16'),'spacing,spacing');
assert.equal(status('a,0,0,16,16\nb,23.99,0,16,16'),'bad,bad');
assert.equal(status('a,0,0,16,16\nb,20,0,24,24'),'spacing,size');
assert.equal(status('a,0,0,16,16\nb,19.99,0,24,24'),'bad,size');
assert.equal(status('a,0,0,24,24\nb,0,0,24,24'),'size,size');
assert.equal(status('a,0,0,100,16'),'spacing');
assert.equal(status('a,0,0,23.99,24'),'spacing');
const d=compare(parse('a,0,0,16,16\nb,24,0,16,16\nc,90,0,24,24'),parse('a,0,0,16,16\nb,20,0,16,16\nd,90,0,24,24'));assert.equal(Array.from(d.rows,r=>r.change).join(','),'regression,regression,removed,added');
for(const s of ['', 'a,0,0,0,12','a,0,0,-2,12','a,0,0,2.001,12','a,0,0,2,12\na,0,0,2,12','a,0,0,NaN,12','<x>,0,0,12,12','a,0,0,12',Array.from({length:301},(_,i)=>`a${i},0,0,12,12`).join('\n')])assert.throws(()=>parse(s));
let seed=71;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}function ref(a,b){const x=a.x+a.w/2,y=a.y+a.h/2;const nearX=Math.min(Math.max(x,b.x),b.x+b.w),nearY=Math.min(Math.max(y,b.y),b.y+b.h);return [Math.hypot(x-nearX,y-nearY)<1200,(b.w<2400||b.h<2400)&&Math.hypot(x-b.x-b.w/2,y-b.y-b.h/2)<2400]}
for(let i=0;i<2000;i++){const mk=()=>({x:rnd(10000)-5000,y:rnd(10000)-5000,w:rnd(5000)+1,h:rnd(5000)+1});const a=mk(),b=mk();assert.deepEqual(Array.from(hits(a,b)),ref(a,b))}
const large=Array.from({length:300},(_,i)=>`id${i},${i*30},0,16,16`).join('\n');assert.equal(audit(parse(large)).filter(x=>x.status==='spacing').length,300);console.log('PASS: 8 fixed, 9 invalid, 2000 independent geometry, 300 targets');
