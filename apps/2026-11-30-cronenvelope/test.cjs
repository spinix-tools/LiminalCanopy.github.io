const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const script=fs.readFileSync(__dirname+'/index.html','utf8').match(/<script id="core">([\s\S]*?)<\/script>/)[1];
const {cron,parse,loads,audit}=vm.runInNewContext(script+'\n;({cron,parse,loads,audit})');
const t=Date.parse('2026-11-30T00:00:00Z')/60000;
const plain=x=>JSON.parse(JSON.stringify(x));
let fixed=0;function check(f){f();fixed++}
check(()=>assert(cron('0 0 * * 1')(t)));
check(()=>assert(cron('0 0 1 * 1')(t)));
check(()=>assert(cron('0 0 1 * 2')(t+1440)));
check(()=>assert(!cron('0 0 1 * 2')(t)));
check(()=>assert(cron('0 0 * * 7')(t-1440)));
check(()=>assert(cron('*/15 0-23/2 * * *')(t+15)));
check(()=>assert(!cron('*/15 0-23/2 * * *')(t+75)));
check(()=>assert.throws(()=>cron('0 0 */2 * 1')));
check(()=>assert.throws(()=>cron('60 * * * *')));
check(()=>assert.throws(()=>parse('a|3|2|* * * * *|')));
check(()=>assert.throws(()=>parse('a|1|2|* * * * *|\na|1|2|* * * * *|')));
check(()=>assert.deepEqual(plain(loads(parse('a|2|4|59 * * * *|'),t,4,'before')),{lo:[1,0,0,0],hi:[1,1,1,0]}));
check(()=>assert.deepEqual(plain(loads(parse('a|2|3|* * * * *|'),t,3,'before')),{lo:[2,2,2],hi:[3,3,3]}));
const sample=parse('backup|10|25|0 * * * *|\nreport|5|10|15 * * * *|30 * * * *\ncleanup|3|5|50 * * * *|');
const result=audit(sample,t,1440,1);
check(()=>assert.deepEqual(plain(result.summaries),[{peakMin:1,peakMax:2,certain:0,possible:240},{peakMin:1,peakMax:1,certain:0,possible:0}]));
check(()=>assert.equal(result.better,240));
check(()=>assert.equal(result.changes.length,24));
check(()=>assert.equal(audit(parse(Array.from({length:20},(_,i)=>i+'|1|1440|* * * * *|').join('\n')),t,10080,20).summaries[0].peakMax,28800));
let seed=20261130;const rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
for(let k=0;k<300;k++){const n=1+rand(120),j=Array.from({length:1+rand(5)},(_,i)=>{const a=1+rand(30),b=a+rand(30),m=rand(60),p=rand(60);return {name:String(i),min:a,max:b,before:m+' * * * *',after:p+' * * * *',m,p}}),start=t+rand(1440),cap=1+rand(4),r=audit(j,start,n,cap);let worse=0,better=0;const cls=(l,h)=>l>cap?2:h>cap?1:0;for(let i=0;i<n;i++){const expected=['m','p'].map(key=>{let lo=0,hi=0;for(const a of j)for(let s=start+i-a.max+1;s<=start+i;s++)if(s%60===a[key]){hi++;if(s>start+i-a.min)lo++}return [lo,hi]});assert.deepEqual([r.before.lo[i],r.before.hi[i]],expected[0]);assert.deepEqual([r.after.lo[i],r.after.hi[i]],expected[1]);const [a,b]=expected.map(x=>cls(...x));worse+=b>a;better+=b<a;}assert.equal(r.worse,worse);assert.equal(r.better,better);assert.equal(r.changes.reduce((s,c)=>s+c.end-c.start,0),worse+better)}
console.log(JSON.stringify({fixed,random:300,sample:result.summaries,better:result.better}));
