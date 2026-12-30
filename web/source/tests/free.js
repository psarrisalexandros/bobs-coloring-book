(async()=>{const p=await require('./lib').start(),f=async()=>(await p.saved()).save.cat.f;
await p.shot('f1');await p.tap('[data-id=cat]');await p.waitForTimeout(300);
p.ok('free is the default',await p.getAttribute('#lock','aria-checked')==='false'&&!await p.isVisible('#pct'));
const big=p.art.find(a=>a.id==='cat').regs.map((r,i)=>[r[3],i]).sort((a,b)=>b[0]-a[0]).map(x=>x[1]);
await p.hit('cat',big[0]);let s=await f();p.ok('any area takes the chosen colour',s.length===1&&s[0][0]===big[0]&&s[0][1]==='#d42a35');
await p.tap('[data-h="#2370c4"]');await p.hit('cat',big[0]);s=await f();p.ok('recolour',s.length===1&&s[0][1]==='#2370c4');
await p.tap('#undo');s=await f();p.ok('undo brings the old colour back',s[0][1]==='#d42a35');
await p.tap('.all');await p.waitForTimeout(200);await p.shot('f2');p.ok('sheet has 56 colours + picture colours',await p.locator('#sw1 button').count()===56&&await p.locator('#sw2 button').count()===19);
await p.tap('#sw1 [data-h="#8f78de"]');p.ok('sheet closes',!await p.isVisible('#sheet'));await p.hit('cat',big[1]);s=await f();p.ok('sheet colour used',s[1][1]==='#8f78de');
await p.evaluate(()=>{const i=document.getElementById('ownc');i.value='#123456';i.dispatchEvent(new Event('change'))});await p.hit('cat',big[2]);s=await f();p.ok('own colour used',s[2][1]==='#123456');
await p.tap('#rub');await p.hit('cat',big[2]);s=await f();p.ok('eraser clears',s.length===2);await p.tap('#rub');
const cs=['#ff9540','#66bf5b','#ffd02e','#ee62a2','#3bb8ad'];for(let i=2;i<30;i++){if(i%5===0)await p.$eval(`[data-h="${cs[i/5%5|0]}"]`,b=>b.click());await p.hit('cat',big[i])}
await p.waitForTimeout(500);await p.shot('f3');
await p.tap('#lock');await p.waitForTimeout(300);await p.shot('f4');p.ok('lock shows numbers and keeps the colours',await p.isVisible('#pct')&&(await f()).length===30);
await p.hit('cat',big.slice(30).find(k=>p.art.find(a=>a.id==='cat').regs[k][0]!==0));await p.waitForTimeout(100);p.ok('locked mode explains a wrong area',await p.isVisible('#toast')&&(await f()).length===30);
await p.tap('#lock');await p.tap('#fin');await p.waitForTimeout(700);await p.shot('f5');p.ok('done early keeps the picture',await p.isVisible('#end'));
await p.tap('#replay');await p.waitForTimeout(1400);await p.tap('#cont');p.ok('continue',await p.isVisible('#pal')&&(await f()).length===30);
await p.reload();await p.waitForTimeout(300);p.ok('kept after reload',(await f()).length===30);await p.end()})()
