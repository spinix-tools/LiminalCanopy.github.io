const fs=require('node:fs'),vm=require('node:vm'),path=require('node:path');
const html=fs.readFileSync(path.join(__dirname,'index.html'),'utf8');
console.log(vm.runInNewContext(html.match(/<script id="core">([\s\S]*?)<\/script>/)[1]+'\nDuel.tests()')+' checks passed');
