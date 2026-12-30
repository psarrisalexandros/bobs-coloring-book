"""The store texts in the 8 languages, checked against the limits of both stores. python3 docs/listing.py writes docs/STORE-LISTING.md"""
import os,sys
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(H,'../web/source'))
from texts import LANGS,OWN,table
T=table()
L=dict(
en=("Coloring for adults, offline","540 pictures to color your way or by numbers. Big, clear buttons. Works offline.","coloring,color by number,adults,relax,paint,mandala,animals,flowers,art,seniors,calm,offline",
"""Pick a picture, pick a color, tap. That is all.

Bob's Coloring Book is a calm coloring app for adults. There are 540 pictures: animals, birds, flowers, landscapes, cities, the sea, food, patterns and more, in three levels, from easy to detailed.

COLOR YOUR WAY
• Use any color you like, with a full palette and your own shades
• Or switch on the suggested colors and follow the numbers
• Not sure? See ideas for the colors of each picture before you start

EASY FOR EVERYONE
• Large buttons and clear letters
• Zoom in as much as you need, undo, eraser
• Your colors are saved after every tap

YOUR ALBUM
• Finished pictures hang in your album, in a frame you choose

NO INTERNET NEEDED
• All the pictures and your colors work offline

40 pictures are free, with an ad now and then between pictures. Optional one-time purchases: no ads, and packs of 100 more pictures. No subscription."""),
el=("Για μεγάλους, χωρίς internet","540 εικόνες να τις χρωματίσεις όπως θέλεις ή με αριθμούς. Και χωρίς internet.","ζωγραφική,χρωματισμός,ενήλικες,χαλάρωση,μάνταλα,ζώα,λουλούδια,χρώματα,αριθμοί,τέχνη,ηρεμία",
"""Διάλεξε εικόνα, διάλεξε χρώμα, άγγιξε. Αυτό είναι όλο.

Η «Ζωγραφική με τον Bob» είναι μια ήρεμη εφαρμογή ζωγραφικής για ενήλικες. Έχει 540 εικόνες: ζώα, πουλιά, λουλούδια, τοπία, πόλεις, θάλασσα, γεύσεις, μοτίβα και άλλα, σε τρία επίπεδα, από εύκολες μέχρι λεπτομερείς.

ΧΡΩΜΑΤΙΣΕ ΟΠΩΣ ΘΕΛΕΙΣ
• Βάλε όποιο χρώμα σου αρέσει, με πλήρη παλέτα και δικές σου αποχρώσεις
• Ή άνοιξε τα προτεινόμενα χρώματα και ακολούθησε τους αριθμούς
• Δεν ξέρεις τι χρώματα να βάλεις; Δες ιδέες για τα χρώματα κάθε εικόνας πριν αρχίσεις

ΕΥΚΟΛΗ ΓΙΑ ΟΛΟΥΣ
• Μεγάλα κουμπιά και καθαρά γράμματα
• Μεγέθυνση όσο χρειάζεσαι, αναίρεση, γόμα
• Τα χρώματά σου αποθηκεύονται σε κάθε άγγιγμα

ΤΟ ΑΛΜΠΟΥΜ ΣΟΥ
• Οι έτοιμες εικόνες κρεμιούνται στο άλμπουμ σου, με το κάδρο που διαλέγεις

ΧΩΡΙΣ INTERNET
• Όλες οι εικόνες και τα χρώματά σου δουλεύουν και χωρίς σύνδεση

40 εικόνες είναι δωρεάν, με μια διαφήμιση πού και πού ανάμεσα στις εικόνες. Προαιρετικές αγορές, μία φορά: χωρίς διαφημίσεις, και πακέτα με 100 ακόμα εικόνες. Χωρίς συνδρομή."""),
de=("Malen für Erwachsene, offline","540 Bilder zum Ausmalen, frei oder nach Zahlen. Große Tasten. Auch offline.","ausmalen,malen nach zahlen,erwachsene,entspannung,mandala,tiere,blumen,farben,kunst,offline",
"""Bild wählen, Farbe wählen, antippen. Mehr ist es nicht.

Bobs Malbuch ist eine ruhige Ausmal-App für Erwachsene. Es gibt 540 Bilder: Tiere, Vögel, Blumen, Landschaften, Städte, Meer, Essen, Muster und mehr, in drei Stufen von leicht bis detailreich.

MALE, WIE DU MAGST
• Nimm jede Farbe, mit voller Palette und eigenen Tönen
• Oder schalte die Farbvorschläge ein und folge den Zahlen
• Unsicher? Sieh dir vorher Farbideen für jedes Bild an

EINFACH FÜR ALLE
• Große Tasten und klare Schrift
• Zoomen, rückgängig machen, radieren
• Deine Farben werden nach jedem Antippen gespeichert

DEIN ALBUM
• Fertige Bilder hängen in deinem Album, im Rahmen deiner Wahl

OHNE INTERNET
• Alle Bilder und deine Farben funktionieren offline

40 Bilder sind kostenlos, mit gelegentlicher Werbung zwischen den Bildern. Freiwillige Einmalkäufe: ohne Werbung, und Pakete mit 100 weiteren Bildern. Kein Abo."""),
fr=("Coloriage adulte, hors ligne","540 images à colorier librement ou par numéros. Gros boutons. Même hors ligne.","coloriage,adulte,numéros,détente,mandala,animaux,fleurs,couleurs,peinture,art,calme",
"""Choisis une image, choisis une couleur, touche. C'est tout.

Le coloriage de Bob est une application de coloriage paisible pour adultes. Elle contient 540 images : animaux, oiseaux, fleurs, paysages, villes, mer, gourmandises, motifs et plus encore, en trois niveaux, de facile à détaillé.

COLORIE À TA FAÇON
• Utilise la couleur que tu veux, avec une palette complète et tes propres teintes
• Ou active les couleurs proposées et suis les numéros
• Tu hésites ? Regarde des idées de couleurs pour chaque image avant de commencer

FACILE POUR TOUS
• Gros boutons et texte lisible
• Zoom, annulation, gomme
• Tes couleurs sont enregistrées à chaque touche

TON ALBUM
• Les images finies sont accrochées dans ton album, dans le cadre de ton choix

SANS INTERNET
• Toutes les images et tes couleurs fonctionnent hors ligne

40 images sont gratuites, avec une publicité de temps en temps entre les images. Achats uniques facultatifs : sans publicité, et des packs de 100 images de plus. Sans abonnement."""),
es=("Colorear para adultos, offline","540 dibujos para colorear a tu manera o con números. También sin internet.","colorear,adultos,números,relajarse,mandalas,animales,flores,pintar,colores,arte,calma",
"""Elige un dibujo, elige un color, toca. Eso es todo.

El libro de colorear de Bob es una app tranquila para colorear, pensada para adultos. Tiene 540 dibujos: animales, aves, flores, paisajes, ciudades, mar, comida, patrones y más, en tres niveles, de fácil a detallado.

COLOREA A TU MANERA
• Usa el color que quieras, con una paleta completa y tus propios tonos
• O activa los colores sugeridos y sigue los números
• ¿Tienes dudas? Mira ideas de color para cada dibujo antes de empezar

FÁCIL PARA TODOS
• Botones grandes y letras claras
• Zoom, deshacer, goma
• Tus colores se guardan con cada toque

TU ÁLBUM
• Los dibujos terminados se cuelgan en tu álbum, con el marco que elijas

SIN INTERNET
• Todos los dibujos y tus colores funcionan sin conexión

40 dibujos son gratis, con un anuncio de vez en cuando entre dibujos. Compras únicas opcionales: sin anuncios, y paquetes de 100 dibujos más. Sin suscripción."""),
it=("Colorare per adulti, offline","540 disegni da colorare come vuoi o con i numeri. Anche senza internet.","colorare,adulti,numeri,relax,mandala,animali,fiori,dipingere,colori,arte,calma,disegni",
"""Scegli un disegno, scegli un colore, tocca. Tutto qui.

Il libro da colorare di Bob è un'app tranquilla da colorare, per adulti. Ci sono 540 disegni: animali, uccelli, fiori, paesaggi, città, mare, cibo, motivi e altro, in tre livelli, da facile a dettagliato.

COLORA COME VUOI
• Usa il colore che preferisci, con una tavolozza completa e le tue tonalità
• Oppure attiva i colori suggeriti e segui i numeri
• Hai dubbi? Guarda qualche idea di colore per ogni disegno prima di iniziare

FACILE PER TUTTI
• Pulsanti grandi e testo chiaro
• Zoom, annulla, gomma
• I tuoi colori vengono salvati a ogni tocco

IL TUO ALBUM
• I disegni finiti sono appesi nel tuo album, nella cornice che scegli

SENZA INTERNET
• Tutti i disegni e i tuoi colori funzionano offline

40 disegni sono gratis, con una pubblicità ogni tanto tra un disegno e l'altro. Acquisti facoltativi, una volta sola: senza pubblicità, e pacchetti con altri 100 disegni. Nessun abbonamento."""),
pt=("Colorir para adultos, offline","540 desenhos para colorir à tua maneira ou com números. Também sem internet.","colorir,adultos,números,relaxar,mandalas,animais,flores,pintar,cores,arte,calma,desenhos",
"""Escolhe um desenho, escolhe uma cor, toca. É só isso.

O livro de colorir do Bob é uma app calma de colorir, para adultos. Tem 540 desenhos: animais, aves, flores, paisagens, cidades, mar, comida, padrões e mais, em três níveis, do fácil ao detalhado.

PINTA À TUA MANEIRA
• Usa a cor que quiseres, com uma paleta completa e os teus próprios tons
• Ou ativa as cores sugeridas e segue os números
• Tens dúvidas? Vê ideias de cores para cada desenho antes de começar

FÁCIL PARA TODOS
• Botões grandes e letras claras
• Zoom, desfazer, borracha
• As tuas cores são guardadas a cada toque

O TEU ÁLBUM
• Os desenhos prontos ficam pendurados no teu álbum, na moldura que escolheres

SEM INTERNET
• Todos os desenhos e as tuas cores funcionam sem ligação

40 desenhos são grátis, com um anúncio de vez em quando entre desenhos. Compras únicas opcionais: sem anúncios, e pacotes com mais 100 desenhos. Sem subscrição."""),
nl=("Kleuren voor volwassenen","540 platen om vrij of op nummer te kleuren. Grote knoppen. Ook zonder internet.","kleuren,volwassenen,op nummer,ontspannen,mandala,dieren,bloemen,schilderen,kunst,rust,offline",
"""Kies een plaat, kies een kleur, tik. Meer is het niet.

Bobs kleurboek is een rustige kleurapp voor volwassenen. Er zijn 540 platen: dieren, vogels, bloemen, landschappen, steden, zee, eten, patronen en meer, in drie niveaus, van makkelijk tot gedetailleerd.

KLEUR ZOALS JIJ WILT
• Gebruik elke kleur, met een volledig palet en je eigen tinten
• Of zet de voorgestelde kleuren aan en volg de nummers
• Twijfel je? Bekijk eerst kleurideeën voor elke plaat

MAKKELIJK VOOR IEDEREEN
• Grote knoppen en duidelijke letters
• Inzoomen, ongedaan maken, gum
• Je kleuren worden bij elke tik bewaard

JOUW ALBUM
• Platen die klaar zijn hangen in je album, in de lijst die jij kiest

ZONDER INTERNET
• Alle platen en je kleuren werken offline

40 platen zijn gratis, met af en toe reclame tussen de platen. Optionele eenmalige aankopen: geen reclame, en pakketten met 100 extra platen. Geen abonnement."""))
out=["# Bob's Coloring Book: κείμενα για τα καταστήματα\n\nΦτιάχνεται από το `docs/listing.py`, που ελέγχει τα όρια: όνομα 30, υπότιτλος Apple 30, σύντομη περιγραφή Google 80, λέξεις-κλειδιά Apple 100, περιγραφή 4000 χαρακτήρες. Οι μεταφράσεις είναι του Claude και θέλουν έλεγχο από φυσικό ομιλητή.\n"]
for l,own in zip(LANGS,OWN):
    sub,short,keys,full=L[l]; n=T[l]['name']
    for t,m in((n,30),(sub,30),(short,80),(keys,100),(full,4000)): assert len(t)<=m,(l,len(t),t[:60])
    out.append(f"## {own} ({l})\n\n**Όνομα** ({len(n)}/30): {n}\n\n**Υπότιτλος, App Store** ({len(sub)}/30): {sub}\n\n**Σύντομη περιγραφή, Google Play** ({len(short)}/80): {short}\n\n**Λέξεις-κλειδιά, App Store** ({len(keys)}/100): `{keys}`\n\n**Περιγραφή** ({len(full)}/4000):\n\n```\n{full}\n```\n")
    s=[f"- `{g}`: {T[l]['noads'] if g=='no_ads' else T[l]['pack'].replace('{n}',g[-1])}. {T[l]['once'] if g=='no_ads' else T[l]['next'].replace('{n}','100')}" for g in('no_ads','pack_1','pack_2','pack_3','pack_4','pack_5')]
    out.append("**Αγορές**\n\n"+'\n'.join(s)+'\n')
open(os.path.join(H,'STORE-LISTING.md'),'w').write('\n'.join(out)); print('ok',len(out))
