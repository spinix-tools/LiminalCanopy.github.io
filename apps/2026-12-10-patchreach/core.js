'use strict';
function parse(stockText,linkText){
  function lines(s){return s.trim().split(/\r?\n/).filter(x=>x.trim()).map(x=>x.split(',').map(y=>y.trim()));}
  function int(s,min,max){if(!/^\d+$/.test(s)||+s<min||+s>max)throw Error('整数の範囲を確認してください');return +s;}
  const stock=lines(stockText).map(p=>{if(p.length!==2)throw Error('在庫は長さ,本数');return {length:int(p[0],1,1000),count:int(p[1],0,200)};});
  const links=lines(linkText).map(p=>{if(p.length!==3||!p[0]||p[0].length>60)throw Error('配線は名称,最短,最長');const min=int(p[1],1,1000),max=int(p[2],1,1000);if(min>max)throw Error('最短が最長を超えています');return {name:p[0],min,max};});
  if(!stock.length||stock.length>40||!links.length||links.length>100||stock.reduce((s,x)=>s+x.count,0)>200)throw Error('在庫1〜40行・合計200本以内、配線1〜100行');
  return {stock,links};
}
function solve({stock,links}){
  const n=links.length,m=stock.length,S=n+m,T=S+1,N=T+1,g=Array.from({length:N},()=>[]);
  function edge(a,b,cap,cost){const e={to:b,rev:g[b].length,cap,cost};g[a].push(e);g[b].push({to:a,rev:g[a].length-1,cap:0,cost:-cost});return e;}
  const refs=links.map((l,i)=>{edge(S,i,1,0);return stock.map((s,j)=>s.length>=l.min&&s.length<=l.max?edge(i,n+j,1,s.length-l.min):null);});
  stock.forEach((s,j)=>edge(n+j,T,s.count,0));
  let matched=0,extra=0;
  while(true){const d=Array(N).fill(Infinity),p=Array(N).fill(-1),q=Array(N).fill(-1),inQ=Array(N).fill(false),queue=[S];d[S]=0;inQ[S]=true;
    for(let h=0;h<queue.length;h++){const v=queue[h];inQ[v]=false;g[v].forEach((e,k)=>{if(e.cap>0&&d[e.to]>d[v]+e.cost){d[e.to]=d[v]+e.cost;p[e.to]=v;q[e.to]=k;if(!inQ[e.to]){queue.push(e.to);inQ[e.to]=true;}}});}
    if(!Number.isFinite(d[T]))break;
    for(let v=T;v!==S;v=p[v]){const e=g[p[v]][q[v]];e.cap--;g[v][e.rev].cap++;}matched++;extra+=d[T];
  }
  const used=stock.map(()=>0),rows=links.map((l,i)=>{const j=refs[i].findIndex(e=>e&&e.cap===0);if(j>=0)used[j]++;return {...l,length:j<0?null:stock[j].length,stockIndex:j<0?null:j};});
  return {matched,missing:n-matched,extra,rows,stock:stock.map((s,j)=>({...s,used:used[j],remaining:s.count-used[j]}))};
}
if(typeof module!=='undefined')module.exports={parse,solve};
