const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm'),path=require('node:path');
const ctx=vm.createContext({});vm.runInContext(fs.readFileSync(path.join(__dirname,'index.html'),'utf8').split('<script>')[1].split('// UI')[0],ctx);
const run=(code)=>vm.runInContext(code,ctx);
run(`function refScan(m,w){let s=new Set();for(let i=0;i<m.cells.length;i++)for(let j=0;j<m.cells.length;j++){let y=Math.floor(i/m.w),x=i%m.w,dy=Math.floor(j/m.w)-y,dx=j%m.w-x,n=Array.from(w).length-1;if(!(dy===0||Math.abs(dy)===n)||!(dx===0||Math.abs(dx)===n)||(!dy&&!dx))continue;let p=Array.from({length:n+1},(_,k)=>(y+k*dy/n)*m.w+x+k*dx/n);if(p.map(v=>m.cells[v]).join('')===w)s.add([p.join(','),p.slice().reverse().join(',')].sort()[0])}return s.size}
function brute(m,a){const free=m.cells.map((_,i)=>i).filter(i=>!a.locks.has(i));let best=Infinity;for(let mask=0;mask<2**free.length;mask++){let cells=m.cells.slice(),n=0;for(let j=0;j<free.length;j++)if(mask&(1<<j)){cells[free[j]]=m.neutral[0];n++}if(n>=best)continue;const b={...m,cells};if(m.t.every(w=>refScan(b,w)===1)&&m.b.every(w=>refScan(b,w)===0))best=n}return best}
`);
let seed=123;function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/2**32}
for(let i=0;i<240;i++){const grid=Array.from({length:3},()=>Array.from({length:3},()=>rnd()<.5?'A':'B').join('')).join('\n');ctx.g=grid;ctx.b=['AA','AB','BA','BB'][i%4];ctx.t=['AA','AB','BA','BB'][Math.floor(i/4)%4];const r=run(`(()=>{let m=parse(g,t,b,'C'),a=inspect(m);if(a.missing.length)return {missing:true,blocked:!!solve(m,a).error};const p=solve(m,a),v=brute(m,a);return {expected:v,got:p.error?Infinity:p.edits.length,exact:p.exact,locked:p.error||[...a.locks].every(i=>p.cells[i]===m.cells[i]),scan:scan(m,t).length===refScan(m,t)&&scan(m,b).length===refScan(m,b)}})()`);if(r.missing)assert.ok(r.blocked);else{assert.equal(r.got,r.expected);assert.ok(r.locked&&r.scan);if(Number.isFinite(r.got))assert.ok(r.exact)}}
const cases=[
`(()=>{let m=parse('CATXYZ\\nDOGXYZ\\nCATXYZ\\nBADXYZ\\nXXXXXX\\nXXXXXX','CAT\\nDOG','BAD','ABCDEFGHIJKLMNOPQRSTUVWXYZ'),a=inspect(m),p=solve(m,a);return p.edits.length===2&&p.exact&&a.bad.length===2})()`,
`scan(parse('ABA\\nXXX','ABA','','Z'),'ABA').length===1`,
`!!solve(parse('AB\\nXX','AB','BA','Z'),inspect(parse('AB\\nXX','AB','BA','Z'))).error`,
`!!solve(parse('AB\\nAB','AB','','AB'),inspect(parse('AB\\nAB','AB','','AB'))).error`,
`(()=>{let m=parse('AB\\nAB','AB','','Z'),a=inspect(m,{AB:1}),p=solve(m,a);return !p.error&&a.matches[0].paths[1].every(i=>p.cells[i]===m.cells[i])})()`,
`(()=>{let m=parse('AB\\nAB','AB','','Z'),p=solve(m,inspect(m),0);return !p.error&&!p.exact})()`,
`(()=>{let m=parse('さくらあいう\\nねこああいう\\nさくらあいう\\nいぬああいう\\nああああああ\\nああああああ','さくら\\nねこ','いぬ','あいうえおかきくけこ');return !solve(m,inspect(m)).error})()`,
`(()=>{let m=parse(Array(20).fill('A'.repeat(20)).join('\\n'),'AA','','Z'),p=solve(m,inspect(m),0);return !p.error&&!inspect({...m,cells:p.cells}).bad.length})()`];for(const c of cases)assert.ok(run(c),c);
for(const c of [`parse('AB\\nA','AB','','Z')`,`parse('AB\\nAB','','','Z')`,`parse('AB\\nAB','A','','Z')`,`parse('AB\\nAB','AB\\nAB','','Z')`])assert.throws(()=>run(c));
console.log('PASS: 240 independent tiny-grid cases, 8 edge cases, 4 invalid inputs.');
