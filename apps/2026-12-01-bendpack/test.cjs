const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const code=fs.readFileSync(__dirname+'/index.html','utf8').split('<script id="core">')[1].split('</script>')[0];
const {parse,solve,conflict,sample}=vm.runInNewContext(code+'\n;({parse,solve,conflict,sample})');
const ex=parse(sample,'1,2');const r=solve(ex.notes,ex.channels);assert.equal(r.minimum,2);assert.equal(r.peak,4);assert.equal(r.feasible,true);
assert.equal(solve(ex.notes,[1]).feasible,false);
assert.equal(conflict({s:0,e:1,key:60,bend:0},{s:1,e:2,key:60,bend:0}),false);
for(const [x,c] of [['A,1,1,60,0','1'],['A,0,1,128,0','1'],['A,0,1,60,200','1'],['A,0,1,60,0','1,1'],['<x>,0,1,60,0','1']])assert.throws(()=>parse(x,c));
let seed=9371;const rand=n=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)%n);
function brute(ns){const c=[];for(let k=1;k<=ns.length;k++){function rec(i){if(i===ns.length)return true;for(let j=0;j<k;j++){if(ns.slice(0,i).some((b,l)=>c[l]===j&&Math.max(b.s,ns[i].s)<Math.min(b.e,ns[i].e)&&(b.key===ns[i].key||b.bend!==ns[i].bend)))continue;c[i]=j;if(rec(i+1))return true}return false}if(rec(0))return k}}
for(let i=0;i<500;i++){const ns=Array.from({length:1+rand(7)},(_,j)=>{const s=rand(6);return {id:String(j),s,e:s+1+rand(5),key:60+rand(3),bend:25*rand(3)}});const a=solve(ns,Array.from({length:16},(_,i)=>i+1));assert.equal(a.minimum,brute(ns));for(let j=0;j<ns.length;j++)for(let l=0;l<j;l++)if(conflict(ns[j],ns[l]))assert.notEqual(a.notes[j].channel,a.notes[l].channel)}
const max=Array.from({length:16},(_,i)=>({id:String(i),s:0,e:10,key:60,bend:i}));assert.equal(solve(max,Array.from({length:16},(_,i)=>i+1)).minimum,16);console.log('500 brute-force comparisons; sample 4 -> 2; 5 invalid cases; 16-note boundary: PASS');
