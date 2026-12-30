// Makes the app icon, the start screens and the store graphics from the butterfly picture. PW=<path to playwright> node tools/make-art.js
const D=require('./draw.js'),fs=require('fs'),path=require('path'),app=path.join(__dirname,'..'),web=path.join(app,'../web'),RES=path.join(app,'android/app/src/main/res'),AS=path.join(app,'ios/App/App/Assets.xcassets'),OUT=path.join(app,'../docs/store-assets');
(async()=>{const b=await D.launch(),p=await D.page(b,web);fs.mkdirSync(OUT,{recursive:true});
const names=JSON.parse(process.env.NAMES);
const save=async(f,o)=>{const u=await p.evaluate(async o=>{const c=document.createElement('canvas');c.width=o.w;c.height=o.h;const g=c.getContext('2d',{alpha:!!o.round});const a=ART.find(x=>x.id==='butterfly');
  const S=(x,y,n,k,full)=>{const m=1024,t=document.createElement('canvas');t.width=t.height=Math.max(n,Math.min(m,n*4));const q=t.getContext('2d');const cut=k<1?10*k*t.width/a.w:0;draw(q,'butterfly',{w:t.width,h:t.width,cx:a.w/2,cy:a.h*.47,s:k*t.width/a.w,split:.5,lean:0,line:t.width*o.line,vivid:1.4});if(cut){ /* smaller than its square: the paper and the night go on to the edges, without the frame of the picture */
      const W=t.width,u=k*W/a.w,X0=W/2-a.w/2*u+cut,X1=W/2+a.w/2*u-cut,Y0=W/2-a.h*.47*u+cut,Y1=Y0+a.h*u-2*cut,row=(y)=>q.getImageData(Math.floor(X1)-1,Math.min(W-1,Math.max(0,Math.round(y))),1,1).data;
      const c=[...row(W*.32)].slice(0,3).join();const paper=(x,y,w,h)=>{q.fillStyle='#fff';q.fillRect(x,y,Math.max(0,Math.min(w,W/2-x)),h);q.fillStyle=`rgb(${c})`;const s=Math.max(x,W/2);q.fillRect(s,y,Math.max(0,x+w-s),h)};
      paper(0,0,W,Y0);paper(0,Y1,W,W-Y1);paper(0,0,X0,W);paper(X1,0,W-X1,W)}
    g.imageSmoothingQuality='high';g.drawImage(t,x,y,n,n)};
  if(o.round){g.beginPath();g.arc(o.w/2,o.h/2,o.w/2,0,7);g.clip()}
  if(o.bg){g.fillStyle=o.bg;g.fillRect(0,0,o.w,o.h);const n=o.n,x=(o.w-n)/2,y=(o.h-n)/2;g.beginPath();g.roundRect(x,y,n,n,n*.22);g.save();g.clip();S(x,y,n,1.02);g.restore()}
  else if(o.title){g.fillStyle='#2563a8';g.fillRect(0,0,o.w,o.h);const n=o.h;S(0,0,n,1.02);await document.fonts.load('900 60px Nunito',o.title);g.fillStyle='#fff';g.textBaseline='middle';g.textAlign='center';
    const words=o.title.split(' '),W=o.w-n-70;let z=100,L;for(;;z-=2){g.font=`900 ${z}px Nunito`;L=[];let l='';for(const w of words){const t=l?l+' '+w:w;if(g.measureText(t).width>W&&l){L.push(l);l=w}else l=t}L.push(l);if(L.length<=3&&L.every(t=>g.measureText(t).width<=W))break}
    L.forEach((t,i)=>g.fillText(t,n+(o.w-n)/2,o.h/2+(i-(L.length-1)/2)*z*1.12))}
  else S(0,0,o.w,o.k);
  return c.toDataURL('image/png')},{line:.0135,k:1.02,...o});fs.writeFileSync(f,Buffer.from(u.split(',')[1],'base64'))};
await save(path.join(AS,'AppIcon.appiconset/AppIcon-512@2x.png'),{w:1024,h:1024});
for(const n of['','-1','-2'])await save(path.join(AS,`Splash.imageset/splash-2732x2732${n}.png`),{w:2732,h:2732,bg:'#2563a8',n:720});
for(const[d,x]of Object.entries({mdpi:48,hdpi:72,xhdpi:96,xxhdpi:144,xxxhdpi:192})){const m=path.join(RES,'mipmap-'+d);await save(m+'/ic_launcher.png',{w:x,h:x});await save(m+'/ic_launcher_round.png',{w:x,h:x,round:1,k:.86});await save(m+'/ic_launcher_foreground.png',{w:x*2.25,h:x*2.25,k:.6,line:.009})}
await save(OUT+'/icon-512.png',{w:512,h:512});await save(OUT+'/icon-1024.png',{w:1024,h:1024});
for(const[l,t]of Object.entries(names))await save(`${OUT}/feature-${l}.png`,{w:1024,h:500,title:t});
await b.close()})()
