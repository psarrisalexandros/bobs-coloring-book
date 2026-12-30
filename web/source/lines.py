import math,random,numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy import ndimage as N
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
W,H,S=1000,1250,2
class A:
    def __init__(s): s.im=Image.new('I',(W*S,H*S),0); s.d=ImageDraw.Draw(s.im); s.col=[None]
    def poly(s,p,c): s.col.append(c); s.d.polygon([(x*S,y*S) for x,y in p],fill=len(s.col)-1)
    def el(s,x,y,rx,ry,c,a=0,t0=0,t1=360):
        r=math.radians(a); p=[]
        for i in range(97):
            t=math.radians(t0+(t1-t0)*i/96); u,v=rx*math.cos(t),ry*math.sin(t)
            p.append((x+u*math.cos(r)-v*math.sin(r),y+u*math.sin(r)+v*math.cos(r)))
        s.poly(p,c)
    def rect(s,x,y,w,h,c): s.poly([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],c)
    def curve(s,p,c): s.poly(smooth(p),c)
    def wave(s,y,amp,per,ph,c,bot=H): s.poly([(x,y+amp*math.sin((x/per+ph)*2*math.pi)) for x in range(0,W+1,5)]+[(W,bot),(0,bot)],c)
    def leaf(s,x,y,L,B,a,c1,c2,tip=.55):
        r=math.radians(a); q=lambda u,v:(x+u*math.cos(r)-v*math.sin(r),y+u*math.sin(r)+v*math.cos(r))
        for sg,c in((1,c1),(-1,c2)):
            s.poly([q(L*t,sg*B*math.sin(math.pi*t**(.7 if tip<.5 else 1.25))) for t in [i/40 for i in range(41)]]+[q(0,0)],c)
def smooth(p):
    o=[];n=len(p)
    for i in range(n):
        a,b,c,d=p[i-1],p[i],p[(i+1)%n],p[(i+2)%n]
        for k in range(14):
            t=k/14; o.append(tuple(.5*(2*b[j]+(c[j]-a[j])*t+(2*a[j]-5*b[j]+4*c[j]-d[j])*t*t+(3*b[j]-a[j]-3*c[j]+d[j])*t**3) for j in(0,1)))
    return o
def finish(a,name,minr=7.5):
    L=np.array(a.im); comps=np.zeros(L.shape,int); info={}; n=0
    for l in np.unique(L):
        m,k=N.label(L==l)
        comps+=np.where(m>0,m+n,0)
        for j in range(1,k+1): info[n+j]=a.col[l]
        n+=k
    pad=np.pad
    for _ in range(4):
        bad=[]
        for i,sl in enumerate(N.find_objects(comps),1):
            if sl is None: continue
            m=pad(comps[sl]==i,1); 
            if N.distance_transform_edt(m).max()<minr*S: bad.append(i)
        if not bad: break
        mask=np.isin(comps,bad); idx=N.distance_transform_edt(mask,return_distances=False,return_indices=True); comps=comps[tuple(idx)]
    pal=[]; ids=np.unique(comps)
    area={i:(comps==i).sum() for i in ids}; tot={}
    for i in ids: tot[info[i]]=tot.get(info[i],0)+area[i]
    pal=sorted(tot,key=lambda c:-tot[c])
    e=np.zeros(comps.shape,bool); e[1:]|=comps[1:]!=comps[:-1]; e[:,1:]|=comps[:,1:]!=comps[:,:-1]; e=N.binary_dilation(e,iterations=1)
    lut=np.zeros((comps.max()+1,3),np.uint8)
    for i in ids: lut[i]=tuple(int(info[i][k:k+2],16) for k in(1,3,5))
    full=lut[comps]; line=full.copy(); line[e]=(line[e]*.55).astype(np.uint8)
    blank=np.full(full.shape,255,np.uint8); blank[e]=(70,70,80)
    bi=Image.fromarray(blank); d=ImageDraw.Draw(bi); rs=[]
    for i,sl in enumerate(N.find_objects(comps),1):
        if sl is None: continue
        D=N.distance_transform_edt(pad(comps[sl]==i,1)); y,x=np.unravel_index(D.argmax(),D.shape); r=D.max(); rs.append(r/S)
        t=str(pal.index(info[i])+1); f=ImageFont.truetype(F,int(min(r*(1.15 if len(t)==1 else .95),22*S)))
        d.text((x-1+sl[1].start,y-1+sl[0].start),t,fill='#33333d',font=f,anchor='mm')
    A1=bi.resize((W,H),Image.LANCZOS); A2=Image.fromarray(line).resize((W,H),Image.LANCZOS)
    im=Image.new('RGB',(2*W+90,H+170),'#FAF7F2'); im.paste(A1,(30,30)); im.paste(A2,(60+W,30)); d=ImageDraw.Draw(im); f=ImageFont.truetype(F,30); st=min(110,(2*W+30)/len(pal))
    for i,c in enumerate(pal):
        x=30+i*st; d.ellipse((x,H+65,x+76,H+141),fill=c,outline='#777',width=2); l=sum(int(c[k:k+2],16)*w for k,w in((1,.3),(3,.59),(5,.11)))
        d.text((x+38,H+103),str(i+1),font=f,fill='black' if l>130 else 'white',anchor='mm')
    im.save(f'/mnt/project-files/pixel-coloring/samples-lines/{name}.png'); print(name,'regions',len(ids),'colors',len(pal),'min r',round(min(rs),1))
def island():
    a=A(); R=random.Random(4)
    for y,c in((0,'#5BB4E5'),(130,'#8CCDF0'),(260,'#BFE3F2'),(360,'#FFE3B8'),(430,'#FFC98F')): a.rect(0,0,W,H,c) if y==0 else a.wave(y,14,700,y/300,c)
    a.el(690,400,120,120,'#FFE08A'); a.el(690,400,82,82,'#FFB52E')
    for x,y,k in((200,150,1),(560,90,.8),(880,215,.7)):
        a.curve([(x-130*k,y+30*k),(x-90*k,y-15*k),(x-40*k,y-20*k),(x,y-65*k),(x+55*k,y-25*k),(x+100*k,y-20*k),(x+140*k,y+30*k)],'#FFFFFF')
        a.curve([(x-120*k,y+34*k),(x-50*k,y+8*k),(x+20*k,y+14*k),(x+80*k,y+4*k),(x+135*k,y+32*k),(x,y+44*k)],'#DCEBF5')
    a.poly([(380,520),(450,450),(520,475),(590,415),(680,470),(760,440),(860,520)],'#8E9CCB'); a.poly([(590,415),(680,470),(700,520),(560,520)],'#6F7FB5'); a.poly([(450,450),(520,475),(500,520),(430,520)],'#6F7FB5')
    sea=['#2F86C1','#3D9AD1','#2F86C1','#56B1DE','#3D9AD1','#2874AB','#3D9AD1','#2F86C1']
    for i,c in enumerate(sea): a.wave(515+i*62,0 if i==0 else 9,260-i*9,i*.37,c)
    # sailboat
    x,y=720,690
    a.poly([(x-95,y),(x+105,y),(x+70,y+42),(x-65,y+42)],'#A4583A'); a.poly([(x-95,y),(x+105,y),(x+94,y+15),(x-85,y+15)],'#FFFFFF')
    a.poly([(x+8,y-190),(x+8,y-10),(x+100,y-10)],'#FFFFFF'); a.poly([(x+8,y-85),(x+8,y-10),(x+100,y-10),(x+61,y-85)],'#E4572E'); a.poly([(x-8,y-165),(x-8,y-10),(x-80,y-10)],'#FFE08A')
    a.rect(x-8,y-200,16,200,'#7A4A2E')
    # cliffs
    a.curve([(-60,560),(120,590),(330,640),(470,760),(560,900),(640,1040),(760,1300),(-100,1320)],'#C99B6D')
    a.curve([(-60,800),(200,820),(400,900),(520,1010),(600,1300),(-100,1320)],'#A97B50')
    B='#2563A8';BL='#4F8FD0';Wh='#FFFFFF';Sh='#DCEBF5'
    def house(x,y,w,h,side=.25,dome=False,door=None,wins=()):
        a.rect(x,y,w,h,Wh); a.rect(x+w*(1-side),y,w*side,h,Sh); a.rect(x-6,y-16,w+12,18,Sh if dome else '#F3D9B8')
        if dome:
            cx,r=x+w*.45,w*.38; a.rect(cx-r,y-42,2*r,27,Wh); a.el(cx,y-42,r,r,B,0,180,360); a.poly([(cx-r*.9,y-42)]+[(cx-r*.9*math.cos(t*math.pi/40),y-42-r*.98*math.sin(t*math.pi/40)) for t in range(0,21)]+[(cx-r*.25,y-42)],BL)
            a.rect(cx-9,y-42-r-46,18,50,Wh); a.rect(cx-24,y-42-r-34,48,17,Wh)
        for u,v,ww,hh in wins: a.rect(x+u-7,y+v-7,ww+14,hh+14,BL); a.rect(x+u,y+v,ww,hh,'#F7C95C')
        if door:
            u,dw,dh=door; a.rect(x+u,y+h-dh,dw,dh,B); a.el(x+u+dw/2,y+h-dh,dw/2,dw/2,B,0,180,360); a.rect(x+u+dw/2+0,y+h-dh+10,dw/2-0,dh-10,BL)
    house(20,560,200,190,dome=True,wins=((40,60,34,46),(100,60,34,46)))
    house(250,650,170,170,wins=((28,40,32,42),(84,40,32,42)))
    house(-20,740,230,230,wins=((60,50,40,54),(125,50,36,54)),door=None)
    house(190,810,240,230,dome=True,door=(36,62,110),wins=((122,70,40,54),))
    house(20,960,190,230,door=(30,60,120),wins=((112,62,28,54),))
    for i in range(6): a.rect(215+i*20,1030+i*30,300,32,('#F3D9B8','#FFFFFF')[i%2])
    # bougainvillea
    a.curve([(560,1300),(545,1130),(640,1030),(760,1060),(850,960),(960,985),(1060,900),(1060,1300)],'#3E8E50')
    for i in range(26):
        x,y=R.uniform(585,985),R.uniform(1020,1235)
        if y>1000+ (1000-x)*.12: a.leaf(x,y,72,17,R.uniform(0,360),'#6FBF68','#2C6E49')
    pts=[]
    for _ in range(4000):
        p=(R.uniform(590,975),R.uniform(1000,1225))
        if p[1]>1010+(1000-p[0])*.16 and all(math.dist(p,q)>88 for q in pts): pts.append(p)
    for x,y in pts:
        o=R.uniform(0,120)
        for k in range(5):
            t=o+k*72; a.leaf(x,y,48,20,t,'#E0447C','#F582AE',.4)
        a.el(x,y,12,12,'#FFE08A')
    finish(a,'island')
def flower():
    a=A(); cx,cy=500,520
    a.rect(0,0,W,H,'#CDE9E5')
    for r,c in((900,'#CDE9E5'),(690,'#E4F3EC'),(560,'#CDE9E5'),(455,'#FFF1D6')): a.el(cx,cy,r,r,c)
    a.curve([(485,800),(480,1000),(455,1270),(500,1270),(515,1000),(515,800)],'#4B9B57')
    G='#6FBF68';D='#3E8E50';DD='#2C6E49'
    for x,y,L,B,t in((478,1120,390,95,-160),(492,1060,400,95,-22),(475,1200,330,75,170),(490,1190,360,80,-4)):
        a.leaf(x,y,L,B,t,G,D); 
        r=math.radians(t); q=lambda u,v:(x+u*math.cos(r)-v*math.sin(r),y+u*math.sin(r)+v*math.cos(r))
        for sg in(1,-1):
            hw=lambda s:B*math.sin(math.pi*min(1,max(0,s))**1.25)
            for s0 in(.3,.52,.72):
                p=[q(L*s0,0),q(L*(s0+.05),sg*hw(s0+.05)*.55),q(L*(s0+.16),sg*hw(s0+.16)*.96)]+[q(L*(s0+.16-.09*j/6),sg*hw(s0+.16-.09*j/6)*.97) for j in range(1,7)]+[q(L*(s0-.05),sg*hw(s0-.04)*.45),q(L*(s0-.08),0)]
                a.poly(p,DD if sg<0 else '#A5D68A')
    rings=[(12,410,72,'#B8326B','#D9487F',0),(12,345,68,'#F2749F','#E0578A',15),(10,270,62,'#FFA9C1','#F58BAC',0),(8,195,52,'#FFD3DE','#FFBDCD',22)]
    for n,L,B,c1,c2,o in rings:
        for k in range(n):
            t=o+k*360/n; a.leaf(cx,cy,L,B,t,c1,c2,.6)
            r=math.radians(t); s=L*.5; a.leaf(cx+s*math.cos(r),cy+s*math.sin(r),L*.36,B*.36,t,'#FFE3EA' if L<400 else '#F2749F','#FFE3EA' if L<400 else '#F2749F')
    a.el(cx,cy,92,92,'#C9722B')
    for k in range(14):
        t=2*math.pi*k/14; a.el(cx+76*math.cos(t),cy+76*math.sin(t),17,17,'#FFC94D')
    a.el(cx,cy,50,50,'#8A4B22')
    for k in range(6):
        t=2*math.pi*k/6; a.el(cx+30*math.cos(t),cy+30*math.sin(t),12,12,'#FFC94D')
    def bfly(x,y,k,rot):
        r=math.radians(rot); T=lambda p:[(x+k*(u*math.cos(r)-v*math.sin(r)),y+k*(u*math.sin(r)+v*math.cos(r))) for u,v in p]
        for s in(1,-1):
            a.curve(T([(0,10),(s*60,25),(s*95,70),(s*60,115),(s*20,75)]),'#2F6DA8'); a.curve(T([(s*18,28),(s*55,42),(s*74,70),(s*55,92),(s*28,62)]),'#FFC94D')
            a.curve(T([(0,0),(s*40,-70),(s*110,-105),(s*135,-50),(s*90,15)]),'#2F6DA8')
            a.curve(T([(s*22,-10),(s*50,-58),(s*72,-66),(s*70,-5)]),'#7EC3EA'); a.curve(T([(s*84,-72),(s*112,-80),(s*118,-48),(s*86,-10)]),'#BFE3F2')
        a.curve(T([(0,-42),(11,-10),(9,50),(0,85),(-9,50),(-11,-10)]),'#5A3522')
    bfly(840,140,1,20); bfly(130,930,.8,-25)
    finish(a,'flower')
island(); flower()
