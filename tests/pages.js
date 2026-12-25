const {chromium}=require('playwright');const U='file://'+require('path').resolve(__dirname,'../index.html');
(async()=>{const b=await chromium.launch();const errs=[];let ok=0;const T=(n,c)=>{c?ok++:console.log('FAIL',n)};
const ctx=await b.newContext({viewport:{width:1100,height:850},permissions:['clipboard-read','clipboard-write'],timezoneId:'Asia/Riyadh'});
await ctx.route(/fonts\.(googleapis|gstatic)/,r=>r.abort());
const p=await ctx.newPage();p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>m.type()=='error'&&!/ERR_FAILED/.test(m.text())&&errs.push(m.text()));
await p.clock.install({time:new Date('2026-12-25T09:00:00Z')});
await p.goto(U);
const go=async h=>{await p.evaluate(h=>location.hash=h,h);await p.waitForFunction(h=>location.hash=='#'+h,h);await p.waitForTimeout(15)};
const txt=s=>p.locator(s).first().innerText();
// all links resolve
const routes=await p.evaluate(()=>['home','bios','cats','hadith','search','journey','journey-story','quizzes','quiz-daily','achievements','sources',...COMPANIONS.flatMap(c=>['c-'+c.id,'quiz-'+c.id]),...CATS.map(c=>'cat-'+c[0])]);
const R=new Set(routes);
for(const r of routes){await go(r);const l=await p.$$eval('a[href^="#"]',a=>a.map(x=>x.getAttribute('href').slice(1)));l.forEach(x=>T('link '+x+' in '+r,R.has(x)));const t=await txt('#app');T('text '+r,t.length>60&&!/undefined|null|NaN|\[object/.test(t));}
// month rotation
T('rotation',await p.evaluate(()=>new Set([...Array(30)].map((_,i)=>companionOf(addDays(dayKey(),i)).id)).size)==30);
// search
await go('home');for(const [q,e] of [['الفاروق','عمر بن الخطاب'],['مؤتة','جعفر'],['غفار','أبو ذر'],['الحياء','تستحي'],['خالد بن الوليد','خالد'],['سلمان','سلمان'],['الأنصار','معاذ'],['بدر','حمزة']]){await go('home');await p.fill('#q-home',q);await p.click('.search .btn');await p.waitForTimeout(20);const t=(await txt('#list')).replace(/[\u064b-\u0652]/g,'');T('search '+q,t.includes(e))}
await p.fill('#q-search','ززززز');T('none',(await txt('#list')).includes('لا توجد نتائج'));
await go('bios');await p.selectOption('#b-cat','ansar');T('ansar',await p.locator('#list .card').count()==4);await p.fill('#b-q','معاذ');T('muadh',await p.locator('#list .card').count()==1);
await p.fill('#b-q','');await p.selectOption('#b-cat','');for(const s of ['abc','unread'])  {await p.selectOption('#b-sort',s);T(s,await p.locator('#list .card').count()==30)}await p.selectOption('#b-sort','default');
await go('hadith');await p.selectOption('#h-topic','الأذكار');T('topic',await p.locator('#list .hd').count()>=3);await p.selectOption('#h-topic','');
await p.locator('[data-copy]').first().click();await p.waitForTimeout(20);const cp=await p.evaluate(()=>navigator.clipboard.readText());T('copy',cp.includes('الترمذي 1987'));
// quiz: wrong 1, right 4, reload mid
await go('quiz-umar');const ans=async right=>{await p.evaluate(r=>{const q=quiz.qs[quiz.ans.length];const j=q.opts.findIndex(o=>r?o===q.right:o!==q.right);document.querySelector(`[data-opt="${j}"]`).click()},right);};
await ans(false);T('wrong shown',await p.locator('.opt.wrong').count()==1);await p.click('[data-next]');await ans(true);
await p.reload();T('resume',(await txt('.quiz')).includes('السؤال 3'));
await ans(true);await p.click('[data-next]');await ans(true);await p.click('[data-next]');await ans(true);await p.click('[data-next]');T('4/5',(await txt('.big'))=='4 من 5');
T('points4',await p.evaluate(()=>points())==4);
await p.click('[data-again]');for(let i=0;i<5;i++){await ans(true);await p.click('[data-next]')}T('practice no pts',await p.evaluate(()=>points())==4&&(await txt('.big'))=='5 من 5');
// journey 
await go('journey');await p.click('[data-step=s]');await p.click('[data-step=r]');await p.click('.gold[href="#quiz-daily"]');await p.waitForTimeout(20);
for(let i=0;i<5;i++){await ans(true);await p.click('[data-next]')}T('daily 9',await p.evaluate(()=>points())==9);T('streak1',await p.evaluate(()=>streak())==1);
await p.clock.setFixedTime(new Date('2026-12-26T09:00:00Z'));await p.reload();await go('home');T('new day',(await txt('.stats')).includes('9')&&await p.evaluate(()=>streak())==1&&(await txt('.deep')).includes('لم تُقرأ'));
await p.clock.setFixedTime(new Date('2026-12-28T09:00:00Z'));T('streak broken',await p.evaluate(()=>streak())==0);
// fav/read
await go('c-bilal');await p.click('[data-fav]');await p.click('[data-read]');await go('achievements');T('fav',(await txt('#app')).includes('بلال'));await p.reload();T('persist',(await txt('#app')).includes('بلال'));
await go('quizzes');await p.click('[data-random]');await p.waitForTimeout(20);T('random',/^#quiz-/.test(await p.evaluate(()=>location.hash)));
// merge
T('merge',await p.evaluate(()=>{const m=merge({quiz:{a:{s:2,t:1}},fav:{x:{v:true,t:1}}},{quiz:{a:{s:5,t:2}},fav:{x:{v:false,t:2}}});return m.quiz.a.s==2&&!m.fav.x.v}));
// widths
for(const w of [360,390,720,1100]){await p.setViewportSize({width:w,height:800});for(const r of routes){await go(r);const o=await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth);T(`overflow ${w} ${r} ${o}`,o<=0)}}
await p.setViewportSize({width:390,height:800});await go('home');await p.click('#menu');T('menu',await p.locator('#nav a').first().isVisible());await p.click('#nav a[href="#sources"]');await p.waitForTimeout(20);T('menu closes',!(await p.locator('#nav').isVisible()));
console.log('ok',ok,'errs',errs);
const c2=await b.newContext({viewport:{width:1100,height:800},ignoreHTTPSErrors:true});const sh=async(h,n,w,th,full)=>{const q=await c2.newPage();await q.setViewportSize({width:w,height:850});await q.goto(U+'#'+h);if(th)await q.evaluate(t=>document.documentElement.dataset.theme=t,th);await q.waitForTimeout(700);await q.screenshot({path:__dirname+'/shots/'+n+'.png',fullPage:full});await q.close()};
await Promise.all([sh('home','home',1100,'',true),sh('home','mob',390,'',true),sh('c-khalid','bio',1100,'dark',true),sh('journey','jr',390,'dark',true)]);
await b.close()})()
