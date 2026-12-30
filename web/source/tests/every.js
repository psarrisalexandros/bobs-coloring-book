// node every.js <part> <parts> : opens every picture of that part and colours all its boxes by number
(async()=>{const [k,n]=process.argv.slice(2).map(Number),p=await require('./lib').start(),t0=Date.now();const ids=p.art.map(a=>a.id).filter((_,i)=>i%n===k&&p.art[i].theme!=='gift'),bad=[];let done=0;
for(const id of ids){if(Date.now()-t0>+(process.env.MS||50000))break;
 await p.evaluate(id=>document.querySelector(`[data-id=${id}]`).click(),id);if(!done){await p.waitForTimeout(300);await p.tap('#lock')}await p.waitForTimeout(40);
 const a=p.art.find(x=>x.id===id),q=await p.$eval('#cv',c=>{const r=c.getBoundingClientRect();return{x:r.x,y:r.y,w:r.width,h:r.height}}),s=Math.min((q.w-24)/a.w,(q.h-24)/a.h);
 const pts=a.regs.map(r=>[q.x+(q.w-a.w*s)/2+r[1]*s,q.y+(q.h-a.h*s)/2+r[2]*s]);
 await p.evaluate(pts=>{const cv=document.getElementById('cv');for(const[x,y]of pts)for(const t of['pointerdown','pointerup'])cv.dispatchEvent(new PointerEvent(t,{pointerId:1,clientX:x,clientY:y,bubbles:true}))},pts);
 await p.waitForTimeout(60);await p.evaluate(()=>{document.querySelectorAll('dialog[open]').forEach(d=>d.close());document.getElementById('back').click()});await p.waitForTimeout(20);
 const v=((await p.saved())||{save:{}}).save[id];if(!v||!v.f||v.f.length!==a.regs.length||!v.f.every(([i,c])=>c===a.pal[a.regs[i][0]].toLowerCase()))bad.push(id+':'+(v&&v.f?v.f.length:0)+'/'+a.regs.length);done++}
p.ok(`part ${k}: ${done} of ${ids.length} pictures finish by numbers `+bad.join(' '),!bad.length&&done===ids.length);await p.end()})()
