const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const html=fs.readFileSync(__dirname+'/index.html','utf8');const infer=vm.runInNewContext(html.match(/<script id="core">([\s\S]*?)<\/script>/)[1]+'\ninfer');
const gen=['AA','Aa','aa'];const p=(i,t)=>[...gen[i]].flatMap(a=>[...gen[t]].map(b=>a+b)).filter(s=>s==='aa').length/4;
let count=0;for(let t=0;t<3;t++)for(let d=0;d<=4;d++)for(let r=0;r<=4;r++)if(d+r)for(const prior of ['any','dominant','recessive'])for(let n=1;n<=5;n++){
 const out=infer([{t,d,r}],prior,n);const weights=gen.map((_,i)=>prior==='dominant'&&i===2||prior==='recessive'&&i!==2?0:p(i,t)**r*(1-p(i,t))**d);const max=Math.max(...weights);
 out.candidates.forEach((c,i)=>{assert.equal(!c.reason,weights[i]>0);assert.ok(Math.abs(c.relative-(max?weights[i]/max:0))<1e-12)});
 for(const plan of out.plan)for(const c of plan.rows){const i=gen.indexOf(c.g),j=gen.indexOf(plan.tester),q=p(i,j);let expect=0;for(let mask=0;mask<2**n;mask++){const k=mask.toString(2).replace(/0/g,'').length;const prob=q**k*(1-q)**(n-k);if(weights.some((w,l)=>w>0&&l!==i&&p(l,j)**k*(1-p(l,j))**(n-k)===0))expect+=prob;}assert.ok(Math.abs(c.elimination-expect)<1e-12);}
 count++;
}
assert.equal(infer([{t:2,d:10,r:0}],'dominant',10).candidates[1].relative,1/1024);assert.equal(infer([{t:2,d:8,r:2}],'dominant',10).candidates.filter(c=>!c.reason).length,1);assert.equal(infer([{t:0,d:1,r:0},{t:2,d:0,r:1}],'any',10).candidates.filter(c=>!c.reason).length,2);assert.equal(infer([{t:0,d:0,r:1}],'any',10).candidates.filter(c=>!c.reason).length,0);assert.ok(!infer([{t:2,d:10000,r:0}],'dominant',1000).candidates[1].reason);assert.equal(infer(Array(20).fill({t:2,d:10000,r:0}),'any',1000).rows.length,20);
for(const bad of [[],[{t:3,d:1,r:0}],[{t:2,d:0,r:0}],[{t:2,d:1.5,r:0}],[{t:2,d:10001,r:0}]])assert.throws(()=>infer(bad,'any',10));assert.throws(()=>infer([{t:2,d:1,r:0}],'any',0));console.log(count+' exhaustive cases; 12 fixed/boundary checks passed');
