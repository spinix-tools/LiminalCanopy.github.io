const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const code=fs.readFileSync(__dirname+'/index.html','utf8').match(/<script id="core">([\s\S]*?)<\/script>/)[1];
const {homography,region,sample,svgSheet}=vm.runInNewContext(code+';({homography,region,sample,svgSheet})');
const close=(a,b)=>assert.ok(Math.abs(a-b)<1e-9,`${a} != ${b}`);
let state=17;const rand=()=>((state=(Math.imul(state,1664525)+1013904223)>>>0)/2**32);
let n=0;for(let i=0;i<250;i++){const a=.3+rand()*.25,b=rand()*.08,e=rand()*.08,f=.3+rand()*.25,g=rand()*.5-.15,j=rand()*.5-.15;const orig=(u,v)=>[(a*u+b*v+.12)/(1+g*u+j*v),(e*u+f*v+.12)/(1+g*u+j*v)];const p=[[0,0],[1,0],[1,1],[0,1]].map(q=>orig(...q));const m=homography(p);for(let k=0;k<10;k++){let u=rand(),v=rand(),x=m(u,v),y=orig(u,v);close(x[0],y[0]);close(x[1],y[1]);n++}}
console.log('Projective coordinate checks:',n);
const r=region(300,200,126,76,25,26,2);assert.equal(r.pw,29);assert.equal(r.ph,30);assert.equal(r.nw,348);assert.equal(r.nh,360);const edge=region(100,100,0,95,5,5,2);assert.equal(edge.l,0);assert.equal(edge.t,93);assert.equal(edge.pw,7);assert.equal(edge.ph,7);
assert.equal(region(200,300,0,0,175,240,0).nh,2880);
for(const p of [[[0,0],[1,1],[1,0],[0,1]],[[0,0],[0,0],[1,1],[0,1]],[[0,0],[1,0],[.1,.1],[0,1]],[[0,0],[1,0],[1,1],[-.1,1]]])assert.throws(()=>homography(p));
for(const a of [[0,100,0,0,5,5,0],[100,100,99,0,5,5,0],[100,100,0,0,5,5,11],[300,300,0,0,176,5,0],[100,100,0,0,NaN,5,0]])assert.throws(()=>region(...a));
const pixels=Uint8Array.from([0,10,20,255,100,110,120,255,200,210,220,255,240,250,255,255]);assert.deepEqual(Array.from(sample(pixels,2,2,.5,.5)),[135,145,154,255]);assert.deepEqual(Array.from(sample(pixels,2,2,-1,5)),[200,210,220,255]);
const svg=svgSheet('data:image/png;base64,AA',r);assert.match(svg,/width="70mm" height="55mm"/);assert.match(svg,/width="29" height="30"/);assert.match(svg,/h50/);console.log('Region, invalid inputs (9), sampling, SVG checks: PASS');
