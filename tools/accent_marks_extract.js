const fs=require("fs");const cp=require("child_process");
const base="/workspace/rudn_library/РУДН_Эльнур/03_ПРЕДМЕТЫ/Латынь/";
const files=cp.execSync('grep -rIlE "[āēīōūăĕĭŏŭ]" "'+base+'" /workspace/stepik_latin --include=*.md --include=*.txt',{encoding:"utf8"}).trim().split("\n");
const re=/[A-Za-z\u0100-\u017F]*[āēīōūȳăĕĭŏŭ][A-Za-z\u0100-\u017F]*/g;
const MARK={ā:"a",ē:"e",ī:"i",ō:"o",ū:"u",ȳ:"y",ă:"a",ĕ:"e",ĭ:"i",ŏ:"o",ŭ:"u"};
const map={};const src={};
for(const f of files){const t=fs.readFileSync(f,"utf8").normalize("NFC");
 for(const m of t.match(re)||[]){const k=m.toLowerCase().replace(/[āēīōūȳăĕĭŏŭ]/g,c=>MARK[c]);
  if(!/^[a-z]+$/.test(k))continue;
  (map[k]=map[k]||new Set()).add(m.toLowerCase());(src[k]=src[k]||new Set()).add(f.split("/").pop());}}
const out={};for(const k in map)out[k]={forms:[...map[k]],src:[...src[k]]};
fs.writeFileSync("/workspace/latin/marked.json",JSON.stringify(out,null,1));
console.log(files.length,Object.keys(out).length);
const words=JSON.parse(fs.readFileSync("/tmp/words.json"));
const toks=new Set();words.forEach(o=>(o.gram?o.head:o.lat).replace(/[()]/g,"").split(/\s+/).forEach(x=>toks.add(x.toLowerCase())));
let hit=0,miss=[];for(const t of toks){if(out[t])hit++;else miss.push(t);}
console.log("hit",hit,"of",toks.size);
console.log(miss.join(" "));
const conflict=Object.entries(out).filter(([k,v])=>v.forms.length>1);console.log("conflicts",conflict.length,conflict.slice(0,20).map(([k,v])=>v.forms.join("/")).join(" ; "));
