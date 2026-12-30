// Draws a picture of the app on a canvas: used for the icon and the store graphics. exports.page(browser) -> page with window.pic(id, {w,h,cx,cy,s,split,bold})
const fs=require('fs'),path=require('path');
exports.launch=()=>require(process.env.PW||'playwright').chromium.launch({executablePath:process.env.CHROME||'/usr/bin/google-chrome'});
exports.page=async(b,web)=>{const a=fs.readFileSync(path.join(web,'source/app.html'),'utf8'),i=a.indexOf('const AL='),j=a.indexOf('const BY={}');
 const p=await b.newPage();await p.setContent(`<style>${fs.readFileSync(path.join(web,'source/fonts.css'),'utf8')}</style><body style="margin:0">`);
 const art=JSON.parse(fs.readFileSync(path.join(web,'source/images.json'),'utf8')).map(({id,w,h,pal,regs})=>({id,w,h,pal,regs}));
 await p.addScriptTag({content:a.slice(i,j)+`const ART=${JSON.stringify(art)};
 // colours made fresher for small sizes
 const vivid=(h,k)=>{const n=parseInt(h.slice(1),16),c=[n>>16,n>>8&255,n&255],m=(c[0]+c[1]+c[2])/3;return'rgb('+c.map(v=>Math.max(0,Math.min(255,Math.round(m+(v-m)*k)))).join()+')'};
 // draws onto a 2d context: the picture's point (cx,cy) in the middle of the box x,y,w,h at scale s; left of the slanted line at split (0-1) it stays uncoloured
 function draw(g,id,o){const a=ART.find(x=>x.id===id),R=a.R||=unpack(a.regs);g.save();g.beginPath();g.rect(o.x||0,o.y||0,o.w,o.h);g.clip();g.fillStyle='#fff';g.fillRect(o.x||0,o.y||0,o.w,o.h);const T=()=>{g.translate((o.x||0)+o.w/2-o.cx*o.s,(o.y||0)+o.h/2-o.cy*o.s);g.scale(o.s,o.s)};
  const cols=c=>{for(const r of R){g.fillStyle=g.strokeStyle=c(r);g.lineWidth=1.4;g.fill(r.p,'evenodd');g.stroke(r.p)}};
  g.save();T();if(o.split==null)cols(r=>vivid(a.pal[r.c],o.vivid||1));g.restore();
  if(o.split!=null){g.save();g.beginPath();const X=(o.x||0)+o.w*o.split,Y=o.y||0,d=o.h*(o.lean??.12);g.moveTo(X+d,Y);g.lineTo(o.w+(o.x||0),Y);g.lineTo(o.w+(o.x||0),Y+o.h);g.lineTo(X-d,Y+o.h);g.closePath();g.clip();T();cols(r=>vivid(a.pal[r.c],o.vivid||1));g.restore()}
  g.save();T();g.lineJoin='round';g.strokeStyle=o.ink||'#26304a';g.lineWidth=(o.line||5)/o.s;for(const r of R)g.stroke(r.p);g.restore();g.restore();return[a.w,a.h]}`});
 return p};
