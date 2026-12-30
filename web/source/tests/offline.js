// the store build with no internet at all, and a file on the phone that outlives the browser's own storage. First: python3 build.py store
process.env.PAGE='../../store.html';
(async()=>{const fs=require('fs'),os=require('os'),path=require('path'),F=path.join(fs.mkdtempSync(path.join(os.tmpdir(),'bob-')),'save.json');
let asked=[];
const go=async()=>{const p=await require('./lib').start({locks:1,offline:true},()=>{window.BobSave={put:t=>window.filePut(t),get:()=>window.fileGet()};window.BobStore={buy:async()=>false,restore:async()=>{throw 1},listen:()=>{},ad:async()=>false,warm:()=>{},consent:()=>{}}});return p};
const lib=require('./lib'),{chromium}=require(process.env.PW||'playwright'),L=chromium.launch.bind(chromium);
chromium.launch=async o=>{const b=await L(o),N=b.newContext.bind(b);b.newContext=async o=>{const c=await N(o);await c.exposeFunction('filePut',t=>fs.writeFileSync(F,t));await c.exposeFunction('fileGet',()=>fs.existsSync(F)?fs.readFileSync(F,'utf8'):null);c.on('request',r=>{if(!/^(file|data|blob):/.test(r.url()))asked.push(r.url())});return c};return b};
let p=await go();const n=s=>p.locator(s).count();
p.ok('opens with no internet',await n('#grid button[data-id]')===140);p.ok('its own letters are used',await p.evaluate(async()=>{await document.fonts.load('800 20px Nunito','Ζωγραφική');await document.fonts.load('800 20px Nunito','Coloring');return[...document.fonts].filter(f=>f.status==='loaded').length>=2}));await p.shot('o1');
await p.$eval('[data-id=cat]',b=>b.click());await p.waitForTimeout(200);for(const k of[0,1,2,3,4])await p.hit('cat',k);await p.tap('#back');
await p.evaluate(()=>localStorage['bobcolor.shop']);await p.tap('#tobuy');await p.tap('#goods [data-buy=pack1]');await p.waitForTimeout(100);p.ok('buying without internet says why',(await p.textContent('#have')).includes('internet'));await p.tap('#restore');await p.waitForTimeout(100);p.ok('restoring without internet says why',(await p.textContent('#restore')).includes('internet'));await p.tap('#sshut');
await p.waitForTimeout(1500);const f=JSON.parse(fs.readFileSync(F,'utf8'));const coloured=f.save.cat.f.length;p.ok('the file has the colours: '+coloured,coloured>=3);await p.end();
// bought earlier, then the phone clears the browser's storage (a new context has none)
f.shop.own=['noads','pack1'];fs.writeFileSync(F,JSON.stringify(f));p=await go();await p.waitForTimeout(300);
p.ok('colours come back from the file',(await p.evaluate(()=>document.querySelector('[data-id=cat] .track')!==null)));p.ok('bought packs stay open without internet',await n('#grid button[data-id]:not(.lk)')===140);
// an older file never overwrites newer colours
await p.evaluate(()=>{const s=JSON.parse(localStorage['bobcolor.v2']||'{}');s.t=Date.now()+9e6;s.save={dog:{f:[[0,'#d42a35']],done:false}};localStorage['bobcolor.v2']=JSON.stringify(s)});await p.evaluate(()=>{window.BobSave=null});await p.reload();await p.waitForTimeout(500);
p.ok('the newer copy wins',await p.evaluate(()=>document.querySelector('[data-id=dog] .track')!==null&&document.querySelector('[data-id=cat] .track')===null));await p.end();
// a broken file
fs.writeFileSync(F,'{broken');p=await go();p.ok('a broken file does not stop the app',await n('#grid button[data-id]')===140);await p.end();
console.log(asked.length?'FAIL':'ok  ','nothing asked from the internet',asked.slice(0,3).join());if(asked.length)process.exitCode=1})()
