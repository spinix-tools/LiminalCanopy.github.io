const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const js=fs.readFileSync(__dirname+'/index.html','utf8').split('<script>')[1].split('const $=')[0];
const {parse,solve}=vm.runInNewContext(js+'\n;({parse,solve})');
// Independent reference: assign each column to one of k groups, check original cells.
function brute(a){let n=a[0].length;for(let k=1;k<=n;k++){const vals=Array.from({length:k},()=>Array(a.length).fill('?'));function walk(i){if(i===n)return true;for(let g=0;g<k;g++){let old=vals[g].slice();if(a.every((row,r)=>row[i]==='?'||old[r]==='?'||row[i]===old[r])){a.forEach((row,r)=>{if(row[i]!=='?')vals[g][r]=row[i]});if(walk(i+1))return true;vals[g]=old;}}return false;}if(walk(0))return k;}}
let seed=47;function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}
function verify(a){const r=solve(a);assert.equal(r.minimum,brute(a));assert.equal(new Set(r.threading).size,r.minimum);a.forEach((row,i)=>[...row].forEach((v,j)=>{if(v!=='?')assert.equal(r.completed[i][j],v);assert.equal(Number(r.completed[i][j]),r.liftplan[i][r.threading[j]-1]);}));r.edges.forEach(([i,j,k])=>{assert.notEqual(r.threading[i-1],r.threading[j-1]);assert.notEqual(a[k-1][i-1],a[k-1][j-1]);});}
const cycle=parse('01???\n?01??\n??01?\n???01\n1???0');verify(cycle);assert.equal(solve(cycle).minimum,3);assert.equal(solve(parse('????\n????')).minimum,1);assert.equal(solve(parse('0101\n1010')).minimum,2);
for(let t=0;t<400;t++){const n=1+rand(7),h=1+rand(8),a=Array.from({length:h},()=>Array.from({length:n},()=> '01?'[rand(3)]).join(''));verify(a);}
for(const s of ['','01\n1','0x','0'.repeat(13),Array(25).fill('1').join('\n')])assert.throws(()=>parse(s));
const full=Array.from({length:24},(_,i)=>Array.from({length:12},(_,j)=>i%12===j?'1':'0').join(''));assert.equal(solve(full).minimum,12);console.log('PASS: 400 independent comparisons, 3 fixed, 5 invalid, 12×24 maximum. Sample:',JSON.stringify(solve(cycle)));
