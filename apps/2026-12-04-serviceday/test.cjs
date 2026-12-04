const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const core=fs.readFileSync(__dirname+'/index.html','utf8').match(/<script id="core">([\s\S]*?)<\/script>/)[1];
const ctx=vm.createContext({});vm.runInContext(core+'\nthis.api={audit,csv,date,SAMPLE};',ctx);const {audit,csv,date,SAMPLE}=ctx.api;
const plain=x=>JSON.parse(JSON.stringify(x));
assert.deepEqual(plain(audit(SAMPLE).rows.map(r=>[r.status,r.actual])),[['pass',3],['fail',4],['pass',1],['pass',1],['pass',1],['unknown',0],['unknown',null]]);
assert.equal(audit(SAMPLE).rows[1].delta,1);
assert.deepEqual(plain(csv('\uFEFFa,b\r\n"one,two","a""b"\r\n"new\nline",z',['a','b'],2)),[{a:'one,two',b:'a"b'},{a:'new\nline',b:'z'}]);
assert.equal(date('20240229').getUTCDate(),29);
const only={calendar:'',exceptions:'service_id,date,exception_type\nX,20261201,1\nX,20261203,1',trips:'route_id,service_id,trip_id\nA,X,1',expect:'date,route_id,min,max\n20261202,A,0,0'};assert.equal(audit(only).rows[0].status,'pass');
const bad=[{expect:SAMPLE.expect+'\n20261230,A,0,1'},{expect:'date,route_id,min,max\n20270229,A,1,1'},{expect:'date,route_id,min,max\n20261201,A,2,1'},{trips:SAMPLE.trips+'\nA,WD,A1'},{trips:SAMPLE.trips+'\nA,Z,Z1'},{exceptions:SAMPLE.exceptions+'\nWE,20261231,2'},{calendar:SAMPLE.calendar+'\nWD,1,1,1,1,1,0,0,20261201,20270131'},{exceptions:'service_id,date,exception_type\nWD,20261231,3'},{expect:'date,route_id,min,max\n20261201,"A,0,0'}];bad.forEach(p=>assert.throws(()=>audit({...SAMPLE,...p})));
let seed=17;const rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed/4294967296*n);};let checks=0;
for(let k=0;k<300;k++){
 const cal=[],exc=[],trips=[],exp=[],expected=[];
 for(let s=0;s<4;s++){const flags=Array.from({length:7},()=>rand(11)%2);cal.push({s,flags});for(let d=1;d<=7;d++)if(rand(4)===0)exc.push({s,d,x:rand(2)+1});}
 for(let i=0;i<20;i++)trips.push({r:i%2,s:rand(4),i});
 for(let d=1;d<=7;d++)for(let r=0;r<2;r++){
   const base=trips.filter(t=>t.r===r&&cal[t.s].flags[d-1]).length;
   const active=trips.filter(t=>{if(t.r!==r)return false;const e=exc.find(x=>x.s===t.s&&x.d===d);return e?e.x===1:cal[t.s].flags[d-1]===1;}).length;
   const min=rand(11),max=min+rand(5);exp.push(['202612'+String(d+6).padStart(2,'0'),r,min,max].join(','));expected.push([base,active,active>=min&&active<=max?'pass':'fail']);
 }
 // 2026-12-07 is Monday. Independent per-trip enumeration vs grouped count.
 const ds=d=>'202612'+String(d+6).padStart(2,'0');const input={calendar:SAMPLE.calendar.split('\n')[0]+'\n'+cal.map(c=>[c.s,...c.flags,ds(1),ds(7)].join(',')).join('\n'),exceptions:SAMPLE.exceptions.split('\n')[0]+'\n'+exc.map(e=>[e.s,ds(e.d),e.x].join(',')).join('\n'),trips:SAMPLE.trips.split('\n')[0]+'\n'+trips.map(t=>[t.r,t.s,t.i].join(',')).join('\n'),expect:SAMPLE.expect.split('\n')[0]+'\n'+exp.join('\n')};
 assert.deepEqual(plain(audit(input).rows.map(r=>[r.base,r.actual,r.status])),expected);checks+=expected.length;
}
const large={...SAMPLE,trips:'route_id,service_id,trip_id\n'+Array.from({length:20000},(_,i)=>'A,WD,T'+i).join('\n'),expect:'date,route_id,min,max\n20261230,A,20000,20000'};assert.equal(audit(large).rows[0].actual,20000);
console.log('PASS: 5 fixed checks, 9 rejected inputs, 300 generated cases / '+checks+' date-route comparisons, 20,000-trip boundary');
