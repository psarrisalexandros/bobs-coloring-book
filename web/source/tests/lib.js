// Run: PW=<path to playwright> node free.js | node locked.js cat | node migrate.js
const {chromium}=require(process.env.PW||'playwright'),path=require('path');
const URL='file://'+path.resolve(__dirname,process.env.PAGE||'../../index.html');
const AL=[...Array(92).keys()].map(i=>String.fromCharCode(i+35)).filter(c=>!'<\\`'.includes(c)).slice(0,88).join('');
const unpack=s=>{let k=0;const nx=()=>{let m=1,t=0;for(;;){const d=AL.indexOf(s[k++]);t+=d*m;if(d<60)break;m*=28}return t%2?-(t+1)/2:t/2},R=[];while(k<s.length){const c=nx(),x=nx()/2,y=nx()/2,r=nx()/2,n=nx();for(let q=0;q<n;q++){const m=nx();for(let i=0;i<2*m;i++)nx()}R.push([c,x,y,r])}return R};
exports.start=async(o={},before)=>{const b=await chromium.launch({executablePath:process.env.CHROME||'/usr/bin/google-chrome'});
 const c=await b.newContext({viewport:{width:393,height:800},deviceScaleFactor:2,hasTouch:true,isMobile:true,locale:'el-GR',...o});if(before)await c.addInitScript(before);
 const p=await c.newPage();p.setDefaultTimeout(6000);p.errs=[];p.on('pageerror',e=>p.errs.push(e.message));await p.goto(URL,{waitUntil:'domcontentloaded'});await p.waitForTimeout(400);
 // open all packs with the app's own trial button; writing localStorage from an init script can lose what the page saved
 if(!o.locks)await p.evaluate(()=>document.getElementById('tall').click());
 p.art=JSON.parse(await p.$eval('#art',e=>e.textContent));for(const a of p.art)a.regs=unpack(a.regs);p.shot=n=>p.screenshot({path:(process.env.OUT||'.')+'/'+n+'.png'});
 p.pt=async(id,k)=>{const a=p.art.find(x=>x.id===id),r=a.regs[k],q=await p.$eval('#cv',c=>{const r=c.getBoundingClientRect();return{x:r.x,y:r.y,w:r.width,h:r.height}}),s=Math.min((q.w-24)/a.w,(q.h-24)/a.h);return[q.x+(q.w-a.w*s)/2+r[1]*s,q.y+(q.h-a.h*s)/2+r[2]*s]};
 p.hit=async(id,k)=>{await p.evaluate(()=>{document.getElementById('toast').hidden=true});await p.touchscreen.tap(...await p.pt(id,k))};
 p.saved=()=>p.evaluate(()=>JSON.parse(localStorage['bobcolor.v2']||'null'));
 p.ok=(n,v)=>{console.log(v?'ok  ':'FAIL',n);if(!v)process.exitCode=1};
 p.end=async()=>{p.ok('no script errors '+p.errs.join(' | '),!p.errs.length);await b.close()};return p};
