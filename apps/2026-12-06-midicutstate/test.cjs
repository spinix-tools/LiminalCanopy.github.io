const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
vm.runInThisContext(fs.readFileSync(__dirname+'/index.html','utf8').match(/<script id="core">([\s\S]*?)<\/script>/)[1]);
const m=parseMIDI(demoMIDI());
assert.equal(m.ppq,480);assert.equal(m.last,960);assert.equal(m.events.length,9);
const a=audit(m,300,600);assert.deepEqual([a.heldIn,a.heldOut,a.stateCount,a.inside],[2,1,4,1]);assert.equal(a.rows.find(x=>x.item==='CC64').value,127);
assert.equal(audit(m,0,480).heldOut,2);assert.equal(audit(m,480,481).heldIn,2);assert.equal(audit(m,480,481).heldOut,1);
assert.equal(audit(m,961-1,961).rows.find(x=>x.boundary==='終了直前'&&x.item==='CC64').value,0);
assert.throws(()=>audit(m,20,20));assert.throws(()=>parseMIDI(demoMIDI().slice(0,-1)));assert.throws(()=>parseMIDI(Uint8Array.of(1,2,3)));
function smf(...tracks){return Uint8Array.from([77,84,104,100,0,0,0,6,0,tracks.length>1?1:0,0,tracks.length,1,224,...tracks.flatMap(tr=>[77,84,114,107,0,0,0,tr.length,...tr])]);}
const eot=[0,255,47,0];let r=parseMIDI(smf([0,144,60,80,10,60,0,...eot]));assert.equal(audit(r,5,11).heldOut,0);
r=parseMIDI(smf([0,144,60,80,0,144,60,70,10,128,60,0,...eot]));assert.equal(audit(r,5,11).heldOut,1);assert.ok(audit(r,5,11).warnings.some(w=>w.includes('重複')));
r=parseMIDI(smf([0,144,60,80,10,128,60,0,...eot],[0,176,64,127,10,176,64,0,...eot]));assert.equal(r.format,1);assert.equal(audit(r,5,11).heldOut,0);assert.ok(audit(r,5,11).warnings.some(w=>w.includes('異トラック')));
assert.throws(()=>parseMIDI(smf([0,255,33,1,1,...eot])));
assert.match(csv(a),/CC64/);
// Independent interval reference for generated non-overlapping note sequences.
let seed=17;const rand=n=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)%n);
for(let j=0;j<500;j++){let notes=Array.from({length:12},(_,i)=>({a:i+48,c:1+rand(3),s:rand(100),e:0}));notes.forEach(x=>x.e=x.s+1+rand(50));let events=notes.flatMap(x=>[{tick:x.s,c:x.c,k:9,a:x.a,z:90,t:0},{tick:x.e,c:x.c,k:8,a:x.a,z:0,t:0}]).sort((a,b)=>a.tick-b.tick);let model={last:150,events,warnings:[]},s=rand(120),e=s+1+rand(150-s);let ref=t=>notes.filter(n=>n.s<t&&n.e>=t).length;let got=audit(model,s,e);assert.deepEqual([got.heldIn,got.heldOut],[ref(s),ref(e)]);}
console.log('PASS: fixed parser/boundary assertions; 500 generated interval comparisons');
