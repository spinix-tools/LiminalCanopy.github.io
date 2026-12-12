'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const ctx={module:{exports:{}}};vm.runInNewContext(fs.readFileSync(__dirname+'/index.html','utf8').split('<script>')[1].split('</script>')[0],ctx);const {inspect}=ctx.module.exports;
const last=(...a)=>inspect(...a).at(-1), equal=(a,b)=>assert.equal(JSON.stringify(a),JSON.stringify(b));let n=0;
function check(f){f();n++}
check(()=>equal(last('3m 6m','3m','').reasons,['自己捨牌']));
check(()=>equal(last('3m 6m','9p','pass 3m\nother\npass 6m').reasons,['同巡']));
check(()=>assert.equal(last('3m 6m','9p','pass 3m\nother\npass 6m').before,'和了形・振聴制限あり'));
check(()=>equal(last('3m 6m','9p','pass 3m\ndraw\ndiscard 9s 3m 6m').reasons,[]));
check(()=>equal(last('3m 6m','9p','pass 3m\ncall\ndiscard 9s 3m 6m').reasons,[]));
check(()=>equal(last('3m 6m','3m','draw\ndiscard 9s 2p 5p').reasons,[]));
check(()=>equal(last('3m 6m','9p','draw\ndiscard 9s R 3m 6m\npass 3m\ndraw\ndiscard 1p 3m 6m').reasons,['立直後見逃し']));
check(()=>equal(last('3m 6m','3m','pass 6m').reasons,['自己捨牌','同巡']));
check(()=>equal(last('3m 6m','3m','draw\ndiscard 9s R 3m 6m\npass 3m').reasons,['自己捨牌','立直後見逃し']));
check(()=>assert.equal(last('-','-','pass 3m').status,'非聴牌'));
check(()=>assert.equal(last('3m','-','pass 4m').status,'振聴制限なし'));
check(()=>assert.equal(last('3m','-','pass 3m\ndraw').status,'自分の打牌待ち'));
const invalid=[['8z','-',''],['3m 3m','-',''],['3m','-','discard 1m 3m'],['3m','-','draw\npass 3m'],['3m','-','draw\ndiscard 1m R -'],['3m','-','draw\ndiscard 1m R 3m\ncall'],['3m','-','draw\ndiscard 1m R 3m\ndraw\ndiscard 1m 6m'],['3m','-','pass 3m 6m'],['3m','-','other x'],['3m','-','draw\ndiscard 1m R']];
for(const v of invalid)check(()=>assert.throws(()=>inspect(...v)));
// Exhaustive short prefixes: independent event-history oracle, no riichi and fixed wait.
let prefixes=0;function visit(events,turn,depth){const rs=inspect('3m','9p',events.join('\n'));let i=-1,j=-1;events.forEach((e,k)=>{if(e==='pass 3m')i=k;if(e==='draw'||e==='call')j=k});assert.equal(rs.at(-1).temp,i>j);assert.equal(rs.at(-1).phase,turn?'turn':'ready');prefixes++;if(depth)for(const e of turn?['discard 9s 3m']:['pass 3m','pass 4m','other','draw','call'])visit([...events,e],!turn&&(e==='draw'||e==='call'),depth-1)}visit([],false,6);
console.log(`${n} fixed/invalid checks; ${prefixes} prefix checks passed`);
