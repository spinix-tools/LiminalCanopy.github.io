const fs=require('node:fs'),assert=require('node:assert/strict'),vm=require('node:vm');
const source=fs.readFileSync(__dirname+'/index.html','utf8').match(/<script id="core">([\s\S]*?)<\/script>/)[1];
const {parse,solve,binomial}=vm.runInNewContext(source+';({parse,solve,binomial})');
// Independent reference: enumerate individual fair faces, then recursively evaluate actions.
function counts(n,f,t){const a=Array(n+1).fill(0);function visit(j,x){if(j===n){a[x]++;return}for(let d=1;d<=f;d++)visit(j+1,x+Number(d>=t))}visit(0,0);return a.map(x=>x/f**n)}
function reference(stages,i,b,g,greedy){if(g<=0)return 1;if(i===stages.length)return 0;const {n,f,t,k,w}=stages[i],v=(b,g)=>reference(stages,i+1,b,g,greedy);return counts(n,f,t).reduce((sum,p,x)=>{if(x>=k)return sum+p*v(b,g-w);const keep=v(b,g),rr=counts(n-x,f,t).slice(k-x).reduce((s,a)=>s+a,0);const use=b&&rr>0?rr*v(b-1,g-w)+(1-rr)*v(b-1,g):null;return sum+p*(use===null?keep:greedy?use:Math.max(keep,use))},0)}
const near=(a,b)=>assert.ok(Math.abs(a-b)<1e-10,`${a} != ${b}`);
let seed=19;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
let cases=0;for(let j=0;j<180;j++){const stages=Array.from({length:1+rnd(3)},()=>{const n=1+rnd(3),f=2+rnd(3);return {n,f,t:1+rnd(f+1),k:1+rnd(n),w:1+rnd(3)}}),budget=rnd(3),goal=rnd(7),m=solve({stages,budget,goal});for(const r of m.curve){near(r.opt,reference(stages,0,r.b,goal,false));near(r.greedy,reference(stages,0,r.b,goal,true));assert.ok(r.opt+1e-10>=r.greedy);if(r.b)assert.ok(r.opt+1e-10>=m.curve[r.b-1].opt);cases++}}
const m=solve(parse('2,6,4,1,1\n3,6,5,2,3\n2,6,4,2,2',1,3));assert.ok(m.curve[1].opt>m.curve[1].greedy);console.log('Sample:',JSON.stringify(m.curve));console.log('Initial policy:',JSON.stringify(m.policy(0,1,3)));
for(const bad of ['', '1,6,4,2,1','2,1,1,1,1','2,6,,1,1','2,6,4,1,0','2,6,4,1,1e1'])assert.throws(()=>parse(bad,1,3));assert.throws(()=>parse('1,6,1,1,1',11,1));assert.throws(()=>parse('1,6,1,1,1',1,-1));
near(solve(parse('1,6,1,1,1',0,1)).curve[0].opt,1);near(solve(parse('1,6,7,1,1',1,1)).curve[1].opt,0);near(solve(parse('1,6,4,1,1',1,0)).curve[1].opt,1);near(solve(parse('1,6,4,1,1',1,1)).curve[1].opt,.75);near(binomial(30,.37).reduce((a,b)=>a+b,0),1);
const large=solve(parse(Array(10).fill('30,100,51,15,20').join('\n'),10,100));assert.ok(large.curve.every(r=>r.opt>=0&&r.opt<=1+1e-12));console.log(`PASS: ${cases} budget cases × 2 policies, 8 invalid inputs, 5 boundaries, maximum size.`);
