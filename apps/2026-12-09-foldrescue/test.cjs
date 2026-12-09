const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const c={};vm.createContext(c);vm.runInContext(fs.readFileSync(__dirname+'/index.html','utf8').match(/<script id="engine">([\s\S]*?)<\/script>/)[1],c);
const plain=x=>JSON.parse(JSON.stringify(x));let n=0;
for(let pages=1;pages<=120;pages++)for(let size=1;size<=10;size++)for(const binding of ['left','right']){
 const edited=Array.from({length:pages},(_,i)=>i+1).filter(p=>p%7===1),damaged=Math.ceil(pages/4),r=plain(c.plan(pages,size,binding,edited.join(','),String(damaged)));
 // Independent construction: split each padded signature into successive front/back leaves, then pair outside-in.
 const expected=[];let global=0;for(let base=0;base<pages;base+=size*4){const count=Math.min(size*4,pages-base),p=Array.from({length:Math.ceil(count/4)*4},(_,i)=>i<count?base+i+1:null);while(p.length){const a=p.shift(),b=p.shift(),d=p.pop(),e=p.pop();let front=[d,a],back=[b,e];if(binding==='right'){front=front.reverse();back=back.reverse()}expected.push({id:++global,front,back})}}
 assert.deepEqual(r.sheets.map(({id,front,back})=>({id,front,back})),expected);const want=expected.filter(s=>s.id===damaged||[...s.front,...s.back].some(p=>edited.includes(p)));assert.deepEqual(r.selected.map(s=>s.id),want.map(s=>s.id));assert.equal(r.saved,expected.length-want.length);assert.equal(r.extra,want.flatMap(s=>[...s.front,...s.back]).filter(p=>p!==null&&!edited.includes(p)).length);assert.deepEqual([...c.parseRange(r.range,expected.length*2)],want.flatMap(s=>[2*s.id-1,2*s.id]));n++;
}
for(const args of [[0,3,'left','',''],[8,0,'left','',''],[8,3,'x','',''],[8,3,'left','9',''],[8,3,'left','5-3',''],[8,3,'left','','3']])assert.throws(()=>c.plan(...args));
const sample=plain(c.plan(22,3,'left','2,7-8,19','5'));assert.equal(sample.range,'1-2,5-6,9-12');assert.equal(sample.saved,2);assert.equal(sample.extra,12);assert.equal(c.plan(1000,250,'right','','').saved,250);assert.equal(c.csvText(c.plan(4,1,'left','','')).trim().split('\n').length,1);console.log(`${n} layout/recovery cases, 6 invalid inputs, sample/limit/empty checks passed`);
