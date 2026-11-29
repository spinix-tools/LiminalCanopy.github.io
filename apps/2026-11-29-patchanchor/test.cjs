const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');const ctx=vm.createContext({});vm.runInContext(fs.readFileSync(__dirname+'/index.html','utf8').match(/<script id="core">([\s\S]*?)<\/script>/)[1]+';globalThis.api={parse,solve,SAMPLE}',ctx);const {parse,solve,SAMPLE}=ctx.api;
let fixed=0;function test(fn){fn();fixed++}
test(()=>{const p=solve(parse(SAMPLE,0),0);assert.equal(p.moves,1);assert.equal(p.shift,4);assert.equal(p.plan[1].newStart,21)});
test(()=>assert.equal(solve(parse('a,1,2,4,1\nb,3,2,2,1',0),0),null));
test(()=>assert.equal(solve(parse('a,1,2,2,0\nb,3,2,2,0',0),0).moves,0));
test(()=>assert.throws(()=>parse('a,1,2,2,0\nb,2,2,2,0',0)));
test(()=>assert.throws(()=>parse('a,1,2,2,0\na,3,2,2,0',0)));
test(()=>assert.throws(()=>parse('a,512,2,2,0',0)));
test(()=>assert.throws(()=>parse('a,1,2,2,0',-1)));
test(()=>{const items=Array.from({length:128},(_,i)=>({id:'f'+i,start:i*4+1,old:4,width:4,lock:i%2===0}));assert.equal(solve(items,0).moves,0)});
function brute(a,g,cap){let best=null;function f(i,min,m,d){if(i===a.length){if(!best||m<best[0]||m===best[0]&&d<best[1])best=[m,d];return}const x=a[i];for(let s=min;s+x.width-1<=cap;s++){if(x.lock&&s!==x.start)continue;f(i+1,s+x.width+g,m+Number(s!==x.start),d+Math.abs(s-x.start))}}f(0,1,0,0);return best}
let seed=1847;function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}for(let t=0;t<500;t++){const cap=8+rand(6),n=1+rand(4),a=Array.from({length:n},(_,i)=>({id:'f'+i,start:1+i*2,old:1,width:1+rand(4),lock:rand(5)===0})),g=rand(3),p=solve(a,g,cap),b=brute(a,g,cap);assert.deepEqual(p?[p.moves,p.shift]:null,b);if(p){let end=1;for(const x of p.plan){assert.ok(x.newStart>=end&&x.newEnd<=cap);if(x.lock)assert.equal(x.newStart,x.start);assert.equal(x.newEnd-x.newStart+1,x.width);end=x.newEnd+1+g}}}console.log(`${fixed} fixed tests; 500 exhaustive comparisons PASS`);
