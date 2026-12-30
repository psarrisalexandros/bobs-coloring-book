"""Pictures 141 to 240, third part: cities, sea, food."""
PACK[0]=2
def cit(id,lv,n,f,r=None): pic(id,'cities',lv,n,P_(f),r)
def sea(id,lv,n,f,r=None): pic(id,'sea',lv,n,P_(f),r)
def foo(id,lv,n,f,r=None): pic(id,'food',lv,n,P_(f),r)
def colos(a):
    sky(a,'gold',640); sun(a,200,190,75,'#F6872B'); [cypress(a,x,820,k) for x,k in((60,1.6),(950,1.7))]; a.curve([(110,860),(110,420),(300,360),(560,350),(700,400),(720,470),(890,520),(890,860)],'#E8C79A'); a.curve([(110,470),(300,410),(560,400),(700,450),(700,480),(560,436),(300,446),(110,506)],'#C99F6E'); [a.rect(110,y,(780 if y>540 else 600),26,'#C99F6E') for y in(560,700)]
    for j,(y,h,n) in enumerate(((560,96,6),(700,100,8),(850,108,8))): [door(a,145+i*92,y,58,h,'#8A5A3C') for i in range(n)]
    a.wave(850,8,700,.2,'#D9B98A'); a.wave(990,14,640,.5,'#8CB36B'); [a.poly([(x,1010),(x+60,1010),(x+56,1110),(x+4,1110)],'#F3E3C6') for x in(180,760)]; [a.rect(x-14,1000,88,24,'#C99F6E') for x in(180,760)]; [bush(a,x,1140,.9) for x in(330,660)]; a.rr(170,1105,80,26,8,'#C99F6E'); a.rr(750,1105,80,26,8,'#C99F6E')
cit('colosseum',2,'Colosseum, Rome|Κολοσσαίο, Ρώμη|Kolosseum, Rom|Colisée, Rome|Coliseo, Roma|Colosseo, Roma|Coliseu, Roma|Colosseum, Rome',colos)
def taj(a):
    sky(a,'rose',700); sun(a,170,200,70,'#FFC24D'); [ (a.rect(x-24,420,48,380,'#FFF6EA'),a.rect(x-34,560,68,22,'#E3C9A8'),dome(a,x,420,38,'#FFF6EA',tip=None)) for x in(110,890)]; a.rect(220,540,560,260,'#FFFFFF'); [dome(a,x,540,62,'#FFF6EA',tip=None) for x in(310,690)]; a.rect(400,480,200,60,'#F0DEC6'); dome(a,500,480,140,'#FFFFFF',on=1.05); a.rect(390,520,220,280,'#FFF6EA'); door(a,425,800,150,240,'#C99FA8',.4); [door(a,x,800,74,110,'#D9B4BC',.4) for x in(265,661)]; [door(a,x,670,74,90,'#D9B4BC',.4) for x in(265,661)]; a.rect(0,800,W,36,'#E3C9A8'); a.rect(0,836,W,430,'#8CCB74'); a.poly([(420,836),(580,836),(700,1260),(300,1260)],'#7CC4DE'); [cypress(a,x,y,k) for x,y,k in((330,960,.9),(670,960,.9),(230,1130,1.3),(770,1130,1.3))]
cit('tajmahal',1,'Taj Mahal|Ταζ Μαχάλ|Taj Mahal|Taj Mahal|Taj Mahal|Taj Mahal|Taj Mahal|Taj Mahal',taj,9.5)
def gg(a):
    sky(a,'dawn',620); sun(a,800,190,70); a.poly([(-10,640),(200,470),(420,600),(700,520),(1010,640)],'#8E9CCB'); waves(a,620,('#7CC4DE','#4FA9C4','#3E94BC','#2F7FA8','#256A92'),125,14,320); R_='#D8493A'
    for x in(270,730): [a.rect(x+u,220,36,620,R_) for u in(-56,20)]; [a.rect(x-56,y,112,34,R_) for y in(250,400,540)]; a.rect(x-76,820,152,50,'#C9B49A')
    P=[(270+460*i/20,240+330*(1-((i-10)/10)**2)) for i in range(21)]; stem(a,P,24,R_); stem(a,[(250,240),(-20,640)],24,R_); stem(a,[(750,240),(1020,640)],24,R_); a.rect(-10,650,1020,44,R_); [stem(a,[(270+460*i/7,240+330*(1-((i/3.5)-1)**2)),(270+460*i/7,655)],24,'#E88A7E') for i in range(1,7)]
    [a.cloud(x,y,k) for x,y,k in((560,120,.9),)] ; boat(a,500,1010,.8,'#2F6DA8'); gulls(a,((150,160,1),(480,300,.8)))
cit('redbridge',1,'Red suspension bridge|Κόκκινη κρεμαστή γέφυρα|Rote Hängebrücke|Pont suspendu rouge|Puente colgante rojo|Ponte sospeso rosso|Ponte suspensa vermelha|Rode hangbrug',gg,10)
def domes(a):
    sky(a,'day',560); a.cloud(140,160,.9); a.cloud(870,130,.9)
    def tw(x,y,w,h,r,c,d,b='#C8553D'): a.rect(x-w/2,y-h,w,h,b); [door(a,x-w*.3+i*w*.36,y-30,w*.26,h*.4,'#FFF1DC') for i in(0,1)]; a.rect(x-w/2-8,y-h*.55,w+16,20,'#FFF1DC'); a.rect(x-w/2-10,y-h-12,w+20,24,'#FFF1DC'); dome(a,x,y-h-12,r,c,d)
    tw(500,900,190,430,92,'#F6C95C','#D9931E'); tw(230,920,140,260,74,'#2F9C95','#BFE8E0'); tw(770,920,140,260,74,'#E4473A','#FFFFFF'); tw(360,960,130,300,70,'#2F6DA8','#FFFFFF','#B4452F'); tw(640,960,130,300,70,'#4F9E58','#FFE08A','#B4452F'); tw(100,970,120,180,58,'#8A62C8','#EFE0FA'); tw(900,970,120,180,58,'#F6872B','#FFE8C8')
    a.rect(0,960,W,300,'#D9D3C8'); [a.poly([(x,960),(x+70,960),(x+70+(x-465)*.6,1260),(x+(x-500)*.6,1260)],'#C4BCAE') for x in range(-100,1100,140)]; door(a,430,980,140,170,'#7A4A2E')
cit('domes',3,'Colorful domes|Πολύχρωμοι τρούλοι|Bunte Kuppeln|Dômes colorés|Cúpulas de colores|Cupole colorate|Cúpulas coloridas|Kleurige koepels',domes)
def wheel(a):
    sky(a,'plum',900); stars(a,33,7,300,av=[(500,500,430)]); [stem(a,[(500,500),(x,1010)],30,'#F6C95C') for x in(330,670)]; a.el(500,500,360,360,'#F6C95C'); a.el(500,500,330,330,'#5A4A8A'); [stem(a,[(500-335*cos(i*pi/6),500-335*sin(i*pi/6)),(500+335*cos(i*pi/6),500+335*sin(i*pi/6))],17,'#F6C95C') for i in range(6)]; a.el(500,500,150,150,'#C8476B'); star(a,500,500,120,'#FFE08A',10,.5); a.el(500,500,34,34,'#E4473A')
    for i in range(12): x,y=500+345*cos(i*pi/6),500+345*sin(i*pi/6); c=('#E4473A','#2F9C95','#F2788C','#5B9BD5')[i%4]; a.poly([(x-50,y+10),(x+50,y+10),(x+34,y+62),(x-34,y+62)],c); a.poly([(x-56,y+14),(x+56,y+14),(x,y-40)],'#FFFFFF')
    a.rect(0,1000,W,260,'#3E3466'); 
    for x,c in((40,'#E4473A'),(370,'#2F9C95'),(700,'#F6A623')):
        a.rect(x+20,1080,220,170,'#F3E3C6'); [a.poly([(x+i*52,1080),(x+52+i*52,1080),(x+45+i*42,1000),(x+3+i*42+0,1000)],(c,'#FFFFFF')[i%2]) for i in range(5)]; a.rect(x+50,1130,160,60,'#7A4A2E')
cit('ferriswheel',2,'Ferris wheel|Ρόδα του λούνα παρκ|Riesenrad|Grande roue|La noria|Ruota panoramica|Roda-gigante|Reuzenrad',wheel)
def pagoda(a):
    sky(a,'rose',680); a.el(700,260,130,130,'#E4574F'); a.poly([(-20,700),(180,440),(420,680),(640,480),(1020,700)],'#B9A4CC'); a.wave(680,16,760,.2,'#A9D77F')
    for i in range(4):
        w=150-i*24; y=900-i*165; a.rect(430-w,y-100,2*w,110,'#FFF1DC'); [a.rect(430-w+u*(2*w-24)/3,y-100,24,110,'#C8433A') for u in range(4)]; W2=w+110; a.curve([(430-W2,y-92),(430-w,y-126),(430-w*.55,y-168),(430+w*.55,y-168),(430+w,y-126),(430+W2,y-92),(430+w,y-88),(430-w,y-88)],'#2F6B6A')
    a.rect(421,165,18,90,'#F6C95C'); [a.el(430,185+i*26,24,11,'#F6C95C') for i in range(2)]; a.rect(230,900,400,40,'#A98768'); a.wave(930,14,640,.4,'#6DB35F'); a.curve([(380,940),(480,940),(560,1060),(700,1300),(200,1300),(330,1060)],'#E8D9BC')
    stem(a,smooth([(960,1300),(930,1000),(840,800),(880,640)])[:43],40,'#7A5040'); [bloom(a,'five',x,y,R,c) for x,y,R,c in((880,600,75,PI),(780,740,65,('#F7A8C4','#FFFFFF','#FFE08A')),(950,740,65,('#F7A8C4','#FFFFFF','#FFE08A')),(860,860,60,PI),(960,900,55,PI),(740,860,50,PI))]; [a.poly([(x,1080),(x+70,1080),(x+60,1160),(x+10,1160)],'#8A94A4') or a.poly([(x-20,1085),(x+90,1085),(x+35,1030)],'#6F7A8C') for x in(100,700)]
cit('pagoda',2,'Pagoda in spring|Παγόδα την άνοιξη|Pagode im Frühling|Pagode au printemps|Pagoda en primavera|Pagoda in primavera|Pagode na primavera|Pagode in de lente',pagoda)
def istanbul(a):
    sky(a,'dusk',700); sun(a,500,330,110,'#FFC24D'); C,D='#E3D3EA','#8F78B8'
    for x,h in((110,560),(250,470),(750,470),(890,560)): a.rect(x-17,800-h,34,h,C); a.poly([(x-22,804-h),(x+22,804-h),(x,700-h)],D); [a.rect(x-28,y,56,18,D) for y in(800-h*.6,800-h*.3)]
    a.rect(230,600,540,210,C); [a.poly([(x-r,y)]+[(x-r*cos(pi*t/20),y-r*sin(pi*t/20)) for t in range(21)],D) for x,y,r in((310,602,80),(690,602,80),(500,520,150))]; a.rect(350,510,300,96,'#F3E9F5'); [door(a,372+i*54,600,36,70,'#FFE08A') for i in range(5)]; [door(a,265+i*82,805,58,130,'#FFD9A0') for i in range(6)]; a.rect(230,596,540,20,D)
    waves(a,800,('#8F78B8','#7F6BB0','#6F5FA5','#5F5398','#4F4588'),95,11,300); boat(a,300,1010,.7,'#C8433A'); boat(a,740,1110,.75,'#2F9C95','#F2A0B5','#FFFFFF'); gulls(a,((330,150,.9),(680,130,.8)))
cit('minarets',2,'Domes at dusk|Μιναρέδες στο σούρουπο|Kuppeln in der Dämmerung|Dômes au crépuscule|Cúpulas al anochecer|Cupole al crepuscolo|Cúpulas ao entardecer|Koepels in de schemering',istanbul)
def medina(a):
    a.rect(0,0,W,H,'#E8A46B'); a.poly([(380,0),(620,0),(600,420),(400,420)],'#8CCDF0'); a.poly([(0,0),(380,0),(400,800),(0,1100)],'#D9875A'); a.poly([(1000,0),(620,0),(600,800),(1000,1100)],'#E89A6A'); a.poly([(400,800),(600,800),(1000,1100),(1000,1260),(0,1260),(0,1100)],'#C9A07A')
    door(a,420,800,160,280,'#2F6DA8',.3); door(a,450,800,100,220,'#1F4F80',.3)
    for i in range(7): t=i/7; y=800+t*t*460; a.poly([(400-400*(y-800)/300,y),(600+400*(y-800)/300,y),(600+400*(y-790)/300,y+22),(400-400*(y-790)/300,y+22)],'#B58A62')
    for s in(1,-1):
        door(a,500+s*330-90,1010-0,180,330,'#7FB7BE',.3); door(a,500+s*330-60,1010,120,270,'#2F7F78',.3); a.poly([(500+s*470-(0),330),(500+s*230,360),(500+s*200,470),(500+s*490,460)],('#C8476B','#F6A623')[s>0]); [a.poly([(500+s*(470-i*48),332+i*6),(500+s*(446-i*48),335+i*6),(500+s*(462-i*58),461+i*2),(500+s*(490-i*58),460+i*2)],'#FFFFFF') for i in range(5)]
        [a.rect(500+s*(300+i*70)-22,170,44,70,'#7A4A2E') for i in(0,1)]
        for j in range(3): x=500+s*(400-j*66); vessel(a,'urn' if j%2 else 'pot',x,1040+(30 if j==0 else 0)-j*10,.42,('#2F6DA8','#F6C95C','#E4473A')[j],('#FFFFFF','#C9722B','#FFE08A')[j],('#9CC7F5','#FFF1D6','#8F2B25')[j])
    for i,(x,c) in enumerate(((420,'#E4473A'),(500,'#F6C95C'),(580,'#2F9C95'))): a.rect(x-9,0,18,120+i%2*50,'#7A4A2E'); y=150+i%2*50; a.poly([(x,y-50),(x+38,y),(x,y+60),(x-38,y)],c); a.rect(x-24,y-10,48,20,'#FFF1D6')
cit('medina',3,'Old market street|Δρομάκι του παζαριού|Gasse im Basar|Ruelle du souk|Callejón del zoco|Vicolo del mercato|Ruela do mercado|Steegje in de soek',medina)
def balc(a):
    a.rect(0,0,W,H,'#F2B98A'); [a.rect(0,y,W,22,'#FFF1DC') for y in(400,815)]
    for j in range(3):
        for i in range(3):
            x,y=60+i*320,50+j*415; c=('#2F9C95','#2F6DA8','#C8476B')[(i+j)%3]; a.rr(x,y,240,290,20,'#FFF1DC'); a.rect(x+20,y+20,200,270,'#8CCDF0'); [a.rect(x-34+u,y+14,54,276,c) for u in(0,254)]; [a.rect(x-26+u,y+40+v*90,38,50,'#FFFFFF') for u in(0,254) for v in range(2)]; a.rect(x+111,y+20,18,270,'#FFF1DC'); a.rect(x+20,y+140,200,18,'#FFF1DC')
            a.rect(x-30,y+288,300,20,'#5A3A2A'); [a.rect(x-26+q*92,y+300,17,56,'#5A3A2A') for q in range(4)]; a.rect(x-30,y+344,300,18,'#5A3A2A'); [daisy(a,x+20+q*100,y+262,56,(PI,YE,WH,PU)[(q+i+j)%4][1],'#FFE08A' if (q+i+j)%4!=1 else '#C9722B') for q in range(3)]
cit('balconies',3,'Balconies in bloom|Ανθισμένα μπαλκόνια|Blühende Balkone|Balcons fleuris|Balcones floridos|Balconi fioriti|Varandas floridas|Balkons in bloei',balc)
def market(a):
    sky(a,'day',420); a.cloud(500,110,1); [house(a,x,640,w-10,h,c,r,cols=2,rows=1,style=s,win='#BFE3F2',door='#5A3A2A') for x,w,h,c,r,s in((10,240,330,'#F2A0B5','#8F3F5A','steep'),(260,230,390,'#F6E3B0','#C8693A','gable'),(500,240,340,'#A9DDB6','#3E7A5C','hip'),(750,240,380,'#9CC7F5','#2F5F8A','steep'))]; a.rect(0,630,W,640,'#D9CBB4')
    for x,y,c,F in((40,860,'#E4473A',('#F6872B','#8CCB74','#E4473A')),(530,860,'#2F9C95',('#FFD23F','#7A3FA0','#F2788C')),(280,1140,'#F6A623',('#E4473A','#6DB35F','#F6872B'))):
        [a.rect(x+u,y-190,20,290,'#7A4A2E') for u in(20,390)]; [a.poly([(x+i*72-0,y-160),(x+72+i*72,y-160),(x+66+i*62,y-260),(x+4+i*62+0,y-260)],(c,'#FFFFFF')[i%2]) for i in range(6)]; [a.el(x+36+i*72,y-160,36,24,(c,'#FFFFFF')[i%2]) for i in range(6)]
        a.poly([(x+10,y-20),(x+420,y-20),(x+400,y+90),(x+30,y+90)],'#A9683C')
        for q in range(3): [a.el(x+62+q*130+u*34,y-34-(v*30),21,21,F[q]) for v in(0,1) for u in range(3-v)]
cit('farmersmarket',3,'Farmers’ market|Λαϊκή αγορά|Wochenmarkt|Marché du village|Mercado del pueblo|Mercato contadino|Mercado da aldeia|Boerenmarkt',market)
# ---- sea
def submarine(a):
    seabed(a,'sea'); bubbles(a,14,8,y1=500); a.rr(440,380,150,170,30,'#F6A623'); a.rect(500,250,24,140,'#7A8AA0'); a.rr(500,235,110,44,20,'#7A8AA0'); a.poly([(150,600),(60,500),(60,820),(150,720)],'#E4473A'); a.rr(130,500,720,330,160,'#FFD23F'); a.curve([(150,700),(500,740),(840,700),(780,800),(700,830),(280,830),(200,800)],'#F6A623'); [a.el(x,640,72,72,'#E4473A') or a.el(x,640,50,50,'#BFE3F2') for x in(310,500,690)]; a.el(30,660,24,90,'#7A8AA0'); fish(a,700,1000,.65,-1,'#F2788C','#FFFFFF','#C8476B',1); fish(a,260,980,.6,1,'#8A62C8','#FFFFFF','#6F4FB0',1); star(a,520,1190,48,'#E4672A',inn=.5); weed(a,90,1190,280,26,'#3E9E6A','#8CD6A4'); weed(a,920,1190,330,26,'#3E9E6A','#8CD6A4')
sea('submarine',1,'Yellow submarine ride|Βόλτα με υποβρύχιο|Fahrt im U-Boot|Balade en sous-marin|Paseo en submarino|Gita in sottomarino|Passeio de submarino|Tochtje met de duikboot',submarine)
def shark(a):
    seabed(a,'sea'); bubbles(a,4,7,y1=420); a.curve([(420,420),(500,240),(560,230),(580,420)],'#4F6F93'); a.curve([(110,560),(30,380),(20,360),(110,400),(190,560),(110,760),(30,800),(60,700)],'#4F6F93'); a.curve([(120,570),(400,410),(680,400),(900,500),(960,600),(900,680),(700,760),(400,740)],'#6F93BA'); a.curve([(330,700),(600,640),(950,620),(890,690),(700,770),(440,760)],'#EAF2FA'); a.curve([(420,680),(560,700),(430,900),(380,880)],'#4F6F93'); a.curve([(700,610),(800,640),(910,610),(870,680),(780,700),(720,670)],'#C8476B'); [a.poly([(728+i*46,628+(i%4>0)*8),(764+i*46,634),(746+i*46,664)],'#FFFFFF') for i in range(4)]; a.el(800,530,34,38,'#FFFFFF'); a.el(806,532,19,22,'#1D2338'); [a.curve([(x,520),(x+17,522),(x+4,580),(x+10,640),(x-8,640),(x-14,580)],'#4F6F93') for x in(610,570)]; coral(a,180,1190,.9,'#F2788C','#C8476B'); coral(a,820,1190,.95,'#F6A623','#D9722B'); fish(a,520,1010,.6,1,'#FFD166','#FFFFFF','#F6A623',1)
sea('shark',1,'Friendly shark|Φιλικός καρχαρίας|Freundlicher Hai|Gentil requin|Tiburón amistoso|Squalo amichevole|Tubarão simpático|Vriendelijke haai',shark,9.5)
def puffer(a):
    seabed(a,'sea'); bubbles(a,22,8); [a.poly([(500+300*cos(t-.11),580+280*sin(t-.11)),(500+400*cos(t),580+375*sin(t)),(500+300*cos(t+.11),580+280*sin(t+.11))],'#F6A623') for t in [i*2*pi/18+.17 for i in range(18)]]; a.el(500,580,315,295,'#FFD23F'); a.poly([(500-310*cos(pi*t/20),620+252*sin(pi*t/20)) for t in range(21)],'#FFF6DC'); [a.curve(mir(s,((300,520),(420,460),(440,560),(420,640),(300,620))),'#F6872B') for s in(1,-1)]; [a.el(500+s*130,480,78,82,'#FFFFFF') or a.el(500+s*122,486,46,52,'#1D2338') or a.el(500+s*122+14,466,15,15,'#FFFFFF') for s in(1,-1)]; a.el(500,660,84,46,'#E4574F'); a.el(500,660,48,22,'#7A2B22'); [a.el(500+s*u,v,22,20,'#E4872A') for s in(1,-1) for u,v in((60,340),(230,390),(0,400))]; coral(a,170,1190,.8,'#8A62C8','#6F4FB0'); coral(a,840,1190,.8,'#F2788C','#C8476B')
sea('pufferfish',1,'Pufferfish|Φουσκόψαρο|Kugelfisch|Poisson-globe|Pez globo|Pesce palla|Baiacu|Kogelvis',puffer,9.5)
def mermaid(a):
    seabed(a,'sea'); bubbles(a,17,8); S_,HR='#F2C6A0','#C8433A'; a.curve([(500,150),(650,200),(700,380),(780,560),(700,700),(640,560),(360,560),(260,700),(200,540),(300,380),(350,200)],HR)
    a.curve([(420,650),(590,650),(640,760),(610,900),(500,1010),(400,1060),(330,1050),(400,960),(400,800)],'#2F9C95'); a.curve([(340,1040),(240,930),(130,940),(180,1030),(120,1130),(240,1140),(360,1080)],'#5FC9C4')
    for j in range(5): [a.el(440+i*48+(j%2)*24-j*6,720+j*50,22,20,('#5FC9C4','#A9E8E0')[(i+j)%2]) for i in range(4-(j>2))]
    a.curve([(440,480),(560,480),(590,560),(585,670),(425,670),(415,560)],S_); a.curve([(430,560),(500,580),(570,560),(588,610),(500,640),(418,610)],'#8A62C8'); [stem(a,smooth([(500+s*80,510),(500+s*150,600),(500+s*(110 if s<0 else 210),(700 if s<0 else 470))])[:29],34,S_) for s in(1,-1)]; a.rr(472,430,56,70,16,S_); a.el(500,350,105,115,S_); a.curve([(395,350),(400,250),(500,215),(600,250),(605,350),(560,290),(500,275),(440,290)],HR)
    [a.el(500+s*42,360,13,18,'#33241F') for s in(1,-1)]; a.curve([(470,404),(500,414),(530,404),(518,428),(500,434),(482,428)],'#C8476B'); star(a,590,240,46,'#FFD166',inn=.5); star(a,712,440,50,'#F6A623',inn=.5); fish(a,840,860,.6,-1,'#FFD166','#E4672A','#F6A623',1); coral(a,840,1190,.8,'#F2788C','#C8476B'); weed(a,90,820,300,20,'#3E9E6A','#8CD6A4') 
sea('mermaid',2,'Mermaid|Γοργόνα|Meerjungfrau|Sirène|Sirena|Sirena|Sereia|Zeemeermin',mermaid)
def lobster(a):
    seabed(a,'sea'); bubbles(a,30,7,y1=500); C,D='#E4473A','#B4301F'
    for s in(1,-1):
        stem(a,arc(500+s*40,400,500+s*330,90,s*60),17,D); [stem(a,arc(500+s*100,520+i*70,500+s*(300-i*10),620+i*90,s*-40),20,D) for i in range(4)]; stem(a,smooth([(500+s*90,450),(500+s*230,480),(500+s*300,360)])[:29],44,C); a.curve(mir(s,((290,380),(230,250),(270,130),(350,120),(330,230),(400,280),(420,170),(460,270),(420,380),(350,410))),C); a.curve(mir(s,((300,350),(270,260),(300,190),(310,270),(380,330))),'#F58A74')
    for i in range(6): w=130-i*14; a.rr(500-w,620+i*72,2*w,86,34,(C,'#F2695A')[i%2])
    for t in(-60,-30,0,30,60): pet(a,500,1050,150,32,90+t,(D,C)[abs(t)//30%2],.9)
    a.curve([(500,330),(620,400),(640,560),(600,660),(500,690),(400,660),(360,560),(380,400)],C); a.curve([(485,400),(515,400),(520,640),(480,640)],D); [a.el(500+s*62,385,30,32,'#FFFFFF') or a.el(500+s*60,385,16,18,'#1D2338') for s in(1,-1)]; star(a,150,1170,46,'#F6A623',inn=.5); star(a,850,1190,50,'#F2788C',inn=.5)
sea('lobster',2,'Lobster|Αστακός|Hummer|Homard|Langosta|Aragosta|Lagosta|Kreeft',lobster)
def bottle(a):
    room(a,'stripes','#F3E3C6','#E8D2AC','#A9683C','#FFFFFF',900); a.rr(640,440,340,170,30,'#C9E8EC'); a.rr(900,450,90,150,14,'#B98A5A'); a.el(420,560,390,300,'#C9E8EC'); a.el(420,560,350,262,'#E6F6F8'); T=[(420+350*cos(rad_(t)),560+262*sin(rad_(t))) for t in range(12,169,4)]; a.poly(T,'#3E94BC'); a.poly([(420+350*cos(rad_(t)),560+262*sin(rad_(t))) for t in range(32,149,4)],'#2F7FA8')
    a.poly([(200,560),(640,560),(580,650),(270,650)],'#A9683C'); a.poly([(200,560),(640,560),(628,582),(216,582)],'#F6C95C'); a.poly([(620,560),(700,520),(700,536),(636,580)],'#7A4A2E')
    for x,h in((300,200),(430,240),(550,190)): a.rect(x-8,560-h,16,h,'#7A4A2E'); [a.curve([(x-w,y),(x+w,y),(x+w+14,y+30),(x+w,y+58),(x-w,y+58),(x-w+16,y+30)],c) for w,y,c in((44,566-h,'#FFFFFF'),(56,632-h,'#F3E3C6'),(62,698-h if h>195 else 632-h,'#FFFFFF'))]; a.poly([(x,556-h),(x+52,540-h),(x,524-h)],'#E4473A')
    a.curve([(160,440),(260,360),(300,350),(220,440),(170,520)],'#FFFFFF'); [a.poly([(x-60,1010),(x+60,1010),(x+90,850-0),(x-90,850)],'#7A4A2E') for x in(230,620)]; a.rect(130,1000,610,44,'#5A3018'); a.rr(760,1000,190,150,14,'#2F6DA8'); a.rect(760,1030,190,24,'#F6C95C'); a.rr(740,960,190,44,10,'#C8433A'); star(a,140,1160,56,'#E4672A',inn=.5); [a.el(x,1190,40,28,c) for x,c in((330,'#F2A0B5'),(480,'#FFE8C8'))]
sea('shipbottle',3,'Ship in a bottle|Καράβι σε μπουκάλι|Buddelschiff|Bateau en bouteille|Barco en una botella|Nave in bottiglia|Barco na garrafa|Schip in een fles',bottle)
def nautilus(a):
    seabed(a,'deep'); bubbles(a,19,9,'#8FC4DE',1050); cx,cy=520,560; R=lambda t:34*math.exp(.172*t); T=lambda t:(cx+R(t)*cos(t+.6),cy+R(t)*sin(t+.6)); N0=14.3
    for i,(L,b) in enumerate(((330,-20),(350,4),(330,28),(290,50))): x,y=T(N0-.45); stem(a,arc(x,y,x+L*.55,y+110+i*66,(-40,40)[i%2]),36,('#F2A0B5','#FBD0DA')[i%2])
    a.poly([T(t*N0/200) for t in range(201)]+[T(N0-6.283*t/60) for t in range(61)],'#FFF1DC')
    k=22; ts=[N0-i*.36 for i in range(24)]
    for i in range(23):
        u,v=ts[i],ts[i+1]; o=[T(v+(u-v)*q/6) for q in range(7)]; inn=[T(v+(u-v)*q/6-6.283) if v>6.6 else (cx,cy) for q in range(6,-1,-1)]; a.poly(o+inn,(('#E4672A','#FFF1DC') if i<11 else ('#F6A66A','#FFE8C8'))[i%2])
    a.el(cx,cy,48,48,'#C8476B'); x,y=T(N0-.75); a.el(x-60,y+16,46,46,'#FFFFFF'); a.el(x-56,y+18,24,26,'#1D2338'); coral(a,160,1190,.8,'#8A62C8','#6F4FB0'); weed(a,900,1190,420,22,'#3E9E6A','#8CD6A4'); fish(a,220,200,.65,1,'#FFD166','#FFFFFF','#F6A623',2)
sea('nautilus',2,'Nautilus|Ναυτίλος|Nautilus|Nautile|Nautilo|Nautilo|Náutilo|Nautilus',nautilus)
def coralg(a):
    a.rect(0,0,W,H,'#1F5F8A'); rays(a,500,-40,22,(300,560,820,1500),(('#BFE8F0','#A5DCE8'),('#7CCFDD','#66C0D2'),('#4FB3CC','#42A3BE'),('#3393B8','#2B85AA'))); a.wave(1080,20,700,.2,'#F3DDA8')
    for x,y,k,c,d in((130,1130,1.35,'#F2788C','#C8476B'),(870,1130,1.35,'#8A62C8','#6F4FB0'),(500,1200,1.1,'#F6A623','#D9722B')): coral(a,x,y,k,c,d)
    for x,y,c in((320,1130,'#5FC9C4'),(690,1130,'#F2A0B5')): [a.rr(x+u-24,y-h,48,h,24,c) or a.el(x+u,y-h+24,13,13,'#1F5F8A') for u,h in((-60,150),(0,230),(60,170))]
    for q in((300,330,1,1,'#FFD166','#5E4FA2','#F6A623',2),(720,250,.95,-1,'#F2788C','#FFFFFF','#C8476B',3),(520,560,1.05,1,'#FF9F43','#FFFFFF','#E4672A',2),(820,640,.8,-1,'#5FC9C4','#FFFFFF','#2F9C95',2),(190,700,.8,1,'#C39BE0','#7A3FA0','#9B5FC0',2)): fish(a,*q)
    star(a,250,1220,40,'#E4672A',inn=.5); star(a,760,1215,40,'#FFD166',inn=.5); bubbles(a,41,7,'#DDF4F8',900)
sea('coralgarden',3,'Coral garden|Κήπος των κοραλλιών|Korallengarten|Jardin de corail|Jardín de coral|Giardino di corallo|Jardim de coral|Koraaltuin',coralg)
# ---- food
def coffee(a):
    room(a,'circle','#F6E3CF','#FFF3E4','#8A5A3C','#FFFFFF',700); a.el(500,980,440,190,'#FFFFFF'); a.el(500,970,360,140,'#E8EEF4'); stem(a,smooth([(700,640),(840,620),(840,800),(670,830)])[:43],44,'#C8433A'); a.poly([(260,560),(740,560)]+[(500+240*cos(t*pi/20),620+300*sin(t*pi/20)) for t in range(21)],'#E4574F'); a.el(500,560,240,66,'#FFFFFF'); a.el(500,564,204,50,'#7A4A2E'); heart(a,500,566,.8,'#F2D6A8'); [a.curve([(x,450),(x+34,370),(x-14,290),(x+30,200),(x+58,290),(x+16,370),(x+52,450)],'#FFFFFF') for x in(390,560)]
    a.curve([(100,1090),(180,980),(330,930),(480,980),(540,1090),(470,1070),(400,1130),(240,1130),(170,1070)],'#E8A94F'); [a.curve([(x,y),(x+40,y-10),(x+70,1120),(x+20,1130)],'#C9822B') for x,y in((210,980),(320,945),(410,980))]
foo('coffee',1,'Coffee and croissant|Καφές και κρουασάν|Kaffee und Croissant|Café et croissant|Café y cruasán|Caffè e cornetto|Café e croissant|Koffie en croissant',coffee,10)
def burger(a):
    room(a,'dots','#FFE3B8','#FFF3DC','#E4473A','#FFFFFF',940); a.el(500,1060,430,110,'#FFFFFF'); a.rr(210,900,580,120,56,'#E8A94F'); a.rr(180,810,640,100,46,'#7A4326'); a.curve([(160,820),(200,770),(820,770),(840,820),(760,850),(700,900),(640,840),(540,850),(470,910),(400,845),(280,850),(220,870)],'#FFC93F'); [a.el(x,770,110,34,'#E4473A') for x in(300,500,700)]; a.curve([(150,740),(220,690),(780,690),(850,740),(800,775),(730,745),(660,780),(590,745),(500,782),(410,745),(340,780),(270,745),(200,775)],'#7CC46E'); a.poly([(170,710)]+[(500-330*cos(pi*t/24),700-310*sin(pi*t/24)) for t in range(25)]+[(830,710)],'#E8A94F'); [a.leaf(x,y,52,20,t,'#FFF1D6','#FFF1D6') for x,y,t in((380,480,20),(480,430,-10),(600,470,30),(330,590,-20),(470,560,15),(620,590,-25),(720,590,20))]; a.rect(488,230,24,180,'#C9954F'); a.el(500,250,48,38,'#6DB35F')
foo('burger',1,'Burger|Μπέργκερ|Burger|Hamburger|Hamburguesa|Hamburger|Hambúrguer|Hamburger',burger,10)
def melon(a):
    a.rect(0,0,W,H,'#FFF0C9'); [a.poly([(i*220-300,0),(i*220-190,0),(i*220+310,1250),(i*220+200,1250)],'#FFE3A0') for i in range(8)]
    def sl(x,y,R,t):
        r=rad_(t); Q=lambda R0:[(x+R0*cos(r+pi*i/24),y+R0*sin(r+pi*i/24)) for i in range(25)]; a.poly(Q(R),'#3E9A50'); a.poly(Q(R*.9),'#DDF0B8'); a.poly(Q(R*.8),'#F2604C'); [pet(a,x+R*d*cos(r+u),y+R*d*sin(r+u),R*.13+8,R*.045+7,math.degrees(r+u),'#33241F') for u,d in((.45,.52),(1.0,.55),(1.57,.52),(2.14,.55),(2.69,.52),(1.25,.25),(1.9,.25))]
    sl(500,250,390,0); sl(280,820,270,-14); sl(740,860,270,12); [a.el(x,y,44,44,'#F6A623') or a.el(x,y,28,28,'#FFE08A') for x,y in((110,120),(890,130),(500,770),(500,1170),(80,1160),(930,1180))]
foo('watermelon',1,'Watermelon slices|Φέτες καρπούζι|Wassermelone|Tranches de pastèque|Rodajas de sandía|Fette di anguria|Fatias de melancia|Watermeloen',melon,9.5)
def tart(a):
    a.rect(0,0,W,H,'#CFE6E4'); [a.el(100+i*200+(j%2)*100-50,60+j*160,38,38,'#E6F4F2') for j in range(9) for i in range(6)]; [a.el(500+440*cos(i*pi/14),625+440*sin(i*pi/14),56,56,('#E0A050','#F2C27A')[i%2]) for i in range(28)]; a.el(500,625,430,430,'#E0A050'); a.el(500,625,392,392,'#FFF1C2')
    for i in range(16): t=i*pi/8; x,y=500+325*cos(t),625+325*sin(t); r=rad_(math.degrees(t)); a.leaf(500+262*cos(t),625+262*sin(t),124,44,math.degrees(t),'#E4405F','#F2788C',.5)
    for i in range(12): t=i*pi/6+.26; x,y=500+205*cos(t),625+205*sin(t); a.el(x,y,50,50,'#8CCB74'); a.el(x,y,38,38,'#C4E8A8'); a.el(x,y,16,16,'#FFFFFF')
    for i in range(8): t=i*pi/4; a.el(500+115*cos(t),625+115*sin(t),40,40,('#4F5FB8','#6F7FD8')[i%2])
    a.el(500,625,72,72,'#F6A623'); star(a,500,625,62,'#FFD166',10,.5); a.el(500,625,20,20,'#E4672A'); [a.leaf(x,y,110,32,t,'#6DB35F','#3E8E50') for x,y,t in((40,90,30),(960,90,150),(40,1170,-30),(960,1170,210))]
foo('fruittart',3,'Fruit tart|Τάρτα με φρούτα|Obsttorte|Tarte aux fruits|Tarta de frutas|Crostata di frutta|Tarte de frutas|Vruchtentaart',tart)
def ramen(a):
    a.rect(0,0,W,H,'#B9483A'); [a.rect(0,i*160,W,80,'#C8584A') for i in range(8)]; a.el(500,660,420,420,'#2B3B5C'); a.el(500,660,380,380,'#FFFFFF'); a.el(500,660,350,350,'#F2B45A'); [stem(a,arc(230+i*46,560+i*12,420+i*60,900-i*14,(-60,60)[i%2]),21,'#FFE9A8') for i in range(6)]
    a.el(350,520,105,120,'#FFFFFF',-20); a.el(350,520,62,66,'#F6872B'); a.el(620,460,88,88,'#FFFFFF'); star(a,620,460,72,'#F2A0B5',10,.65); a.el(620,460,28,28,'#FFFFFF'); [a.curve([(x,y),(x+110,y-50),(x+190,y+20),(x+120,y+90),(x+20,y+80)],'#C98A6B') or a.curve([(x+40,y+14),(x+110,y-12),(x+150,y+22),(x+110,y+56),(x+50,y+52)],'#F2CDB4') for x,y in((590,620),(560,740))]; a.poly([(270,330),(400,290),(440,430),(330,440)],'#2F5A4A'); [a.el(x,y,20,20,'#6DB35F') for x,y in((480,560),(520,620),(470,690),(420,770),(700,560),(520,900),(330,800))]; [a.leaf(x,y,150,34,t,'#6DB35F','#3E8E50') for x,y,t in((280,760,60),(300,740,100))]; [stem(a,[(560+u,330),(960+u*.3,60)],22,'#7A3A24') for u in(0,70)]
    a.el(130,1130,95,70,'#FFFFFF'); a.el(130,1126,68,46,'#4A2A1E'); a.rr(760,1100,200,80,20,'#F6C95C')
foo('ramen',2,'Bowl of ramen|Μπολ ράμεν|Schüssel Ramen|Bol de ramen|Tazón de ramen|Ciotola di ramen|Tigela de ramen|Kom ramen',ramen)
def wine(a):
    room(a,'arch','#E9DDE6','#F8F1F6','#A9683C','#FFFFFF',770); vessel(a,'bottle',270,330,1.35,'#3E7A5C','#2B2F3A','#FFF1D6'); a.rr(224,250,92,70,10,'#C8433A'); heart(a,270,655,.9,'#C8476B')
    a.curve([(560,340),(780,340),(790,480),(740,590),(690,610),(650,610),(600,590),(550,480)],'#EAF3F6'); a.curve([(556,440),(784,440),(780,500),(736,584),(690,602),(650,602),(604,584),(560,500)],'#A9304F'); a.rect(658,605,24,190,'#D3E2EA'); a.el(670,805,100,28,'#D3E2EA')
    a.el(640,1030,320,100,'#C98A4B'); a.poly([(480,1000),(760,900),(860,1000)],'#FFD95A'); a.poly([(480,1000),(860,1000),(860,1080),(480,1080)],'#F6B72F'); [a.el(x,y,r,r*.8,'#FFE9A8') for x,y,r in((580,1040,24),(700,1036,30),(800,1046,20))]
    for j,n in enumerate((5,4,3,2,1)): [a.el(230+(i-(n-1)/2)*62,900+j*52,34,34,('#7A3FA0','#9B5FC0')[(i+j)%2]) for i in range(n)]
    a.leaf(230,880,150,48,-30,'#6DB35F','#3E8E50'); a.leaf(230,880,130,42,-150,'#6DB35F','#3E8E50')
foo('winecheese',2,'Wine and cheese|Κρασί και τυρί|Wein und Käse|Vin et fromage|Vino y queso|Vino e formaggio|Vinho e queijo|Wijn en kaas',wine)
def ginger(a):
    sky(a,'night',900); stars(a,18,8,330); a.wave(900,16,800,.2,'#FFFFFF'); G_='#B4703A'; a.rect(230,560,540,420,G_); a.poly([(150,590),(500,200),(850,590)],'#8A4F28'); a.poly([(150,590),(500,200),(850,590),(810,600),(770,560),(730,610),(690,565),(650,612),(610,565),(570,612),(500,560),(430,612),(390,565),(350,612),(310,565),(270,610),(230,560),(190,600)],'#FFFFFF') ; a.poly([(250,520),(500,245),(750,520)],G_)
    [a.el(500+u,v,26,26,c) for u,v,c in((-160,460,'#E4405F'),(0,300,'#FFD166'),(160,460,'#6DB35F'),(-80,380,'#5B9BD5'),(80,380,'#F2788C'))]; a.el(500,450,58,58,'#FFFFFF'); a.el(500,450,40,40,'#FFE08A'); door(a,420,980,160,270,'#FFFFFF'); door(a,440,980,120,240,'#C8433A'); a.el(530,880,14,14,'#FFD166'); [a.rr(x-12,690,124,130,12,'#FFFFFF') or a.rect(x,702,46,106,'#FFE08A') or a.rect(x+54,702,46,106,'#FFE08A') for x in(280,620)]
    for x in(200,800):
        for i in range(6): a.poly([(x-24,980-i*62),(x+24,980-i*62-24),(x+24,980-i*62-62),(x-24,980-i*62-38)],('#E4473A','#FFFFFF')[i%2])
        a.el(x,600,46,46,'#F2788C'); a.el(x,600,24,24,'#FFFFFF')
    [a.el(260+i*68,975,28,28,('#E4405F','#FFD166','#6DB35F')[i%3]) for i in(0,1,6,7)]; a.poly([(430,985),(570,985),(660,1260),(340,1260)],'#F3D9B8'); [a.el(x,y,34,28,c) for x,y,c in((390,1060,'#5B9BD5'),(610,1060,'#E4405F'),(360,1150,'#FFD166'),(645,1150,'#6DB35F'))]
    for x in(110,890): a.el(x,1040,62,62,G_); a.same(); a.rr(x-50,1085,100,110,40,G_); a.same(); a.rr(x-90,1100,180,46,23,G_); [a.el(x+u,1034,9,9,'#33241F') for u in(-22,22)]; [a.el(x,1120+v,13,13,'#E4405F') for v in(0,40)]
foo('gingerbread',3,'Gingerbread house|Σπιτάκι από τζίντζερ|Lebkuchenhaus|Maison en pain d’épices|Casa de jengibre|Casetta di pan di zenzero|Casa de gengibre|Peperkoekhuisje',ginger)
def salad(a):
    a.rect(0,0,W,H,'#EAF3FC'); [a.rect(i*250+60,0,60,H,'#BFD9F2') for i in range(4)]; [a.rect(0,i*250+70,W,60,'#9CC1E8') for i in range(5)]; a.el(500,640,430,400,'#2F6DA8'); a.el(500,640,390,360,'#FFFFFF'); a.el(500,640,340,312,'#DDEBC8')
    [a.poly([(x,y),(x+95*cos(rad_(t)),y+95*sin(rad_(t)))]+[(x+95*cos(rad_(t+j*20)),y+95*sin(rad_(t+j*20))) for j in range(1,7)],'#E4473A') for x,y,t in((280,540,-60),(690,520,60),(330,790,-130),(620,860,-40),(480,400,30))]; [a.el(x,y,54,54,'#5BAA57') or a.el(x,y,40,40,'#D3EFC0') for x,y in((400,500),(600,430),(740,720),(250,680),(480,850))]; [a.el(x,y,34,28,'#5A3A6B') or a.el(x,y,12,10,'#EFE0FA') for x,y in((330,430),(560,520),(700,830),(360,650),(560,770))]
    [a.el(x,y,62,26,'#C39BE0',t) for x,y,t in((420,620,30),(640,630,-40),(400,900,10))]; a.poly([(400,640),(580,590),(650,700),(470,760)],'#FFFFFF'); a.poly([(400,640),(470,760),(470,800),(396,678)],'#DCE6EE'); a.poly([(470,760),(650,700),(650,740),(470,800)],'#C9D6E2'); [a.leaf(x,y,54,16,t,'#6DB35F','#3E8E50') for x,y,t in((470,680,10),(540,650,-20),(540,700,30))]
    a.rr(60,1080,70,150,20,'#F6C95C'); a.rr(72,1040,46,46,10,'#7A4A2E'); [a.leaf(x,y,130,32,t,'#7CA05C','#5B8A4B') for x,y,t in((780,1190,-20),(800,1180,-60),(760,1160,190))]; [a.el(x,y,28,34,'#5B7A3A') for x,y in((850,1210),(760,1220))]
foo('greeksalad',2,'Greek salad|Χωριάτικη σαλάτα|Griechischer Salat|Salade grecque|Ensalada griega|Insalata greca|Salada grega|Griekse salade',salad)
