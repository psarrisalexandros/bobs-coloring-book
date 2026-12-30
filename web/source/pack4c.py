"""Pictures 341 to 440, third part: cities, sea, food."""
PACK[0]=4
def brand(a):
    sky(a,'dusk',820); C,D='#E8D3A9','#C9AC78'; [a.rect(90+i*150,480,66,440,C) for i in range(6)]; [a.rect(78+i*150,470,90,30,D) for i in range(6)]; a.rect(60,390,880,90,C); a.rect(40,360,920,36,D); a.rect(280,280,440,84,C); a.rect(260,258,480,30,D); a.rect(60,910,880,44,D); [a.curve([(x,258),(x-6,190),(x+20,140),(x+50,150),(x+60,200),(x+44,258)],'#4A9080') for x in(330,410,540,620)]; a.curve([(476,258),(470,170),(500,90),(530,170),(524,258)],'#4A9080'); a.rect(0,950,W,320,'#8E88A8'); a.poly([(330,950),(670,950),(900,1260),(100,1260)],'#B4AECB'); [a.rect(x,860-0,24,180,'#33364A') or a.el(x+12,830,40,42,'#FFE9A8') for x in(20,956)]; [a.rect(100+i*150+150-94+0*i,500,84,410,'#F6A98C') for i in()]
cit('oldgate',1,'Old city gate, Berlin|Πύλη του Βρανδεμβούργου, Βερολίνο|Brandenburger Tor, Berlin|Porte de Brandebourg, Berlin|Puerta de Brandeburgo, Berlín|Porta di Brandeburgo, Berlino|Portão de Brandemburgo, Berlim|Brandenburger Tor, Berlijn',brand,9.5)
def chich(a):
    sky(a,'day',760); sun(a,820,180,80); [tree(a,x,860,1.2) for x in(80,920)]; a.wave(820,14,760,.2,'#8CCB74'); C=('#E3D3A9','#CDB987')
    for i in range(7): w=420-i*46; y=960-i*82; a.poly([(500-w,y),(500+w,y),(500+w-24,y-82),(500-w+24,y-82)],C[i%2])
    a.poly([(400,960),(600,960),(560,390),(440,390)],'#F3E8C8'); [a.poly([(400+i*7,960-i*96),(600-i*7,960-i*96),(599-i*7,960-i*96-30),(401+i*7,960-i*96-30)],'#CDB987') for i in range(6)]; a.rect(390,280,220,110,C[0]); a.rect(370,256,260,34,C[1]); a.rect(468,310,64,80,'#6F5A48'); a.wave(960,12,700,.5,'#A9D77F'); [a.el(x,1100,r,r*.55,'#C9B98E') for x,r in((200,60),(790,70))]; [grass(a,x,1250,150) for x in(120,500,880)]
cit('mayapyramid',1,'Maya pyramid|Πυραμίδα των Μάγια|Maya-Pyramide|Pyramide maya|Pirámide maya|Piramide maya|Pirâmide maia|Mayapiramide',chich,9.5)
def chania(a):
    sky(a,'gold',640); sun(a,250,280,95,'#F6872B'); waves(a,640,('#7CC4DE','#4FA9C4','#3E94BC','#2F7FA8'),150,12,340); a.poly([(420,820),(1010,760),(1010,880),(420,900)],'#D9B98A'); a.poly([(600,800),(620,470),(760,470),(780,800)],'#F3E3C6'); a.rect(596,450,188,34,'#C9A67E'); a.poly([(630,450),(640,290),(740,290),(750,450)],'#F6ECD6'); a.rect(620,270,140,28,'#C9A67E'); a.rect(655,200,70,74,'#FFE08A'); dome(a,690,205,44,'#C8693A',on=.9,tip=None); [a.rr(x,y,40,70,16,'#7A5A44') for x,y in((670,520),(670,640),(670,340))]; a.rect(560,790,260,50,'#C9A67E'); boat(a,230,860,.9,'#2F6DA8'); boat(a,650,1080,1,'#E4473A'); gulls(a,((520,150,1),(840,180,.9)),'#FFFFFF')
cit('chania',1,'Old harbour, Chania|Το παλιό λιμάνι, Χανιά|Alter Hafen, Chania|Vieux port, La Canée|Puerto viejo, La Canea|Porto vecchio, La Canea|Porto antigo, Chania|Oude haven, Chania',chania,9.5)
def bookshop(a):
    a.rect(0,0,W,H,'#E3D9EC'); a.rect(90,70,820,990,'#6F3F5A'); a.rect(130,110,740,130,'#F6E3C6'); a.poly([(400,140),(500,160),(500,220),(400,200)],'#C8433A'); a.poly([(600,140),(500,160),(500,220),(600,200)],'#E4574F'); [star(a,x,175,40,'#F6C95C',5,.5) for x in(210,300,700,790)]; [a.poly([(100+i*100,270),(200+i*100,270),(200+i*100,370),(100+i*100,370)],('#F6C95C','#FFF6E6')[i%2]) for i in range(8)]; [a.el(150+i*100,372,49,28,('#F6C95C','#FFF6E6')[i%2]) for i in range(8)]
    a.rect(130,420,430,460,'#FFE9B8'); B=('#E4574F','#2F9C95','#F6A623','#5B9BD5','#8A62C8','#6DB35F')
    for j in range(3):
        x=146; hs=(100,120,90,112,96,118,104,92)
        for i in range(8): w=(44,52,40,56,46,50,42,48)[(i+j*3)%8]; h=hs[(i+j*2)%8]; a.rect(x,560+j*152-h-14,w,h,B[(i*5+j)%6]); x+=w+4
        a.rect(130,546+j*152,430,22,'#8A5A3C')
    a.rect(610,420,250,640,'#F6E3C6'); a.rect(645,460,180,300,'#FFE9B8'); a.rect(645,810,180,210,'#6F3F5A'); a.el(632,790,15,15,'#F6C95C'); a.rr(690,560,90,60,10,'#C8433A'); a.rect(110,880,470,36,'#4F2A40'); a.rect(0,1060,W,200,'#C9BFD4'); vessel(a,'pot',200,930,.7,'#2F9C95','#1F6F74','#FFFFFF'); [a.leaf(200,930,190,40,t,*GR) for t in(-150,-120,-60,-30,-90)]
    a.rect(370,1010,170,30,'#A9683C'); a.rect(385,1040,24,110,'#7A4A2E'); a.rect(500,1040,24,110,'#7A4A2E'); [a.rect(380+0*i,980-i*30,(140,120,130)[i],30,B[i*2]) for i in range(3)]
cit('bookshop',3,'Bookshop|Βιβλιοπωλείο|Buchladen|Librairie|Librería|Libreria|Livraria|Boekwinkel',bookshop)
def fount(a):
    sky(a,'day',620); [house(a,x,760,w,h,c,r,cols=2,rows=1,style=s,win='#BFE3F2',door='#7A4A2E') for x,w,h,c,r,s in((-20,240,300,'#F6D9A8','#C8693A','hip'),(240,220,360,'#F2B8A0','#A94C2E','gable'),(540,220,330,'#C9DDB0','#5B7A4A','hip'),(780,240,300,'#BFD6EA','#4A6A8C','gable'))]; a.rect(0,750,W,520,'#E3D3BC'); a.el(500,1060,400,130,'#C9AC8A'); a.el(500,1040,350,96,'#7CC4DE'); a.rect(460,780,80,260,'#C9AC8A'); a.el(500,790,210,54,'#D9BF9C'); a.el(500,778,170,34,'#8CD3EA'); a.rect(474,600,52,180,'#C9AC8A'); a.el(500,600,110,32,'#D9BF9C'); 
    [a.curve([(500+s*10,600),(500+s*20,500),(500+s*80,470),(500+s*150,540),(500+s*170,770),(500+s*140,770),(500+s*110,570),(500+s*60,530),(500+s*36,590)],'#BFE8F6') for s in(1,-1)]; [a.curve([(500+s*180,800),(500+s*250,790),(500+s*290,880),(500+s*290,1040),(500+s*255,1040),(500+s*240,900)],'#BFE8F6') for s in(1,-1)]; [a.el(x,1200,46,26,'#A9B4C4') or a.el(x+s*38,1172,24,22,'#7A8596') for x,s in((120,1),(880,-1))]
cit('fountain',2,'Fountain in the square|Σιντριβάνι στην πλατεία|Brunnen auf dem Platz|Fontaine sur la place|Fuente en la plaza|Fontana in piazza|Fonte na praça|Fontein op het plein',fount)
def stave(a):
    sky(a,'mint',760); a.poly([(-20,800),(220,380),(480,800)],'#8E9CCB'); a.poly([(560,800),(820,340),(1020,700),(1020,800)],'#A3AFD8'); a.wave(780,16,760,.2,'#A9D77F'); T,R_,D='#8A5232','#4F3324','#6B3A24'
    for w,y,h in((330,1010,130),(230,840,110),(150,690,90),(90,560,80)): a.rect(500-w*.72,y-h,w*1.44,h+8,T); a.poly([(500-w,y-h+20),(500-w*.5,y-h-84),(500+w*.5,y-h-84),(500+w,y-h+20)],R_)
    a.poly([(430,400),(500,150),(570,400)],R_); a.rect(488,90,24,90,'#F6C95C'); [a.rect(500+u-13,900,26,110,D) for u in(-190,-120,120,190)]; door(a,445,1012,110,130,'#3A2418'); [a.rr(500+u-17,760,34,60,14,'#FFE9A8') for u in(-90,0,90)]; [a.rr(500+u-16,626,32,50,14,'#FFE9A8') for u in(-46,46)]; a.wave(1010,14,640,.5,'#8CCB74'); [pine(a,x,y,k,'#3E8E50','#2C6E49') for x,y,k in((100,1080,1.6),(900,1080,1.7))]; a.curve([(450,1012),(550,1012),(620,1130),(700,1300),(300,1300),(380,1130)],'#E8D9BC')
cit('stavechurch',2,'Wooden church in Norway|Ξύλινη εκκλησία στη Νορβηγία|Stabkirche in Norwegen|Église en bois debout, Norvège|Iglesia de madera, Noruega|Chiesa di legno, Norvegia|Igreja de madeira, Noruega|Staafkerk in Noorwegen',stave)
def roofs(a):
    sky(a,'night',700); moon(a,730,230,130); stars(a,151,8,420,av=[(730,230,190)]); 
    for x,y,w,h,c,r in((-60,560,260,700,'#4A5FA0','#2F3F7A'),(180,640,240,620,'#5E6FB0','#3A4A8A'),(700,600,330,660,'#4F5F9C','#33437A')): a.rect(x,y,w,h,c); a.poly([(x-24,y+10),(x+w/2,y-130),(x+w+24,y+10)],r); [a.rect(x+w*u,y+v,46,64,'#FFE08A') for u in(.2,.6) for v in(70,210)]
    a.poly([(-20,1010),(260,800),(760,800),(1020,1010)],'#C8693A'); a.poly([(-20,1010),(1020,1010),(1020,1260),(-20,1260)],'#A94C2E'); [a.el(40+i*104+(j%2)*52,1040+j*66,51,46,('#D9774F','#C8693A')[(i+j)%2]) for j in range(4) for i in range(-1,10)]
    a.rect(170,640,100,190,'#8F4A38'); a.rect(154,620,132,36,'#FFFFFF'); C='#33363F'; a.curve([(470,810),(450,680),(490,580),(560,560),(620,640),(640,800)],C); a.el(510,520,72,64,C); a.same(); a.poly([(446,500),(450,410),(500,466)],C); a.same(); a.poly([(574,500),(570,410),(520,466)],C); [a.el(x,515,15,18,'#8CCB74') for x in(484,536)]; stem(a,smooth([(620,780),(740,790),(780,700),(740,620)])[:43],30,C)
cit('rooftops',2,'Cat on the rooftops|Γάτα στις στέγες|Katze auf den Dächern|Chat sur les toits|Gato en los tejados|Gatto sui tetti|Gato nos telhados|Kat op de daken',roofs)
def aclock(a):
    a.rect(0,0,W,H,'#D9C7A8'); [a.rect(x,y,130,56,'#C9B490') for x,y in((20,40),(860,130),(30,560),(850,620),(20,1010),(860,1100))]; a.rect(180,0,640,1260,'#B99C74'); a.rect(210,0,580,1260,'#E3CFA9'); door(a,250,170,200,190,'#2F4F7A',.3); door(a,550,170,200,190,'#2F4F7A',.3); [a.el(x,90,34,36,'#F2C6A0') or a.poly([(x-50,170),(x+50,170),(x+34,118),(x-34,118)],c) for x,c in((350,'#C8433A'),(650,'#2F9C95'))]; a.rect(210,180,580,34,'#8A6A44')
    rosette(a,500,490,[('d',262,'#8A6A44'),('w',24,206,250,('#F6C95C','#FFF1D6')),('d',200,'#2F5FA8'),('o',12,164,22,('#FFE08A',)),('d',126,'#7EC3EA'),('d',84,'#FFF1D6')]); stem(a,[(500,490),(580,350)],20,'#C8433A'); sun(a,590,346,24); stem(a,[(500,490),(380,560)],20,'#C8433A'); a.el(376,562,28,28,'#FFFFFF'); a.el(500,490,32,32,'#F6C95C'); a.rect(210,770,580,34,'#8A6A44')
    rosette(a,500,1010,[('d',200,'#8A6A44'),('o',12,164,30,('#C8433A','#2F9C95','#F6A623')),('d',122,'#FFF1D6'),('p',8,112,34,('#2F5FA8','#7EC3EA')),('d',36,'#F6C95C')])
cit('astroclock',3,'Astronomical clock, Prague|Αστρονομικό ρολόι, Πράγα|Astronomische Uhr, Prag|Horloge astronomique, Prague|Reloj astronómico, Praga|Orologio astronomico, Praga|Relógio astronómico, Praga|Astronomisch uurwerk, Praag',aclock)
def mdoor(a):
    a.rect(0,0,W,H,'#2F6DA8'); s=125
    def f(x,y,s,i,j):
        if 1<i<6 and j>1: return
        a.rect(x-s/2+3,y-s/2+3,s-6,s-6,('#FFF1DC','#BFE3F2')[(i+j)%2]); star(a,x,y,s*.4,('#E4672A','#2F9C95')[(i+j)%2],8,.55); a.el(x,y,s*.13,s*.13,'#F6C95C')
    tile(a,f,8,10); P=lambda k,b:[(500-290*k,1260),(500-290*k,560)]+[(500-(290+50*sin(pi*t/20))*k*cos(pi*t/20),560-(330*k)*sin(pi*t/20)-10*k*sin(pi*t/20)**8) for t in range(21)]+[(500+290*k,560),(500+290*k,1260)]
    a.poly(P(1,0),'#F6C95C'); a.poly(P(.88,0),'#A9343A'); a.poly(P(.76,0),'#2F9C95'); a.rect(489,310,22,950,'#1F6F74'); [star(a,500+s*118,y,64,'#F6C95C',8,.6) or a.el(500+s*118,y,22,22,'#C8433A') for s in(1,-1) for y in(620,800,980,1150)]; [a.el(500+s*44,890,24,24,'#FFE9A8') for s in(1,-1)]; rosette(a,500,440,[('d',74,'#F6C95C'),('p',8,68,20,('#C8433A',)),('d',20,'#FFF1DC')])
cit('moroccandoor',3,'Moroccan door|Μαροκινή πόρτα|Marokkanische Tür|Porte marocaine|Puerta marroquí|Porta marocchina|Porta marroquina|Marokkaanse deur',mdoor)
def angkor(a):
    sky(a,'rose',640); sun(a,500,330,150,'#F6872B'); C,D='#8F7A8C','#6F5C70'
    for x,y,k in((180,700,.8),(820,700,.8),(330,690,1),(670,690,1),(500,660,1.4)):
        a.rect(x-60*k,y-60*k,120*k,130*k,D); [a.curve([(x-w*k,y-(60+i*52)*k),(x-w*.9*k,y-(104+i*52)*k),(x,y-(126+i*52)*k),(x+w*.9*k,y-(104+i*52)*k),(x+w*k,y-(60+i*52)*k)],(C,D)[i%2]) for i,w in enumerate((78,66,50,32))]
    a.rect(60,690,880,110,C); [door(a,100+i*84,800,46,80,D,.3) for i in range(10)]; a.rect(20,794,960,36,D); waves(a,828,('#F2B8A0','#D99AA6','#B98AA8'),130,8,360); [a.poly([(x-w,850),(x+w,850),(x,850+h)],'#A98098') for x,w,h in((500,90,210),(330,60,150),(670,60,150),(180,50,120),(820,50,120))]; lilypad(a,200,1130,130); lotus(a,200,1115,150); lilypad(a,780,1170,130); lotus(a,780,1155,150,('#F6C95C','#FFF0B5')); [palm(a,x,820,.8,l) for x,l in((40,-10),(960,10))]
cit('angkor',2,'Temple at dawn, Angkor|Ναός την αυγή, Άνγκορ|Tempel im Morgenrot, Angkor|Temple à l’aube, Angkor|Templo al amanecer, Angkor|Tempio all’alba, Angkor|Templo ao amanhecer, Angkor|Tempel bij dageraad, Angkor',angkor)
# ---- sea
def hermit(a):
    sky(a,'day',360); waves(a,360,('#7CC4DE','#4FA9C4'),100,10,320); a.wave(560,16,700,.2,'#FFFFFF'); a.wave(600,16,700,.25,'#F6DFA8'); C,D='#E4672A','#B8451A'; [stem(a,arc(420+i*50,960,300+i*70,1120,-30),30,D) for i in range(4)]; a.curve([(300,860),(330,960),(620,980),(760,900),(700,820)],C); a.curve([(260,820),(230,600),(330,420),(520,340),(720,400),(820,560),(800,760),(700,890),(480,920)],'#8A62C8'); cs=('#F2A0B5','#C3B2EE','#F2A0B5'); [a.el(560-i*18,620+i*10,r,r*.95,c) for i,(r,c) in enumerate(((210,'#F2A0B5'),(155,'#C3B2EE'),(104,'#8A62C8'),(56,'#F2A0B5')))]
    [stem(a,[(270+i*70,850),(230+i*70,700)],22,C) or a.el(228+i*70,690,36,40,'#FFFFFF') or a.el(222+i*70,692,19,22,'#1D2338') for i in(0,1)]; a.curve([(270,900),(170,880),(90,960),(60,1080),(140,1070),(160,1000),(190,1080),(260,1040),(300,960)],C); star(a,850,1130,56,'#F6A623',inn=.5); [a.el(x,1200,36,24,'#FFFFFF') for x in(480,620)]
sea('hermitcrab',1,'Hermit crab|Κάβουρας ερημίτης|Einsiedlerkrebs|Bernard-l’ermite|Cangrejo ermitaño|Paguro|Caranguejo-eremita|Heremietkreeft',hermit,9.5)
def swordf(a):
    seabed(a,'sea'); bubbles(a,161,7,y1=300); a.curve([(150,560),(40,380),(20,360),(100,560),(20,780),(50,770)],'#2F5F8F'); a.curve([(360,470),(440,270),(560,250),(520,400),(560,470)],'#2F5F8F'); a.curve([(120,570),(320,450),(560,430),(740,520),(700,620),(520,690),(300,670)],'#4F86B8'); a.curve([(160,590),(400,610),(700,590),(660,640),(520,690),(300,668)],'#DDE9F4'); a.poly([(710,520),(985,570),(710,590)],'#3A6A98'); a.curve([(440,630),(560,650),(480,800),(420,780)],'#2F5F8F'); a.el(655,530,30,32,'#FFFFFF'); a.el(660,532,16,18,'#1D2338'); fish(a,250,900,.6,1,'#FFD166','#FFFFFF','#F6A623',1); fish(a,640,930,.6,1,'#F2788C','#FFFFFF','#C8476B',1); coral(a,150,1190,.8,'#F2788C','#C8476B'); weed(a,900,1190,360,28,'#3E9E6A','#8CD6A4')
sea('swordfish',1,'Swordfish|Ξιφίας|Schwertfisch|Espadon|Pez espada|Pesce spada|Peixe-espada|Zwaardvis',swordf,9.5)
def bowl(a):
    room(a,'stripes','#FFF1DC','#FBE0B8','#C98A55','#FFFFFF',950); a.el(500,620,370,350,'#DFF3FA'); a.poly([(500+352*cos(rad_(t)),620+334*sin(rad_(t))) for t in range(-28,209,6)],'#8CD3EA'); a.poly([(500+340*cos(rad_(t)),620+322*sin(rad_(t))) for t in range(45,136,6)],'#F3DDA8'); a.rr(270,268,460,40,18,'#BFE3F2'); fish(a,430,600,1.15,1,'#F6872B','#FFC27A','#E4672A',1); weed(a,730,850,240,26,'#3E9E6A','#8CD6A4'); [a.el(x,y,r,r,'#FFFFFF') for x,y,r in((650,520,24),(680,570,18),(640,440,18))]; [a.el(x,y,28,20,c) for x,y,c in((400,900,'#E4574F'),(470,915,'#5B9BD5'),(550,905,'#8A62C8'))]; a.el(500,1010,240,46,'#7A4A2E')
sea('goldfishbowl',1,'Goldfish bowl|Χρυσόψαρο στη γυάλα|Goldfischglas|Poisson rouge en bocal|Pez en la pecera|Pesce rosso nella boccia|Peixinho no aquário|Goudvissenkom',bowl,9.5)
def squid(a):
    seabed(a,'deep'); bubbles(a,171,8,'#8FC4DE',900); C,D,L='#F2788C','#C8476B','#FFD3DE'
    for i,u in enumerate((-150,-90,-30,30,90,150)): stem(a,smooth([(500+u*.8,700),(500+u*1.3,840),(500+u*1.1+(-1)**i*40,960),(500+u*1.9,1080)])[:43],38,(C,D)[i%2])
    [stem(a,smooth([(500+s*60,700),(500+s*290,800),(500+s*330,980),(500+s*240,1060)])[:43],26,L) for s in(1,-1)]; [a.el(500+s*240,1066,44,34,D) for s in(1,-1)]; a.curve([(500,90),(620,250),(740,330),(640,400),(620,620),(500,680),(380,620),(360,400),(260,330),(380,250)],C); a.curve([(500,180),(560,330),(560,520),(500,560),(440,520),(440,330)],L); a.el(500,680,150,90,C); [a.el(500+s*70,680,40,42,'#FFFFFF') or a.el(500+s*66,684,21,24,'#1D2338') for s in(1,-1)]; a.curve([(470,722),(500,732),(530,722),(500,754)],D); [a.el(x,y,18,18,D) for x,y in((410,300),(590,300),(400,440),(600,440),(420,580),(580,580))]
sea('squid',2,'Squid|Καλαμάρι|Kalmar|Calmar|Calamar|Calamaro|Lula|Inktvis',squid)
def anchor(a):
    a.rect(0,0,W,H,'#F6ECD6'); [a.rect(0,i*200,W,100,'#E3EEF6') for i in range(7)]; N,D='#2F4F7A','#5B86B8'; a.el(500,200,96,96,N); a.el(500,200,54,54,'#F6ECD6'); a.rect(460,280,80,760,N); a.rect(484,300,32,700,D); a.rr(290,350,420,70,30,N); [a.curve([(500,1130),(500+s*200,1080),(500+s*330,900),(500+s*360,760),(500+s*400,850),(500+s*440,800),(500+s*380,1000),(500+s*250,1140),(500,1210)],N) or a.poly([(500+s*300,820),(500+s*400,650),(500+s*450,860)],N) for s in(1,-1)]
    P=smooth([(560,190),(760,280),(700,480),(420,560),(300,700),(480,800),(700,860),(660,1000),(400,1040)]); n=len(P)-15; [stem(a,P[i:i+5],44,('#E8C27A','#C9954F')[(i//4)%2]) for i in range(0,n,4)]; [bloom(a,k,x,y,R,c) for k,x,y,R,c in(('rose',310,560,96,PK),('five',430,640,76,YE),('daisy',250,680,80,WD),('five',690,960,80,PI),('rose',590,1030,90,WH))]; [a.leaf(x,y,130,34,t,*GR) for x,y,t in((230,540,170),(360,470,-110),(800,960,-10),(690,1070,60))]
sea('anchor',3,'Anchor with roses|Άγκυρα με τριαντάφυλλα|Anker mit Rosen|Ancre et roses|Ancla con rosas|Ancora con rose|Âncora com rosas|Anker met rozen',anchor)
def mosf(a):
    a.rect(0,0,W,H,'#EFE3CC'); a.rect(40,40,920,1170,'#2F6D7A'); [a.rect(56+i*75,56,60,44,c) or a.rect(56+i*75,1150,60,44,c) for i in range(12) for c in(('#E4672A','#F6C95C','#FFF1DC')[i%3],)]; [a.rect(56,116+j*75,44,60,c) or a.rect(900,116+j*75,44,60,c) for j in range(14) for c in(('#F6C95C','#FFF1DC','#E4672A')[j%3],)]
    a.rect(115,115,770,1020,'#8CD3DA'); [a.wave for _ in()]; 
    def mf(x,y,k,s,cs):
        X=lambda u:x+s*u*k; a.poly([(X(-150),y),(X(-270),y-120*k),(X(-230),y),(X(-270),y+120*k)],cs[0]); a.poly([(X(-80),y-90*k),(X(20),y-190*k),(X(90),y-100*k)],cs[0]); a.curve([(X(-170),y),(X(-60),y-110*k),(X(100),y-120*k),(X(230),y),(X(100),y+120*k),(X(-60),y+110*k)],'#FFF1DC')
        for i in range(5): u=-120+i*48; h=(44,78,96,100,96)[i]*k; [a.poly([(X(u),y-h+q*h/1.5),(X(u+42),y-h*1.05+q*h/1.5),(X(u+42),y-h*1.05+(q+1)*h/1.5-6),(X(u),y-h+(q+1)*h/1.5-6)],cs[(i+q)%3]) for q in range(3)]
        a.el(X(150),y-26*k,28*k,28*k,'#FFFFFF'); a.el(X(152),y-26*k,14*k+2,14*k+2,'#1D2338')
    mf(480,360,1.05,1,('#E4672A','#F6A623','#FFD166')); mf(530,690,1.05,-1,('#2F5FA8','#5B9BD5','#BFE3F2')); mf(470,980,.85,1,('#C8476B','#F2A0B5','#FFE3EA')); [a.curve([(x,y),(x+50,y-26),(x+100,y),(x+150,y-26),(x+200,y),(x+150,y+10),(x+100,y+34),(x+50,y+10)],'#FFFFFF') for x,y in((150,190),(640,190),(150,540),(660,860),(150,1090),(640,1090))]
sea('mosaicfish',3,'Mosaic fish|Μωσαϊκό με ψάρια|Fisch-Mosaik|Mosaïque de poissons|Mosaico de peces|Mosaico di pesci|Mosaico de peixes|Vissenmozaïek',mosf)
def wtail(a):
    sky(a,'gold',720); rays(a,500,640,18,(200,360,560,900),(('#FFF0C2','#FFE2A0'),('#FFD27A','#FFC65C'),('#F9B870','#F6A851'),('#F2956A','#EE8656')),.3); a.el(500,640,200,200,'#F6872B'); waves(a,740,('#3E94BC','#2F7FA8','#256A92','#1F5A7F'),120,16,320)
    a.curve([(430,1000),(470,820),(460,660),(360,560),(200,520),(120,420),(260,400),(400,440),(500,520),(600,440),(740,400),(880,420),(800,520),(640,560),(540,660),(530,820),(570,1000)],'#33506F'); [a.curve(mir(s,((30,570),(130,490),(250,440),(320,440),(220,490),(110,540))),'#5F82A6') for s in(1,-1)]; a.curve([(340,1000),(380,930),(450,960),(500,920),(550,960),(620,930),(660,1000),(500,1040)],'#FFFFFF'); [a.curve([(x,y-26),(x+15,y+8),(x,y+22),(x-15,y+8)],'#BFE3F2') for x,y in((330,760),(250,680),(660,770),(750,690),(300,860),(700,860))]; gulls(a,((170,160,1),(800,140,1)))
sea('whaletail',2,'Whale tail at sunset|Ουρά φάλαινας στο ηλιοβασίλεμα|Walflosse bei Sonnenuntergang|Queue de baleine au couchant|Cola de ballena al atardecer|Coda di balena al tramonto|Cauda de baleia ao pôr do sol|Walvisstaart bij zonsondergang',wtail)
def ldragon(a):
    seabed(a,'sea'); bubbles(a,181,7); C,D,L='#F6A623','#C9722B','#FFE08A'; P=smooth([(690,260),(560,250),(470,340),(540,480),(640,600),(600,760),(440,840),(330,960),(430,1060),(520,1000)]); n=len(P)-15
    for i,(q,t,L_) in enumerate(((20,-150,190),(34,170,170),(48,150,160),(52,-20,180),(66,0,190),(80,20,190),(84,180,170),(96,150,170),(104,60,150),(116,170,130))): 
        if q<len(P): x,y=P[q]; [a.leaf(x,y,L_*k,40,t+u,('#6DB35F','#8CB36B')[i%2],'#3E8E50') for u,k in((-24,.9),(24,1))]
    for i in range(0,n,6): w=max(34,86*(1-max(0,i-60)/(n-30))); stem(a,P[i:i+7],w,(C,L)[(i//6)%2])
    a.curve([(600,180),(700,150),(790,190),(820,250),(980,290),(985,330),(820,320),(720,340),(620,320)],C); a.el(730,230,30,32,'#FFFFFF'); a.el(735,232,16,18,'#1D2338'); [a.leaf(x,y,120,34,t,*GR) for x,y,t in((640,190,-130),(700,160,-80),(620,300,150))]; coral(a,820,1190,.9,'#F2788C','#C8476B'); weed(a,120,1190,420,24,'#3E9E6A','#8CD6A4')
sea('seadragon',3,'Leafy sea dragon|Φυλλόμορφος δράκος της θάλασσας|Fetzenfisch|Dragon des mers feuillu|Dragón de mar foliáceo|Dragone foglia|Dragão-marinho-folhado|Grote zeedraak',ldragon)
# ---- food
def avoc(a):
    a.rect(0,0,W,H,'#FBD9C4'); [a.el(100+i*200+(j%2)*100-50,70+j*160,36,36,'#FFEBDD') for j in range(8) for i in range(6)]
    for x,y,s,p in((320,470,-1,1),(690,760,1,0)): P=lambda k:[(x,y-330*k),(x+110*k,y-250*k),(x+170*k,y-40*k),(x+220*k,y+130*k),(x+120*k,y+290*k),(x,y+320*k),(x-120*k,y+290*k),(x-220*k,y+130*k),(x-170*k,y-40*k),(x-110*k,y-250*k)]; a.curve(P(1),'#3E6B3A'); a.curve(P(.9),'#8CB84F'); a.curve(P(.78),'#E9F0A8'); a.el(x,y+110,112,116,'#8A5232' if p else '#D9D67A'); p and a.el(x-34,y+76,30,26,'#C98A5E')
    [a.leaf(x,y,190,50,t,*GR) for x,y,t in((640,200,-20),(640,200,-70),(280,1020,160),(280,1020,110))]
foo('avocado',1,'Avocado|Αβοκάντο|Avocado|Avocat|Aguacate|Avocado|Abacate|Avocado',avoc,10)
def pomeg(a):
    a.rect(0,0,W,H,'#D9ECE4'); a.el(500,1040,440,130,'#FFFFFF'); a.el(500,1026,350,90,'#EAF2F0'); a.el(360,470,270,275,'#C8303F'); a.curve([(300,220),(270,120),(330,160),(360,100),(390,160),(450,120),(420,220)],'#A9243A'); a.curve([(170,420),(220,310),(300,280),(250,380),(220,480)],'#E8606A'); a.el(650,800,290,280,'#C8303F'); a.el(650,800,250,240,'#FFF1D6')
    for t in range(0,360,72): x,y=650+142*cos(rad_(t-90)),800+136*sin(rad_(t-90)); [a.el(x+44*cos(rad_(q+t)),y+44*sin(rad_(q+t)),30,30,'#E4405F') for q in(0,120,240)]
    [a.el(650+u,800+v,28,28,'#C42848') for u,v in((-28,-16),(28,-16),(0,30))]; [a.el(x,y,32,30,'#E4405F') for x,y in((180,1000),(250,1050),(330,1010))]; [a.leaf(x,y,200,48,t,*GR) for x,y,t in((700,200,-30),(700,200,20),(700,200,70))]
foo('pomegranate',1,'Pomegranates|Ρόδια|Granatäpfel|Grenades|Granadas|Melograni|Romãs|Granaatappels',pomeg,9.5)
def strawb(a):
    a.rect(0,0,W,H,'#FFF1C9'); 
    def b(x,y,k): a.curve([(x,y+190*k),(x-130*k,y+40*k),(x-150*k,y-80*k),(x-80*k,y-150*k),(x+80*k,y-150*k),(x+150*k,y-80*k),(x+130*k,y+40*k)],'#E4405F'); [a.el(x+u*k,y+v*k,14*k+4,18*k+4,'#FFE08A') for u,v in((-70,-60),(0,-70),(70,-60),(-40,10),(40,10),(0,90))]; [a.leaf(x,y-140*k,130*k,34*k,t,*GR) for t in(170,130,90,50,10)]; stem(a,[(x,y-140*k),(x+20,y-240*k)],24,'#4F9E58')
    b(290,360,1.15); b(720,480,1.15); b(320,900,1.15); b(740,1010,1); [bloom(a,'five',x,y,80,('#FFFFFF','#FFF1C2','#F6B72F')) for x,y in((560,150),(530,760),(110,650),(900,740))]
foo('strawberries',1,'Strawberries|Φράουλες|Erdbeeren|Fraises|Fresas|Fragole|Morangos|Aardbeien',strawb,9.5)
def lemonade(a):
    room(a,'tiles','#FFFFFF','#DDEBF5','#5B9BD5','#FFE08A',880); a.curve([(330,330),(690,330),(720,480),(700,900),(660,1000),(360,1000),(320,900),(300,480)],'#EAF6F8'); a.curve([(316,480),(706,480),(690,890),(652,984),(368,984),(332,890)],'#FFE98A'); stem(a,smooth([(690,430),(860,460),(860,760),(690,800)])[:43],40,'#BFD9E3'); a.poly([(330,340),(250,300),(330,400)],'#EAF6F8'); L=lambda x,y,r:(a.el(x,y,r,r,'#F6C95C'),a.el(x,y,r*.84,r*.84,'#FFF6C9'),[a.poly([(x,y)]+[(x+r*.72*cos(rad_(t+q)),y+r*.72*sin(rad_(t+q))) for q in(8,30,52)],'#FFD23F') for t in range(0,360,60)]); L(430,620,86); L(590,760,86); L(440,880,70); [a.rr(x,y,74,74,14,'#FFFFFF') for x,y in((560,540),(470,490))]; [a.leaf(x,y,150,44,t,*GR) for x,y,t in((560,470,-60),(560,470,-110),(560,470,-20))]
    L(170,1040,110); L(850,1080,110); a.rr(120,560,130,300,16,'#EAF6F8'); a.rr(130,660,110,190,14,'#FFE98A'); stem(a,[(200,840),(240,470)],22,'#E4574F')
foo('lemonade',2,'Homemade lemonade|Σπιτική λεμονάδα|Hausgemachte Limonade|Citronnade maison|Limonada casera|Limonata fatta in casa|Limonada caseira|Zelfgemaakte limonade',lemonade)
def spag(a):
    a.rect(0,0,W,H,'#FFFFFF'); [a.rect(i*200,0,100,H,'#F2A09A') for i in range(5)]; [a.rect(i*200+(0 if j%2 else 100),j*180,100,90,'#E4574F' if j%2 else '#F2A09A') for j in range(7) for i in range(5)]; a.el(500,650,430,400,'#2F6D9C'); a.el(500,650,390,362,'#FFFFFF'); [stem(a,arc(500+270*cos(rad_(t)),650+240*sin(rad_(t)),500+270*cos(rad_(t+75)),650+240*sin(rad_(t+75)),-60),34,('#FFE08A','#F6C95C')[i%2]) for i,t in enumerate(range(0,360,36))]; a.el(500,650,235,205,'#FFE08A'); [stem(a,arc(330+i*20,560+i*50,660-i*10,580+i*44,(40,-40)[i%2]),28,'#F6C95C') for i in range(4)]; a.curve([(340,620),(400,510),(520,490),(650,540),(680,660),(600,760),(460,780),(350,720)],'#D9402F'); [a.el(x,y,52,48,'#8A4A2E') for x,y in((430,600),(550,580),(500,690),(610,670))]; [a.leaf(500,520,110,38,t,*GR) for t in(-150,-90,-30)]
    a.rect(60,760,30,400,'#A9B4C4') ; a.rr(40,560,70,220,20,'#A9B4C4'); a.rect(906,760,34,400,'#A9B4C4'); a.curve([(900,780),(890,600),(930,530),(950,600),(944,780)],'#C9D3DB')
foo('spaghetti',2,'Spaghetti|Μακαρονάδα|Spaghetti|Spaghettis|Espaguetis|Spaghetti|Esparguete|Spaghetti',spag)
def waffle(a):
    a.rect(0,0,W,H,'#D9E8F5'); a.el(500,660,440,420,'#FFFFFF'); a.el(500,660,380,360,'#EAF0F6'); a.rr(210,380,560,540,70,'#D9953A'); [a.rr(250+i*126,420+j*122,102,98,14,('#F2C27A','#E8B05C')[(i+j)%2]) for j in range(4) for i in range(4)]; a.curve([(330,470),(480,430),(640,490),(690,600),(640,650),(650,760),(590,770),(570,680),(440,690),(420,800),(360,790),(370,670),(300,590)],'#8A4A2E'); a.el(500,560,110,90,'#FFFFFF'); a.el(470,520,60,50,'#FFF6E6'); a.curve([(580,560),(528,500),(545,465),(615,465),(632,500)],'#E4405F'); a.poly([(545,470),(580,440),(615,470),(580,486)],'#4F9E58'); [a.el(x,y,32,32,'#4F5FB8') for x,y in((300,860),(360,880),(700,850),(160,650),(840,700))]; [a.leaf(500,500,100,34,t,*GR) for t in(-120,-60)]; vessel(a,'jug',150,60,.7,'#C98A4B','#8A5232','#FFF1D6')
foo('waffle',2,'Waffle with berries|Βάφλα με φρούτα|Waffel mit Beeren|Gaufre aux fruits|Gofre con frutas|Waffle ai frutti di bosco|Waffle com frutos|Wafel met fruit',waffle)
def chocs(a):
    a.rect(0,0,W,H,'#F7C6D3'); a.curve([(500,1190),(60,700),(50,380),(230,190),(420,220),(500,330),(580,220),(770,190),(950,380),(940,700)],'#A9243A'); a.curve([(500,1110),(120,680),(110,400),(250,260),(410,290),(500,410),(590,290),(750,260),(890,400),(880,680)],'#FFF1DC'); B,M,L='#5A3018','#8A4A2E','#C98A5E'
    P=((240,400),(400,440),(600,440),(760,400),(200,570),(350,600),(500,590),(650,600),(800,570),(300,760),(440,760),(570,760),(700,760),(410,920),(590,920),(500,1030)); r=66
    for i,(x,y) in enumerate(P):
        k=i%5; c=(B,M,L)[i%3]; e=('#FFE9C8','#F2A0B5','#FFD166')[(i*2)%3]
        if k==0: a.el(x,y,r,r,c); a.el(x,y,r*.62,r*.62,e); a.el(x,y,r*.3,r*.3,c)
        elif k==1: a.rr(x-58,y-56,116,112,20,c); [a.rect(x-58,y-30+q*42,116,20,e) for q in(0,1)]
        elif k==2: heart(a,x,y,1.45,c); heart(a,x,y,.7,e)
        elif k==3: a.el(x,y,r,r,c); star(a,x,y,r*.75,e,6,.55)
        else: a.poly([(x+r*1.05*cos(q*pi/3),y+r*1.05*sin(q*pi/3)) for q in range(6)],c); a.el(x,y,28,28,e)
    [bloom(a,'rose',x,y,96,c) for x,y,c in((110,1100,PK),(890,1100,PK))]; [heart(a,x,y,.9,'#FFFFFF') for x,y in((500,120),(80,120),(920,120))]
foo('chocolates',3,'Box of chocolates|Κουτί με σοκολατάκια|Pralinenschachtel|Boîte de chocolats|Caja de bombones|Scatola di cioccolatini|Caixa de bombons|Doos bonbons',chocs)
def bento(a):
    a.rect(0,0,W,H,'#DDE9D3'); [a.poly([(x,y-40),(x+40,y),(x,y+40),(x-40,y)],'#EDF5E6') for x in range(50,1001,180) for y in range(60,1251,190)]; a.rr(80,220,840,800,70,'#A9343A'); a.rr(110,250,780,740,50,'#33363F'); [a.rr(x,y,w,h,26,c) for x,y,w,h,c in((130,270,360,340,'#FFF1DC'),(510,270,360,340,'#E3F0C0'),(130,630,480,340,'#FBE0B8'),(630,630,240,340,'#FFE3EA'))]
    for x,y in((220,440),(400,440)): a.poly([(x,y-120),(x+84,y+90),(x-84,y+90)],'#FFFFFF'); a.rect(x-34,y+20,68,72,'#2B3A33'); [a.el(x+u,y-20,11,12,'#33241F') for u in(-20,20)]
    for x,y in((590,360),(700,360),(800,360),(590,500),(700,500),(800,500)): a.el(x,y,50,50,'#2B3A33'); a.el(x,y,38,38,'#FFFFFF'); a.el(x,y,18,18,('#F6872B','#6DB35F','#E4405F')[(x+y)//10%3])
    a.curve([(160,800),(200,700),(320,680),(400,740),(390,830),(280,870),(190,860)],'#F6A66A'); [a.curve([(190+i*62,850-i*8),(200+i*62,700-i*4),(218+i*62,700-i*4),(212+i*62,850-i*8)],'#FFF1DC') for i in range(3)]; [a.el(x,y,52,40,'#FFD23F') or a.el(x,y,30,20,'#FFE98A') for x,y in((470,720),(540,800),(470,880))]; [a.el(x,900,38,38,'#6DB35F') or a.el(x,872,28,24,'#8CCB74') for x in(200,300,380)]; [bloom(a,'five',x,y,50,c) for x,y,c in((700,710,PI),(800,780,YE),(700,860,PI),(800,920,YE))]
    [a.poly([(120+u,1080),(880,1050+u*.4),(880,1072+u*.4),(120+u,1108)],'#7A3A24') for u in(0,)]; a.poly([(130,1150),(880,1120),(880,1144),(130,1178)],'#7A3A24'); a.rr(760,60,170,110,50,'#5B9BD5'); a.el(845,80,70,22,'#8CB36B'); a.rr(90,60,300,50,24,'#A9343A') if 0 else None
foo('bento',3,'Bento box|Μπέντο|Bento-Box|Boîte à bento|Caja bento|Bento|Caixa bento|Bentobox',bento)
