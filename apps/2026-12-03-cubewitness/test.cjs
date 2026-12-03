const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const src=fs.readFileSync(__dirname+'/index.html','utf8').match(/<script id="core">([\s\S]*?)<\/script>/)[1];
const ctx=vm.createContext({assert,console});vm.runInContext(src+`
// Independent strip fixtures: U sends F top to L top; R sends F right to U right.
const u=step(I(),parse('U')[0]),r=step(I(),parse('R')[0]);
assert.deepEqual(u.slice(36,39),[18,19,20]);assert.deepEqual([r[2],r[5],r[8]],[20,23,26]);
assert.deepEqual(u.slice(0,9),[6,3,0,7,4,1,8,5,2]);
for(const m of moves){assert.equal(new Set(m.p).size,54);assert.equal(m.p.filter((v,i)=>v!==i).length,20);assert.ok(same(history([m,...inv([m])]).at(-1),I()))}
for(const f of FACES)assert.ok(same(history(parse(f.repeat(4))).at(-1),I()));
let seed=42;const rng=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
for(let i=0;i<200;i++){const a=Array.from({length:rng(25)},()=>moves[rng(18)]),b=Array.from({length:rng(25)},()=>moves[rng(18)]);assert.ok(same(history([...a,...inv(a)]).at(-1),I()));assert.equal(notation(mirror(mirror(a))),notation(a));assert.ok(same(history(a).at(-1),history(simplify(a)).at(-1)));const p=repair(a,b);assert.ok(same(history([...a,...p.path]).at(-1),history(b).at(-1)))}
// Independent breadth-first enumeration from the identity, all 18 moves, no pruning.
let seen=new Map([[I().join(','),0]]),front=[I()];for(let d=1;d<=3;d++){let next=[];for(const s of front)for(const m of moves){const t=step(s,m),k=t.join(',');if(!seen.has(k)){seen.set(k,d);next.push(t)}}front=next}
for(let i=0;i<120;i++){const a=Array.from({length:5},()=>moves[rng(18)]),extra=Array.from({length:rng(5)},()=>moves[rng(18)]),b=[...a,...extra],p=repair(a,b),relative=history(extra).at(-1),expected=seen.get(relative.join(','));assert.equal(p.short,expected!==undefined);if(p.short)assert.equal(p.path.length,expected);assert.ok(same(history([...a,...p.path]).at(-1),history(b).at(-1)))}
assert.equal(notation(repair(parse("R U R' U'"),parse("R U R' U' F2")).path),'F2');assert.equal(differences(I(),history(parse('F')).at(-1)).identity,20);assert.equal(differences(I(),history(parse('F')).at(-1)).color,12);
for(const bad of ['x','Rw','M','R3','(R U)2','R2\\\'','R '.repeat(201)])assert.throws(()=>parse(bad));assert.equal(parse('').length,0);assert.equal(parse('R′U2').length,2);assert.equal(parse('R '.repeat(200)).length,200);
console.log('PASS: 3 orientation fixtures; 18 permutations; 6 four-turn identities; 200 random inverse/mirror-involution/simplify/repair cases; 120 BFS shortest comparisons ('+seen.size+' states); 7 invalid cases; sample and boundary checks');
`,ctx);
