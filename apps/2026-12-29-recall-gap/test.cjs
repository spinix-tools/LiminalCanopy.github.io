const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const script=fs.readFileSync(__dirname+'/index.html','utf8').split('<script>')[1].split('</script>')[0];
const ctx={document:{getElementById:()=>({})}};vm.createContext(ctx);vm.runInContext(script,ctx);
const {plan,record,comparison}=ctx;let count=0;
for(let n=2;n<=12;n++)for(let k=0;k<30;k++){
 const names=Array.from({length:n},(_,i)=>'P'+i),steps=plan(names);assert.equal(steps.length,n*3);const s={steps,pos:0,data:names.map(()=>({}))};
 for(let i=0;i<n;i++){const a=steps.findIndex(x=>x.i===i&&x.p==='initial'),b=steps.findIndex(x=>x.i===i&&x.p==='warm'),c=steps.findIndex(x=>x.i===i&&x.p==='return');assert.equal(b,a+1);assert.equal(new Set(steps.slice(b+1,c).map(x=>x.i)).size,n-1);}
 steps.forEach((x,i)=>record(s,x.p==='warm'?2:1,i*1000));for(const d of s.data){assert.equal(comparison(d).delta,-1);assert.ok(comparison(d).seconds>=1);}assert.throws(()=>record(s,2,0));count++;
}
for(const x of [[],['x'],['a','a'],['a',' '],['a','x'.repeat(81)],Array.from({length:13},(_,i)=>''+i)]){assert.throws(()=>plan(x));count++;}
const s={steps:[{i:0,p:'warm'}],pos:0,data:[{}]};assert.throws(()=>record(s,3,0));assert.equal(s.pos,0);assert.equal(comparison({}),null);count++;
console.log(`${count} test cases passed`);
