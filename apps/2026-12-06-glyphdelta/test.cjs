const fs=require('node:fs'),assert=require('node:assert/strict'),vm=require('node:vm');
const src=fs.readFileSync(__dirname+'/index.html','utf8').match(/<script id="core">([\s\S]*?)<\/script>/)[1];
const ctx=vm.createContext({});vm.runInContext(src,ctx);const {fontMap,audit}=ctx;
const has=s=>c=>s.includes(String.fromCodePoint(c));let rows=audit('AABCD E𠮷\uFE0F\n',[has('AB'),has('C')],[has('ACD'),has('B')]);
const by=Object.fromEntries(rows.map(x=>[x.ch,x]));for(const [c,k] of Object.entries({A:'stable',B:'down',C:'up',D:'gained',E:'missing','𠮷':'missing','\uFE0F':'review'}))assert.equal(by[c].kind,k);assert.equal(by.A.count,2);assert.equal(audit('X',[has('X')],[has('')])[0].kind,'lost');assert.throws(()=>fontMap(new ArrayBuffer(10)));
// FontTools independently supplies expected coverage for installed fonts.
let cases=0;for(const [path,points,expected] of JSON.parse(fs.readFileSync(process.argv[2],'utf8'))){let b=fs.readFileSync(path),lookup=fontMap(b.buffer.slice(b.byteOffset,b.byteOffset+b.byteLength));for(let i=0;i<points.length;i++){assert.equal(lookup(points[i]),expected[i],path+' U+'+points[i].toString(16));cases++}}
console.log('Audit: 10 assertions; fontTools comparisons: '+cases+' passed');
