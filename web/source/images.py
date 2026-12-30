"""Art + vector export. python3 images.py [ids] -> images.json (4 processes)."""
import re,json,sys,math,random,time
from pack import pack,unpack
from multiprocessing import Pool
src=open('lines.py').read().split('\ndef finish(')[0]; exec(src)
from skimage.measure import find_contours,approximate_polygon
BaseA=A
class A(BaseA):
    def same(s): s._k=True; return s
    def poly(s,p,c):
        if getattr(s,'_k',False): s._k=False; s.d.polygon([(x*S,y*S) for x,y in p],fill=len(s.col)-1)
        else: super().poly(p,c)
    def cloud(s,x,y,k,c='#FFFFFF',sh='#DCEBF5'):
        parts=[(-80,8,52,30),(-30,-22,52,48),(35,-12,50,42),(85,10,48,28),(0,14,110,30)]
        for i,(u,v,a_,b) in enumerate(parts):
            if i: s.same()
            s.el(x+u*k,y+v*k,a_*k,b*k,c)
        s.curve([(x-112*k,y+22*k),(x-50*k,y+12*k),(x+10*k,y+20*k),(x+60*k,y+10*k),(x+112*k,y+22*k),(x+60*k,y+42*k),(x-60*k,y+42*k)],sh)
    def rr(s,x,y,w,h,r,c):
        p=[]
        for cx,cy,t in((x+w-r,y+r,-90),(x+w-r,y+h-r,0),(x+r,y+h-r,90),(x+r,y+r,180)):
            for i in range(9): u=math.radians(t+i*90/8); p.append((cx+r*math.cos(u),cy+r*math.sin(u)))
        s.poly(p,c)
def export(a,meta,minr):
    L=np.array(a.im); comps=np.zeros(L.shape,np.int32); info={}; n=0
    for l,sl in enumerate(N.find_objects(L+1),-0):
        if sl is None: continue
        sl=tuple(slice(max(0,q.start-1),q.stop+1) for q in sl); lab=l
        m,k=N.label(L[sl]==lab); v=comps[sl]; v[m>0]=m[m>0]+n
        for j in range(1,k+1): info[n+j]=a.col[lab]
        n+=k
    def rad(i,sl): return N.distance_transform_edt(np.pad(comps[sl]==i,1))
    for _ in range(5):
        bad=[i for i,sl in enumerate(N.find_objects(comps),1) if sl is not None and rad(i,sl).max()<minr*S]
        if not bad: break
        mask=np.isin(comps,bad); idx=N.distance_transform_edt(mask,return_distances=False,return_indices=True); comps=comps[tuple(idx)]
    area=np.bincount(comps.ravel(),minlength=n+1); tot={}
    for i in range(1,n+1):
        if area[i]: tot[info[i]]=tot.get(info[i],0)+int(area[i])
    pal=sorted(tot,key=lambda c:-tot[c]); regs=[]
    for i,sl in enumerate(N.find_objects(comps),1):
        if sl is None: continue
        m=np.pad(comps[sl]==i,1); D=N.distance_transform_edt(m); y,x=np.unravel_index(D.argmax(),D.shape); oy,ox=sl[0].start-1,sl[1].start-1
        path=[]
        for c in find_contours(m.astype(float),.5):
            q=approximate_polygon(c,1.05)
            if len(q)<4: continue
            path.append([round(float(v),1) for py,px in q[:-1] for v in((px+ox+.5)/S,(py+oy+.5)/S)])
        regs.append([pal.index(info[i]),round((x+ox)/S,1),round((y+oy)/S,1),round(float(D.max())/S,1),path])
    regs.sort(key=lambda r:(r[0],r[2],r[1]))
    return dict(meta,w=W,h=H,pal=pal,n=len(regs),regs=pack(regs))
body=open('lines.py').read()
isl=body[body.index('def island():'):body.index('def flower():')]
flo=body[body.index('def flower():'):body.index('\nisland(); flower()')]
isl=re.sub(r"        a\.curve\(\[\(x-130.*?\n        a\.curve\(\[\(x-120.*?\n","        a.cloud(x,y,k*1.05)\n",isl,flags=re.S)
for o,nw in(('#2874AB','#2F86C1'),('#F7C95C','#FFE08A'),("'#A4583A'","'#7A4A2E'")): isl=isl.replace(o,nw)
isl=isl.replace("finish(a,'island')","return a"); flo=flo.replace("finish(a,'flower')","return a")
exec(isl); exec(flo)
def cat():
    a=A(); O,D,K='#F39A45','#D9722B','#3A2A2A'; C='#FFF4E4'
    a.rect(0,0,W,H,'#BFE0DC'); a.rect(0,900,W,350,'#E8B48F'); a.rect(0,880,W,34,'#FFFFFF')
    # window
    a.rect(560,70,380,480,'#FFFFFF'); a.rect(590,100,150,195,'#8CCDF0'); a.rect(760,100,150,195,'#8CCDF0'); a.rect(590,315,150,205,'#8CCDF0'); a.rect(760,315,150,205,'#8CCDF0'); a.el(845,185,46,46,'#FFD25E'); a.rect(535,545,430,36,'#D9A06B')
    # plant
    for t,L in((-160,190),(-130,240),(-100,270),(-72,250),(-42,200)): a.leaf(165,720,L,44,t,'#6FBF68','#3E8E50')
    a.poly([(75,705),(255,705),(228,905),(102,905)],'#2F6DA8'); a.rect(62,690,206,48,'#5B9BD5')
    # rug
    a.el(500,1120,440,105,'#C8476B'); a.el(500,1112,360,76,'#F2A0B5')
    # tail
    a.curve([(690,1060),(800,1040),(850,930),(800,820),(850,770),(915,850),(925,970),(860,1100),(720,1130)],O)
    a.curve([(800,820),(850,770),(915,850),(912,890),(818,868)],C)
    # body
    a.curve([(500,600),(640,680),(735,880),(730,1060),(660,1130),(500,1145),(340,1130),(270,1060),(265,880),(360,680)],O)
    a.curve([(500,690),(590,760),(620,910),(590,1050),(500,1090),(410,1050),(380,910),(410,760)],C)
    for s in(1,-1):
        X=lambda x:500+s*x
        for y in(850,930): a.poly([(X(250),y-34),(X(250),y+16),(X(150),y+12)],D)
        a.el(X(95),1100,78,46,C); a.el(X(95),1100,78,46,C)
        a.curve([(X(75),300),(X(130),170),(X(205),95),(X(238),200),(X(240),330)],O); a.curve([(X(125),280),(X(160),195),(X(195),150),(X(212),220),(X(208),300)],'#F7A8A8')
    a.el(500,430,272,220,O)
    a.curve([(478,225),(500,205),(522,225),(516,300),(500,330),(484,300)],D)
    for s in(1,-1):
        X=lambda x:500+s*x
        a.curve([(X(62),232),(X(88),232),(X(96),262),(X(82),308),(X(60),270)],D)
        for y in(430,500): a.poly([(X(280),y-26),(X(280),y+18),(X(185),y+12)],D)
        a.el(X(112),405,56,64,'#8FD17A'); a.el(X(112),408,32,50,K); a.el(X(112)+10,384,14,14,'#FFFFFF')
    a.el(445,530,80,62,C); a.same().el(555,530,80,62,C); a.same().el(500,560,70,54,C)
    a.curve([(462,476),(500,468),(538,476),(520,506),(500,518),(480,506)],'#E8798A')
    a.curve([(470,552),(500,560),(530,552),(522,584),(500,596),(478,584)],'#C8476B')
    a.curve([(330,628),(420,668),(500,680),(580,668),(670,628),(678,668),(590,712),(500,724),(410,712),(322,668)],'#2F6DA8')
    a.el(500,735,38,38,'#FFD25E')
    return a
def city():
    a=A()
    for y,c in((0,'#4A4E96'),(190,'#8A62A8'),(350,'#E07B94'),(500,'#FFB27A')): a.rect(0,y,W,H,c)
    a.el(500,560,190,190,'#FFE3A0'); a.el(500,560,130,130,'#FFCB52')
    for x,y,k in((190,140,1),(800,250,.95)): a.cloud(x,y,k,'#F5C6D6','#C99BC4')
    for x,w,t in((0,130,470),(130,95,560),(340,90,600),(560,110,590),(770,110,520),(880,120,440)): a.rect(x,t,w,400,'#7E5A9B')
    Y='#FFE3A0'
    def b(x,w,t,c,s,cols,rows,ww=34,hh=48,top=60):
        a.rect(x,t,w,880-t,c); a.rect(x+w*.78,t,w*.22,880-t,s)
        g=(w*.78-cols*ww)/(cols+1); gy=(880-t-top-rows*hh)/(rows+.6)
        for i in range(cols):
            for j in range(rows): a.rect(x+g+i*(ww+g),t+top+j*(hh+gy),ww,hh,Y)
    b(30,190,520,'#3E6FB0','#2B4C86',2,3); a.poly([(30,522),(125,430),(220,522)],'#E4572E')
    b(250,150,330,'#2F9C95','#1F6F74',1,4,46,56); a.rect(268,296,114,36,'#1F6F74'); a.rect(314,190,22,108,'#F5C6D6')
    b(425,170,610,'#E07B94','#B8476F',2,2,36,52); a.rect(413,582,194,32,'#FFFFFF')
    # clock tower
    b(625,130,360,'#F3D9B8','#C99B6D',1,2,40,70,230); a.poly([(608,362),(690,215),(772,362)],'#2B4C86'); a.el(690,450,50,50,'#FFFFFF'); a.rect(684,412,14,42,'#2B4C86'); a.rect(684,442,38,14,'#2B4C86')
    b(785,190,480,'#E4572E','#A93A22',2,3); a.rect(773,452,214,32,'#F3D9B8')
    for x in(60,250,430,610,800,960): a.el(x,868,74,62,'#3E8E50'); a.el(x-18,852,32,28,'#6FBF68')
    a.rect(0,890,W,40,'#F3D9B8')
    for i,c in enumerate(('#2F6DA8','#3D86C4','#2F6DA8','#3D86C4')): a.wave(930+i*82,0 if i==0 else 10,250,i*.4,c)
    # boat
    a.poly([(300,1060),(720,1060),(660,1140),(350,1140)],'#C8476B'); a.rect(290,1038,440,30,'#FFFFFF'); a.rr(380,955,260,84,16,'#FFFFFF')
    for i in range(3): a.rect(405+i*76,975,52,40,'#8CCDF0')
    a.rect(560,890,44,66,'#E4572E')
    a.curve([(420,1175),(520,1165),(620,1175),(600,1195),(440,1195)],Y)
    return a
JOBS=dict(cat=(cat,dict(id='cat',theme='animals',en='Cat by the window',el='Γάτα στο παράθυρο',level=1),11),
 city=(city,dict(id='city',theme='cities',en='City at sunset',el='Πόλη στο ηλιοβασίλεμα',level=1),10),
 island=(island,dict(id='island',theme='landscapes',en='Island morning',el='Πρωινό στο νησί',level=2),7.5),
 flower=(flower,dict(id='flower',theme='flowers',en='Dahlia and butterflies',el='Ντάλια και πεταλούδες',level=3),7.5))
exec(open('more.py').read()); exec(open('gifts.py').read()); exec(open('easy.py').read()); exec(open('medium.py').read()); exec(open('hard.py').read())
exec(open('kit.py').read()); exec(open('kit2.py').read())
for _file in sorted(__import__('glob').glob('pack[0-9]*.py')): exec(open(_file).read())
MINW=[0]
def run(k):
    f,m,r=JOBS[k]; MINW[0]=2*r+2; return export(f(),m,r)
if __name__=='__main__':
    # python3 images.py            draws everything; python3 images.py cat owl redraws only those and keeps the rest as they are
    t=time.time(); ask=sys.argv[1:]; old={} if not ask else {o['id']:o for o in json.load(open('images.json'))}
    with Pool(4) as p: new={o['id']:o for o in p.imap_unordered(run,ask or list(JOBS))}
    old.update(new); out=[old[k] for k in JOBS if k in old]
    json.dump(out,open('images.json','w'),ensure_ascii=False,separators=(',',':'))
    for o in new.values(): print(o['id'],o['n'],'areas',len(o['pal']),'colours min r',min(r[3] for r in unpack(o['regs'])))
    print(round(time.time()-t),'s',len(open('images.json').read())//1024,'KB')
