'use strict';
const fs=require('node:fs'),vm=require('node:vm');
const source=fs.readFileSync(require('node:path').join(__dirname,'index.html'),'utf8').split('<script>')[1].split('</script>')[0];
vm.runInNewContext(source+'\nconsole.log(selfTest()+" tests passed");',{console});
