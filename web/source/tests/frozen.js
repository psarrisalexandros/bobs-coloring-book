// A finger that the phone never reported as lifted must not freeze the picture. Run: PW=<path to playwright> node frozen.js
(async()=>{const p=await require('./lib').start(),id='cat',f=async()=>(await p.saved()).save[id].f;
const big=p.art.find(a=>a.id===id).regs.map((r,i)=>[r[3],i]).sort((a,b)=>b[0]-a[0]).map(x=>x[1]),has=async k=>(await f()).find(e=>e[0]===k)?.[1];
const lost=()=>p.evaluate(()=>{const c=document.getElementById('cv'),b=c.getBoundingClientRect();c.dispatchEvent(new PointerEvent('pointerdown',{pointerId:77,pointerType:'touch',clientX:b.x+190,clientY:b.y+200}))});
await p.tap(`[data-id=${id}]`);await p.waitForTimeout(300);for(let i=0;i<30;i++)await p.hit(id,big[i]);
await lost();await p.tap('#fin');await p.waitForTimeout(700);await p.tap('#cont');await p.waitForTimeout(500);
await p.tap('[data-h="#2370c4"]');await p.hit(id,big[33]);p.ok('colours after Done and Keep coloring',await has(big[33])==='#2370c4');
await lost();await p.hit(id,big[0]);p.ok('the next touch colours, with a lost finger before it',await has(big[0])==='#2370c4');
await lost();await p.tap('#rub');await p.hit(id,big[1]);p.ok('the eraser works too',await has(big[1])===undefined);
// a promised frame that never comes
await p.tap('#rub');await p.evaluate(()=>{const r=window.requestAnimationFrame;window.requestAnimationFrame=()=>{window.requestAnimationFrame=r;return 999999}});
const pic=()=>p.evaluate(()=>{const c=document.getElementById('cv'),d=c.getContext('2d').getImageData(0,0,c.width,c.height).data;let h=0;for(let i=0;i<d.length;i+=97)h=(h*31+d[i])|0;return h});
const a=await pic();await p.hit(id,big[2]);await p.waitForTimeout(600);await p.hit(id,big[3]);await p.waitForTimeout(500);p.ok('the picture is drawn again after a lost frame',a!==await pic());
await p.end()})()
