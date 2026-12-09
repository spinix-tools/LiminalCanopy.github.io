const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const {plan,parse,repair,grid,svg,SAMPLE}=vm.runInNewContext(fs.readFileSync(__dirname+'/index.html','utf8').match(/<script id="core">([\s\S]*?)<\/script>/)[1]+'\n({plan,parse,repair,grid,svg,SAMPLE})');
// Independent union-find connectivity check (including all material cells).
function valid(p,w,h){const parent=Array.from(p,(_,i)=>i),root=i=>{while(i!==parent[i])i=parent[i];return i};for(let y=0;y<h;y++)for(let x=0;x<w;x++){const i=y*w+x;if(p[i])continue;if(x&&!p[i-1])parent[root(i)]=root(i-1);if(y&&!p[i-w])parent[root(i)]=root(i-w);}return p.every((v,i)=>v||root(i)===root(0));}
function check(r){assert(valid(r.a,r.w,r.h));assert(valid(r.b,r.w,r.h));for(let i=0;i<r.p.length;i++){assert(r.a[i]+r.b[i]<=r.p[i]);assert.equal(r.union[i],r.a[i]?1:r.b[i]?2:r.p[i]?3:0);}assert.equal(r.total,r.base+r.patch+r.missing);}
const s=plan(SAMPLE);check(s);assert.equal(s.total,62);assert.equal(s.base,59);assert.equal(s.patch,3);assert.equal(s.missing,0);
const ring='.....\n.###.\n.#.#.\n.###.\n.....';let r=plan(ring);check(r);assert.equal(r.base,7);assert.equal(r.patch,1);assert.equal(r.missing,0);
const blank='.....\n.....\n.....\n.....\n.....';r=plan(ring,blank);check(r);assert.equal(r.missing,1);assert.equal(r.base,0);assert.equal(r.patch,7);assert.equal(plan(blank).total,0);
for(const [a,b] of [['##.\n...\n...',''],['...\n..\n...',''],['...\n.x.\n...',''],[ring,ring],[ring,'...\n...\n...'],[blank,ring]])assert.throws(()=>plan(a,b));
let seed=771;const rnd=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/2**32);
for(let k=0;k<500;k++){const w=3+Math.floor(rnd()*15),h=3+Math.floor(rnd()*15);const p=Uint8Array.from({length:w*h},(_,i)=>i>=w&&i<w*(h-1)&&i%w>0&&i%w<w-1&&rnd()<.65?1:0);check(plan(grid(p,w)));}
// Exhaustive comparison of all repairs of one isolated center, for every 3x3 interior pattern with exactly one isolated material component (single center or larger).
let exact=0;for(let m=0;m<512;m++){const p=new Uint8Array(25);for(let i=0;i<9;i++)p[(1+Math.floor(i/3))*5+1+i%3]=(m>>i)&1;const got=repair(p,5,5);if(got.bridges!==1)continue;const ids=Array.from(p.keys()).filter(i=>p[i]);let best=ids.length;for(let k=0;k<(1<<ids.length);k++){let count=0;const a=p.slice();ids.forEach((i,j)=>{if(k&(1<<j)){a[i]=0;count++;}});if(count<best&&valid(a,5,5))best=count;}assert.equal(ids.length-got.cut.reduce((x,y)=>x+y,0),best);exact++;}
const big=Uint8Array.from({length:4096},(_,i)=>i>=64&&i<4032&&i%64>0&&i%64<63&&(i+Math.floor(i/64))%2?1:0);check(plan(grid(big,64)));assert(svg(s.a,s.w,s.h,2).includes('width="66mm"'));console.log(`PASS: 500 randomized invariants, ${exact} single-bridge exhaustive comparisons, 6 invalid inputs, sample/manual/empty/64x64/SVG`);
