(async()=>{const p=await require('./lib').start(),n=()=>p.locator('#grid button').count();await p.shot('h1');
p.ok('all pictures shown',await n()===p.art.filter(a=>a.theme!=='gift').length);for(const l of[1,2,3]){await p.tap(`#levels [data-n="${l}"]`);p.ok('level '+l,await n()===p.art.filter(a=>a.level===l&&a.theme!=='gift').length)}
await p.shot('h2');await p.$eval('#themes [data-k="flowers"]',b=>b.click());p.ok('theme and level together',await n()===p.art.filter(a=>a.level===3&&a.theme==='flowers').length);
p.ok('no sideways scroll',await p.evaluate(()=>document.documentElement.scrollWidth)===393);await p.end();
// a theme that has no hard pictures: the level choice must drop, not show an empty page
const t=await require('./lib').start({},()=>{const J=JSON.parse;JSON.parse=(...q)=>{const v=J(...q);if(Array.isArray(v)&&v[0]?.regs)for(const a of v)if(a.theme==='travel'&&a.level===3)a.level=2;return v}});await t.tap('#levels [data-n="3"]');await t.$eval('#themes [data-k="travel"]',b=>b.click());t.ok('a level with nothing in it is dropped',await t.locator('#grid button').count()===t.art.filter(a=>a.theme==='travel').length);await t.end()})()
