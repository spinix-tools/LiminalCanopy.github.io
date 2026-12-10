(function(g){
'use strict';
function solve(p){
 const {rows,cols,cuts,links,probes}=p;
 const int=(n,a,b)=>Number.isInteger(n)&&n>=a&&n<=b;
 if(!int(rows,1,12)||!int(cols,2,12)||!Array.isArray(cuts)||!Array.isArray(links)||!Array.isArray(probes)||cuts.length>30||links.length>30||probes.length<2||probes.length>24)throw Error('寸法・件数が範囲外です（12×12、切断30、線30、測点2〜24）。');
 const pt=(v,max=cols)=>{if(!Array.isArray(v)||v.length!==2||!int(v[0],1,rows)||!int(v[1],1,max))throw Error('座標が範囲外です。');return (v[0]-1)*cols+v[1]-1;};
 const cut=cuts.map(v=>pt(v,cols-1)), wire=links.map(v=>{if(!Array.isArray(v)||v.length!==4)throw Error('ジャンパは4整数です。');const a=pt(v.slice(0,2)),b=pt(v.slice(2));if(a===b)throw Error('自己接続は不可です。');return [a,b];}), pin=probes.map(v=>pt(v));
 const unique=a=>new Set(a).size===a.length;
 if(!unique(cut)||!unique(wire.map(([a,b])=>[Math.min(a,b),Math.max(a,b)].join(':')))||!unique(pin))throw Error('同一項目が重複しています。');
 const pairs=[];for(let i=0;i<pin.length;i++)for(let j=i+1;j<pin.length;j++)pairs.push([i,j]);
 const scenarios=[{name:'設計通り',kind:'ok',index:-1},...cuts.map((v,i)=>({name:'切断忘れ C'+(i+1),kind:'cut',index:i})),...links.map((v,i)=>({name:'ジャンパ欠落 J'+(i+1),kind:'link',index:i}))];
 const signatures=scenarios.map(s=>{
  const parent=Array.from({length:rows*cols},(_,i)=>i),root=i=>{while(i!==parent[i]){parent[i]=parent[parent[i]];i=parent[i];}return i;},join=(a,b)=>{parent[root(a)]=root(b);};
  const blocked=new Set(cut.filter((_,i)=>s.kind!=='cut'||s.index!==i));
  for(let r=0;r<rows;r++)for(let c=0;c<cols-1;c++){const a=r*cols+c;if(!blocked.has(a))join(a,a+1);}
  wire.forEach(([a,b],i)=>{if(s.kind!=='link'||s.index!==i)join(a,b);});
  return pairs.map(([a,b])=>+(root(pin[a])===root(pin[b])));
 });
 // Greedily split unresolved classes by the number of newly distinguished scenario pairs.
 let groups=[scenarios.map((_,i)=>i)];const selected=[];
 while(true){let best=-1,gain=0;for(let t=0;t<pairs.length;t++){let n=0;for(const group of groups){let yes=0;for(const s of group)yes+=signatures[s][t];n+=yes*(group.length-yes);}if(n>gain){gain=n;best=t;}}if(best<0)break;
  selected.push(best);groups=groups.flatMap(a=>[a.filter(s=>!signatures[s][best]),a.filter(s=>signatures[s][best])].filter(b=>b.length));
 }
 const baseline=groups.find(a=>a.includes(0)), detectable=scenarios.length-baseline.length;
 return {pairs,scenarios,signatures,selected,groups,detectable};
}
const sample={rows:3,cols:6,cuts:[[1,3],[2,3],[3,3]],links:[[1,2,2,2],[1,5,2,5],[2,1,3,1],[1,1,2,1]],probes:[[1,1],[1,6],[2,1],[2,6],[3,1],[3,6]]};
function candidates(r,obs){return r.scenarios.map((_,i)=>i).filter(i=>r.selected.every((t,j)=>obs[j]==='?'||String(r.signatures[i][t])===obs[j]));}
const api={solve,sample,candidates};if(typeof module!=='undefined'&&module.exports)module.exports=api;else g.ProbeTrace=api;
})(globalThis);
