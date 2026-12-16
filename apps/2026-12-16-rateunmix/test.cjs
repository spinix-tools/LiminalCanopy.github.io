const fs=require('node:fs'),vm=require('node:vm');
vm.runInNewContext(fs.readFileSync(__dirname+'/index.html','utf8').match(/<script id="core">([\s\S]*?)<\/script>/)[1]+`
function check(v,m){if(!v)throw Error(m)}
const near=(a,b)=>Math.abs(a-b)<1e-7;
let r=solve(parse(DEMO,120),120);check(r.wear.every((x,i)=>near(x,[8.5,11.5][i]))&&r.rest.every((x,i)=>near(x,[-9.5,-6.5][i])),'demo');
check(solve(parse(WEAK,120),120).rest[1]-solve(parse(WEAK,120),120).rest[0]>100,'weak');check(!solve(parse(DEMO+'\\n16,30,0.1',120),120),'contradiction');
r=solve([{h:24,d:3,e:0},{h:0,d:-5,e:0}],10);check(r.pts.length===1&&near(r.pts[0].x,3)&&near(r.pts[0].y,-5),'point');
r=solve([{h:12,d:0,e:0}],10);check(r.pts.length===2&&near(r.wear[0],-10)&&near(r.wear[1],10),'line');
let seed=177;const rand=n=>(seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296*n;
for(let k=0;k<300;k++){let x=rand(18)-9,y=rand(18)-9,h=1+Math.floor(rand(10)),j=13+Math.floor(rand(10)),a=h/24,c=j/24,d=a*x+(1-a)*y,g=c*x+(1-c)*y,e=rand(1),z=rand(1),rows=[{h,d,e},{h:j,d:g,e:z}];let expected=[];for(let u of [d-e,d+e])for(let v of [g-z,g+z]){let xx=(u*(1-c)-v*(1-a))/(a-c),yy=(a*v-c*u)/(a-c);expected.push({x:xx,y:yy})}let b=100,r=solve(rows,b);for(let key of ['x','y']){let a=expected.map(p=>p[key]),rr=key==='x'?r.wear:r.rest;check(near(rr[0],Math.min(...a))&&near(rr[1],Math.max(...a)),'inverse corners')}for(let c of r.candidates){let v=expected.map(p=>(p.x*c.h+p.y*(24-c.h))/24);check(near(c.lo,Math.min(...v))&&near(c.hi,Math.max(...v)),'projection')}}
let n=0;for(let [s,b] of [['',120],['25,0,0',120],['1,0,-1',120],['1,1e2,0',120],['1,0,0',0],['1,0,0,0',120]]){try{parse(s,b)}catch{n++}}check(n===6,'validation');check(solve(Array.from({length:40},()=>({h:12,d:0,e:1})),1000),'boundary');console.log('300 independent inverse-corner comparisons (5100 projections), 5 fixed cases, 6 invalid inputs, 40-row boundary: PASS');
`,{console});
