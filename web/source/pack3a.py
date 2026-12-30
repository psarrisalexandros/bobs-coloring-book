"""Pictures 241 to 340, first part: animals and birds."""
PACK[0]=3
def ani(id,lv,n,f,r=None): pic(id,'animals',lv,n,P_(f),r)
def brd(id,lv,n,f,r=None): pic(id,'birds',lv,n,P_(f),r)
ani('donkey',1,'Donkey with a blanket|Γαϊδουράκι|Esel mit Decke|Âne et sa couverture|Burrito con manta|Asinello con coperta|Burrinho com manta|Ezel met deken',lambda a:(ground(a,'meadow'),walk(a,'#9B938C','#6E655F','#E6DFD6',x=440,g=1060,bw=250,bh=140,leg=180,lw=74,nk=(290,-230),nw=125,hr=104,mz=(96,34,74,60),ear='tall',mane='#4A413C',cloth=('#E4672A','#FFD166','#2F6DA8')),extras(a,'flowers')))
ani('buffalo',1,'Buffalo on the plain|Βουβάλι στην πεδιάδα|Büffel in der Prärie|Bison dans la plaine|Búfalo en la pradera|Bufalo nella prateria|Búfalo na pradaria|Bizon op de vlakte',lambda a:(ground(a,'savanna'),walk(a,'#7A4F34','#573522','#A97A56',x=450,g=1070,bw=290,bh=170,leg=130,lw=84,nk=(290,-20),nw=210,hr=130,mz=(104,60,82,62),mc='#C99B78',ear='rd',horn='bull',hump=((120,-90,150,120),)),extras(a,'grass')),9.5)
crit('skunk',2,'Skunk in the garden|Μεφίτιδα στον κήπο|Stinktier im Garten|Mouffette au jardin|Mofeta en el jardín|Moffetta in giardino|Doninha-fedorenta no jardim|Stinkdier in de tuin','meadow','flowers',f='#3A3F4E',d='#282C38',l='#FFFFFF',ear='round',face='blaze',tail='bushy',muz='short',hw=235,hh=200)
crit('moose',2,'Moose|Άλκη|Elch|Élan|Alce|Alce|Alce|Eland',lambda a:(sky(a,'mint',640),[pine(a,x,y,k,'#4F9E7A','#2F7D5C') for x,y,k in((90,900,2),(910,900,2.1),(270,820,1.2),(740,820,1.2))],a.wave(820,18,760,.2,'#A9D77F'),a.wave(1050,14,560,.5,'#7FBF68')),'shrooms',f='#8A5F40',d='#6B4429',l='#D9B793',ear='side',horn='antler',muz='wide',hw=215,hh=225)
def sloth(a):
    ground(a,'jungle'); a.curve([(-40,250),(300,210),(700,260),(1040,200),(1040,290),(700,350),(300,300),(-40,340)],'#8A5A3C'); F,D,L='#B08D68','#8A6A48','#EBD9BE'
    a.curve([(330,560),(300,760),(360,900),(500,950),(640,900),(700,760),(670,560),(500,500)],F); a.curve([(420,640),(410,780),(500,860),(590,780),(580,640),(500,610)],L)
    for s in(1,-1): stem(a,smooth([(500+s*150,640),(500+s*240,460),(500+s*200,270)])[:29],78,F); stem(a,smooth([(500+s*140,840),(500+s*330,700),(500+s*360,270)])[:29],78,D); [a.rr(500+s*u-13,215,26,80,12,'#FFF6E6') for u in(180,216,340,376)]
    a.el(500,480,185,160,F); a.el(500,490,140,122,L); [a.curve(mir(s,((30,450),(80,430),(130,480),(120,530),(80,500),(40,490))),D) for s in(1,-1)]; [a.el(500+s*66,472,24,28,'#33241F') or a.el(500+s*66+8,462,9,9,'#FFFFFF') for s in(1,-1)]; a.curve([(465,520),(500,508),(535,520),(518,548),(500,554),(482,548)],'#33241F'); a.curve([(440,565),(500,585),(560,565),(530,600),(500,606),(470,600)],'#C8476B'); extras(a,'tropic')
ani('sloth',2,'Sleepy sloth|Νυσταγμένος βραδύποδας|Verschlafenes Faultier|Paresseux endormi|Perezoso dormilón|Bradipo assonnato|Preguiça sonolenta|Slaperige luiaard',sloth)
crit('gorilla',1,'Gorilla|Γορίλας|Gorilla|Gorille|Gorila|Gorilla|Gorila|Gorilla','jungle',None,f='#4A5160',d='#363C49',l='#A3A9B5',ear='round',face='heart',muz='wide',hw=250,hh=220)
def seal(a):
    sky(a,'grey',560); a.poly([(-20,760),(180,520),(400,700),(640,480),(1020,740),(1020,800),(-20,800)],'#B9D3EE'); a.wave(720,14,500,.2,'#5FAFCF'); a.wave(860,16,640,.4,'#EAF2FA'); a.curve([(130,1080),(60,980),(20,1000),(40,1100),(20,1190),(110,1170),(180,1120)],'#6F7F97')
    a.curve([(140,1100),(300,960),(500,880),(560,700),(620,560),(760,520),(860,620),(850,760),(820,900),(840,1060),(760,1140),(400,1160),(200,1150)],'#8C9BB0'); a.curve([(620,760),(720,800),(820,760),(800,900),(810,1050),(740,1130),(520,1140),(620,980)],'#E3EAF2'); a.curve([(520,1010),(620,1050),(560,1190),(440,1200),(420,1160)],'#6F7F97')
    a.el(740,650,150,135,'#8C9BB0'); [a.el(740+u,630,28,32,'#1D2338') or a.el(740+u+9,619,11,11,'#FFFFFF') for u in(-50,70)]; a.el(715,705,46,34,'#E3EAF2'); a.same(); a.el(785,705,46,34,'#E3EAF2'); a.el(750,680,26,20,'#1D2338'); fish(a,250,850,.6,1,'#F6872B','#FFFFFF','#E4672A',1); [a.el(x,y,15,15,'#FFFFFF') for x,y in((90,100),(300,60),(500,160),(720,90),(910,170),(200,280),(420,340),(860,360))]
ani('seal',1,'Seal on the ice|Φώκια στον πάγο|Robbe auf dem Eis|Phoque sur la glace|Foca en el hielo|Foca sul ghiaccio|Foca no gelo|Zeehond op het ijs',seal,10)
def croc(a):
    ground(a,'pond'); a.wave(930,14,620,.3,'#8CCB74'); C,D,L='#5FAE6B','#3E8A52','#E3F0C0'
    a.curve([(40,1040),(150,900),(330,820),(560,810),(700,870),(700,1010),(560,1060),(300,1060),(160,1040)],C); [a.poly([(150+i*78,905-min(i,3)*28+max(0,i-4)*10),(185+i*78,840-min(i,3)*26+max(0,i-4)*8),(230+i*78,885-min(i,3)*22+max(0,i-4)*10)],D) for i in range(7)]; a.curve([(200,1035),(400,1010),(640,1010),(600,1065),(300,1070)],L)
    a.curve([(600,850),(660,760),(760,760),(800,840),(960,870),(980,930),(800,960),(640,980)],C); a.curve([(660,960),(800,950),(980,925),(960,1000),(800,1030),(660,1020)],D); [a.poly([(790+i*44,945-i*5),(822+i*44,942-i*5),(806+i*44,985-i*5)],'#FFFFFF') for i in range(4)]; a.el(710,770,56,54,C); a.el(715,768,36,36,'#FFE08A'); a.el(722,770,18,22,'#1D2338'); a.el(940,880,15,12,'#33241F'); [a.rr(x,1000,84,130,30,D) for x in(260,560)]; [lilypad(a,x,y,r) for x,y,r in((130,1190,110),(830,1160,140))]; lotus(a,830,1146,135)
ani('crocodile',1,'Smiling crocodile|Χαμογελαστός κροκόδειλος|Lächelndes Krokodil|Crocodile souriant|Cocodrilo sonriente|Coccodrillo sorridente|Crocodilo sorridente|Lachende krokodil',croc,9.5)
def snake(a):
    ground(a,'jungle'); P=[]; 
    for i in range(121): t=i/120*3.5*pi; r=70+i*2.55; P.append((500+r*cos(t),700+r*.9*sin(t)))
    for i in range(0,120,5): stem(a,P[i:i+6],90,('#2F9C95','#F6C95C','#E4672A','#FFF1D6')[(i//5)%4])
    x,y=P[0]; a.el(500,700,40,36,'#CDEBD6') if 0 else None; hx,hy=P[-1]; a.curve([(hx-70,hy+30),(hx-60,hy-70),(hx+20,hy-150),(hx+110,hy-130),(hx+130,hy-40),(hx+60,hy+30)],'#2F9C95'); a.el(hx+50,hy-80,26,28,'#FFFFFF'); a.el(hx+54,hy-78,14,17,'#1D2338'); a.poly([(hx+120,hy-90),(hx+200,hy-120),(hx+176,hy-90),(hx+205,hy-66)],'#E4405F'); bfly(a,240,220,1,'#F2788C','#FFC2CC')
ani('snake',3,'Coiled snake|Κουλουριασμένο φίδι|Zusammengerollte Schlange|Serpent enroulé|Serpiente enroscada|Serpente arrotolato|Cobra enrolada|Opgerolde slang',snake)
def dragonfly(a):
    sky(a,'mint',1250); a.el(500,560,420,440,'#F6FBEA'); [stem(a,[(x,1260),(x,h)],20,'#4F9E58') for x,h in((90,700),(180,820),(830,800),(920,660))]; [a.rr(x-24,h-120,48,130,24,'#8A5232') for x,h in((90,700),(180,820),(830,800),(920,660))]
    for s in(1,-1):
        a.curve(mir(s,((20,430),(180,300),(400,270),(450,330),(360,400),(160,470))),'#9CC7F5'); a.curve(mir(s,((70,430),(200,335),(380,305),(400,335),(320,375),(150,435))),'#DDEFFC'); a.curve(mir(s,((20,500),(180,470),(380,520),(430,590),(350,630),(150,580))),'#A9E8E0'); a.curve(mir(s,((70,515),(190,500),(350,545),(375,585),(310,600),(140,555))),'#E6FAF7')
    for i in range(7): w=40-i*3; a.rr(500-w,530+i*76,2*w,72,28,('#2F6DA8','#5FC9C4')[i%2])
    a.el(500,450,66,96,'#2F6DA8'); a.el(500,340,60,52,'#5FC9C4'); [a.el(500+s*48,322,40,44,'#E4672A') for s in(1,-1)]; lilypad(a,500,1170,240); lotus(a,500,1160,160)
ani('dragonfly',2,'Dragonfly|Λιβελούλα|Libelle|Libellule|Libélula|Libellula|Libélula|Libel',dragonfly)
def beehive(a):
    a.rect(0,0,W,H,'#FFE9A8'); s=130; h=s*.866
    for j in range(-1,8):
        for i in range(-1,6): x,y=i*2*h+(j%2)*h,j*1.5*s; a.poly([(x+s*.95*sin(k*pi/3),y-s*.95*cos(k*pi/3)) for k in range(6)],('#F6B72F','#FFD23F','#F6A623')[(i+j*2)%3])
    for x,y,k in((300,330,2),(720,660,2.2),(280,980,1.9)): bee(a,x,y,k); a.el(x+36*k,y-8*k,16,16,'#1D2338'); 
    [bloom(a,'daisy',x,y,R,('#FFFFFF','#EAF0F8','#F6872B')) for x,y,R in((790,220,120),(130,680,100),(700,1090,120))]
ani('honeybees',2,'Honey bees|Μελισσούλες στην κηρήθρα|Honigbienen|Abeilles et miel|Abejas y miel|Api e miele|Abelhas e mel|Honingbijen',beehive)
def moth(a):
    a.rect(0,0,W,H,'#2B2350'); rosette(a,500,600,[('d',485,'#3E3470'),('t',28,430,478,('#F6C95C','#F2A0B5')),('d',425,'#4F4588')]); [star(a,x,y,34,'#FFE08A',inn=.5) for x,y in((90,90),(910,90),(90,1170),(910,1170),(500,55),(500,1150))]
    for s in(1,-1):
        a.curve(mir(s,((10,520),(120,330),(330,230),(460,260),(430,420),(330,560),(120,620))),'#C8693A'); a.curve(mir(s,((60,510),(150,370),(330,275),(420,300),(390,410),(300,520),(130,580))),'#F2C27A'); a.curve(mir(s,((10,600),(180,610),(320,660),(360,800),(260,930),(120,900),(30,760))),'#8F2F4A'); a.curve(mir(s,((60,640),(180,650),(290,700),(310,800),(240,880),(130,840))),'#F2A0B5')
        for x,y,r,cs in((270,410,72,('#7A3B2A','#FFF1DC','#2F6DA8','#1D2338')),(200,765,66,('#5A1F33','#FFE08A','#2F9C95','#1D2338'))): [a.el(500+s*x,y,r*q,r*q,c) for q,c in zip((1,.78,.54,.28),cs)]
        [a.el(500+s*x,y,20,20,c) for x,y,c in((380,300,'#E4672A'),(140,440,'#E4672A'),(150,560,'#E4672A'),(290,870,'#8F2F4A'))]; stem(a,arc(500+s*20,390,500+s*150,190,s*-40),22,'#F6C95C')
    for i in range(6): w=44-i*4; a.rr(500-w,470+i*62,2*w,60,24,('#F2C27A','#7A3B2A')[i%2])
    a.el(500,430,54,58,'#7A3B2A'); [a.el(500+s*24,420,13,15,'#FFF1DC') for s in(1,-1)]
ani('moonmoth',3,'Moonlight butterfly|Πεταλούδα της νύχτας|Nachtfalter|Papillon de nuit|Mariposa nocturna|Farfalla notturna|Borboleta da noite|Nachtvlinder',moth)
crit('corgi',1,'Corgi|Κόργκι|Corgi|Corgi|Corgi|Corgi|Corgi|Corgi','meadow','flowers',f='#E8954A',d='#C9702B',l='#FFFFFF',ear='point',face='blaze',muz='short',neck=('collar','#2F6DA8','#FFD25E'),hw=250,hh=205)
crit('siamese',3,'Siamese cat|Γάτα του Σιάμ|Siamkatze|Chat siamois|Gato siamés|Gatto siamese|Gato siamês|Siamese kat',lambda a:(a.rect(0,0,W,H,'#D9E8F5'),halo(a,('#8A62C8','#D3C3F2','#F6F1FB','#5B9BD5'),470,500,430,16,2)),'tropic',f='#EAD9C4',d='#6B4C3E',l='#FFF6EA',ear='point',inner='#6B4C3E',iris='#5B9BD5',marks='points',tail='thin',paws='#6B4C3E',muz='short')
def kanga(a):
    ground(a,'savanna'); F,D,L='#C98A55','#A56A3A','#F6E3C6'; stem(a,smooth([(620,960),(800,1040),(960,1130)])[:29],70,D); a.curve([(480,480),(620,600),(740,820),(700,1020),(560,1080),(400,1060),(340,900),(360,680),(400,520)],F); a.curve([(420,620),(520,640),(560,800),(520,1000),(400,1010),(370,880),(380,720)],L)
    a.curve([(540,880),(700,860),(760,960),(690,1080),(560,1070),(500,980)],F); a.rr(420,1070,320,64,30,D)
    for u in(0,60): a.curve([(400+u,330),(370+u,180),(420+u,130),(470+u,200),(470+u,330)],F); a.curve([(412+u,310),(396+u,200),(420+u,170),(446+u,220),(446+u,310)],'#F2C6B0')
    a.el(420,390,118,104,F); a.el(320,425,84,58,L); a.el(256,405,24,20,'#33241F'); a.el(395,365,24,28,'#33241F'); a.el(388,355,10,10,'#FFFFFF'); stem(a,smooth([(430,640),(330,700),(300,800)])[:29],44,D); a.el(440,850,72,70,F); [a.curve([(410+u,800),(400+u,720),(430+u,710),(444+u,800)],F) for u in(0,44)]; a.el(424,850,13,15,'#33241F'); a.el(388,872,17,13,'#33241F'); a.curve([(350,880),(440,910),(560,870),(570,960),(500,1020),(400,1010),(350,960)],'#E3C49C'); extras(a,'grass')
ani('kangaroo',2,'Kangaroo and joey|Καγκουρό με το μικρό του|Känguru mit Jungem|Kangourou et son petit|Canguro y su cría|Canguro e cucciolo|Canguru e filhote|Kangoeroe met jong',kanga)
def unicorn(a):
    a.rect(0,0,W,H,'#D9D0F2'); rays(a,500,520,22,(260,420,600,900),(('#FFF6DC','#FFFFFF'),('#FBE0EA','#FDEFF4'),('#D9D0F2','#E6DFF7'),('#BFD4F2','#CFE0F7')),.5); a.wave(960,18,700,.3,'#A9DDB6'); a.wave(1110,12,540,.6,'#7CC49A')
    walk(a,'#FFFFFF','#E3DCF2','#F3EFFA',x=430,g=1080,bw=225,bh=130,leg=210,lw=62,nk=(270,-270),nw=120,hr=95,mz=(86,36,58,48),ear='pt',tail=None,hoof='#F6C95C',belly=False)
    for i,c in enumerate(('#F2788C','#FFD166','#8FD9D1','#A987DC','#7EC3EA')): a.leaf(655-i*24,455+i*52,190,40,150-i*4,c,c)
    for i,c in enumerate(('#F2788C','#FFD166','#8FD9D1')): stem(a,smooth([(230,740),(130-i*36,760+i*8),(120-i*36,900),(60+i*30,1000)])[:43],40,c)
    a.poly([(690,460),(735,455),(790,290)],'#F6C95C'); a.curve([(630,470),(680,415),(745,425),(705,455),(665,500)],'#F2788C'); a.el(722,488,19,22,'#33241F'); [star(a,x,y,38,'#F6C95C',inn=.5) for x,y in((130,180),(330,110),(620,130),(900,230),(90,430),(880,700))]; extras(a,'flowers')
ani('unicorn',3,'Unicorn|Μονόκερος|Einhorn|Licorne|Unicornio|Unicorno|Unicórnio|Eenhoorn',unicorn)
# birds
def macaws(a):
    ground(a,'jungle')
    for x,s,b,w,w2,be in((310,1,'#E4473A','#F6C95C','#2F6DA8','#E4473A'),(690,-1,'#2F6DA8','#2F9C95','#1F4F80','#F6C95C')):
        P=lambda *q:[(x+s*u,v) for u,v in q]; [a.leaf(x-s*(40-i*26),760,360-i*30,34,90+s*(6-i*4),(w2,b,w)[i],(b,w2,w2)[i]) for i in range(3)]
        a.curve(P((10,220),(110,280),(130,430),(110,640),(20,790),(-70,760),(-130,560),(-110,340)),b); a.curve(P((60,420),(110,460),(100,640),(20,780),(0,600)),be); a.curve(P((-40,400),(-130,480),(-140,660),(-60,820),(-10,640)),w); a.curve(P((-70,520),(-134,560),(-138,680),(-60,820),(-40,660)),w2)
        a.el(x+s*20,290,118,115,b); a.curve(P((50,230),(110,260),(100,340),(40,350),(20,290)),'#FFFFFF'); a.el(x+s*60,280,18,20,'#1D2338'); a.curve(P((100,240),(170,270),(180,350),(150,390),(130,340),(100,340)),'#33363F'); [a.rr(x+s*u-15,780,30,60,12,'#7A6A5A') for u in(-30,30)]
    branch(a,830,'green'); extras(a,'tropic')
brd('macaws',3,'Two macaws|Δύο παπαγάλοι μακάο|Zwei Aras|Deux aras|Dos guacamayos|Due ara|Duas araras|Twee ara’s',macaws)
def puffin(a):
    sky(a,'day',560); waves(a,560,('#7CC4DE','#4FA9C4','#3E94BC'),120,12,320); a.curve([(-40,1000),(300,930),(700,950),(1040,1020),(1040,1300),(-40,1300)],'#8CCB74'); a.curve([(500,330),(690,420),(720,700),(620,930),(500,970),(380,930),(280,700),(310,420)],'#2B2F3A'); a.curve([(500,520),(620,580),(640,740),(570,910),(500,935),(430,910),(360,740),(380,580)],'#FFFFFF'); [a.curve(mir(s,((190,520),(260,640),(250,800),(180,880),(170,700))),'#454B5C') for s in(1,-1)]
    a.el(500,340,180,165,'#2B2F3A'); [a.el(500+s*82,345,84,98,'#FFFFFF') for s in(1,-1)]; [a.el(500+s*86,320,24,28,'#1D2338') or a.el(500+s*86+8,310,10,10,'#FFFFFF') for s in(1,-1)]; a.curve([(500,290),(560,340),(550,420),(500,470),(450,420),(440,340)],'#F6872B'); a.poly([(446,350),(554,350),(552,390),(448,390)],'#FFD166'); [a.curve([(500+s*30,960),(500+s*110,960),(500+s*140,1020),(500+s*20,1020)],'#F6872B') for s in(1,-1)]; gulls(a,((150,180,1),(860,130,.9))); [daisy(a,x,y,46,'#FFFFFF') for x,y in((130,1100),(330,1160),(690,1150),(880,1110))]
brd('puffin',1,'Puffin|Θαλασσοψιττακός|Papageientaucher|Macareux|Frailecillo|Pulcinella di mare|Papagaio-do-mar|Papegaaiduiker',puffin,10)
def wood(a):
    ground(a,'forest'); a.poly([(560,0),(860,0),(900,1260),(520,1260)],'#A9764B'); [a.curve([(x,y),(x+24,y+60),(x+4,y+130),(x-20,y+60)],'#8A5A3C') for x,y in((640,80),(800,160),(780,420),(840,640),(620,900),(760,980),(850,880))]; a.el(650,360,62,76,'#5A3A2A')
    a.curve([(400,460),(520,520),(560,680),(520,840),(440,960),(380,1000),(330,900),(300,700),(330,540)],'#2B2F3A'); a.curve([(480,520),(556,600),(560,720),(520,840),(470,780),(450,640)],'#F6F1E6'); a.curve([(330,560),(420,600),(440,740),(400,900),(330,860),(300,700)],'#454B5C'); [a.rect(x,y,w,20,'#FFFFFF') for x,y,w in((325,660,90),(318,730,100),(326,800,84))]; a.poly([(380,960),(440,930),(420,1130),(380,1100)],'#454B5C')
    a.el(430,420,110,100,'#FFFFFF'); a.curve([(330,440),(300,330),(360,260),(470,300),(530,380),(440,370)],'#E4473A'); a.el(470,410,20,22,'#1D2338'); a.poly([(525,392),(640,372),(530,432)],'#6F7A8C'); a.curve([(340,450),(430,470),(500,480),(430,510),(350,490)],'#2B2F3A'); extras(a,'shrooms')
brd('woodpecker',2,'Woodpecker at work|Δρυοκολάπτης|Specht bei der Arbeit|Pic au travail|Pájaro carpintero|Picchio al lavoro|Pica-pau a trabalhar|Specht aan het werk',wood)
def cranes(a):
    a.rect(0,0,W,H,'#F7E3D0'); a.el(500,420,330,330,'#E4574F'); [a.curve([(x-150,y),(x-90,y-34),(x,y-40),(x+90,y-34),(x+150,y),(x+60,y+24),(x-60,y+24)],'#FFFFFF') for x,y in((180,140),(850,240),(140,470))]; waves(a,980,('#5FAFCF','#4A9CC0','#3A86AA'),90,12,300)
    for x,s in((195,1),(805,-1)):
        P=lambda *q:[(x+s*u,v) for u,v in q]; [stem(a,[(x+s*u,900),(x+s*u,1130)],16.5,'#33363F') for u in(-30,30)]; a.curve(P((-150,860),(-230,980),(-180,1000),(-90,900),(-40,860)),'#33363F'); a.curve(P((-150,800),(-60,700),(70,690),(120,770),(60,880),(-60,910),(-140,880)),'#FFFFFF')
        a.curve(P((-120,790),(-220,600),(-250,430),(-160,520),(-60,640),(30,740)),'#FFFFFF'); [a.curve(P((-222+i*44,470+i*52),(-262+i*40,400+i*52),(-226+i*44,380+i*56),(-180+i*46,520+i*50)),'#33363F') for i in range(3)]
        a.poly(P(*smooth([(60,760),(150,640),(120,500),(180,400)])[:43])+P(*[(u+34,v+6) for u,v in reversed(smooth([(60,760),(150,640),(120,500),(180,400)])[:43])]),'#33363F'); a.el(x+s*195,385,44,40,'#FFFFFF'); a.curve(P((160,370),(195,335),(232,365),(195,375)),'#C8332B'); a.poly(P((230,376),(290,350),(236,398)),'#8A94A4') if s>0 or True else 0; a.el(x+s*205,388,9,10,'#1D2338')
    [bloom(a,'five',x,y,R,(('#F7A8C4','#FFFFFF','#FFE08A'),PI)[i%2]) for i,(x,y,R) in enumerate(((70,1160,70),(180,1200,60),(930,1160,70),(820,1200,60),(500,1190,66)))]
brd('cranes',3,'Dancing cranes|Γερανοί που χορεύουν|Tanzende Kraniche|Grues dansantes|Grullas danzantes|Gru danzanti|Grous dançantes|Dansende kraanvogels',cranes)
bird('hoopoe',2,'Hoopoe|Τσαλαπετεινός|Wiedehopf|Huppe|Abubilla|Upupa|Poupa|Hop',lambda a:(sky(a,'gold',760),sun(a,200,200,80,'#F6872B'),a.wave(700,20,800,.2,'#C9B45F'),a.wave(960,16,640,.6,'#A9B45F')),'green',back='#E8A46B',wing='#2B2F3A',belly='#F9D9B8',crown='#E8A46B',beak='#4A4A52',bl=2,post=lambda a:([(a.leaf(600-i*4,315,190,26,-150+i*24,'#E8954A','#F6C27A',.7),a.el(600-i*4+178*cos(rad_(-150+i*24)),315+178*sin(rad_(-150+i*24)),20,20,'#2B2F3A')) for i in range(5)],a.el(630,385,112,104,'#E8A46B'),a.el(662,370,25,25,'#FFFFFF'),a.el(666,370,15,15,'#1D2338'),a.poly([(728,350),(900,430),(725,404)],'#4A4A52')))
def duckl(a):
    ground(a,'pond')
    for x,y,k,c,d in((330,760,1.25,'#FFD23F','#F6B72F'),(760,800,.85,'#FFE27A','#F6C95C'),(620,1050,.75,'#FFD23F','#F6B72F')):
        P=lambda *q:[(x+u*k,y+v*k) for u,v in q]; a.curve(P((-190,20),(-120,-30),(0,-20),(120,-10),(150,60),(90,140),(-60,150),(-150,100)),c); a.curve(P((-90,20),(20,20),(60,60),(0,110),(-80,90)),d); a.el(x+110*k,y-90*k,95*k,90*k,c); a.curve(P((190,-100),(270,-80),(260,-50),(190,-50)),'#F6872B'); a.el(x+135*k,y-108*k,15*k+4,17*k+4,'#1D2338'); a.wave
        a.curve(P((-200,110),(-60,95),(100,95),(210,110),(100,150),(-80,152)),'#BFE3F2')
    lilypad(a,170,1130,130); lotus(a,170,1118,130); bfly(a,560,330,1,'#F2788C','#FFC2CC')
brd('ducklings',1,'Three ducklings|Τρία παπάκια|Drei Entenküken|Trois canetons|Tres patitos|Tre anatroccoli|Três patinhos|Drie eendjes',duckl,10)
def swallow(a):
    sky(a,'day',900); a.cloud(200,170,1.1); a.cloud(820,120,.9); a.wave(960,20,800,.2,'#A9D77F'); a.wave(1110,12,600,.6,'#7FBF68'); [stem(a,[(-10,y),(1010,y+u)],18,'#5F6675') for y,u in((760,20),(860,-10))]
    def sw(x,y,k,s,t=0):
        r=rad_(t); P=lambda *q:[(x+s*k*(u*cos(r)-v*sin(r)),y+k*(u*sin(r)+v*cos(r))) for u,v in q]
        a.curve(P((-120,30),(-330,-20),(-200,60),(-340,120),(-140,80)),'#2F4F8A'); a.curve(P((-60,-20),(-120,-200),(-60,-330),(0,-200),(60,-40)),'#2F4F8A'); a.curve(P((-140,50),(-40,-30),(110,-40),(190,0),(140,60),(0,100)),'#3F66A8'); a.curve(P((-60,70),(60,40),(170,30),(130,70),(0,104)),'#FFF6E6'); a.curve(P((20,40),(60,180),(10,300),(-40,180),(-50,50)),'#2F4F8A'); a.curve(P((110,20),(190,5),(170,50),(120,60)),'#E4574F'); a.poly(P((186,-8),(240,10),(184,22)),'#33363F'); a.el(*P((140,-10))[0],11*k+4,11*k+4,'#1D2338')
    sw(560,360,1.1,1,-12); sw(250,600,.75,1,8)
    for x in(690,850): a.curve([(x-46,790),(x-56,680),(x-20,620),(x+30,630),(x+50,700),(x+40,800),(x,830)],'#3F66A8'); a.curve([(x-26,800),(x-30,710),(x+10,680),(x+30,730),(x+20,806)],'#FFF6E6'); a.el(x+4,648,15,15,'#1D2338'); a.poly([(x+36,640),(x+80,655),(x+36,668)],'#33363F'); a.poly([(x-20,820),(x+14,824),(x+4,930),(x-14,930)],'#2F4F8A')
    [daisy(a,x,y,46,c) for x,y,c in((120,1120,'#F2788C'),(330,1170,'#FFFFFF'),(560,1120,'#FFD166'),(760,1180,'#9B7FD4'),(920,1120,'#F2788C'))]
brd('swallows',2,'Swallows in spring|Χελιδόνια την άνοιξη|Schwalben im Frühling|Hirondelles au printemps|Golondrinas en primavera|Rondini in primavera|Andorinhas na primavera|Zwaluwen in de lente',swallow)
bird('cockatoo',1,'White cockatoo|Άσπρος κακατούας|Weißer Kakadu|Cacatoès blanc|Cacatúa blanca|Cacatua bianco|Catatua branca|Witte kaketoe','jungle','green',back='#FFFFFF',wing='#E3E8F0',belly='#F6F8FB',crown='#FFFFFF',beak='#4A4A52',tail='#F6E38A',pre=lambda a:[a.curve([(560+i*26,330),(500+i*28,200-i*14),(530+i*36,130+i*6),(600+i*26,240),(650+i*10,330)],'#FFD95A') for i in range(3)])
