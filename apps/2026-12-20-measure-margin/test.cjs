const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const html=fs.readFileSync(__dirname+'/index.html','utf8'),ctx=vm.createContext({});vm.runInContext(html.match(/<script id="core">([\s\S]*?)<\/script>/)[1]+'\nthis.compare=compare;',ctx);const cmp=ctx.compare;
const side=(v,e=0,m='flat',u='cm')=>({v,e,m,u});let fixed=0;function check(fn){fn();fixed++}
check(()=>assert.equal(cmp(0,side(50),side(100,0,'double'),0,0).status,'ok'));
check(()=>assert.equal(cmp(0,side(50),side(20,0,'flat','in'),0,1).status,'ok'));
check(()=>assert.equal(cmp(0,side(50,1),side(52,1),-2,2).status,'edge'));
check(()=>assert.equal(cmp(0,side(50),side(53),-2,2).status,'out'));
check(()=>assert.equal(cmp(0,side(50),side(52),-2,2).status,'ok'));
check(()=>assert.equal(cmp(0,side(50,1),side(53),-2,2).status,'edge'));
check(()=>assert.equal(cmp(3,side(60,0,'outer'),side(60,0,'under'),-2,2).status,'method'));
check(()=>assert.equal(cmp(0,side(50,0,'unknown'),side(50,0,'unknown'),-2,2).status,'method'));
check(()=>assert.equal(cmp(0,side(''),side(50),-2,2).status,'missing'));
check(()=>assert.throws(()=>cmp(0,side(0),side(50),-2,2)));
check(()=>assert.throws(()=>cmp(0,side(10,10),side(50),-2,2)));
check(()=>assert.throws(()=>cmp(0,side(50),side(50),2,-2)));
check(()=>assert.throws(()=>cmp(0,side(50,-1),side(50),-2,2)));
check(()=>assert.throws(()=>cmp(0,side(50),side(50),null,2)));
let seed=451;function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed/4294967296*n)}
for(let i=0;i<500;i++){const a=40+rand(40),b=40+rand(40),ea=rand(5),eb=rand(5),lo=-rand(10),hi=rand(10);const diffs=[a-ea,a+ea].flatMap(x=>[b-eb,b+eb].map(y=>y-x));const min=Math.min(...diffs),max=Math.max(...diffs);const want=diffs.every(x=>x>=lo&&x<=hi)?'ok':max<lo||min>hi?'out':'edge';const actual=cmp(0,side(a,ea),side(b*2,eb*2,'double'),lo,hi);assert.equal(actual.status,want);assert.equal(actual.min,min);assert.equal(actual.max,max)}
console.log(`${fixed} fixed + 500 endpoint cases PASS`);
