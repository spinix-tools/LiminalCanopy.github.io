const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const html=fs.readFileSync(__dirname+'/index.html','utf8');const c=vm.createContext({});vm.runInContext(html.match(/<script id="engine">([\s\S]*?)<\/script>/)[1]+'\nthis.api={ip,fmt,parse,evaluate,compare};',c);const {ip,fmt,parse,evaluate,compare}=c.api;const root='example.test',p=s=>parse(s,root),r=s=>p(root+' v=spf1 '+s);let fixed=0;function check(f){f();fixed++}
check(()=>assert.equal(fmt(ip('255.255.255.255')),'255.255.255.255'));
check(()=>assert.throws(()=>ip('256.0.0.1')));
check(()=>assert.throws(()=>r('a -all')));
check(()=>assert.throws(()=>r('include:absent.test -all')));
check(()=>assert.throws(()=>r('ip4:192.0.2.0/33')));
check(()=>assert.equal(evaluate(r('-ip4:192.0.2.0/24 +all'),root,ip('192.0.2.1')).result,'fail'));
check(()=>assert.equal(evaluate(r(''),root,0).result,'neutral'));
check(()=>assert.equal(evaluate(p(root+' v=spf1 -all redirect=x.test\nx.test v=spf1 +all'),root,0).count,0));
check(()=>assert.equal(evaluate(p(root+' v=spf1 redirect=x.test\nx.test v=spf1 ~all'),root,0).result,'softfail'));
check(()=>assert.equal(evaluate(p(root+' v=spf1 -include:x.test +all\nx.test v=spf1 +all'),root,0).result,'fail'));
check(()=>assert.equal(evaluate(p(root+' v=spf1 include:x.test +all\nx.test v=spf1 -all'),root,0).result,'pass'));
check(()=>{const x=evaluate(r('include:example.test -all'),root,0);assert.equal(x.result,'permerror');assert.equal(x.count,11)});
check(()=>{const x=evaluate(p(root+' v=spf1 '+Array(10).fill('include:x.test').join(' ')+' +all\nx.test v=spf1 -all'),root,0);assert.equal(x.count,10);assert.equal(x.result,'pass')});
check(()=>{const x=compare(r('ip4:0.0.0.0/0 -all'),r('-all'),root);assert.equal(x.loss,2**32);assert.equal(x.rows.length,1)});
check(()=>{const x=compare(r('-all'),r('include:example.test -all'),root);assert.equal(x.over,2**32)});
check(()=>{const x=compare(r('ip4:192.0.2.0/24 -all'),r('ip4:192.0.2.0/25 -all'),root);assert.equal(x.loss,128);assert.equal(x.gain,0);assert.equal(x.rows.reduce((s,t)=>s+t.hi-t.lo,0),2**32)});
let seed=83491;const rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed/2**32*n)};for(let i=0;i<200;i++){const gen=()=>Array.from({length:8},()=>({start:rand(256),prefix:24+rand(9),yes:!!rand(2)}));const a=gen(),b=gen();const rec=l=>r(l.map(t=>(t.yes?'+':'-')+'ip4:192.0.2.'+t.start+'/'+t.prefix).join(' ')+' -all');const oracle=(l,n)=>l.find(t=>Math.floor(t.start/2**(32-t.prefix))===Math.floor(n/2**(32-t.prefix)))?.yes?'pass':'fail';let gain=0,loss=0;for(let n=0;n<256;n++){const x=oracle(a,n),y=oracle(b,n);gain+=x!=='pass'&&y==='pass';loss+=x==='pass'&&y!=='pass'}const out=compare(rec(a),rec(b),root);assert.equal(out.gain,gain);assert.equal(out.loss,loss)}console.log(`${fixed} fixed + 200 generated cases passed`);
