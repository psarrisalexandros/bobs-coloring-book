"""Pictures 41 to 140, third part: sea, food, patterns, home, travel, seasons."""
PACK[0]=1
def reef(L,kind='sea',ex=None,bub=8,seed=1):
    def f(a):
        seabed(a,kind); [weed(a,x,1180,h,24,'#3E9E6A','#8CD6A4',x%7) for x,h in((70,430),(930,380))]; bubbles(a,seed,bub,'#DDF4F8' if kind=='sea' else '#8FC4DE',700)
        for q in L: fish(a,*q)
        ex and ex(a)
    return P_(f)
pic('clownfish','sea',1,'Clownfish|Ψαράκι κλόουν|Clownfisch|Poisson-clown|Pez payaso|Pesce pagliaccio|Peixe-palhaço|Clownvis',reef([(520,520,1.9,1,'#F6872B','#FFFFFF','#D9661A',2)],'sea',lambda a:([pet(a,500+x,1210,330-abs(x)*.35,34,-90+x*.16,('#F2A0B5','#E0628A')[i%2],1.6) for i,x in enumerate(range(-260,261,52))]),6))
pic('reef','sea',2,'Coral reef|Κοραλλιογενής ύφαλος|Korallenriff|Récif de corail|Arrecife de coral|Barriera corallina|Recife de coral|Koraalrif',reef([(300,300,1.05,1,'#FFD166','#5E4FA2','#F6A623',2),(720,450,1.1,-1,'#5E8FD6','#FFD166','#2F5FA8',1),(330,640,1.0,1,'#F2788C','#FFFFFF','#C8476B',3),(720,800,.9,-1,'#FF9F43','#FFFFFF','#E4672A',2)],'sea',lambda a:(coral(a,220,1180,.95,'#F2788C','#C8476B'),coral(a,520,1210,.8,'#F6A623','#D9722B'),coral(a,790,1180,.95,'#9B7FD4','#6F4FB0'),star(a,380,1200,46,'#E4672A',inn=.5)),9,4))
def dolph(a):
    sky(a,'day',470); sun(a,190,180,80); a.cloud(790,140,1); waves(a,640,('#7CC4DE','#4FA9C4','#3E94BC','#2F7FA8','#256A92'),120,16,360)
    def d(x,y,k,s,t):
        r=rad_(t); P=lambda *q:[(x+k*s*(u*cos(r)-v*sin(r)),y+k*(u*sin(r)+v*cos(r))) for u,v in q]
        a.curve(P((-250,120),(-330,90),(-390,120),(-350,170),(-370,240),(-300,210),(-240,170)),'#3F6F9A'); a.curve(P((-30,-85),(-20,-170),(30,-190),(50,-90)),'#3F6F9A')
        a.curve(P((290,20),(200,-50),(100,-95),(-40,-95),(-170,-10),(-260,120),(-250,170),(-120,110),(60,90),(200,70),(290,45)),'#5F9ACB'); a.curve(P((286,40),(200,52),(80,60),(-60,90),(-120,110),(60,100),(200,76)),'#E9F3FA')
        a.curve(P((60,60),(20,150),(-40,190),(-20,110),(10,60)),'#3F6F9A'); a.el(*P((180,-5))[0],14*k+2,15*k+2,'#1D2338')
    d(560,430,1.1,1,-22); d(640,860,.75,1,-12)
    [a.curve([(x,y),(x+20,y-50),(x+44,y-20),(x+70,y-60),(x+92,y)],'#FFFFFF') for x,y in((330,1010),(90,760),(840,1000))]
    fish(a,250,1130,.6,1,'#FFD166','#FFFFFF','#F6A623',1); fish(a,790,1150,.62,-1,'#F2788C','#FFFFFF','#C8476B',1)
pic('dolphins','sea',1,'Dolphins|Δελφίνια|Delfine|Dauphins|Delfines|Delfini|Golfinhos|Dolfijnen',P_(dolph),9.5)
def jelly(a):
    sky(a,'deep',1250); bubbles(a,9,9,'#5F9AC4',1200)
    def j(x,y,k,c,d,e):
        for i in range(7):
            X=x+(-105+i*35)*k; P=[(X+16*k*sin(t*.9+i),y+t*48*k) for t in range(int(8+(i%3)*2))]; stem(a,P,17,(c,d)[i%2])
        for i in range(3): X=x+(-50+i*50)*k; stem(a,[(X+26*k*sin(t*.8+i*2),y+t*36*k) for t in range(8)],34*k,e)
        a.poly([(x-150*k*cos(pi*t/24),y-150*k*sin(pi*t/24)) for t in range(25)]+[(x+150*k-300*k*(t/24),y+(16 if (t//2)%2 else 2)*k+14*k) for t in range(25)],c); a.poly([(x-104*k*cos(pi*t/24),y-14-104*k*sin(pi*t/24)) for t in range(25)],d)
        [a.el(x+u*k,y+v*k,r*k,r*k*.8,e) for u,v,r in((-45,-50,20),(0,-78,22),(48,-48,20),(4,-34,14))]
    j(330,360,1.15,'#E88FC0','#F7C6E0','#FFF1F8'); j(720,640,1.0,'#A987DC','#D3C3F2','#F3ECFC'); j(300,980,.62,'#5FC9C4','#B0EAE4','#E9FBF9'); j(780,130,.55,'#F6A66A','#FFD9B8','#FFF6EC')
pic('jellyfish','sea',2,'Jellyfish|Μέδουσες|Quallen|Méduses|Medusas|Meduse|Medusas|Kwallen',P_(jelly))
def crab(a):
    ground(a,'beach'); R_,D='#E4573F','#B93A28'
    for s in(1,-1):
        for i in range(3): stem(a,arc(500+s*170,860+i*40,500+s*(360-i*24),960+i*70,s*-40),30,D)
        stem(a,arc(500+s*190,790,500+s*330,640,s*50),40,D); a.curve(mir(s,((300,640),(260,520),(310,420),(380,440),(350,530),(420,470),(450,540),(420,640),(350,680))),R_)
        a.rr(500+s*70-14,560,28,140,10,D); a.el(500+s*70,555,48,50,'#FFFFFF'); a.el(500+s*66,560,26,30,'#1D2338')
    a.curve([(500,670),(660,690),(740,800),(690,930),(500,970),(310,930),(260,800),(340,690)],R_); a.curve([(500,700),(600,710),(640,750),(500,770),(360,750),(400,710)],'#F58A74')
    a.curve([(410,850),(500,875),(590,850),(570,910),(500,930),(430,910)],'#7A2B22'); [a.el(500+s*170,850,36,24,'#F7A08C') for s in(1,-1)]
    star(a,140,1120,70,'#F6A623',inn=.5); star(a,140,1120,36,'#FFE08A',inn=.55)
    for i in range(5): pet(a,840,1190,130,30,-150+i*30,('#F2A0B5','#FFD3DE')[i%2],.8)
    a.el(840,1188,30,20,'#E0628A')
pic('crab','sea',1,'Crab on the sand|Καβούρι στην άμμο|Krabbe am Strand|Crabe sur le sable|Cangrejo en la arena|Granchio sulla sabbia|Caranguejo na areia|Krab op het strand',P_(crab))
def shells(a):
    a.rect(0,0,W,H,'#F6E3B8'); a.wave(180,24,520,.2,'#F3D9A2',W*2); a.wave(700,24,620,.6,'#EFCF92')
    a.curve([(-60,-60),(1060,-60),(1060,190),(820,150),(560,230),(300,160),(-60,240)],'#7CC4DE'); a.curve([(-60,240),(300,160),(560,230),(820,150),(1060,190),(1060,250),(820,212),(560,290),(300,222),(-60,300)],'#FFFFFF')
    def scal(x,y,k,c,d,t=0,n=9):
        for i in range(n): u=-90+t+(i-(n-1)/2)*150/n; pet(a,x+0,y,200*k,24*k,u,(c,d)[i%2],2.2)
        r=rad_(t+90); a.el(x+12*k*cos(r),y+12*k*sin(r),44*k,30*k,c)
    scal(270,620,1.25,'#F2A0B5','#FFD3DE',-10); scal(740,1130,1.2,'#F6B26B','#FFE0B8',12); scal(180,1150,.8,'#9B7FD4','#D3C3F2',-20,7)
    # spiral shell
    for i in range(9): r=150-i*15; t=i*.62; a.el(700+60*cos(t)*(1-i/12),560+52*sin(t)*(1-i/12),r,r*.86,('#E8955C','#FFE3C6')[i%2])
    # turret
    for i in range(7): w=84-i*11; y=1000-i*46; a.poly([(430-w,y),(430+w,y-14),(430+w-9,y-60),(430-w+9,y-46)],('#5FA89A','#BFE3D8')[i%2])
    star(a,850,800,100,'#E4672A',inn=.48,o=.2); star(a,850,800,58,'#FFB27A',inn=.5,o=.2); star(a,530,440,66,'#F6C95C',inn=.5)
    [a.el(x,y,r,r*.8,'#FFFDF5') for x,y,r in((80,420,24),(560,860,20),(90,800,26),(920,420,24),(440,1200,24),(560,1180,17),(330,860,20))]
pic('shells','sea',3,'Seashells|Κοχύλια|Muscheln|Coquillages|Conchas|Conchiglie|Conchas|Schelpen',P_(shells))
pic('regatta','sea',2,'Sailing race|Ιστιοπλοΐα|Segelregatta|Régate|Regata|Regata|Regata|Zeilwedstrijd',P_(lambda a:(rays(a,500,520,18,(200,400,640,1000),(('#FFF5D0','#FFE9A8'),('#FFE0A8','#FFD08F'),('#BFE3F2','#A5D8F2'),('#8CCDF0','#7CC0E6')),.5),a.el(500,520,95,95,'#FFC24D'),waves(a,640,('#3E94BC','#5FB0D4','#3E94BC','#2F7FA8','#256A92'),110,14,300),[boat(a,x,y,k,c,s1,s2) for x,y,k,c,s1,s2 in((200,740,.75,'#2F6DA8','#E4473A','#FFFFFF'),(790,760,.8,'#C8433A','#FFFFFF','#F6A623'),(480,980,1.45,'#2F9C95','#FFD166','#F2788C'))],gulls(a,((260,250,.9),(760,200,1))),[a.poly([(x-70,y),(x,y-14),(x+70,y),(x,y+14)],'#BFE3F2') for x,y in((150,1120),(820,1130),(420,1180),(660,1210))])))
def mermaidless(a):
    seabed(a,'sea'); [weed(a,x,1180,h,24,'#3E9E6A','#8CD6A4',x%5) for x,h in((60,500),(150,340),(940,460),(850,300))]
    a.poly([(270,900),(730,900),(720,1150),(280,1150)],'#A9683C'); [a.rect(275+i*0,920+i*62,450,18,'#7A4A2E') for i in range(4)]; [a.rect(x,895,34,258,'#F6C95C') for x in(300,483,666)]
    a.el(500,890,205,60,'#FFD25E'); [a.el(300+i*50+(i%2)*6,872-24*sin((i+.5)*pi/9),30,30,('#FFE08A','#F6B72F')[i%2]) for i in range(9)]; [a.poly([(x,y-34),(x+30,y-8),(x,y+34),(x-30,y-8)],c) for x,y,c in((400,820,'#E4405F'),(520,800,'#2FA7B8'),(610,830,'#9B5FC0'))]
    a.curve([(260,900),(260,720),(330,640),(670,640),(740,720),(740,900),(700,790),(640,760),(360,760),(300,790)],'#8A5232'); a.curve([(300,700),(350,670),(650,670),(700,700),(640,720),(360,720)],'#A9683C')
    fish(a,250,350,1.1,1,'#FFD166','#E4672A','#F6A623',2); fish(a,760,430,1,-1,'#F2788C','#FFFFFF','#C8476B',1); fish(a,420,560,.6,1,'#5E8FD6','#FFD166','#2F5FA8',1); bubbles(a,3,7,y1=600); star(a,170,1210,44,'#E4672A',inn=.5)
pic('treasure','sea',2,'Sunken treasure|Βυθισμένος θησαυρός|Versunkener Schatz|Trésor englouti|Tesoro hundido|Tesoro sommerso|Tesouro afundado|Gezonken schat',P_(mermaidless))
def nightsea(a):
    sky(a,'night',620); a.el(500,400,230,230,'#3F5296'); a.el(500,400,160,160,'#FFF0C2'); [a.el(x,y,r,r,'#F2DC9A') for x,y,r in((450,350,30),(550,430,38),(470,470,20))]; stars(a,14,9,560,22,av=[(500,400,270),(640,560,120)])
    waves(a,620,('#2F4F8A','#3F66A8','#2F4F8A','#274476','#1E3763','#172B50'),105,13,320); [a.poly([(500-w,y),(500,y-10),(500+w,y),(500,y+10)],'#FFE9A8') for w,y in((150,660),(110,710),(170,770),(90,1050),(140,1120))]
    a.poly([(250,860),(750,860),(690,960),(310,960)],'#C8433A'); a.poly([(250,860),(750,860),(738,884),(264,884)],'#FFFFFF'); a.rr(390,770,150,92,14,'#FFFFFF'); [a.rect(405+i*64,790,46,40,'#FFD166') for i in(0,1)]; a.rect(600,560,18,300,'#7A4A2E'); a.poly([(592,580),(592,830),(560,860),(540,740)],'#F2D9A8'); a.poly([(626,580),(730,850),(626,850)],'#F6B26B'); a.rect(430,700,50,72,'#2F6DA8'); [a.el(330+i*60,915,16,16,'#FFD166') for i in range(3)]
pic('moonboat','sea',2,'Moonlight boat|Βάρκα στο φεγγαρόφωτο|Boot im Mondschein|Bateau au clair de lune|Barca a la luz de la luna|Barca al chiaro di luna|Barco ao luar|Boot in het maanlicht',P_(nightsea))
def ray_(a):
    seabed(a,'deep'); bubbles(a,6,9,'#8FC4DE',1000)
    for s in(1,-1):
        a.curve(mir(s,((0,250),(110,290),(260,420),(450,560),(380,600),(230,640),(100,760),(0,800))),'#4F6FA8'); a.curve(mir(s,((60,330),(200,430),(340,540),(200,590),(80,690))),'#7F9ACB')
        a.curve(mir(s,((30,250),(70,180),(110,190),(90,260),(60,290))),'#4F6FA8')
        for x,y,r in((90,420,20),(150,480,24),(220,530,22),(110,560,20),(70,650,18),(160,590,18)): a.el(500+s*x,y,r,r*.85,'#DCE8F7')
        a.el(500+s*52,310,15,17,'#FFFFFF')
    stem(a,arc(500,790,560,1100,40),20,'#4F6FA8'); fish(a,190,250,.75,1,'#FFD166','#E4672A','#F6A623',2); fish(a,820,900,.8,-1,'#F2788C','#FFFFFF','#C8476B',2); fish(a,220,930,.7,1,'#5FC9C4','#FFFFFF','#2F9C95',1); coral(a,140,1190,.8,'#F2788C','#C8476B'); coral(a,850,1190,.85,'#F6A623','#D9722B')
pic('manta','sea',2,'Manta ray|Σαλάχι μάντα|Mantarochen|Raie manta|Mantarraya|Manta|Jamanta|Mantarog',P_(ray_))
# ---- food
def icecream(a):
    room(a,'dots','#D6F0EE','#FFFFFF','#F2A0B5','#FFFFFF',1010)
    a.poly([(350,700),(650,700),(500,1190)],'#E8A95C'); 
    for i in range(1,6): a.poly([(350+i*50-8,700),(350+i*50+8,700),(500+(350+i*50-500)*.0+(i-3)*8,1150),(500+(i-3)*8-9,1150)],'#C98338') if i in(2,3,4) else None
    a.rect(330,680,340,44,'#C98338')
    for x,y,r,c,d in((400,590,125,'#F7A8C4','#FBD3E0'),(600,590,125,'#A9DDB6','#D3F0DA'),(500,420,135,'#FFF1CF','#FFFFFF')): a.el(x,y,r,r,c); a.el(x-r*.35,y-r*.4,r*.28,r*.2,d,-30)
    a.curve([(385,400),(400,310),(500,275),(600,310),(615,400),(580,450),(555,400),(520,470),(480,400),(440,450)],'#8A4B2A'); a.el(500,250,48,48,'#D8332B'); stem(a,arc(500,215,570,130,-16),18,'#4F9E58'); a.rr(640,250,40,240,14,'#C98338'); 
    for i,(x,y) in enumerate(((430,350),(480,320),(540,330),(575,370),(500,380))): a.rr(x-22,y-9,44,20,9,('#FFD166','#F2788C','#7EC3EA')[i%3])
pic('icecream','food',1,'Ice cream|Παγωτό|Eis|Glace|Helado|Gelato|Gelado|IJsje',P_(icecream),9)
def cupcakes(a):
    room(a,'stripes','#FDE9EE','#FBD6DF','#FFFFFF','#F2A0B5',980)
    def cup(x,y,k,w1,w2,c,d,e,t):
        for i in range(7): u=lambda j,q:x+(-1+2*j/7)*(150-q*34)*k; a.poly([(u(i,0),y),(u(i+1,0),y),(u(i+1,1),y+190*k),(u(i,1),y+190*k)],(w1,w2)[i%2])
        for v,r,h,q in((0,180,62,c),(-70,145,60,d),(-135,102,54,c),(-190,60,46,d)): a.el(x,y+v*k,r*k,h*k,q)
        for u,v in((-110,-6),(-40,16),(50,10),(120,-10),(-70,-74),(20,-60),(86,-80),(-30,-138),(44,-142)): a.rr(x+u*k-16,y+v*k-9,32,18,8,e[int(u*v)%len(e)])
        heart(a,x,y-245*k,.95*k,'#E4405F') if t=='h' else a.el(x,y-240*k,34*k,34*k,'#D8332B') if t=='c' else star(a,x,y-245*k,50*k,'#FFD166',inn=.5)
    a.rect(40,738,920,34,'#C98A55'); cup(290,560,.95,'#5B9BD5','#3F78B5','#F7A8C4','#FBD3E0',('#FFFFFF','#FFD166','#7EC3EA'),'c'); cup(720,560,.95,'#9B7FD4','#7A5AB8','#FFE9A8','#FFF6DC',('#E4405F','#7EC3EA','#6DB35F'),'h'); cup(500,980,1.05,'#F6A623','#DB7F0E','#8FD9D1','#C4EFEA',('#FFFFFF','#E4405F','#FFD166'),'s')
pic('cupcakes','food',2,'Cupcakes|Κεκάκια|Cupcakes|Petits gâteaux|Magdalenas|Dolcetti|Queques|Cupcakes',P_(cupcakes))
def pizza(a):
    a.rect(0,0,W,H,'#E8F0E4'); [a.rect(i*200,0,100,H,'#CFE0C8') for i in range(5)]; [a.rect(0,j*200+50,W,60,'#B9D1B0') for j in range(6)]
    a.el(500,625,470,470,'#B97F4E'); a.el(500,625,430,430,'#E0A050'); a.el(500,625,380,380,'#D8432B'); a.el(500,625,365,365,'#FFD97A')
    for i in range(4): t=i*pi/4+.2; stem(a,[(500-365*cos(t),625-365*sin(t)),(500+365*cos(t),625+365*sin(t))],17,'#E8A94F')
    for r,n,o in((250,8,.59),(120,4,.98)):
        for i in range(n): t=2*pi*i/n+o; x,y=500+r*cos(t),625+r*sin(t); a.el(x,y,50,50,'#B92F2B'); [a.el(x+u,y+v,11,11,'#E86A5A') for u,v in((-18,-14),(16,-16),(0,18))]
    for i in range(8): t=2*pi*i/8+.2+.2; a.leaf(500+185*cos(t),625+185*sin(t),74,20,t*57+90,'#6DB35F','#3E8E50'); a.el(500+325*cos(t+.1),625+325*sin(t+.1),24,24,'#4A4A52'); a.el(500+325*cos(t+.1),625+325*sin(t+.1),10,10,'#FFD97A')
    [a.el(x,y,62,62,'#E4473A') or a.leaf(x,y-50,60,18,t,'#6DB35F','#3E8E50') for x,y,t in((100,110,-60),(900,1140,-120))]; [a.leaf(x,y,130,36,t,'#6DB35F','#3E8E50') for x,y,t in((880,120,150),(860,60,110),(110,1160,-30),(60,1190,-75))]
pic('pizza','food',2,'Pizza|Πίτσα|Pizza|Pizza|Pizza|Pizza|Piza|Pizza',P_(pizza))
def breakfast(a):
    room(a,'circle','#FFEFC9','#FFF8E4','#8FC3E8','#FFFFFF',640); a.el(420,900,330,220,'#FFFFFF'); a.el(420,895,260,165,'#E3EEF6')
    for i in range(4): a.el(420,900-i*44,200-i*6,64,'#C98338'); a.el(420,884-i*44,200-i*6,60,'#F2C27A')
    a.curve([(290,740),(420,700),(560,745),(590,800),(560,860),(530,800),(480,830),(440,900),(400,820),(340,840),(290,790)],'#B5652B'); a.poly([(370,700),(460,690),(480,740),(385,752)],'#FFF1A8')
    [a.el(x,y,30,30,c) for x,y,c in((230,980,'#5E4FA2'),(290,1010,'#E4405F'),(560,1010,'#5E4FA2'),(620,970,'#E4405F'),(500,1030,'#5E4FA2'))]
    a.poly([(700,560),(900,560),(875,860),(725,860)],'#F6A623'); a.poly([(692,520),(908,520),(904,575),(696,575)],'#BFE3F2'); a.el(860,500,60,60,'#F6872B'); a.el(860,500,44,44,'#FFC27A'); stem(a,[(760,600),(720,400)],18,'#E4473A')
    a.poly([(700,980)]+[(820+120*cos(pi-t*pi/20),980+150*sin(pi-t*pi/20)) for t in range(21)],'#C8476B'); a.el(820,980,120,32,'#F2A0B5'); a.el(820,982,94,21,'#6B4129'); stem(a,smooth([(930,1000),(990,1000),(985,1070),(910,1085)])[:14*3+1],24,'#C8476B'); stem(a,[(80,760),(80,1080)],22,'#A9B4C4'); a.el(80,740,34,52,'#A9B4C4')
    sun(a,190,190,95); a.cloud(680,170,1)
pic('pancakes','food',1,'Pancake breakfast|Πρωινό με τηγανίτες|Frühstück mit Pfannkuchen|Petit déjeuner aux crêpes|Desayuno con tortitas|Colazione con pancake|Pequeno-almoço com panquecas|Ontbijt met pannenkoeken',P_(breakfast),9)
def veg(a):
    a.rect(0,0,W,H,'#F3E3C6'); [a.rect(0,i*160,W,14 if 0 else 20,'#E3CCA2') for i in range(1,8)]
    [a.leaf(230+i*14,560,250,38,-120+i*16,'#6DB35F','#3E8E50') for i in range(5)]; [a.curve([(170+i*70,560),(235+i*70,545),(250+i*70,620),(215+i*70,800),(180+i*70,800)],'#F6872B') for i in(0,1)]
    a.el(480,560,130,135,'#7F4FA8'); a.el(440,510,36,52,'#A987DC',20); star(a,480,440,70,'#4F9E58',inn=.4); stem(a,[(480,440),(490,370)],24,'#3E8E50')
    a.el(690,620,120,110,'#E4473A'); a.el(650,585,30,38,'#F58A74',20); star(a,690,520,64,'#4F9E58',inn=.4)
    for x,y,r in((760,440,66),(830,480,66),(880,410,60),(810,390,62),(850,340,50)): a.el(x,y,r,r,('#5BAA57','#7CC46E')[int(x/10)%2])
    a.rr(790,520,70,130,18,'#B5DE93')
    a.curve([(300,700),(420,660),(560,690),(600,760),(560,820),(420,830),(300,800),(260,750)],'#FFD23F'); [stem(a,arc(300,720+i*30,570,715+i*30,-18),17,'#F2B200') for i in(0,2)]
    a.el(170,720,85,80,'#C8476B'); a.el(170,720,56,52,'#F2A0B5'); a.el(170,720,28,26,'#FBD6DF'); a.el(720,740,85,60,'#8A6B3F'); a.el(690,725,14,11,'#6B4F2A'); a.el(750,745,14,11,'#6B4F2A')
    a.poly([(90,760),(910,760),(860,1140),(140,1140)],'#B97F4E'); [a.poly([(98+i*8,790+i*118),(902-i*8,790+i*118),(884-i*8,880+i*118),(116+i*8,880+i*118)],'#D9A05A') for i in range(3)]
    a.poly([(90,760),(910,760),(902,800),(98,800)],'#A9683C'); [a.leaf(x,1220,110,26,t,'#6DB35F','#3E8E50') for x,t in((60,-30),(180,-150),(880,-40),(960,-140))]
pic('veggies','food',2,'Vegetable crate|Τελάρο με λαχανικά|Gemüsekiste|Cagette de légumes|Caja de verduras|Cassetta di verdure|Caixa de legumes|Groentekrat',P_(veg))
def sushi(a):
    a.rect(0,0,W,H,'#D8433B'); [a.el(x,y,90,90,'#C0352F') or a.el(x,y,58,58,'#D8433B') for x in(100,300,500,700,900) for y in(80,1180)]
    a.rr(70,220,860,820,50,'#5A3A2A'); a.rr(100,250,800,760,36,'#7A5238')
    def maki(x,y,c,d): a.el(x,y,92,92,'#2B3B34'); a.el(x,y,76,76,'#FFFFFF'); a.el(x,y,40,40,c); a.el(x+(12 if d else 0),y-8,17,17,d or c)
    [maki(210+i*145 if i<5 else 0,380,('#F6872B','#8CCB74','#E4473A','#FFD166','#F2788C')[i],('#8CCB74','#FFF1C2','#FFFFFF','#8CCB74','#FFF1C2')[i]) for i in range(5)]
    for i,(c,d) in enumerate((('#F6872B','#FFC49A'),('#E4473A','#F9A79C'),('#FFD166','#FFF0B5'))):
        x=240+i*260; a.rr(x-105,640,210,100,46,'#FFFFFF'); a.curve([(x-125,650),(x-90,570),(x+90,570),(x+125,650),(x+90,690),(x-90,690)],c); [a.curve([(x+u-14,582),(x+u+14,582),(x+u+2,680),(x+u-26,680)],d) for u in(-55,10,72)]
        if i==2: a.rect(x-20,565,40,172,'#2B3B34')
    a.el(250,890,85,60,'#8CCB74'); a.el(250,880,50,30,'#B5E39A'); [a.leaf(430,930,130-abs(i)*12,26,-90+i*30,'#F7B8C4','#F2A0B5') for i in(-2,-1,0,1,2)]; a.el(680,890,110,76,'#FFFFFF'); a.el(680,885,82,52,'#4A2A1E')
    stem(a,[(80,1110),(900,1070)],22,'#F2D27A'); stem(a,[(90,1160),(910,1130)],22,'#F2D27A'); [daisy(a,x,y,46,'#F7A8C4','#FFE08A') for x,y in((150,140),(860,150),(500,120))]
pic('sushi','food',3,'Sushi|Σούσι|Sushi|Sushi|Sushi|Sushi|Sushi|Sushi',P_(sushi))
def pie(a):
    room(a,'window','#F9E3C9','#BFE3F2','#C98A55','#FFFFFF',830); sun(a,340,200,60); a.el(500,1080,430,120,'#FFFFFF'); a.el(500,1068,370,92,'#8FC3E8'); a.poly([(160,900),(840,900),(740,1090),(260,1090)],'#D9774F'); [a.poly([(x,905),(x+34,905),(500+(x-500)*.75+30,1085),(500+(x-500)*.75,1085)],'#B4553F') for x in range(200,820,85)]
    a.el(500,890,370,130,'#E0A050'); a.el(500,885,310,98,'#C8332B')
    for i in(-2,-1,0,1,2): w=310*math.sqrt(1-(i*.36)**2); a.poly([(500-w,885+i*35-12),(500+w,885+i*35-12),(500+w,885+i*35+12),(500-w,885+i*35+12)],'#F2C27A')
    for i in(-2,-1,0,1,2): h=98*math.sqrt(1-(i*.36)**2); a.poly([(500+i*112-17,885-h),(500+i*112+17,885-h),(500+i*112+17,885+h),(500+i*112-17,885+h)],'#F7D79A')
    for i in range(18): t=2*pi*i/18; a.el(500+345*cos(t),889+116*sin(t),36,24,('#F2C27A','#E0A050')[i%2])
    [a.curve([(x,760),(x+26,700),(x-10,640),(x+18,580),(x+40,640),(x+12,700),(x+42,752)],'#FFFFFF') for x in(400,480,560)]; [a.el(x,y,62,58,'#E4473A') or a.leaf(x,y-46,60,18,-50,'#6DB35F','#3E8E50') for x,y in((90,880),(920,890),(110,1170),(900,1180))]
pic('pie','food',2,'Homemade pie|Σπιτική πίτα|Hausgemachter Kuchen|Tarte maison|Tarta casera|Crostata fatta in casa|Tarte caseira|Zelfgebakken taart',P_(pie))
def candy(a):
    a.rect(0,0,W,H,'#FFE3EC'); [a.el(x*200+(y%2)*100,y*170+60,40,40,'#FFF3F7') for x in range(6) for y in range(8)]
    for x,y,R,cs in((280,340,190,('#E4405F','#FFFFFF')),(720,300,175,('#7EC3EA','#FFFFFF','#FFD166')),(500,640,185,('#9B7FD4','#FFD166','#8FD9D1'))):
        stem(a,[(x,y),(x,1130)],24,'#FFFFFF'); n=12
        for i in range(n):
            T=[j/12 for j in range(13)]; t=2*pi*i/n; a.poly([(x+R*q*cos(t+q*1.1),y+R*q*sin(t+q*1.1)) for q in T]+[(x+R*cos(t+1.1+2*pi/n*j/4),y+R*sin(t+1.1+2*pi/n*j/4)) for j in range(5)]+[(x+R*q*cos(t+2*pi/n+q*1.1),y+R*q*sin(t+2*pi/n+q*1.1)) for q in reversed(T)],cs[i%len(cs)])
    a.rr(190,860,620,330,60,'#BFE3EA'); a.rr(215,900,570,270,46,'#E6F6F8')
    R=random.Random(2); P=[]
    for _ in range(4000):
        p=(R.uniform(265,735),R.uniform(945,1125))
        if all(math.dist(p,q)>74 for q in P): P.append(p)
    for i,(x,y) in enumerate(P): 
        c=('#E4405F','#FFD166','#6DB35F','#7EC3EA','#F6A623','#9B7FD4')[i%6]
        if i%3==0: [a.poly([(x,y),(x+s*52,y-24),(x+s*52,y+24)],c) for s in(1,-1)]
        a.el(x,y,30,30,c); a.el(x-8,y-8,10,10,'#FFFFFF')
    a.rr(170,820,660,60,20,'#F2788C'); a.curve([(500,850),(400,790),(330,830),(400,890)],'#E4405F'); a.curve([(500,850),(600,790),(670,830),(600,890)],'#E4405F'); a.el(500,850,34,34,'#C42848')
pic('candy','food',3,'Candy jar|Βάζο με καραμέλες|Bonbonglas|Bocal de bonbons|Tarro de caramelos|Barattolo di caramelle|Frasco de doces|Snoeppot',P_(candy))
# ---- patterns
def mand(bg,spec,corner=None,ce=(500,625)):
    def f(a):
        a.rect(0,0,W,H,bg)
        if corner: [rosette(a,x,y,corner) for x,y in((0,0),(W,0),(0,H),(W,H))]
        rosette(a,ce[0],ce[1],spec)
    return P_(f)
pic('mandala_sun','patterns',1,'Sun mandala|Μάνταλα του ήλιου|Sonnen-Mandala|Mandala soleil|Mandala del sol|Mandala del sole|Mandala do sol|Zonnemandala',mand('#CDE9F5',[('t',16,300,470,('#F6A623','#FFD23F')),('d',330,'#E4672A'),('p',12,320,60,('#FFD166','#FFF0B5')),('d',150,'#E4473A'),('p',8,140,40,('#FFE08A',)),('d',52,'#F6872B')],[('d',170,'#8CCDF0'),('d',100,'#FFFFFF')]))
pic('mandala_sea','patterns',2,'Sea mandala|Μάνταλα της θάλασσας|Meeres-Mandala|Mandala marin|Mandala marino|Mandala marino|Mandala do mar|Zeemandala',mand('#E6F6F8',[('d',485,'#2F6DA8'),('a',16,430,52,('#7EC3EA','#FFFFFF')),('d',385,'#4FA9C4'),('p',16,380,58,('#BFE8E0','#FFFFFF')),('d',235,'#1F5F8A'),('o',12,200,24,('#F6C95C','#F2788C')),('p',12,175,38,('#5FC9C4','#A9E8E0')),('d',75,'#F6C95C'),('s',6,70,.5,'#E4672A')],[('d',210,'#7EC3EA'),('p',12,200,40,('#FFFFFF','#BFE3F2')),('d',80,'#F2788C')]))
pic('mandala_forest','patterns',2,'Leaf mandala|Μάνταλα με φύλλα|Blätter-Mandala|Mandala de feuilles|Mandala de hojas|Mandala di foglie|Mandala de folhas|Bladmandala',mand('#F6F1DE',[('l',12,480,62,'#8CCB74','#4F9E58'),('l',12,400,58,'#F6C95C','#E0A030',15),('d',250,'#3E7A5C'),('l',8,240,52,'#BFE8A8','#6DB35F'),('d',110,'#C8693A'),('o',8,82,19,('#FFE08A',)),('d',48,'#FFF1D6')],[('d',190,'#DCE8C4'),('l',12,180,34,'#6DB35F','#3E8E50',15),('d',56,'#F6A623')]))
pic('mandala_night','patterns',3,'Star mandala|Μάνταλα με αστέρια|Sternen-Mandala|Mandala d’étoiles|Mandala de estrellas|Mandala di stelle|Mandala de estrelas|Sterrenmandala',mand('#1E2A5A',[('d',488,'#F6C95C'),('d',470,'#2B3B78'),('t',24,410,462,('#FFE08A','#F2A0B5')),('w',24,330,405,('#5E6FB0','#7F8FD0','#4A5A9A')),('d',330,'#1E2A5A'),('s',12,325,.62,'#8A62C8'),('s',12,270,.62,'#C9B3EE',pi/12),('d',170,'#F6C95C'),('w',12,95,158,('#E4672A','#F6A623')),('s',8,92,.55,'#FFF6DC'),('d',34,'#E4405F')],[('d',215,'#3F5296'),('s',12,205,.7,'#FFE08A'),('d',125,'#2B3B78'),('s',8,115,.5,'#F2A0B5'),('d',36,'#FFFFFF')]))
pic('mandala_lace','patterns',3,'Lace mandala|Μάνταλα δαντέλα|Spitzen-Mandala|Mandala de dentelle|Mandala de encaje|Mandala di pizzo|Mandala de renda|Kanten mandala',mand('#F9D9E2',[('a',20,425,62,('#FFFFFF','#E88FA8')),('d',400,'#FFFFFF'),('p',20,392,46,('#F2A0B5','#C8476B')),('d',290,'#FFF1D6'),('o',20,262,19,('#8A62C8','#F6A623')),('p',12,235,54,('#8FD0C8','#C4EAE4')),('d',130,'#C8476B'),('p',10,122,30,('#FFE3EA','#FFFFFF')),('d',44,'#F6C95C')],[('a',12,150,42,('#FFFFFF','#8FD0C8')),('d',130,'#FFFFFF'),('p',12,120,26,('#8FD0C8','#C4EAE4')),('d',40,'#F2788C')]))
def quilt(a):
    a.rect(0,0,W,H,'#8A4F5F'); s=230; C=(('#E4672A','#FFF1D6','#2F6DA8'),('#2F9C95','#FFF1D6','#F6C95C'),('#C8476B','#FFF1D6','#4F9E58'),('#6F4FB0','#FFF1D6','#F2A0B5'))
    for j in range(5):
        for i in range(4):
            x,y=30+i*(s+8),32+j*(s+8); c,w,d=C[(i+j*2)%4]; a.rect(x,y,s,s,w); cx,cy=x+s/2,y+s/2; h=s/2
            if (i+j)%2==0:
                for q in range(4):
                    r=q*pi/2; T=lambda u,v:(cx+u*cos(r)-v*sin(r),cy+u*sin(r)+v*cos(r)); a.poly([T(0,0),T(h,-h),T(h,0)],c); a.poly([T(0,0),T(h,0),T(h*.5,h*.5)],d)
            else:
                star(a,cx,cy,h*.95,c,8,.55); a.poly([(cx-h*.42,cy),(cx,cy-h*.42),(cx+h*.42,cy),(cx,cy+h*.42)],d); a.rect(cx-16,cy-16,32,32,w)
pic('quilt','patterns',2,'Patchwork quilt|Πάπλωμα πάτσγουορκ|Patchworkdecke|Courtepointe|Colcha de retazos|Trapunta patchwork|Manta de retalhos|Lappendeken',P_(quilt))
def tilesp(a):
    a.rect(0,0,W,H,'#FFFFFF'); s=250; B,Y,L,G='#2F5FA8','#F6C95C','#9CC7F5','#2F9C95'
    for j in range(5):
        for i in range(4):
            x,y=i*s+s/2,j*s+s/2; a.rect(x-s/2+3,y-s/2+3,s-6,s-6,('#FFF8E8','#EAF3FC')[(i+j)%2]); 
            [a.poly([(x+u*(s/2-3),y+v*(s/2-3))]+[(x+u*(s/2-3)-u*70*cos(t*pi/16),y+v*(s/2-3)-v*70*sin(t*pi/16)) for t in range(9)],B) for u in(1,-1) for v in(1,-1)]
            ring(a,x,y,4,100,34,(L,),0 if (i+j)%2 else 45,1.0); ring(a,x,y,4,84,26,(Y,G),45 if (i+j)%2 else 0,1.0); a.el(x,y,26,26,B); a.el(x,y,11,11,Y)
pic('azulejos','patterns',3,'Painted tiles|Ζωγραφιστά πλακάκια|Bemalte Fliesen|Carreaux peints|Azulejos pintados|Piastrelle dipinte|Azulejos|Beschilderde tegels',P_(tilesp))
def paisley(a):
    a.rect(0,0,W,H,'#2B3B5C')
    def pa(x,y,k,s,t,cs):
        r=rad_(t); 
        for q,c in zip((1,.8,.6,.36),cs): P=[(0,-250),(70,-190),(130,-60),(140,60),(80,160),(-20,180),(-120,130),(-150,20),(-110,-60),(-40,-90),(10,-140)]; a.curve([(x+s*k*((u*q)*cos(r)-(v*q+(1-q)*40)*sin(r)),y+k*((u*q)*sin(r)+(v*q+(1-q)*40)*cos(r))) for u,v in P],c)
        X=lambda u,v:(x+s*k*(u*cos(r)-v*sin(r)),y+k*(u*sin(r)+v*cos(r))); a.el(*X(0,60),19,19,cs[1])
    for x,y,k,s,t,cs in((260,300,1.15,1,10,('#E4672A','#FFE0C2','#2F9C95','#FFF6EC')),(740,330,1.1,-1,20,('#2F9C95','#D3F0EA','#E0628A','#FFF1F5')),(270,860,1.1,1,150,('#E0628A','#FFD3DE','#F6A623','#FFF6DC')),(730,900,1.15,-1,160,('#F6A623','#FFF0B5','#8A62C8','#F3ECFC'))): pa(x,y,k,s,t,cs)
    [bloom(a,'five',x,y,R,c) for x,y,R,c in((500,110,75,PI),(500,625,90,YE),(500,1140,75,PI),(60,600,60,BL),(940,620,60,BL),(60,1180,60,YE),(940,1190,60,YE),(60,60,60,YE),(940,60,60,YE))]; [a.leaf(x,y,90,22,t,'#6DB35F','#3E8E50') for x,y,t in((430,520,200),(570,520,-20),(430,740,160),(570,740,20),(440,190,140),(560,190,40),(440,1060,220),(560,1060,-40))]
pic('paisley','patterns',2,'Paisley|Λαχούρια|Paisley|Cachemire|Cachemira|Cachemire|Caxemira|Paisley',P_(paisley))
def geo(a):
    s=125; h=s*.866; cs=(('#2F6DA8','#7EC3EA','#CDE9F5'),('#C8476B','#F2A0B5','#FBDCE4'),('#E4872A','#FFC04D','#FFF0B5'),('#2F7F78','#6FC0B4','#D3F0EA'))
    for j in range(-1,9):
        for i in range(-1,6):
            x,y=i*2*h+(j%2)*h,j*1.5*s; c=cs[(i+2*j+(j//2))%4]; V=[(x+s*sin(k*pi/3),y-s*cos(k*pi/3)) for k in range(6)]
            a.poly([(x,y),V[5],V[0],V[1]],c[2]); a.poly([(x,y),V[1],V[2],V[3]],c[1]); a.poly([(x,y),V[3],V[4],V[5]],c[0])
pic('cubes','patterns',1,'Dancing cubes|Κύβοι|Tanzende Würfel|Cubes dansants|Cubos danzantes|Cubi danzanti|Cubos dançantes|Dansende kubussen',P_(geo))
def stainedrose(a):
    a.rect(0,0,W,H,'#4A3A5A'); a.poly([(60,1210),(60,460)]+[(500-440*cos(t*pi/30),460-420*sin(t*pi/30)) for t in range(31)]+[(940,1210)],'#6B5A7A')
    rosette(a,500,450,[('d',385,'#2B2340'),('w',12,250,372,('#2F6DA8','#5E9AD6','#2F9C95')),('a',12,300,40,('#F6C95C','#E4473A')),('w',12,130,238,('#E4473A','#F2788C','#C8476B')),('p',12,122,28,('#FFE08A','#F6A623')),('d',34,'#FFFFFF')])
    for i in range(3):
        x=95+i*275; a.rr(x,870,260,320,60,'#2B2340')
        for j in range(3):
            for k in range(2): a.poly([(x+18+k*114,890+j*98),(x+128+k*114,890+j*98),(x+128+k*114,980+j*98),(x+18+k*114,980+j*98)],('#7EC3EA','#F6C95C','#8CCB74','#F2A0B5')[(i+j+k*2)%4])
        a.poly([(x+130,930),(x+185,1030),(x+130,1130),(x+75,1030)],'#E4473A'); a.el(x+130,1030,26,26,'#FFE08A')
pic('rosewindow','patterns',2,'Stained-glass window|Βιτρό|Buntglasfenster|Vitrail|Vidriera|Vetrata colorata|Vitral|Glas-in-loodraam',P_(stainedrose))
def bflies(a):
    a.rect(0,0,W,H,'#FFF6E6'); cs=(('#E4672A','#FFD166'),('#2F6DA8','#9CC7F5'),('#8A62C8','#D3C3F2'),('#2F9C95','#BFE8E0'),('#C8476B','#F7B8C4'),('#6DB35F','#D3EFC0'))
    for j in range(4):
        for i in range(3):
            x,y=170+i*330,165+j*305; c,d=cs[(i*2+j*3+i*j)%6]; a.rr(x-155,y-142,310,284,24,('#DCEBF0','#FBE3D0')[(i+j)%2]); k=1.35
            for s in(1,-1):
                a.curve([(x,y),(x+s*36*k,y-66*k),(x+s*96*k,y-74*k),(x+s*88*k,y-6*k)],c); a.curve([(x+s*24*k,y-14*k),(x+s*46*k,y-50*k),(x+s*82*k,y-58*k),(x+s*74*k,y-16*k)],d); a.curve([(x,y),(x+s*70*k,y+8*k),(x+s*72*k,y+66*k),(x+s*20*k,y+58*k)],c); a.el(x+s*46*k,y+34*k,19*k,19*k,d)
            a.el(x,y-2,13,66,'#4A3A34')
pic('butterflies','patterns',2,'Butterfly collection|Συλλογή από πεταλούδες|Schmetterlingssammlung|Collection de papillons|Colección de mariposas|Collezione di farfalle|Coleção de borboletas|Vlinderverzameling',P_(bflies))
# ---- home
def armchair(a):
    room(a,'stripes','#DCE8E0','#CBDCD0','#C98A55','#FFFFFF',960); a.rr(640,120,250,330,12,'#7A4A2E'); a.rr(665,145,200,280,8,'#BFE3F2'); a.poly([(665,425),(740,270),(800,350),(865,425)],'#6DB35F'); a.el(820,200,28,28,'#FFD25E')
    a.rect(156,430,30,620,'#7A4A2E'); a.poly([(70,440),(270,440),(220,250),(120,250)],'#F6C95C'); a.el(170,1055,80,24,'#7A4A2E')
    a.rr(330,480,440,420,110,'#C8476B'); a.rr(380,540,340,330,80,'#E0708E'); a.rr(280,700,130,360,60,'#C8476B'); a.rr(690,700,130,360,60,'#C8476B'); a.rr(390,830,320,130,40,'#F2A0B5'); a.rect(395,950,310,100,'#A9365A'); [a.rect(x,1050,40,70,'#7A4A2E') for x in(320,740)]
    a.rr(440,640,170,170,30,'#F6C95C'); [a.poly([(525,665+0),(570,725),(525,785),(480,725)],'#2F9C95')]; a.el(520,1170,400,60,'#8FB8D8'); a.el(520,1166,320,42,'#C4DCEE')
    vessel(a,'pot',905,890,.55,'#5B9BD5','#3F78B5','#FFFFFF'); [a.leaf(905,880,260,48,t,'#6DB35F','#3E8E50') for t in(-150,-120,-90,-62,-32)]
pic('armchair','home',1,'Cozy armchair|Η αγαπημένη πολυθρόνα|Gemütlicher Sessel|Fauteuil douillet|Sillón acogedor|Poltrona accogliente|Poltrona acolhedora|Knusse stoel',P_(armchair))
def shelf(a):
    a.rect(0,0,W,H,'#F3E3C6'); a.rect(50,40,900,1170,'#8A5232'); R=random.Random(12); cs=('#D8433B','#2F6DA8','#F6C95C','#2F9C95','#8A62C8','#E4872A','#6DB35F','#F2A0B5')
    for j in range(4):
        y=70+j*285; a.rect(80,y,840,255,'#6B3A22'); x=92; q=0
        stop={0:640,1:920,2:560,3:920}[j]; start={0:92,1:340,2:92,3:330}[j]; x=start
        while x<stop-44:
            w=R.choice((44,52,60)); h=R.randint(170,232); c=cs[(q+j*3)%8]; a.rect(x,y+255-h,w,h,c); a.rect(x,y+255-h+26,w,20,'#FFF1D6'); 
            if w>50: a.rect(x,y+215,w,20,'#FFF1D6')
            x+=w+2; q+=1
    vessel(a,'urn',780,185,.41,'#FFFFFF','#2F6DA8','#9CC7F5'); [bloom(a,'daisy',x,y,62,('#FFFFFF','#EAF0F8','#F6B72F')) for x,y in((730,135),(840,140))]
    a.el(210,480,90,90,'#F6C95C'); a.el(210,480,70,70,'#FFFDF2'); stem(a,[(210,480),(210,430)],17,'#3A3A42'); stem(a,[(210,480),(245,495)],17,'#3A3A42'); a.rect(150,565,120,45,'#C8693A')
    [a.leaf(740,790,150,30,t,'#6DB35F','#3E8E50') for t in(-160,-125,-90,-55,-20)]; a.poly([(660,780),(820,780),(795,895),(685,895)],'#E4672A'); a.rect(650,770,180,34,'#C24A1C')
    a.curve([(130,1180),(120,1060),(170,1000),(240,1000),(290,1060),(280,1180)],'#A9744B'); a.el(205,985,62,56,'#A9744B'); [a.el(x,938,24,24,'#A9744B') for x in(160,250)]; a.el(205,1003,28,22,'#F0D3AE'); [a.el(x,975,9,9,'#33241F') for x in(185,225)]; a.el(205,1100,46,54,'#F0D3AE')
pic('bookshelf','home',3,'Bookshelf|Η βιβλιοθήκη|Bücherregal|La bibliothèque|La estantería|La libreria|A estante|Boekenkast',P_(shelf))
def kitchen(a):
    room(a,'tiles','#EAF4F0','#CFE4DC','#C98A55','#FFFFFF',760); a.rect(60,330,880,30,'#A9683C')
    [vessel(a,'jar',x,140,.52,'#BFE3EA',c,d) for x,c,d in((160,'#D8433B','#F2C27A'),(340,'#2F9C95','#C8693A'),(520,'#F6A623','#F3E3C6'))]; vessel(a,'pot',780,190,.42,'#FFFFFF','#2F6DA8','#9CC7F5'); [a.leaf(780,190,150,34,t,'#6DB35F','#3E8E50') for t in(-155,-120,-90,-60,-25)]
    a.rr(90,560,330,220,40,'#D8433B'); a.rect(70,540,370,36,'#A9231F'); a.el(255,525,38,26,'#33363F'); [a.rr(x,600,50,40,16,'#A9231F') for x in(50,410)]; [a.curve([(x,480),(x+24,430),(x-10,380),(x+30,385),(x+36,430),(x+30,484)],'#FFFFFF') for x in(170,290)]
    a.curve([(560,760),(540,640),(600,560),(720,540),(830,590),(850,760)],'#5B9BD5'); a.poly([(840,700),(930,600),(950,620),(850,750)],'#5B9BD5'); stem(a,arc(570,590,820,590,-120),26,'#2F5F8A'); a.el(700,540,32,24,'#2F5F8A'); a.curve([(580,680),(700,660),(830,680),(840,720),(700,705),(572,720)],'#BFE3F2')
    a.rr(120,900,420,250,20,'#E8C08A'); a.rr(150,925,360,200,14,'#F2D6A8'); a.el(260,1010,70,66,'#E4473A'); a.el(260,1010,46,42,'#F9A79C'); [a.el(260+26*cos(t),1010+24*sin(t),9,9,'#FFE08A') for t in(0,2.1,4.2)]; a.poly([(360,960),(480,960),(480,1080),(420,1100)],'#C9CFD6'); a.rr(400,1080,40,90,10,'#7A4A2E'); 
    a.el(760,1000,150,60,'#FFFFFF'); a.poly([(610,1000)]+[(760+150*cos(pi-t*pi/20),1000+130*sin(pi-t*pi/20)) for t in range(21)],'#F6C95C'); [a.el(x,y,36,42,'#FFF6EC') for x,y in((700,975),(770,960),(830,980))]; stem(a,[(600,1190),(930,1180)],34,'#D9A05A')
pic('kitchen','home',2,'In the kitchen|Στην κουζίνα|In der Küche|Dans la cuisine|En la cocina|In cucina|Na cozinha|In de keuken',P_(kitchen))
def desk(a):
    room(a,'window','#D9E4F0','#2B3B78','#B97F4E','#FFFFFF',800); moon(a,640,220,60); [star(a,x,y,24,'#FFE08A',inn=.5) for x,y in((270,140),(380,240),(280,460),(690,460),(740,120))]
    a.rect(70,600,20,220,'#2F6DA8'); stem(a,[(80,610),(230,470)],22,'#2F6DA8'); a.poly([(190,420),(330,520),(250,600),(150,540)],'#E4473A'); a.el(80,820,85,26,'#2F6DA8')
    a.poly([(300,880),(500,850),(500,1050),(280,1080)],'#FFFFFF'); a.poly([(500,850),(700,880),(720,1080),(500,1050)],'#F3F0E6'); [stem(a,[(330,915+i*36),(470,895+i*36)],17,'#B9C5D9') for i in range(4)]; [stem(a,[(530,895+i*36),(670,915+i*36)],17,'#B9C5D9') for i in range(4)]
    a.poly([(780,850),(900,850),(885,1000),(795,1000)],'#2F9C95'); [stem(a,[(840+u,860),(840+u*2.2,700)],18,c) for u,c in((-38,'#F6A623'),(0,'#E4473A'),(38,'#8A62C8'))]; [a.rect(120,1010+i*50,190,46,c) for i,c in enumerate(('#C8476B','#F6C95C','#2F6DA8'))]; a.rr(760,1070,110,110,20,'#F2A0B5'); a.el(815,1072,55,17,'#6B4129'); stem(a,arc(862,1090,862,1160,-50),18,'#F2A0B5')
    [a.curve([(800+u,1040),(820+u,1000),(796+u,960),(824+u,962),(840+u,1000),(826+u,1040)],'#FFFFFF') for u in(0,)]
pic('desk','home',1,'Evening at the desk|Βράδυ στο γραφείο|Abend am Schreibtisch|Soirée au bureau|Noche en el escritorio|Sera alla scrivania|Serão à secretária|Avond aan het bureau',P_(desk),9)
# ---- travel
def train(a):
    sky(a,'day',480); a.cloud(180,130,1); sun(a,830,160,75); a.poly([(-10,620),(180,380),(360,560),(560,340),(800,600),(1010,440),(1010,700),(-10,700)],'#8E9CCB'); [a.poly(p,'#FFFFFF') for p in(((180,380),(240,440),(200,430),(165,460),(130,446)),((560,340),(640,427),(590,412),(550,450),(505,424)))]
    a.wave(620,18,760,.2,'#8CCB74'); a.wave(1000,12,620,.5,'#6DB35F'); a.rect(0,950,W,60,'#B5A694'); [a.rect(i*80,945,40,70,'#7A4A2E') for i in range(13)]; a.rect(0,935,W,20,'#5F6675')
    a.rr(60,640,330,250,24,'#2F6DA8'); [a.rr(90+i*100,680,76,90,12,'#FFE9A8') for i in range(3)]; a.rect(60,800,330,30,'#F6C95C')
    a.rr(430,600,200,290,16,'#D8433B'); a.rr(460,640,140,120,12,'#BFE3F2'); a.rect(412,580,236,34,'#8F2B25'); a.rr(620,710,300,180,60,'#D8433B'); a.rect(690,700,26,192,'#F6C95C'); a.rect(780,700,26,192,'#F6C95C'); a.poly([(820,710),(880,710),(900,600),(800,600)],'#33363F'); a.rect(790,585,120,28,'#F6C95C'); a.el(720,680,34,34,'#F6C95C'); a.el(925,800,28,28,'#FFE9A8'); a.poly([(900,890),(1000,935),(900,935)],'#8F2B25')
    for x,r in((130,46),(320,46),(490,62),(630,62),(770,46),(870,46)): a.el(x,935-r+6,r,r,'#2B2F3A'); a.el(x,935-r+6,r*.55,r*.55,'#F6C95C')
    [a.el(x,y,r*1.2,r,'#FFFFFF') for x,y,r in((830,520,44),(760,450,56),(660,390,50))]; [daisy(a,x,y,42,c) for x,y,c in((90,1110,'#F2788C'),(280,1160,'#FFFFFF'),(480,1110,'#FFD166'),(700,1170,'#F2788C'),(900,1110,'#FFFFFF'))]
pic('train','travel',1,'Steam train|Τρενάκι με ατμό|Dampfzug|Train à vapeur|Tren de vapor|Treno a vapore|Comboio a vapor|Stoomtrein',P_(train),9.5)
def bike(a):
    a.rect(0,0,W,H,'#F2C9A8'); [a.rect(x,y,130,60,'#E8B48C') for x,y in((40,80),(700,60),(820,300),(30,420),(880,560))]; a.rr(330,60,340,460,170,'#FFFFFF'); a.rr(360,90,280,400,140,'#8CCDF0'); a.rect(490,90,20,400,'#FFFFFF'); a.rect(360,290,280,20,'#FFFFFF'); a.rect(310,510,380,30,'#A9683C'); [bloom(a,'five',x,490,50,c) for x,c in((360,PI),(450,YE),(550,PI),(640,WH))]
    a.rect(0,960,W,290,'#D9C7B0'); [a.rect((i*170+(j%2)*85)-40,975+j*92,150,76,'#C9B49A') for j in range(3) for i in range(7)]
    for x in(270,730): 
        a.el(x,880,175,175,'#33363F'); a.el(x,880,150,150,'#F2C9A8' if 0 else '#EBD9C6')
        for i in range(6): t=i*pi/6; stem(a,[(x-150*cos(t),880-150*sin(t)),(x+150*cos(t),880+150*sin(t))],15.5,'#A9B4C4')
        a.el(x,880,26,26,'#33363F')
    F='#2F9C95'; [stem(a,p,24,F) for p in([(270,880),(400,660)],[(400,660),(650,640)],[(650,640),(500,890)],[(500,890),(400,660)],[(270,880),(500,890)],[(730,880),(640,570)])]; a.rr(330,620,140,40,18,'#7A4A2E'); stem(a,smooth([(640,575),(680,540),(730,560),(740,600)])[:14*3+1],22,'#7A4A2E'); a.el(500,890,40,40,'#F6C95C')
    vessel(a,'basket',800,600,.48,'#D9A05A','#8A5A32','#C98A45'); [bloom(a,k,x,y,R,c) for k,x,y,R,c in(('tulip',740,520,60,('#F6A623','#FFD166','#DB7F0E')),('tulip',860,520,60,('#9B5FC0','#C39BE0','#7A3FA0')),('daisy',800,500,72,('#FFFFFF','#EAF0F8','#F6B72F')))]
pic('bicycle','travel',2,'Bicycle with flowers|Ποδήλατο με λουλούδια|Fahrrad mit Blumen|Vélo fleuri|Bicicleta con flores|Bicicletta con fiori|Bicicleta com flores|Fiets met bloemen',P_(bike))
def camper(a):
    sky(a,'dawn',560); sun(a,740,330,90,'#FFC24D'); a.poly([(-10,640),(230,400),(420,600),(600,460),(860,640),(860,760),(-10,760)],'#8E8CC8'); a.wave(620,22,820,.4,'#7FB08A'); a.wave(760,18,640,.1,'#8CCB74'); a.wave(1040,12,560,.5,'#6DB35F'); [pine(a,x,y,k,'#3E8E50','#2C6E49') for x,y,k in((90,900,1.6),(910,880,1.5),(210,830,1))]
    a.rr(240,620,540,400,70,'#FFFFFF'); a.poly([(240,800),(780,800),(780,980),(760,1010),(260,1010),(240,980)],'#2F9C95'); a.poly([(420,802),(600,802),(510,920)],'#FFFFFF'); [a.rr(275+i*160,665,140,100,16,'#BFE3F2') for i in range(3)]; a.rect(300,560,420,34,'#C8433A'); [a.rect(330+i*110,590,20,34,'#7A4A2E') for i in range(4)]; a.rr(320,500,150,64,10,'#F6A623'); a.rr(490,480,190,84,10,'#8A62C8'); [a.el(x,890,34,34,'#FFE9A8') for x in(310,710)]
    [ (a.el(x,1020,64,64,'#2B2F3A'),a.el(x,1020,34,34,'#E3E8EE')) for x in(340,680)]; a.poly([(780,650),(960,700),(960,722),(780,700)],'#E4473A'); a.rect(930,710,17,300,'#7A4A2E'); [a.leaf(500,1200,120,22,t,'#F6A623','#E4473A') for t in(-120,-90,-60)]; stem(a,[(430,1215),(570,1195)],22,'#7A4A2E'); stem(a,[(430,1195),(570,1215)],22,'#7A4A2E')
    extras(a,'flowers')
pic('camper','travel',2,'Camper van|Τροχόσπιτο στη φύση|Campingbus|Camping-car|Furgoneta camper|Furgone camper|Autocaravana|Kampeerbus',P_(camper))
def plane(a):
    sky(a,'day',1250); [a.cloud(x,y,k) for x,y,k in((190,170,1.1),(820,130,.9),(860,560,.9),(140,700,1),(780,1100,1.2),(300,1130,1))]
    a.curve([(150,560),(120,440),(170,420),(260,530),(500,540),(700,560),(840,630),(850,690),(760,740),(500,740),(300,690),(180,620)],'#FFFFFF'); a.curve([(150,560),(120,440),(170,420),(260,530)],'#E4473A'); a.curve([(200,625),(300,670),(500,710),(760,712),(840,690),(760,745),(500,745),(300,695)],'#E4473A')
    a.curve([(420,640),(600,650),(500,900),(410,920),(420,760)],'#C9D4E0'); a.curve([(440,545),(560,550),(520,400),(460,380)],'#C9D4E0'); a.curve([(740,590),(810,610),(830,640),(750,640)],'#8CCDF0'); [a.el(330+i*68,620+i*4,22,25,'#8CCDF0') for i in range(6)]; a.rr(480,740,110,60,26,'#7F8FA8')
pic('airplane','travel',1,'Airplane in the clouds|Αεροπλάνο στα σύννεφα|Flugzeug in den Wolken|Avion dans les nuages|Avión entre nubes|Aereo tra le nuvole|Avião nas nuvens|Vliegtuig in de wolken',P_(plane))
def suitcase(a):
    room(a,'circle','#CFE6E4','#EAF6F4','#D9A05A','#FFFFFF',900); a.rr(170,560,660,520,50,'#A9683C'); a.rr(420,480,160,110,40,'#7A4A2E'); a.rr(450,510,100,80,24,'#EAF6F4'); [a.rect(x,560,46,520,'#7A4A2E') for x in(270,684)]; [a.rr(x-8,780,62,50,10,'#F6C95C') for x in(270,684)]; [a.poly([(170+u*660,560+v*520),(170+u*660+(90 if u==0 else -90),560+v*520),(170+u*660,560+v*520+(90 if v==0 else -90))],'#7A4A2E') for u in(0,1) for v in(0,1)]
    a.el(420,690,70,70,'#7EC3EA'); a.poly([(420,632),(375,730),(465,730)],'#FFFFFF'); a.rr(500,630,160,110,12,'#F2788C'); a.el(580,710,46,46,'#FFD166'); a.rect(500,712,160,28,'#2F6DA8'); a.rr(350,850,150,130,20,'#FFD166'); heart(a,425,915,1,'#E4473A'); star(a,590,900,86,'#2F9C95',inn=.55); a.el(590,900,30,30,'#FFFFFF')
    a.el(500,450,230,44,'#F2D27A'); a.curve([(370,440),(390,310),(500,280),(610,310),(630,440),(500,462)],'#F2D27A'); a.curve([(372,430),(380,385),(500,402),(620,385),(628,430),(500,452)],'#E4473A'); a.rr(60,960,190,150,22,'#33363F'); a.el(155,1035,54,54,'#C9CFD6'); a.el(155,1035,34,34,'#5E8FD6'); a.rect(85,935,60,30,'#33363F'); a.poly([(780,1040),(960,1010),(975,1130),(795,1160)],'#2F6DA8'); a.el(878,1085,34,34,'#F6C95C')
pic('suitcase','travel',2,'Packed suitcase|Έτοιμη βαλίτσα|Gepackter Koffer|Valise prête|Maleta lista|Valigia pronta|Mala pronta|Gepakte koffer',P_(suitcase))
# ---- seasons
def xmas(a):
    a.rect(0,0,W,H,'#F3DCC4'); [a.rect(i*200,0,100,980,'#EBCDAE') for i in range(5)]; a.rect(0,980,W,270,'#A9683C'); a.el(480,1150,420,70,'#D8433B'); a.rect(450,960,60,120,'#7A4A2E')
    for i in range(4): w=320-i*62; y=1000-i*190; a.poly([(480-w,y),(480+w,y),(480,y-300)],('#2F7D52','#3E9A66')[i%2]); 
    G=lambda i,q:(480+(320-i*62)*(q)*.86,1000-i*190-16+34*(1-q*q)*.4)
    cs=('#E4473A','#FFD166','#5B9BD5','#F2A0B5')
    for i,n in enumerate((6,5,4,3)):
        for j in range(n): q=-1+2*(j+.5)/n; w=320-i*62; a.el(480+w*q*.8,1000-i*190-38+(0 if j%2 else -44),27,27,cs[(i+j)%4])
    star(a,480,130,80,'#FFD23F',inn=.5)
    for x,y,w,h,c,d in((150,960,170,170,'#2F6DA8','#FFFFFF'),(760,930,180,190,'#8A62C8','#FFD166'),(620,1040,150,130,'#E4473A','#FFFFFF')): a.rect(x,y,w,h,c); a.rect(x+w/2-15,y,30,h,d); a.rect(x,y+h/2-15,w,30,d); a.leaf(x+w/2,y,80,24,-150,d,d); a.leaf(x+w/2,y,80,24,-30,d,d)
    a.rr(760,250,190,270,95,'#FFFFFF'); a.rr(785,275,140,220,70,'#2B3B78'); [a.el(x,y,12,12,'#FFFFFF') for x,y in((820,330),(880,350),(840,400),(890,430),(820,460))]
pic('xmastree','seasons',1,'Christmas tree|Χριστουγεννιάτικο δέντρο|Weihnachtsbaum|Sapin de Noël|Árbol de Navidad|Albero di Natale|Árvore de Natal|Kerstboom',P_(xmas))
def pumpkin(a):
    sky(a,'plum',620); moon(a,770,200,100); a.wave(620,22,820,.2,'#7A5A3C'); a.wave(860,16,640,.5,'#5F4632'); [a.leaf(x,y,L,L*.27,t,('#E4672A','#F6A623','#C8433A')[i%3],('#B8451A','#DB7F0E','#8F2B25')[i%3]) for i,(x,y,L,t) in enumerate(((60,1160,130,-20),(240,1220,120,10),(880,1190,130,190),(700,1230,110,-10),(450,1225,110,-30),(120,90,110,40),(300,170,100,80),(480,70,110,20)))]
    def pk(x,y,k,face=False):
        stem(a,arc(x,y-170*k,x+30*k,y-280*k,-14*k),48*k,'#4F8A52')
        for u,w,c in((-190,110,'#D9661A'),(190,110,'#D9661A'),(-110,130,'#E8752E'),(110,130,'#E8752E'),(0,130,'#F6872B')): a.el(x+u*k,y,w*k,190*k,c)
        a.leaf(x+10*k,y-190*k,150*k,44*k,-15,'#6DB35F','#3E8E50')
        if face: [a.poly([(x+s*110*k,y-90*k),(x+s*170*k,y-10*k),(x+s*50*k,y-10*k)],'#FFE08A') for s in(1,-1)]; a.curve([(x-160*k,y+40*k),(x,y+80*k),(x+160*k,y+40*k),(x+100*k,y+130*k),(x,y+155*k),(x-100*k,y+130*k)],'#FFE08A')
    pk(260,820,.85); pk(800,860,.75); pk(520,960,1.2,True)
    [a.curve([(x,y),(x+s*30,y-30),(x+s*90,y-20),(x+s*60,y+4),(x+s*46,y+30),(x+s*16,y+14)],'#33263F') for x,y in((560,300),(250,360),(640,430)) for s in(1,-1)]
pic('pumpkins','seasons',2,'Autumn pumpkins|Φθινοπωρινές κολοκύθες|Herbstkürbisse|Citrouilles d’automne|Calabazas de otoño|Zucche d’autunno|Abóboras de outono|Herfstpompoenen',P_(pumpkin))
def easter(a):
    ground(a,'meadow'); [a.leaf(500+(i-6)*52,900,200,26,-90+(i-6)*9,'#8CCB74','#4F9E58') for i in range(13)]
    cs=(('#F2788C','#FFFFFF','#FFD166'),('#5E8FD6','#FFE08A','#FFFFFF'),('#9B7FD4','#C4EFEA','#F2A0B5'),('#F6A623','#FFFFFF','#E4473A'),('#2F9C95','#FFE3EA','#FFD166'))
    for (x,y,k,t),(c,d,e) in zip(((300,760,1,-12),(500,690,1.1,0),(700,760,1,12),(400,860,1,-5),(610,860,1,6)),cs):
        r=rad_(t); E=lambda u,v:(x+k*(u*cos(r)-v*sin(r)),y+k*(u*sin(r)+v*cos(r))); rx=lambda v:105*math.sqrt(max(0,1-((v-20)/(150 if v<20 else 120))**2)); T=lambda v0,v1:[E(-rx(v),v) for v in [v0+(v1-v0)*i/12 for i in range(13)]]+[E(rx(v),v) for v in [v1-(v1-v0)*i/12 for i in range(13)]]
        a.poly(T(-130,140),c); a.poly(T(-60,-20),d); a.poly(T(50,90),d); [a.el(*E(u,16),15*k,15*k,e) for u in(-66,-22,22,66)]
    vessel(a,'basket',500,900,1.35,'#D9A05A','#8A5A32','#C98A45'); [bfly(a,x,y,k,c,d) for x,y,k,c,d in((180,480,1.1,'#F6A623','#FFD166'),(820,440,1.1,'#F2788C','#FFC2CC'))]; extras(a,'flowers')
pic('easter','seasons',2,'Easter basket|Πασχαλινό καλάθι|Osterkorb|Panier de Pâques|Cesta de Pascua|Cesto di Pasqua|Cesto da Páscoa|Paasmandje',P_(easter))
def fireworks(a):
    sky(a,'night',820); 
    for x,y,R,n,c in((280,260,215,16,('#FFD166','#F6A623','#FFF1C2')),(730,210,190,14,('#F2788C','#E4405F','#FFD3DE')),(560,500,180,14,('#7EC3EA','#4F8FD0','#DFF2F9')),(170,560,130,12,('#A987DC','#7A55BE','#E3DCFA')),(880,520,120,12,('#8FD9D1','#2F9C95','#DDF5F2'))):
        for i in range(n): t=360/n*i; pet(a,x,y,R,R*.075+4,t,c[i%2],1.8,R*.28); r=rad_(t+180/n); a.el(x+R*.86*cos(r),y+R*.86*sin(r),R*.05+5,R*.05+5,c[2])
        a.el(x,y,R*.15,R*.15,c[2])
    for i,(x,w,t) in enumerate(((0,130,800),(125,110,740),(230,140,830),(365,100,700),(460,130,790),(585,110,720),(690,140,820),(825,100,750),(920,90,800))):
        a.rect(x,t,w,300,('#3A2F5E','#4A3A78')[i%2]); [a.rect(x+20+u*(w-40)/2.6,t+30+v*62,(w-40)/3.4,34,('#FFE08A','#F6A66A')[(u+v+i)%2]) for u in range(2) for v in range(4)]
    waves(a,1000,('#27356B','#35478A','#27356B'),85,8,300); [a.poly([(x-60,y),(x,y-12),(x+60,y),(x,y+12)],c) for x,y,c in((280,1050,'#FFD166'),(720,1060,'#F2788C'),(500,1130,'#7EC3EA'),(180,1180,'#A987DC'),(840,1190,'#8FD9D1'))]
pic('fireworks','seasons',3,'New Year fireworks|Πρωτοχρονιάτικα πυροτεχνήματα|Neujahrsfeuerwerk|Feu d’artifice du Nouvel An|Fuegos de Año Nuevo|Fuochi di Capodanno|Fogo de Ano Novo|Vuurwerk met Nieuwjaar',P_(fireworks))
def globe(a):
    a.rect(0,0,W,H,'#C8433A'); [star(a,x,y,40,'#E8746A',6,.4) for x,y in((90,110),(300,60),(700,60),(910,120),(60,500),(945,520),(80,900),(930,900),(100,1180),(900,1180))]
    a.el(500,560,430,430,'#FFFFFF'); a.el(500,560,405,405,'#8CB8E4'); T=[(500+405*cos(rad_(t)),560+405*sin(rad_(t))) for t in range(15,166,5)]; a.poly(T,'#FFFFFF')
    a.el(660,330,60,60,'#FFF0C2'); [pine(a,x,y,k,'#2F7D52','#1F5C3C','#FFFFFF') for x,y,k in((250,740,1),(760,750,1.1),(370,700,.7))]; house(a,440,780,200,150,'#D9774F','#FFFFFF',cols=2,rows=0,chim=False,win='#FFD166',door='#2F6DA8'); [a.el(x,y,13,13,'#FFFFFF') for x,y in((300,330),(400,260),(520,300),(220,460),(350,470),(480,420),(620,480),(760,440),(800,560),(560,220),(190,600),(700,580))]
    a.curve([(480,790),(600,790),(640,860),(580,930),(520,960),(440,960),(500,880)],'#C9D8F0'); a.poly([(230,900),(770,900),(840,1110),(160,1110)],'#7A4A2E'); a.poly([(215,960),(785,960),(800,1010),(200,1010)],'#F6C95C'); a.rr(140,1090,720,70,24,'#5A3018'); heart(a,500,1055,.8,'#E4473A')
pic('snowglobe','seasons',1,'Snow globe|Χιονόμπαλα|Schneekugel|Boule à neige|Bola de nieve|Palla di neve|Globo de neve|Sneeuwbol',P_(globe))
