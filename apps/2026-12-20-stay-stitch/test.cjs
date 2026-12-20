const fs=require('node:fs'),assert=require('node:assert/strict');
const html=fs.readFileSync(__dirname+'/index.html','utf8');
const engine=html.match(/<script id="engine">([\s\S]*?)<\/script>/)[1];
const {parse,solve,money,boundary}=new Function(engine+'\nreturn {parse,solve,money,boundary};')();
let fixed=0;function eq(a,b){assert.equal(a,b);fixed++;}
const data=parse(3,'A|1|2|x|10|yes\nB|2|4|x|20|yes\nC|2|4|y|5|no\nD|1|4|x|50|yes','A>B');
eq(solve(data).price,1500);eq(solve(data,{m:2000}).price,3000);eq(solve(data,{strict:true}).price,3000);eq(solve(data,{flex:true}).price,3000);eq(solve(data,{single:true}).price,5000);eq(solve(parse(2,'A|1|2|x|1|yes','')),null);eq(money('12.09'),1209);eq(solve(parse(2,'A|1|2|x|1|yes\nB|2|3|x|1|yes',''),{strict:true}),null);
for(const f of [()=>parse(2,'A|1|2|x|1|yes\nA|2|3|x|1|yes',''),()=>parse(2,'A|1|2|x|1|yes\nB|2|3|y|1|yes','A>B'),()=>money('-1'),()=>parse(2,'A|1|4|x|1|yes','')]){assert.throws(f);fixed++;}
let seed=82;const rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
function brute(data,opt){let best=null;function visit(day,path,price,score,risk){if(day===data.n+1){const v=[score,price,risk,path.length];if(!best||v.some((x,i)=>x<best[i]&&v.slice(0,i).every((y,j)=>y===best[j])))best=v;return;}for(const x of data.q){if(x.s!==day||(opt.flex&&!x.refund)||(opt.single&&path.length))continue;const a=path.at(-1);const kind=!a?'confirmed':a.group!==x.group?'move':data.confirmed.has(a.id+'>'+x.id)?'confirmed':'unknown';if(opt.strict&&kind!=='confirmed')continue;visit(x.e,[...path,x],price+x.price,score+x.price+(kind==='move'?opt.m:kind==='unknown'?opt.u:0),risk+Number(kind!=='confirmed'));}}visit(1,[],0,0,0);return best;}
for(let i=0;i<400;i++){const n=1+rand(6),q=[];for(let j=0;j<15;j++){const s=1+rand(n),e=s+1+rand(n+1-s);q.push({id:'Q'+j,s,e,group:'G'+rand(3),price:rand(400),refund:!!rand(2)});}const confirmed=new Set();for(const a of q)for(const b of q)if(a.e===b.s&&a.group===b.group&&rand(3)===0)confirmed.add(a.id+'>'+b.id);const d={n,q,confirmed};const opt={u:rand(200),m:rand(200),strict:!!rand(2),single:rand(4)===0,flex:rand(3)===0};const r=solve(d,opt);assert.deepEqual(r?[r.score,r.price,r.move+r.unknown,r.path.length]:null,brute(d,opt));}
console.log(`${fixed} fixed cases; 400 exhaustive comparisons passed`);
