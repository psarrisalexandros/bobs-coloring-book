"""Building blocks for the picture packs: skies, trees, flowers, vessels, animals, birds, fish, houses. Loaded by images.py before the packs."""
SKY=dict(day=('#8CCDF0','#B5E0F5','#DFF2F9'),dawn=('#8FB4E6','#F2B8C6','#FFDCC0'),dusk=('#6F6BB5','#C27FB0','#F7A98E','#FFD9A0'),night=('#1E2A5A','#2B3B78','#3F5296'),rose=('#F7B8C4','#FBD3D6','#FFEBDD'),gold=('#F9B870','#FFD08F','#FFE9BF'),mint=('#A9DCD0','#CDEBDD','#EAF7EA'),grey=('#A9BBCB','#C5D3DE','#E3EBF0'),plum=('#3B2A5E','#63427F','#A05F94','#E8909A'),sea=('#A5E3EA','#7CCFDD','#4FB3CC','#3393B8','#26759E'),deep=('#1F5F8A','#1A4F78','#164268','#123658'))
def sky(a,k,y1=600,y0=0):
    c=SKY[k]; n=len(c); bands(a,tuple((y0+(y1-y0)*i/n,c[i]) for i in range(n)),12,700)
def rays(a,cx,cy,n,R,cols,o=0):
    "stained-glass sky: wedges around the sun, cut by circles. cols = one pair per ring"
    for j in range(len(R)-1,-1,-1):
        for i in range(n):
            u,v=2*pi*(i+o)/n,2*pi*(i+1+o)/n; a.poly([(cx,cy)]+[(cx+R[j]*cos(u+(v-u)*t/5),cy+R[j]*sin(u+(v-u)*t/5)) for t in range(6)],cols[j][(i+j)%2])
def sun(a,x,y,r,c='#FFD25E',h='#FFF0C2'): a.el(x,y,r*1.35,r*1.35,h); a.el(x,y,r,r,c)
def moon(a,x,y,r): a.el(x,y,r,r,'#FFF0C2'); a.el(x+r*.35,y-r*.2,r*.27,r*.27,'#F2DC9A'); a.el(x-r*.35,y+r*.35,r*.2,r*.2,'#F2DC9A')
def stars(a,seed,n,y1,k=24,c='#FFE08A',av=()):
    R=random.Random(seed); P=[]
    for _ in range(3000):
        p=(R.uniform(40,960),R.uniform(35,y1))
        if all(math.dist(p,q)>150 for q in P) and all(math.dist(p,q[:2])>q[2] for q in av): P.append(p)
        if len(P)>=n: break
    for i,(x,y) in enumerate(P): star(a,x,y,k*(1 if i%2 else 1.25),c,inn=.5)
def gulls(a,L,c='#FFFFFF'):
    for x,y,k in L: a.curve([(x-70*k,y-22*k),(x-30*k,y-30*k),(x,y),(x+30*k,y-30*k),(x+70*k,y-22*k),(x+32*k,y-2*k),(x,y+26*k),(x-32*k,y-2*k)],c)
def tree(a,x,y,k,cs=('#4F9E58','#6FBF68','#3E8E50'),h=1,tr='#7A4A2E'):
    a.poly([(x-20*k,y),(x+20*k,y),(x+13*k,y-230*k*h),(x-13*k,y-230*k*h)],tr)
    for u,v,r,c in((0,-300,120,0),(-85,-240,82,1),(88,-235,80,1),(-48,-365,72,2),(55,-355,70,0),(5,-245,62,2)): a.el(x+u*k,y+v*k*h,r*k,r*k*.95,cs[c])
def pop_tree(a,x,y,k,c='#4F9E58',d='#8CCB74',tr='#7A4A2E'): a.rect(x-9*k-3,y-60*k,18*k+6,62*k,tr); a.el(x,y-120*k,58*k,80*k,c); a.el(x-14*k,y-140*k,28*k,36*k,d)
def cypress(a,x,y,k,c='#3E7A56',d='#5F9A6B'): a.el(x,y-110*k,30*k,120*k,c); a.el(x+10*k,y-100*k,13*k,80*k,d)
def palm(a,x,y,k,lean=40,c='#4F9E58',d='#2C7A4B'):
    P=arc(x,y,x+lean*k,y-330*k,18*k); stem(a,P,34*k,'#A9764B')
    for i in range(3,18,4): u,v=P[i]; a.rect(u-17*k,v-7,34*k,15,'#8A5A3C')
    X,Y=P[-1]
    for t in(-170,-205,-140,-10,25,-40,-90,-115,-65): a.leaf(X,Y,190*k,30*k,t,c,d,.6)
    for u,v in((-18,16),(18,16),(0,30)): a.el(X+u*k,Y+v*k,17*k,17*k,'#7A4A2E')
def bush(a,x,y,k,c='#4F9E58',d='#6FBF68'): a.el(x-50*k,y,60*k,46*k,c); a.el(x+50*k,y,60*k,48*k,c); a.el(x,y-18*k,66*k,58*k,d)
def grass(a,x,y,L,c='#8CCB74',d='#4F8A52',T=(-140,-115,-90,-65,-40)):
    for t in T: a.leaf(x,y,L,L*.13,t,c,d)
def heart(a,x,y,k,c): a.curve([(x,y+42*k),(x-46*k,y-4*k),(x-32*k,y-42*k),(x,y-22*k),(x+32*k,y-42*k),(x+46*k,y-4*k)],c)
def bfly(a,x,y,k,c,d,b='#33363F'):
    for s in(1,-1): a.curve([(x,y),(x+s*30*k,y-60*k),(x+s*88*k,y-62*k),(x+s*78*k,y)],c); a.curve([(x,y),(x+s*62*k,y+8*k),(x+s*60*k,y+58*k),(x+s*18*k,y+48*k)],d)
    a.el(x,y,12*k,46*k,b)
def bee(a,x,y,k):
    for s in(1,-1): pet(a,x-6*k,y-20*k,64*k,22*k,-90+s*28,'#DDF1F8')
    a.el(x,y,50*k,34*k,'#FFD23F'); a.rect(x-20*k,y-31*k,17*k,62*k,'#33363F'); a.rect(x+10*k,y-32*k,17*k,64*k,'#33363F')
# ---------------------------------------------------------------- flowers
def bloom(a,kind,x,y,R,c,o=0):
    "c = colours, outside to inside"
    c=list(c)+[c[-1]]*4
    if kind=='daisy': ring(a,x,y,12,R,R*.2,(c[0],c[1]),o,.9); a.el(x,y,R*.34,R*.34,c[2])
    elif kind=='sun': ring(a,x,y,12,R,R*.23,(c[0],),15+o); ring(a,x,y,12,R*.92,R*.2,(c[1],),o); a.el(x,y,R*.44,R*.44,c[2]); a.el(x,y,R*.26,R*.26,c[3])
    elif kind=='five' and R<44: daisy(a,x,y,R,c[0],c[2])
    elif kind=='five': 
        for i in range(5): t=rad_(o+i*72-90); a.el(x+R*.58*cos(t),y+R*.58*sin(t),R*.43,R*.43,c[0])
        for i in range(5): pet(a,x,y,R*.62,R*.1+3,o+i*72-90,c[1])
        a.el(x,y,R*.24,R*.24,c[2])
    elif kind=='rose':
        for n,d,r,q in((6,.56,.44,0),(5,.36,.36,1),(4,.2,.27,2),(3,.1,.17,3)):
            for i in range(n): t=rad_(o+q*31+i*360/n); a.el(x+R*d*cos(t),y+R*d*sin(t),R*r,R*r*.92,c[q] if (i+q)%2 or n==3 else c[q+1])
    elif kind=='dahlia': ring(a,x,y,14,R,R*.19,(c[0],),0+o); ring(a,x,y,12,R*.8,R*.18,(c[1],),12+o); ring(a,x,y,10,R*.58,R*.16,(c[2],),o); a.el(x,y,R*.22,R*.22,c[3])
    elif kind=='lily':
        for i in range(6): a.leaf(x,y,R,R*.27,o+i*60,c[0],c[1],.6)
        for i in range(6): t=rad_(o+30+i*60); a.el(x+R*.34*cos(t),y+R*.34*sin(t),R*.09+2,R*.09+2,c[3])
        a.el(x,y,R*.17,R*.17,c[2])
    elif kind=='hib':
        for i in range(5): pet(a,x,y,R,R*.44,o+i*72,c[0],.8)
        for i in range(5): pet(a,x,y,R*.62,R*.14,o+i*72,c[1],.8)
        a.el(x,y,R*.19,R*.19,c[2])
    elif kind=='cluster':
        a.el(x,y,R,R*.92,c[0]); P=[(0,0)]+[(.5*cos(i*pi/3+.3),.5*sin(i*pi/3+.3)) for i in range(6)]+[(.86*cos(i*pi/5),.8*sin(i*pi/5)) for i in range(10)]
        for j,(u,v) in enumerate(P):
            for q in range(4): t=rad_(45+q*90+j*20); a.el(x+R*u+R*.12*cos(t),y+R*v+R*.12*sin(t),R*.115,R*.115,c[1+j%2])
            a.el(x+R*u,y+R*v,R*.055+1,R*.055+1,c[3])
    elif kind=='tulip':
        k=R/100; P=lambda *q:[(x+u*k,y+v*k) for u,v in q]
        a.curve(P((-20,95),(-80,55),(-88,-20),(-70,-105),(-25,-50),(0,20)),c[2]); a.curve(P((20,95),(80,55),(88,-20),(70,-105),(25,-50),(0,20)),c[0]); a.curve(P((0,98),(-46,60),(-50,-20),(0,-112),(50,-20),(46,60)),c[1])
    elif kind=='poppy':
        k=R/120; P=lambda *q:[(x+u*k,y+v*k) for u,v in q]
        a.curve(P((-20,60),(-110,30),(-130,-50),(-70,-110),(0,-60)),c[1]); a.curve(P((20,60),(110,30),(130,-50),(70,-110),(0,-60)),c[1]); a.curve(P((0,-90),(75,-80),(80,0),(0,40),(-80,0),(-75,-80)),c[2]); a.curve(P((-110,-10),(-50,0),(0,20),(50,0),(110,-10),(90,60),(0,95),(-90,60)),c[0]); a.el(x,y-8*k,28*k,22*k,'#33363F')
    elif kind=='spike':
        for i in range(7): w=R*(.3-.028*i); a.el(x-w*.6,y+R*.5-i*R*.2,w*.62,R*.13,c[i%2]); a.el(x+w*.6,y+R*.42-i*R*.2,w*.62,R*.13,c[(i+1)%2])
    elif kind=='iris':
        for t in(155,25,90): a.leaf(x,y,R,R*.3,t,c[0],c[1],.7)
        for t in(-125,-55,-90): a.leaf(x,y,R*.95,R*.27,t,c[1],c[2],.7)
        for t in(155,25,90): pet(a,x,y,R*.5,R*.09+2,t,c[3])
    elif kind=='bell':
        k=R/100; a.curve([(x-24*k,y-70*k),(x+24*k,y-70*k),(x+52*k,y+20*k),(x+88*k,y+70*k),(x+30*k,y+62*k),(x,y+88*k),(x-30*k,y+62*k),(x-88*k,y+70*k),(x-52*k,y+20*k)],c[0]); a.curve([(x-8*k,y-66*k),(x+14*k,y-66*k),(x+26*k,y+20*k),(x,y+80*k),(x-26*k,y+20*k)],c[1])
def bouquet(a,L,base,G=('#4B9B57','#6FBF68','#3E8E50'),leaves=()):
    bx,by=base
    for k,x,y,R,c,*o in L: stem(a,arc(x,y+R*.3,bx+(x-bx)*.14,by,(x-bx)*-.06),16,G[0])
    for x,y,l,t in leaves: a.leaf(x,y,l,l*.21,t,G[1],G[2])
    for k,x,y,R,c,*o in L: bloom(a,k,x,y,R,c,*(o or[0]))
def vessel(a,kind,x,y,k,c,d,e):
    "x,y = middle of the rim. c body, d shade or trim, e pattern"
    P=lambda *q:[(x+u*k,y+v*k) for u,v in q]
    if kind=='urn':
        a.curve(P((-105,0),(105,0),(80,60),(150,150),(160,240),(100,340),(-100,340),(-160,240),(-150,150),(-80,60)),c); a.poly(P((-155,170),(155,170),(160,215),(-160,215)),e)
        for i in range(5): a.el(x+(-116+i*58)*k,y+192*k,15*k,15*k,d)
        a.rr(x-120*k,y-18*k,240*k,38*k,16*k,d)
    elif kind=='jug':
        T=smooth(P((110,60),(200,40),(225,140),(190,240),(110,260),(110,220),(160,205),(180,140),(165,85),(110,100))); a.poly(T,d)
        a.curve(P((-100,0),(-130,-30),(-60,0),(100,0),(92,70),(140,170),(140,270),(95,340),(-95,340),(-140,270),(-140,170),(-92,70)),c); a.curve(P((-136,190),(0,215),(136,190),(140,250),(0,275),(-140,250)),e); a.rect(x-94*k,y+58*k,188*k,24*k,d)
    elif kind=='jar':
        a.rr(x-125*k,y+20*k,250*k,320*k,50*k,c); a.rr(x-110*k,y+130*k,220*k,196*k,40*k,e); a.rr(x-105*k,y-14*k,210*k,44*k,14*k,d)
    elif kind=='pot':
        a.poly(P((-125,40),(125,40),(95,340),(-95,340)),c); a.poly(P((-114,150),(114,150),(106,225),(-106,225)),e); a.rect(x-145*k,y-10*k,290*k,58*k,d)
        for i in range(4): a.poly(P((-84+i*56,162),(-62+i*56,188),(-84+i*56,214),(-106+i*56,188)),d)
    elif kind=='bowl':
        a.poly(P((-230,0),(230,0))+[(x+230*k*cos(t*pi/20),y+(190*sin(t*pi/20))*k) for t in range(21)],c); a.rr(x-90*k,y+172*k,180*k,34*k,10*k,d); a.rect(x-245*k,y-16*k,490*k,36*k,d)
        for i in range(5): a.el(x+(-140+i*70)*k,y+66*k,20*k,20*k,e)
    elif kind=='basket':
        a.poly(P((-190,0),(190,0),(150,230),(-150,230)),d)
        for r in range(4):
            for i in range(6): w0=(190-r*10); X=lambda q,rr:x+(-1+2*q/6)*(190-rr*10)*k; a.poly([(X(i+.08,r),y+(r*56+8)*k),(X(i+.92,r),y+(r*56+8)*k),(X(i+.92,r+1),y+(r*56+50)*k),(X(i+.08,r+1),y+(r*56+50)*k)],(c,e)[(i+r)%2])
        a.rr(x-205*k,y-20*k,410*k,34*k,14*k,c)
    elif kind=='can':
        T=smooth(P((-130,60),(-230,20),(-260,120),(-220,220),(-130,240),(-130,205),(-205,190),(-225,120),(-205,60),(-130,95))); a.poly(T,d)
        a.poly(P((120,190),(250,20),(290,40),(130,270)),d); a.poly(P((225,0),(310,60),(325,30),(250,-25)),c); a.rr(x-140*k,y,280*k,330*k,24*k,c); a.rect(x-140*k,y+110*k,280*k,60*k,e); a.rr(x-150*k,y-14*k,300*k,36*k,12*k,d)
    elif kind=='bottle':
        a.curve(P((-34,-40),(34,-40),(36,70),(100,150),(105,320),(70,345),(-70,345),(-105,320),(-100,150),(-36,70)),c); a.rr(x-86*k,y+190*k,172*k,96*k,12*k,e); a.rr(x-44*k,y-60*k,88*k,34*k,10*k,d)
def room(a,kind,w,d,t,te,y=900):
    "wall w with pattern colour d, table t with edge te"
    a.rect(0,0,W,H,w)
    if kind=='circle': a.el(500,470,410,430,d)
    elif kind=='stripes':
        for i in range(7): a.rect(i*160-20,0,80,y,d)
    elif kind=='dots':
        for j in range(6):
            for i in range(5): a.el(100+i*200+(j%2)*100-50,70+j*150,24,24,d)
    elif kind=='arch': a.rr(180,60,640,1100,320,d)
    elif kind=='diamonds':
        for j in range(5):
            for i in range(5): X,Y=100+i*200+(j%2)*100-50,90+j*180; a.poly([(X,Y-52),(X+38,Y),(X,Y+52),(X-38,Y)],d)
    elif kind=='window':
        a.rect(170,40,660,700,'#FFFFFF')
        for i in(0,1):
            for j in(0,1): a.rect(200+i*310,70+j*325,290,305,(d,te)[0]); a.wave
        a.rect(140,735,720,34,'#FFFFFF')
    elif kind=='tiles':
        for j in range(6):
            for i in range(6): 
                X,Y=i*180+50,j*160+70; a.rect(X-80,Y-70,160,140,(d,w)[(i+j)%2]) if (i+j)%2==0 else a.poly([(X,Y-40),(X+45,Y),(X,Y+40),(X-45,Y)],d)
    a.rect(0,y,W,H-y,t); a.rect(0,y-14,W,34,te)
# ---------------------------------------------------------------- places for the animals
def ground(a,k):
    if k=='meadow': sky(a,'day',620); a.cloud(180,130,.95); a.cloud(840,210,.8); a.wave(700,24,860,.1,'#A9D77F'); a.wave(860,20,700,.5,'#8CCB74'); a.wave(1060,14,520,.2,'#6DB35F')
    elif k=='forest':
        sky(a,'mint',640)
        for x,w,c in((70,70,'#8A6B52'),(230,46,'#A98768'),(790,50,'#A98768'),(930,76,'#8A6B52')): a.rect(x-w/2,-5,w,900,c)
        a.wave(830,18,640,.2,'#8CB36B'); a.wave(1050,14,520,.5,'#6B9A54')
    elif k=='snow':
        sky(a,'grey',560)
        for x,y,q in((110,780,1.2),(900,790,1.3),(300,740,.8)): pine(a,x,y,q,'#3E8E6E','#2A6B55','#FFFFFF')
        a.wave(770,20,800,.2,'#EAF2FA'); a.wave(960,18,620,.6,'#D3E2F2'); a.wave(1110,12,540,.1,'#FFFFFF')
        for x,y in((60,90),(210,210),(120,360),(860,80),(950,240),(780,300),(400,60),(620,110),(330,420),(700,430)): a.el(x,y,13,13,'#FFFFFF')
    elif k=='savanna': sky(a,'gold',640); sun(a,820,230,85,'#F6872B'); a.wave(700,14,760,.3,'#E0BC63'); a.wave(860,16,640,.7,'#EBCD7C'); a.wave(1070,12,540,.1,'#CFA64C')
    elif k=='jungle':
        a.rect(0,0,W,H,'#CDEBD6'); a.el(500,500,420,460,'#E8F7DE')
        for x,y,L,t in((-20,80,380,25),(-20,350,330,-8),(60,-20,340,65),(1020,80,380,155),(1020,350,330,188),(940,-20,340,115)): a.leaf(x,y,L,L*.2,t,'#4FA65A','#2C7A4B')
        a.wave(960,16,620,.2,'#8CCB74'); a.wave(1100,12,520,.5,'#5FAE5C')
    elif k=='night': sky(a,'night',700); moon(a,800,190,95); stars(a,5,8,560); a.wave(760,20,820,.2,'#3E6E6A'); a.wave(930,18,640,.6,'#2F5A5C'); a.wave(1090,12,520,.1,'#254A50')
    elif k=='room': a.rect(0,0,W,H,'#F3E3D0'); [a.rect(i*200-40,0,90,880,'#EBD3BA') for i in range(6)]; a.rect(0,880,W,400,'#C99B6D'); a.rect(0,858,W,36,'#FFFFFF'); a.el(500,1130,460,96,'#5B9BD5'); a.el(500,1122,380,70,'#A9D0F0')
    elif k=='farm':
        sky(a,'day',600); a.cloud(260,120,.9); a.rect(640,420,280,300,'#C8433A'); a.poly([(610,430),(690,300),(870,300),(950,430)],'#8F2B25'); a.rect(725,560,110,160,'#FFFFFF'); a.poly([(735,570),(825,570),(780,640)],'#C8433A'); a.poly([(735,710),(825,710),(780,645)],'#C8433A'); a.el(780,365,32,32,'#FFFFFF')
        a.wave(690,16,820,.4,'#B5DE93'); 
        for i in range(8): a.rect(i*140+10,760,26,130,'#FFFFFF')
        a.rect(0,785,W,24,'#FFFFFF'); a.rect(0,840,W,24,'#FFFFFF'); a.wave(880,14,640,.2,'#8CCB74'); a.wave(1080,12,520,.6,'#6DB35F')
    elif k=='pond':
        sky(a,'day',480); a.wave(520,14,800,.2,'#8CCB74',760)
        for i,c in enumerate(('#7CC4DE','#5FAFCF','#4A9CC0')): a.wave(640+i*190,0 if i==0 else 10,380,i*.4,c)
        for x,h in((60,300),(130,360),(880,340),(950,280)): stem(a,[(x,1000),(x,1000-h)],17,'#4F9E58'); a.rr(x-19,1000-h-90,38,110,19,'#8A5232')
    elif k=='beach': sky(a,'day',420); sun(a,180,190,80); a.wave(440,0,500,0,'#4FA9C4'); a.wave(540,12,360,.3,'#7CC4DE'); a.wave(640,16,500,.6,'#FFFFFF'); a.wave(665,16,500,.6,'#F6DFA8'); a.wave(980,14,640,.2,'#EBC980')
    elif k=='blossom':
        sky(a,'rose',620); a.wave(760,20,820,.2,'#B5DE93'); a.wave(980,16,620,.6,'#8CCB74')
        for s in(1,-1):
            a.curve(mir(s,((540,60),(400,90),(300,160),(290,140),(390,60),(540,10))),'#7A5040')
            for x,y,q in((470,60,52),(385,95,46),(310,155,42),(440,170,40),(330,60,38)): daisy(a,500+s*x,y,q,('#F7A8C4','#FFFFFF')[int(x)%2],'#FFE08A')
def extras(a,k,seed=1):
    "small things in the corners, in front"
    if k=='flowers':
        for x,y,q,c in((80,1000,52,'#F2788C'),(170,1110,48,'#FFFFFF'),(70,1190,44,'#FFD166'),(920,1000,52,'#9B7FD4'),(835,1110,48,'#FFFFFF'),(935,1190,44,'#F2788C')): stem(a,[(x,y),(x,y+130)],17,'#4F9E58'); daisy(a,x,y,q,c,'#F6A623')
    elif k=='grass': [grass(a,x,1265,200) for x in(70,930)]
    elif k=='shrooms':
        for x,y,q in((110,1080,1),(230,1160,.7),(880,1110,.95)): a.curve([(x-24*q,y),(x+24*q,y),(x+34*q,y+90*q),(x-34*q,y+90*q)],'#FFF1DC'); a.curve([(x-95*q,y+10*q),(x-70*q,y-60*q),(x,y-95*q),(x+70*q,y-60*q),(x+95*q,y+10*q),(x,y+24*q)],'#D8433B'); [a.el(x+u*q,y+v*q,r*q+3,r*q+2,'#FFFFFF') for u,v,r in((-42,-20,17),(8,-50,19),(50,-14,17))]
    elif k=='leaves':
        for x,y,L,t,c in((60,1080,120,-20,0),(150,1180,130,15,1),(60,1220,110,-35,2),(860,1100,120,200,1),(950,1190,130,170,0),(820,1220,110,215,2)): a.leaf(x,y,L,L*.27,t,('#E4672A','#F6A623','#C8433A')[c],('#C24A1C','#DB7F0E','#8F2B25')[c])
    elif k=='butterflies': bfly(a,130,420,1,'#F6A623','#FFD166'); bfly(a,875,500,1,'#5E8FD6','#9CC7F5')
    elif k=='hearts': [heart(a,x,y,q,c) for x,y,q,c in((110,330,1.1,'#E4405F'),(890,380,1.2,'#F2788C'),(180,130,.9,'#F2788C'),(830,140,.9,'#E4405F'))]
    elif k=='tropic': [bloom(a,'hib',x,y,R,c,o) for x,y,R,c,o in((110,1080,105,('#F2789F','#C8476B','#FFD166'),10),(890,1090,105,('#FFD166','#F6872B','#FFFFFF'),40))]
# ---------------------------------------------------------------- animals sitting and looking at you
def critter(a,f,d,l,ear='round',inner=None,hw=265,hh=215,hy=430,muz='short',marks=None,nose='#33241F',eye='#33241F',iris=None,tail=None,horn=None,neck=None,cheek=None,face=None,paws=None,body=True,topper=None):
    X=lambda s,x:500+s*x
    if tail=='bushy': a.curve([(690,1030),(800,980),(840,820),(900,740),(960,820),(950,980),(870,1100),(720,1130)],f); a.curve([(855,800),(900,740),(960,820),(955,880),(900,860)],d)
    elif tail=='ring':
        P=arc(690,1080,890,740,-70,30)
        for i in range(6): stem(a,P[i*5:i*5+6],90,(f,d)[i%2])
    elif tail=='thin': stem(a,arc(690,1080,900,800,-80),34,d); a.el(900,795,34,40,l)
    elif tail=='curl': stem(a,smooth([(700,1050),(820,1020),(860,920),(810,870),(780,920),(830,960)])[:14*5],30,d)
    if body:
        a.curve([(500,600),(640,680),(735,880),(730,1060),(660,1130),(500,1145),(340,1130),(270,1060),(265,880),(360,680)],f); a.curve([(500,680),(595,760),(622,910),(590,1050),(500,1095),(410,1050),(378,910),(405,760)],l)
        if marks=='stripes':
            for s in(1,-1):
                for y in(830,905,980): a.poly([(X(s,252),y-32),(X(s,252),y+18),(X(s,150),y+12)],d)
        if marks=='spots':
            for s in(1,-1):
                for x,y,r in((185,800,26),(205,890,24),(170,960,22),(215,1010,20)): a.el(X(s,x),y,r,r*.85,d)
        for s in(1,-1): a.curve(mir(s,((190,730),(240,800),(230,920),(170,990),(110,985),(105,930),(150,880),(140,780))),d if paws is None else f); a.el(X(s,115),1115,92,50,paws or f); a.el(X(s,115),1122,46,24,l)
    if horn=='antler':
        for s in(1,-1):
            stem(a,smooth([(X(s,70),260),(X(s,120),170),(X(s,210),110),(X(s,250),20)])[:14*3+1],26,'#9A6B42'); stem(a,[(X(s,120),170),(X(s,110),60)],24,'#9A6B42'); stem(a,[(X(s,205),112),(X(s,310),110)],24,'#9A6B42')
    if horn=='cow':
        for s in(1,-1): a.curve(mir(s,((120,270),(170,200),(260,150),(270,190),(230,260),(170,310))),'#FFF1D6')
    if horn=='ram':
        for s in(1,-1):
            P=smooth([(X(s,110),290),(X(s,230),210),(X(s,350),280),(X(s,350),420),(X(s,270),470),(X(s,240),400)])[:14*5+1]
            for i in range(7): stem(a,P[i*10:i*10+11],70-i*5,('#D9BE94','#C2A074')[i%2])
    if ear=='round':
        for s in(1,-1): a.el(X(s,hw*.72),hy-hh*.82,hw*.32,hw*.31,f if marks!='mask' else d); a.el(X(s,hw*.72),hy-hh*.8,hw*.18,hw*.18,inner or l)
    elif ear=='big':
        for s in(1,-1): a.el(X(s,hw*.98),hy-hh*.55,hw*.46,hw*.46,f); a.el(X(s,hw*.98),hy-hh*.53,hw*.3,hw*.3,inner or l)
    elif ear=='point':
        for s in(1,-1): a.curve(mir(s,((60,hy-hh*.6),(hw*.42,hy-hh*1.25),(hw*.78,hy-hh*1.6),(hw*.92,hy-hh*1.05),(hw*.92,hy-hh*.3))),f); a.curve(mir(s,((hw*.48,hy-hh*.8),(hw*.6,hy-hh*1.15),(hw*.74,hy-hh*1.35),(hw*.8,hy-hh*1.0),(hw*.78,hy-hh*.6))),inner or l)
    elif ear=='long':
        for s in(1,-1): a.curve(mir(s,((40,hy-hh*.6),(60,hy-hh*1.4),(115,hy-hh*2),(175,hy-hh*1.9),(185,hy-hh*1.3),(140,hy-hh*.5))),f); a.curve(mir(s,((78,hy-hh*.7),(95,hy-hh*1.35),(128,hy-hh*1.75),(152,hy-hh*1.6),(150,hy-hh*1.2),(118,hy-hh*.7))),inner or l)
    elif ear=='side':
        for s in(1,-1): a.curve(mir(s,((hw*.7,hy-hh*.6),(hw*1.15,hy-hh*.85),(hw*1.55,hy-hh*.55),(hw*1.35,hy-hh*.2),(hw*.9,hy-hh*.15))),f); a.curve(mir(s,((hw*.95,hy-hh*.55),(hw*1.2,hy-hh*.65),(hw*1.4,hy-hh*.5),(hw*1.25,hy-hh*.33),(hw*.98,hy-hh*.32))),inner or l)
    elif ear=='fluff':
        for s in(1,-1):
            for u,v,r in((.95,-.75,.34),(1.2,-.55,.3),(1.15,-.25,.3),(.95,-.95,.26)): a.same() if (u,v)!=(.95,-.75) else 0; a.el(X(s,hw*u),hy+hh*v,hw*r,hw*r,f)
            a.el(X(s,hw*1.02),hy-hh*.6,hw*.24,hw*.24,inner or l)
    a.el(500,hy,hw,hh,f)
    if ear=='flop':
        for s in(1,-1): a.curve(mir(s,((hw*.45,hy-hh*.95),(hw*.8,hy-hh*.95),(hw*1.15,hy-hh*.4),(hw*1.25,hy+hh*.35),(hw*1.1,hy+hh*.8),(hw*.85,hy+hh*.6),(hw*.78,hy-hh*.1))),d)
    if face=='heart': a.curve([(500,hy-hh*.45),(500+hw*.3,hy-hh*.72),(500+hw*.75,hy-hh*.35),(500+hw*.7,hy+hh*.35),(500+hw*.3,hy+hh*.85),(500,hy+hh*.95),(500-hw*.3,hy+hh*.85),(500-hw*.7,hy+hh*.35),(500-hw*.75,hy-hh*.35),(500-hw*.3,hy-hh*.72)],l)
    if face=='blaze': a.curve([(500,hy-hh*.97),(500+hw*.15,hy-hh*.8),(500+hw*.12,hy-hh*.1),(500+hw*.25,hy+hh*.4),(500,hy+hh*.7),(500-hw*.25,hy+hh*.4),(500-hw*.12,hy-hh*.1),(500-hw*.15,hy-hh*.8)],l)
    if marks=='mask':
        for s in(1,-1): a.curve(mir(s,((45,hy-10),(100,hy-75),(190,hy-55),(hw*.9,hy+20),(200,hy+50),(110,hy+45),(55,hy+45))),d); a.curve(mir(s,((50,hy-60),(110,hy-115),(200,hy-90),(190,hy-62),(100,hy-82))),l)
    if marks=='badger': [a.curve([(500+s*22,hy-hh*.93),(500+s*hw*.42,hy-hh*.86),(500+s*hw*.6,hy-hh*.2),(500+s*hw*.5,hy+hh*.3),(500+s*hw*.22,hy+hh*.3),(500+s*hw*.18,hy-hh*.3)],d) for s in(1,-1)]
    if marks=='points': a.curve([(500,hy-hh*.55),(500+hw*.62,hy-hh*.4),(500+hw*.66,hy+hh*.2),(500+hw*.4,hy+hh*.8),(500,hy+hh*.9),(500-hw*.4,hy+hh*.8),(500-hw*.66,hy+hh*.2),(500-hw*.62,hy-hh*.4)],d)
    if marks=='stripes':
        a.curve([(478,hy-hh*.95),(500,hy-hh*1.0),(522,hy-hh*.95),(516,hy-hh*.55),(500,hy-hh*.45),(484,hy-hh*.55)],d)
        for s in(1,-1):
            a.curve(mir(s,((62,hy-hh*.92),(92,hy-hh*.9),(98,hy-hh*.75),(84,hy-hh*.55),(60,hy-hh*.72))),d)
            for v in(-.02,.3): a.poly([(X(s,hw*1.02),hy+hh*v-28),(X(s,hw*1.02),hy+hh*v+20),(X(s,hw*.66),hy+hh*v+14)],d)
    if marks=='spots':
        for s in(1,-1):
            for x,y,r in((40,-150,18),(105,-165,20),(170,-120,18),(225,-50,17),(70,-105,14),(230,20,16)): a.el(X(s,x*hw/265),hy+y*hh/215,r,r*.85,d)
    if marks=='patch': a.curve([(505,hy-hh*.99),(500+hw*.6,hy-hh*.8),(500+hw*.97,hy-hh*.1),(500+hw*.75,hy+hh*.3),(500+hw*.25,hy+hh*.15),(500+hw*.15,hy-hh*.5)],d)
    ex=hw*.42
    for s in(1,-1):
        if iris: a.el(X(s,ex),hy-22,hw*.2,hw*.225,iris); a.el(X(s,ex),hy-20,hw*.115,hw*.17,eye)
        else: a.el(X(s,ex),hy-22,hw*.15,hw*.185,eye)
        a.el(X(s,ex)+hw*.045,hy-22-hw*.075,hw*.05,hw*.05,'#FFFFFF')
        if cheek: a.el(X(s,hw*.66),hy+hh*.33,hw*.15,hw*.1,cheek)
    y=hy+hh*.45
    if muz=='short':
        a.el(445,y,80,60,l); a.same(); a.el(555,y,80,60,l); a.same(); a.el(500,y+28,70,52,l); a.curve([(462,y-50),(500,y-58),(538,y-50),(520,y-22),(500,y-10),(480,y-22)],nose); a.curve([(470,y+22),(500,y+30),(530,y+22),(522,y+52),(500,y+64),(478,y+52)],'#C8476B')
    elif muz=='wide': a.el(500,y+14,hw*.55,hh*.38,l); a.curve([(450,y-46),(500,y-58),(550,y-46),(535,y-8),(500,y+6),(465,y-8)],nose); a.curve([(462,y+34),(500,y+44),(538,y+34),(526,y+62),(500,y+72),(474,y+62)],'#C8476B')
    elif muz=='pig': a.el(500,y,96,70,d); [a.el(500+s*36,y,17,27,nose) for s in(1,-1)]
    elif muz=='cow': a.el(500,y+20,hw*.68,hh*.42,l); [a.el(500+s*72,y+2,21,16,nose) for s in(1,-1)]; a.curve([(440,y+50),(500,y+62),(560,y+50),(540,y+78),(500,y+86),(460,y+78)],'#C8476B')
    elif muz=='tiny': a.curve([(470,y-30),(500,y-38),(530,y-30),(515,y-6),(500,y+4),(485,y-6)],nose); a.curve([(465,y+18),(500,y+30),(535,y+18),(525,y+46),(500,y+56),(475,y+46)],'#C8476B')
    elif muz=='koala': a.curve([(500,y-105),(545,y-80),(552,y-15),(530,y+20),(500,y+28),(470,y+20),(448,y-15),(455,y-80)],nose); a.curve([(465,y+42),(500,y+52),(535,y+42),(525,y+66),(500,y+74),(475,y+66)],'#C8476B')
    if neck: scarf(a,neck[0],neck[1:],hy+hh)
    if topper: top(a,topper[0],topper[1:],hy-hh)
def scarf(a,k,c,y):
    if k=='collar': a.curve([(330,y-20),(420,y+22),(500,y+34),(580,y+22),(670,y-20),(678,y+22),(590,y+66),(500,y+78),(410,y+66),(322,y+22)],c[0]); a.el(500,y+90,38,38,c[1])
    if k=='scarf':
        a.poly([(560,y+30),(640,y+20),(670,y+220),(580,y+232)],c[0]); a.poly([(570,y+110),(654,y+100),(660,y+145),(575,y+155)],c[1]); a.curve([(310,y-20),(420,y+15),(500,y+22),(580,y+15),(690,y-20),(695,y+50),(590,y+88),(500,y+95),(410,y+88),(305,y+50)],c[0]); 
        for x in(385,500,600): a.poly([(x-20,y+13+(-10 if x!=500 else 8)),(x+20,y+15+(-10 if x!=500 else 8)),(x+20,y+90),(x-20,y+88)],c[1])
    if k=='bow':
        for s in(1,-1): a.curve(mir(s,((20,y+30),(110,y-20),(130,y+35),(110,y+95),(20,y+48))),c[0])
        a.el(500,y+38,34,34,c[1])
def top(a,k,c,y):
    if k=='hat': a.curve([(360,y+50),(370,y-60),(500,y-120),(630,y-60),(640,y+50)],c[0]); a.rr(340,y+18,320,66,30,c[1]); a.el(500,y-128,44,44,c[1])
    if k=='crown': [daisy(a,500+x,y+20+abs(x)*.22,q,c[i%len(c)],'#FFE08A') for i,(x,q) in enumerate(((-150,46),(150,46),(-78,52),(78,52),(0,58)))]
    if k=='bow': [a.curve(mir(s,((20,y+20),(100,y-40),(122,y+18),(100,y+76),(20,y+36))),c[0]) for s in(1,-1)]; a.el(500,y+25,30,30,c[1])
    if k=='party': a.poly([(410,y+50),(590,y+50),(500,y-150)],c[0]); a.poly([(432,y+2),(568,y+2),(546,y-46),(454,y-46)],c[1]); a.el(500,y-155,32,32,c[1])
# ---------------------------------------------------------------- birds on a branch
def perch(a,back,wing,belly,crown,cheek=None,beak='#F6A623',tail=None,crest=False,s=1,k=1,x=500,y=560,bib=None,bl=1,legs='#7A4A2E'):
    "side view, looking right when s=1"
    P=lambda *q:[(x+s*u*k,y+v*k) for u,v in q]; tail=tail or wing
    a.poly(P((-190,110),(-150,170),(-330,330),(-390,290)),tail); a.poly(P((-215,130),(-170,185),(-300,360),(-350,330)),back)
    a.curve(P((150,-250),(235,-160),(230,-40),(215,80),(110,210),(-40,230),(-170,170),(-230,60),(-150,-60),(-30,-150),(40,-240)),back)
    a.curve(P((228,-60),(222,60),(120,205),(-30,226),(-90,170),(40,90),(130,-20)),belly)
    a.curve(P((60,-60),(70,40),(10,130),(-110,170),(-250,180),(-190,60),(-90,-40)),wing); a.curve(P((40,-20),(30,60),(-30,120),(-120,130),(-90,50),(-20,-10)),back); a.curve(P((-60,120),(-110,150),(-230,172),(-190,110),(-120,100)),tail)
    if crest: a.curve(P((60,-250),(20,-340),(110,-310),(190,-260),(150,-200),(80,-200)),crown)
    a.el(x+s*130*k,y-170*k,118*k,110*k,crown)
    if bib: a.curve(P((130,-90),(225,-110),(215,-20),(150,20),(90,-30)),bib)
    if cheek: a.el(x+s*135*k,y-140*k,58*k,48*k,cheek)
    b=235+90*bl; a.poly(P((225,-205),(b,-168),(228,-160)),beak); a.poly(P((228,-162),(b-24,-160),(222,-132)),'#C9822B' if beak=='#F6A623' else beak)
    a.el(x+s*165*k,y-190*k,25*k,25*k,'#FFFFFF'); a.el(x+s*167*k,y-190*k,15*k,15*k,'#1D2338')
    for u in(-10,60): a.rr(x+s*u*k-max(18,MINW[0])/2,y+218*k,max(18,MINW[0]),60*k,7,legs)
def branch(a,y,kind='green',s=1):
    a.curve([(-40,y-5),(200,y-20),(500,y+5),(800,y-30),(1040,y-10),(1040,y+45),(800,y+30),(500,y+62),(200,y+36),(-40,y+55)],'#8A5A3C'); a.curve([(-40,y+30),(200,y+12),(500,y+36),(800,y),(1040,y+20),(1040,y+45),(800,y+30),(500,y+62),(200,y+36),(-40,y+55)],'#6B4129')
    L=((90,y-10,-60),(170,y-15,-110),(250,y+40,70),(120,y+45,110),(790,y-25,-70),(890,y-20,-120),(840,y+35,80),(930,y+40,50))
    for i,(x,v,t) in enumerate(L):
        if kind=='green': a.leaf(x,v,150,32,t,'#6DB35F','#3E8E50')
        elif kind=='fall': a.leaf(x,v,150,34,t,('#E4672A','#F6A623')[i%2],('#B8451A','#DB7F0E')[i%2])
        elif kind=='blossom': daisy(a,x+10,v+(-34 if v<y+20 else 30),46+i%3*6,('#F7A8C4','#FFC9DA')[i%2],'#FFE08A')
        elif kind=='berry': a.leaf(x,v,130,28,t,'#5BAA57','#3A8448'); [a.el(x+u,v+w+(10 if v>y else -10),20,20,'#D8332B') for u,w in((-24,0),(18,6),(0,30 if v>y else -28))]
        elif kind=='snow': a.leaf(x,v,130,24,t,'#4F9E7A','#2A6B55')
    if kind=='snow':
        for x,w in((150,120),(860,130),(330,70)): a.curve([(x-w,y-8),(x-w*.5,y-40),(x,y-46),(x+w*.6,y-38),(x+w,y-10),(x,y+6)],'#FFFFFF')
# ---------------------------------------------------------------- fish
def fish(a,x,y,k,s,c,st,fin,n=2,sh=1):
    "s=1 looks right"
    P=lambda *q:[(x+s*u*k,y+v*k) for u,v in q]
    a.curve(P((-120,0),(-200,-80),(-240,-90),(-215,0),(-240,90),(-200,80)),fin); a.curve(P((-60,-80*sh),(-20,-150*sh),(60,-140*sh),(90,-70*sh)),fin); a.curve(P((-40,80*sh),(-10,130*sh),(40,120*sh),(40,75*sh)),fin)
    body=smooth([(160,0),(110,-70*sh),(10,-95*sh),(-90,-60*sh),(-140,0),(-90,60*sh),(10,95*sh),(110,70*sh)]); a.poly(P(*body),c)
    top=lambda u:max([abs(q[1]) for q in body if abs(q[0]-u)<9] or [20])
    for i in range(n): u=20-i*70; w=26; a.poly(P((u,-top(u)),(u+w,-top(u+w)),(u+w+10,0),(u+w,top(u+w)),(u,top(u)),(u+10,0)),st)
    a.curve(P((40,10),(-10,0),(-40,30),(0,48)),fin); a.el(x+s*102*k,y-18*k,24*k,24*k,'#FFFFFF'); a.el(x+s*106*k,y-18*k,13*k,13*k,'#1D2338')
def bubbles(a,seed,n,c='#DDF4F8',y1=1100):
    R=random.Random(seed)
    for _ in range(n): r=R.uniform(14,32); a.el(R.choice((R.uniform(40,200),R.uniform(800,960),R.uniform(200,800))),R.uniform(50,y1),r,r,c)
def weed(a,x,y,h,w,c,d,o=0):
    L=[(x+26*sin(o+i*.8),y-i*h/10) for i in range(11)]; stem(a,L,w,c)
    for i in range(1,10,1): a.leaf(L[i][0],L[i][1],w*2.3,w*.55,(-35 if i%2 else -145),d,c)
def coral(a,x,y,k,c,d):
    for t,L in((-140,190),(-118,250),(-92,280),(-66,250),(-42,190)): a.leaf(x,y,L*k,30*k,t,c,d,.4); r=rad_(t); a.el(x+L*k*cos(r),y+L*k*sin(r),19*k,19*k,c)
def seabed(a,k='sea'):
    sky(a,k,1000); a.curve([(-60,1300),(-60,1120),(200,1080),(480,1130),(760,1075),(1060,1120),(1060,1300)],'#F3DDA8' if k=='sea' else '#D9B98A')
# ---------------------------------------------------------------- houses
def house(a,x,y,w,h,c,roof,door='#7A4A2E',win='#FFE9A8',tr='#FFFFFF',cols=2,rows=1,style='gable',chim=True,rh=None):
    "x,y = bottom left"
    t=y-h; rh=rh or w*.42
    if chim: a.rect(x+w*.7,t-rh*.95,w*.12,rh*.8,'#B4553F'); a.rect(x+w*.68,t-rh*1.02,w*.16,18,tr)
    a.rect(x,t,w,h,c)
    if style=='gable': a.poly([(x-w*.09,t+6),(x+w/2,t-rh),(x+w*1.09,t+6)],roof); a.el(x+w/2,t-rh*.36,w*.07+4,w*.07+4,win)
    elif style=='hip': a.poly([(x-w*.08,t+6),(x+w*.16,t-rh*.75),(x+w*.84,t-rh*.75),(x+w*1.08,t+6)],roof)
    elif style=='flat': a.rect(x-w*.05,t-22,w*1.1,26,roof)
    elif style=='dome': a.el(x+w/2,t+2,w*.42,w*.42,roof,0,180,360); a.rect(x-w*.04,t-6,w*1.08,18,tr)
    elif style=='steep': a.poly([(x-w*.08,t+6),(x+w/2,t-rh*1.6),(x+w*1.08,t+6)],roof); a.el(x+w/2,t-rh*.5,w*.08+4,w*.08+4,win)
    ww=w/(cols+1)*.62; hh=min(h/(rows+1)*.6,ww*1.35)
    for r in range(rows+1):
        for i in range(cols):
            X=x+w*(i+1)/(cols+1)-ww/2+(0 if cols>1 else 0); Y=t+h*(r+.18)/(rows+1)
            if r==rows and i==cols//2: a.rr(X-5,y-hh*1.55,ww+10,hh*1.55,8,tr); a.rr(X+4,y-hh*1.45,ww-8,hh*1.45,6,door); continue
            a.rect(X-7,Y-7,ww+14,hh+14,tr); a.rect(X,Y,ww/2-3,hh,win); a.rect(X+ww/2+3,Y,ww/2-3,hh,win)
def fence(a,y,h=110,c='#FFFFFF',d='#DCE6EE'):
    for i in range(9): x=i*118-10; a.poly([(x,y),(x+40,y-46),(x+80,y),(x+80,y+h),(x,y+h)],c)
    a.rect(0,y+h*.3,W,24,d); a.rect(0,y+h*.7,W,24,d)
def boat(a,x,y,k,c='#C8553D',s1='#FFFFFF',s2='#FFD166'):
    a.rect(x-9,y-330*k,18,330*k,'#7A4A2E'); a.poly([(x+14*k,y-320*k),(x+14*k,y-40*k),(x+175*k,y-40*k)],s1); a.poly([(x-14*k,y-280*k),(x-14*k,y-40*k),(x-140*k,y-40*k)],s2); a.poly([(x-190*k,y-22*k),(x+210*k,y-22*k),(x+150*k,y+60*k),(x-130*k,y+60*k)],c); a.poly([(x-190*k,y-22*k),(x+210*k,y-22*k),(x+190*k,y+6*k),(x-172*k,y+6*k)],'#FFFFFF')
def waves(a,y,cs,h=70,amp=11,per=300):
    for i,c in enumerate(cs): a.wave(y+i*h,0 if i==0 else amp,per-i*8,i*.41,c)
# ---------------------------------------------------------------- mandalas
def rosette(a,cx,cy,spec,sq=1):
    """spec, outside in: ('d',R,c) disc; ('p',n,L,B,(colours),turn,r0) petals; ('o',n,d,r,(colours),turn) dots; ('t',n,R0,R1,(colours),turn) triangles; ('l',n,L,B,c1,c2,turn) split leaves; ('a',n,d,r,(c outer,c inner),turn) scallops; ('s',n,R,inn,c,turn) star"""
    for q in spec:
        k=q[0]
        if k=='d': a.el(cx,cy,q[1],q[1],q[2])
        elif k=='p': ring(a,cx,cy,q[1],q[2],q[3],q[4],q[5] if len(q)>5 else 0,1.0,q[6] if len(q)>6 else 0)
        elif k=='o': [a.el(cx+q[2]*cos(2*pi*(i+(q[5] if len(q)>5 else 0))/q[1]),cy+q[2]*sin(2*pi*(i+(q[5] if len(q)>5 else 0))/q[1]),q[3],q[3],q[4][i%len(q[4])]) for i in range(q[1])]
        elif k=='t':
            for i in range(q[1]): f=2*pi*(i+(q[5] if len(q)>5 else 0))/q[1]; h=pi/q[1]*.96; a.poly([(cx+q[2]*cos(f-h),cy+q[2]*sin(f-h)),(cx+q[3]*cos(f),cy+q[3]*sin(f)),(cx+q[2]*cos(f+h),cy+q[2]*sin(f+h))],q[4][i%len(q[4])])
        elif k=='l': [a.leaf(cx,cy,q[2],q[3],(q[6] if len(q)>6 else 0)+i*360/q[1],q[4],q[5],.6) for i in range(q[1])]
        elif k=='a':
            for i in range(q[1]): f=2*pi*(i+(q[5] if len(q)>5 else 0))/q[1]; x,y=cx+q[2]*cos(f),cy+q[2]*sin(f); a.el(x,y,q[3],q[3],q[4][0]); a.el(x,y,q[3]*.58,q[3]*.58,q[4][1])
        elif k=='s': star(a,cx,cy,q[2],q[4],q[1],q[3],q[5] if len(q)>5 else 0)
        elif k=='w':
            for i in range(q[1]):
                u,v=2*pi*i/q[1],2*pi*(i+1)/q[1]; a.poly([(cx+q[3]*cos(u+(v-u)*t/5),cy+q[3]*sin(u+(v-u)*t/5)) for t in range(6)]+[(cx+q[2]*cos(v-(v-u)*t/5),cy+q[2]*sin(v-(v-u)*t/5)) for t in range(6)],q[4][i%len(q[4])])
def pic(id,theme,level,names,f,r=None):
    "register one picture. names = en|el|de|fr|es|it|pt|nl"
    t=names.split('|'); assert len(t)==8,(id,len(t)); assert id not in JOBS,id
    JOBS[id]=(f,dict(id=id,theme=theme,t=t,level=level,pack=PACK[0]),r or {1:11,2:8.5,3:7.5}[level])
PACK=[0]
def P_(f):
    "wrap a drawing: P_(lambda a:(...)) makes a new sheet, draws and returns it"
    def g(): a=A(); f(a); return a
    return g
