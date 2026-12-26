const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const c=vm.createContext({});vm.runInContext(fs.readFileSync(__dirname+'/index.html','utf8').split('<script id="engine">')[1].split('</script>')[0],c);
let n=0;function eq(expr,want){assert.equal(JSON.stringify(vm.runInContext(expr,c)),JSON.stringify(want),expr);n++}function bad(expr){assert.throws(()=>vm.runInContext(expr,c));n++}
eq(String.raw`compare(parse(900,'side|1|1|rice:0,salad:100\ntopping|0|1|egg:100,cheese:150'),parse(900,'side|1|1|rice:0,salad:100\ntopping|0|2|egg:100,cheese:120')).counts`,{Same:4,Price:2,'A only':0,'B only':2});
eq(String.raw`compare(parse(10,'g|0|1|a:0,b:1'),parse(10,'g|0|1|b:1,a:0')).counts`,{Same:3,Price:0,'A only':0,'B only':0});
eq(String.raw`compare(parse(10,'g|0|1|a:0'),parse(10,'')).counts`,{Same:1,Price:0,'A only':1,'B only':0});
eq(String.raw`compare(parse(10,'g|1|1|a:0'),parse(10,'g|1|1|b:0')).counts`,{Same:0,Price:0,'A only':1,'B only':1});
eq(String.raw`compare(parse(10,'g|1|1|a:-5'),parse(5,'g|1|1|a:0')).counts`,{Same:1,Price:0,'A only':0,'B only':0});
eq(String.raw`orders(parse(0,'g|0|12|'+Array.from({length:12},(_,i)=>i+':0').join(','))).size`,4096);
eq(String.raw`compare(parse(0,''),parse(1,'')).rangeA`,[0,0]);eq(String.raw`safeCell('=bad')`,"'=bad");
bad(String.raw`parse('', '')`);bad(String.raw`parse(1,'g|1|0|a:0')`);bad(String.raw`parse(1,'g|0|1|a:0,a:1')`);bad(String.raw`parse(1,'g|0|1|a:0\ng|0|1|b:0')`);bad(String.raw`parse(1,'g|0|1|a:1.5')`);bad(String.raw`orders(parse(0,'g|1|1|a:-1'))`);bad(String.raw`parse(1,'g|0|1|'+Array.from({length:13},(_,i)=>i+':0').join(','))`);
console.log(n+' assertions passed');
