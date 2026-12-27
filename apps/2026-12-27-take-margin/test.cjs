const assert=require('node:assert/strict'),fs=require('node:fs');
const src=fs.readFileSync(__dirname+'/index.html','utf8').split('<script>')[1].split('const $=')[0];
const {measure,audit,wav,sample}=new Function(src+';return {measure,audit,wav,sample}')();
let state=17,rand=n=>((state=(Math.imul(state,1664525)+1013904223)>>>0)%n);
for(let i=0;i<500;i++){let rate=8000+rand(10000),peak=Uint16Array.from({length:1+rand(300)},()=>rand(32769)),t={rate,peak},db=-90+rand(90),pad=rand(10);let hits=[...peak].map((x,j)=>20*Math.log10(x/32768)>=db?j:-1).filter(x=>x>=0),p=Math.ceil(pad*rate/1000),expected=null;if(hits.length){let start=Math.max(0,hits[0]-p),end=Math.min(peak.length,hits.at(-1)+1+p);expected={start,end,frames:end-start}}assert.deepEqual(measure(t,db,pad),expected)}
assert.deepEqual(sample().map(t=>audit(t,t.target,-50,-30,100).status),['conservative','sensitive','over']);
let silence={rate:8000,peak:new Uint16Array(8000)};assert.equal(audit(silence,500,-50,-30,0).status,'unknown');assert.equal(audit(silence,1000,-50,-30,0).status,'original');
function pcm(){let b=new ArrayBuffer(52),d=new DataView(b),s=(p,x)=>[...x].forEach((c,i)=>d.setUint8(p+i,c.charCodeAt(0))),u=(p,x)=>d.setUint32(p,x,true),h=(p,x)=>d.setUint16(p,x,true);s(0,'RIFF');u(4,44);s(8,'WAVE');s(12,'fmt ');u(16,16);h(20,1);h(22,2);u(24,8000);u(28,32000);h(32,4);h(34,16);s(36,'data');u(40,8);h(44,1);h(46,32768);h(48,50);h(50,0);return b}
assert.deepEqual([...wav(pcm()).peak],[32768,50]);assert.throws(()=>wav(new ArrayBuffer(4)));let b=pcm();new DataView(b).setUint16(34,24,true);assert.throws(()=>wav(b));
console.log('PASS: 500 reference comparisons + 6 fixed assertions');
