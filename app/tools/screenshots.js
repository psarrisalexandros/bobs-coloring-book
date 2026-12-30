// The store screenshots: real screens of the store build, in every language. PW=… node tools/screenshots.js [language …]
const D=require('./draw.js'),fs=require('fs'),path=require('path'),web=path.join(__dirname,'../../web'),OUT=process.env.OUT||path.join(__dirname,'../../docs/store-assets/screens');
const SIZES={iphone:[440,956,3],iphonem:[402,874,3],ipad:[1032,1376,2],android:[405,720,8/3],tablet:[810,1440,4/3]};
const vivid=(h,k)=>{const n=parseInt(h.slice(1),16),c=[n>>16,n>>8&255,n&255],m=(c[0]+c[1]+c[2])/3;return'#'+c.map(v=>Math.max(0,Math.min(255,Math.round(m+(v-m)*k))).toString(16).padStart(2,'0')).join('')};
(async()=>{const art=JSON.parse(fs.readFileSync(web+'/source/images.json')),A=id=>art.find(a=>a.id===id);
 // the colour number of every area, in order: the same packing as the app
 const AL=[...Array(92).keys()].map(i=>String.fromCharCode(i+35)).filter(c=>!'<\\`'.includes(c)).slice(0,88).join('');const cols=a=>{const s=a.regs;let k=0;const nx=()=>{let m=1,t=0;for(;;){const d=AL.indexOf(s[k++]);t+=d*m;if(d<60)break;m*=28}return t%2?-(t+1)/2:t/2},R=[];while(k<s.length){const c=nx(),x=nx();nx();nx();const n=nx();for(let q=0;q<n;q++){const m=nx();for(let i=0;i<2*m;i++)nx()}R.push([c,x/2])}return R};
 const fill=(id,part)=>{const a=A(id);return cols(a).map(([c,x],i)=>[i,vivid(a.pal[c],1.35),x]).filter(e=>part==null||e[2]>a.w*part).map(e=>e.slice(0,2))};
 const t=Date.now(),save={lion:{f:fill('lion',.42),done:false},parrot:{f:fill('parrot'),done:true,at:t,fr:6},tulips:{f:fill('tulips'),done:true,at:t-864e5,fr:0},peacock:{f:fill('peacock'),done:true,at:t-2*864e5,fr:1},lighthouse:{f:fill('lighthouse'),done:true,at:t-3*864e5,fr:2},cat:{f:fill('cat'),done:true,at:t-4*864e5,fr:5},owl:{f:fill('owl'),done:true,at:t-5*864e5,fr:3},venice:{f:fill('venice',.5),done:false}};
 const L=process.argv.slice(2).length?process.argv.slice(2):['en','el','de','fr','es','it','pt','nl'],b=await D.launch(),jobs=[];for(const l of L)for(const s of Object.keys(SIZES))jobs.push([l,s]);
 const one=async([l,s])=>{const[w,h,d]=SIZES[s],dir=path.join(OUT,l);fs.mkdirSync(dir,{recursive:true});const c=await b.newContext({viewport:{width:w,height:h},deviceScaleFactor:d,hasTouch:true,isMobile:true,colorScheme:'light',reducedMotion:'reduce'});
  await c.addInitScript(o=>{if(!localStorage['bobcolor.v2'])localStorage['bobcolor.v2']=JSON.stringify(o)},{save,set:{lang:l,lock:false},album:[],gifts:['cake','butterfly'],t});
  await c.addInitScript(()=>{window.BobStore={listen:()=>{},warm:()=>{},ad:async()=>false,asks:()=>false}});
  const p=await c.newPage();await p.goto('file://'+path.join(web,'store.html'));await p.waitForTimeout(500);await p.evaluate(()=>document.documentElement.style.setProperty('--safe-area-inset-top','26px'));
  const shot=n=>p.screenshot({path:path.join(dir,`${s}-${n}.jpg`),type:'jpeg',quality:88}),go=async id=>{await p.$eval(`[data-id=${id}]`,b=>b.click());await p.waitForTimeout(250)};
  await go('lion');await shot(1);await p.click('#back');await p.waitForTimeout(500);await shot(2);await go('parrot');await shot(3);await p.click('#back');
  await p.click('#toalb');await p.waitForTimeout(400);await shot(4);await p.click('#aback');await go('fox');await p.click('#lock');await p.waitForTimeout(4300);await shot(5);await p.click('#ideas');await p.waitForTimeout(300);await shot(6);await c.close()};
 await Promise.all([...Array(4)].map(async()=>{while(jobs.length)await one(jobs.shift())}));await b.close()})()
