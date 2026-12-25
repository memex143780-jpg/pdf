const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));
await p.route(/fonts\./,r=>r.abort());
await p.addInitScript(()=>{window.sets=[];let cb,store={quiz:{'c-ali':{s:5,t:1}},read:{ali:'2026-01-01'},days:{},prog:{},fav:{}};const f=o=>Object.freeze(o);const fire=()=>cb({exists:true,data:()=>f(store),metadata:{fromCache:false}});
window.claude={use:async n=>n==='user'?{id:async()=>'u1'}:{doc:path=>({onSnapshot:c=>{cb=c;window.path=path;c({exists:false,data:()=>undefined,metadata:{fromCache:true}});setTimeout(fire,50)},set:async v=>{sets.push(v);store=v;setTimeout(fire,5)}})}}});
await p.goto('file://'+require('path').resolve(__dirname,'../index.html')+'#c-bilal');await p.waitForTimeout(200);
console.log('after load',await p.evaluate(()=>[path,points(),sets.length]));await p.click('[data-read]');await p.waitForTimeout(200);console.log('after read',await p.evaluate(()=>[sets.length,Object.keys(sets.at(-1).read)]));
await b.close()})()
