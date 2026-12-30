"""Pictures 41 to 140, second part: flowers, landscapes, cities."""
PACK[0]=1
PK=('#C42848','#E4405F','#F2788C','#FFC2CC'); YE=('#F6A623','#FFD166','#FFEDB5','#C9722B'); PU=('#7A3FA0','#9B5FC0','#C39BE0','#EFE0FA'); WH=('#FFFFFF','#EEF2F8','#FFD166','#F6A623'); OR=('#D9531E','#F07F35','#FFB27A','#FFE0C2'); BL=('#2F5FA8','#4F8FD0','#9CC7F5','#FFD166'); PI=('#E0628A','#F2A0B5','#FFD3DE','#FFD166')
SU=('#F6A623','#FFD23F','#8A4B22','#5A3018')
def _v(rm,L,ves,lv=(),after=None,base=(500,860)):
    def f(a): room(a,*rm); bouquet(a,L,base,leaves=lv); vessel(a,*ves); after and after(a)
    return P_(f)
LV=((470,800,300,-150),(530,800,300,-30),(480,790,280,-118),(520,790,280,-62))
pic('roses','flowers',2,'Roses in a jug|Τριαντάφυλλα στην κανάτα|Rosen im Krug|Roses dans un pichet|Rosas en una jarra|Rose nella brocca|Rosas no jarro|Rozen in een kan',_v(('stripes','#F3E9F5','#E6D6EC','#FFFFFF','#C9A0C9',960),[('rose',300,300,120,PK),('rose',700,310,120,PK),('rose',180,540,105,PI),('rose',820,550,105,PI),('rose',500,220,125,PI),('rose',500,480,135,PK)],('jug',500,760,1.25,'#7EC3EA','#4F8FD0','#FFFFFF'),LV))
pic('daisies','flowers',1,'Daisies in a jar|Μαργαρίτες στο βάζο|Gänseblümchen im Glas|Marguerites en bocal|Margaritas en un tarro|Margherite nel barattolo|Margaridas num frasco|Madeliefjes in een pot',_v(('circle','#FDE9C8','#FFF5E2','#7FB7BE','#FFFFFF',980),[('daisy',500,250,155,('#FFFFFF','#EAF0F8','#F6B72F')),('daisy',265,430,145,('#FFFFFF','#EAF0F8','#F6B72F')),('daisy',735,430,145,('#FFFFFF','#EAF0F8','#F6B72F'))],('jar',500,760,1.15,'#BFE3EA','#E8A94F','#E6F6F8'),LV[:2],lambda a:[a.el(500,1000,60,60,'#E4405F'),heart(a,500,1000,.8,'#FFFFFF')]))
pic('peonies','flowers',3,'Peonies|Παιώνιες|Pfingstrosen|Pivoines|Peonías|Peonie|Peónias|Pioenrozen',_v(('diamonds','#DCEBF0','#C6DDE6','#C99B6D','#A9764B',990),[('dahlia',500,210,150,PI[:3]+('#F6C95C',)),('dahlia',230,350,145,PK),('dahlia',770,350,145,PK),('dahlia',170,620,125,PI[:3]+('#F6C95C',)),('dahlia',830,620,125,PI[:3]+('#F6C95C',)),('dahlia',500,500,165,('#FFC2CC','#FFDCE3','#FFF1F3','#F6C95C'))],('urn',500,790,1.1,'#FFFFFF','#2F6DA8','#9CC7F5'),((420,820,330,-165),(580,820,330,-15),(440,800,300,-130),(560,800,300,-50))))
pic('hydrangea','flowers',3,'Hydrangeas|Ορτανσίες|Hortensien|Hortensias|Hortensias|Ortensie|Hortênsias|Hortensia’s',_v(('tiles','#F6EEDD','#E8D9BC','#FFFFFF','#B9CDE0',970),[('cluster',500,300,190,('#5E7FC8','#9CB8F0','#C3D4FA','#FFFFFF')),('cluster',240,500,165,('#8A62C8','#B99CE8','#D8C6F7','#FFFFFF')),('cluster',760,500,165,('#D8608C','#F2A0BE','#FBCADB','#FFFFFF'))],('pot',500,770,1.15,'#D9774F','#A94C2E','#FFE0C2'),((430,790,300,-172),(570,790,300,-8),(500,760,220,-125),(500,760,220,-55))))
pic('lilies','flowers',2,'Lilies|Κρίνα|Lilien|Lys|Lirios|Gigli|Lírios|Lelies',_v(('arch','#D6E6DC','#F1F8F2','#C99B6D','#FFFFFF',1000),[('lily',500,240,175,('#FFFFFF','#FBE3EA','#8CCB74','#C9722B'),15),('lily',270,450,165,('#F7A8C4','#F2789F','#FFE08A','#8A3F1E'),0),('lily',730,450,165,('#F7A8C4','#F2789F','#FFE08A','#8A3F1E'),30)],('bottle',500,760,1.2,'#2F9C95','#1F6F74','#BFE8E0'),((490,780,290,-160),(510,780,290,-20))))
def _f(sk,rows,extra=None,y0=620):
    def f(a):
        sky(a,sk,520); extra and extra(a)
        for (y,g,R,L) in rows:
            a.wave(y,16,700,(y%97)/97,g)
            for k,x,v,c,*o in L: stem(a,arc(x,v,x+(v%7-3)*6,1270,10),16,'#3E8E50'); 
            for k,x,v,c,*o in L: bloom(a,k,x,v,R,c,*(o or[0]))
    return P_(f)
pic('irises','flowers',2,'Irises by the water|Ίριδες στο νερό|Schwertlilien am Wasser|Iris au bord de l’eau|Lirios junto al agua|Iris sull’acqua|Íris junto à água|Irissen aan het water',_f('mint',((560,'#8FCBE0',0,()),(680,'#6BB2D0',0,()),(860,'#6DB35F',190,[('iris',200,560,PU),('iris',790,540,BL[:3]+('#FFD166',)),('iris',490,420,PU)]),(1040,'#4F9E58',160,[('iris',340,860,BL[:3]+('#FFD166',)),('iris',670,840,PU)]))
 ,lambda a:(sun(a,760,190,80),a.cloud(220,150,1),grass(a,60,1290,420),grass(a,940,1290,420))))
pic('wild','flowers',2,'Wildflower meadow|Αγριολούλουδα|Wildblumenwiese|Fleurs sauvages|Flores silvestres|Fiori di campo|Flores silvestres|Wilde bloemen',_f('day',((560,'#A9D77F',0,()),(700,'#8CCB74',85,[('daisy',120,640,('#FFFFFF','#EAF0F8','#F6B72F')),('poppy',330,600,('#E4473A','#B92F2B','#F2705F')),('five',560,640,('#5E8FD6','#9CC7F5','#FFD166')),('poppy',850,600,('#E4473A','#B92F2B','#F2705F'))]),(960,'#6DB35F',110,[('five',200,890,('#9B7FD4','#C9B3EE','#FFD166')),('daisy',450,850,('#FFFFFF','#EAF0F8','#F6B72F')),('poppy',700,880,('#F2705F','#C8433A','#FF9C8A')),('five',900,880,('#FFD166','#FFF1C2','#F6A623'))]),(1150,'#4F9E58',85,[('daisy',90,1090,('#FFD166','#FFE08A','#C9722B')),('five',340,1120,('#F2788C','#FFC2CC','#FFD166')),('daisy',620,1130,('#FFFFFF','#EAF0F8','#F6B72F')),('five',820,1120,('#5E8FD6','#9CC7F5','#FFD166'))])),lambda a:(a.cloud(200,140,1),sun(a,800,170,75),bee(a,470,300,1),bfly(a,680,420,1,'#F6A623','#FFD166'))))
pic('wreath','flowers',3,'Flower wreath|Στεφάνι με λουλούδια|Blumenkranz|Couronne de fleurs|Corona de flores|Ghirlanda di fiori|Coroa de flores|Bloemenkrans',P_(lambda a:(a.rect(0,0,W,H,'#FFF6E6'),a.el(500,625,470,560,'#FCE9CB'),[a.leaf(500+330*cos(t*pi/16),625+410*sin(t*pi/16),190,36,t*11.25+(100 if t%2 else 60),'#6DB35F','#3E8E50') for t in range(32)],[bloom(a,k,500+345*cos(rad_(t)),625+425*sin(rad_(t)),R,c) for k,t,R,c in(('rose',-90,120,PK),('daisy',-45,115,('#FFFFFF','#EAF0F8','#F6B72F')),('five',0,105,('#5E8FD6','#9CC7F5','#FFD166')),('dahlia',45,125,OR),('rose',90,120,PI),('daisy',135,115,('#FFD166','#FFE08A','#C9722B')),('five',180,105,('#9B7FD4','#C9B3EE','#FFD166')),('dahlia',225,125,PK))],bfly(a,430,560,1.5,'#F6A623','#FFD166'),bfly(a,610,740,1.2,'#5E8FD6','#9CC7F5'))))
pic('window_box','flowers',2,'Flowers in the window|Λουλούδια στο παράθυρο|Blumen am Fenster|Fleurs à la fenêtre|Flores en la ventana|Fiori alla finestra|Flores na janela|Bloemen voor het raam',P_(lambda a:(a.rect(0,0,W,H,'#F2D9A8'),[a.rect(x,y,120,60,'#E8C78C') for x,y in((40,90),(840,60),(30,560),(860,640),(60,1140),(830,1120))],a.rect(250,120,500,760,'#FFFFFF'),[a.rect(280+i*230,150+j*240,210,220,('#8CCDF0','#BFE3F2')[(i+j)%2]) for i in(0,1) for j in(0,1,2)],[(a.rect(500+s*350-95,120,190,760,'#3E7A9C'),[a.rect(500+s*350-72,150+i*88,144,56,'#5F9ABC') for i in range(8)]) for s in(1,-1)],[bush(a,x,890,1.1) for x in(260,430,600,760)],[bloom(a,'five',x,y,62,c) for x,y,c in((190,850,PI),(300,800,('#E4473A','#FFC2B8','#FFD166')),(410,860,('#FFFFFF','#F2C6D4','#FFD166')),(520,800,PI),(630,860,('#E4473A','#FFC2B8','#FFD166')),(740,800,('#FFFFFF','#F2C6D4','#FFD166')),(820,860,PI))],a.rect(150,900,700,140,'#C8693A'),a.rect(130,885,740,36,'#A9502B'),[a.el(230+i*108,980,28,28,'#F2C36B') for i in range(6)],[a.leaf(x,1030,160,28,80+i*7,'#6DB35F','#3E8E50') for i,x in enumerate((200,330,640,780))])))
pic('orchid','flowers',1,'Orchid|Ορχιδέα|Orchidee|Orchidée|Orquídea|Orchidea|Orquídea|Orchidee',P_(lambda a:(room(a,'arch','#CFE0EA','#EEF5F9','#C99B6D','#FFFFFF',1030),[stem(a,smooth([(490,960),(440,700),(380,400),(560,210),(780,260)])[:14*4+1],22,'#4F9E58')],[(ring(a,x,y,3,R,R*.42,('#F7C6E0',),90,.9),[pet(a,x,y,R*1.05,R*.55,t,'#E88FC0',.8) for t in(200,-20)],a.el(x,y+R*.12,R*.27,R*.3,'#B83A84'),a.el(x,y-R*.08,R*.13+3,R*.13+3,'#FFD166')) for x,y,R in((400,480,125),(440,240,130),(690,220,125),(850,340,105))],[a.leaf(500,990,330,60,t,'#6DB35F','#3E8E50') for t in(-165,-15,-140,-40)],vessel(a,'pot',500,960,.75,'#FFFFFF','#2F6DA8','#9CC7F5'))))
pic('basket','flowers',2,'Basket of flowers|Καλάθι με λουλούδια|Blumenkorb|Panier de fleurs|Cesta de flores|Cesto di fiori|Cesto de flores|Bloemenmand',P_(lambda a:(ground(a,'meadow'),stem(a,smooth([(290,840),(330,480),(500,340),(670,480),(710,840)])[:14*4+1],40,'#B5793F'),[a.leaf(x,820,230,42,t,'#6DB35F','#3E8E50') for x,t in((330,-160),(670,-20),(400,-120),(600,-60),(500,-90))],[bloom(a,k,x,y,R,c) for k,x,y,R,c in(('tulip',330,600,95,('#F6A623','#FFD166','#DB7F0E')),('tulip',670,600,95,('#9B5FC0','#C39BE0','#7A3FA0')),('daisy',500,560,115,('#FFFFFF','#EAF0F8','#F6B72F')),('rose',250,760,100,PK),('rose',750,760,100,PI),('five',420,730,95,('#5E8FD6','#9CC7F5','#FFD166')),('dahlia',585,740,110,OR))],vessel(a,'basket',500,850,1.45,'#D9A05A','#8A5A32','#C98A45'),extras(a,'flowers'))))
# ---- landscapes
def _l(f): return P_(f)
def farm(a):
    sky(a,'day',560); a.cloud(180,130,1); a.cloud(620,90,.8); sun(a,850,180,80); a.wave(560,26,860,.1,'#B5DE93'); a.wave(660,22,700,.5,'#9BD07F')
    house(a,150,800,280,190,'#C8433A','#8F2B25',cols=2,rows=0,chim=False); a.rr(470,520,110,290,20,'#DCE3EA'); a.el(525,525,55,50,'#A9B6C4',0,180,360); [a.rect(470,590+i*70,110,18,'#B9C5D1') for i in range(3)]
    house(a,680,800,190,150,'#FFF1D6','#E4872A',cols=2,rows=0,chim=False)
    fence(a,800,90)
    for i in range(6): a.poly([(500+(i-3)*120,890),(500+(i-2.45)*120,890),(500+(i-2.45)*330,1260),(500+(i-3)*330,1260)],('#F2C94C','#E0AE2E')[i%2])
    [pop_tree(a,x,840,k) for x,k in((70,1.2),(940,1.2))]
    for x,y in((180,1080),(820,1100)): a.el(x,y,110,80,'#E8B84F'); a.el(x,y,70,50,'#F6D27A'); a.el(x,y,30,22,'#C9942E')
pic('farm','landscapes',1,'Little farm|Η μικρή φάρμα|Kleiner Bauernhof|La petite ferme|La granjita|La piccola fattoria|A pequena quinta|Kleine boerderij',_l(farm))
def desert(a):
    sky(a,'gold',560); sun(a,740,220,110,'#F6872B'); 
    for x,w,h in((90,240,240),(420,200,170),(760,300,220)): a.poly([(x,600),(x+w*.12,600-h),(x+w*.8,600-h),(x+w,600)],'#D9774F'); a.poly([(x+w*.05,600-h*.45),(x+w*.12,600-h*.62),(x+w*.85,600-h*.62),(x+w*.93,600-h*.45)],'#F0A070')
    a.wave(590,12,620,.2,'#F2C07A'); a.wave(760,26,760,.6,'#E8AA5C'); a.wave(950,24,640,.1,'#D9934A')
    def cac(x,y,k): a.rr(x-34*k,y-330*k,68*k,340*k,34*k,'#4FA66A'); a.rr(x-120*k,y-230*k,48*k,120*k,24*k,'#4FA66A'); a.rr(x-120*k,y-150*k,110*k,44*k,22*k,'#4FA66A'); a.rr(x+72*k,y-270*k,48*k,130*k,24*k,'#4FA66A'); a.rr(x+14*k,y-180*k,106*k,44*k,22*k,'#4FA66A'); k>1 and a.rr(x-12*k,y-300*k,24*k,290*k,12*k,'#8CCB84'); daisy(a,x,y-335*k,max(36*k,40),'#F2788C')
    cac(230,1010,1.25); cac(800,900,.85); cac(610,1200,.7)
    [a.el(x,y,r,r*.5,'#B87A3C') for x,y,r in((420,1120,60),(860,1120,80),(130,1190,70))]; gulls(a,((300,180,.9),(420,260,.7)),'#7A4A2E')
pic('desert','landscapes',1,'Desert sunset|Ηλιοβασίλεμα στην έρημο|Sonnenuntergang in der Wüste|Coucher de soleil au désert|Atardecer en el desierto|Tramonto nel deserto|Pôr do sol no deserto|Zonsondergang in de woestijn',_l(desert))
def beach(a):
    sky(a,'day',420); sun(a,760,170,85); a.cloud(220,130,1); waves(a,440,('#4FA9C4','#7CC4DE'),80,10,340); a.poly([(560,470),(640,400),(760,430),(820,470)],'#7FB08A'); boat(a,300,560,.5); a.wave(620,18,520,.4,'#FFFFFF'); a.wave(645,18,520,.4,'#F6DFA8'); a.wave(930,16,640,.1,'#EBC980')
    palm(a,120,860,1.5,120)
    for i in range(6): t0,t1=180+i*30,210+i*30; a.poly([(690,700)]+[(690+230*cos(rad_(t0+(t1-t0)*j/6)),760+190*sin(rad_(t0+(t1-t0)*j/6))) for j in range(7)],('#E4473A','#FFFFFF')[i%2])
    a.poly([(680,740),(702,740),(722,1090),(700,1090)],'#8A5A3C'); a.poly([(420,1010),(640,960),(700,1040),(470,1100)],'#4F8FD0'); a.poly([(455,1022),(500,1012),(560,1080),(512,1090)],'#FFFFFF')
    a.el(850,1080,75,75,'#FFFFFF'); [a.poly([(850,1080)]+[(850+75*cos(rad_(i*60+j*10)),1080+75*sin(rad_(i*60+j*10))) for j in range(7)],('#E4473A','#FFD23F','#4F8FD0')[i//2]) for i in(0,2,4)]
    star(a,210,1130,66,'#E4672A',inn=.5); star(a,210,1130,34,'#FFB27A',inn=.55); a.el(500,1190,60,34,'#F2A0B5')
pic('beach','landscapes',1,'Day at the beach|Μέρα στην παραλία|Tag am Strand|Journée à la plage|Día de playa|Giornata al mare|Dia de praia|Dagje strand',_l(beach))
def aurora(a):
    a.rect(0,0,W,H,'#14204A'); 
    for i,(y,c) in enumerate(((180,'#2F9C95'),(260,'#5FC9A4'),(350,'#A9E8B8'),(450,'#8A7FD4'),(530,'#5A4FA8'))): a.curve([(-80,y+60),(150,y-40),(380,y+50),(620,y-60),(840,y+30),(1080,y-50),(1080,y+60),(840,y+130),(620,y+40),(380,y+150),(150,y+60),(-80,y+160)],c)
    stars(a,3,7,170); a.poly([(-20,820),(180,560),(330,700),(480,520),(680,760),(840,600),(1020,800),(1020,900),(-20,900)],'#5F78B8'); [a.poly(p,'#FFFFFF') for p in(((180,560),(250,625),(205,615),(175,650),(135,618)),((480,520),(560,616),(505,595),(470,640),(425,596)),((840,600),(910,680),(865,660),(830,690),(790,642)))]
    a.wave(840,14,760,.2,'#DCE8F7'); a.wave(1010,16,620,.6,'#BFD3EC'); [pine(a,x,y,k,'#2F6E66','#1F504C','#FFFFFF') for x,y,k in((80,940,1.1),(230,900,.75),(900,950,1.2),(770,900,.7))]
    house(a,400,1010,210,120,'#A9683C','#FFFFFF',cols=3,rows=0,win='#FFD166'); a.wave(1120,12,520,.1,'#FFFFFF')
pic('aurora','landscapes',2,'Northern lights|Το Βόρειο Σέλας|Nordlichter|Aurore boréale|Aurora boreal|Aurora boreale|Aurora boreal|Noorderlicht',_l(aurora))
def waterfall(a):
    sky(a,'day',360); a.cloud(200,110,.9); a.cloud(820,150,.8); a.wave(330,30,800,.2,'#7FB08A')
    for s in(1,-1):
        a.curve(mir(s,((120,380),(200,340),(620,300),(620,1000),(240,1000),(170,820),(190,600),(130,480))),'#8A7A6B')
        for x,y,rx,ry in((250,460,60,50),(380,430,80,56),(280,600,70,56),(420,590,70,60),(250,740,54,52),(380,750,78,60)): a.curve([(500+s*x+rx*cos(t),y+ry*sin(t)*(1+.18*cos(3*t))) for t in [i*pi/4 for i in range(8)]],'#A99A88')
        for x,y,k in((240,340,.9),(400,310,1.1)): pine(a,500+s*x,y,k,'#3E8E50','#2C6E49')
    for i in range(7): a.poly([(368+i*38,370),(406+i*38,370),(400+(i)*38+(i-3)*8,860),(362+i*38+(i-3)*8,860)],('#BFE8F5','#FFFFFF','#8FCFE8')[i%3])
    waves(a,860,('#5FB5D4','#8CCFE4','#5FB5D4','#3F97BC'),85,10,320); [a.el(x,y,r,r*.7,'#FFFFFF') for x,y,r in((330,866,60),(430,872,70),(540,866,72),(650,872,62))]
    for x,y,r in((120,960,90),(890,960,100),(200,1120,60),(800,1130,64)): a.el(x,y,r,r*.6,'#8A7A6B'); a.el(x-r*.2,y-r*.18,r*.5,r*.25,'#B5A694')
    [grass(a,x,1270,230) for x in(60,940)]; [daisy(a,x,y,44,c) for x,y,c in((90,1130,'#F2788C'),(910,1140,'#FFD166'),(300,1210,'#FFFFFF'),(700,1215,'#F2788C'))]
pic('waterfall','landscapes',2,'Waterfall|Καταρράκτης|Wasserfall|Cascade|Cascada|Cascata|Cascata|Waterval',_l(waterfall))
def olive(a):
    sky(a,'gold',500); sun(a,230,230,95); a.wave(480,24,820,.3,'#8FA9C9',760); a.wave(560,20,640,.1,'#C9D08A')
    house(a,620,740,230,150,'#FFFFFF','#D9694A',cols=2,rows=0,door='#2F6DA8',win='#5B9BD5'); cypress(a,900,760,1.4); cypress(a,570,740,1)
    a.wave(730,18,760,.4,'#DCC98A'); a.wave(900,16,620,.7,'#CDB46E')
    def ol(x,y,k):
        a.curve([(x-34*k,y),(x-14*k,y-80*k),(x-46*k,y-150*k),(x-16*k,y-150*k),(x+6*k,y-110*k),(x+36*k,y-160*k),(x+52*k,y-140*k),(x+22*k,y-70*k),(x+38*k,y)],'#7A5A3C')
        for u,v,r,c in((-70,-190,62,0),(70,-200,64,0),(0,-240,76,1),(-40,-260,40,2),(48,-262,38,2),(0,-180,46,2)): a.el(x+u*k,y+v*k,r*k,r*k*.8,('#7F9A5A','#A4BC78','#93AB68')[c])
        [a.el(x+u*k,y+v*k,13*k,16*k,'#5A4A6B') for u,v in((-75,-180),(-20,-215),(60,-190),(20,-265),(95,-215))]
    ol(200,900,1.4); ol(480,860,.85); ol(790,1040,1.5); ol(330,1140,1.2)
    [a.el(x,y,50,22,'#B89F5C') for x,y in((560,1140),(90,1080),(640,960))]; [daisy(a,x,y,36,c) for x,y,c in((80,1200,'#E4473A'),(560,1210,'#FFFFFF'),(930,1190,'#E4473A'))]
pic('olives','landscapes',2,'Olive grove|Ελαιώνας|Olivenhain|Oliveraie|Olivar|Uliveto|Olival|Olijfgaard',_l(olive))
def vitrail(a):
    rays(a,500,470,16,(170,330,520,1000),(('#FFE9A8','#FFF5D0'),('#FFC94D','#FFD97A'),('#F6975A','#F7AE78'),('#D9608A','#E88AAA')),.5); a.el(500,470,100,100,'#FFFBE8')
    a.poly([(-10,760),(170,520),(330,720),(330,900),(-10,900)],'#4A5FA8'); a.poly([(170,520),(330,720),(330,900),(200,900),(150,700)],'#36478A'); a.poly([(1010,760),(820,500),(650,730),(650,900),(1010,900)],'#4A5FA8'); a.poly([(820,500),(1010,760),(1010,900),(850,900),(800,690)],'#36478A')
    [a.poly(p,'#FFFFFF') for p in(((170,520),(222,585),(180,575),(150,605),(122,584)),((820,500),(868,566),(828,556),(798,590),(772,565)))]
    cs=('#2F86A8','#4FA9C4','#7CC4DE','#F6B58A')
    for r in range(5):
        y=770+r*62; n=9+(r%2)
        for i in range(n+1): x=(i-.5*(r%2))*1000/n; a.poly([(x,y),(x+500/n,y-20),(x+1000/n,y),(x+1000/n,y+62),(x+500/n,y+42),(x,y+62)],cs[(i*2+r)%4] if abs(x+55-500)>120 else ('#FFD97A','#FFE9A8')[r%2])
    a.rect(-20,1050,1040,220,'#4F9E58'); a.curve([(-60,1300),(-60,1060),(200,1040),(500,1050),(800,1040),(1060,1060),(1060,1300)],'#4F9E58'); a.curve([(-60,1300),(-60,1160),(250,1130),(560,1190),(1060,1140),(1060,1300)],'#6DB35F')
    for x in(110,890): 
        for i in range(4): w=130-i*26; y=1080-i*95; a.poly([(x-w,y),(x,y-150),(x,y)],'#3E8E50'); a.poly([(x+w,y),(x,y-150),(x,y)],'#2C6E49')
    [bloom(a,'five',x,y,50,c) for x,y,c in((300,1170,PI),(430,1210,WH),(600,1200,('#FFD166','#FFF1C2','#F6A623')),(720,1170,PI))]
pic('stainedlake','landscapes',3,'Stained-glass lake|Λίμνη σε βιτρό|See im Buntglas|Lac en vitrail|Lago en vidriera|Lago in vetrata|Lago em vitral|Meer in glas-in-lood',_l(vitrail))
def rice(a):
    sky(a,'mint',420); a.cloud(210,120,.9); sun(a,790,170,80); a.poly([(-10,480),(200,280),(420,470),(620,260),(880,470),(1010,380),(1010,600),(-10,600)],'#7FA9A0'); a.wave(500,20,800,.3,'#5FA887')
    cs=('#8CCB74','#A9DC95','#6DB35F','#BFE8A8'); 
    for r in range(8):
        y=560+r*88; a.curve([(-90,y+50),(120,y+10+(r%2)*24),(360,y+48),(600,y+(r%3)*16),(840,y+44),(1090,y+6),(1090,y+900),(-90,y+900)],cs[r%4])
        a.curve([(-90,y+50),(120,y+10+(r%2)*24),(360,y+48),(600,y+(r%3)*16),(840,y+44),(1090,y+6),(1090,y+34),(840,y+76),(600,y+34+(r%3)*16),(360,y+82),(120,y+44+(r%2)*24),(-90,y+82)],('#C9A36B','#8FD0DC')[r%2])
    house(a,640,700,150,90,'#D9A86C','#A9683C',cols=2,rows=0,chim=False,rh=90); house(a,170,870,150,90,'#D9A86C','#A9683C',cols=2,rows=0,chim=False,rh=90); palm(a,880,860,1,-30); palm(a,90,1080,1.1,30)
    a.el(500,1080,46,30,'#E8A94F'); a.poly([(420,1010),(580,1010),(500,950)],'#F2D27A'); a.rr(462,1008,76,90,20,'#C8433A'); [a.leaf(x,1240,130,18,t,'#4F9E58','#3A8448') for x in(300,500,700) for t in(-120,-90,-60)]
pic('rice','landscapes',2,'Rice terraces|Ορυζώνες|Reisterrassen|Rizières en terrasses|Terrazas de arroz|Terrazze di riso|Terraços de arroz|Rijstterrassen',_l(rice))
def birches(a):
    sky(a,'gold',700); a.wave(620,24,800,.2,'#E8A94F'); a.wave(720,20,640,.6,'#D9883A'); a.wave(880,18,760,.1,'#C97A2E')
    for x,w in((90,70),(290,56),(480,48),(680,60),(900,78)):
        a.rect(x-w/2,-5,w,960+w,'#FBF7EE')
        for j in range(9): y=60+j*112+x%60; s=1 if (j+x)%2 else -1; a.poly([(x-s*w/2,y),(x+s*w*.12,y+9),(x-s*w/2,y+24)],'#3A3A42')
    R=random.Random(4)
    for i in range(34): x,y=R.uniform(20,980),R.uniform(20,560); a.leaf(x,y,86,24,R.uniform(20,160),('#F6A623','#FFD166','#E4672A')[i%3],('#DB7F0E','#F2B200','#B8451A')[i%3])
    for i in range(16): x,y=40+i*62,R.uniform(1010,1220); a.leaf(x,y,90,24,R.uniform(-40,30),('#F6A623','#FFD166','#E4672A')[i%3],('#DB7F0E','#F2B200','#B8451A')[i%3])
    a.curve([(560,985),(640,900),(760,890),(830,950),(820,1010),(600,1020)],'#A9683C'); a.el(840,925,46,38,'#A9683C'); 
    for t in(-125,-98): a.leaf(830,900,130,24,t,'#A9683C','#F2B8A0')
    a.el(850,918,11,11,'#33241F')
pic('birches','landscapes',3,'Birch forest|Δάσος με σημύδες|Birkenwald|Forêt de bouleaux|Bosque de abedules|Bosco di betulle|Floresta de bétulas|Berkenbos',_l(birches))
def tropical(a):
    sky(a,'dusk',520); sun(a,620,420,110,'#FFC24D'); waves(a,520,('#C27FB0','#8F78B8','#6F6BB5','#5A5AA0'),80,8,340); [a.poly([(500-w,y),(500+w,y),(500+w*.7,y+18),(500-w*.7,y+18)],'#FFD9A0') for w,y in((120,560),(150,620),(110,690),(80,750))]
    a.curve([(-60,1300),(-60,860),(200,800),(420,860),(620,980),(1060,1000),(1060,1300)],'#4A3A6B'); a.curve([(-60,1300),(-60,1000),(220,960),(520,1090),(1060,1110),(1060,1300)],'#35284F')
    palm(a,160,900,1.6,130,'#3E6E7A','#28505C'); palm(a,330,930,1.15,-40,'#3E6E7A','#28505C'); boat(a,740,640,.55,'#35284F','#F7A98E','#FFD9A0'); [bloom(a,'hib',x,y,95,c,o) for x,y,c,o in((130,1130,PK[1:]+('#FFD166',),10),(330,1170,OR,40),(860,1140,PK[1:]+('#FFD166',),0),(660,1180,YE,20))]; gulls(a,((640,150,1),(860,330,.8),(820,200,.8)),'#4A3A6B')
pic('tropics','landscapes',2,'Tropical evening|Τροπικό βράδυ|Tropischer Abend|Soir tropical|Noche tropical|Sera tropicale|Noite tropical|Tropische avond',_l(tropical))
def bridge(a):
    sky(a,'mint',430); [tree(a,x,520,k,('#6DB35F','#8CCB74','#4F9E58')) for x,k in((100,1),(330,.8),(690,.85),(900,1.05))]; a.wave(500,14,760,.3,'#8CCB74')
    a.curve([(-60,1300),(-60,820),(180,760),(380,700),(620,700),(820,760),(1060,820),(1060,1300)],'#6DB35F'); a.curve([(400,690),(600,690),(660,860),(780,1050),(880,1300),(120,1300),(220,1050),(340,860)],'#6BB2D0'); [a.curve([(x-60,y),(x,y-14),(x+60,y),(x,y+14)],'#BFE3F2') for x,y in((500,900),(420,1010),(590,1080),(380,1160),(640,1200))]
    P=[(140+i*36,700-170*sin(pi*i/20)) for i in range(21)]; a.poly(P+[(x,y+110) for x,y in reversed(P)],'#B5A694'); a.poly([(500+175*cos(t*pi/20),800-190*sin(t*pi/20)) for t in range(21)],'#5FA0BE')
    for i in range(20):
        x,y=P[i]; u,v=P[i+1]; a.poly([(x,y),(u,v),(u,v+34),(x,y+34)],('#CFC3B4','#A3937F')[i%2])
    for i in range(11): t0,t1=pi*i/11,pi*(i+1)/11; a.poly([(500+175*cos(t0),800-190*sin(t0)),(500+218*cos(t0),800-232*sin(t0)),(500+218*cos(t1),800-232*sin(t1)),(500+175*cos(t1),800-190*sin(t1))],('#CFC3B4','#A3937F')[i%2])
    for x,y,r in((220,1010,56),(800,1010,60),(170,1130,48),(860,1150,52)): a.el(x,y,r,r*.6,'#9A8C7A')
    [bloom(a,k,x,y,R,c) for k,x,y,R,c in(('five',80,900,54,PI),('daisy',185,880,62,('#FFFFFF','#EAF0F8','#F6B72F')),('five',920,900,54,YE),('daisy',815,880,62,('#FFFFFF','#EAF0F8','#F6B72F')),('five',70,1200,55,('#9B7FD4','#C9B3EE','#FFD166')),('five',935,1200,55,PI))]
pic('bridge','landscapes',2,'Old stone bridge|Παλιό πέτρινο γεφύρι|Alte Steinbrücke|Vieux pont de pierre|Viejo puente de piedra|Vecchio ponte di pietra|Velha ponte de pedra|Oude stenen brug',_l(bridge))
def snowvillage(a):
    sky(a,'night',560); moon(a,790,170,85); stars(a,11,9,430,20); a.poly([(-10,640),(200,420),(400,600),(640,380),(1010,640),(1010,760),(-10,760)],'#6B80B8'); [a.poly(p,'#FFFFFF') for p in(((200,420),(270,484),(215,475),(180,505),(135,488)),((640,380),(740,450),(665,440),(620,480),(560,454)))]
    a.wave(660,20,820,.2,'#C9D8F0'); 
    for x,y,w,h,c,st in((60,800,150,120,'#C8693A','gable'),(260,780,130,100,'#5E8FB5','gable'),(440,800,150,130,'#D9B07A','hip'),(650,780,130,110,'#B4553F','gable'),(820,810,150,120,'#6F9A7A','gable')): house(a,x,y,w,h,c,'#FFFFFF',cols=2,rows=0,style=st)
    a.rect(395,520,60,290,'#E8DCC8'); a.poly([(380,526),(470,526),(425,400)],'#4A5A86'); a.el(425,590,20,20,'#FFE9A8'); a.rr(407,740,36,70,16,'#7A4A2E')
    a.wave(800,16,700,.5,'#E6EEF9'); a.wave(980,16,560,.1,'#D0DEF2'); [pine(a,x,y,k,'#2F7D62','#1F5C4C','#FFFFFF') for x,y,k in((90,1020,1.1),(240,980,.7),(900,1030,1.2),(740,990,.75),(560,970,.6))]
    a.poly([(330,1090),(640,1090),(610,1130),(360,1130)],'#D8433B'); stem(a,smooth([(300,1160),(500,1160),(670,1155),(710,1110),(680,1090)])[:14*4+1],17,'#7A4A2E'); a.rr(400,1010,60,90,20,'#2F6DA8'); a.el(430,985,34,34,'#F0C6A0'); a.curve([(394,980),(430,925),(466,980)],'#D8433B'); a.rr(500,1030,54,70,18,'#F6A623'); a.el(527,1008,30,30,'#F0C6A0'); a.curve([(496,1004),(527,955),(558,1004)],'#2F9C95'); a.wave(1180,10,520,.4,'#FFFFFF')
pic('snowvillage','landscapes',3,'Snowy village|Χιονισμένο χωριό|Verschneites Dorf|Village enneigé|Pueblo nevado|Villaggio innevato|Aldeia nevada|Besneeuwd dorp',_l(snowvillage))
# ---- cities
def pisa(a):
    sky(a,'day',620); a.cloud(180,160,1); a.cloud(850,120,.9); sun(a,840,330,75); a.wave(700,18,820,.2,'#8FA9C9',900); [cypress(a,x,840,k) for x,k in((90,1.3),(170,1),(860,1.1),(940,1.4))]; a.wave(820,12,760,.5,'#8CCB74')
    r=rad_(6); Q=lambda u,v:(470+u*cos(r)-v*sin(r)*-1*-1,900+u*sin(r)+v*cos(r)); T=lambda p:[Q(u,v) for u,v in p]
    for j in range(8):
        w=150-(j>6)*36; y=-j*92; h=92 if j<7 else 84
        a.poly(T([(-w,y-h),(w,y-h),(w,y),(-w,y)]),'#FFF4DC'); a.poly(T([(-w-12,y-h-9),(w+12,y-h-9),(w+12,y-h+10),(-w-12,y-h+10)]),'#D9BE94')
        n=6 if j<7 else 4
        for i in range(n): x=-w+2*w*(i+.5)/n; q=w/n*.62; a.poly(T([(x-q,y-6),(x-q,y-h*.5)]+[(x-q*cos(t*pi/8),y-h*.5-q*sin(t*pi/8)) for t in range(9)]+[(x+q,y-6)]),('#8FA0C4','#B5C2DC')[(i+j)%2])
    a.wave(900,10,620,.2,'#6DB35F'); a.curve([(420,905),(560,905),(680,1060),(800,1300),(180,1300),(300,1060)],'#EBD9B4'); [a.poly([(x,y),(x+w,y),(x+w*.8,y+34),(x-w*.1,y+34)],'#D9C294') for x,y,w in((430,960,90),(520,1030,120),(330,1080,120),(560,1140,150),(330,1180,140))]; [bush(a,x,1110,1) for x in(90,910)]; [daisy(a,x,y,40,c) for x,y,c in((70,1200,'#F2788C'),(170,1190,'#FFFFFF'),(850,1200,'#FFD166'),(940,1190,'#F2788C'))]
pic('pisa','cities',2,'Leaning tower|Ο κεκλιμένος πύργος|Schiefer Turm|La tour penchée|La torre inclinada|La torre pendente|A torre inclinada|De scheve toren',P_(pisa))
def pyramids(a):
    sky(a,'gold',560); sun(a,760,200,95,'#F6872B')
    for x,w,h,c,d in((740,300,260,'#E8B96B','#C9954A'),(330,520,440,'#F2C97C','#D3A050'),(80,240,190,'#E8B96B','#C9954A')):
        n=6
        for i in range(n): f=lambda q:(x-w/2*(1-q),x+w*.12*(1-q)+w*.0,x+w/2*(1-q),720-h*q); l,m,r_,y=f(i/n); l2,m2,r2,y2=f((i+1)/n); a.poly([(l,y),(m,y),(m2,y2),(l2,y2)],(c,'#FBDD9C')[i%2]); a.poly([(m,y),(r_,y),(r2,y2),(m2,y2)],(d,'#BF8C42')[i%2])
    a.wave(710,12,700,.2,'#EFC57E'); a.wave(850,22,760,.6,'#E3B166'); a.wave(1050,20,600,.1,'#D49C50')
    palm(a,890,900,1.1,-30); palm(a,800,930,.8,20)
    C,D='#B5793F','#8F5A2A'
    stem(a,smooth([(560,970),(680,960),(700,840),(710,770)])[:14*3+1],50,C); a.same()
    a.curve([(250,960),(290,900),(340,830),(400,900),(450,900),(500,820),(560,890),(600,960),(580,1040),(270,1040)],C); [a.poly([(x-17,1030),(x+17,1030),(x+12,1190),(x-12,1190)],(C,D)[i%2]) for i,x in enumerate((300,350,520,570))]
    a.curve([(670,740),(720,715),(800,750),(800,790),(720,800),(675,790)],C); a.el(715,750,12,12,'#33241F'); a.poly([(350,900),(490,900),(510,1010),(330,1010)],'#C8433A'); [a.rect(338,925+i*34,166,18,('#FFD166','#2F9C95')[i%2]) for i in range(3)]
    [a.el(x,1200,40,16,'#B8803C') for x in(120,220,800,900)]
pic('pyramids','cities',2,'Pyramids and camel|Πυραμίδες και καμήλα|Pyramiden mit Kamel|Pyramides et chameau|Pirámides y camello|Piramidi e cammello|Pirâmides e camelo|Piramides en kameel',P_(pyramids))
def santorini(a):
    sky(a,'rose',470); sun(a,220,330,95,'#F6975A'); waves(a,460,('#4F8FC4','#6FA9D6','#4F8FC4','#3F7AB0'),90,8,380); a.poly([(0,470),(120,410),(260,440),(380,470)],'#8F9CC8'); boat(a,180,690,.45)
    a.curve([(1060,440),(820,480),(620,620),(420,820),(260,960),(-60,1040),(-60,1300),(1060,1300)],'#C9A98A')
    for x,y,w,h,st,cl in((800,640,170,150,'dome','#2F6DB5'),(620,760,150,120,'flat','#E3EBF2'),(800,830,190,140,'flat','#E3EBF2'),(470,900,150,120,'dome','#2F6DB5'),(640,960,150,130,'flat','#E3EBF2'),(820,1030,180,150,'dome','#2F6DB5'),(300,1050,150,120,'flat','#E3EBF2'),(480,1090,150,130,'flat','#E3EBF2'),(660,1180,170,150,'flat','#E3EBF2'),(120,1160,170,140,'dome','#2F6DB5'),(330,1240,180,130,'flat','#E3EBF2')): house(a,x,y,w,h,('#FFFFFF','#FFF1E0','#FBE3DC')[int(x/10)%3],cl,door='#2F6DB5',win='#7EB6E8',tr='#DCE6F0',cols=2,rows=0,style=st,chim=False)
    a.rect(560,560,60,120,'#FFFFFF'); a.poly([(548,562),(632,562),(590,500)],'#FFFFFF'); a.rr(574,590,32,56,14,'#F6C95C')
    [ (bush(a,x,y,.8),[bloom(a,'five',x+u,y+v,30,('#E0447C','#F7A8C4','#FFE08A')) for u,v in((-45,-10),(5,-45),(50,-5))]) for x,y in((960,1150),(70,1230),(590,1230))]; gulls(a,((420,200,1),(600,140,.8),(760,260,.8)))
pic('santorini','cities',3,'White houses by the sea|Λευκά σπίτια στη θάλασσα|Weiße Häuser am Meer|Maisons blanches et mer|Casas blancas junto al mar|Case bianche sul mare|Casas brancas à beira-mar|Witte huizen aan zee',P_(santorini))
def castle(a):
    sky(a,'plum',620); moon(a,190,190,90); stars(a,21,8,430,20); a.wave(600,24,820,.3,'#4F4A86'); a.curve([(-60,1300),(-60,900),(200,820),(400,760),(700,760),(900,830),(1060,900),(1060,1300)],'#4F8F6A')
    S,D,Rf='#C9C2D9','#A39ABC','#8A3F6E'
    a.rect(320,560,360,250,S)
    for x,w,t in((250,110,470),(640,110,470),(430,140,350)):
        a.rect(x,t,w,820-t,S); a.rect(x+w*.7,t,w*.3,820-t,D); a.rect(x-10,t-14,w+20,32,D); a.poly([(x-20,t-12),(x+w+20,t-12),(x+w/2,t-w*1.35)],Rf); a.poly([(x+w/2,t-w*1.35),(x+w+20,t-12),(x+w*.62,t-12)],'#6B2F55'); a.rr(x+w*.28,t+50,w*.34,70,16,'#FFE08A'); a.rr(x+w*.28,t+170,w*.34,70,16,'#FFE08A'); a.rect(x+w/2-8.5,t-w*1.35-60,17,66,'#7A4A2E'); a.poly([(x+w/2+8,t-w*1.35-60),(x+w/2+70,t-w*1.35-40),(x+w/2+8,t-w*1.35-18)],'#F6A623')
    [a.rect(x,540,32,30,S) for x in(370,585)]; a.rr(445,660,110,160,54,'#5A3A2A'); a.rr(465,680,70,140,34,'#8A5A3C')
    a.curve([(440,815),(560,815),(600,920),(520,1020),(620,1130),(720,1300),(380,1300),(440,1130),(400,1010),(470,910)],'#D9C2A3')
    a.curve([(-60,1000),(200,960),(400,1000),(400,1070),(200,1050),(-60,1090)],'#5F8FC4'); a.curve([(560,1010),(800,960),(1060,1000),(1060,1090),(800,1040),(600,1070)],'#5F8FC4'); [pine(a,x,y,k,'#3E7A66','#2A5A4C') for x,y,k in((80,960,1.1),(200,920,.8),(900,960,1.1),(790,910,.8))]; [bush(a,x,1200,1.1,'#4F8F6A','#6FAF86') for x in(110,890)]; [bloom(a,'five',x,y,44,c) for x,y,c in((60,1150,PI),(200,1180,YE),(820,1180,PI),(950,1150,YE))]
pic('castle','cities',3,'Castle at night|Το κάστρο τη νύχτα|Schloss bei Nacht|Château la nuit|Castillo de noche|Castello di notte|Castelo à noite|Kasteel in de nacht',P_(castle))
def cafe(a):
    a.rect(0,0,W,H,'#F2D6A8'); [a.rect(x,y,110,50,'#E6C38C') for x,y in((30,60),(860,40),(20,260),(880,300),(40,640),(880,560))]
    for x in(180,600): a.rect(x-10,40,220,250,'#FFFFFF'); [a.rect(x+5+i*100,55+j*115,90,105,('#8CCDF0','#BFE3F2')[(i+j)%2]) for i in(0,1) for j in(0,1)]; a.rect(x-16,284,232,24,'#A9683C'); [bloom(a,'five',x+30+i*70,270,34,(PK[1:]+('#FFD166',),YE,PI)[i]) for i in range(3)]
    a.rect(110,470,780,480,'#3E7A6A'); a.rect(150,520,330,360,'#FFE9A8'); a.rect(180,550,130,300,'#FFF5D6'); a.rect(330,550,130,300,'#FFF5D6'); a.rect(560,520,270,430,'#2F5F52'); a.rect(590,550,210,250,'#BFE3F2'); a.el(780,850,14,14,'#FFD166')
    n=9
    for i in range(n): x0,x1=80+i*840/n,80+(i+1)*840/n; u0,u1=120+i*760/n,120+(i+1)*760/n; c=('#D8433B','#FFFFFF')[i%2]; a.poly([(u0,390),(u1,390),(x1,500),(x0,500)],c); a.poly([(x0+840/n*(j/10),500) for j in range(11)]+[((x0+x1)/2+420/n*cos(t*pi/10),500+34*sin(t*pi/10)) for t in range(11)],c)
    a.rr(330,330,340,64,14,'#7A4A2E'); heart(a,500,362,.55,'#FFD166'); a.rect(0,940,W,40,'#C9BBA8'); a.rect(0,975,W,280,'#E0D3C0'); [a.rect((i*190+(j%2)*95)-60,990+j*88,170,72,'#D0C1AB') for j in range(3) for i in range(7)]
    for x in(260,740):
        a.rect(x-10,980,20,190,'#2B3350'); a.el(x,1180,80,20,'#2B3350'); a.el(x,975,150,38,'#FFFFFF'); a.el(x,970,120,26,'#D8433B')
        a.rr(x-60,915,56,46,12,'#FFFFFF'); a.rr(x+16,900,40,64,12,'#8CC6E2'); daisy(a,x+36,872,40,'#F2788C')
        for s in(1,-1): stem(a,[(x+s*190,860),(x+s*180,1010),(x+s*200,1190)],18,'#7A4A2E'); a.rr(x+s*150-45,1010,90,26,10,'#A9683C'); stem(a,[(x+s*115,1030),(x+s*105,1190)],18,'#7A4A2E')
    [ (vessel(a,'pot',x,820,.55,'#D9774F','#A94C2E','#FFE0C2'),bush(a,x,790,.9),[bloom(a,'five',x+u,v,34,PI) for u,v in((-40,770),(10,740),(50,785))]) for x in(60,945)]
pic('cafe','cities',3,'Corner café|Καφέ στη γωνία|Café an der Ecke|Café du coin|Café de la esquina|Caffè all’angolo|Café da esquina|Café op de hoek',P_(cafe))
def newyork(a):
    sky(a,'dusk',760); sun(a,300,420,100,'#FFE08A'); a.cloud(720,160,1,'#F7C9D6','#D9A0C0')
    for i,(x,w,t) in enumerate(((0,120,560),(110,90,480),(330,100,530),(520,90,430),(700,110,520),(880,130,470))): a.rect(x,t,w,500,'#9A6FA8')
    def tw(x,w,t,c,d,n,m,spire=0):
        a.rect(x,t,w,900-t,c); a.rect(x+w*.8,t,w*.2,900-t,d)
        for i in range(n):
            for j in range(m): a.rect(x+w*.06+i*w*.72/n,t+26+j*(870-t)/m,w*.72/n-9,(870-t)/m-16,('#FFE08A','#FFF1C2',d)[(i*2+j)%3])
        if spire: a.poly([(x+w*.2,t),(x+w*.8,t),(x+w*.62,t-70),(x+w*.38,t-70)],d); a.rect(x+w/2-9,t-170,18,104,c)
    tw(20,150,520,'#4A5A9A','#36447C',4,8); tw(190,130,640,'#C8693A','#9E4F2A',3,6); tw(340,160,330,'#5F7FB5','#46639A',4,11,1); tw(520,130,600,'#8A4F8A','#6B3A6E',3,7); tw(670,150,420,'#3F6F9A','#2C5478',4,10); tw(840,150,580,'#B4553F','#8A3F2E',4,7)
    a.rect(0,890,W,30,'#6B7A9A'); waves(a,915,('#5A6FB0','#7F8FC8','#5A6FB0','#46599A','#36467F'),66,9,300); a.poly([(300,1060),(720,1060),(680,1130),(340,1130)],'#F6A623'); a.rect(360,1000,300,62,'#FFFFFF'); [a.rect(375+i*56,1014,40,34,'#7EC3EA') for i in range(5)]; a.rect(400,950,220,52,'#FFD166'); [a.poly([(x,y),(x+80,y),(x+60,y+16),(x+20,y+16)],'#FFD9A0') for x,y in((100,960),(800,970),(160,1090),(780,1110),(300,1190),(600,1200))]
pic('skyline','cities',3,'Skyscrapers at dusk|Ουρανοξύστες το σούρουπο|Wolkenkratzer am Abend|Gratte-ciel au crépuscule|Rascacielos al anochecer|Grattacieli al crepuscolo|Arranha-céus ao anoitecer|Wolkenkrabbers in de avond',P_(newyork))
def street(a,cols,sk='day',st=('gable','hip','steep','gable')):
    sky(a,sk,460); a.cloud(220,120,.9) if sk!='night' else (moon(a,800,140,75),stars(a,4,6,300,av=[(800,140,125)])); a.cloud(760,170,.8) if sk!='night' else 0
    ws=(230,250,240,250); x=10
    for i,(c,r,d) in enumerate(cols): house(a,x,960,ws[i]-14,(420,520,460,400)[i],c,r,door=d,win=('#BFE3F2','#FFE9A8')[sk=='night'],cols=2,rows=2,style=st[i]); x+=ws[i]
    a.rect(0,955,W,50,'#D0D6DE'); a.rect(0,1000,W,250,'#8A94A4'); [a.rect(40+i*250,1110,140,26,'#FFFFFF') for i in range(4)]
    for u in(125,370,620,870): a.rect(u-9,860,18,100,'#7A4A2E'); a.el(u,820,54,62,'#4F9E58'); a.el(u-14,804,26,28,'#8CCB74')
def car(a,x,y,k,c,d,s=1):
    P=lambda *q:[(x+s*u*k,y+v*k) for u,v in q]
    a.curve(P((-120,-60),(-80,-125),(50,-125),(105,-60)),c); a.poly(P((-92,-64),(-62,-108),(-16,-108),(-16,-64)),'#BFE3F2'); a.poly(P((2,-64),(2,-108),(42,-108),(80,-64)),'#BFE3F2'); a.rr(x-190*k,y-66*k,380*k,76*k,28*k,c); a.rect(x-190*k,y-30*k,380*k,17*max(k,1),d)
    for u in(-105,105): a.el(x+u*k,y+8*k,46*k,46*k,'#2B2F3A'); a.el(x+u*k,y+8*k,23*k,23*k,'#C9CFD6')
    a.el(x+s*172*k,y-42*k,16*k,16*k,'#FFE9A8')
pic('street','cities',2,'Colorful street|Πολύχρωμη γειτονιά|Bunte Straße|Rue colorée|Calle de colores|Strada colorata|Rua colorida|Kleurige straat',P_(lambda a:(street(a,(('#F2788C','#8F3F5A','#2F6DA8'),('#7EC3EA','#2F5F8A','#E4672A'),('#FFD166','#B4553F','#2C6E49'),('#8FD0A8','#3E7A5C','#C8433A'))),car(a,300,1190,1.1,'#E4473A','#FFFFFF'),car(a,750,1080,.85,'#2F9C95','#BFE8E0',-1))))
pic('nightstreet','cities',2,'Night neighborhood|Η γειτονιά τη νύχτα|Nacht in der Straße|Quartier la nuit|Barrio de noche|Quartiere di notte|Bairro à noite|Buurt in de nacht',P_(lambda a:(street(a,(('#5E6FB0','#2B3B78','#E4672A'),('#8A62A8','#4F3A78','#FFD166'),('#4F8F9A','#2A5A66','#C8433A'),('#B4607A','#6B2F4A','#5B9BD5')),'night',('steep','gable','hip','steep')),car(a,500,1170,1.2,'#F6A623','#FFE9A8'))))
pic('harbor','cities',2,'Little harbor|Το λιμανάκι|Kleiner Hafen|Le petit port|El puertecito|Il porticciolo|O portinho|Het haventje',P_(lambda a:(sky(a,'day',430),a.cloud(240,130,1),sun(a,830,150,72),a.wave(430,24,820,.2,'#7FB08A',800),[house(a,x,720,w,h,c,r,cols=2,rows=1,style=s,chim=False) for x,w,h,c,r,s in((10,150,230,'#FFD9A0','#C8553D','hip'),(175,140,190,'#F2A0B5','#B8476F','gable'),(330,160,250,'#FFFFFF','#2F6DA8','flat'),(505,140,200,'#A9DDD6','#2F7F78','gable'),(660,150,240,'#FFE9A8','#C8553D','hip'),(825,160,200,'#D3C3F2','#6F4FB0','gable'))],a.rect(0,715,W,56,'#C9BBA8'),[a.rect(60+i*180,730,30,90,'#8A6B52') for i in range(6)],waves(a,765,('#4FA9C4','#7CC4DE','#4FA9C4','#2F86A8'),120,10,320),boat(a,240,960,.85,'#2F6DA8','#FFFFFF','#E4473A'),boat(a,740,1000,.9,'#C8433A','#FFD166','#FFFFFF'),boat(a,480,1140,.75,'#2F9C95','#FFFFFF','#F2A0B5'),gulls(a,((420,240,.9),(560,170,.8))))))
