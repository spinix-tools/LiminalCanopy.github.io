const fs=require('node:fs'),assert=require('node:assert/strict');
const source=fs.readFileSync(__dirname+'/index.html','utf8').match(/<script id="engine">([\s\S]*?)<\/script>/)[1];
const {audit,tagsFor}=new Function(source+';return {audit,tagsFor}')();
const U=i=>'https://example.test/'+i, TSV=a=>a.map(r=>r.join('\t')).join('\n');
const plan=TSV([['p','ja',U(1)],['p','en',U(2)],['p','x-default',U(1)],['h','ja',U(3)]]);
let a=audit(plan,TSV([[U(1),'JA',U(1)],[U(1),'en',U(3)],[U(1),'ja',U(1)],[U(2)],[U(9)]]));
assert.deepEqual(a.counts,{add:5,remove:1,duplicate:1,unknown:2});assert.equal(a.checked,2);assert.equal(a.matched,1);assert.match(a.issues.find(x=>x.type==='remove').reason,/別グループ/);assert.match(tagsFor(a.expected[0]),/x-default/);
assert.equal(audit(plan,'').counts.add,0);assert.equal(audit(plan,'').counts.unknown,3);
const invalid=[['', ''],[plan+'\np\tJA\t'+U(1),''],[plan+'\nx\tja\t'+U(1),''],['p\tbad\t'+U(1),''],['p\tja\t/relative',''],['p\tja\thttps://u:p@example.test',''],[plan,U(1)+'\t'],[plan,TSV([[U(1)],[U(1),'ja',U(1)]])]];for(const x of invalid)assert.throws(()=>audit(...x));
// Independent list-based multiset reference, deterministic random cases.
let seed=20261211;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n};let cases=0;
for(let k=0;k<400;k++){const expected=[['ja',U(1)],['en',U(2)],['x-default',U(1)]];const p=TSV(expected.map(x=>['p',...x]));const input=[];let adds=0,removes=0,dups=0,unknown=0;for(const s of [U(1),U(2)]){if(rnd(4)===0){unknown++;continue}const rows=[];for(let j=0,n=rnd(8);j<n;j++)rows.push([['ja','en','x-default'][rnd(3)],U(1+rnd(3))]);if(!rows.length)input.push([s]);else input.push(...rows.map(x=>[s,...x]));let rest=rows.slice();for(const [l,t] of expected){const i=rest.findIndex(x=>x[0]===l&&x[1]===t);if(i===-1)adds++;else rest.splice(i,1)}for(const [l,t] of rest){if(expected.some(x=>x[0]===l&&x[1]===t))dups++;else removes++}}assert.deepEqual(audit(p,TSV(input)).counts,{add:adds,remove:removes,duplicate:dups,unknown});cases++}
const big=TSV(Array.from({length:1000},(_,i)=>['g'+i,'ja',U(i)]));assert.equal(audit(big,'').counts.unknown,1000);assert.match(tagsFor({tags:[{lang:'ja',target:'https://example.test/?a=1&b=2'}]}),/&amp;/);
console.log('PASS: '+cases+' randomized reference cases, 8 invalid cases, fixed and 1000-page boundary tests');
