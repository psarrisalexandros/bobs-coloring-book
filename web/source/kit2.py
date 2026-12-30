"""More building blocks: animals walking sideways, halos, props. Loaded after kit.py."""
def walk(a,f,d,l,s=1,x=470,g=1080,bw=250,bh=140,leg=200,lw=72,nk=(260,-200),nw=110,hr=100,hh=.82,mz=(85,30,72,54),mc=None,ear='pt',tail='thin',hump=(),eye='#33241F',hoof='#4A3A34',horn=None,mane=None,marks=None,k=1,belly=True,cloth=None,beard=None):
    "side view, looking right when s=1. nk = head centre from the body centre, mz = muzzle (dx,dy,rx,ry) from the head centre"
    cy=g-(leg+bh*.72)*k; P=lambda *q:[(x+s*u*k,cy+v*k) for u,v in q]; X=lambda u:x+s*u*k; Y=lambda v:cy+v*k; hx,hy=nk; b=leg+bh*.72
    def lg(u,c):
        a.rr(min(X(u-lw/2),X(u+lw/2)),Y(0),lw*k,b*k,18*k,c); hoof and a.rr(min(X(u-lw/2-5),X(u+lw/2+5)),Y(b-40),(lw+10)*k,40*k,12*k,hoof)
    if tail=='thin': stem(a,arc(X(-bw+25),Y(-30),X(-bw-70),Y(130),-s*34*k),24*k,d); a.el(X(-bw-72),Y(142),24*k,38*k,hoof or d)
    elif tail=='short': a.el(X(-bw-8),Y(-30),42*k,36*k,d)
    elif tail=='bushy': a.curve(P((-bw+50,-50),(-bw-60,-110),(-bw-170,-90),(-bw-210,10),(-bw-150,70),(-bw-60,50),(-bw+40,30)),d); a.curve(P((-bw-120,-104),(-bw-170,-90),(-bw-210,10),(-bw-150,70),(-bw-130,20)),l)
    elif tail=='up': stem(a,arc(X(-bw+30),Y(-50),X(-bw-90),Y(-210),s*50*k),30*k,f)
    lg(-bw*.42,d); lg(bw*.42+20,d)
    if horn=='far': a.curve(P((hx-10,hy-hr*.6),(hx-60,hy-hr*1.6),(hx-20,hy-hr*1.75),(hx+34,hy-hr*.7)),'#F3E6CC')
    a.el(X(0),Y(0),bw*k,bh*k,f)
    for u,v,r,q in hump: a.same(); a.el(X(u),Y(v),r*k,q*k,f)
    a.same(); a.poly(P(*[(bw*.42,-bh*.72),(hx-nw*.62,hy),(hx+nw*.46,hy+20),(bw*.95,bh*.25)]),f)
    a.same(); a.el(X(bw*.68),Y(-6),bw*.33*k,bh*.86*k,f)
    if belly: a.curve(P((-bw*.62,bh*.42),(0,bh*.6),(bw*.62,bh*.42),(bw*.4,bh*.86),(0,bh*.99),(-bw*.4,bh*.86)),l)
    if marks=='spots': [a.el(X(u*bw),Y(v*bh),r*k,r*.8*k,d) for u,v,r in((-.6,-.35,34),(-.25,-.6,30),(-.15,-.05,38),(.2,-.4,34),(.5,-.05,32),(-.55,.15,26),(.24,.14,26))]
    if marks=='patch': [a.curve(P(*[(u*bw+r*cos(t)*q,v*bh+r*.8*sin(t)) for t,q in((0,1),(1,.8),(2.1,1.1),(3.2,.85),(4.2,1.05),(5.3,.85))]),d) for u,v,r in((-.5,-.2,80),(.1,-.35,86),(.55,.2,60))]
    if marks=='plates':
        for u in(-.7,-.35,0,.35): stem(a,arc(X(u*bw),Y(-bh*.86*math.sqrt(1-u*u*.8)),X(u*bw-20),Y(bh*.5),s*26*k),20,d)
    lg(-bw*.68,f); lg(bw*.66,f)
    if cloth: a.poly(P((-bw*.42,-bh*.98),(bw*.3,-bh*1.02),(bw*.34,bh*.3),(-bw*.46,bh*.3)),cloth[0]); a.poly(P((-bw*.43,-bh*.35),(bw*.32,-bh*.35),(bw*.33,-bh*.05),(-bw*.44,-bh*.05)),cloth[1]); [a.el(X(-bw*.36+i*bw*.2),Y(-bh*.2),15*k+2,15*k+2,cloth[2]) for i in range(4)]
    if mane: 
        for i in range(6): t=i/5; a.el(X(bw*.42+(hx-nw*.55-bw*.42)*t),Y(-bh*.8+(hy-hr*.3+bh*.8)*t),nw*.42*k,nw*.4*k,mane); a.same() if i<5 else None
    if ear=='pt': a.curve(P((hx-hr*.55,hy-hr*.5),(hx-hr*.75,hy-hr*1.35),(hx-hr*.35,hy-hr*1.5),(hx+hr*.05,hy-hr*.7)),d)
    elif ear=='tall': a.curve(P((hx-hr*.5,hy-hr*.5),(hx-hr*.95,hy-hr*1.7),(hx-hr*.55,hy-hr*2),(hx-hr*.1,hy-hr*1.5),(hx,hy-hr*.7)),d)
    elif ear=='rd': a.el(X(hx-hr*.45),Y(hy-hr*.75),hr*.36*k,hr*.36*k,d); a.el(X(hx-hr*.42),Y(hy-hr*.7),hr*.19*k,hr*.19*k,l)
    a.el(X(hx),Y(hy),hr*k,hr*hh*k,f); u,v,p,q=mz
    if horn=='rhino': a.curve(P((hx+u+p*.35,hy+v-q*.6),(hx+u+p*.95,hy+v-q*2.6),(hx+u+p*1.02,hy+v-q*.2)),'#F3E6CC'); a.curve(P((hx+u-p*.4,hy+v-q*.7),(hx+u-p*.05,hy+v-q*1.75),(hx+u+p*.25,hy+v-q*.7)),'#F3E6CC')
    a.el(X(hx+u),Y(hy+v),p*k,q*k,mc or l); a.el(X(hx+u+p*.5),Y(hy+v-q*.3),14*k,12*k,'#33241F')
    a.curve(P((hx+u-p*.25,hy+v+q*.2),(hx+u+p*.2,hy+v+q*.38),(hx+u+p*.68,hy+v+q*.12),(hx+u+p*.42,hy+v+q*.72),(hx+u+p*.02,hy+v+q*.74)),'#C8476B')
    if beard: a.curve(P((hx+u-p*.55,hy+v+q*.75),(hx+u+p*.25,hy+v+q*.8),(hx+u-p*.1,hy+v+q*2.4),(hx+u-p*.4,hy+v+q*2)),beard)
    e=max(hr*.17*k+3,MINW[0]/2+1); a.el(X(hx+hr*.12),Y(hy-hr*.28),e,e*1.15,eye); hr*.06*k+4>MINW[0]/2 and a.el(X(hx+hr*.16),Y(hy-hr*.35),hr*.06*k+3,hr*.06*k+3,'#FFFFFF')
    if ear=='flop': a.curve(P((hx-hr*.7,hy-hr*.75),(hx-hr*.25,hy-hr*.8),(hx-hr*.2,hy+hr*.2),(hx-hr*.5,hy+hr*.95),(hx-hr*.95,hy+hr*.6),(hx-hr*.9,hy-hr*.2)),d)
    if horn in('far','goat'): a.curve(P((hx-hr*.35,hy-hr*.6),(hx-hr*1.1,hy-hr*1.7),(hx-hr*.75,hy-hr*1.85),(hx+hr*.1,hy-hr*.75)),'#E3CFA6')
    if horn=='bull': a.curve(P((hx-hr*.3,hy-hr*.6),(hx-hr*.1,hy-hr*1.6),(hx+hr*.3,hy-hr*1.75),(hx+hr*.2,hy-hr*1.3),(hx+hr*.2,hy-hr*.65)),'#F3E6CC')
    if mane: a.curve(P((hx-hr*.5,hy-hr*.8),(hx,hy-hr*1.05),(hx+hr*.45,hy-hr*.6),(hx+hr*.05,hy-hr*.62)),mane)
def halo(a,cs,R=470,x=500,y=430,n=16,kind=0):
    "mandala behind a head"
    A_,B,C,D=cs
    if kind==0: rosette(a,x,y,[('l',n,R,R*.17,A_,B),('d',R*.72,C),('o',n*2,R*.64,R*.05,(D,A_))])
    elif kind==1: rosette(a,x,y,[('a',n,R*.86,R*.14,(A_,B)),('d',R*.84,C),('t',n,R*.6,R*.82,(D,A_)),('d',R*.6,B)])
    elif kind==2: rosette(a,x,y,[('d',R,A_),('w',n*2,R*.76,R*.96,(B,C)),('p',n,R*.75,R*.13,(D,C)),('d',R*.4,B)])
def acorn(a,x,y,k): a.el(x,y+26*k,38*k,48*k,'#C98A4B'); a.curve([(x-50*k,y+4*k),(x-34*k,y-34*k),(x,y-44*k),(x+34*k,y-34*k),(x+50*k,y+4*k),(x,y+14*k)],'#7A4A2E')
def lilypad(a,x,y,r,c='#5FAE5C',d='#8CCB74'): a.el(x,y,r,r*.32,c); a.el(x,y-r*.03,r*.7,r*.2,d)
def lotus(a,x,y,R,c=('#F2A0C0','#FBD0E0')):
    for t in(-165,-15,-140,-40,-115,-65,-90): a.leaf(x,y,R*(1 if abs(t+90)<60 else .92),R*.2,t,c[0],c[1],.6)
def mush(a,x,y,q,c='#D8433B'): a.curve([(x-24*q,y),(x+24*q,y),(x+34*q,y+90*q),(x-34*q,y+90*q)],'#FFF1DC'); a.curve([(x-95*q,y+10*q),(x-70*q,y-60*q),(x,y-95*q),(x+70*q,y-60*q),(x+95*q,y+10*q),(x,y+24*q)],c); [a.el(x+u*q,y+v*q,r*q+2,r*q+2,'#FFFFFF') for u,v,r in((-42,-20,17),(8,-50,19),(50,-14,17))]
def balloon(a,x,y,k,c,d,b=None):
    b=b or (x,y+300*k); stem(a,arc(x,y+118*k,b[0],b[1],14),15.5,'#8A94A4'); a.el(x,y,92*k,112*k,c); a.el(x-32*k,y-40*k,22*k,34*k,d,20); a.poly([(x,y+104*k),(x-20*k,y+136*k),(x+20*k,y+136*k)],c)
def umbrella(a,x,y,k,cs):
    a.rect(x-9,y-10*k,18,300*k,'#7A4A2E'); n=6; T=lambda i:(x+(-1+2*i/n)*230*k,y+(-6 if 0<i<n else 14)*k)
    for i in range(n):
        u,v=T(i),T(i+1); a.poly([u]+[(x+(-1+2*i/n)*230*k*cos(t*pi/20),y-190*k*sin(t*pi/20)) for t in range(11)]+[(x+(-1+2*(i+1)/n)*230*k*cos(t*pi/20),y-190*k*sin(t*pi/20)) for t in range(10,-1,-1)]+[v,((u[0]+v[0])/2,y-26*k)],cs[i%len(cs)])
def rainbow(a,x,y,R,w=42,cs=('#E4574F','#F6A03F','#FFD95A','#7CC46E','#5B9BD5','#8F6FC4'),sk='#DFF2F9'):
    for i,c in enumerate(cs): a.poly([(x+(R-i*w)*cos(pi*t/40),y-(R-i*w)*sin(pi*t/40)) for t in range(41)],c)
    r=R-len(cs)*w; a.poly([(x+r*cos(pi*t/40),y-r*sin(pi*t/40)) for t in range(41)],sk)
def door(a,x,y,w,h,c,tip=0):
    "opening with a round (or pointed) top. x = left, y = ground"
    r=w/2; t=y-h+r; a.poly([(x,y),(x,t)]+[(x+r-r*cos(pi*i/16),t-(r*sin(pi*i/16))*(1+tip*sin(pi*i/16)**6)) for i in range(17)]+[(x+w,t),(x+w,y)],c)
def dome(a,x,y,r,c,d=None,tip='#F6C95C',on=1.25):
    "onion dome, x,y = middle of its base"
    a.curve([(x-r*.7,y),(x-r*1.02,y-r*.55),(x-r*.7,y-r*1.15),(x-r*.16,y-r*1.6*on),(x,y-r*1.95*on),(x+r*.16,y-r*1.6*on),(x+r*.7,y-r*1.15),(x+r*1.02,y-r*.55),(x+r*.7,y)],c)
    if d:
        for u in(-.52,0,.52): a.curve([(x+u*r-r*.1,y),(x+u*r*1.5-r*.11,y-r*.6),(x+u*r*.5,y-r*1.5*on),(x+u*r*1.5+r*.11,y-r*.6),(x+u*r+r*.1,y)],d)
    if tip: a.rect(x-9,y-r*1.95*on-46,18,56,tip); a.el(x,y-r*1.95*on-46,17,17,tip)
def scales(a,x0,y0,x1,y1,r,cs,cs2=None):
    j=0; y=y1
    rows=int((y1-y0)/(r*.62))+2
    for j in range(rows):
        y=y0+j*r*.62
        for i in range(int((x1-x0)/(2*r))+2): x=x0+i*2*r+(j%2)*r; a.el(x,y,r*.99,r*.99,cs[(i+j)%len(cs)]); cs2 and a.el(x,y,r*.6,r*.6,cs2[(i*2+j)%len(cs2)])
def tile(a,f,nx,ny,x0=0,y0=0,s=None):
    s=s or W/nx
    for j in range(ny):
        for i in range(nx): f(x0+i*s+s/2,y0+j*s+s/2,s,i,j)
