const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const ctx=vm.createContext({});vm.runInContext(fs.readFileSync(__dirname+'/index.html','utf8').split('<script>')[1].split('</script>')[0]+'\nthis.api={audit,layout,bindings,SAMPLES}',ctx);const {audit,SAMPLES}=ctx.api;
let n=0;function test(name,fn){fn();n++;console.log('PASS '+name)}
const r=audit(SAMPLES.src,SAMPLES.dst,SAMPLES.bindings);
test('same /',()=>assert.equal(r[0].status,'維持'));
test('shifted @ loses binding, candidate changes shift',()=>{assert.equal(r[1].status,'先で候補なし');assert.equal(r[1].candidates[0].code,'BracketLeft');assert.equal(r[1].candidates[0].mods.join('+'),'Ctrl')});
test('physical Digit2 keeps position, changes character',()=>{assert.equal(r[2].status,'文字が変化・未定義');assert.equal(r[2].same[0].key,'"')});
test('logical bracket moves position',()=>assert.equal(r[3].status,'物理位置が変化'));
test('plus candidate changes physical position',()=>assert.equal(r[5].after[0].code,'Semicolon'));
test('multiple positions',()=>assert.equal(audit('KeyA\ta\tA','KeyA\ta\tA\nKeyB\ta\tB','x\tkey\t-\ta')[0].after.length,2));
test('missing source',()=>assert.equal(audit('KeyA\ta\tA','KeyA\ta\tA','x\tkey\t-\tz')[0].status,'元で候補なし'));
test('missing destination position',()=>assert.equal(audit('KeyA\ta\tA','KeyB\tb\tB','x\tcode\t-\tKeyA')[0].same[0].key,null));
test('undefined shifted char',()=>assert.equal(audit('KeyA\ta\tA','KeyA\ta\t','x\tcode\tShift\tKeyA')[0].status,'文字が変化・未定義'));
test('duplicate physical code rejected',()=>assert.throws(()=>ctx.api.layout('KeyA\ta\tA\nKeyA\tb\tB')));
test('duplicate modifier rejected',()=>assert.throws(()=>ctx.api.bindings('x\tkey\tCtrl+Ctrl\ta')));
test('invalid mode rejected',()=>assert.throws(()=>ctx.api.bindings('x\ttext\t-\ta')));
test('200/201 boundary',()=>{const s=Array.from({length:200},(_,i)=>`K${i}\ta\tA`).join('\n');assert.equal(ctx.api.layout(s).size,200);assert.throws(()=>ctx.api.layout(s+'\nK200\ta\tA'));});
test('case-sensitive key',()=>assert.equal(audit('KeyA\ta\tA','KeyA\ta\tA','x\tkey\t-\tA')[0].before.length,0));
console.log(n+'/'+n+' passed');
