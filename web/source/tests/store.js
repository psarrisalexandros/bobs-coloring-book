// the store build with a pretend phone side. First: python3 build.py store
process.env.PAGE='../../store.html';
(async()=>{const p=await require('./lib').start({locks:1},()=>{window.LOG=[];window.BUY=false;window.AD=true;
 window.BobStore={buy:async g=>{LOG.push('buy '+g);return BUY},restore:async()=>{if(window.DEAD)throw 1;return['pack1','pack2','junk']},listen:f=>{window.TELL=f;setTimeout(()=>f([],{noads:'$1.29',pack1:'$1.49'}),50)},ad:async()=>{LOG.push('ad');return AD},warm:()=>LOG.push('warm'),asks:()=>true,consent:()=>LOG.push('consent')}});
const n=s=>p.locator(s).count(),shop=()=>p.evaluate(()=>JSON.parse(localStorage['bobcolor.shop']||'{}')),log=()=>p.evaluate(()=>LOG.join());
await p.waitForTimeout(200);p.ok('price comes from the store',(await p.textContent('.offer button')).includes('$1.49'));
await p.evaluate(()=>TELL([],{}));await p.waitForTimeout(50);p.ok('no price known: no made up price',!/[0-9€]/.test(await p.textContent('.offer button')));await p.evaluate(()=>TELL([],{noads:'$1.29',pack1:'$1.49'}));
await p.tap('#tobuy');p.ok('no trial buttons',!await p.isVisible('#trial'));await p.tap('#goods [data-buy=pack1]');await p.waitForTimeout(100);p.ok('a cancelled purchase opens nothing and says so',(await p.textContent('#have')).includes('δεν ολοκληρώθηκε')&&await n('#grid .lk')===100&&await n('#grid button[data-id]')===140);
await p.evaluate(()=>{BUY='pending'});await p.tap('#goods [data-buy=pack1]');await p.waitForTimeout(100);p.ok('a purchase waiting for approval says so',(await p.textContent('#have')).includes('περιμένει')&&await n('#grid .lk')===100);
await p.evaluate(()=>TELL(['pack1']));await p.waitForTimeout(100);p.ok('and opens by itself when approved',await n('#grid button[data-id]:not(.lk)')===140);
await p.tap('#adpriv');p.ok('ad privacy choices reach the phone',(await log()).includes('consent'));
await p.evaluate(()=>{DEAD=1});await p.tap('#restore');await p.waitForTimeout(100);p.ok('restore that fails says so and takes nothing away',(await p.textContent('#restore')).includes('δεν ολοκληρώθηκε')&&await n('#grid button[data-id]:not(.lk)')===140);
await p.evaluate(()=>{DEAD=0});await p.tap('#restore');await p.waitForTimeout(100);p.ok('restore brings back two packs',await n('#grid button[data-id]:not(.lk)')===240);await p.tap('#sshut');
await p.reload();await p.waitForTimeout(500);p.ok('a store that knows nothing takes nothing away',await n('#grid button[data-id]:not(.lk)')===240);
// back button of the phone
const back=()=>p.evaluate(()=>BobBack());await p.tap('#tobuy');p.ok('back closes a window',await back()&&!await p.isVisible('#shop'));await p.$eval('[data-id=panda]',b=>b.click());await p.waitForTimeout(100);p.ok('back leaves a picture',await back()&&await p.isVisible('#home'));p.ok('back at the start is left to the phone',!await back());
// ads
const due=()=>p.evaluate(()=>{const s=JSON.parse(localStorage['bobcolor.shop']);s.since=['cat','dog','fox','lion','owl'];localStorage['bobcolor.shop']=JSON.stringify(s)});
await due();await p.reload();await p.waitForTimeout(400);await p.evaluate(()=>{AD=false});await p.$eval('[data-id=panda]',b=>b.click());await p.waitForTimeout(100);await p.tap('#back');await p.waitForTimeout(100);
p.ok('no ad to show: the app goes on and tries again later',(await log()).includes('ad')&&await p.isVisible('#home')&&!await p.isVisible('#ad')&&(await shop()).since.length===5&&(await log()).includes('warm'));
await p.evaluate(()=>{AD=true});await p.$eval('[data-id=panda]',b=>b.click());await p.waitForTimeout(100);await p.tap('#back');await p.waitForTimeout(100);p.ok('ad shown: counting starts again',(await shop()).since.length===0);await p.end()})()
