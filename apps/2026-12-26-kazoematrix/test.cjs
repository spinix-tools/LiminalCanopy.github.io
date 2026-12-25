const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');const html=fs.readFileSync(__dirname+'/index.html','utf8');const source=html.match(/<script id="core">([\s\S]*?)<\/script>/)[1];vm.runInNewContext(source+`
assert.equal(items.length,24);assert.equal(new Set(items.map(q=>q.id)).size,24);
assert.equal(correct(items.find(q=>q.id==='3本'),'サンボン'),true);
assert.equal(correct(items.find(q=>q.id==='3本'),'さんほん'),false);
assert.equal(correct(items.find(q=>q.id==='8本'),'はちほん'),true);
assert.equal(correct(items.find(q=>q.id==='10匹'),'じっぴき'),true);
assert.equal(correct(items.find(q=>q.id==='6冊'),'ろっさつ'),false);
const s={};for(const q of items)record(s,q,q.c!=='本',false);assert.equal(summary(s).first,18);assert.equal(summary(s).mixed.length,6);assert.equal(missed(s).length,6);
const q=missed(s)[0];record(s,q,true,true);assert.equal(s[q.id].first,false);assert.equal(summary(s).fixed,1);assert.equal(missed(s).length,5);record(s,q,true,false);assert.equal(s[q.id].first,false);
for(let i=0;i<100;i++){const a=shuffled(items);assert.equal(new Set(a.map(q=>q.id)).size,24);assert.equal(a.length,24);}
console.log('PASS: 14 fixed assertions + 100 shuffle checks (2 assertions each)');`,{assert,console});
