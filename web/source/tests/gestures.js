const {chromium}=require(process.env.PW||'playwright');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'});const c=await b.newContext({viewport:{width:393,height:800},hasTouch:true,isMobile:true,locale:'en-US'});const p=await c.newPage();const er=[];p.on('pageerror',e=>er.push(e.message));
await p.goto('file://'+require('path').resolve(__dirname,'../../index.html')+'',{waitUntil:'domcontentloaded'});await p.waitForTimeout(400);await p.tap('[data-id=island]');await p.waitForTimeout(300);
const s=await c.newCDPSession(p);const T=(type,pts)=>s.send('Input.dispatchTouchEvent',{type,touchPoints:pts.map(([x,y],id)=>({x,y,id}))});
const h=()=>p.evaluate(()=>{const c=document.getElementById('cv');return c.toDataURL().length+':'+c.toDataURL().slice(5000,5040)});
const a=await h();await T('touchStart',[[150,350],[250,350]]);for(let i=1;i<8;i++)await T('touchMove',[[150-i*12,350],[250+i*12,350]]);await T('touchEnd',[]);await p.waitForTimeout(200);const z=await h();
await T('touchStart',[[200,350]]);for(let i=1;i<8;i++)await T('touchMove',[[200+i*8,350+i*8]]);await T('touchEnd',[]);await p.waitForTimeout(200);const q=await h();
console.log('pinch changed',a!==z,'pan changed',z!==q,'filled by gestures',await p.textContent('#pct'),er);await p.screenshot({path:(process.env.OUT||'.')+'/g.png'});await b.close()})()
