const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const html=fs.readFileSync(__dirname+'/index.html','utf8');const c=vm.createContext({});vm.runInContext(html.match(/<script id="core">([\s\S]*?)<\/script>/)[1]+'\nthis.api={audit,condition,chord};',c);const {audit,condition,chord}=c.api;
const plain=x=>JSON.parse(JSON.stringify(x));
assert.deepEqual(plain(chord('Shift+Ctrl+K Ctrl+C')),['ctrl+shift+k','ctrl+c']);
assert.throws(()=>chord('ctrl+ctrl+k'));assert.throws(()=>chord('x y z a b'));
assert.throws(()=>audit('a','a & !a','',''));assert.throws(()=>audit('a','*','x;k;b',''));assert.throws(()=>audit('a','*','x;k;*\nx;k;*',''));
let r=audit('a,b','*','x;k;a\ny;k;b','x;k;*\ny;k;b');assert.deepEqual(plain(r.rows[0].added),[2]);assert.deepEqual(plain(r.rows[0].old),[3]);
r=audit('a','*','x;k;a\ny;k c;!a','x;k;a\ny;k c;*');assert.equal(r.rows[0].kind,'prefix');assert.deepEqual(plain(r.rows[0].added),[1]);
r=audit('a','*','x;k;a & !a','');assert.equal(r.before[0].states.length,0);
let count=0;const expr=['*','a','!a','b','!b','a & b','a | b','a & !a'];const independent=[()=>true,(a,b)=>a,(a,b)=>!a,(a,b)=>b,(a,b)=>!b,(a,b)=>a&&b,(a,b)=>a||b,()=>false];
for(let i=0;i<8;i++)for(let j=0;j<8;j++)for(let k=0;k<8;k++){r=audit('a,b','!a | !b',`x;k;${expr[i]}\ny;k c;${expr[j]}`,`x;k;${expr[k]}\ny;k c;${expr[j]}`);const old=[],next=[];for(let m=0;m<3;m++){const a=!!(m&1),b=!!(m&2);if(independent[i](a,b)&&independent[j](a,b))old.push(m);if(independent[k](a,b)&&independent[j](a,b))next.push(m)}assert.deepEqual(plain(r.rows[0]?.old||[]),old);assert.deepEqual(plain(r.rows[0]?.next||[]),next);assert.deepEqual(plain(r.rows[0]?.added||[]),next.filter(m=>!old.includes(m)));assert.deepEqual(plain(r.rows[0]?.removed||[]),old.filter(m=>!next.includes(m)));count++}
r=audit('a,b,c,d,e,f,g,h','*','',Array.from({length:80},(_,i)=>`id${i};k;*`).join('\n'));assert.equal(r.worlds.length,256);assert.equal(r.rows.length,3160);assert.equal(r.rows.reduce((s,x)=>s+x.added.length,0),808960);
console.log('PASS: 512 independent truth-table cases, fixed assertions, max 80 bindings / 256 worlds');
