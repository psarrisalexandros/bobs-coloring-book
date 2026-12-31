"""Every menu text, one line per text, in the order of LANGS. build.py puts them in the app."""
LANGS=['en','el','de','fr','es','it','pt','nl']
OWN=['English','Ελληνικά','Deutsch','Français','Español','Italiano','Português','Nederlands']
T='''name|Bob's Coloring Book|Ζωγραφική με τον Bob|Bobs Malbuch|Le coloriage de Bob|El libro de colorear de Bob|Il libro da colorare di Bob|O livro de colorir do Bob|Bobs kleurboek
sub|Pick a picture and color it your way.|Διάλεξε εικόνα και χρωμάτισέ την όπως θέλεις.|Wähle ein Bild und male es aus, wie du magst.|Choisis une image et colorie-la à ta façon.|Elige un dibujo y coloréalo a tu manera.|Scegli un disegno e coloralo come vuoi.|Escolhe um desenho e pinta-o à tua maneira.|Kies een plaat en kleur hem zoals jij wilt.
lang|Language|Γλώσσα|Sprache|Langue|Idioma|Lingua|Idioma|Taal
sug|Suggested|Προτεινόμενα|Nach Zahlen|Par numéros|Por números|Con i numeri|Por números|Op nummer
ready|Done|Τέλος|Fertig|Terminé|Listo|Fatto|Pronto|Klaar
cont|Keep coloring|Συνέχισε|Weitermalen|Continuer|Seguir coloreando|Continua|Continuar|Verder kleuren
shop|Purchases|Αγορές|Käufe|Achats|Compras|Acquisti|Compras|Aankopen
pack|Pack {n}|Πακέτο {n}|Paket {n}|Pack {n}|Paquete {n}|Pacchetto {n}|Pacote {n}|Pakket {n}
next|{n} more pictures|{n} ακόμα εικόνες|{n} weitere Bilder|{n} images de plus|{n} dibujos más|Altri {n} disegni|Mais {n} desenhos|{n} extra platen
buyp|Open for {p}|Άνοιξέ το με {p}|Für {p} öffnen|Ouvrir pour {p}|Abrir por {p}|Apri per {p}|Abrir por {p}|Openen voor {p}
noads|No ads|Χωρίς διαφημίσεις|Ohne Werbung|Sans publicité|Sin anuncios|Senza pubblicità|Sem anúncios|Zonder reclame
buya|Remove ads for {p}|Κόψε τις διαφημίσεις με {p}|Werbung für {p} entfernen|Retirer les pubs pour {p}|Quitar anuncios por {p}|Togli la pubblicità per {p}|Tirar os anúncios por {p}|Reclame weg voor {p}
once|You pay once, it is not a subscription.|Πληρώνεις μία φορά, δεν είναι συνδρομή.|Du zahlst einmal, es ist kein Abo.|Tu paies une seule fois, sans abonnement.|Pagas una sola vez, no es una suscripción.|Paghi una volta sola, non è un abbonamento.|Pagas uma só vez, não é uma subscrição.|Je betaalt één keer, het is geen abonnement.
have|You have {n} of {m} pictures.|Έχεις {n} από {m} εικόνες.|Du hast {n} von {m} Bildern.|Tu as {n} images sur {m}.|Tienes {n} de {m} dibujos.|Hai {n} disegni su {m}.|Tens {n} de {m} desenhos.|Je hebt {n} van de {m} platen.
bought|Bought|Αγοράστηκε|Gekauft|Acheté|Comprado|Acquistato|Comprado|Gekocht
allin|All the pictures are yours|Όλες οι εικόνες είναι δικές σου|Alle Bilder gehören dir|Toutes les images sont à toi|Todos los dibujos son tuyos|Tutti i disegni sono tuoi|Todos os desenhos são teus|Alle platen zijn van jou
restore|Restore purchases|Επαναφορά αγορών|Käufe wiederherstellen|Restaurer les achats|Restaurar compras|Ripristina acquisti|Restaurar compras|Aankopen herstellen
restored|Your purchases are back.|Οι αγορές σου επανήλθαν.|Deine Käufe sind wieder da.|Tes achats sont restaurés.|Tus compras han vuelto.|I tuoi acquisti sono tornati.|As tuas compras voltaram.|Je aankopen zijn terug.
nothing|No purchases found.|Δεν βρέθηκαν αγορές.|Keine Käufe gefunden.|Aucun achat trouvé.|No se han encontrado compras.|Nessun acquisto trovato.|Nenhuma compra encontrada.|Geen aankopen gevonden.
failed|The purchase was not completed.|Η αγορά δεν ολοκληρώθηκε.|Der Kauf wurde nicht abgeschlossen.|L’achat n’a pas abouti.|La compra no se ha completado.|L’acquisto non è stato completato.|A compra não foi concluída.|De aankoop is niet voltooid.
locked|Locked|Κλειδωμένη|Gesperrt|Verrouillée|Bloqueado|Bloccato|Bloqueado|Op slot
adhere|An ad will show here|Εδώ θα μπαίνει διαφήμιση|Hier erscheint Werbung|Ici, une publicité|Aquí irá un anuncio|Qui ci sarà una pubblicità|Aqui aparecerá um anúncio|Hier komt reclame
go|Continue|Συνέχεια|Weiter|Continuer|Continuar|Continua|Continuar|Verder
trial|Trial version: purchases are free and nothing is charged.|Δοκιμαστική έκδοση: οι αγορές είναι ψεύτικες και δεν χρεώνεται τίποτα.|Testversion: Käufe sind gratis, es wird nichts berechnet.|Version d’essai : les achats sont gratuits, rien n’est débité.|Versión de prueba: las compras son gratis, no se cobra nada.|Versione di prova: gli acquisti sono gratis, nessun addebito.|Versão de teste: as compras são grátis, nada é cobrado.|Testversie: aankopen zijn gratis, er wordt niets afgeschreven.
tall|Open everything|Άνοιξέ τα όλα|Alles öffnen|Tout ouvrir|Abrir todo|Apri tutto|Abrir tudo|Alles openen
tnone|Lock again|Κλείδωσέ τα πάλι|Wieder sperren|Tout reverrouiller|Bloquear otra vez|Blocca di nuovo|Bloquear outra vez|Weer op slot
buy|Buy|Αγορά|Kaufen|Acheter|Comprar|Acquista|Comprar|Kopen
nonet|Purchases need an internet connection.|Για αγορές χρειάζεται σύνδεση στο internet.|Für Käufe brauchst du Internet.|Il faut une connexion internet pour acheter.|Para comprar necesitas conexión a internet.|Per acquistare serve la connessione a internet.|Para comprar precisas de ligação à internet.|Voor aankopen heb je internet nodig.
pending|The purchase is waiting for approval. It opens by itself.|Η αγορά περιμένει έγκριση. Θα ανοίξει μόνη της.|Der Kauf wartet auf Bestätigung. Er öffnet sich von selbst.|L’achat attend une validation. Il s’ouvrira tout seul.|La compra espera aprobación. Se abrirá sola.|L’acquisto attende l’approvazione. Si aprirà da solo.|A compra aguarda aprovação. Abre sozinha.|De aankoop wacht op goedkeuring. Hij gaat vanzelf open.
priv|Privacy|Απόρρητο|Datenschutz|Confidentialité|Privacidad|Privacy|Privacidade|Privacy
adpriv|Privacy choices for ads|Επιλογές απορρήτου διαφημίσεων|Datenschutz bei Werbung|Confidentialité des publicités|Privacidad de los anuncios|Privacy degli annunci|Privacidade dos anúncios|Privacykeuzes voor reclame
later0|Not available right now. Try again later.|Δεν γίνεται τώρα. Δοκίμασε αργότερα.|Gerade nicht möglich. Versuch es später.|Indisponible pour le moment. Réessaie plus tard.|No disponible ahora. Prueba más tarde.|Ora non è disponibile. Riprova più tardi.|Agora não está disponível. Tenta mais tarde.|Nu niet beschikbaar. Probeer het later.
pals|All colors|Όλα τα χρώματα|Alle Farben|Toutes les couleurs|Todos los colores|Tutti i colori|Todas as cores|Alle kleuren
pics|Colors from this picture|Χρώματα της εικόνας|Farben dieses Bildes|Couleurs de cette image|Colores de este dibujo|Colori di questo disegno|Cores deste desenho|Kleuren van deze plaat
own|Mix your own color|Φτιάξε δικό σου χρώμα|Eigene Farbe mischen|Crée ta propre couleur|Crea tu propio color|Crea il tuo colore|Cria a tua própria cor|Meng je eigen kleur
undo|Undo|Αναίρεση|Rückgängig|Annuler|Deshacer|Annulla|Anular|Ongedaan maken
rub|Eraser|Γόμα|Radierer|Gomme|Goma de borrar|Gomma|Borracha|Gum
shut|Close|Κλείσιμο|Schließen|Fermer|Cerrar|Chiudi|Fechar|Sluiten
lockon|Colors locked: follow the numbers.|Κλειδωμένα χρώματα: ακολούθησε τους αριθμούς.|Farben fest: Folge den Zahlen.|Couleurs fixées : suis les numéros.|Colores fijos: sigue los números.|Colori fissi: segui i numeri.|Cores fixas: segue os números.|Vaste kleuren: volg de nummers.
lockoff|Free colors: use any color you like.|Ελεύθερα χρώματα: βάλε όποιο θέλεις.|Freie Farben: Nimm, was dir gefällt.|Couleurs libres : choisis celles que tu veux.|Colores libres: usa los que quieras.|Colori liberi: usa quelli che vuoi.|Cores livres: usa as que quiseres.|Vrije kleuren: gebruik wat je wilt.
rubon|Eraser: tap an area to clear it.|Γόμα: πάτησε μια περιοχή για να σβήσει.|Radierer: Tippe auf eine Fläche, um sie zu leeren.|Gomme : touche une zone pour l’effacer.|Goma: toca una zona para borrarla.|Gomma: tocca un’area per cancellarla.|Borracha: toca numa zona para a apagar.|Gum: tik op een vlak om het te wissen.
all|All|Όλες|Alle|Toutes|Todos|Tutti|Todos|Alle
flowers|Flowers|Λουλούδια|Blumen|Fleurs|Flores|Fiori|Flores|Bloemen
landscapes|Landscapes|Τοπία|Landschaften|Paysages|Paisajes|Paesaggi|Paisagens|Landschappen
animals|Animals|Ζώα|Tiere|Animaux|Animales|Animali|Animais|Dieren
cities|Cities|Πόλεις|Städte|Villes|Ciudades|Città|Cidades|Steden
sea|Sea|Θάλασσα|Meer|Mer|Mar|Mare|Mar|Zee
birds|Birds|Πουλιά|Vögel|Oiseaux|Aves|Uccelli|Aves|Vogels
food|Food|Γεύσεις|Leckeres|Gourmandises|Sabores|Sapori|Sabores|Lekkers
patterns|Patterns|Μοτίβα|Muster|Motifs|Motivos|Motivi|Padrões|Patronen
home|Home|Σπίτι|Zuhause|Maison|Hogar|Casa|Casa|Thuis
travel|Travel|Ταξίδια|Unterwegs|Voyages|Viajes|Viaggi|Viagens|Onderweg
seasons|Seasons|Εποχές|Jahreszeiten|Saisons|Estaciones|Stagioni|Estações|Seizoenen
lv0|Any|Όλα|Alle|Tous|Todos|Tutti|Todos|Alle
lv1|Easy|Εύκολες|Leicht|Facile|Fácil|Facile|Fácil|Makkelijk
lv2|Medium|Μέτριες|Mittel|Moyen|Medio|Medio|Médio|Gemiddeld
lv3|Hard|Δύσκολες|Schwer|Difficile|Difícil|Difficile|Difícil|Moeilijk
one1|Easy|Εύκολη|Leicht|Facile|Fácil|Facile|Fácil|Makkelijk
one2|Medium|Μέτρια|Mittel|Moyen|Medio|Medio|Médio|Gemiddeld
one3|Hard|Δύσκολη|Schwer|Difficile|Difícil|Difficile|Difícil|Moeilijk
areas|{n} areas|{n} περιοχές|{n} Flächen|{n} zones|{n} zonas|{n} aree|{n} zonas|{n} vlakken
area1|1 area|1 περιοχή|1 Fläche|1 zone|1 zona|1 area|1 zona|1 vlak
cols|{n} colors|{n} χρώματα|{n} Farben|{n} couleurs|{n} colores|{n} colori|{n} cores|{n} kleuren
col1|1 color|1 χρώμα|1 Farbe|1 couleur|1 color|1 colore|1 cor|1 kleur
stat|{c} in {a}. It is in your album.|{c} σε {a}. Μπήκε στο άλμπουμ σου.|{c} in {a}. Das Bild ist in deinem Album.|{c} sur {a}. C’est dans ton album.|{c} en {a}. Está en tu álbum.|{c} in {a}. È nel tuo album.|{c} em {a}. Está no teu álbum.|{c} in {a}. Hij hangt in je album.
fin|Finished|Ολοκληρώθηκε|Fertig|Terminé|Terminado|Finito|Terminado|Klaar
gift|Gifts|Δώρα|Geschenke|Cadeaux|Regalos|Regali|Presentes|Cadeaus
alb|Album|Άλμπουμ|Album|Album|Álbum|Album|Álbum|Album
mine|My pictures|Τα έργα μου|Meine Bilder|Mes œuvres|Mis obras|Le mie opere|As minhas obras|Mijn werk
none|Pictures you finish will hang here.|Εδώ μπαίνουν οι εικόνες που τελειώνεις.|Hier hängen deine fertigen Bilder.|Tes images terminées seront accrochées ici.|Aquí se colgarán los dibujos que termines.|Qui verranno appesi i disegni che finisci.|Aqui ficam os desenhos que terminares.|Hier komen de platen die je afmaakt.
pickone|Pick a picture|Διάλεξε εικόνα|Bild wählen|Choisir une image|Elegir un dibujo|Scegli un disegno|Escolher um desenho|Kies een plaat
outb|Save or send|Αποθήκευσε ή στείλε|Sichern oder senden|Enregistrer ou envoyer|Guardar o enviar|Salva o invia|Guardar ou enviar|Bewaren of sturen
withfr|With its frame|Με το κάδρο|Mit Rahmen|Avec le cadre|Con el marco|Con la cornice|Com a moldura|Met lijst
osave|Save to my photos|Στις φωτογραφίες μου|In meinen Fotos sichern|Dans mes photos|En mis fotos|Nelle mie foto|Nas minhas fotos|In mijn foto's
osend|Send it to someone|Στείλε τη σε κάποιον|An jemanden senden|Envoyer à quelqu'un|Enviar a alguien|Invia a qualcuno|Enviar a alguém|Naar iemand sturen
saved|Saved. You will find it in your photos.|Αποθηκεύτηκε. Θα τη βρεις στις φωτογραφίες σου.|Gesichert. Du findest es in deinen Fotos.|Enregistrée. Tu la trouveras dans tes photos.|Guardada. La encontrarás en tus fotos.|Salvata. La trovi nelle tue foto.|Guardada. Vais encontrá-la nas tuas fotos.|Bewaard. Je vindt hem bij je foto's.
savedw|The picture was saved.|Η εικόνα αποθηκεύτηκε.|Das Bild wurde gesichert.|L'image a été enregistrée.|La imagen se ha guardado.|L'immagine è stata salvata.|A imagem foi guardada.|De afbeelding is bewaard.
nophoto|Not saved. In your phone's settings, let the app add photos.|Δεν αποθηκεύτηκε. Στις ρυθμίσεις του κινητού, άφησε την εφαρμογή να προσθέτει φωτογραφίες.|Nicht gesichert. Erlaube der App in den Einstellungen, Fotos hinzuzufügen.|Non enregistrée. Dans les réglages, autorise l'application à ajouter des photos.|No se ha guardado. En los ajustes, permite que la aplicación añada fotos.|Non salvata. Nelle impostazioni, consenti all'app di aggiungere foto.|Não foi guardada. Nas definições, permite que a aplicação adicione fotos.|Niet bewaard. Sta in de instellingen toe dat de app foto's toevoegt.
nosave|It didn't work. Try again.|Δεν έγινε. Δοκίμασε ξανά.|Das hat nicht geklappt. Versuch es noch einmal.|Ça n'a pas marché. Réessaie.|No ha funcionado. Inténtalo de nuevo.|Non ha funzionato. Riprova.|Não funcionou. Tenta outra vez.|Het is niet gelukt. Probeer het opnieuw.
outtry|Trial version: here you can only save. Sending works in the phone app.|Δοκιμαστική έκδοση: εδώ γίνεται μόνο αποθήκευση. Η αποστολή δουλεύει στην εφαρμογή του κινητού.|Testversion: Hier geht nur Sichern. Senden geht in der App auf dem Handy.|Version d'essai : ici, on peut seulement enregistrer. L'envoi marche dans l'application du téléphone.|Versión de prueba: aquí solo se puede guardar. Enviar funciona en la aplicación del móvil.|Versione di prova: qui si può solo salvare. L'invio funziona nell'app del telefono.|Versão de teste: aqui só se pode guardar. Enviar funciona na aplicação do telemóvel.|Testversie: hier kun je alleen bewaren. Sturen werkt in de app op je telefoon.
openit|Open it|Άνοιξέ την|Öffnen|Ouvrir|Abrir|Apri|Abrir|Openen
frame|Frame|Κάδρο|Rahmen|Cadre|Marco|Cornice|Moldura|Lijst
del|Remove|Αφαίρεση|Entfernen|Retirer|Quitar|Rimuovi|Remover|Verwijderen
del2|Sure? Remove|Σίγουρα; Αφαίρεση|Sicher? Entfernen|Sûr ? Retirer|¿Seguro? Quitar|Sicuro? Rimuovi|De certeza? Remover|Zeker? Verwijderen
present|You have a present!|Έχεις ένα δώρο!|Ein Geschenk für dich!|Tu as un cadeau !|¡Tienes un regalo!|Hai un regalo!|Tens um presente!|Je hebt een cadeau!
gifth|A picture for you|Μια εικόνα για σένα|Ein Bild für dich|Une image pour toi|Un dibujo para ti|Un disegno per te|Um desenho para ti|Een plaat voor jou
giftp|It is now among your pictures.|Μόλις μπήκε στις εικόνες σου.|Es liegt jetzt bei deinen Bildern.|Elle est maintenant avec tes images.|Ya está entre tus dibujos.|Ora è tra i tuoi disegni.|Já está entre os teus desenhos.|Hij staat nu bij je platen.
now|Color it now|Χρωμάτισέ την τώρα|Jetzt ausmalen|Colorier maintenant|Colorear ahora|Colora adesso|Pintar agora|Nu kleuren
later|Later|Αργότερα|Später|Plus tard|Más tarde|Più tardi|Mais tarde|Later
keepsure|Your work stays in the album. Start this picture again?|Το έργο σου μένει στο άλμπουμ. Να αρχίσεις την εικόνα από την αρχή;|Dein Bild bleibt im Album. Noch einmal von vorn beginnen?|Ton œuvre reste dans l’album. Recommencer cette image ?|Tu obra se queda en el álbum. ¿Empezar este dibujo de nuevo?|La tua opera resta nell’album. Ricominciare questo disegno?|A tua obra fica no álbum. Começar este desenho de novo?|Je werk blijft in het album. Opnieuw beginnen?
start|Yes, start again|Ναι, από την αρχή|Ja, von vorn|Oui, recommencer|Sí, empezar de nuevo|Sì, ricomincia|Sim, começar de novo|Ja, opnieuw
no|No, leave it|Όχι, άσ’ την έτσι|Nein, so lassen|Non, laisser ainsi|No, dejarlo así|No, lascialo così|Não, deixar assim|Nee, laat maar zo
more|More pictures|Άλλες εικόνες|Weitere Bilder|Autres images|Más dibujos|Altri disegni|Mais desenhos|Meer platen
replay|Watch it again|Δες το ξανά|Noch einmal ansehen|Revoir|Verlo otra vez|Rivedi|Ver de novo|Nog eens bekijken
again|Start over|Από την αρχή|Neu beginnen|Recommencer|Empezar de nuevo|Ricomincia|Recomeçar|Opnieuw beginnen
sure|Clear the colors and start this picture again?|Να σβηστούν τα χρώματα και να αρχίσεις από την αρχή;|Farben löschen und von vorn beginnen?|Effacer les couleurs et recommencer ?|¿Borrar los colores y empezar de nuevo?|Cancellare i colori e ricominciare?|Apagar as cores e começar de novo?|Kleuren wissen en opnieuw beginnen?
keep|No, keep them|Όχι, κράτησέ τα|Nein, behalten|Non, les garder|No, conservarlos|No, tienili|Não, manter|Nee, bewaren
erase|Yes, clear them|Ναι, σβήσε τα|Ja, löschen|Oui, effacer|Sí, borrarlos|Sì, cancella|Sim, apagar|Ja, wissen
wrong|This one is {n}.|Εδώ πάει το {n}.|Hier passt die {n}.|Ici, c’est le {n}.|Aquí va el {n}.|Qui va il {n}.|Aqui é o {n}.|Hier hoort {n}.
use|Use it|Διάλεξέ το|Auswählen|Choisir|Elegirlo|Sceglilo|Escolher|Kiezen
mus|Music|Μουσική|Musik|Musique|Música|Musica|Música|Muziek
m0|No music|Χωρίς μουσική|Keine Musik|Sans musique|Sin música|Senza musica|Sem música|Geen muziek
m1|Morning in the garden|Πρωινό στον κήπο|Morgen im Garten|Matin au jardin|Mañana en el jardín|Mattina in giardino|Manhã no jardim|Ochtend in de tuin
m2|Calm sea|Ήρεμη θάλασσα|Ruhiges Meer|Mer calme|Mar en calma|Mare calmo|Mar calmo|Kalme zee
m3|Evening piano|Βραδινό πιάνο|Klavier am Abend|Piano du soir|Piano al anochecer|Pianoforte di sera|Piano ao anoitecer|Piano in de avond
tick|Sound when you color|Ήχος όταν χρωματίζεις|Ton beim Ausmalen|Son quand tu colories|Sonido al colorear|Suono quando colori|Som ao pintar|Geluid bij het kleuren
back|Back|Πίσω|Zurück|Retour|Atrás|Indietro|Voltar|Terug
zin|Zoom in|Μεγέθυνση|Vergrößern|Agrandir|Acercar|Ingrandisci|Ampliar|Inzoomen
zout|Zoom out|Σμίκρυνση|Verkleinern|Réduire|Alejar|Riduci|Reduzir|Uitzoomen
fit|Whole picture|Όλη η εικόνα|Ganzes Bild|Image entière|Dibujo entero|Disegno intero|Desenho inteiro|Hele plaat
find|Find a missing area|Βρες περιοχή που λείπει|Fehlende Fläche finden|Trouver une zone manquante|Buscar una zona que falta|Trova un’area mancante|Encontrar zona em falta|Zoek een leeg vlak
col|Color|Χρώμα|Farbe|Couleur|Color|Colore|Cor|Kleur
ideas|Color ideas|Ιδέες για χρώματα|Farbideen|Idées de couleurs|Ideas de color|Idee di colore|Ideias de cor|Kleurideeën
i0|Suggested|Προτεινόμενα|Vorschlag|Suggérées|Sugeridos|Suggeriti|Sugeridas|Voorstel
i1|Warm|Ζεστά|Warm|Chaudes|Cálidos|Caldi|Quentes|Warm
i2|Cool|Δροσερά|Kühl|Froides|Fríos|Freddi|Frias|Koel
i3|Pastel|Παστέλ|Pastell|Pastel|Pastel|Pastello|Pastel|Pastel
i4|Night|Νυχτερινά|Nacht|Nuit|Noche|Notte|Noite|Nacht
i5|Surprise|Έκπληξη|Überraschung|Surprise|Sorpresa|Sorpresa|Surpresa|Verrassing
take|Use these colors|Πάρε αυτά τα χρώματα|Diese Farben nehmen|Prendre ces couleurs|Usar estos colores|Usa questi colori|Usar estas cores|Neem deze kleuren
took|These colors are now in your palette.|Τα χρώματα μπήκαν στην παλέτα σου.|Die Farben sind jetzt in deiner Palette.|Ces couleurs sont dans ta palette.|Los colores ya están en tu paleta.|I colori sono nella tua tavolozza.|As cores já estão na tua paleta.|De kleuren zitten nu in je palet.
nice0|Beautiful!|Πανέμορφη!|Wunderschön!|Magnifique !|¡Precioso!|Bellissimo!|Lindo!|Prachtig!
nice1|Lovely work!|Ωραία δουλειά!|Schöne Arbeit!|Beau travail !|¡Buen trabajo!|Bel lavoro!|Belo trabalho!|Mooi gedaan!
nice2|What gorgeous colors!|Τι όμορφα χρώματα!|Was für schöne Farben!|Quelles belles couleurs !|¡Qué colores tan bonitos!|Che bei colori!|Que cores tão bonitas!|Wat een mooie kleuren!
nice3|You have an eye for color.|Έχεις μάτι για το χρώμα.|Du hast ein Auge für Farben.|Tu as l’œil pour les couleurs.|Tienes ojo para el color.|Hai occhio per il colore.|Tens olho para a cor.|Je hebt oog voor kleur.
nice4|This one deserves a frame.|Αξίζει να μπει σε κάδρο.|Das verdient einen Rahmen.|Celle-ci mérite un cadre.|Este merece un marco.|Questo merita una cornice.|Este merece uma moldura.|Deze verdient een lijst.
nice5|It turned out wonderful!|Βγήκε υπέροχη!|Es ist wunderbar geworden!|C’est très réussi !|¡Ha quedado estupendo!|È venuto benissimo!|Ficou maravilhoso!|Hij is schitterend geworden!
nice6|You brought it to life.|Της έδωσες ζωή.|Du hast es zum Leben erweckt.|Tu lui as donné vie.|Le has dado vida.|Gli hai dato vita.|Deste-lhe vida.|Je hebt hem tot leven gebracht.
nice7|Nobody else would color it quite like this.|Κανείς άλλος δεν θα την έκανε ίδια.|Niemand sonst würde es genau so ausmalen.|Personne ne la colorierait comme toi.|Nadie lo colorearía igual que tú.|Nessuno lo colorerebbe come te.|Ninguém o pintaria como tu.|Niemand kleurt hem precies zo.
nice8|A joy to look at.|Χαίρεσαι να τη βλέπεις.|Eine Freude für die Augen.|Un plaisir à regarder.|Da gusto mirarlo.|È un piacere guardarlo.|Dá gosto ver.|Een plezier om naar te kijken.
nice9|Well done. Did you enjoy it?|Μπράβο, το απόλαυσες;|Gut gemacht. Hat es Spaß gemacht?|Bravo. Ça t’a plu ?|Muy bien. ¿Lo has disfrutado?|Bravo. Ti è piaciuto?|Muito bem. Gostaste?|Goed gedaan. Was het leuk?'''
def table():
    rows=[l.split('|') for l in T.split('\n')]; bad=[r[0] for r in rows if len(r)!=9 or not all(r)]; assert not bad,bad
    return {L:{r[0]:r[i+1] for r in rows} for i,L in enumerate(LANGS)}
