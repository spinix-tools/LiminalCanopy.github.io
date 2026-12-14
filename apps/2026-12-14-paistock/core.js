(function(root){
'use strict';
const types=[];
for(const [s,label] of [['m','萬'],['p','筒'],['s','索']]){
  for(let n=1;n<=9;n++)types.push({id:n+s,label:n+label,group:label});
  types.push({id:'r'+s,label:'赤5'+label,group:label});
}
for(const x of ['東','南','西','北','白','發','中'])types.push({id:x,label:x,group:'字'});
function target(mode,red){
  if(!['4','3'].includes(mode)||!Array.isArray(red)||red.length!==3||red.some(x=>!Number.isInteger(x)||x<0||x>4)||mode==='3'&&red[0]!==0)throw Error('構成設定が不正です');
  return types.map(({id})=>{if(id.startsWith('r'))return red['mps'.indexOf(id[1])];if(mode==='3'&&/^[2-8]m$/.test(id))return 0;if(/^[5][mps]$/.test(id))return 4-red['mps'.indexOf(id[1])];return 4;});
}
const total=a=>a.reduce((s,x)=>s+(x??0),0);
function plan(goals,counts,compatible){
  if(!Array.isArray(goals)||goals.length!==2||!Array.isArray(counts)||counts.length!==3||[...goals,...counts].some(a=>!Array.isArray(a)||a.length!==types.length)||goals.some(a=>a.some(x=>!Number.isInteger(x)||x<0||x>4))||counts.some(a=>a.some(x=>x!==null&&(!Number.isInteger(x)||x<0||x>999)))||typeof compatible!=='boolean')throw Error('枚数は0〜999の整数、未確認は空欄です');
  const unknown=counts.reduce((s,a)=>s+a.filter(x=>x===null).length,0);
  const deficits=goals.map((g,j)=>g.map((x,i)=>counts[j][i]===null?null:Math.max(0,x-counts[j][i])));
  const surplus=goals.map((g,j)=>g.map((x,i)=>counts[j][i]===null?null:Math.max(0,counts[j][i]-x)));
  const result={unknown,deficits,surplus,totals:counts.map(total),targets:goals.map(total),knownShort:deficits.map(total),knownExtra:surplus.map(total),moves:[],purchases:[],final:null};
  if(unknown)return result;
  const remaining=counts.map(a=>a.slice());
  for(let i=0;i<types.length;i++)for(let j=0;j<2;j++){
    let need=Math.max(0,goals[j][i]-remaining[j][i]);
    if(compatible)for(const from of [1-j,2]){
      const free=remaining[from][i]-(from===2?0:goals[from][i]);
      const n=Math.min(need,Math.max(0,free));
      if(n){remaining[from][i]-=n;remaining[j][i]+=n;need-=n;result.moves.push({tile:types[i].id,from,to:j,count:n});}
    }
    if(need){remaining[j][i]+=need;result.purchases.push({tile:types[i].id,to:j,count:need});}
  }
  result.final=remaining;return result;
}
const api={types,target,plan,total};
if(typeof module!=='undefined'&&module.exports)module.exports=api;else root.PaiStock=api;
})(typeof globalThis!=='undefined'?globalThis:this);
