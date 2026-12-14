const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const src=fs.readFileSync(__dirname+'/index.html','utf8').match(/<script id="core">([\s\S]*?)<\/script>/)[1];
const {solve,example}=vm.runInNewContext(src+'\n;({solve,example})');
const near=(a,b)=>assert.ok(Math.abs(a-b)<1e-7,`${a} != ${b}`);
const r=solve(example);near(r.kb,621/80);near(r.km,160/50);near(r.chosen,645/(621/80));near(r.finalGap,1.5);assert.equal(r.fit,true);
let count=0;for(let c=20;c<=40;c+=2)for(let l=c+12;l<=c+24;l+=3)for(let n=10;n<=50;n+=10){let d=c+4,p=c+4,q=p+2,b=60,m=n*2,g=2,t=.4,s=1000;let x={core:c,lip:l,backLen:b,backDia:d,testLen:n,testBefore:p,testAfter:q,mainLen:m,gap:g,tol:t,stock:s};let y=solve(x);const area=z=>Math.PI*z*z/4;const target=area(l-2*g)-area(c);const backing=(area(d)-area(c))/b,main=(area(q)-area(p))/n;const want=Math.max(0,Math.min(s,(target-main*m)/backing));near(y.chosen,want);near(area(y.finalDia),area(c)+backing*want+main*m);assert.equal(y.fit,y.finalGap>=g-t-1e-9&&y.finalGap<=g+t+1e-9);count++}
const short=solve({...example,stock:80,mainLen:20});assert.equal(short.reason,'stockShort');assert.equal(short.fit,false);const long=solve({...example,mainLen:500});assert.equal(long.reason,'mainTooLong');assert.equal(long.chosen,0);
for(const patch of [{core:0},{lip:20},{backLen:0},{backDia:30},{testAfter:39},{testLen:0},{mainLen:0},{gap:.1,tol:.5},{stock:79},{core:NaN}])assert.throws(()=>solve({...example,...patch}));
console.log(`PASS: ${count} geometry cases, sample, 2 infeasible cases, 10 invalid inputs`);
