const fs=require('fs'),vm=require('vm');
const src=fs.readFileSync('clone-03/assets/js/stay-a-moment.js','utf8');
const good=JSON.parse(fs.readFileSync('moments-committed.json','utf8'));
function mk(fetchImpl){
 class B{constructor(k){this.dataset={key:k};this.textContent=k}}
 const el=()=>({hidden:false,innerHTML:'',h:{},addEventListener(t,f){this.h[t]=f}});
 const E={'sam-card':el(),'sam-chips':el(),'sam-prompt':el(),'sam-loading':el(),'sam-result':el()};
 E['sam-loading'].hidden=E['sam-result'].hidden=true;
 const w={h:{},addEventListener(t,f){this.h[t]=f},scrollTo(){}};let pushes=0;
 vm.runInNewContext(src,{document:{getElementById:i=>E[i],querySelector:()=>null},window:w,HTMLButtonElement:B,history:{pushState(){pushes++}},fetch:fetchImpl,Math,String,console});
 return {click:k=>E['sam-chips'].h.click({target:new B(k)}),pop:s=>w.h.popstate({state:s}),st:()=>`prompt=${!E['sam-prompt'].hidden} loading=${!E['sam-loading'].hidden} result=${!E['sam-result'].hidden} pushes=${pushes}`,html:()=>E['sam-result'].innerHTML};
}
const t=()=>new Promise(r=>setTimeout(r,20));
(async()=>{
 const ok=async()=>({ok:true,json:async()=>good});
 for(const k of Object.keys(good.moments)){const a=mk(ok);a.click(k);await t();console.log(k,a.st(),'len',a.html().length,'undefined?',/undefined|null/.test(a.html()))}
 let a=mk(ok);a.click('weary');await t();a.pop(null);console.log('back',a.st());a.pop({sam:'weary'});console.log('forward',a.st());
 let rel;a=mk(()=>new Promise(r=>rel=()=>r({json:async()=>good})));a.click('weary');a.pop(null);console.log('back while loading',a.st());rel();await t();console.log('  then fetch completes',a.st());
 let n=0;a=mk(async()=>{if(!n++)throw Error('net');return {json:async()=>good}});a.click('weary');await t();console.log('fetch reject',a.st(),a.html());a.pop(null);a.click('weary');await t();console.log('  retry',a.st(),a.html().length);
 a=mk(async()=>({ok:false,status:404,json:async()=>JSON.parse('<html>')}));a.click('weary');await t();console.log('404 html',a.st(),a.html());
 const bad=JSON.parse(JSON.stringify(good));delete bad.moments.weary.song;a=mk(async()=>({json:async()=>bad}));a.click('weary');await t();console.log('no song',a.html());
 a=mk(ok);a.click('zzz');await t();console.log('unknown',a.st(),a.html());
 const x=JSON.parse(JSON.stringify(good)),p='"><img src=x onerror=1>';const m=x.moments.weary;m.scripture.text=m.scripture.display=m.song.title=m.song.url=p;m.passage_ids=['q'];x.passages.q={segments:[{t:'text',v:p},{t:'quote',v:p,ref:p}],book_title:p,book_url:p,lesson_number:p,lesson_title:p};a=mk(async()=>({json:async()=>x}));a.click('weary');await t();console.log('escape: raw <img present',a.html().includes('<img'));
})();
