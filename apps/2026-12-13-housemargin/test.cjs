const fs=require('fs'),vm=require('vm'),assert=require('node:assert/strict');
const src=fs.readFileSync(__dirname+'/index.html','utf8').split('<script>')[1].split('const $=')[0];const {analyze}=vm.runInNewContext(src+'\n({analyze})');
function score(stones,values,H){const r=values.map((v,i)=>[v,stones[i].team]).filter(([v])=>v<=H).sort((a,b)=>a[0]-b[0]);if(!r.length)return 0;let first=r[0][1],opp=r.find(x=>x[1]!==first),n=r.filter(x=>x[1]===first&&(!opp||x[0]<opp[0])).length;return first==='R'?n:-n||0}
function brute(stones,H){let seen=new Set(),v=[];function visit(i){if(i===stones.length){seen.add(score(stones,v,H));return}for(let x=stones[i].lo;x<=stones[i].hi;x+=.5){v[i]=x;visit(i+1)}}visit(0);return [...seen].sort((a,b)=>a-b)}
let n=0;function check(s,H=5){let a=analyze(s,H);assert.deepEqual(Array.from(a,x=>x.score),brute(s,H));for(const x of a){assert.equal(score(s,x.distances,H),x.score);x.distances.forEach((d,i)=>assert.ok(d>=s[i].lo&&d<=s[i].hi))}n++}
let state=87651;const rnd=m=>{state=(Math.imul(state,1664525)+1013904223)>>>0;return (state>>>8)%m};
for(let z=0;z<1000;z++){let s=[];for(let i=0,len=rnd(6);i<len;i++){let lo=1+rnd(8);s.push({team:rnd(2)?'R':'B',lo,hi:lo+rnd(3)})}check(s)}
check([]);check([{team:'R',lo:5,hi:5},{team:'B',lo:6,hi:6}]);check([{team:'R',lo:5,hi:6},{team:'B',lo:5,hi:6}]);check([{team:'R',lo:1,hi:1},{team:'R',lo:3,hi:3},{team:'B',lo:3,hi:3}]);
const sample=[{team:'R',lo:950,hi:1050},{team:'R',lo:1010,hi:1150},{team:'B',lo:1000,hi:1100}];assert.deepEqual(Array.from(analyze(sample),x=>x.score),[-1,0,1,2]);
const max=Array.from({length:16},(_,i)=>({team:i<8?'R':'B',lo:1,hi:30000}));assert.deepEqual(Array.from(analyze(max),x=>x.score),Array.from({length:17},(_,i)=>i-8));
for(const s of [[{team:'X',lo:1,hi:2}],[{team:'R',lo:0,hi:2}],[{team:'R',lo:2,hi:1}],Array(9).fill({team:'R',lo:1,hi:2}),[{team:'B',lo:1.5,hi:3}],[{team:'B',lo:1,hi:30001}]])assert.throws(()=>analyze(s));
console.log(n+' oracle cases; sample, 16-stone boundary, 6 invalid inputs passed');
