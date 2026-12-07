const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const code=fs.readFileSync(__dirname+'/index.html','utf8').split('<script id="core">')[1].split('</script>')[0];
const audit=vm.runInNewContext(code+'\naudit');
const cases=[
 ['{{c1::東京}} 東京',1,1],['{{c1::東京}} {{c1::東京}}',1,0],['{{c1::東京}} {{c2::東京}}',2,2],['{{c1::H2O::Ｈ２Ｏ}}',1,1],['{{c1::abc}} a{{c2::bc}}',2,2],['{{c1::abc}} a{{c1::x}}bc',1,0],['{{c1::a b}} A   B',1,1],['{{c1::月}}\n\n{{c3::火}}',2,0],['{{c1::x::y}} {{c1::y::x}}',1,2],['{{c1::x}} <script>x</script>',1,1]
];
for(const [s,n,f] of cases){const r=audit(s);assert.equal(r.length,n,s);assert.equal(r.reduce((a,c)=>a+c.findings.length,0),f,s)}
for(const s of ['','no cloze','{{c0::x}}','{{c01::x}}','{{c1::}}','{{c1::x','{{c1::{{c2::x}}}}','{{c1,2::x}}','{{c1::x::y::z}}','}} {{c1::x}}','{{c1::x}}'.repeat(31),'\n'.repeat(101),'x'.repeat(30001)])assert.throws(()=>audit(s),undefined,s.slice(0,40));
// Enumerate masks for repeated and distinct tokens; independently count visible regions.
for(let mask=0;mask<256;mask++){
 const ids=Array.from({length:8},(_,i)=>1+((mask>>i)&1));const s=ids.map(id=>'{{c'+id+'::TOKEN}}').join(' ');const r=audit(s);
 for(const c of r){let runs=0,active=false;for(const id of ids){if(id===c.id)active=false;else if(!active){runs++;active=true}}assert.equal(c.findings.length,runs)}
}
console.log('PASS: 10 fixed, 13 rejects, 256 generated cases');
