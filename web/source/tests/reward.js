(async()=>{const p=await require('./lib').start(),seed=(await 0,p.art);
// one tap short of finishing three pictures, so the test ends each by hand
const col=(id,n)=>{const a=seed.find(x=>x.id===id);return a.regs.map((r,i)=>[i,a.pal[r[0]]]).slice(0,n??a.regs.length)};
await p.evaluate(s=>localStorage['bobcolor.v2']=JSON.stringify(s),{save:{tulips:{f:col('tulips'),done:false},cat:{f:col('cat'),done:false},city:{f:col('city',50),done:false}},set:{lock:false}});
await p.reload();await p.waitForTimeout(300);p.ok('gifts stay hidden',await p.locator('#grid button').count()===p.art.length-2&&!await p.locator('#themes [data-k=gift]').count());
await p.tap('#toalb');p.ok('empty album says so',await p.isVisible('#none'));await p.tap('#aback');
const words=[];for(const id of['tulips','cat','city']){await p.$eval(`[data-id=${id}]`,b=>b.click());await p.waitForTimeout(200);await p.tap('#fin');await p.waitForTimeout(900);words.push(await p.textContent('#nice'));if(id==='cat')p.ok('no gift yet',!await p.isVisible('#open'));if(id!=='city')await p.tap('#more')}
p.ok('kind words change: '+words.join(' / '),words[0]!==words[1]&&words[1]!==words[2]);p.ok('gift after the third',await p.isVisible('#open'));await p.shot('r1');
await p.tap('#open');await p.waitForTimeout(200);await p.shot('r2');await p.tap('#glater');p.ok('later closes it',!await p.isVisible('#open'));await p.tap('#more');
p.ok('gift is in the gallery',await p.locator('#grid button').count()===p.art.length-1&&await p.locator('#themes [data-k=gift]').count()===1);
await p.$eval('[data-id=cat]',b=>b.click());await p.waitForTimeout(200);await p.tap('#again');await p.shot('r5');await p.tap('#yes');await p.waitForTimeout(200);await p.tap('#back');
await p.tap('#toalb');await p.waitForTimeout(200);p.ok('album keeps the cat after starting again',await p.locator('#wall button').count()===3);await p.shot('r3');
const k=await p.$$eval('#wall b',b=>b.findIndex(x=>x.textContent.includes('Γάτα')));await p.locator('#wall button').nth(k).tap();await p.waitForTimeout(200);await p.shot('r4');
await p.tap('#wdel');p.ok('remove asks first',await p.isVisible('#work'));await p.tap('#wdel');p.ok('removed',await p.locator('#wall button').count()===2);
await p.reload();await p.waitForTimeout(300);const s=await p.saved();p.ok('kept after reload',s.gifts.length===1&&s.album.length===0&&s.save.city.done&&s.save.city.at>0);
p.ok('no sideways scroll',await p.evaluate(()=>document.documentElement.scrollWidth)===393);await p.end()})()
