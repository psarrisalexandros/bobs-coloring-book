// the code for the store reviewers. CODE=... node review.js, after python3 build.py store
process.env.PAGE='../../store.html';
(async()=>{const p=await require('./lib').start({locks:1},()=>{window.BobStore={buy:async()=>false,restore:async()=>[],listen(){},ad:async()=>false,warm(){},asks:()=>false,consent(){}}});
const n=()=>p.locator('#grid button[data-id]:not(.lk)').count();
await p.tap('#tobuy');p.ok('the box is hidden',!await p.isVisible('#rev'));for(let i=0;i<6;i++)await p.tap('#shop h2');p.ok('and after 6 taps',!await p.isVisible('#rev'));await p.tap('#shop h2');p.ok('7 taps show it',await p.isVisible('#rev'));
await p.fill('#rcode','BOB-COLOR-WRONG');await p.tap('#rev button');await p.waitForTimeout(100);p.ok('a wrong code opens nothing',await n()===40||await p.locator('#goods [data-buy]').count()===2);
await p.fill('#rcode',(process.env.CODE||'').toLowerCase());await p.tap('#rev button');await p.waitForTimeout(400);p.ok('the right code opens everything',await p.locator('#goods [data-buy]').count()===0&&!await p.isVisible('#rev'));
await p.tap('#sshut');await p.reload();await p.waitForTimeout(500);p.ok('and it stays open',await p.locator('#grid .lk').count()===0);await p.end()})()
