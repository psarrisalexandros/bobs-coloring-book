(async()=>{const p=await require('./lib').start({viewport:{width:360,height:640},colorScheme:'dark',locale:'en-US'},"localStorage['bobcolor.v1']||=JSON.stringify({cat:[...Array(65).keys()],island:[3,4,5]})");
p.ok('no sideways scroll',await p.evaluate(()=>document.documentElement.scrollWidth)===360);await p.shot('m1');
await p.tap('[data-id=island]');await p.waitForTimeout(200);const b=await p.$$eval('#top>*,#tools>*',e=>e.filter(x=>x.offsetWidth).every(x=>{const r=x.getBoundingClientRect();return r.left>=0&&r.right<=360}));p.ok('buttons fit 360px',b);await p.tap('#lock');await p.waitForTimeout(200);
p.ok('buttons fit 360px locked',await p.$$eval('#top>*,#tools>*',e=>e.filter(x=>x.offsetWidth).every(x=>{const r=x.getBoundingClientRect();return r.left>=0&&r.right<=360})));await p.shot('m2');
const s=(await p.saved()).save;p.ok('first version pictures carried over',s.cat.f.length===65&&s.cat.done&&s.island.f.length===3);await p.end()})()
