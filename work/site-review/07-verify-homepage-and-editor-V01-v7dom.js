const fs=require('fs'),vm=require('vm');const src=fs.readFileSync(process.argv[2]+'/assets/js/stay-a-moment.js','utf8');
const data=fs.readFileSync(process.argv[2]+'/assets/data/moments.json','utf8');
class Btn{constructor(k){this.dataset={key:k}}}
function env(fetchImpl){const els={};for(const n of['sam-card','sam-chips','sam-prompt','sam-loading','sam-result'])els[n]={hidden:n=='sam-loading'||n=='sam-result',innerHTML:'',l:{},addEventListener(t,f){this.l[t]=f}};
const w={l:{},addEventListener(t,f){this.l[t]=f},scrollTo(){}};const st=[null];let pos=0;
const history={pushState(s){st.length=pos+1;st.push(s);pos++}};
vm.runInNewContext(src,{document:{getElementById:i=>els[i],querySelector:()=>null},window:w,history,HTMLButtonElement:Btn,fetch:fetchImpl});
return{els,click:k=>els['sam-chips'].l.click({target:new Btn(k)}),go:d=>{pos+=d;w.l.popstate({state:st[pos]})},pos:()=>pos,v:()=>['prompt','loading','result'].filter(n=>!els['sam-'+n].hidden).join()+' histpos='+pos}}
const T=ms=>new Promise(r=>setTimeout(r,ms));
(async()=>{
let e=env(async()=>{await T(60);return{ok:true,json:async()=>JSON.parse(data)}});
e.click('grateful');await T(10);console.log('loading:',e.v());e.go(-1);console.log('back:',e.v());await T(100);console.log('fetch done:',e.v(),e.els['sam-result'].innerHTML.length);
e=env(async()=>({ok:true,json:async()=>JSON.parse(data)}));
e.click('hopeful');await T(10);console.log('picked:',e.v());e.go(-1);console.log('back:',e.v());e.go(1);await T(10);console.log('forward:',e.v());
// slow: back then choose another
let n=0;e=env(async()=>{const d=n++?20:80;await T(d);return{ok:true,json:async()=>JSON.parse(data)}});
e.click('anxious');await T(5);e.go(-1);e.click('grateful');await T(40);const a=e.els['sam-result'].innerHTML;console.log('second pick shown:',/biblegateway[^"]*/.exec(a)[0]);await T(80);console.log('after first resolves:',/biblegateway[^"]*/.exec(e.els['sam-result'].innerHTML)[0],e.v());
e=env(async()=>{throw 1});e.click('weary');await T(5);console.log('reject:',e.els['sam-result'].innerHTML);
})()
