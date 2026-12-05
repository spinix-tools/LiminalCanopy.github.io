const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const html=fs.readFileSync(__dirname+'/index.html','utf8');const solve=vm.runInNewContext(html.match(/<script id="core">([\s\S]*?)<\/script>/)[1]+'\nsolve');
const base={start:60,target:76,rows:32,step:2,gap:2,parity:'odd',repeat:8,phases:[3],blocked:[1,31]};
const s=solve(base);assert.equal(s.ok,true);assert.equal(s.events.length,8);assert.equal(s.plan.at(-1).stitches,76);assert.equal(s.plan.filter(q=>q.event&&!q.allowed).length,0);
assert.equal(solve({...base,target:82}).ok,false);assert.throws(()=>solve({...base,target:77}));assert.throws(()=>solve({...base,phases:[9]}));assert.equal(solve({...base,target:60}).cost,0);
let seed=417;const rand=n=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)%n);for(let trial=0;trial<500;trial++){
 const R=1+rand(10),k=rand(R+1),gap=1+rand(4),p={start:40,target:40+(trial%2?1:-1)*k*2,rows:R,step:2,gap,parity:['all','odd','even'][rand(3)],repeat:1+rand(5),phases:[],blocked:[]};if(rand(2))p.phases=[1+rand(p.repeat)];for(let r=1;r<=R;r++)if(rand(5)===0)p.blocked.push(r);
 let best=Infinity,capacity=0;for(let mask=0;mask<2**R;mask++){let c=0,last=1-gap,cost=0,valid=true;for(let r=1;r<=R;r++){if(mask&(1<<(r-1))){if(r-last<gap||(p.parity!=='all'&&r%2!==+(p.parity==='odd'))||p.phases.includes((r-1)%p.repeat+1)||p.blocked.includes(r)){valid=false;break;}c++;last=r;}cost+=(R*c-k*r)**2;}if(valid){capacity=Math.max(capacity,c);if(c===k)best=Math.min(best,cost);}}
 const actual=solve(p);assert.equal(actual.capacity,capacity);assert.equal(actual.ok,Number.isFinite(best));if(actual.ok){assert.equal(actual.cost,best);assert.equal(actual.events.length,k);assert.equal(actual.plan.at(-1).stitches,p.target);assert.equal(actual.plan.filter(q=>q.event&&!q.allowed).length,0);assert.ok(actual.events.every((t,i)=>i===0||t-actual.events[i-1]>=gap));}
}
const max=solve({...base,start:1,target:401,rows:400,step:1,gap:1,parity:'all',repeat:1,phases:[],blocked:[]});assert.equal(max.cost,0);assert.equal(max.events.length,400);
console.log('PASS: fixed checks, 500 exhaustive reference cases, 400-row/400-event boundary');console.log('Sample:',JSON.stringify({events:s.events,cost:s.cost,maxError:s.maxError,capacity:s.capacity}));
