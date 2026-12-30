"""Pictures 341 to 440, second part: flowers and landscapes."""
PACK[0]=4
GR=('#6DB35F','#3E8E50')
def lvall(a):
    a.rect(0,0,W,H,'#DDF0E4'); a.el(500,560,440,440,'#F3FAF1'); a.leaf(520,1220,980,170,-112,*GR,.45); a.leaf(480,1230,900,160,-66,*GR,.45); P=smooth([(500,1220),(480,800),(520,420),(700,230),(830,260)])[:57]; stem(a,P,26,'#8CCB74')
    for i,(x,y,u,v) in enumerate(((496,560,330,560),(520,420,360,360),(590,300,470,190),(690,232,650,420),(800,245,800,440),(505,680,650,650))): stem(a,[(x,y),(u,v)],20,'#8CCB74'); a.curve([(u-20,v-6),(u+20,v-6),(u+56,v+50),(u+66,v+100),(u+32,v+88),(u,v+112),(u-32,v+88),(u-66,v+100),(u-56,v+50)],'#FFFFFF')
flw('lilyofvalley',1,'Lily of the valley|Μιγκέ|Maiglöckchen|Muguet|Lirio de los valles|Mughetto|Lírio-do-vale|Lelietje-van-dalen',lvall,9.5)
def snowd(a):
    sky(a,'dawn',640); a.wave(620,24,780,.2,'#D3E2F2'); a.wave(860,18,620,.6,'#FFFFFF')
    for x,y,s in((230,430,1),(500,300,1),(770,460,-1)):
        [a.leaf(x-s*50,1100,430,40,t,*GR) for t in(-108,-72)]; stem(a,smooth([(x-s*50,1100),(x-s*60,y+200),(x-s*10,y),(x+s*60,y+60)])[:43],26,'#6DB35F'); u=x+s*66; [a.curve(mir(s2,((u-500+4,y+80),(u-500+80,y+170),(u-500+88,y+290),(u-500+40,y+250))) if 0 else [(u,y+80),(u+s2*80,y+160),(u+s2*92,y+290),(u+s2*36,y+250)],'#EEF3FA') for s2 in(1,-1)]; a.curve([(u-26,y+90),(u+26,y+90),(u+46,y+210),(u,y+300),(u-46,y+210)],'#FFFFFF'); a.el(u,y+82,34,30,'#8CCB74')
    [a.curve([(x-120,1130),(x-60,1080),(x+60,1080),(x+120,1130),(x,1170)],'#EAF2FA') for x in(180,450,820)]
flw('snowdrops',1,'Snowdrops|Γάλανθοι|Schneeglöckchen|Perce-neige|Campanillas de invierno|Bucaneve|Galantos|Sneeuwklokjes',snowd,9.5)
def daff(a):
    ground(a,'meadow')
    for x,y,R in((270,420,150),(720,330,155),(500,690,165)):
        stem(a,[(x,y),(x,1260)],26,'#4F9E58'); [a.leaf(x,1240,420,40,t,*GR) for t in(-104,-76)]
    for x,y,R in((270,420,150),(720,330,155),(500,690,165)): ring(a,x,y,6,R,R*.36,('#FFE08A','#FFD23F'),0,.55); star(a,x,y,R*.52,'#F6A623',12,.82); a.el(x,y,R*.3,R*.3,'#E4672A')
flw('daffodils',1,'Daffodils|Νάρκισσοι|Narzissen|Jonquilles|Narcisos|Narcisi|Narcisos|Narcissen',daff,9.5)
def pansy(a,x,y,R,c):
    A_,B,C,D=c; [a.el(x+s*R*.42,y-R*.46,R*.52,R*.52,A_) for s in(1,-1)]; [a.el(x+s*R*.56,y+R*.12,R*.46,R*.44,B) for s in(1,-1)]; a.el(x,y+R*.5,R*.56,R*.5,C); [a.curve([(x+s*R*.1,y+R*.1),(x+s*R*.62,y-R*.04),(x+s*R*.66,y+R*.24)],D) for s in(1,-1)]; a.curve([(x-R*.12,y+R*.24),(x+R*.12,y+R*.24),(x+R*.34,y+R*.72),(x,y+R*.62),(x-R*.34,y+R*.72)],D); a.el(x,y+R*.14,R*.13,R*.13,'#FFE08A')
flw('pansies',1,'Pansies|Πανσέδες|Stiefmütterchen|Pensées|Pensamientos|Viole del pensiero|Amores-perfeitos|Viooltjes',lambda a:(a.rect(0,0,W,H,'#EAF3E0'),[a.leaf(x,y,220,60,t,*GR) for x,y,t in((280,300,150),(720,330,20),(300,980,160),(740,960,-20),(500,650,90),(500,640,-90))],pansy(a,280,300,220,('#8A62C8','#B99CE8','#FFD166','#4A2F7A')),pansy(a,740,360,215,('#FFD166','#FFE9A8','#F6A623','#7A3B2A')),pansy(a,280,860,215,('#C8433A','#F2A0B5','#FFE3EA','#6B1F2F')),pansy(a,730,930,225,('#5B8FD0','#9CC7F5','#FFFFFF','#2F3F7A'))),10)
def strel(a):
    ground(a,'jungle'); [a.leaf(500,1260,L,90,t,*GR,.55) for t,L in((-150,560),(-30,560),(-118,760),(-62,760))]
    for x,y,s in((360,560,-1),(650,430,1)):
        X=lambda u:x+s*u; stem(a,arc(x-s*20,y+50,500+s*20,1260,s*40),30,'#4F9E58'); [a.poly([(X(20),y+10),(X(u-24),y-v*.5),(X(u),y-v),(X(u+30),y-v*.45),(X(70),y+10)],c) for u,v,c in((-60,260,'#F6872B'),(40,300,'#F6A623'),(140,260,'#F6872B'),(220,170,'#F6A623'))]; a.poly([(X(40),y),(X(230),y-90),(X(330),y-120),(X(250),y-50),(X(90),y+20)],'#3F5FC0'); a.curve([(X(-70),y+40),(X(40),y-20),(X(200),y-6),(X(330),y+20),(X(180),y+56),(X(20),y+80)],'#6DB35F'); a.curve([(X(20),y+6),(X(180),y+4),(X(310),y+18),(X(170),y+30)],'#C8476B')
flw('paradise',2,'Bird of paradise|Στρελίτσια|Paradiesvogelblume|Oiseau de paradis|Ave del paraíso|Uccello del paradiso|Ave-do-paraíso|Paradijsvogelbloem',strel)
def bonsai(a):
    room(a,'circle','#F6E3CF','#FBF1E6','#7A4A2E','#FFFFFF',1010); T='#7A5040'; stem(a,smooth([(540,900),(470,760),(560,640),(470,520),(520,400)])[:57],66,T); stem(a,smooth([(550,650),(680,600),(740,520)])[:29],36,T); stem(a,smooth([(480,560),(350,520),(290,440)])[:29],34,T)
    for x,y,k in((500,330,1.25),(760,470,1),(260,400,1)): [a.el(x+u*k,y+v*k,r*k,r*.72*k,c) for u,v,r,c in((-110,20,80,'#3E8E50'),(110,20,80,'#3E8E50'),(0,30,92,'#4F9E58'),(-50,-40,82,'#6DB35F'),(56,-36,80,'#8CCB74'))]
    a.wave(1,1,1,0,'#fff') if 0 else None; a.poly([(250,890),(750,890),(700,1010),(300,1010)],'#2F6D9C'); a.rect(230,870,540,40,'#1F5078'); [a.rect(x,1005,60,30,'#1F5078') for x in(320,620)]; a.curve([(270,872),(400,840),(560,836),(720,872)],'#8CB36B'); [a.el(x,1160,r,r*.6,c) for x,r,c in((200,60,'#A9B4C4'),(330,40,'#C9D3DB'),(800,56,'#A9B4C4'))]; [a.poly([(x,948-24),(x+24,948),(x,972),(x-24,948)],'#F6C95C') for x in(380,460,540,620)]
flw('bonsai',2,'Bonsai|Μπονσάι|Bonsai|Bonsaï|Bonsái|Bonsai|Bonsai|Bonsai',bonsai)
def flmoon(a):
    a.rect(0,0,W,H,'#2B2F6A'); stars(a,131,12,1180,k=30,av=[(470,620,460)]); a.poly([(500+430*cos(rad_(t)),620+430*sin(rad_(t))) for t in range(50,311,6)]+[(640+330*cos(rad_(t)),600+330*sin(rad_(t))) for t in range(292,67,-6)],'#FFE9A8')
    for t,k,R,c in((62,'five',66,PI),(90,'daisy',84,WD),(118,'dahlia',96,PK),(150,'five',100,PU),(182,'rose',112,PI),(214,'five',96,YE),(244,'daisy',90,WD),(272,'dahlia',78,PU),(298,'five',60,PI)): x,y=500+372*cos(rad_(t)),620+372*sin(rad_(t)); a.leaf(x,y,R*1.55,30,t,*GR); a.leaf(x,y,R*1.5,28,t+150,*GR); bloom(a,k,x,y,R,c)
    [stem(a,[(x,250+0*i),(x,y)],17,'#FFFFFF') or star(a,x,y+40,52,'#FFD23F',5,.5) for i,(x,y) in enumerate(((620,480),(740,600)))]
flw('flowermoon',2,'Flower moon|Φεγγάρι με λουλούδια|Blumenmond|Lune fleurie|Luna de flores|Luna fiorita|Lua florida|Bloemenmaan',flmoon)
flw('wateringcan',2,'Watering can bouquet|Ποτιστήρι με λουλούδια|Gießkannenstrauß|Arrosoir fleuri|Regadera con flores|Annaffiatoio fiorito|Regador com flores|Gieter met bloemen',lambda a:(ground(a,'meadow'),[stem(a,[(500,700),(x,y)],20,'#4F9E58') for x,y in((300,330),(500,220),(700,330))],[a.leaf(500,690,330,54,t,*GR) for t in(-160,-125,-55,-20)],bloom(a,'five',300,330,135,PU),bloom(a,'five',700,330,135,PI),bloom(a,'daisy',500,220,140,WD),bloom(a,'dahlia',400,500,125,YE[:1]+YE[1:]),bloom(a,'dahlia',610,500,125,PK),stem(a,smooth([(680,760),(880,720),(880,980),(700,1000)])[:43],36,'#2F7F9C'),a.poly([(340,860),(130,700),(170,660),(360,770)],'#5FAFCF'),a.poly([(60,690),(170,590),(220,650),(110,750)],'#2F7F9C'),a.poly([(320,690),(700,690),(740,1080),(280,1080)],'#7CC4DE'),a.rect(300,670,420,44,'#2F7F9C'),a.rect(292,960,436,40,'#2F7F9C'),heart(a,510,850,1.4,'#FFFFFF')))
def carn(a,x,y,R,c):
    a.curve([(x-R*.3,y+R*.3),(x+R*.3,y+R*.3),(x+R*.2,y+R*1.05),(x-R*.2,y+R*1.05)],'#6DB35F'); [a.poly([(x,y+R*.5)]+[(x+R*k*(1 if i%2 else .84)*cos(rad_(-180+i*18+q)),y+R*k*.9*(1 if i%2 else .84)*sin(rad_(-180+i*18+q))+R*.1*(1-k)) for i in range(11)],col) for k,q,col in((1,0,c[0]),(.72,0,c[1]),(.45,0,c[2]))]
flw('carnations',2,'Carnations|Γαρίφαλα|Nelken|Œillets|Claveles|Garofani|Cravos|Anjers',lambda a:(room(a,'diamonds','#FFF1DC','#FBE3C0','#2F6D7A','#FFFFFF',1010),[stem(a,[(500,900),(x,y+100)],20,'#4F9E58') for x,y in((250,330),(500,230),(750,330),(370,520),(630,520))],[a.leaf(500,860,300,26,t,*GR) for t in(-150,-120,-60,-30)],carn(a,250,330,130,PK),carn(a,750,330,130,('#F6A623','#FFD166','#FFF1C2')),carn(a,500,230,135,('#E88FA8','#FBD0DA','#FFFFFF')),carn(a,370,520,125,('#F2A0B5','#FFD3DE','#FFFFFF')),carn(a,630,520,125,PK),vessel(a,'urn',500,770,.9,'#2F9C95','#1F6F74','#FFF1D6')))
def wist(a):
    sky(a,'rose',900); a.wave(940,20,760,.2,'#A9D77F'); a.wave(1080,16,640,.6,'#7FBF68'); stem(a,smooth([(900,1260),(880,900),(940,600),(820,330),(500,220),(120,260),(-60,200)])[:85],46,'#7A5040'); [a.leaf(x,y,130,34,t,*GR) for x,y,t in((120,240,-60),(260,230,-120),(420,220,-70),(580,230,-110),(730,270,-60),(860,400,-20))]
    for x,y,n,c in((130,270,8,('#8A62C8','#C3B2EE')),(330,250,10,('#A97FD0','#E3D0F2')),(530,250,8,('#8A62C8','#C3B2EE')),(710,300,9,('#A97FD0','#E3D0F2'))):
        for j in range(n): w=(3 if j<n*.45 else 2 if j<n*.8 else 1); [a.el(x+(q-(w-1)/2)*54,y+j*58,34,36,c[(q+j)%2]) for q in range(w)]
    a.rect(200,1080,360,30,'#A9683C'); [a.rect(x,1110,30,80,'#7A4A2E') for x in(230,500)]; a.rect(200,1000,360,26,'#A9683C'); [a.rect(x,1000,26,84,'#7A4A2E') for x in(216,518)]
flw('wisteria',3,'Wisteria|Γλυσίνα|Blauregen|Glycine|Glicinia|Glicine|Glicínia|Blauweregen',wist)
def wrapped(a):
    a.rect(0,0,W,H,'#D9E8F5'); a.el(500,480,440,430,'#EDF5FB'); a.poly([(170,560),(500,760),(830,560),(640,1040),(700,1220),(300,1220),(360,1040)],'#D9A05A'); [a.leaf(500,620,L,48,t,*GR) for t,L in((-172,400),(-140,440),(-110,470),(-70,470),(-40,440),(-8,400))]
    [bloom(a,k,x,y,R,c) for k,x,y,R,c in(('rose',270,360,110,PK),('lily',500,220,130,('#F6B26B','#FFE0B8','#FFE08A','#C9722B')),('rose',730,360,110,WH),('dahlia',390,470,105,PU),('dahlia',620,470,105,YE),('five',210,510,80,PI),('five',790,510,80,PI),('daisy',500,360,85,WD),('rose',500,600,110,PI))]
    a.poly([(150,570),(330,600),(500,800),(420,1010),(350,1040)],'#E8BC7E'); a.poly([(850,570),(670,600),(500,800),(580,1010),(650,1040)],'#F2CF9C'); a.poly([(350,1040),(500,800),(650,1040)],'#E8BC7E'); [a.curve([(500,1050),(500+s*70,980),(500+s*170,980),(500+s*170,1080),(500+s*70,1100)],'#E4405F') or a.poly([(500+s*10,1070),(500+s*60,1080),(500+s*100,1210),(500+s*50,1190)],'#C42848') for s in(1,-1)]; a.el(500,1050,38,36,'#F2788C')
flw('wrappedbouquet',3,'Gift bouquet|Μπουκέτο δώρο|Geschenkstrauß|Bouquet cadeau|Ramo de regalo|Bouquet in regalo|Ramo de presente|Cadeauboeket',wrapped)
def flumb(a):
    a.rect(0,0,W,H,'#CFE6F5'); [a.curve([(x,y-26),(x+14,y+8),(x,y+22),(x-14,y+8)],'#8CBFE3') for x,y in((90,110),(270,170),(480,90),(700,150),(910,90),(110,420),(890,440))]; stem(a,smooth([(500,300),(500,900),(500,1120),(590,1170),(650,1090)])[:57],30,'#7A4A2E')
    n=6; T=lambda i:(500+(-1+2*i/n)*420,600+(0 if 0<i<n else 20)); [a.poly([(500,220)]+[(500+(T(i)[0]-500)*sin(pi/2*q/8),220+(T(i)[1]-220)*(1-cos(pi/2*q/8))) for q in range(9)]+[((T(i)[0]+T(i+1)[0])/2,570)]+[(500+(T(i+1)[0]-500)*sin(pi/2*q/8),220+(T(i+1)[1]-220)*(1-cos(pi/2*q/8))) for q in range(8,0,-1)],('#F2788C','#FFE3EA')[i%2]) for i in range(n)]
    [bloom(a,k,x,y,R,c) for k,x,y,R,c in(('five',500,210,72,YE),('daisy',250,420,74,WD),('five',400,360,64,PU),('five',600,360,64,PU),('daisy',750,420,74,WD),('five',500,480,68,PI),('five',170,560,56,YE),('five',830,560,56,YE),('five',350,540,58,PI),('five',650,540,58,PI))]; [a.leaf(x,y,130,32,t,*GR) for x,y,t in((490,800,-150),(510,860,-30))]; [bloom(a,'five',x,y,60,c) for x,y,c in((200,900,PI),(800,960,YE),(280,1130,PU))]
flw('flowerumbrella',2,'Flower umbrella|Ομπρέλα με λουλούδια|Blumenschirm|Parapluie fleuri|Paraguas de flores|Ombrello fiorito|Guarda-chuva florido|Bloemenparaplu',flumb)
flw('passionflower',3,'Passion flower|Πασιφλόρα|Passionsblume|Passiflore|Pasionaria|Passiflora|Maracujá em flor|Passiebloem',lambda a:(a.rect(0,0,W,H,'#DCEBD0'),[a.leaf(500,600,600,100,t,*GR) for t in(35,145,-35,-145,90,-90)],ring(a,500,600,10,430,100,('#EFE6FA','#D3C3F2'),0,.6),rosette(a,500,600,[('t',36,215,300,('#6F4FB0','#FFFFFF')),('d',222,'#FFFFFF'),('t',24,140,212,('#C8476B','#8A62C8')),('d',142,'#DDF0B8')]),[a.leaf(500,600,150,28,t,'#F6C95C','#D9A431',.8) for t in(18,90,162,234,306)],[a.leaf(500,600,110,24,t,'#8F2F6A','#C8476B',.85) for t in(-30,90,210)] if 0 else None,a.el(500,600,46,46,'#6DB35F'),[a.el(500+66*cos(rad_(t)),600+66*sin(rad_(t)),21,21,'#8F2F6A') for t in(-90,30,150)]))
def flhat(a):
    room(a,'stripes','#E3F0EA','#CFE3DA','#C98A55','#FFFFFF',960); a.rect(486,700,28,420,'#7A4A2E'); a.el(500,1130,150,36,'#5A3A2A'); a.el(500,720,430,130,'#F2D08A'); a.el(500,700,340,88,'#E3B75E'); a.curve([(270,690),(290,420),(380,300),(500,270),(620,300),(710,420),(730,690),(500,740)],'#F2D08A'); [a.poly([(x,300+abs(x-500)*.35),(x+22,300+abs(x-500)*.35),(x+22+(x-500)*.12,560),(x+(x-500)*.12,560)],'#E3B75E') for x in(330,430,548,648)]; a.curve([(268,610),(500,670),(732,610),(735,690),(500,750),(265,690)],'#C8476B')
    [a.leaf(x,y,120,32,t,*GR) for x,y,t in((250,640,170),(750,640,10),(380,600,-140),(620,600,-40))]; [bloom(a,k,x,y,R,c) for k,x,y,R,c in(('five',300,650,76,YE),('daisy',420,690,78,WD),('rose',550,680,92,PI),('five',690,650,78,PU))]; stem(a,arc(720,760,860,1080,40),36,'#C8476B')
flw('flowerhat',3,'Hat with flowers|Καπέλο με λουλούδια|Hut mit Blumen|Chapeau fleuri|Sombrero con flores|Cappello con fiori|Chapéu com flores|Hoed met bloemen',flhat)
# ---- landscapes
def stoneh(a):
    sky(a,'gold',760); sun(a,500,520,130,'#F6872B'); a.wave(760,20,820,.2,'#8CB36B'); a.wave(1000,16,640,.6,'#6D9A4F')
    for x,w,h,c in((70,100,330,'#8A94A4'),(250,95,320,'#7A8596'),(655,95,320,'#8A94A4'),(830,100,330,'#7A8596')): a.poly([(x,880),(x+w,880),(x+w-12,880-h),(x+10,880-h)],c)
    a.poly([(50,560),(370,556),(376,490),(60,484)],'#A9B4C4'); a.poly([(630,560),(960,562),(950,486),(640,492)],'#A9B4C4'); [a.poly([(x,1080),(x+110,1080),(x+90,900),(x+20,890)],c) for x,c in((400,'#8A94A4'),(560,'#7A8596'))]; [a.el(x,1160,60,34,'#A9B4C4') for x in(180,820)]
lan('stonecircle',1,'Stone circle at sunset|Πέτρινος κύκλος στο ηλιοβασίλεμα|Steinkreis bei Sonnenuntergang|Cercle de pierres au couchant|Círculo de piedras al atardecer|Cerchio di pietre al tramonto|Círculo de pedras ao pôr do sol|Steencirkel bij zonsondergang',stoneh,9.5)
def moai(a):
    sky(a,'mint',620); a.cloud(200,140,1); waves(a,600,('#4FA9C4','#3E94BC'),80,10,330); a.wave(760,24,780,.2,'#A9C46B'); a.wave(1080,14,640,.5,'#8CB36B')
    for x,y,k,c,d in((210,1050,.9,'#9A93A0','#7A7382'),(790,1060,.92,'#9A93A0','#7A7382'),(500,1120,1.2,'#B0A8B4','#8A8292')): P=lambda *q:[(x+u*k,y+v*k) for u,v in q]; a.poly(P((-140,0),(-120,-260),(-100,-300),(-110,-560),(-70,-620),(70,-620),(110,-560),(100,-300),(120,-260),(140,0)),c); a.poly(P((-104,-500),(104,-500),(96,-450),(-96,-450)),d); a.poly(P((-24,-452),(24,-452),(46,-300),(-46,-300)),d); a.poly(P((-60,-262),(60,-262),(50,-226),(-50,-226)),d); [a.poly(P((s*110,-470),(s*146,-450),(s*140,-300),(s*104,-300)),d) for s in(1,-1)]
lan('moai',1,'Stone statues, Easter Island|Αγάλματα στο Νησί του Πάσχα|Steinfiguren der Osterinsel|Statues de l’île de Pâques|Moáis de la Isla de Pascua|Statue dell’Isola di Pasqua|Estátuas da Ilha de Páscoa|Beelden op Paaseiland',moai,9.5)
def halong(a):
    sky(a,'dawn',620); sun(a,500,300,85); waves(a,610,('#8CCDD8','#6DB8C8','#4FA0B8','#3E8AA6'),130,10,340)
    for P,c,d in(([(20,760),(40,420),(130,260),(230,300),(280,520),(300,760)],'#5B9A6B','#7FBF7A'),([(700,740),(730,380),(830,220),(930,300),(990,520),(1010,740)],'#4F8F60','#7FBF7A'),([(380,650),(400,480),(470,400),(560,430),(600,540),(610,650)],'#7FAE8E','#A9CFA8')): a.curve(P,c); x=sum(p[0] for p in P)/6; y=min(p[1] for p in P); a.curve([(x-60,y+70),(x,y+30),(x+60,y+80),(x+30,y+170),(x-40,y+160)],d)
    a.curve([(330,980),(700,980),(760,930),(700,1060),(400,1060),(300,930)],'#7A4326'); [a.curve([(x,960),(x-10,760),(x+20,h),(x+130*k,h+60),(x+150*k,800),(x+120*k,960)],'#E4672A') for x,h,k in((370,640,1),(540,580,1.05))]; [a.rect(x-10,h-20,22,340+0*h,'#5A3018') for x,h in()]; [stem(a,[(x,yy),(x+145,yy)],19,'#B8451A') for x in(368,540) for yy in(760,870)]
lan('limestonebay',1,'Bay of green islands|Κόλπος με πράσινα νησιά|Bucht der grünen Inseln|Baie aux îles vertes|Bahía de islas verdes|Baia delle isole verdi|Baía das ilhas verdes|Baai met groene eilanden',halong,9.5)
def baob(a):
    sky(a,'gold',820); sun(a,200,330,100,'#E4672A'); a.wave(820,14,760,.2,'#C9964F'); a.wave(1000,16,640,.6,'#A9743A')
    for x,y,k in((680,1000,1.25),(260,940,.8),(930,920,.6)):
        P=lambda *q:[(x+u*k,y+v*k) for u,v in q]; a.curve(P((-110,0),(-80,-200),(-90,-400),(-40,-470),(40,-470),(90,-400),(80,-200),(110,0)),'#A9755A'); [stem(a,[(x+u*k,y-440*k),(x+v*k,y-h*k)],max(20,30*k),'#A9755A') for u,v,h in((-50,-190,560),(-20,-70,620),(20,80,620),(50,190,560))]; [a.el(x+v*k,y-h*k,84*k,46*k,c) for v,h,c in((-200,580,'#5B8A4B'),(-75,650,'#7CA05C'),(85,650,'#5B8A4B'),(200,580,'#7CA05C'))]; [a.curve(P((u,-60),(u+14,-300),(u+30,-300),(u+30,-60)),'#8A5A44') for u in((-50,20) if k>.7 else (-10,))]
    [grass(a,x,1265,180,'#D9B45A','#A9823A') for x in(100,420,860)]
lan('baobabs',2,'Baobab trees|Μπαομπάμπ|Affenbrotbäume|Baobabs|Baobabs|Baobab|Embondeiros|Baobabs',baob)
def fjord(a):
    sky(a,'day',420); a.cloud(480,130,1); a.poly([(300,560),(500,300),(700,560)],'#A9BAD9'); a.poly([(500,300),(566,386),(520,370),(480,400),(440,378)],'#FFFFFF'); [a.poly(p,c) for p,c in(([(-10,740),(-10,160),(140,220),(300,480),(430,740)],'#5F8A7A'),([(-10,740),(-10,160),(60,190),(100,480),(230,740)],'#4A7264'),([(1010,740),(1010,120),(880,200),(720,460),(570,740)],'#6D9A80'),([(1010,740),(1010,120),(930,170),(900,480),(780,740)],'#54806A'),([(-10,160),(140,220),(180,285),(110,270),(70,320),(-10,290)],'#FFFFFF'),([(1010,120),(880,200),(830,284),(900,262),(950,310),(1010,270)],'#FFFFFF'))]; waves(a,700,('#5FAFCF','#4A94B8','#3A7FA5'),120,9,340)
    a.rect(0,1090,W,180,'#8CB36B'); a.poly([(0,1090),(1000,1090),(1000,1060),(600,1040),(0,1064)],'#A9C97F'); [house(a,x,1100,w,96,c,'#33465E',cols=2,rows=0,chim=False) for x,w,c in((60,150,'#C8433A'),(260,140,'#F6C95C'),(600,150,'#C8433A'),(800,140,'#FFFFFF'))]; boat(a,470,860,.75,'#E4473A'); a.poly([(420,1100),(560,1100),(620,1260),(380,1260)],'#A98768')
lan('fjord',2,'Village by the fjord|Χωριό στο φιόρδ|Dorf am Fjord|Village au bord du fjord|Pueblo junto al fiordo|Villaggio sul fiordo|Aldeia no fiorde|Dorp aan het fjord',fjord)
def tea(a):
    sky(a,'mint',420); a.poly([(-20,480),(240,220),(480,440),(720,200),(1020,480)],'#8FB8A8'); cs=('#8CCB74','#5BAA57','#A9D77F','#4F9E58')
    for i in range(9): a.wave(420+i*92,34-i*2,860-i*30,.15+i*.23,cs[i%4])
    for i,(x,y) in enumerate(((200,520),(420,560),(700,500),(880,620),(120,760),(350,800),(640,740),(820,900),(180,980),(520,960),(700,1120),(330,1160))): [a.el(x+u,y+v,44,34,c) for u,v,c in((-40,8,'#3E8E50'),(40,8,'#3E8E50'),(0,-14,'#6DB35F'))]
    a.curve([(420,1090),(440,930),(500,890),(560,930),(580,1090)],'#C8476B'); a.el(500,850,52,54,'#D9A07A'); a.poly([(390,850),(500,750),(610,850)],'#F2D08A'); a.poly([(400,960),(330,1070),(460,1070)],'#A9683C') if 0 else None; vessel(a,'basket',620,980,.5,'#C98A4B','#8A5232','#E8C27A'); [a.leaf(620,980,90,28,t,*GR) for t in(-140,-90,-40)]; stem(a,arc(550,960,600,1000,20),28,'#D9A07A')
lan('teahills',3,'Tea hills|Λόφοι με τσάι|Teehügel|Collines de thé|Colinas de té|Colline del tè|Colinas de chá|Theeheuvels',tea)
def sunfld(a):
    sky(a,'day',480); sun(a,820,170,80); a.cloud(260,160,1.1); a.wave(480,20,780,.2,'#B5DE93'); house(a,140,520,170,100,'#FFFFFF','#C8433A',cols=2,rows=0); [pop_tree(a,x,540,.9) for x in(420,900)]; a.wave(560,14,700,.5,'#6DB35F')
    for y,R,L in((640,62,(90,260,430,600,770,940)),(800,84,(20,230,440,660,880)),(1010,118,(140,420,700,970))):
        for x in L: stem(a,[(x,y),(x,y+R*2)],20,'#3E8E50'); [a.leaf(x,y+R*1.7,R*1.2,R*.3,t,*GR) for t in(-150,-30)]; bloom(a,'sun',x,y,R,SU)
lan('sunflowerfield',3,'Sunflower field|Χωράφι με ηλιοτρόπια|Sonnenblumenfeld|Champ de tournesols|Campo de girasoles|Campo di girasoli|Campo de girassóis|Zonnebloemenveld',sunfld)
def hillh(a):
    sky(a,'rose',520); sun(a,800,200,75); a.curve([(-60,1300),(-40,700),(160,460),(500,360),(840,460),(1040,700),(1060,1300)],'#8CCB74'); a.curve([(-60,1300),(-60,960),(200,900),(500,930),(800,900),(1060,960),(1060,1300)],'#6DB35F'); a.el(500,740,215,215,'#A98768'); a.el(500,740,175,175,'#2F9C95'); [a.rect(500+u-9,570,18,340,'#1F7F78') for u in(-90,0,90)]; a.el(500,740,30,30,'#F6C95C'); [a.el(x,700,86,86,'#A98768') or a.el(x,700,62,62,'#FFE9A8') or a.rect(x-9,640,18,120,'#A98768') or a.rect(x-60,691,120,18,'#A98768') for x in(170,830)]
    a.rect(620,300,70,120,'#B4553F'); a.rect(606,280,98,30,'#FFFFFF'); a.curve([(410,930),(590,930),(660,1080),(760,1300),(240,1300),(340,1080)],'#E8D9BC'); tree(a,200,470,.75); [bloom(a,k,x,y,R,c) for k,x,y,R,c in(('five',120,980,64,PI),('daisy',250,1080,70,WD),('five',750,1080,64,YE),('daisy',890,980,70,WD),('five',110,1160,60,PU),('five',890,1160,60,PI))]
lan('hillhouse',2,'House in the hill|Σπιτάκι μέσα στον λόφο|Haus im Hügel|Maison dans la colline|Casa en la colina|Casa nella collina|Casa na colina|Huisje in de heuvel',hillh)
def treel(a):
    a.rect(0,0,W,H,'#FFF1DC'); rosette(a,500,560,[('d',470,'#2F6D7A'),('d',440,'#BFE3E0')]); T='#8A5232'; a.curve([(430,1010),(460,760),(440,620),(560,620),(540,760),(570,1010),(680,1090),(500,1060),(320,1090)],T)
    for s in(1,-1):
        for p in([(500+s*30,680),(500+s*160,560),(500+s*150,430),(500+s*230,360)],[(500+s*30,720),(500+s*230,660),(500+s*330,560),(500+s*320,460)],[(500+s*20,640),(500+s*60,480),(500+s*30,330),(500+s*110,230)]): stem(a,smooth(p)[:43],30,T)
    C=(('#6DB35F','#3E8E50'),('#F6A623','#D9822B'),('#2F9C95','#1F6F74'),('#E4574F','#B4303A'))
    for i,(x,y,t) in enumerate(((730,360,-30),(690,430,30),(640,470,150),(640,330,-100),(820,460,-60),(840,570,30),(780,620,60),(700,630,100),(610,230,-40),(590,330,10),(530,360,150),(600,190,-110))):
        for s in(1,-1): a.leaf(500+s*(x-500),y,104,32,t if s>0 else 180-t,*C[(i+(s>0))%4])
    a.leaf(500,330,130,38,-90,*C[1]); [a.el(500+s*u,v,24,24,'#E4405F') for s in(1,-1) for u,v in((380,440),(180,300),(260,520))]; [bfly(a,x,1160,.8,'#F2788C','#FFD166') for x in(170,830)]
lan('treeoflife',3,'Tree of life|Δέντρο της ζωής|Lebensbaum|Arbre de vie|Árbol de la vida|Albero della vita|Árvore da vida|Levensboom',treel)
def bamboo(a):
    a.rect(0,0,W,H,'#DDF0D3'); a.el(500,500,360,360,'#F6FBE8')
    for x,w,o,c,d in((70,86,0,'#6DB35F','#8CCB74'),(230,70,90,'#8CCB74','#A9DD8F'),(770,72,40,'#8CCB74','#A9DD8F'),(910,90,130,'#6DB35F','#8CCB74')):
        for j in range(-1,6): y=j*240+o; a.rr(x-w/2,y,w,232,16,(c,d)[j%2])
    a.wave(1090,16,640,.3,'#8CB36B'); [a.leaf(x,y,210,38,t,*GR) for x,y,t in((230,330,20),(230,330,60),(770,420,160),(770,420,120),(70,700,-20),(910,740,200),(70,700,20),(910,740,160))]; critter(a,'#FFFFFF','#33363F','#FFFFFF',ear='round',muz='short',hw=1,hh=1) if 0 else None; a.poly([(330,1250),(670,1250),(560,900),(440,900)],'#E8D9BC'); a.rect(452,700,28,200,'#A9343A'); a.rect(530,700,28,200,'#A9343A'); a.curve([(390,680),(500,700),(620,680),(610,720),(400,720)],'#C8433A'); a.rect(420,750,170,24,'#A9343A')
lan('bambooforest',1,'Bamboo forest|Δάσος από μπαμπού|Bambuswald|Forêt de bambous|Bosque de bambú|Foresta di bambù|Floresta de bambu|Bamboebos',bamboo,9.5)
def jgarden(a):
    sky(a,'rose',460); a.poly([(200,520),(440,240),(500,220),(560,240),(800,520)],'#8FA5D0'); a.poly([(400,286),(440,240),(500,220),(560,240),(600,286),(540,300),(500,280),(450,304)],'#FFFFFF'); a.wave(480,18,760,.2,'#8CCB74'); a.rect(0,700,W,560,'#6DB8C8'); [a.curve([(x-130,y),(x,y-16),(x+130,y),(x,y+16)],'#A9D8E0') for x,y in((250,880),(720,1010),(330,1080))]
    a.poly([(500-400*cos(pi*t/24),800-230*sin(pi*t/24)) for t in range(25)]+[(500+340*cos(pi*t/24),800-160*sin(pi*t/24)) for t in range(25)],'#D8433B'); [a.rect(500+u-13,800-230*(1-(u/400)**2)**.5-100,26,110,'#B4303A') for u in(-300,-180,-60,60,180,300)]; a.poly([(500-330*cos(pi*t/24),700-235*sin(pi*t/24)) for t in range(25)]+[(500+330*cos(pi*t/24),672-235*sin(pi*t/24)) for t in range(25)],'#D8433B')
    a.curve([(-40,760),(120,740),(200,800),(120,860),(-40,870)],'#8CB36B'); a.curve([(1040,760),(880,740),(800,800),(880,860),(1040,870)],'#8CB36B'); stem(a,smooth([(90,800),(110,600),(60,440),(180,330)])[:43],36,'#7A5040'); [bloom(a,'five',x,y,R,(PI,('#F7A8C4','#FFFFFF','#FFE08A'))[i%2]) for i,(x,y,R) in enumerate(((60,320,80),(180,300,76),(110,420,72),(230,400,66),(40,450,60),(280,310,54)))]
    a.rect(870,700,50,90,'#A9B4C4'); a.poly([(830,700),(960,700),(895,620)],'#7A8596'); a.rect(862,650,66,44,'#FFE9A8') if 0 else None; lilypad(a,560,1160,120); lotus(a,560,1146,135); lilypad(a,840,1140,110); lilypad(a,140,1180,110); fish(a,180,980,.55,1,'#F6872B','#FFFFFF','#E4672A',1); fish(a,850,930,.5,-1,'#FFFFFF','#E4473A','#F2C6A0',1)
lan('japanesegarden',3,'Japanese garden|Ιαπωνικός κήπος|Japanischer Garten|Jardin japonais|Jardín japonés|Giardino giapponese|Jardim japonês|Japanse tuin',jgarden)
def camelnight(a):
    a.rect(0,0,W,H,'#2B2F6A'); a.wave(330,24,800,.2,'#4A3F86'); a.wave(500,24,760,.6,'#7F5A9C'); moon(a,770,200,85); stars(a,141,11,430,av=[(770,200,140)]); a.poly([(80,760),(300,460),(520,760)],'#C98A5E'); a.poly([(300,460),(520,760),(380,760)],'#A96C48'); a.poly([(480,760),(620,570),(770,760)],'#C98A5E'); a.poly([(620,570),(770,760),(680,760)],'#A96C48'); a.wave(750,24,780,.1,'#E0A868'); a.wave(1000,24,640,.5,'#C98A4B')
    for x,k,c in((200,.62,('#E4473A','#FFD166','#2F9C95')),(560,.62,('#2F9C95','#FFD166','#E4473A'))): walk(a,'#B9804F','#8F5C38','#E3BC8A',x=x,g=1000+0*k,k=k,bw=170,bh=110,leg=190,lw=50,nk=(230,-190),nw=80,hr=72,mz=(66,20,48,38),ear='rd',hump=((0,-90,90,90),),cloth=c)
    palm(a,890,900,.9,-24)
lan('caravan',2,'Caravan at night|Καραβάνι τη νύχτα|Karawane bei Nacht|Caravane de nuit|Caravana nocturna|Carovana di notte|Caravana à noite|Karavaan bij nacht',camelnight)
