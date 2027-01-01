// A finger that the phone never reported as lifted must not freeze the picture. Run: PW=<path to playwright> node frozen.js
(async()=>{const p=await require('./lib').start(),id='cat',f=async()=>(await p.saved()).save[id].f;
const big=p.art.find(a=>a.id===id).regs.map((r,i)=>[r[3],i]).sort((a,b)=>b[0]-a[0]).map(x=>x[1]),has=async k=>(await f()).find(e=>e[0]===k)?.[1];
const lost=(n=77)=>p.evaluate(n=>{const c=document.getElementById('cv'),b=c.getBoundingClientRect();c.dispatchEvent(new PointerEvent('pointerdown',{pointerId:n,pointerType:'touch',clientX:b.x+190,clientY:b.y+200}))},n);
await p.tap(`[data-id=${id}]`);await p.waitForTimeout(300);for(let i=0;i<30;i++)await p.hit(id,big[i]);
await lost();await p.tap('#fin');await p.waitForTimeout(700);await p.tap('#cont');await p.waitForTimeout(500);
await p.tap('[data-h="#2370c4"]');await p.hit(id,big[33]);p.ok('colours after Done and Keep coloring',await has(big[33])==='#2370c4');
await lost();await p.hit(id,big[0]);p.ok('the next touch colours, with a lost finger before it',await has(big[0])==='#2370c4');
await lost();await p.tap('#rub');await p.hit(id,big[1]);p.ok('the eraser works too',await has(big[1])===undefined);
// two lost fingers, and a phone that still counts them, so the new touch is not the first one: nothing could be coloured, erased or zoomed
const pic=()=>p.evaluate(()=>{const c=document.getElementById('cv'),d=c.getContext('2d').getImageData(0,0,c.width,c.height).data;let h=0;for(let i=0;i<d.length;i+=97)h=(h*31+d[i])|0;return h});
const s=await p.context().newCDPSession(p),T=(type,pts)=>s.send('Input.dispatchTouchEvent',{type,touchPoints:pts.map(([x,y],id)=>({x,y,id}))});
await p.evaluate(()=>{const g=Object.getOwnPropertyDescriptor(PointerEvent.prototype,'isPrimary');Object.defineProperty(PointerEvent.prototype,'isPrimary',{configurable:true,get:()=>false});window.back=()=>Object.defineProperty(PointerEvent.prototype,'isPrimary',g)});
await p.tap('#rub');await lost();await lost(78);await p.hit(id,big[4]);p.ok('one touch colours after two lost fingers',await has(big[4])==='#2370c4');
await lost();await lost(78);const z=await pic();await T('touchStart',[[150,300],[250,300]]);for(let i=1;i<8;i++)await T('touchMove',[[150-i*12,300],[250+i*12,300]]);await T('touchEnd',[]);await p.waitForTimeout(300);p.ok('two fingers zoom after two lost fingers',z!==await pic());
await p.tap('#fit');await p.waitForTimeout(500);await p.evaluate(()=>window.back());await p.tap('#rub');
// a promised frame that never comes
await p.tap('#rub');await p.evaluate(()=>{const r=window.requestAnimationFrame;window.requestAnimationFrame=()=>{window.requestAnimationFrame=r;return 999999}});
const a=await pic();await p.hit(id,big[2]);await p.waitForTimeout(600);await p.hit(id,big[3]);await p.waitForTimeout(500);p.ok('the picture is drawn again after a lost frame',a!==await pic());
await p.end()})()
