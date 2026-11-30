const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const src=fs.readFileSync(__dirname+'/index.html','utf8').split('<script id="engine">')[1].split('</script>')[0];const solve=vm.runInNewContext(src+';solve');
const base={sensor:36,focal:35,sweep:360,overlap:30,error:2,steps:[10,20,36,45]};
const r=solve(base);assert.equal(r.nominal.step,36);assert.equal(r.best.step,20);assert.equal(r.best.robust.n,18);assert.equal(r.nominal.nominal.n,10);
assert.equal(solve({...base,sweep:20}).best.robust.n,1);assert.equal(solve({...base,steps:[17]}).best,null);assert.equal(solve({...base,focal:1000,error:30}).best,null);assert.throws(()=>solve({...base,steps:[0]}));assert.throws(()=>solve({...base,sensor:NaN}));
let count=0;for(const sweep of [20,60,120,180,359,360])for(const focal of [14,24,35,50,85])for(const error of [0,1,2,5])for(const overlap of [0,20,30,50]){
 const p={...base,sweep,focal,error,overlap,steps:[5,10,15,20,30,36,45,60]};const a=solve(p);const f=a.fov;let min=Infinity;
 for(const row of a.rows){let expected=null;for(let n=1;n<=720;n++){if(sweep===360&&Math.abs(n*row.step-360)>1e-7)continue;const first=sweep===360?0:(sweep-(n-1)*row.step)/2;const last=first+(n-1)*row.step;const edges=sweep===360||((first+error-f/2<=1e-8)&&(last-error+f/2>=sweep-1e-8));const pair=n===1||((f-(row.step+2*error))/f*100>=overlap-1e-8);if(edges&&pair&&f>2*error){expected=n;break}}assert.equal(row.robust.ok?row.robust.n:null,expected);if(expected!==null)min=Math.min(min,expected);count++}
 assert.equal(a.best?a.best.robust.n:Infinity,min);
}
console.log('PASS: 6 fixed groups; '+count+' detent cases against independent enumeration');
