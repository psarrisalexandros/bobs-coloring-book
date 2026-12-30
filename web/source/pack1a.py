"""Pictures 41 to 140, first part."""
PACK[0]=1
# ---- animals
def _c(place,ex=None,**k): return P_(lambda a:(ground(a,place),critter(a,**k),extras(a,ex)))
pic('bear','animals',1,'Bear with a scarf|Αρκούδα με κασκόλ|Bär mit Schal|Ours à l’écharpe|Oso con bufanda|Orso con sciarpa|Urso com cachecol|Beer met sjaal',_c('snow',f='#A9744B',d='#7F5232',l='#F0D3AE',neck=('scarf','#D8433B','#FFFFFF'),cheek='#E8A08A'))
pic('koala','animals',1,'Koala|Κοάλα|Koala|Koala|Koala|Koala|Coala|Koala',_c('jungle','tropic',f='#A9B4C4',d='#8493A8',l='#EEF2F7',ear='fluff',inner='#F7C6CF',muz='koala',nose='#3A4150',cheek='#F2B8C0'))
pic('tiger','animals',1,'Tiger cub|Τιγράκι|Kleiner Tiger|Petit tigre|Tigrecito|Tigrotto|Tigrezinho|Tijgertje',_c('jungle','grass',f='#F6963A',d='#4A3428',l='#FFF4E4',marks='stripes',inner='#FFD9C0',iris='#BFD97A',nose='#E8798A',paws='#F6963A',tail='ring'))
pic('pig','animals',1,'Piglet on the farm|Γουρουνάκι στη φάρμα|Ferkel auf dem Bauernhof|Porcelet à la ferme|Cerdito en la granja|Maialino in fattoria|Leitão na quinta|Biggetje op de boerderij',_c('farm','flowers',f='#F7B5C0',d='#EE8FA2',l='#FDE0E4',ear='point',inner='#EE8FA2',muz='pig',nose='#A9485E',tail='curl',cheek='#F58FA5'))
pic('cow','animals',1,'Cow in the meadow|Αγελάδα στο λιβάδι|Kuh auf der Wiese|Vache dans le pré|Vaca en el prado|Mucca nel prato|Vaca no prado|Koe in de wei',_c('farm','flowers',f='#FFFFFF',d='#5A4438',l='#F7C6C6',ear='side',inner='#F2A8A8',horn='cow',marks='patch',muz='cow',nose='#B5606E',neck=('collar','#2F6DA8','#FFD25E')))
pic('raccoon','animals',1,'Raccoon|Ρακούν|Waschbär|Raton laveur|Mapache|Procione|Guaxinim|Wasbeer',_c('forest','shrooms',f='#A3A9B5',d='#4A505E',l='#F1F3F6',marks='mask',inner='#F1F3F6',tail='ring',iris=None,eye='#1D2338'))
pic('deer','animals',2,'Deer in the forest|Ελάφι στο δάσος|Hirsch im Wald|Cerf dans la forêt|Ciervo en el bosque|Cervo nel bosco|Veado na floresta|Hert in het bos',P_(lambda a:(ground(a,'forest'),critter(a,'#C48A58','#96613A','#FBEAD2',ear='side',inner='#F2C6B0',hw=215,hh=225,horn='antler',face='blaze',topper=('crown','#FFFFFF','#F2788C')),extras(a,'shrooms'),grass(a,500,1290,190))))
pic('mouse','animals',1,'Mouse with a bow|Ποντικάκι με φιόγκο|Maus mit Schleife|Souris au nœud|Ratoncita con lazo|Topolina con fiocco|Ratinha com laço|Muisje met strik',_c('room','hearts',f='#C6BDC9',d='#A296A8',l='#FBF3F6',ear='big',inner='#F7B8C4',hw=235,muz='tiny',nose='#E8798A',tail='curl',neck=('bow','#E4405F','#FFD166')))
pic('leopard','animals',2,'Leopard|Λεοπάρδαλη|Leopard|Léopard|Leopardo|Leopardo|Leopardo|Luipaard',_c('jungle','tropic',f='#F4C063',d='#7A4F28',l='#FFF6E2',marks='spots',iris='#A9CF74',tail='thin',paws='#F4C063'))
pic('sheep','animals',2,'Sheep|Προβατάκι|Schäfchen|Mouton|Ovejita|Pecorella|Ovelhinha|Schaapje',P_(lambda a:(ground(a,'farm'),[(a.same() if i else 0,a.el(500+x,y,r,r,'#FFFDF5')) for i,(x,y,r) in enumerate(((0,900,230),(-190,780,110),(190,780,110),(-230,930,110),(230,930,110),(-170,1060,100),(170,1060,100),(0,1080,120)))],[a.rr(500+s*110-34,1110,68,100,20,'#5A4A4A') for s in(1,-1)],critter(a,'#6B5656','#544242','#8A7272',ear='side',inner='#F2B8C0',hw=175,hh=205,hy=520,muz='tiny',nose='#F2B8C0',body=False),[(a.same() if i else 0,a.el(500+x,y,r,r,'#FFFDF5')) for i,(x,y,r) in enumerate(((0,300,95),(-95,335,75),(95,335,75),(-150,390,45),(150,390,45)))],scarf(a,'collar',('#E4405F','#FFD25E'),715),extras(a,'flowers'))))
pic('hedgehog','animals',2,'Hedgehog in autumn|Σκαντζόχοιρος το φθινόπωρο|Igel im Herbst|Hérisson en automne|Erizo en otoño|Riccio d’autunno|Ouriço no outono|Egel in de herfst',P_(lambda a:(ground(a,'forest'),[ [pet(a,540,760,L,38,t,c) for t in range(-215,36,14)] for L,c in((390,'#5F4432'),(335,'#7A5A41'),(280,'#96714F'),(225,'#B58B62'))],a.curve([(300,700),(400,610),(520,620),(620,720),(640,880),(560,980),(360,980),(280,900),(180,860),(150,800),(210,760)],'#F3D9B8'),a.el(158,800,34,30,'#33241F'),a.el(330,755,26,30,'#33241F'),a.el(338,744,11.5,11.5,'#FFFFFF'),a.el(300,850,36,24,'#F2A8A0'),a.el(480,680,56,54,'#C99B74'),a.el(480,682,32,32,'#F2B8A8'),[a.el(x,985,60,30,'#D9B48A') for x in(400,560)],a.el(600,395,66,62,'#D8433B'),a.leaf(610,340,90,24,-40,'#6DB35F','#3E8E50'),a.leaf(760,520,120,34,-60,'#F6A623','#DB7F0E'),extras(a,'leaves'),extras(a,'shrooms'))))
def horse(a):
    ground(a,'meadow'); F,D,M='#B5713F','#8F5229','#4A2E22'
    fence(a,760,150)
    a.curve([(330,1300),(330,1050),(400,850),(470,700),(600,560),(720,600),(800,780),(850,1000),(860,1300)],F)
    a.curve([(640,190),(760,260),(840,420),(880,640),(900,900),(870,1100),(780,1000),(760,760),(700,560),(640,420)],M)
    for i in range(5): a.curve([(700+i*22,300+i*130),(800+i*18,340+i*130),(850+i*12,430+i*130),(780+i*14,400+i*130)],'#6E4632')
    for x,t in((590,-105),(660,-80)): a.leaf(x,235,140,34,t,F,'#F2B8A0')
    a.curve([(560,200),(680,230),(720,360),(680,500),(560,600),(420,740),(330,790),(260,770),(235,690),(290,590),(400,420),(460,270)],F)
    a.curve([(520,260),(560,300),(500,460),(400,620),(330,680),(330,620),(420,460)],'#FFF6E8'); a.curve([(235,690),(290,620),(350,650),(390,730),(330,790),(260,770)],D); a.el(285,700,17,22,M); a.el(560,385,32,38,'#1D2338'); a.el(570,370,12,12,'#FFFFFF')
    a.curve([(560,190),(640,170),(600,260),(540,340),(500,360),(520,270)],M)
    stem(a,arc(340,600,600,560,-10),24,'#C8332B'); stem(a,arc(640,300,600,560,10),24,'#C8332B'); a.el(600,560,26,26,'#FFD25E')
    extras(a,'flowers')
pic('horse','animals',2,'Horse|Άλογο|Pferd|Cheval|Caballo|Cavallo|Cavalo|Paard',P_(horse))
def zebra(a):
    ground(a,'savanna'); K='#2B2F3A'
    a.curve([(260,1300),(270,1000),(340,820),(660,820),(730,1000),(740,1300)],'#FFFFFF')
    for i in range(6):
        for s in(1,-1): y=870+i*72; h=166+i*14; a.curve(mir(s,((h,y),(h*.6,y+14),(20,y+44),(20,y+66),(h*.6,y+46),(h,y+36))),K)
    for i in range(9): a.poly([(440+i*14,300-abs(i-4)*8),(460+i*14,300-abs(i-4)*8),(450+(i-4)*22+50,120+abs(i-4)*16)],(K,'#FFFFFF')[i%2])
    for s in(1,-1): a.curve(mir(s,((110,330),(150,200),(210,130),(250,210),(220,340))),'#FFFFFF'); a.curve(mir(s,((145,310),(170,230),(205,185),(218,240),(195,320))),'#F2B8C0')
    a.curve([(500,260),(640,290),(700,420),(670,600),(620,760),(600,880),(500,920),(400,880),(380,760),(330,600),(300,420),(360,290)],'#FFFFFF')
    a.curve([(500,730),(600,750),(620,840),(590,910),(500,940),(410,910),(380,840),(400,750)],'#6B6470')
    for s in(1,-1):
        for y,l in((330,150),(385,175),(610,165),(660,150),(710,128)): a.poly([(500+s*(l+18),y-6),(500+s*(l+10),y+26),(500+s*50,y+44)],K)
        a.el(500+s*115,490,44,52,K); a.el(500+s*115+12,472,14,14,'#FFFFFF'); a.el(500+s*48,830,18,24,K)
    a.curve([(478,330),(522,330),(516,560),(500,650),(484,560)],K); a.curve([(440,885),(500,900),(560,885),(500,918)],K)
    extras(a,'grass')
pic('zebra','animals',2,'Zebra|Ζέβρα|Zebra|Zèbre|Cebra|Zebra|Zebra|Zebra',P_(zebra))
def giraffe(a):
    ground(a,'savanna'); F,D='#F6C95C','#B8692E'
    a.curve([(330,1300),(360,1000),(410,700),(430,560),(570,560),(590,700),(640,1000),(670,1300)],F)
    for x,y,r in((470,690,34),(545,740,32),(455,800,38),(550,850,40),(440,930,40),(530,970,44),(610,960,30),(410,1060,42),(510,1090,44),(610,1080,40),(390,1190,44),(490,1210,42),(590,1200,46)): a.poly([(x+r*(1+.12*((i*7+int(x))%3-1))*cos(i*pi/3+.3),y+r*1.15*sin(i*pi/3+.3)) for i in range(6)],D)
    for s in(1,-1):
        stem(a,[(500+s*58,300),(500+s*75,170)],30,D); a.el(500+s*77,155,32,30,'#7A4A2E'); a.curve(mir(s,((130,360),(230,300),(310,310),(270,390),(150,420))),F); a.curve(mir(s,((165,365),(235,328),(280,330),(245,375))),'#F2B8A0')
    a.curve([(500,270),(620,300),(665,400),(630,520),(620,640),(500,690),(380,640),(370,520),(335,400),(380,300)],F); a.curve([(500,520),(600,530),(630,610),(580,690),(500,705),(420,690),(370,610),(400,530)],'#FBE7BF')
    for s in(1,-1): a.el(500+s*112,420,40,48,'#33241F'); a.el(500+s*112+10,402,14,14,'#FFFFFF'); a.el(500+s*42,580,14,20,'#8A5232'); a.el(500+s*62,335,24,18,D); a.el(500+s*150,500,20,24,D)
    a.el(500,370,28,32,D); a.curve([(440,640),(500,655),(560,640),(500,676)],'#C8476B')
    for x,y,t in((60,60,20),(40,160,-10),(180,30,60),(950,560,190),(970,460,160)): a.leaf(x,y,190,40,t,'#93B85C','#6B8A3E')
    extras(a,'grass')
pic('giraffe','animals',2,'Giraffe|Καμηλοπάρδαλη|Giraffe|Girafe|Jirafa|Giraffa|Girafa|Giraffe',P_(giraffe))
def catyarn(a):
    room(a,'window','#E8D5E8','#8CCDF0','#C98A55','#A9683C',930); a.wave
    a.rr(120,700,760,420,120,'#C8476B'); a.rr(170,760,660,300,100,'#F2A0B5')
    F,D='#8A93A8','#5F687E'
    a.curve([(250,980),(230,850),(330,760),(520,730),(700,770),(790,880),(770,1000),(640,1050),(380,1050)],F)
    for x in(560,630,700): a.curve([(x,748),(x+34,752),(x+44,830),(x+20,890),(x+2,820)],D)
    stem(a,smooth([(760,960),(700,1060),(520,1070),(360,1050),(330,1000)])[:14*4+1],62,D)
    for s in(1,-1): a.curve([(350+s*50,700),(350+s*90,590),(350+s*135,560),(350+s*150,720)],F); a.curve([(350+s*75,690),(350+s*98,625),(350+s*120,610),(350+s*125,700)],'#F7A8B8')
    a.el(350,800,165,135,F)
    for s in(1,-1): a.curve([(350+s*40,800),(350+s*72,822),(350+s*104,800),(350+s*100,818),(350+s*72,842),(350+s*44,818)],'#33241F'); a.poly([(350+s*166,800),(350+s*166,834),(350+s*112,826)],D)
    a.curve([(328,845),(350,838),(372,845),(350,868)],'#E8798A'); a.curve([(338,672),(362,672),(358,730),(350,745),(342,730)],D)
    for x,y,r,c,d in((180,1160,72,'#2F9C95','#7CC4BE'),(830,1170,64,'#F6A623','#FFD166'),(690,1185,48,'#9B7FD4','#C9B3EE')):
        a.el(x,y,r,r,c)
        for i in(-1,0,1): stem(a,arc(x-r*.8,y+i*r*.45,x+r*.75,y+i*r*.45-r*.2,r*.25),17,d)
pic('catnap','animals',1,'Cat nap|Μεσημεριανός ύπνος|Katzenschlaf|La sieste du chat|La siesta del gato|Il pisolino del gatto|A sesta do gato|Kattendutje',P_(catyarn))
# ---- birds
def _b(sk,br,**k):
    def f(a):
        sky(a,sk,900); 
        if sk in('day','grey','rose','gold','mint'): a.el(500,520,400,430,'#FFFFFF' if sk!='gold' else '#FFF3D6'); a.el(500,520,330,360,SKY[sk][-1])
        if sk=='night': moon(a,770,200,100); stars(a,8,9,700)
        y=k.pop('by',830); perch(a,**k); branch(a,y,br); k['by']=y
        if sk=='grey': [a.el(x,v,14,14,'#FFFFFF') for x,v in((80,120),(200,300),(110,560),(300,90),(900,140),(840,340),(930,560),(700,80),(180,1050),(400,1120),(640,1080),(860,1130))]
        if br=='blossom': [daisy(a,x,v,q,c,'#FFE08A') for x,v,q,c in((90,90,56,'#F7A8C4'),(910,1130,60,'#F7A8C4'),(120,1130,52,'#FFFFFF'),(300,1180,44,'#F7A8C4'),(720,1170,46,'#FFFFFF'),(210,170,42,'#FFFFFF'))]
        if br=='green': [a.leaf(x,v,L,L*.21,t,'#6DB35F','#3E8E50') for x,v,L,t in((0,60,240,25),(30,0,230,60),(1000,60,240,155),(970,0,230,120),(0,1240,260,-30),(80,1260,250,-65),(1000,1240,260,-150),(920,1260,250,-115))]
        if br=='fall': [a.leaf(x,v,120,33,t,('#E4672A','#F6A623')[i%2],('#B8451A','#DB7F0E')[i%2]) for i,(x,v,t) in enumerate(((80,120,30),(230,70,70),(860,90,140),(90,1080,-20),(300,1140,20),(700,1130,160),(900,1100,200)))]
        if br=='berry': [a.leaf(x,v,170,38,t,'#5BAA57','#3A8448') for x,v,t in((0,90,20),(40,20,60),(1000,90,160),(960,20,120),(60,1220,-50),(180,1240,-90),(940,1220,-130),(820,1240,-90))]
    return P_(f)
pic('robin','birds',1,'Robin in winter|Κοκκινολαίμης τον χειμώνα|Rotkehlchen im Winter|Rouge-gorge en hiver|Petirrojo en invierno|Pettirosso d’inverno|Pisco no inverno|Roodborstje in de winter',_b('grey','snow',back='#8A7A62',wing='#6E604C',belly='#F6EFE4',crown='#8A7A62',bib='#E4672A',cheek='#E4672A',beak='#4A4A4A',bl=.6))
pic('bluetit','birds',1,'Blue tit in spring|Γαλαζοπαπαδίτσα την άνοιξη|Blaumeise im Frühling|Mésange bleue au printemps|Herrerillo en primavera|Cinciarella in primavera|Chapim-azul na primavera|Pimpelmees in de lente',_b('mint','blossom',back='#8FB56A',wing='#4F8FD0',belly='#FFE27A',crown='#4F8FD0',cheek='#FFFFFF',beak='#4A4A4A',bl=.5))
pic('cardinal','birds',1,'Red cardinal|Κόκκινος καρδινάλιος|Roter Kardinal|Cardinal rouge|Cardenal rojo|Cardinale rosso|Cardeal vermelho|Rode kardinaal',_b('grey','berry',back='#D8332B',wing='#A9231F',belly='#EE5A52',crown='#D8332B',cheek='#33363F',crest=True,bl=.5))
pic('kingfisher','birds',2,'Kingfisher|Αλκυόνα|Eisvogel|Martin-pêcheur|Martín pescador|Martin pescatore|Guarda-rios|IJsvogel',P_(lambda a:(ground(a,'pond'),perch(a,'#2F9FC4','#1F78A6','#F08A3C','#2F9FC4',cheek='#F08A3C',beak='#33363F',bl=1.9,y=540,bib='#FFFFFF'),branch(a,810,'green'),[ (a.el(x,1090+y,120,34,'#6DB35F'),a.el(x,1086+y,76,18,'#8CCB74')) for x,y in((200,20),(800,60))],[pet(a,200,1100,80,22,t,'#F7A8CC') for t in(-150,-30,-120,-60,-90)],a.el(200,1096,20,17,'#FFD166'))))
pic('goldfinch','birds',2,'Goldfinch in autumn|Καρδερίνα το φθινόπωρο|Stieglitz im Herbst|Chardonneret en automne|Jilguero en otoño|Cardellino d’autunno|Pintassilgo no outono|Putter in de herfst',_b('gold','fall',back='#C8955A',wing='#3A3A42',belly='#FBF0DC',crown='#D8332B',cheek='#FFFFFF',beak='#F2D9B0',tail='#F6C62F',bl=.7))
def swans(a):
    sky(a,'rose',520); sun(a,500,330,120,'#FFC24D'); a.wave(520,14,760,.2,'#8FC7A2',700); a.wave(580,10,560,.5,'#5FA887',760); waves(a,650,('#8FCBE0','#B5DEEB','#8FCBE0','#6BB2D0','#4F9CC0'),120,10,380)
    for s in(1,-1):
        X=lambda *p:[(500+s*x,y) for x,y in p]
        N=smooth([(500+s*150,900),(500+s*70,800),(500+s*120,660),(500+s*170,560),(500+s*110,480),(500+s*50,520)])[:14*5+1]; stem(a,N,58,'#FFFFFF'); a.same()
        a.curve(X((70,900),(150,800),(330,780),(470,720),(455,860),(400,950),(230,980),(100,960)),'#FFFFFF'); a.curve(X((180,850),(320,820),(450,760),(420,870),(320,920),(210,910)),'#DCE8F2'); a.curve(X((240,860),(340,845),(425,810),(390,870),(300,890)),'#FFFFFF')
        a.el(500+s*66,520,46,38,'#FFFFFF'); a.curve(X((48,500),(14,548),(6,574),(30,572),(62,548)),'#F6872B'); a.el(500+s*62,505,12,12,'#33363F')
    heart(a,500,200,1.1,'#E4405F')
    for x,y in((180,1130),(820,1130),(500,1190)):
        a.el(x,y,130,34,'#6DB35F'); a.el(x,y-3,80,18,'#8CCB74'); [pet(a,x,y,82,23,t,'#F7A8CC') for t in(-155,-25,-125,-55,-90)]; a.el(x,y-6,22,17,'#FFD166')
    for x in(50,120,880,950): a.leaf(x,1080,360,28,-90+(500-x)*.02,'#6DB35F','#3E8E50')
pic('swans','birds',2,'Two swans|Δύο κύκνοι|Zwei Schwäne|Deux cygnes|Dos cisnes|Due cigni|Dois cisnes|Twee zwanen',P_(swans))
def hummer(a):
    a.rect(0,0,W,H,'#D7F0E6'); a.el(500,560,470,540,'#EDF8E8'); G,D='#2F9C6E','#1F7050'
    for x,y,L,t in((-20,40,360,30),(-20,1210,380,-35),(1020,30,360,150),(1020,1220,380,-145),(120,1270,330,-75),(880,1270,330,-105)): a.leaf(x,y,L,L*.2,t,'#6DB35F','#3E8E50')
    for t,L in((112,310),(98,340),(84,310)): a.leaf(440,700,L,30,t,'#2F6DA8','#1F4E7D')
    for i in range(7): a.leaf(400,560,390-i*30,38,-150-i*12+26,('#8A62C8','#A987DC')[i%2],('#6F4FB0','#8A62C8')[i%2])
    a.curve([(560,350),(640,400),(620,520),(540,660),(450,760),(390,720),(400,590),(470,440)],G); a.curve([(610,470),(600,560),(520,680),(450,745),(470,620),(540,520)],'#F3F6E4'); a.curve([(560,460),(640,440),(630,520),(570,570),(530,530)],'#E0447C')
    for i in range(6): a.leaf(500,530,330-i*28,36,150-i*14,('#5FC09A','#2F9C6E')[i%2],('#2F9C6E','#1F7050')[i%2])
    a.el(600,390,86,78,G); a.poly([(674,372),(900,300),(906,312),(680,398)],'#33363F'); a.el(632,372,20,20,'#FFFFFF'); a.el(635,372,11,11,'#1D2338')
    bloom(a,'hib',870,330,150,('#F2789F','#C8476B','#FFD166'),20); bloom(a,'hib',860,900,135,('#FFD166','#F6872B','#FFFFFF'),0); bloom(a,'hib',140,980,140,('#F2789F','#C8476B','#FFD166'),40); bloom(a,'hib',150,250,115,('#FFFFFF','#F2A0B5','#FFD166'),10); bloom(a,'hib',650,1120,110,('#F2A0B5','#D84C6C','#FFFFFF'),30)
pic('hummingbird','birds',3,'Hummingbird|Κολιμπρί|Kolibri|Colibri|Colibrí|Colibrì|Beija-flor|Kolibrie',P_(hummer))
def rooster(a):
    ground(a,'farm'); B,D='#C8693A','#8F3F22'
    for i,(t,L) in enumerate(((-160,330),(-145,360),(-130,370),(-115,350),(-100,310))): a.leaf(400,760,L,44,t,('#2F6E6A','#3F5FA8','#2F9C95')[i%3],('#1F4E4C','#2B4480','#1F7A74')[i%3],.7)
    a.curve([(520,470),(640,560),(690,720),(640,880),(500,950),(360,900),(300,780),(380,680),(460,600)],B)
    for j in range(4): [a.leaf(430+i*46-j*6,640+j*70+i*10,120,20,115+i*4,('#F6C95C','#E8A94F')[(i+j)%2],('#E8A94F','#C98A3A')[(i+j)%2]) for i in range(4)]
    a.curve([(560,280),(660,300),(700,420),(720,560),(640,640),(520,620),(450,540),(490,400)],'#F6C95C')
    for i in range(6): a.leaf(600,380,250-abs(i-3)*12,26,125-i*13,('#F6A623','#E4872A')[i%2],('#E4872A','#C86A1E')[i%2])
    a.el(610,310,84,78,'#F6C95C'); [a.el(x,y,38,44,'#D8332B') for x,y in((530,215),(590,190),(650,210))]; a.el(660,410,28,46,'#D8332B'); a.poly([(684,290),(770,325),(684,350)],'#F6872B'); a.el(640,300,23,23,'#FFFFFF'); a.el(643,300,12,12,'#1D2338')
    for x in(460,560): a.rect(x-10,930,20,160,'#E8A94F'); a.poly([(x-60,1105),(x,1070),(x+60,1105)],'#E8A94F')
    extras(a,'flowers')
pic('rooster','birds',3,'Rooster|Κόκορας|Hahn|Coq|Gallo|Gallo|Galo|Haan',P_(rooster))
def ducks(a):
    ground(a,'pond')
    def duck(x,y,k,s,c,d,h,ring_=None):
        P=lambda *q:[(x+s*u*k,y+v*k) for u,v in q]
        a.curve(P((-190,20),(-250,-60),(-170,-40),(-60,-60),(80,-50),(160,0),(150,80),(60,130),(-90,130),(-170,90)),c); a.curve(P((-150,20),(-40,-20),(60,10),(40,70),(-60,90),(-190,60)),d)
        a.curve(P((90,-20),(100,-110),(180,-110),(180,0),(140,60),(90,40)),h); a.el(x+s*140*k,y-140*k,78*k,72*k,h); a.curve(P((205,-160),(290,-140),(295,-115),(205,-105)),'#F6A623'); a.el(x+s*165*k,y-158*k,17*k,17*k,'#1D2338')
        if ring_: a.poly(P((94,-60),(182,-60),(182,-28),(92,-28)),ring_)
    duck(380,700,1.25,1,'#D9DDE4','#8A6B52','#2F8A5E','#FFFFFF')
    for x,y in((180,960),(430,1010),(690,960)): duck(x,y,.62,1,'#FFD94F','#F2B200','#FFD94F')
    for x,y in((885,820),(860,1140),(120,1170)): a.el(x,y,120,32,'#6DB35F'); a.el(x,y-3,74,17,'#8CCB74')
    [pet(a,860,1140,80,22,t,'#FFFFFF') for t in(-150,-30,-120,-60,-90)]; a.el(860,1136,20,16,'#FFD166')
    a.cloud(230,130,.9); sun(a,830,170,75)
pic('ducks','birds',1,'Duck family|Οικογένεια από πάπιες|Entenfamilie|Famille de canards|Familia de patos|Famiglia di anatre|Família de patos|Eendenfamilie',P_(ducks))
def penguins(a):
    sky(a,'dawn',520); a.poly([(0,560),(140,380),(300,500),(420,420),(560,580),(560,700),(0,700)],'#CFE3F2'); a.poly([(600,600),(780,340),(1000,560),(1000,700),(600,700)],'#B5D2E8'); a.poly([(780,340),(1000,560),(1000,700),(800,700),(740,520)],'#CFE3F2')
    waves(a,620,('#4FA9C4','#7CC4DE'),70); a.wave(770,16,760,.2,'#FFFFFF'); a.wave(1040,14,600,.6,'#DCEAF5')
    def pg(x,y,k,sc=None):
        for s in(1,-1): a.curve([(x+s*110*k,y-260*k),(x+s*190*k,y-150*k),(x+s*190*k,y-60*k),(x+s*120*k,y-120*k)],'#2B3350'); a.el(x+s*56*k,y+4,56*k,26*k,'#F6A623')
        a.curve([(x,y-520*k),(x+100*k,y-480*k),(x+120*k,y-370*k),(x+140*k,y-200*k),(x+110*k,y-30*k),(x,y),(x-110*k,y-30*k),(x-140*k,y-200*k),(x-120*k,y-370*k),(x-100*k,y-480*k)],'#2B3350')
        a.curve([(x,y-410*k),(x+50*k,y-460*k),(x+90*k,y-400*k),(x+75*k,y-320*k),(x+100*k,y-190*k),(x+70*k,y-40*k),(x,y-20*k),(x-70*k,y-40*k),(x-100*k,y-190*k),(x-75*k,y-320*k),(x-90*k,y-400*k),(x-50*k,y-460*k)],'#FFFFFF')
        for s in(1,-1): a.el(x+s*42*k,y-400*k,16*k,20*k,'#1D2338'); a.el(x+s*70*k,y-352*k,20*k,14*k,'#F7B8C4')
        a.poly([(x-28*k,y-372*k),(x+28*k,y-372*k),(x,y-332*k)],'#F6A623')
        if sc: a.curve([(x-110*k,y-318*k),(x,y-296*k),(x+110*k,y-318*k),(x+114*k,y-270*k),(x,y-244*k),(x-114*k,y-270*k)],sc); a.rect(x+30*k,y-270*k,46*k,120*k,sc)
    pg(330,1080,1.15,'#D8433B'); pg(700,1090,1.0,'#2F9C95'); pg(525,1200,.76)
    for x,y in((70,90),(240,170),(420,80),(620,150),(900,110),(80,300),(940,280),(120,880),(900,880),(860,1160),(110,1170)): a.el(x,y,14,14,'#FFFFFF')
pic('penguins','birds',1,'Penguins|Πιγκουίνοι|Pinguine|Manchots|Pingüinos|Pinguini|Pinguins|Pinguïns',P_(penguins),9)
