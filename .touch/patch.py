import sys
p=sys.argv[1];h=open(p,encoding='utf8').read()
add='''
{const D=document.createElement('div');D.style='position:fixed;left:0;top:0;width:100%;font:6px monospace;pointer-events:none;z-index:99;color:#888';document.body.append(D);
const log=[];let errs=[];addEventListener('error',e=>errs.push(e.message));let frames=0;const fr=()=>{frames++;requestAnimationFrame(fr)};fr();
for(const t of['pointerdown','pointerup','pointercancel','lostpointercapture'])addEventListener(t,e=>{log.push(({pointerdown:'D',pointerup:'U',pointercancel:'C',lostpointercapture:'L'})[t]+e.pointerId+(e.isPrimary?'p':'')+(e.target===cv?'':'*'));if(log.length>14)log.shift()},true);
let h0=0;const hash=()=>{let h=7;for(const[k,c]of filled)h=(h*31+k*131+parseInt(c.slice(1),16))|0;return h};
window.__go=()=>{set.lock=false;save.cat={f:[],done:false};open('cat')};
setTimeout(__go,2500);
setInterval(()=>{const px=g.getImageData(0,0,cv.width,cv.height).data;let q=0;for(let i=0;i<px.length;i+=397)q=(q*31+px[i])|0;
D.textContent='DBG '+JSON.stringify({n:filled.size,h:hash(),pix:q,pts:pts.size,raf:!!raf,play:playing,end:ending,rub,s:+(view.s/(cur?fitView().s:1)).toFixed(2),cv:cv.width+'x'+cv.height,frames:frames%1000,dlg:!!document.querySelector('dialog[open]'),e:errs.slice(-2),log:log.join(' ')})},250)}
'''
i=h.rindex('}\n</script>');h=h[:i]+add+h[i:];open(p,'w',encoding='utf8').write(h)
