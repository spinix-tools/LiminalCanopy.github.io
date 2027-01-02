const {readFileSync}=require('fs'),vm=require('vm'),assert=require('node:assert/strict');
const ctx=vm.createContext({});vm.runInContext(readFileSync(__dirname+'/index.html','utf8').match(/<script id="core">([\s\S]*?)<\/script>/)[1],ctx);
vm.runInContext(`
let seed=17;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n;}
function check(v,msg){if(!v)throw Error(msg);}
const sample=parse(SAMPLE),s=inspect(sample,1);check(s.safe===2&&s.scenarios.length===5,'sample');
for(let t=0;t<300;t++){
 const n=1+rnd(8),k=rnd(n+1),data={names:Array.from({length:n},(_,i)=>'P'+i),frames:Array.from({length:1+rnd(7)},()=>({req:[...new Set(Array.from({length:rnd(5)},()=>rnd(12)))],notes:Array.from({length:n},()=>rnd(5)===0?null:48+rnd(24))}))};
 const got=inspect(data,k),expected=[],bad=data.frames.map(()=>0);
 function visit(i,chosen){if(i===n){if(chosen.length!==k)return;let lost=0,broken=0;data.frames.forEach((f,j)=>{const miss=f.req.filter(p=>!f.notes.some((v,i)=>v!==null&&!chosen.includes(i)&&v%12===p)).length;if(miss){bad[j]++;broken++;lost+=miss}});expected.push({mask:chosen.reduce((a,b)=>a+2**b,0),bad:broken,lost});return;}visit(i+1,chosen);visit(i+1,[...chosen,i]);}visit(0,[]);
 expected.sort((a,b)=>b.lost-a.lost||b.bad-a.bad||a.mask-b.mask);check(JSON.stringify(expected)===JSON.stringify(got.scenarios),'scenarios '+t);check(JSON.stringify(bad)===JSON.stringify(got.risk.map(r=>r.bad)),'risk '+t);check(got.safe===expected.filter(x=>x.bad===0).length,'safe '+t);data.frames.forEach((f,j)=>{const c=f.req.map(p=>f.notes.filter(v=>v!==null&&v%12===p).length);check(got.risk[j].min===(c.length?Math.min(...c):null),'minimum '+t)});
}
check(pitch('Cb4',true)===59&&pitch('B#3',true)===60&&pitch('Db',false)===1,'enharmonic');check(inspect(parse('required | A\\nE | -'),0).baseline===1,'baseline');check(inspect(parse('required | A\\n- | -'),1).safe===1,'no requirement');check(inspect({names:Array.from({length:12},(_,i)=>'P'+i),frames:Array.from({length:64},()=>({req:[0],notes:Array(12).fill(60)}))},6).scenarios.length===924,'maximum');
for(const x of ['required | A | A\\nC | C4 | C4','required | A\\nC | C','required | A\\nC | C99','required | A\\nC']){let fail=false;try{parse(x)}catch{fail=true}check(fail,'invalid input');}
`,ctx);console.log('309 cases passed (300 enumerations, 9 fixed/boundary/input cases)');
