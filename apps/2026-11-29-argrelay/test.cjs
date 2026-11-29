const fs=require('node:fs'),assert=require('node:assert/strict'),vm=require('node:vm');
const html=fs.readFileSync(__dirname+'/index.html','utf8'),ctx=vm.createContext({});vm.runInContext(html.split('<script id="core">')[1].split('</script>')[0],ctx);
const {parseFormat:p,relay:r}=ctx;
assert.equal(r('%s %s %*.*f','%s %s %*.*f',[1,0,2]).text,'%2$s %1$s %5$*3$.*4$f');
assert.equal(r('%% %d','%05d %%',[0]).text,'%1$05d %%');assert.equal(r('%%','%%',[]).text,'%%');
assert.equal(r('%d','%05d',[0]).changes[0],1);
assert.throws(()=>r('%d %s','%s %d',[0,1]));assert.throws(()=>r('%s %s','%s %s',[0,0]));assert.throws(()=>r('%*d','%d',[0]));
for(const s of ['%n','%1$s','%','%ls','%#s','%.2c','%q','%65$d'])assert.throws(()=>p(s));
let seed=123;const rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;};
const tokens=[['%s',1],['%d',1],['%lld',1],['%*d',2],['%.*s',2],['%*.*f',3],['%05d',1]];
for(let k=0;k<250;k++){const n=1+rand(12),a=Array.from({length:n},()=>tokens[rand(tokens.length)]),order=a.map((_,i)=>i);for(let i=n-1;i>0;i--){const j=rand(i+1);[order[i],order[j]]=[order[j],order[i]];}let slot=1;const expected=a.map(([t,m])=>{const start=slot;slot+=m;let next=start;return '%'+(slot-1)+'$'+t.slice(1).replace(/\*/g,()=>'*'+next+++'$');});assert.equal(r(a.map(x=>x[0]).join(' '),order.map(i=>a[i][0]).join(' / '),order).text,order.map(i=>expected[i]).join(' / '));}
console.log('15 fixed checks + 250 permutation cases passed');
