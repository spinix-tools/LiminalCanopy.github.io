const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const ctx=vm.createContext({});vm.runInContext(fs.readFileSync(__dirname+'/index.html','utf8').match(/<script id="core">([\s\S]*?)<\/script>/)[1],ctx);
let seed=7;const rand=n=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)%n);
function brute(r){const B=[0];r.forEach(x=>B.push(B.at(-1)+x.b));let best=Infinity;function walk(i,p,c){if(i===r.length){if(p===B.at(-1))best=Math.min(best,c);return}for(let q=p+1;q<=B.at(-1);q++){let d=q-p-r[i].a;if(d<r[i].l||d>r[i].h||((r[i].f||i===r.length-1)&&q!==B[i+1]))continue;walk(i+1,q,Math.max(c,Math.abs(q-B[i+1])));}}walk(0,0,0);return best===Infinity?null:best;}
for(let k=0;k<600;k++){const r=Array.from({length:1+rand(5)},()=>{const a=1+rand(5),b=1+rand(5),l=rand(7)-3;return {a,b,l,h:l+rand(5),f:rand(4)===0?1:0}}),x=ctx.solve(r);assert.equal(x?.maxShift??null,brute(r));if(x){assert.equal(x.rows.reduce((s,v)=>s+v.proposed,0),x.totalB);for(const v of x.rows){assert(v.proposed>0&&v.afterEase>=v.l&&v.afterEase<=v.h);if(v.f)assert.equal(v.shift,0);assert(Math.abs(v.shift)<=x.maxShift)}}}
const sample=ctx.parse('100,100,0,0,0\n120,132,4,8,0\n130,118,4,8,0\n100,112,0,0,1');assert.equal(ctx.solve(sample).maxShift,12);sample[2].f=1;assert.equal(ctx.solve(sample),null);
for(const s of ['', '1,2,0,1','0,1,0,0,0','1,1,2,1,0','1,1,0,0,2','1.5,2,0,1,0'])assert.throws(()=>ctx.parse(s));
assert.equal(ctx.solve(Array.from({length:30},()=>({a:3333,b:3333,l:0,h:0,f:0}))).maxShift,0);
console.log('PASS: 600 brute-force comparisons, sample, locked infeasibility, 6 invalid inputs, 30 zones / 99,990 mm.');
