// music and touch sounds. A copy of every sound the page asks for is kept in window.heard
(async()=>{const p=await require('./lib').start({viewport:{width:360,height:740}},()=>{window.heard=[];for(const C of[OscillatorNode,AudioBufferSourceNode]){const o=C.prototype.start;C.prototype.start=function(...a){if(this.hz)heard.push(this.hz);return o.apply(this,a)}}window.ACS=[];const A=AudioContext;window.AudioContext=class extends A{constructor(...a){super(...a);ACS.push(this)}}});
const run=()=>p.evaluate(()=>ACS.map(a=>a.state).join()),count=()=>p.evaluate(()=>heard.length);
await p.evaluate(()=>{});p.ok('silent until the first touch',await count()===0);
await p.tap('h1');await p.waitForTimeout(600);p.ok('music starts with the first touch',await run()==='running'&&await count()>3);
for(const l of['en','el','de','fr','es','it','pt','nl']){await p.selectOption('#lang',l);await p.tap('#tosnd');await p.waitForTimeout(60);p.ok(l+' fits',await p.evaluate(()=>{const d=document.querySelector('#tune');return document.documentElement.scrollWidth===360&&d.scrollWidth<=d.clientWidth&&[...d.querySelectorAll('button,span')].every(b=>b.scrollWidth<=b.clientWidth+1||b.tagName==='SPAN'&&b.getBoundingClientRect().right<350)&&!d.innerText.includes('undefined')}));if(l==='el')await p.shot('n1');await p.tap('#tshut')}
await p.selectOption('#lang','el');await p.shot('n0');
for(const k of[2,3,1]){await p.tap('#tosnd');const n=await count();await p.tap(`[data-m="${k}"]`);await p.waitForTimeout(500);p.ok('piece '+k+' plays and is remembered',await count()>n&&(await p.saved()).set.mus===k);await p.tap('#tshut')}
await p.tap('#tosnd');await p.tap('[data-m="0"]');await p.tap('#tshut');await p.waitForTimeout(1500);let n=await count();await p.waitForTimeout(1500);p.ok('no music means no music',await count()===n);
await p.$eval('[data-id=cat]',b=>b.click());await p.waitForTimeout(300);await p.shot('n2');
const R=p.art.find(a=>a.id==='cat').regs.map((r,i)=>[i,r[2],r[3]]).filter(r=>r[2]>12).sort((a,b)=>a[1]-b[1]);const tone=async k=>{n=await count();await p.hit('cat',k);await p.waitForTimeout(120);return p.evaluate(n=>heard.slice(n),n)};
const hi=await tone(R[0][0]),lo=await tone(R[R.length-1][0]);p.ok('one sound for each area, high up = high note '+hi.map(Math.round)+' '+lo.map(Math.round),hi.length===1&&lo.length===1&&hi[0]>lo[0]*1.5);
await p.tap('#rub');const cl=await tone(R[0][0]);p.ok('eraser has its own low sound',cl.length===1&&cl[0]<lo[0]);await p.tap('#rub');
await p.tap('#snd');await p.tap('#tick');await p.tap('#tshut');p.ok('touch sound off, silent and crossed out',(await tone(R[1][0])).length===0&&await p.$eval('#snd',b=>b.classList.contains('mute')));
n=await count();await p.tap('#fin');await p.waitForTimeout(300);p.ok('finish is silent too',await count()===n);await p.tap('#more');
await p.reload();await p.waitForTimeout(500);await p.tap('h1');await p.waitForTimeout(500);p.ok('choices survive a restart, and nothing plays',await count()===0&&await run()==='');
await p.tap('#tosnd');await p.tap('[data-m="2"]');await p.waitForTimeout(400);p.ok('music again',await run()==='running'&&await count()>0);
await p.evaluate(()=>{Object.defineProperty(document,'hidden',{value:true,configurable:true});document.dispatchEvent(new Event('visibilitychange'))});await p.waitForTimeout(300);p.ok('stops when the app is left',await run()==='suspended');
await p.evaluate(()=>{Object.defineProperty(document,'hidden',{value:false,configurable:true});document.dispatchEvent(new Event('visibilitychange'))});await p.waitForTimeout(300);p.ok('comes back with the app',await run()==='running');
await p.end()})();
