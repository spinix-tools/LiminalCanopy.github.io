(function(root){'use strict';
function solve(original,stock,locks=[]){
 if(!Array.isArray(original)||original.length<1||original.length>40||original.some(c=>!Number.isInteger(c)||c<0||c>3)||!Array.isArray(stock)||stock.length!==4||stock.some(c=>!Number.isInteger(c)||c<0||c>10000)||!Array.isArray(locks)||locks.some(i=>!Number.isInteger(i)||i<0||i>=original.length))throw Error('入力範囲が不正です。');
 const n=original.length,m=Math.floor(n/2),locked=new Set(locks);let best=null;
 const allowed=(i,c)=>!locked.has(i)||original[i]===c;
 for(const center of n%2?[0,1,2,3]:[-1]){
  if(center>=0&&(!allowed(m,center)||stock[center]<1))continue;
  const caps=stock.map((x,c)=>Math.min(m,Math.floor((x-Number(c===center))/2)));if(caps.reduce((s,x)=>s+x,0)<m)continue;
  const memo=new Map();
  function dp(i){if(i===m)return 0;const key=i+':'+caps.join(',');if(memo.has(key))return memo.get(key).cost;let cost=Infinity,choice=-1;for(let c=0;c<4;c++){if(!caps[c]||!allowed(i,c)||!allowed(n-1-i,c))continue;caps[c]--;const v=Number(original[i]!==c)+Number(original[n-1-i]!==c)+dp(i+1);caps[c]++;if(v<cost){cost=v;choice=c}}memo.set(key,{cost,choice});return cost}
  const cost=dp(0)+Number(center>=0&&original[m]!==center);if(!Number.isFinite(cost)||(best&&cost>=best.changes))continue;
  const sequence=Array(n);if(center>=0)sequence[m]=center;for(let i=0;i<m;i++){const c=memo.get(i+':'+caps.join(',')).choice;sequence[i]=sequence[n-1-i]=c;caps[c]--}const used=[0,0,0,0];sequence.forEach(c=>used[c]++);best={sequence,used,changes:cost};
 }return best;
}
const api={solve};if(typeof module!=='undefined'&&module.exports)module.exports=api;else root.BeadMirror=api;
})(typeof globalThis!=='undefined'?globalThis:this);
