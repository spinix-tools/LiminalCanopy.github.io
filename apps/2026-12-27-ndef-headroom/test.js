// Node.js: node test.js
const fs=require("node:fs");
const assert=require("node:assert/strict");
const source=fs.readFileSync(__dirname+"/index.html","utf8");
const start=source.indexOf("function audit("),end=source.indexOf("\nconst sample=",start);
const audit=new Function(source.slice(start,end)+";return audit;")();
function check(name,fn){assert.ok(fn(),name);console.log("PASS",name)}
const one=(t,n,lang="-")=>audit("a\t"+t+"\t"+lang+"\t"+n,0).variants[0];
check("known vector",()=>one("U","http://www.example.com").packed.hex==="03 10 d1 01 0c 55 01 65 78 61 6d 70 6c 65 2e 63 6f 6d fe");
check("UTF8",()=>one("T","日本語","ja").packed.detail[0].payload===12 && one("T","😀","en").packed.detail[0].payload===7);
check("TLV boundary",()=>one("T","a".repeat(247),"en").packed.required===257&&one("T","a".repeat(248),"en").packed.required===260);
check("SR boundary",()=>one("T","a".repeat(252),"en").packed.detail[0].short&&one("T","a".repeat(253),"en").packed.detail[0].record===263);
check("capacity boundary",()=>one("T","a".repeat(134),"en").fits[0]&&!one("T","a".repeat(135),"en").fits[0]);
check("reserve",()=>audit("a\tT\ten\t"+"a".repeat(134),1).common===496);
check("multi",()=>audit("a\tT\ten\tX\na\tT\ten\tY",0).variants[0].packed.hex==="03 10 91 01 04 54 02 65 6e 58 51 01 04 54 02 65 6e 59 fe");
check("common",()=>audit("a\tT\ten\tX\nb\tT\ten\t"+"x".repeat(500),0).common===872);
check("compression",()=>one("U","https://www.example.com").plain.required-one("U","https://www.example.com").packed.required===12);
check("300 rows",()=>audit(Array.from({length:300},(_,i)=>"a"+i+"\tT\ten\tX").join("\n"),0).variants.length===300);
check("oversize",()=>audit(Array(40).fill("a\tT\ten\t"+"x".repeat(1800)).join("\n"),0).common===null);
for(const [s,r] of [["",0],["a\tX\t-\tx",0],["a\tT\t日本\tX",0],["a\tU\t-\tftp://x",0],["a\tT\ten\tX",1.5],[Array(301).fill("a\tT\ten\tX").join("\n"),0]])assert.throws(()=>audit(s,r));
