const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const ctx={module:{exports:{}}};vm.runInNewContext(fs.readFileSync(__dirname+'/index.html','utf8').match(/<script>([\s\S]*?)<\/script>/)[1],ctx);const {solve,evaluate,validate}=ctx.module.exports;
const sample={w:600,h:800,length:3100,lead:150,tail:100,margin:40,close:120,gap:100,prefer:300,side:'any',joins:[850,1650,2450]};
const s=solve(sample);console.log('sample',JSON.stringify({best:s.best.s,slack:s.best.slack,count:s.count,original:evaluate(sample,s.v,300),rows:s.best.rows}));assert(s.best.ok);assert(s.count>0);
let seed=731;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
// Independent reference: expand each corner into a circular distance check.
for(let i=0;i<400;i++){
 const w=3+rnd(35),h=3+rnd(35),P=2*(w+h),j=[...new Set(Array.from({length:rnd(9)},()=>1+rnd(P-1)))].sort((a,b)=>a-b);const p={w,h,length:P+20,lead:10,tail:5,margin:rnd(18),close:rnd(18),gap:rnd(15),prefer:rnd(P),side:['any','0','1','2','3'][rnd(5)],joins:j.map(x=>x+10)};
 const candidates=[];for(let x=0;x<P;x++){const side=x<w?0:x<w+h?1:x<2*w+h?2:3;if(p.side!=='any'&&Number(p.side)!==side)continue;const c=[0,w,w+h,2*w+h],dist=(a,b)=>Math.min(Math.abs(a-b),P-Math.abs(a-b));const score=Math.min(...[0,...j].map((a,k)=>Math.min(...c.map(b=>dist((a+x)%P,b)))-(k?p.margin:p.close)));candidates.push({x,score,move:dist(x,p.prefer),ok:score>=0&&j.every(a=>dist(a,0)>=p.gap)});}
 candidates.sort((a,b)=>b.score-a.score||a.move-b.move||a.x-b.x);const r=solve(p);assert.equal(r.best.s,candidates[0].x);assert.equal(r.best.slack,candidates[0].score);assert.equal(r.count,candidates.filter(c=>c.ok).length);assert.equal(r.best.ok,candidates[0].ok);
}
for(const patch of [{w:0},{w:1.5},{length:2900},{lead:99},{joins:[200,200]},{joins:[150]},{joins:[2950]},{joins:[3100]},{prefer:2800},{side:'5'}])assert.throws(()=>solve({...sample,...patch}));
assert.equal(solve({...sample,joins:[]}).best.gap,null);assert.equal(solve({...sample,gap:600}).count,0);assert.equal(solve({...sample,close:1000}).count,0);assert.equal(solve({...sample,joins:[50,850,1650,2450,3000]}).v.relative.length,4);
const max={...sample,w:3000,h:3000,length:12500,joins:Array.from({length:100},(_,i)=>151+i*119),prefer:200};console.time('max');assert(solve(max).best);console.timeEnd('max');console.log('400 reference cases + 10 invalid + 4 boundary + sample + max passed');
