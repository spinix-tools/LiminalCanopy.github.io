const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const c=vm.createContext({});vm.runInContext(fs.readFileSync(__dirname+'/index.html','utf8').match(/<script id="core">([\s\S]*?)<\/script>/)[1],c);
let cases=0,coverage=0,plans=0;
// Independent subset enumeration for every population up to 10.
for(let N=1;N<=10;N++)for(let n=1;n<=N;n++){
 const hist=Array.from({length:N+1},()=>Array(n+1).fill(0));let total=0;
 for(let mask=0;mask<2**N;mask++){let count=0;for(let i=0;i<N;i++)count+=(mask>>i)&1;if(count!==n)continue;total++;let x=0;for(let M=0;M<=N;M++){if(M)x+=(mask>>(M-1))&1;hist[M][x]++;}}
 for(const level of [90,95,99]){
  const bounds=[];for(let x=0;x<=n;x++){let M=x;while(M<N-n+x&&100*hist[M].slice(x).reduce((a,b)=>a+b,0)<=(100-level)*total)M++;const l=M-x;assert.equal(c.lower(N,n,x,level),l);bounds.push(l);cases++;}
  for(let M=0;M<=N;M++){let fail=0;for(let x=0;x<=n;x++)if(bounds[x]>M-x)fail+=hist[M][x];assert.ok(100*fail<=(100-level)*total);coverage++;}
  for(let target=1;target<=N;target++){const first=bounds.findIndex(v=>v>=target);assert.equal(c.threshold(N,n,target,level),first<0?null:first);plans++;}
 }
}
for(const a of [[0,1,1,1,95],[10,11,1,1,95],[10,2,3,1,95],[10,2,1,0,95],[10,2,1,1,92],[501,1,1,1,95]])assert.throws(()=>c.analyze(...a));
const sample=c.analyze(60,10,8,30,95);console.log({cases,coverage,plans,invalid:6,sample});console.time('max');const max=c.analyze(500,500,400,1,99);assert.equal(max.lower,0);console.timeEnd('max');
