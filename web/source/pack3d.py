"""Pictures 241 to 340, fourth part: patterns, home, travel, seasons."""
PACK[0]=3
_m='mandala'
pat('mandala_lotus',1,'Lotus mandala|Μάνταλα λωτός|Lotus-Mandala|Mandala lotus|Mandala de loto|Mandala loto|Mandala de lótus|Lotusmandala',mand('#E6F3EE',[('p',10,475,120,('#F2A0C0','#F7C3D8')),('p',10,370,92,('#FBD0E0','#FFE9F1'),18),('d',215,'#2F9C95'),('p',8,205,64,('#FFE9A8','#FFF6DC')),('d',80,'#F6A623')],[('d',150,'#8CCB74'),('d',80,'#C4E8A8')]))
pat('mandala_candy',1,'Candy mandala|Μάνταλα καραμέλα|Bonbon-Mandala|Mandala bonbon|Mandala caramelo|Mandala caramella|Mandala doce|Snoepmandala',mand('#FFE3EA',[('d',480,'#FFFFFF'),('w',12,330,465,('#E4405F','#FFD3DE')),('d',325,'#5FC9C4'),('o',8,245,58,('#FFFFFF','#FFD166')),('d',165,'#E4405F'),('p',6,155,62,('#FFFFFF',)),('d',55,'#FFD166')],[('d',170,'#FFD166'),('d',95,'#FFFFFF')]))
pat('mandala_hearts',2,'Heart mandala|Μάνταλα με καρδιές|Herz-Mandala|Mandala de cœurs|Mandala de corazones|Mandala di cuori|Mandala de corações|Hartenmandala',lambda a:(a.rect(0,0,W,H,'#FBD9DF'),rosette(a,500,625,[('a',18,425,66,('#FFFFFF','#F2A0B5')),('d',415,'#C8476B')]),[heart(a,500+320*cos(rad_(t)),625+320*sin(rad_(t)),1.35,('#FFE3EA','#FFD166')[(t//36)%2]) for t in range(0,360,36)],rosette(a,500,625,[('d',225,'#FFF1DC'),('p',10,215,50,('#E4405F','#F2788C')),('d',112,'#FFFFFF')]),heart(a,500,630,1.7,'#E4405F'),[heart(a,x,y,1.5,'#E4405F') for x,y in((90,90),(910,90),(90,1165),(910,1165))]))
pat('mandala_ocean',3,'Shell mandala|Μάνταλα με κοχύλια|Muschel-Mandala|Mandala coquillages|Mandala de conchas|Mandala di conchiglie|Mandala de conchas|Schelpenmandala',mand('#1F5F8A',[('d',488,'#BFE8F0'),('t',20,400,480,('#2F9C95','#4FA9C4')),('d',400,'#FFF1DC'),('p',20,392,54,('#F2A0B5','#FBD0DA')),('o',20,318,17,('#2F6DA8',)),('d',285,'#2F6DA8'),('p',14,276,52,('#7EC3EA','#BFE8F0')),('d',178,'#FFF1DC'),('s',10,172,.62,'#E4672A'),('d',92,'#F6C95C'),('p',8,86,24,('#E4405F','#F2788C')),('d',26,'#FFFFFF')],[('p',16,215,40,('#FBD0DA','#F2A0B5')),('d',130,'#FFF1DC'),('p',12,122,28,('#2F9C95','#8FD0C8')),('d',36,'#F6A623')]))
pat('mandala_mosaic',3,'Mosaic mandala|Μάνταλα μωσαϊκό|Mosaik-Mandala|Mandala mosaïque|Mandala mosaico|Mandala mosaico|Mandala mosaico|Mozaïekmandala',mand('#F3E3C6',[('d',488,'#8A5232'),('w',36,430,478,('#2F6DA8','#F6C95C','#E4E0D0')),('w',30,372,424,('#C8693A','#F3E3C6','#2F9C95')),('d',366,'#FFF6E6'),('t',18,290,360,('#2F6DA8','#7EC3EA')),('d',288,'#8A5232'),('w',20,225,280,('#F6C95C','#C8433A')),('d',220,'#FFF6E6'),('s',10,214,.6,'#2F9C95'),('d',118,'#8A5232'),('w',10,58,110,('#F6C95C','#FFF6E6')),('d',52,'#C8433A')],[('d',215,'#8A5232'),('w',28,155,206,('#2F9C95','#F6C95C')),('d',150,'#FFF6E6'),('s',12,142,.6,'#C8433A'),('d',56,'#F6C95C')]))
def diam(a):
    a.rect(0,0,W,H,'#33465E'); cs=('#E4672A','#F6C95C','#FFF1D6','#2F9C95')
    def f(x,y,s,i,j):
        c=((0,1,2,3),(3,2,1,0),(1,0,3,2))[(i+j)%3]; h=s/2; [a.poly([(x,y-h*k),(x+h*k,y),(x,y+h*k),(x-h*k,y)],cs[c[q]]) for q,k in enumerate((.96,.7,.44))]; a.el(x,y,h*.17,h*.17,cs[c[3]])
    tile(a,f,4,5); [a.poly([(x,y-54),(x+54,y),(x,y+54),(x-54,y)],'#C8476B') for x in range(0,1001,250) for y in range(0,1251,250)]
pat('diamonds',1,'Diamonds|Ρόμβοι|Rauten|Losanges|Rombos|Rombi|Losangos|Ruiten',diam)
def kilim(a):
    a.rect(0,0,W,H,'#A9343A'); 
    def row(y,h,bg,f): a.rect(30,y,940,h,bg); f(y+h/2,h)
    Z=lambda c,d:(lambda y,h:[a.poly([(30+i*117.5,y+h/2),(30+i*117.5+58.7,y-h/2),(30+i*117.5+117.5,y+h/2)],(c,d)[i%2]) for i in range(8)]); D=lambda c,d,e:(lambda y,h:[a.poly([(30+(i+.5)*188+u*92*k,y+v*h*.46*k) for u,v in((0,-1),(1,0),(0,1),(-1,0))],q) for i in range(5) for k,q in((1,(c,d)[i%2]),(.55,e))])
    row(30,60,'#2B3B5C',Z('#F6C95C','#E4672A')); row(100,170,'#F3E3C6',D('#A9343A','#2F6D7A','#F6C95C')); row(280,80,'#2F6D7A',Z('#F3E3C6','#F6C95C')); row(370,510,'#F3E3C6',lambda y,h:0); row(890,80,'#2F6D7A',Z('#F6C95C','#F3E3C6')); row(980,170,'#F3E3C6',D('#2F6D7A','#A9343A','#F6C95C')); row(1160,60,'#2B3B5C',Z('#E4672A','#F6C95C'))
    for x,q in((270,1),(730,1)):
        for k,c in((1,'#2B3B5C'),(.8,'#E4672A'),(.6,'#F6C95C'),(.38,'#A9343A'),(.17,'#F3E3C6')): a.poly([(x+u*215*k,625+v*235*k) for u,v in((0,-1),(.35,-.65),(.35,-.35),(1,0),(.35,.35),(.35,.65),(0,1),(-.35,.65),(-.35,.35),(-1,0),(-.35,-.35),(-.35,-.65))],c)
    [a.poly([(500+u*46,y+v*60) for u,v in((0,-1),(1,0),(0,1),(-1,0))],c) for y,c in((445,'#2F6D7A'),(805,'#2F6D7A'))]
pat('kilim',2,'Woven rug|Κιλίμι|Webteppich|Tapis tissé|Alfombra tejida|Tappeto tessuto|Tapete tecido|Geweven kleed',kilim)
def leafp(a):
    a.rect(0,0,W,H,'#FFF6E6'); G=(('#6DB35F','#3E8E50'),('#2F9C95','#1F6F74'),('#F6A623','#C9722B'),('#8CB36B','#5B8A4B'))
    for i in range(5):
        x=110+i*195
        for j in range(6): y=110+j*220-(i%2)*100; c=G[(i+j*2)%4]; stem(a,[(x,y+110),(x,y-60)],17,'#8A5A3C'); [a.leaf(x,y+v,108,30,t,*c) for v,t in((80,-145),(80,-35),(10,-145),(10,-35),(-50,-90))]
pat('leafpattern',2,'Little branches|Κλαδάκια|Kleine Zweige|Petites branches|Ramitas|Rametti|Raminhos|Kleine takjes',leafp)
def arcs(a):
    a.rect(0,0,W,H,'#FFF1DC'); C=(('#E4574F','#F6A03F','#FFD95A','#FFF6E6'),('#2F6DA8','#5FC9C4','#BFE8E0','#FFF6E6'),('#8A62C8','#F2A0B5','#FFE3EA','#FFF6E6'),('#3E8E50','#8CCB74','#E3F0C0','#FFF6E6')); s=250
    for j in range(5):
        for i in range(4):
            x,y=i*s,j*s; r=(i*3+j*5+i*j)%4; cx,cy,t0=((x,y,0),(x+s,y,90),(x+s,y+s,180),(x,y+s,270))[r]; c=C[(i+j)%4]; a.rect(x,y,s,s,('#33465E','#FFF1DC')[(i+j)%2])
            for k,q in zip((.97,.72,.47,.22),c): a.poly([(cx,cy)]+[(cx+s*k*cos(rad_(t0+t)),cy+s*k*sin(rad_(t0+t))) for t in range(0,91,6)],q)
pat('arches',1,'Rainbow arches|Χρωματιστά τόξα|Bunte Bögen|Arcs colorés|Arcos de colores|Archi colorati|Arcos coloridos|Kleurige bogen',arcs)
def stgl(a):
    a.rect(0,0,W,H,'#2B2F3A'); R=random.Random(11); nx,ny=6,7; P=[[(i*1000/nx+(R.uniform(-52,52) if 0<i<nx else 0),j*1250/ny+(R.uniform(-52,52) if 0<j<ny else 0)) for i in range(nx+1)] for j in range(ny+1)]; cs=('#E4405F','#F6872B','#FFD23F','#6DB35F','#2F9C95','#5B9BD5','#8A62C8','#F2A0B5')
    for j in range(ny):
        for i in range(nx):
            q=[P[j][i],P[j][i+1],P[j+1][i+1],P[j+1][i]]; k=(i*3+j*2)%8
            if (i+j)%2: a.poly([q[0],q[1],q[2]],cs[k]); a.poly([q[0],q[2],q[3]],cs[(k+3)%8])
            else: a.poly([q[0],q[1],q[3]],cs[k]); a.poly([q[1],q[2],q[3]],cs[(k+2)%8])
    rosette(a,500,625,[('d',215,'#FFF6DC'),('p',8,205,70,('#E4405F','#F6872B')),('d',70,'#FFD23F')])
pat('glassshards',2,'Colored glass|Χρωματιστό γυαλί|Buntes Glas|Verre coloré|Vidrio de colores|Vetro colorato|Vidro colorido|Gekleurd glas',stgl)
def damask(a):
    a.rect(0,0,W,H,'#3E2F5A'); 
    def m(x,y,k,c,d,e):
        for s in(1,-1): a.curve([(x+s*8*k,y+130*k),(x+s*70*k,y+100*k),(x+s*150*k,y+20*k),(x+s*120*k,y-70*k),(x+s*70*k,y-50*k),(x+s*86*k,y+10*k),(x+s*40*k,y+60*k)],c); a.leaf(x+s*20*k,y+120*k,110*k,24*k,90-s*50,d,c)
        bloom(a,'tulip',x,y-10*k,92*k,(d,e,c)); a.el(x,y+110*k,20*k,28*k,e); a.el(x,y-140*k,19*k,24*k,e)
    for j in range(4):
        for i in range(3 if j%2==0 else 2): m(180+i*320+(j%2)*160,180+j*300,.98,('#C39BE0','#F2A0B5')[j%2],('#9B7FD4','#C8476B')[j%2],'#FFE3EA')
pat('damask',3,'Old wallpaper|Παλιά ταπετσαρία|Alte Tapete|Papier peint ancien|Papel pintado antiguo|Vecchia carta da parati|Papel de parede antigo|Oud behang',damask)
def cats(a):
    a.rect(0,0,W,H,'#2F6D7A'); cs=(('#F39A45','#FFF1DC'),('#8C97A8','#EDF1F6'),('#FFF6E6','#F2A0B5'),('#33363F','#FFFFFF'),('#C98A4B','#FFE9C8')); bg=('#F6C95C','#F2A0B5','#8FD0C8','#C3B2EE')
    def f(x,y,s,i,j):
        c,d=cs[(i+j*2)%5]; h=s/2; a.rr(x-h+8,y-h+8,s-16,s-16,30,bg[(i+j)%4]); [a.poly([(x+u*h*.72,y-h*.72),(x+u*h*.68,y-h*.05),(x+u*h*.12,y-h*.42)],c) for u in(1,-1)]; a.el(x,y+h*.08,h*.72,h*.6,c); [a.el(x+u*h*.3,y,17,20,'#8CCB74' if c=='#33363F' else '#33241F') for u in(1,-1)]; a.el(x,y+h*.33,h*.3,h*.2,d); a.poly([(x-15,y+h*.2),(x+15,y+h*.2),(x,y+h*.36)],'#E4574F')
    tile(a,f,4,5)
pat('catpattern',2,'Lots of cats|Πολλές γάτες|Viele Katzen|Plein de chats|Muchos gatos|Tanti gatti|Muitos gatos|Heel veel katten',cats)
# ---- home
def clock(a):
    room(a,'stripes','#DDE9DC','#C9DBC8','#A9683C','#FFFFFF',1040); a.poly([(170,420),(500,120),(830,420),(780,440),(500,190),(220,440)],'#7A4A2E'); a.poly([(230,430),(500,190),(770,430),(770,850),(230,850)],'#A9683C'); a.rect(200,840,600,50,'#7A4A2E'); a.el(500,590,190,190,'#7A4A2E'); a.el(500,590,160,160,'#FFF6E6'); [a.el(500+126*cos(rad_(t)),590+126*sin(rad_(t)),(20 if t%90==0 else 15),(20 if t%90==0 else 15),'#C8433A') for t in range(0,360,30)]; stem(a,[(500,590),(500,490)],23,'#33241F'); stem(a,[(500,590),(575,632)],23,'#33241F'); a.el(500,590,22,22,'#F6C95C')
    door(a,435,365,130,125,'#5A3018'); a.el(500,300,40,38,'#5B9BD5'); a.poly([(530,290),(575,305),(530,318)],'#F6A623'); a.el(508,292,10,10,'#1D2338') ; [a.leaf(x,y,150,40,t,'#6DB35F','#3E8E50') for x,y,t in((240,400,150),(240,400,190),(760,400,30),(760,400,-10))]; [a.rect(x-10,890,20,h,'#F6C95C') or a.el(x,890+h+50,30,58,'#C98A4B') for x,h in((360,130),(640,60))]; a.rect(489,890,22,150,'#F6C95C'); a.el(500,1060,44,44,'#F6C95C')
hom('cuckooclock',1,'Cuckoo clock|Ρολόι κούκος|Kuckucksuhr|Coucou|Reloj de cuco|Orologio a cucù|Relógio de cuco|Koekoeksklok',clock,9.5)
def bed(a):
    room(a,'dots','#DCE6F5','#EDF3FB','#C98A55','#FFFFFF',980); a.rr(620,80,280,340,20,'#FFFFFF'); a.rect(645,105,230,290,'#2B3B78'); moon(a,770,200,52); star(a,690,320,30,'#FFE08A'); star(a,820,330,30,'#FFE08A'); a.rr(70,430,860,330,60,'#7A4A2E'); [a.rr(x,540,300,170,60,c) for x,c in((150,'#FFFFFF'),(550,'#FFFFFF'))]; a.poly([(80,690),(920,690),(960,1080),(40,1080)],'#F2A0B5'); 
    for j in range(3):
        for i in range(6):
            q=lambda u,v:(80-40*v+u*(840+80*v),760+320*v); u0,u1,v0,v1=i/6,(i+1)/6,j/3,(j+1)/3; a.poly([q(u0,v0),q(u1,v0),q(u1,v1),q(u0,v1)],('#8FD0C8','#FFE08A','#F2788C','#C3B2EE')[(i+j*2)%4]); 
    a.poly([(80,690),(920,690),(930,765),(70,765)],'#FFFFFF'); a.rect(40,1080,920,60,'#7A4A2E'); a.curve([(400,690),(410,610),(480,580),(590,590),(640,650),(630,700),(520,720)],'#8C97A8'); a.el(420,640,60,52,'#8C97A8'); [a.poly([(376+u,620),(384+u,560),(420+u,598)],'#8C97A8') for u in(0,44)]; a.rr(90,200,220,150,20,'#F6C95C'); a.curve([(130,310),(160,250),(200,300),(230,230),(280,310)],'#6DB35F')
hom('bedroom',2,'Cat on the bed|Γάτα στο κρεβάτι|Katze auf dem Bett|Chat sur le lit|Gato en la cama|Gatto sul letto|Gato na cama|Kat op bed',bed)
def balcony(a):
    sky(a,'gold',700); sun(a,500,330,110,'#F6872B'); a.wave(650,26,760,.2,'#8E9CCB'); a.wave(740,20,640,.6,'#7CC4DE'); a.rect(0,960,W,310,'#D9B98A'); [a.rect(0,960+j*78,W,16,'#C09A68') for j in range(1,4)]; a.rect(0,720,W,34,'#5A3A2A'); [a.rect(20+i*74,754,20,210,'#5A3A2A') for i in range(14)]; a.rect(0,940,W,30,'#5A3A2A'); a.el(500,900,180,44,'#FFFFFF'); a.rect(486,930,28,230,'#7A8AA0'); a.el(500,1170,110,28,'#7A8AA0'); a.rr(430,810,74,72,14,'#C8433A'); a.el(570,866,56,18,'#F6C95C')
    for s in(1,-1): a.rr(500+s*300-90,790,180,190,30,('#2F9C95','#E4574F')[s>0]); a.rr(500+s*280-110,960,220,50,20,('#2F9C95','#E4574F')[s>0]); [a.rect(500+s*280+u,1010,26,170,'#7A4A2E') for u in(-90,64)]
    for x,c in((130,PI),(870,YE)): vessel(a,'basket',x,150,.6,'#C98A4B','#8A5232','#E8C27A'); [a.rect(x+u-9,-10,18,150,'#7A4A2E') for u in(-60,60)]; [bloom(a,'five',x+u,130+v,62,c) for u,v in((-60,0),(60,0),(0,-30))]
hom('terrace',2,'Coffee on the balcony|Καφές στο μπαλκόνι|Kaffee auf dem Balkon|Café au balcon|Café en el balcón|Caffè sul balcone|Café na varanda|Koffie op het balkon',balcony)
def shelfpl(a):
    a.rect(0,0,W,H,'#EAF1E4'); [a.rect(60,y,880,34,'#C98A4B') for y in(420,810,1190)]; [a.rect(x,0,24,1190,'#A9683C') for x in(90,886)]
    def pot(x,y,k,c,d): vessel(a,'pot',x,y-340*k,k,c,d,'#FFFFFF')
    P=((220,420,'#F6C95C','#C9722B',0),(500,420,'#2F9C95','#1F6F74',1),(780,420,'#F2788C','#C8476B',2),(220,810,'#5B9BD5','#2F6DA8',3),(500,810,'#E4672A','#A94C2E',4),(780,810,'#8A62C8','#5F3FA0',0),(220,1190,'#E4574F','#A9343A',2),(500,1190,'#F6C95C','#C9722B',3),(780,1190,'#2F9C95','#1F6F74',1))
    for x,y,c,d,t in P:
        b=y-190
        if t==0: [a.leaf(x,b,170-abs(q+90)*.7,30,q,'#6DB35F','#3E8E50') for q in(-150,-120,-90,-60,-30)]
        elif t==1: a.rr(x-44,b-150,88,170,44,'#5FAE6B'); [a.rr(x-9+u,b-130,18,140,8,'#3E8E50') for u in(-20,20)]; bloom(a,'five',x,b-160,44,PI) if 0 else a.el(x,b-160,30,24,'#F2788C')
        elif t==2: [stem(a,arc(x,b+10,x+u,b-120+abs(u)*.5,u*.3),16,'#4F9E58') or a.el(x+u,b-130+abs(u)*.5,34,34,('#6DB35F','#8CCB74')[abs(u)//45%2]) for u in(-90,-45,0,45,90)]
        elif t==3: ring(a,x,b-40,9,105,28,('#8FD0C0','#5FA89A'),0,.8); ring(a,x,b-40,7,66,22,('#C4EAE4','#8FD0C0'),20,.8)
        else: stem(a,[(x,b),(x,b-90)],17,'#4F9E58'); bloom(a,'daisy',x,b-110,82,('#FFFFFF','#EAF0F8','#F6B72F'))
        pot(x,y,.55,c,d)
hom('plantshelf',3,'Shelf of plants|Ράφι με φυτά|Pflanzenregal|Étagère de plantes|Estante de plantas|Scaffale di piante|Estante de plantas|Plantenrek',shelfpl)
# ---- travel
def rocket(a):
    a.rect(0,0,W,H,'#1E2A5A'); stars(a,101,14,1150,k=30,av=[(500,560,300),(180,260,150),(850,950,140)]); a.el(180,260,110,110,'#F6A66A'); a.el(180,262,190,34,'#FFE08A',-18); a.el(850,950,110,110,'#5FC9C4'); a.el(820,920,34,30,'#BFE8E0'); a.el(890,990,26,24,'#BFE8E0'); [a.curve([(500-w,900),(500+w,900),(500+w*.6,1010),(500,900+h),(500-w*.6,1010)],c) for w,h,c in((90,280,'#F6872B'),(52,190,'#FFD23F'))]; [a.curve([(500+s*130,700),(500+s*240,820),(500+s*230,930),(500+s*110,870)],'#E4473A') for s in(1,-1)]; a.curve([(500,180),(610,330),(660,560),(610,880),(390,880),(340,560),(390,330)],'#FFFFFF'); a.poly([(500+q,v) for q,v in((0,180),(60,240),(108,330),(-108,330),(-60,240))],'#E4473A'); a.el(500,480,92,92,'#7A8AA0'); a.el(500,480,66,66,'#8CCDF0'); a.rect(360,690,280,50,'#2F6DA8'); a.rr(410,860,180,50,14,'#7A8AA0')
tra('rocket',1,'Trip to the stars|Ταξίδι στ’ αστέρια|Reise zu den Sternen|Voyage vers les étoiles|Viaje a las estrellas|Viaggio tra le stelle|Viagem às estrelas|Reis naar de sterren',rocket,9.5)
def oldcar(a):
    sky(a,'day',620); a.cloud(200,140,1); a.cloud(800,220,.8); a.poly([(-20,700),(240,430),(480,660),(740,470),(1020,700)],'#8FB08A'); a.wave(650,20,760,.2,'#A9D77F'); a.rect(0,880,W,390,'#6F7685'); [a.rect(40+i*250,1130,150,28,'#FFFFFF') for i in range(4)]; C,D='#5FC9C4','#2F9C95'
    a.curve([(300,650),(370,500),(480,470),(640,480),(720,560),(760,660)],C); a.poly([(345,640),(395,530),(500,510),(500,640)],'#DFF2F9'); a.poly([(525,640),(525,510),(630,520),(700,640)],'#DFF2F9'); a.curve([(80,860),(90,720),(200,660),(400,640),(760,640),(890,690),(930,800),(910,880),(500,890),(120,890)],C); a.poly([(100,770),(915,760),(925,800),(94,810)],'#FFFFFF'); a.el(900,725,34,38,'#FFE08A'); a.rr(500,690,60,22,10,'#7A8AA0'); [a.el(x,885,110,110,'#2B2F3A') or a.el(x,885,66,66,'#FFFFFF') or a.el(x,885,34,34,'#E4473A') for x in(260,740)]; a.rr(20,840,110,36,16,'#C9D3DB'); a.rr(870,840,110,36,16,'#C9D3DB')
    [a.rr(x,y,w,h,14,c) for x,y,w,h,c in((410,400,140,74,'#A9683C'),(560,415,90,60,'#E4574F'))]; a.rect(466,400,24,74,'#F6C95C'); [bloom(a,'daisy',x,1200,56,('#FFFFFF','#EAF0F8','#F6B72F')) for x in()]
tra('oldcar',1,'Road trip in an old car|Εκδρομή με παλιό αυτοκίνητο|Ausflug im Oldtimer|Virée en voiture ancienne|Viaje en coche clásico|Gita in auto d’epoca|Viagem num carro antigo|Uitje in een oldtimer',oldcar,9.5)
def gondola(a):
    sky(a,'day',760); [a.poly(p,c) for p,c in(([(-20,900),(200,420),(400,700),(640,260),(1020,900)],'#8E9CCB'),([(640,260),(1020,900),(640,900),(700,560)],'#6F7FB8'),([(640,260),(730,412),(680,390),(640,440),(600,390),(552,421)],'#FFFFFF'),([(200,420),(262,507),(210,490),(160,517)],'#FFFFFF'))]; a.wave(880,26,720,.2,'#EAF2FA'); a.wave(1020,20,620,.6,'#FFFFFF'); stem(a,[(-20,330),(1020,90)],18,'#33363F')
    for x,y,k,c in((270,262,1.15,'#E4473A'),(740,154,.8,'#F6A623')): a.rect(x-10,y-12,20,130*k,'#33363F'); a.rr(x-120*k,y+110*k,240*k,210*k,50*k,c); a.rr(x-96*k,y+140*k,88*k,90*k,14,'#BFE3F2'); a.rr(x+8*k,y+140*k,88*k,90*k,14,'#BFE3F2'); a.rect(x-120*k,y+250*k,240*k,24,'#FFFFFF')
    [pine(a,x,y,k,'#3E8E50','#2C6E49') for x,y,k in((90,1080,1.5),(230,1160,1.2),(910,1080,1.6),(780,1160,1.1))]; house(a,410,1100,190,100,'#A9683C','#FFFFFF',cols=2,rows=0,door='#5A3018')
tra('cablecar',2,'Mountain cable car|Τελεφερίκ στο βουνό|Seilbahn in den Bergen|Téléphérique|Teleférico|Funivia|Teleférico|Kabelbaan',gondola)
def carav(a):
    ground(a,'meadow') ; a.rect(0,0,0,0,'#fff') if 0 else None; C='#C8433A'; a.curve([(180,480),(190,380),(330,300),(500,280),(670,300),(810,380),(820,480)],'#2F9C95'); a.poly([(200,480),(800,480),(770,840),(230,840)],C); a.rect(170,460,660,40,'#F6C95C'); [a.el(210+i*83,510,40,28,('#F6C95C','#FFF1DC')[i%2]) for i in range(8)]; a.rr(270,570,190,170,20,'#F6C95C'); a.rect(292,592,146,126,'#BFE3F2'); a.rect(355,592,20,126,'#F6C95C'); door(a,540,840,150,260,'#2F9C95'); a.el(660,720,13,13,'#F6C95C'); heart(a,615,680,.7,'#F6C95C'); a.rect(210,830,580,44,'#F6C95C')
    for x in(320,680): a.el(x,920,120,120,'#7A4A2E'); a.el(x,920,92,92,'#FFE9C8'); [stem(a,[(x-90*cos(rad_(t)),920-90*sin(rad_(t))),(x+90*cos(rad_(t)),920+90*sin(rad_(t)))],19,'#C8433A') for t in(0,60,120)]; a.el(x,920,30,30,'#F6C95C')
    a.rect(690,250,40,90,'#7A8AA0'); a.rect(676,236,68,26,'#7A8AA0'); [bloom(a,'five',x,560+0*x,38,PI) for x in()]; a.rect(260,740,210,36,'#7A4A2E'); [bloom(a,'five',x,732,42,c) for x,c in((295,PI),(365,YE),(435,PI))]; [bloom(a,k,x,y,R,c) for k,x,y,R,c in(('daisy',100,1080,80,WD),('five',210,1170,72,PU),('daisy',500,1160,76,WD),('five',800,1170,72,YE),('daisy',910,1080,80,WD))]
tra('wagon',3,'Painted wagon|Ζωγραφιστό κάρο|Bemalter Wohnwagen|Roulotte peinte|Carromato pintado|Carrozzone dipinto|Carroça pintada|Beschilderde woonwagen',carav)
# ---- seasons
def kites(a):
    ground(a,'meadow')
    for x,y,k,c,d,q in((280,280,1.2,('#E4473A','#FFD23F'),'#5B9BD5',(420,1000)),(700,210,1,('#8A62C8','#5FC9C4'),'#F2788C',(560,1000)),(780,560,.8,('#F6872B','#FFF1DC'),'#2F9C95',(620,1020))):
        stem(a,arc(x,y+160*k,q[0],q[1],(-50,50)[x>500]),19,'#FFFFFF'); [a.poly([(x+u,y+(160+j*62)*k-0),(x+u+38*k,y+(142+j*62)*k),(x+u+38*k,y+(190+j*62)*k)],d) or a.poly([(x+u,y+(166+j*62)*k),(x+u-38*k,y+(142+j*62)*k),(x+u-38*k,y+(190+j*62)*k)],d) for j,u in enumerate((6,14))]; [a.poly([(x,y-20*k),(x+u*120*k,y-20*k),(x,y+v*k)],c[(u*v>0)]) for u in(1,-1) for v in(-160,165)]
    [bloom(a,'five',x,y,64,c) for x,y,c in((110,1130,PI),(290,1180,YE),(720,1170,PI),(890,1120,YE))]
sez('kites',1,'Kites in the sky|Χαρταετοί στον ουρανό|Drachen am Himmel|Cerfs-volants|Cometas en el cielo|Aquiloni nel cielo|Papagaios no céu|Vliegers in de lucht',kites,9.5)
def leavesf(a):
    a.rect(0,0,W,H,'#FBE7CC'); C=(('#E4672A','#B8451A'),('#F6A623','#D9822B'),('#C8433A','#8F2B25'),('#8CB36B','#5B8A4B'),('#8A5232','#6B3A20')); 
    def maple(x,y,k,c,t0): [a.leaf(x,y,L*k,46*k,t0+t,*c) for t,L in((-90,190),(-150,150),(-30,150),(150,110),(30,110))]; stem(a,[(x,y),(x+130*k*cos(rad_(t0+90)),y+130*k*sin(rad_(t0+90)))],18,'#7A4A2E')
    for x,y,k,i,t in((210,230,1,0,-14),(740,210,1.05,1,20),(480,480,1,2,-30),(840,600,.95,4,10),(180,700,1.05,1,24),(560,870,1.05,0,-8),(200,1090,.9,3,-20),(850,1040,.95,2,16)): maple(x,y,k,C[i],t)
    [acorn(a,x,y,.9) for x,y in((470,130),(470,1140),(800,400),(340,880))]; [a.el(x+u,y,22,22,'#C8433A') for x,y in((60,440),(700,740),(920,850)) for u in(0,44)]
sez('leavesfall',2,'Autumn leaves|Φθινοπωρινά φύλλα|Herbstblätter|Feuilles d’automne|Hojas de otoño|Foglie d’autunno|Folhas de outono|Herfstbladeren',leavesf)
def skates(a):
    ground(a,'snow'); 
    def sk(x,y,c,d): a.curve([(x-70,y-330),(x+70,y-330),(x+80,y-100),(x+190,y-60),(x+230,y+10),(x+210,y+40),(x-80,y+40),(x-90,y-60)],c); a.rr(x-88,y-372,176,72,34,'#FFFFFF' if c!='#FFFFFF' else '#F2A0B5'); [a.rect(x-10,y-270+i*56,86,20,d) for i in range(4)]; a.rr(x-96,y+34,330,34,14,d); [a.rect(x+u,y+64,26,40,'#7A8AA0') for u in(-50,150)]; a.poly([(x-110,y+100),(x+240,y+100),(x+270,y+70),(x+262,y+130),(x-110,y+130)],'#A9B8C8')
    sk(230,900,'#FFFFFF','#E4405F'); sk(640,960,'#E4405F','#FFFFFF'); stem(a,arc(230,540,650,590,-260),22,'#F2788C') ; [star(a,x,y,46,'#FFFFFF',6,.45) for x,y in((130,140),(480,90),(840,180),(880,440))]
sez('iceskates',1,'Ice skates|Παγοπέδιλα|Schlittschuhe|Patins à glace|Patines de hielo|Pattini da ghiaccio|Patins de gelo|Schaatsen',skates,9)
def valent(a):
    a.rect(0,0,W,H,'#FFE3EA'); [heart(a,x,y,k,c) for x,y,k,c in((110,110,1,'#F7C6D3'),(890,120,1,'#F7C6D3'),(100,1150,1,'#F7C6D3'),(900,1150,1,'#F7C6D3'))]; a.poly([(130,560),(870,560),(870,1060),(130,1060)],'#FFFFFF'); a.poly([(200,170),(800,170),(800,760),(200,760)],'#FFF6E6'); heart(a,500,370,3.1,'#E4405F'); heart(a,500,365,2.1,'#F2788C'); heart(a,500,360,1.1,'#FFE3EA'); a.poly([(130,560),(500,840),(870,560),(870,1060),(130,1060)],'#F2A0B5'); a.poly([(130,1060),(430,790),(500,840),(570,790),(870,1060)],'#F7C6D3'); a.el(500,870,72,72,'#C8433A'); heart(a,500,872,.9,'#FFFFFF'); [bloom(a,'rose',x,y,95,c) for x,y,c in((160,1000,PK),(840,1000,PK),(270,1100,WH),(730,1100,WH))]; [a.leaf(x,y,130,34,t,'#6DB35F','#3E8E50') for x,y,t in((80,900,-110),(920,900,-70),(380,1160,20),(620,1160,160))]
sez('loveletter',3,'Love letter|Ερωτικό γράμμα|Liebesbrief|Lettre d’amour|Carta de amor|Lettera d’amore|Carta de amor|Liefdesbrief',valent)
