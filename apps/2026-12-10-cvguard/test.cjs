const assert=require("node:assert/strict"),fs=require("node:fs"),vm=require("node:vm"),path=require("node:path");
const src=fs.readFileSync(path.join(__dirname,"index.html"),"utf8").match(/<script id="core">([\s\S]*?)<\/script>/)[1];
const ctx=vm.createContext({});vm.runInContext(src,ctx);
const run=s=>JSON.parse(JSON.stringify(ctx.analyze(s)));
let count=0;
for(let v=0;v<256;v++)for(const mode of ["S","L"]){
 const x=run(`A,3,192,128,${v},${mode},${mode==="S"?127:9983}`).rows[0];
 for(let b=0;b<8;b++)assert.equal(Math.floor(x.plan[3]/2**b)%2,b===5?+(mode==="L"):Math.floor(v/2**b)%2);
 assert.equal(x.after.n,mode==="S"?127:9983);assert.equal(x.after.mode,mode);assert.equal(x.after.valid,true);
 assert.equal(x.plan[mode==="S"?1:0],mode==="S"?192:3);
 if(mode==="S")assert.equal(x.plan[2],128);
 count++;
}
console.log(`${count}/512 CV29 preservation cases passed`);
for(let n=128;n<=9983;n++){
 const x=run(`A,3,192,128,6,L,${n}`).rows[0];
 assert.equal(x.plan[1]*256+x.plan[2]-49152,n);
 assert.equal(x.after.n,n);assert.equal(x.after.valid,true);
}
console.log("9856/9856 long-address round trips passed");
for(let n=1;n<=127;n++)assert.equal(run(`A,3,192,128,38,S,${n}`).rows[0].after.n,n);
console.log("127/127 short-address round trips passed");
const s=run("A,3,192,128,6,L,1234,3,196,210,38\nB,7,193,0,7,L,1234,7,196,210,39\nC,9,196,210,38,S,12,12,196,210,38\nD,11,192,128,2,S,11,11,?,?,?");
assert.deepEqual(s.rows.map(x=>x.status),["match","match","mismatch","pending"]);
assert.deepEqual(s.rows[2].diff,[29]);assert.deepEqual(s.rows[3].missing,[17,18,29]);
assert.deepEqual(s.afterClashes,[{address:"L:1234",ids:["A","B"]}]);
assert.deepEqual(s.beforeClashes,[]);
assert.deepEqual(s.rows[0].changed,[17,18,29]);
assert.deepEqual(s.rows[3].changed,[]);
assert.deepEqual(run("X,3,192,128,6,S,3\nY,3,192,128,6,S,4").beforeClashes,[{address:"S:3",ids:["X","Y"]}]);
assert.equal(run("X,0,0,0,32,S,3").rows[0].before.valid,false);
assert.equal(run("X,3,192,128,6,S,3,4,?,?,?").rows[0].status,"mismatch");
assert.equal(run(Array.from({length:30},(_,i)=>`A${i},3,192,128,6,S,${i+1}`).join("\n")).rows.length,30);
console.log("sample, clashes, incomplete/mismatch precedence, invalid baseline and 30-row limit passed");
const bad=["","A,3,192,128,256,L,1234","A,3,192,128,6,L,127","A,3,192,128,6,L,9984","A,3,192,128,6,S,0","A,3,192,128,6,S,128","A,3,192,128,6,X,3","A,3,192,128,6,S,3,?","<b>,3,192,128,6,S,3","A,3,192,128,6,S,3\nA,3,192,128,6,S,4","A,3,192,128,6,S,3,3,192,128,256",Array.from({length:31},(_,i)=>`A${i},3,192,128,6,S,3`).join("\n")];
for(const x of bad)assert.throws(()=>run(x));
console.log(`${bad.length}/${bad.length} invalid inputs rejected`);
