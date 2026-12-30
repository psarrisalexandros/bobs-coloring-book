"""Pictures 141 to 240, fourth part: patterns, home, travel, seasons."""
PACK[0]=2
def pat(id,lv,n,f,r=None): pic(id,'patterns',lv,n,f if f.__name__=='g' or f.__qualname__.startswith(('mand','P_')) else P_(f),r)
def hom(id,lv,n,f,r=None): pic(id,'home',lv,n,P_(f),r)
def tra(id,lv,n,f,r=None): pic(id,'travel',lv,n,P_(f),r)
def sez(id,lv,n,f,r=None): pic(id,'seasons',lv,n,P_(f),r)
pat('mandala_rose',3,'Rose mandala|Μάνταλα με ρόδα|Rosen-Mandala|Mandala de roses|Mandala de rosas|Mandala di rose|Mandala de rosas|Rozenmandala',mand('#EAF1E4',[('l',16,485,48,'#8CCB74','#4F9E58'),('d',400,'#8F2F4A'),('a',16,350,48,('#F2A0B5','#FFE3EA')),('d',300,'#FFF1DC'),('p',14,295,52,('#E4405F','#F2788C')),('d',190,'#8F2F4A'),('p',12,182,42,('#F7A8C4','#FFD3DE')),('p',10,130,34,('#E4405F','#C42848')),('p',8,84,24,('#FFD166','#F6A623')),('d',26,'#FFF1DC')],[('d',200,'#C8DDB8'),('p',12,190,42,('#F2A0B5','#E4405F')),('p',10,120,30,('#FFE3EA','#FFFFFF')),('d',40,'#FFD166')]))
pat('mandala_peacock',3,'Peacock mandala|Μάνταλα παγώνι|Pfauen-Mandala|Mandala paon|Mandala pavo real|Mandala pavone|Mandala pavão|Pauwenmandala',mand('#103F4A',[('p',14,490,100,('#2F9C95','#1F7F78')),('o',14,405,52,('#F6C95C',)),('o',14,405,36,('#2F5FA8',)),('o',14,405,17,('#BFE8E0',)),('d',300,'#F6C95C'),('d',282,'#1F4F6A'),('p',14,278,56,('#5FC9C4','#8CCB74')),('o',14,205,18,('#F6872B',)),('d',150,'#2F5FA8'),('s',12,142,.6,'#F6C95C'),('d',80,'#2F9C95'),('p',8,76,24,('#FFF1DC','#BFE8E0')),('d',24,'#F6872B')],[('d',190,'#1F7F78'),('l',12,182,30,'#5FC9C4','#2F9C95'),('d',70,'#F6C95C'),('d',46,'#2F5FA8')]))
pat('mandala_simple',1,'Simple flower mandala|Απλό μάνταλα λουλούδι|Einfaches Blumen-Mandala|Mandala fleur simple|Mandala de flor sencillo|Mandala fiore semplice|Mandala de flor simples|Eenvoudige bloemenmandala',mand('#FFF1DC',[('p',8,470,150,('#F2A0B5','#F7C6D3')),('d',300,'#C8476B'),('p',8,290,96,('#FFD166','#FFEDB5'),22.5),('d',150,'#2F9C95'),('p',6,140,58,('#BFE8E0',)),('d',58,'#F6872B')],[('d',150,'#BFE8E0'),('d',84,'#2F9C95')]),12)
pat('mandala_snow',2,'Snowflake mandala|Μάνταλα χιονονιφάδα|Schneeflocken-Mandala|Mandala flocon|Mandala copo de nieve|Mandala fiocco di neve|Mandala floco de neve|Sneeuwvlokmandala',mand('#2F5FA8',[('d',480,'#3F78C4'),('l',6,470,60,'#FFFFFF','#D3E6FA',30),('p',6,440,70,('#BFDCF7',),0),('t',12,330,420,('#EAF4FF',),.5),('d',330,'#2F5FA8'),('p',12,320,56,('#FFFFFF','#9CC7F5')),('d',190,'#5E9AD6'),('s',12,182,.6,'#FFFFFF'),('d',100,'#2F5FA8'),('s',6,96,.5,'#EAF4FF'),('d',28,'#9CC7F5')],[('d',180,'#3F78C4'),('s',12,165,.55,'#EAF4FF'),('d',60,'#5E9AD6')]))
pat('mandala_autumn',2,'Autumn mandala|Φθινοπωρινό μάνταλα|Herbst-Mandala|Mandala d’automne|Mandala de otoño|Mandala d’autunno|Mandala de outono|Herfstmandala',mand('#FBE7CC',[('l',10,485,84,'#E4672A','#B8451A'),('l',10,400,70,'#F6A623','#D9822B',18),('d',270,'#8F2B25'),('a',12,235,36,('#F6C95C','#8A5232')),('d',190,'#FFF1DC'),('p',10,180,46,('#8CB36B','#5B8A4B')),('d',90,'#C8433A'),('p',8,84,26,('#FFD166',)),('d',28,'#7A4A2E')],[('d',180,'#F6C95C'),('l',12,170,32,'#C8433A','#8F2B25'),('d',56,'#8A5232')]))
def wavep(a):
    cs=(('#2F5FA8','#FFFFFF','#7EC3EA'),('#2F9C95','#FFF6DC','#A9E8E0'),('#4F4588','#FFFFFF','#C3B2EE')); a.rect(0,0,W,H,'#EAF3FC'); r=125
    for j in range(13):
        for i in range(6):
            x,y=i*2*r-(j%2)*r,40+j*r*.82; c=cs[(i+j//2)%3]
            for q,(k,col) in enumerate(((.99,c[0]),(.76,c[1]),(.54,c[2]),(.3,c[0]))): a.el(x,y+r*.5,r*k,r*k,col)
pat('waves',2,'Japanese waves|Ιαπωνικά κύματα|Japanische Wellen|Vagues japonaises|Olas japonesas|Onde giapponesi|Ondas japonesas|Japanse golven',wavep)
def fishsc(a):
    a.rect(0,0,W,H,'#1F4F6A'); cs=('#F2788C','#F6A623','#FFD166','#8CCB74','#2F9C95','#5B9BD5','#8A62C8'); r=100
    for j in range(15):
        for i in range(7): x,y=i*2*r-(j%2)*r,j*r*.92; c=cs[(i+j)%7]; a.el(x,y,r*.98,r*.98,c)
pat('scales',1,'Rainbow scales|Λέπια σε χρώματα ουράνιου τόξου|Regenbogenschuppen|Écailles arc-en-ciel|Escamas arcoíris|Squame arcobaleno|Escamas arco-íris|Regenboogschubben',fishsc)
def startess(a):
    a.rect(0,0,W,H,'#FFF1DC'); cs=(('#2F6DA8','#F6C95C'),('#C8476B','#FFE3EA'),('#2F9C95','#FFF6DC'),('#E4672A','#FFE0C2'))
    def f(x,y,s,i,j):
        c,d=cs[(i+2*j)%4]; h=s/2; a.rect(x-h,y-h,s,s,d); star(a,x,y,h*.99,c,8,.6); star(a,x,y,h*.58,d,8,.62); a.el(x,y,h*.22,h*.22,c)
        [a.poly([(x+u*h,y+v*h),(x+u*h*.55,y+v*h),(x+u*h*.72,y+v*h*.72),(x+u*h,y+v*h*.55)],cs[(i+2*j+1)%4][0]) for u in(1,-1) for v in(1,-1)]
    tile(a,f,4,5)
pat('startiles',3,'Star tiles|Πλακάκια με αστέρια|Sternfliesen|Carreaux étoilés|Azulejos de estrellas|Piastrelle stellate|Azulejos com estrelas|Sterrentegels',startess)
def folk(a):
    a.rect(0,0,W,H,'#FFF6E6'); a.rr(40,40,920,1170,60,'#2B3B5C'); a.rr(66,66,868,1118,44,'#FFF6E6'); heart(a,500,900,3.1,'#D8433B'); heart(a,500,900,2.1,'#F6C95C'); bloom(a,'five',500,890,70,PI)
    stem(a,[(500,790),(500,330)],24,'#3E8E50'); bloom(a,'tulip',500,230,130,PK)
    for s in(1,-1):
        for y0,x1,y1,k,c in((700,300,480,'dahlia',PU),(560,220,250,'tulip',YE),(790,322,700,'daisy',('#2F6DA8','#9CC7F5','#F6C95C'))): stem(a,arc(500,y0,500+s*x1,y1+60,s*50),19,'#3E8E50'); bloom(a,k,500+s*x1,y1,100,c)
        [a.leaf(500+s*18,y,130,32,(-90+s*60),'#6DB35F','#3E8E50') for y in(640,470)]; a.leaf(500+s*150,680,110,28,-90+s*10,'#6DB35F','#3E8E50'); a.leaf(500+s*240,770,110,28,90-s*50,'#6DB35F','#3E8E50')
        x=500+s*280; a.curve([(x-s*110,980),(x-s*20,930),(x+s*60,960),(x+s*90,1040),(x+s*20,1100),(x-s*70,1080)],'#2F9C95'); a.poly([(x+s*70,1000),(x+s*130,940),(x+s*140,1040)],'#F6A623'); a.el(x-s*105,975,46,42,'#2F9C95'); a.poly([(x-s*145,960),(x-s*185,980),(x-s*145,992)],'#F6A623'); a.el(x-s*112,968,11,11,'#FFF6E6'); a.curve([(x-s*40,1000),(x+s*40,980),(x+s*50,1040),(x-s*10,1060)],'#F6C95C')
    [star(a,x,y,38,'#D8433B',8,.5) for x,y in((130,130),(870,130),(130,1120),(870,1120))]
pat('folkart',3,'Folk art garden|Λαϊκή τέχνη με λουλούδια|Volkskunst-Garten|Jardin d’art populaire|Jardín de arte popular|Giardino folk|Jardim de arte popular|Volkskunst tuin',folk)
def meander(a):
    a.rect(0,0,W,H,'#FFF6E6'); B,T='#2F5FA8','#C8693A'
    for y in(40,1070):
        a.rect(0,y,W,140,B)
        for i in range(5): x=i*200+10; a.poly([(x+20,y+20),(x+170,y+20),(x+170,y+106),(x+80,y+106),(x+80,y+62),(x+120,y+62),(x+120,y+80),(x+146,y+80),(x+146,y+44),(x+46,y+44),(x+46,y+122),(x+20,y+122)],'#FFF6E6')
    a.rect(0,200,W,24,T); a.rect(0,1026,W,24,T)
    rosette(a,500,625,[('d',330,T),('p',16,322,56,('#FFF6E6','#F6C95C')),('d',190,B),('t',16,130,182,('#FFF6E6',)),('d',126,'#FFF6E6'),('p',8,118,38,(T,'#E8955C')),('d',38,B)])
    for s in(1,-1):
        x=500+s*425
        for i in range(9): y=270+i*88; a.leaf(x,y+60,95,24,-90-s*38,'#7CA05C','#4F7A3E'); a.leaf(x,y+60,95,24,-90+s*38,'#4F7A3E','#7CA05C')
        [a.el(x,y,22,26,'#5A3A6B') for y in(320,496,672,848)]
    for x,y in((290,300),(710,300),(290,950),(710,950)): rosette(a,x,y,[('d',74,'#F6C95C'),('p',8,70,22,(B,T)),('d',22,'#FFF6E6')])
pat('greekkey',2,'Greek key|Μαίανδρος|Griechischer Mäander|Frise grecque|Greca|Greca antica|Grega antiga|Griekse meander',meander)
def hexfl(a):
    a.rect(0,0,W,H,'#FFFFFF'); s=118; h=s*.866; cs=('#F2A0B5','#FFD166','#9CC7F5','#A9DDB6','#C3B2EE','#F6B26B')
    for j in range(-1,8):
        for i in range(-1,6):
            x,y=i*2*h+(j%2)*h,j*1.5*s+20; c=cs[(i*2+j*3+(j//2))%6]; a.poly([(x+s*.94*sin(k*pi/3),y-s*.94*cos(k*pi/3)) for k in range(6)],c); star(a,x,y,s*.6,'#FFFFFF',6,.5); a.el(x,y,s*.2,s*.2,c)
pat('honeycomb',2,'Honeycomb stars|Κηρήθρα με αστέρια|Wabensterne|Étoiles en nid d’abeille|Panal de estrellas|Alveare di stelle|Favo de estrelas|Honingraatsterren',hexfl)
def flpat(a):
    a.rect(0,0,W,H,'#24484A'); K=('five','daisy','hib','rose','dahlia','lily'); CC=(PI,('#FFFFFF','#EAF0F8','#F6B72F'),OR[:2]+('#FFD166',),PK,PU,('#FFD166','#F6A623','#FFFFFF','#C9722B'))
    P=[(110,120,110),(360,90,95),(610,140,120),(870,110,105),(220,330,100),(480,340,110),(760,360,105),(950,370,80),(70,540,100),(340,570,120),(620,590,100),(870,610,115),(190,790,105),(480,820,115),(750,850,105),(70,1000,90),(320,1040,115),(600,1070,105),(880,1070,115),(150,1190,80),(460,1220,70),(740,1230,80)]
    for i,(x,y,R) in enumerate(P): [a.leaf(x,y,R*1.42,R*.3,t+i*37,'#6DB35F','#3E8E50') for t in(0,125,240)]
    for i,(x,y,R) in enumerate(P): bloom(a,K[i*5%6 if i%2 else (i//2)%6],x,y,R,CC[i*5%6 if i%2 else (i//2)%6],i*23)
pat('flowerpattern',3,'Sea of flowers|Θάλασσα από λουλούδια|Blütenmeer|Mer de fleurs|Mar de flores|Mare di fiori|Mar de flores|Bloemenzee',flpat)
# ---- home
def fire(a):
    room(a,'stripes','#E9DCE8','#DCC9DC','#A9683C','#FFFFFF',960); a.rect(210,430,580,540,'#C8693A'); [a.rect(218+i*96-(j%2)*48 if i or not j%2 else 218,438+j*66,(88 if (i or not j%2) else 40),58,('#D9855A','#B85A34')[(i+j)%2]) for j in range(8) for i in range(6)]; a.rect(170,380,660,60,'#7A4A2E'); door(a,310,970,380,400,'#3A2A2A')
    for x,y,k,c in((430,960,1,'#E4473A'),(570,960,1,'#E4473A'),(500,960,1.35,'#F6872B'),(500,965,.8,'#FFD166')): a.curve([(x-70*k,y),(x-84*k,y-80*k),(x-30*k,y-130*k),(x,y-210*k),(x+30*k,y-130*k),(x+84*k,y-80*k),(x+70*k,y)],c)
    [stem(a,p,34,c) for p,c in(([(380,965),(600,935)],'#7A4A2E'),([(400,935),(620,965)],'#8A5A3C'))]; a.rr(330,80,340,250,14,'#F6C95C'); a.rect(355,105,290,200,'#BFE3F2'); a.poly([(355,305),(450,180),(530,260),(590,200),(645,305)],'#6DB35F'); [ (a.rect(x-20,290,40,92,'#FFF6DC'),a.curve([(x-16,286),(x,236),(x+16,286),(x,296)],'#F6872B')) for x in(230,770)]
    a.el(500,1130,430,90,'#2F6DA8'); a.el(500,1126,350,62,'#7EC3EA'); a.curve([(330,1130),(340,1060),(430,1040),(560,1050),(620,1090),(610,1140),(480,1160)],'#F39A45'); a.el(640,1075,62,54,'#F39A45'); [a.poly([(600+u,1040),(612+u,985),(644+u,1030)],'#D9722B') for u in(0,46)]
hom('fireplace',2,'By the fireplace|Δίπλα στο τζάκι|Am Kamin|Au coin du feu|Junto a la chimenea|Accanto al camino|Junto à lareira|Bij de open haard',fire)
def bath(a):
    room(a,'tiles','#EAF6F8','#CFE6EE','#7FB7BE','#FFFFFF',900); a.rr(640,90,250,300,125,'#F6C95C'); a.rr(664,114,202,252,100,'#DFF2F9'); a.poly([(110,640),(890,640),(840,920),(760,980),(240,980),(160,920)],'#F2788C'); a.rr(80,600,840,60,28,'#FFFFFF'); [a.el(x,1000,38,34,'#F6C95C') for x in(270,730)]
    for x,y,r in((200,590,60),(290,560,76),(390,585,64),(480,550,80),(580,580,66),(670,560,72),(770,590,58)): a.el(x,y,r,r*.85,'#FFFFFF')
    [a.el(x,y,r,r,'#BFE3F2') for x,y,r in((330,420,30),(430,350,24),(250,360,20),(540,410,34))]; a.curve([(600,520),(610,440),(680,420),(720,470),(790,470),(800,530),(740,570),(640,565)],'#FFD23F'); a.el(655,400,56,52,'#FFD23F'); a.poly([(602,400),(560,418),(606,430)],'#F6872B'); a.el(640,392,11,12,'#33241F')
    stem(a,smooth([(130,600),(130,470),(200,450),(210,510)])[:43],30,'#A9B4C4'); a.el(500,1130,300,60,'#FFFFFF'); vessel(a,'pot',910,940,.55,'#2F9C95','#1F6F74','#FFFFFF'); [a.leaf(910,930,190,38,t,'#6DB35F','#3E8E50') for t in(-150,-120,-90,-60,-30)]
hom('bubblebath',1,'Bubble bath|Αφρόλουτρο|Schaumbad|Bain moussant|Baño de burbujas|Bagno di schiuma|Banho de espuma|Schuimbad',bath,9.5)
def sewing(a):
    room(a,'dots','#FBE3E8','#FFF3F6','#C98A55','#FFFFFF',760); a.rect(100,104,800,24,'#7A4A2E'); [ (1,a.poly(p,c)) for x,p,c in((230,[(150,120),(310,120),(350,360),(110,360)],'#8A62C8'),(520,[(430,120),(610,120),(590,360),(450,360)],'#2F9C95'),(780,[(700,120),(860,120),(860,300),(780,360),(700,300)],'#F6A623'))]
    a.rr(200,820,560,70,20,'#2F6DA8'); a.poly([(640,520),(740,520),(740,830),(640,830)],'#3F7FC0'); a.rr(250,480,490,110,50,'#3F7FC0'); a.rect(270,580,70,120,'#3F7FC0'); a.rect(293,690,20,110,'#C9CFD6'); a.el(770,560,60,60,'#F6C95C'); a.el(770,560,24,24,'#2F6DA8'); a.rect(480,440,34,44,'#E4405F'); a.rect(470,424,54,20,'#FFF1DC'); [bloom(a,'five',x,540,46,WH) for x in(430,570)]
    a.curve([(200,810),(480,800),(560,830),(420,900),(300,1030),(120,1010),(80,900)],'#F2788C'); [a.el(x,y,18,18,'#FFFFFF') for x,y in((170,880),(270,860),(210,950),(330,900),(150,970))]
    for i,c in enumerate(('#E4405F','#FFD166','#2F9C95','#8A62C8')): x=560+i*105; a.rect(x-36,1040,72,100,c); a.rr(x-48,1022,96,26,10,'#FFF1DC'); a.rr(x-48,1132,96,26,10,'#FFF1DC')
    a.poly([(120,1130),(480,1090),(486,1140),(126,1180)],'#FFD23F'); [a.poly([(150+i*48,1130-i*5.3),(168+i*48,1128-i*5.3),(170+i*48,1152-i*5.3),(152+i*48,1154-i*5.3)],'#33363F') for i in range(7)]; a.el(870,870,66,58,'#E4473A'); [a.el(870+u,830+v,13,13,'#FFE08A') for u,v in((-30,10),(0,-14),(30,8))]
hom('sewing',3,'Sewing corner|Γωνιά ραπτικής|Nähecke|Coin couture|Rincón de costura|Angolo del cucito|Cantinho da costura|Naaihoek',sewing)
def piano(a):
    room(a,'arch','#D9E4F0','#F1F6FB','#C98A55','#FFFFFF',980); a.rect(130,430,740,570,'#5A3A2A'); a.rect(110,400,780,50,'#7A4A2E'); a.rect(170,490,660,150,'#6B4632'); a.poly([(390,470),(500,455),(500,610),(390,620)],'#FFFFFF'); a.poly([(500,455),(610,470),(610,620),(500,610)],'#F1EDE0'); a.rect(90,700,820,120,'#7A4A2E'); [a.rect(130+i*62,705,58,92,'#FFFFFF') for i in range(12)]; [a.rect(174+i*62,705,32,54,'#2B2F3A') for i in(0,1,3,4,5,7,8,10)]
    [a.rect(x,820,50,180,'#5A3A2A') for x in(110,840)]; a.rr(330,1000,340,70,24,'#C8476B'); [a.rect(x,1066,34,110,'#7A4A2E') for x in(360,606)]; vessel(a,'urn',240,250,.42,'#7EC3EA','#2F6DA8','#FFFFFF'); [bloom(a,'daisy',x,y,60,WD) for x,y in((190,200),(290,200),(240,140))]; a.curve([(620,400),(620,320),(700,280),(800,300),(830,400)],'#8C97A8'); a.el(640,300,60,54,'#8C97A8'); [a.poly([(592+u,268),(604+u,205),(640+u,250)],'#5F6E88') for u in(0,44)]; stem(a,arc(815,390,880,520,-30),26,'#8C97A8'); [a.el(x,300,12,14,'#33241F') for x in(620,662)]
hom('piano',2,'Cat on the piano|Γάτα στο πιάνο|Katze auf dem Klavier|Chat sur le piano|Gato en el piano|Gatto sul pianoforte|Gato no piano|Kat op de piano',piano)
# ---- travel
def tent(a):
    sky(a,'night',760); moon(a,780,180,85); stars(a,27,10,460,av=[(780,180,140)]); a.poly([(-20,780),(230,480),(470,740),(720,520),(1020,780)],'#4A5FA0'); a.wave(760,18,800,.3,'#2F5A6E'); [pine(a,x,y,k,'#2F7D6A','#1F5C50') for x,y,k in((110,900,1.6),(900,900,1.7))]; a.wave(900,16,640,.6,'#3E7A5C'); a.poly([(230,1060),(440,650),(650,1060)],'#F6872B'); a.poly([(440,650),(520,620),(760,1010),(650,1060)],'#D9612A'); a.poly([(360,1060),(440,760),(530,1060)],'#FFD98A'); a.wave(1080,12,560,.2,'#4F8A5C')
    [a.curve([(790-60*k,1150),(790-70*k,1150-60*k),(790,1150-170*k),(790+70*k,1150-60*k),(790+60*k,1150)],c) for k,c in((1,'#E4473A'),(.6,'#FFD166'))]; stem(a,[(700,1160),(880,1130)],30,'#7A4A2E'); stem(a,[(700,1130),(880,1165)],30,'#8A5A3C')
tra('camping',1,'Tent under the stars|Σκηνή κάτω από τ’ αστέρια|Zelt unter Sternen|Tente sous les étoiles|Tienda bajo las estrellas|Tenda sotto le stelle|Tenda sob as estrelas|Tent onder de sterren',tent,9.5)
def cruise(a):
    sky(a,'day',620); sun(a,170,180,75); a.cloud(760,170,1); waves(a,640,('#7CC4DE','#4FA9C4'),110,13,320); [a.rr(x,220,90,130,14,'#E4473A') or a.rect(x,250,90,26,'#FFFFFF') for x in(390,540)]; a.rr(300,340,440,90,16,'#FFFFFF'); a.rr(230,420,580,100,16,'#EAF1F8'); a.rr(170,510,680,100,16,'#FFFFFF')
    [a.el(x,565,24,24,'#5B9BD5') for x in range(230,820,95)]; [a.rr(x,445,62,50,10,'#8CCDF0') for x in range(270,760,92)]; [a.rr(x,360,62,48,10,'#8CCDF0') for x in range(340,680,92)]; a.poly([(60,600),(950,600),(840,850),(190,850)],'#2F5FA8'); a.poly([(60,600),(950,600),(932,640),(78,640)],'#F6C95C'); [a.el(x,730,30,30,'#BFE3F2') for x in range(230,830,110)]; waves(a,820,('#3E94BC','#2F7FA8','#256A92','#1F5A7F'),110,16,300); fish(a,300,1130,.6,1,'#F2788C','#FFFFFF','#C8476B',1); gulls(a,((330,120,.9),(900,330,.8)))
tra('cruise',1,'Cruise ship|Κρουαζιερόπλοιο|Kreuzfahrtschiff|Paquebot|Crucero|Nave da crociera|Navio de cruzeiro|Cruiseschip',cruise,9.5)
def scooter(a):
    a.rect(0,0,W,H,'#FBE0B8'); a.rr(80,120,240,420,120,'#FFFFFF'); a.rr(104,144,192,376,96,'#2F9C95'); [a.rect(120,230+i*60,160,30,'#BFE8E0') for i in range(5)]; a.rr(660,120,260,420,20,'#FFFFFF'); a.rect(684,144,212,372,'#8CCDF0'); a.rect(780,144,20,372,'#FFFFFF'); a.rect(640,530,300,60,'#C8693A'); [bloom(a,'five',x,520,54,c) for x,c in((690,PI),(790,YE),(890,PI))]; a.rect(0,960,W,300,'#D9C7B0'); [a.rect((i*200+(j%2)*100)-60,975+j*92,180,76,'#C9B49A') for j in range(3) for i in range(6)]
    C,D='#E4574F','#B93A32'; 
    for x in(260,760): a.el(x,960,110,110,'#2B2F3A'); a.el(x,960,62,62,'#E3E8EE'); a.el(x,960,24,24,'#7A8AA0')
    a.curve([(130,860),(170,720),(300,670),(430,690),(500,800),(500,880),(640,880),(680,700),(660,480),(720,470),(790,760),(860,850),(850,890),(760,850),(690,930),(520,960),(400,950),(360,870),(260,830),(180,880)],C); a.curve([(170,790),(260,720),(380,740),(400,820),(300,810),(210,850)],D); a.rr(230,600,280,72,34,'#7A4A2E'); a.poly([(650,520),(712,510),(760,740),(700,760)],'#FFF1DC'); stem(a,[(640,440),(760,430)],30,'#2B2F3A'); a.el(700,470,50,46,C); a.el(738,470,34,36,'#FFE9A8'); stem(a,[(660,430),(610,340)],17,'#7A8AA0'); a.el(600,330,38,32,'#BFE3F2'); a.rr(120,520,190,90,16,'#A9683C'); a.rect(200,520,24,90,'#F6C95C')
tra('scooter',2,'Scooter in the old town|Σκούτερ στην παλιά πόλη|Roller in der Altstadt|Scooter dans la vieille ville|Scooter en el casco antiguo|Scooter nel centro storico|Scooter na cidade velha|Scooter in de oude stad',scooter)
def mapc(a):
    a.rect(0,0,W,H,'#8A5A3C'); a.poly([(60,110),(350,70),(650,120),(940,80),(950,1130),(650,1180),(350,1130),(50,1170)],'#F3DDB0'); a.poly([(350,70),(650,120),(650,1180),(350,1130)],'#E8CC96'); a.curve([(110,250),(260,190),(420,240),(470,360),(380,480),(220,500),(120,420)],'#8CCB74'); a.curve([(600,250),(760,190),(890,280),(870,430),(720,470),(620,390)],'#F6C95C'); a.curve([(130,760),(270,700),(360,790),(320,960),(180,1040),(110,930)],'#F2A0B5')
    P=smooth([(230,400),(420,560),(330,680),(560,640),(720,560),(760,360)])[:14*5]; [a.el(*P[i],15,15,'#C8433A') for i in range(4,66,7)]; [a.poly([(760+u,330-abs(0)),(790+u,300),(812+u,322),(782+u,352)],'#C8433A') for u in()]; stem(a,[(730,310),(800,380)],26,'#C8433A'); stem(a,[(800,310),(730,380)],26,'#C8433A'); [a.poly([(x,440),(x+60,340),(x+120,440)],'#A98768') for x in(300,)]
    rosette(a,690,850,[('d',215,'#7A4A2E'),('d',190,'#FFF6E6'),('t',16,150,182,('#C8433A','#2F6DA8')),('d',140,'#BFE3F2')]); star(a,690,850,175,'#F6A623',4,.24); star(a,690,850,120,'#2F6DA8',4,.4,pi/4); a.el(690,850,30,30,'#FFF6E6'); boat(a,500,1050,.42,'#C8433A'); fish(a,560,290,.42,1,'#5E8FD6','#5E8FD6','#2F5FA8',0) if 0 else None; [a.curve([(x-44,y),(x-20,y-24),(x,y),(x+22,y-24),(x+46,y),(x+22,y+6),(x,y+24),(x-20,y+6)],'#5E8FD6') for x,y in((520,200),(550,460),(200,620),(440,900))]
tra('treasuremap',2,'Old map and compass|Παλιός χάρτης και πυξίδα|Alte Karte und Kompass|Vieille carte et boussole|Mapa antiguo y brújula|Vecchia mappa e bussola|Mapa antigo e bússola|Oude kaart en kompas',mapc)
# ---- seasons
def snowman(a):
    ground(a,'snow'); a.el(500,1000,240,200,'#FFFFFF'); a.el(500,720,180,165,'#F6FAFF'); a.el(500,480,135,130,'#FFFFFF'); a.rect(385,345,230,44,'#2B3B5C'); a.rect(420,190,160,160,'#2B3B5C'); a.rect(420,300,160,40,'#E4473A'); [a.el(500+s*48,460,18,20,'#2B2F3A') for s in(1,-1)]; a.poly([(490,480),(610,510),(494,524)],'#F6872B'); a.curve([(350,585),(500,620),(650,585),(660,640),(500,680),(340,640)],'#E4473A'); a.poly([(560,630),(630,620),(650,790),(585,800)],'#C8302A'); [a.el(500,y,24,24,'#2B2F3A') for y in(740,900,1000)]; stem(a,smooth([(340,720),(240,640),(160,640)])[:29],24,'#7A4A2E'); stem(a,smooth([(660,720),(760,640),(850,600)])[:29],24,'#7A4A2E'); perch(a,'#8A7A60','#6B5C46','#F6EDE0','#E4672A',beak='#4A4A52',k=.42,x=830,y=480); a.el(900,402,15,16,'#1D2338'); a.poly([(930,392),(985,412),(930,430)],'#F6A623')
sez('snowman',1,'Snowman and his friend|Ο χιονάνθρωπος και ο φίλος του|Schneemann mit Freund|Bonhomme de neige et son ami|Muñeco de nieve y su amigo|Pupazzo di neve e amico|Boneco de neve e amigo|Sneeuwpop en zijn vriendje',snowman,8)
def beachday(a):
    a.rect(0,0,W,H,'#F6DFA8'); waves(a,0,('#2F7FA8','#3E94BC','#4FA9C4','#7CC4DE'),75,14,330); a.wave(300,20,520,.3,'#FFFFFF'); a.wave(340,20,520,.35,'#F6DFA8'); a.wave(820,18,700,.2,'#EFD08F')
    for x,y,R,c in((300,560,215,('#E4473A','#FFFFFF')),(770,840,190,('#2F9C95','#FFD166'))): [a.poly([(x,y)]+[(x+R*cos(rad_(t*36+j*6)),y+R*sin(rad_(t*36+j*6))) for j in range(7)],c[t%2]) for t in range(10)]; a.el(x,y,24,24,'#FFFFFF')
    for x,y,c in((560,430,('#8A62C8','#FFFFFF')),(140,830,('#F6872B','#FFE08A'))): [a.poly([(x+i*36,y+i*5),(x+36+i*36,y+5+i*5),(x-14+i*36,y+315+i*5),(x-50+i*36,y+310+i*5)],c[i%2]) for i in range(5)]
    a.el(840,500,72,72,'#FFFFFF'); [a.poly([(840,500)]+[(840+72*cos(rad_(t*60+j*7)),500+72*sin(rad_(t*60+j*7))) for j in range(6)],c) for t,c in((0,'#E4473A'),(2,'#5B9BD5'),(4,'#FFD166'))]; a.el(840,500,20,20,'#FFFFFF'); star(a,470,870,50,'#E4672A',inn=.5); star(a,900,1130,46,'#F2788C',inn=.5); [a.rr(x,1060,56,130,28,'#2F6DA8') or a.rr(x+14,1080,28,40,12,'#9CC7F5') for x in(470,550)]; a.poly([(100,1190),(230,1190),(250,1050),(80,1050)],'#E4473A') if 0 else None
sez('beachday',2,'Summer at the beach|Καλοκαίρι στην παραλία|Sommer am Strand|Été à la plage|Verano en la playa|Estate in spiaggia|Verão na praia|Zomer op het strand',beachday)
def advent(a):
    room(a,'stripes','#2F5A4A','#28503F','#8A4F28','#F6C95C',1000); a.el(500,640,400,400,'#1F4736')
    for r,n,q in((372,22,0),(315,20,8),(262,16,3)): [a.leaf(500+r*cos(rad_(i*360/n+q)),640+r*sin(rad_(i*360/n+q)),128,30,i*360/n+q+(62 if i%2 else 100),('#6DB35F','#4F9E58')[i%2],('#3E8E50','#2C6E49')[i%2]) for i in range(n)]
    a.el(500,640,205,205,'#FBE9C8'); 
    for i in range(8): t=i*45+22; x,y=500+318*cos(rad_(t)),640+318*sin(rad_(t)); [a.el(x+u,y+v,26,26,'#E4473A') for u,v in((-24,0),(24,0),(0,-34))]
    for t,c in((-90,'#F6C95C'),(0,'#F2A0B5'),(180,'#F2A0B5')): bloom(a,'five',500+318*cos(rad_(t)),640+318*sin(rad_(t)),72,(c,'#FFFFFF','#C8433A'))
    [a.curve(mir(s,((10,960),(120,890),(180,950),(150,1040),(20,990))),'#D8332B') or a.poly([(500+s*20,980),(500+s*90,1010),(500+s*130,1170),(500+s*70,1140),(500+s*30,1180)],'#B4261F') for s in(1,-1)]; a.el(500,972,44,42,'#F6C95C'); a.el(500,560,52,52,'#D9774F') if 0 else None; star(a,500,535,56,'#F6C95C',5,.5); a.rect(400,690,50,90,'#FFFFFF'); a.rect(475,660,50,120,'#E4473A'); a.rect(550,690,50,90,'#FFFFFF'); [a.curve([(x-15,y),(x,y-46),(x+15,y),(x,y+8)],'#F6872B') for x,y in((425,686),(575,686),(500,658))]
sez('wreath_xmas',3,'Christmas wreath|Χριστουγεννιάτικο στεφάνι|Weihnachtskranz|Couronne de Noël|Corona de Navidad|Ghirlanda di Natale|Coroa de Natal|Kerstkrans',advent)
def rainy(a):
    a.rect(0,0,W,H,'#8FA9BC'); [house(a,x,820,w,h,c,r,cols=2,rows=2,style=s,win='#FFE9A8') for x,w,h,c,r,s in((-30,280,430,'#B4807A','#5F3F4A','steep'),(270,240,360,'#A9B48C','#4A5A3E','hip'),(530,240,420,'#C9A078','#7A4A2E','gable'),(790,260,380,'#8E8CB8','#3E3C68','steep'))]; a.rect(0,810,W,460,'#6F8496'); a.rect(0,810,W,40,'#C9D3DB')
    R=random.Random(5); 
    for i in range(26): x,y=R.uniform(20,960),R.uniform(20,780); a.curve([(x,y-26),(x+13,y+6),(x,y+20),(x-13,y+6)],'#D3E8F4')
    for x,y,w in((180,1130,130),(800,1160,120),(700,930,90)): a.el(x,y,w,w*.26,'#A9C4D6'); a.el(x,y,w*.6,w*.14,'#D3E8F4')
    umbrella(a,500,660,1.25,('#E4473A','#FFD166','#2F9C95')); a.curve([(400,760),(600,760),(660,1010),(340,1010)],'#FFD23F'); a.el(500,720,72,74,'#F2C6A0'); a.curve([(420,730),(430,640),(500,620),(570,640),(580,730),(540,680),(460,680)],'#7A4A2E'); [a.el(500+s*28,725,12,14,'#33241F') for s in(1,-1)]; [a.rr(500+s*52-32,1005,64,120,18,'#E4473A') for s in(1,-1)]; [a.el(500,y,16,16,'#E4473A') for y in(840,900,960)]
sez('rainyday',3,'Rainy day in town|Βροχερή μέρα στην πόλη|Regentag in der Stadt|Jour de pluie en ville|Día lluvioso en la ciudad|Giorno di pioggia in città|Dia de chuva na cidade|Regenachtige dag in de stad',rainy)
