(function(root){
'use strict';
const H=9;
function pattern(raw){
 const s=String(raw).trim(); if(!/^[0-9]{1,12}$/.test(s))throw Error('パターンは数字0〜9を1〜12桁 / Use 1–12 digits (0–9).');
 const a=[...s].map(Number),n=a.length;
 if(new Set(a.map((h,i)=>(i+h)%n)).size!==n)throw Error('着地衝突のある無効なパターン / Invalid landing permutation.');
 const balls=a.reduce((x,y)=>x+y,0)/n;
 if(balls<1)throw Error('ボールは1個以上 / At least one prop.');
 const states=a.map((_,p)=>{let m=0;for(let t=-H;t<0;t++){const h=a[((p+t)%n+n)%n],land=t+h;if(h>0&&land>=0)m|=1<<land;}return m;});
 return {s,a,balls,states};
}
function step(m,h){
 if(h===0)return m&1?-1:m>>1;
 if(!(m&1)||(m&(1<<h)))return -1;
 return (m|(1<<h))>>1;
}
function search(start,allowed){
 const prev=new Int32Array(1024).fill(-2),via=new Int8Array(1024),dist=new Int16Array(1024).fill(-1),q=[start*2];
 prev[q[0]]=-1;dist[q[0]]=0;
 for(let i=0;i<q.length;i++){const k=q[i],m=k>>1,p=k&1;for(const h of allowed){const t=step(m,h);if(t<0)continue;const z=t*2+(1-p);if(dist[z]>=0)continue;dist[z]=dist[k]+1;prev[z]=k;via[z]=h;q.push(z);}}
 return {prev,via,dist};
}
function route(tree,target,parity){
 const e=target*2,o=e+1,d=tree.dist;
 let k=parity==='same'?e:parity==='opposite'?o:d[e]<0?o:d[o]<0||d[e]<=d[o]?e:o;
 if(d[k]<0)return null;
 const throws=[],states=[k>>1];while(tree.prev[k]>=0){throws.push(tree.via[k]);k=tree.prev[k];states.push(k>>1);}
 return {throws:throws.reverse(),states:states.reverse()};
}
function solve(aRaw,bRaw,allowRaw,parity){
 const a=pattern(aRaw),b=pattern(bRaw),s=String(allowRaw).trim();
 if(a.balls!==b.balls)throw Error('ボール数が異なります / Prop counts differ.');
 if(!/^[0-9]{1,10}$/.test(s))throw Error('許可する数字0〜9を入力 / Enter allowed digits.');
 if(!['any','same','opposite'].includes(parity))throw Error('Invalid parity');
 const allowed=[...new Set([...s].map(Number))].sort((x,y)=>x-y);
 const matrix=a.states.map(m=>{const t=search(m,allowed);return b.states.map(v=>route(t,v,parity));});
 return {a,b,allowed,parity,matrix};
}
const api={pattern,step,search,route,solve};if(typeof module==='object'&&module.exports)module.exports=api;else root.BeatBridge=api;
})(typeof globalThis==='object'?globalThis:this);
