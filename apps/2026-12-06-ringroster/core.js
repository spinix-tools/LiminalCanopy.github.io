(function(root){
'use strict';
function rows(text,n){return text.trim()?text.trim().split(/\r?\n/).map((s,i)=>{const a=s.split(',').map(x=>x.trim());if(a.length!==n||a.some(x=>!x))throw Error('行 '+(i+1)+': '+n+' 項目をカンマ区切りで入力');return a}):[]}
function num(s,min,max,int=false){if(!/^\d+(\.\d+)?$/.test(s)||!Number.isFinite(+s)||+s<min||+s>max||(int&&!Number.isInteger(+s)))throw Error('数値範囲外: '+s);return +s}
function parse(c,f,r){
 const cams=rows(c,4).map(([id,d,type,limit])=>({id,d:num(d,10,150),type:type.toUpperCase(),limit:num(limit,0,2,true)}));
 const filters=rows(f,2).map(([d,type],i)=>({id:'F'+(i+1),d:num(d,10,150),type:type.toUpperCase()}));
 const rings=rows(r,2).map(([a,b],i)=>{a=num(a,10,150);b=num(b,10,150);if(a>=b)throw Error('リングは小径→大径のみ');return {id:'R'+(i+1),a,b}});
 if(!cams.length||cams.length>8||filters.length+rings.length>14||new Set(cams.map(c=>c.id)).size!==cams.length)throw Error('カメラ1〜8台（名称重複不可）、部品合計14個まで');
 return {cams,filters,rings};
}
function solve({cams,filters,rings}){
 const options=cams.map(c=>{let out=[];function walk(d,path,mask){filters.forEach((f,i)=>{if(f.d===d&&f.type===c.type)out.push({filter:f.id,rings:path,mask:mask|(1<<i),d:f.d})});if(path.length<c.limit)rings.forEach((r,i)=>{if(r.a===d)walk(r.b,[...path,r.id],mask|(1<<(filters.length+i)))})}walk(c.d,[],0);return out.sort((a,b)=>a.rings.length-b.rings.length||a.mask-b.mask)});
 const memo=new Map();function visit(i,used){if(i===cams.length)return {count:0,ringCount:0,plan:[]};const key=i+':'+used;if(memo.has(key))return memo.get(key);let best=null;for(const o of [...options[i],null]){if(o&&(o.mask&used))continue;const tail=visit(i+1,used|(o?o.mask:0));const candidate={count:tail.count+Number(!!o),ringCount:tail.ringCount+(o?o.rings.length:0),plan:[o,...tail.plan]};if(!best||candidate.count>best.count||(candidate.count===best.count&&candidate.ringCount<best.ringCount))best=candidate}memo.set(key,best);return best}
 let used=0;const greedy=options.map(list=>{const o=list.find(o=>!(o.mask&used));if(o)used|=o.mask;return o||null});
 return {...visit(0,0),greedyCount:greedy.filter(Boolean).length,greedy,optionCounts:options.map(x=>x.length)};
}
const api={parse,solve};if(typeof module!=='undefined'&&module.exports)module.exports=api;else root.RingRoster=api;
})(globalThis);
