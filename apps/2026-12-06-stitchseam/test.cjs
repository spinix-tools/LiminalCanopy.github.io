const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const script=fs.readFileSync(__dirname+'/index.html','utf8').match(/<script id="core">([\s\S]*?)<\/script>/)[1];
const api=vm.runInNewContext(script+'\nStitchSeam');
const plain=x=>JSON.parse(JSON.stringify(x));
const a=api.parse('ABBCDA\nBCADAB\nCADBBC\nDBACCD'),b=api.parse('CDAEF\nDABEF\nBBXEF\nCCDEF');
assert.deepEqual(plain(api.search(a,b,2,1,6)[0]),{dx:3,dy:0,overlap:3,match:11,mismatch:1,unknown:0,known:12});
assert.deepEqual(plain(api.merge(a,b,{dx:3,dy:0}).rows),['ABBCDAEF','BCADABEF','CADBB!EF','DBACCDEF']);
assert.equal(api.score(['A?'],['?A'],0,0).unknown,2);
assert.deepEqual(plain(api.merge(['A?'],['?B'],{dx:0,dy:0}).rows),['AB']);
assert.deepEqual(plain(api.merge(['AA','BB'],['CC'],{dx:1,dy:-1}).rows),['?CC','AA?','BB?']);
assert.equal(api.search(['?'],['A'],1,0,1).length,0);
assert.equal(api.search(['AAAA','AAAA'],['AAAA','AAAA'],1,1,1).filter(c=>c.mismatch===0).length,12);
for(const s of ['', 'AA\nA','<x>','a','A'.repeat(81),'A\n\nB'])assert.throws(()=>api.parse(s));
for(const args of [[0,1,1],[1,21,1],[1,1,0],[1,1.5,1]])assert.throws(()=>api.search(a,b,...args));
let seed=913;function rand(n){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed%n}function grid(){const w=1+rand(7),h=1+rand(7);return Array.from({length:h},()=>Array.from({length:w},()=> 'ABC.?'[rand(5)]).join(''))}
for(let t=0;t<600;t++){const A=grid(),B=grid(),ref=[];for(let dx=0;dx<A[0].length;dx++){const w=A[0].length-dx;if(w>B[0].length)continue;for(let dy=-3;dy<=3;dy++){let match=0,mismatch=0,unknown=0;for(let y=0;y<B.length;y++)for(let x=0;x<B[y].length;x++){const u=A[y+dy]?.[x+dx],v=B[y][x];if(u===undefined)continue;if(u==='?'||v==='?')unknown++;else if(u===v)match++;else mismatch++}if(match+mismatch)ref.push({dx,dy,overlap:w,match,mismatch,unknown,known:match+mismatch})}}ref.sort((u,v)=>u.mismatch/u.known-v.mismatch/v.known||v.known-u.known||Math.abs(u.dy)-Math.abs(v.dy)||u.dx-v.dx||u.dy-v.dy);assert.deepEqual(plain(api.search(A,B,1,3,1)),ref);for(const c of ref){const m=api.merge(A,B,c);assert.equal(m.rows.join('').split('!').length-1,c.mismatch)}}
const large=Array(80).fill('A'.repeat(80));assert.equal(api.search(large,large,1,20,1).length,3280);console.log('PASS: 600 generated reference comparisons, fixed examples, 10 rejected inputs, max 80x80/3280 candidates');
