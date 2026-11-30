const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const code=fs.readFileSync(__dirname+'/index.html','utf8').match(/<script id="core">([\s\S]*?)<\/script>/)[1];
const {range,version,accepts,plan}=vm.runInNewContext(code+'\n;({range,version,accepts,plan})');
const semver=require(process.env.SEMVER_PATH||'semver');
const rs=['*','1.x','1.2','1.2.*','^1.2.3','^0.2.3','^0.0.3','^0','^0.0','^0.2','^1','~1','~1.2','~1.2.3','0.1.2 - 2.0.0','>=1.0.0 <2.0.0','^0.2.0 || ^2.0.0','>1.0.0 <=2.0.0','=1.2.3','1.2.3','0.x.x'];
let count=0;for(const r of rs){const parsed=range(r);for(let a=0;a<4;a++)for(let b=0;b<5;b++)for(let c=0;c<6;c++){const v=[a,b,c].join('.');assert.equal(accepts(parsed,version(v)),semver.satisfies(v,r),r+' '+v);count++}}
for(const s of ['^1.2.3-beta','1.x.3','1.02','1.2.3 ||','>=1','latest'])assert.throws(()=>range(s));
const p=plan('1.0.0\n2.0.0\n2.1.0\n3.0.0','a\t^1\t^2\t2\nb\t^1 || ^2\t-\t3','2.0.0');assert.equal(p.best.version,'2.1.0');assert.equal(p.best.cost,2);assert.equal(p.rows[0].cost,null);assert.equal(plan('1.0.0','a\t*\t-\t1','2.0.0').best,null);assert.throws(()=>plan('1.0.0','a\t*\t-\t1\na\t*\t-\t1','1.0.0'));
// Exhaustively enumerate all update choices for a deterministic set of 100 fixtures.
let seed=43;const rand=n=>(seed=(Math.imul(seed,1664525)+1013904223)>>>0)%n;
for(let j=0;j<100;j++){const vs=['1.0.0','2.0.0','3.0.0'];const ps=Array.from({length:5},(_,i)=>({name:'p'+i,a:rs[rand(rs.length)],b:rs[rand(rs.length)],c:rand(9)}));const input=ps.map(p=>[p.name,p.a,p.b,p.c].join('\t')).join('\n');const result=plan(vs.join('\n'),input,'1.0.0');for(const row of result.rows){let best=null;for(let m=0;m<32;m++){let c=0,n=0,ok=true;ps.forEach((p,i)=>{const u=!!(m&(1<<i));if(!semver.satisfies(row.version,u?p.b:p.a))ok=false;if(u){c+=p.c;n++}});if(ok&&(!best||c<best.c||c===best.c&&n<best.n))best={c,n}}assert.equal(row.cost,best?best.c:null);if(best)assert.equal(row.changes.length,best.n)}}
console.log(`PASS: ${count} npm semver comparisons, 300 exhaustive candidate comparisons, validation and fixed plan assertions`);
