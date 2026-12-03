const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const {parse,align}=vm.runInNewContext(fs.readFileSync(__dirname+'/index.html','utf8').match(/<script id="core">([\s\S]*?)<\/script>/)[1]+';({parse,align})');
const eq=(a,b)=>assert.equal(JSON.stringify(a),JSON.stringify(b));
eq(parse('(;GM[1]SZ[9]C[x\\]y;B[zz\\]z];B[aa];W[])'),{size:9,moves:['B:aa','W:pass']});
eq(parse('(;SZ[19];B[tt];W[ss])').moves,['B:pass','W:ss']);
eq(parse('(;SZ[13];B[mm];C[comment];W[aa])').moves,['B:mm','W:aa']);
for(const s of ['(;SZ[9];B[jj])','(;SZ[9]AB[aa];W[bb])','(;SZ[9](;B[aa])(;B[bb]))','(;B[aa])(;B[bb])','(;B[aa]W[bb])','(;B[aa][bb])','(;B[aa]B[bb])','(;C[bad)','(;GM[2])','(;SZ[8])','(;PL[W])'])assert.throws(()=>parse(s));
const sample=align(['B:dd','W:ff','B:cc','W:pass','B:ee','W:gg'],['B:dd','W:ff','B:cd','B:ee','W:gg']);assert.equal(sample.cost,2);eq(sample.rows.map(r=>r.type),['equal','equal','change','remove','equal','equal']);
let seed=19;const rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n};const alphabet=['B:aa','W:bb','B:cc','W:pass'];
function brute(a,b){if(!a.length)return 1024*b.length;if(!b.length)return 1024*a.length;return Math.min(1024+brute(a.slice(1),b),1024+brute(a,b.slice(1)),(a[0]===b[0]?0:1024+Number(a[0][0]!==b[0][0]))+brute(a.slice(1),b.slice(1)));}
for(let k=0;k<300;k++){const a=Array.from({length:rand(6)},()=>alphabet[rand(4)]),b=Array.from({length:rand(6)},()=>alphabet[rand(4)]),r=align(a,b);assert.equal(r.cost*1024+r.rows.filter(x=>x.type==='change'&&x.a[0]!==x.b[0]).length,brute(a,b));eq(r.rows.filter(x=>x.ai).map(x=>x.a),a);eq(r.rows.filter(x=>x.bi).map(x=>x.b),b);assert.equal(r.rows.filter(x=>x.type!=='equal').length,r.cost);}
const long='(;SZ[19]'+(';B[aa];W[bb]').repeat(300)+')';assert.equal(parse(long).moves.length,600);assert.throws(()=>parse(long.slice(0,-1)+';B[cc])'));assert.equal(align(parse(long).moves,parse(long).moves).cost,0);
console.log('PASS: 300 recursive brute-force comparisons, 3 parser cases, 11 rejection cases, sample and 600-move boundary');
