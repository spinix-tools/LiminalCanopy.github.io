const fs=require('node:fs'),assert=require('node:assert/strict'),vm=require('node:vm');
const js=fs.readFileSync(__dirname+'/index.html','utf8').match(/<script id="core">([\s\S]*?)<\/script>/)[1];
const {radii,limit,outside,shared}=vm.runInNewContext(js+';({radii,limit,outside,shared})');
let seed=12345;const rand=n=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)%n);
for(let i=0;i<300;i++){let w=1+rand(19),h=1+rand(19),data=new Uint8Array(w*h*4),pixels=[];for(let y=0;y<h;y++)for(let x=0;x<w;x++)if(rand(5)<2){data[(y*w+x)*4+3]=1+rand(255);pixels.push([x,y])}let r=radii(data,w,h),n=Math.max(w,h);const oracle=(s,rad)=>pixels.filter(([x,y])=>[[x,y],[x+1,y],[x,y+1],[x+1,y+1]].some(([a,b])=>Math.hypot((a-w/2)*s,(b-h/2)*s)>rad*n*1000)).length;assert.equal(r.length,pixels.length);for(let j=0;j<20;j++){let s=1+rand(1000);assert.equal(outside(r,s),oracle(s,.4))}let k=limit(r);assert.equal(oracle(k,.4-1/512),0);if(k<1000)assert.ok(oracle(k+1,.4-1/512)>0);assert.equal(shared([{r},{r:[]}]),k)}
assert.equal(shared([]),null);assert.equal(limit([]),1000);assert.equal(outside([],1000),0);console.log('PASS 300 generated masks / 6,000 count comparisons / 300 maximal limits / empty cases');
