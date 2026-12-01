# Neue Inhalte: Leichtigkeit, Nähe, Motivation

# Gute Nachrichten (Gable: aktiv-konstruktives Reagieren)
GUTE = [
 ("Kleiner Erfolg", "Erzähl von etwas, das dir diese Woche gelungen ist, auch wenn es klein war."),
 ("Glücksmoment", "Was war heute oder gestern der schönste Moment in deinem Alltag, ganz ohne mich?"),
 ("Kompliment bekommen", "Wann hat dir zuletzt jemand etwas Nettes gesagt? Was genau?"),
 ("Geschafft", "Welche Aufgabe hast du endlich erledigt, die dich lange verfolgt hat?"),
 ("Vorfreude", "Worauf freust du dich in den nächsten Wochen?"),
 ("Neu gelernt", "Was hast du in letzter Zeit Neues gelernt oder entdeckt?"),
 ("Stolz", "Worauf bist du gerade ein bisschen stolz, auch wenn du es sonst nicht sagst?"),
 ("Glück gehabt", "Wo hattest du in letzter Zeit einfach Glück?"),
 ("Gute Begegnung", "Mit wem hattest du zuletzt ein richtig gutes Gespräch? Was war daran gut?"),
 ("Körper", "Wann hast du dich zuletzt in deinem Körper richtig wohlgefühlt?"),
 ("Idee", "Welche Idee oder welchen Plan trägst du gerade mit dir herum?"),
 ("Überraschung", "Was hat dich in letzter Zeit positiv überrascht?"),
]
STILE = [
 ("Der Mitfreuer", "aktiv und zugewandt", "Freu dich sichtbar mit. Stell drei echte Nachfragen: Wie war das genau? Wie hast du dich gefühlt? Was bedeutet dir das? Das ist der Stil, der Beziehungen stärkt.", True),
 ("Der Höfliche", "freundlich, aber flach", "Sag „Schön für dich“ und mach mit dem weiter, was du gerade tust. Mehr nicht. Übertreib ruhig ein bisschen.", False),
 ("Der Bedenkenträger", "aktiv, aber mit Haken", "Find sofort den Haken: „Und was kostet das?“, „Hoffentlich geht das gut.“, „Das wird bestimmt anstrengend.“ Übertreib es so, dass ihr lachen müsst.", False),
 ("Der Umlenker", "abwesend", "Wechsle das Thema zu dir selbst oder zu etwas ganz anderem: „Apropos, hast du den Müll rausgebracht?“ Je absurder, desto besser.", False),
]

# Neuland (Aron: Selbsterweiterung durch neue gemeinsame Erfahrungen)
NEULAND = [
 ("Am Tisch", "Turm zu zweit", "Baut aus Gegenständen, die gerade auf dem Tisch liegen, einen möglichst hohen Turm. Jeder darf nur eine Hand benutzen."),
 ("Am Tisch", "Blind gemalt", "Einer zeichnet mit geschlossenen Augen ein Haus mit Garten. Der andere dirigiert nur mit Worten. Dann tauschen, Motiv: ein Tier eurer Wahl."),
 ("Am Tisch", "Das Kühlschrankgedicht", "Dichtet in 60 Sekunden gemeinsam vier Zeilen über euren Kühlschrank. Jeder sagt abwechselnd eine Zeile. Es muss sich reimen, schön muss es nicht sein."),
 ("Am Tisch", "Spiegeln", "Steht euch gegenüber. Einer bewegt sich langsam, der andere spiegelt jede Bewegung. Nach einer Minute führt der andere. Wer zuerst lacht, darf die nächste Karte ziehen."),
 ("Am Tisch", "Unser Werbespot", "Ihr habt 30 Sekunden Sendezeit für einen Werbespot über eure Beziehung. Plant ihn kurz und führt ihn auf. Pathos ist ausdrücklich erlaubt."),
 ("Am Tisch", "Ein Wort, eine Geschichte", "Erzählt eine Geschichte, bei der jeder abwechselnd nur ein Wort sagen darf. Thema: Unser Urlaub im Jahr 2040."),
 ("Am Tisch", "Rücken-Botschaft", "Schreibt dem anderen mit dem Finger ein Wort auf den Rücken. Drei Versuche zum Raten. Dann tauschen."),
 ("Am Tisch", "Summ-Quiz", "Einer summt den Anfang eines Liedes, das für euch eine Bedeutung hat. Der andere rät. Dreimal hin und her."),
 ("Diese Woche", "Unbekannter Weg", "Geht diese Woche zusammen einen Weg, den ihr noch nie gegangen seid. Keine Navigation, einfach abbiegen."),
 ("Diese Woche", "Fremdes Rezept", "Kocht zusammen ein Gericht aus einer Küche, die keiner von euch kennt. Jeder übernimmt eine Hälfte der Zutaten."),
 ("Diese Woche", "Seitenwechsel", "Jeder zeigt dem anderen für eine Stunde etwas aus seiner Welt, das der andere noch nie mitgemacht hat: ein Hobby, ein Ort, eine Serie, ein Spiel."),
 ("Diese Woche", "Mini-Abenteuer", "Fahrt an einen Ort in der Nähe, an dem ihr noch nie wart. Wer die Idee hat, plant. Der andere lässt sich überraschen."),
 ("Diese Woche", "Gemeinsam lernen", "Sucht euch etwas, das ihr beide noch nicht könnt, und probiert es eine Stunde lang: ein Tanzschritt, ein Kartentrick, ein Lied auf dem Instrument."),
 ("Diese Woche", "Sonnenaufgang", "Steht einmal früh auf und schaut euch zusammen den Sonnenaufgang an. Thermoskanne nicht vergessen."),
]

# Berührung (Coan; Sensate Focus) – immer mit kurzer Zustimmung
BERUEHRUNG = [
 ("Hand in Hand", "Haltet euch eine Minute an den Händen, ohne zu reden. Danach sagt jeder ein Wort, wie es war."),
 ("Synchron atmen", "Setzt euch Stirn an Stirn oder Rücken an Rücken. Versucht, eine Minute lang im gleichen Rhythmus zu atmen."),
 ("Die lange Umarmung", "Umarmt euch so lange, bis ihr beide spürt, dass ihr entspannt seid. Erst dann loslassen."),
 ("Handreise", "Einer schließt die Augen. Der andere erkundet eine Minute lang langsam seine Hand. Dann tauschen. Was war angenehm?"),
 ("Schultern", "Einer massiert dem anderen zwei Minuten die Schultern. Der Empfangende sagt mindestens einmal „fester“, „sanfter“ oder „genau so“."),
 ("Wettervorhersage", "Malt euch gegenseitig mit den Fingern das Wetter auf den Rücken: Nieselregen, Gewitter, Sonne, Wind. Der andere rät."),
 ("Anlehnen", "Lehnt euch fünf Minuten aneinander, während ihr die nächste Karte spielt."),
 ("Lieblingsstelle", "Jeder zeigt eine Stelle, an der er Berührung im Alltag besonders mag, zum Beispiel Nacken oder Hand. Wie oft passiert das gerade?"),
 ("Begrüßung neu", "Probiert drei Arten, euch abends zu begrüßen. Welche nehmt ihr diese Woche?"),
 ("Stille Minute", "Legt eine Hand auf das Herz des anderen und lasst sie eine Minute dort. Spürt ihr den Herzschlag?"),
]

# Wie gut kennst du mich? (Gottman: Love Maps)
KENNEN = [
 "Was würde ich mit einem komplett freien Tag machen?",
 "Was stresst mich gerade am meisten?",
 "Welches Essen würde ich als Henkersmahlzeit wählen?",
 "Welches Lied wird mir nie langweilig?",
 "Wovor habe ich ein bisschen Angst, obwohl es keiner merkt?",
 "Wer ist gerade meine wichtigste Person außerhalb unserer Beziehung?",
 "Welchen Traum habe ich noch nicht aufgegeben?",
 "Was bringt mich zuverlässig zum Lachen?",
 "Welcher Moment meiner Kindheit war besonders schön?",
 "Wofür würde ich gern mehr Anerkennung bekommen?",
 "Was ist mein liebster Ort auf der Welt?",
 "Welche kleine Geste von dir mag ich besonders?",
 "Was würde ich nie im Leben essen?",
 "Welche Eigenschaft an mir selbst mag ich?",
 "Welcher Film oder welches Buch hat mich geprägt?",
 "Was ist gerade mein größter Wunsch für die nächsten zwölf Monate?",
 "Wie entspanne ich mich am besten nach einem harten Tag?",
 "Welcher Mensch hat mich als Kind am meisten beeinflusst?",
 "Worüber kann ich mich stundenlang unterhalten?",
 "Was würde ich tun, wenn ich keine Angst vor dem Scheitern hätte?",
]

# Unsere Geschichte (Gottman: Oral History) und Träume im Konflikt
GESCHICHTE = [
 ("Erinnerung", "Wie war unser erstes Treffen aus deiner Sicht? Was ist dir zuerst an mir aufgefallen?"),
 ("Erinnerung", "Wann wusstest du, dass aus uns etwas Ernstes wird?"),
 ("Erinnerung", "Zeig ein Foto auf deinem Handy, das uns besonders gut zeigt. Erzähl, was davor und danach passiert ist."),
 ("Erinnerung", "Was haben wir zusammen durchgestanden, auf das du stolz bist?"),
 ("Erinnerung", "Welcher Urlaub oder Ausflug fällt dir als Erstes ein? Welcher Moment daraus?"),
 ("Erinnerung", "Gibt es einen Insiderwitz, den nur wir verstehen? Woher kommt er?"),
 ("Erinnerung", "Was hast du in unserem ersten Jahr über mich gelernt, das dich überrascht hat?"),
 ("Erinnerung", "Wann haben wir zuletzt so gelacht, dass uns die Tränen kamen?"),
 ("Erinnerung", "Welche Entscheidung haben wir gemeinsam getroffen, die sich als richtig erwiesen hat?"),
 ("Erinnerung", "Wenn unsere Beziehung ein Buch wäre: Wie hieße das aktuelle Kapitel?"),
 ("Traum im Konflikt", "Denkt an ein Dauerthema, bei dem ihr nicht weiterkommt. Jeder beantwortet: Was bedeutet dir deine Position wirklich? Gibt es eine Geschichte dazu aus deinem Leben?"),
 ("Traum im Konflikt", "Hinter vielen festgefahrenen Streits steckt ein Lebenstraum: Sicherheit, Freiheit, Anerkennung, Abenteuer. Welcher Traum steckt hinter deiner Seite?"),
 ("Traum im Konflikt", "Was wäre das Schlimmste, wenn du in diesem Dauerthema nachgeben würdest? Der andere hört zu und versucht nicht zu überzeugen."),
 ("Traum im Konflikt", "Welchen Teil vom Traum des anderen kannst du unterstützen, auch wenn du die ganze Position nicht teilst?"),
]

# Mit Augenzwinkern (Externalisieren, verbindender Humor)
HUMOR = [
 ("Die Sportreportage", "Nehmt einen kleinen Streit, der längst geklärt ist. Einer kommentiert ihn wie ein Fußballreporter: „Und da kommt der Vorwurf aus der zweiten Reihe …“"),
 ("Der Tierfilm", "Beschreibt einen typischen Morgen bei euch wie eine Naturdoku mit getragener Stimme: „Seit Minuten durchsucht das scheue Exemplar die Jackentaschen nach dem Autoschlüssel …“"),
 ("Die Schleife spricht", "Einer spricht mit verstellter Stimme als eure Schleife: Was denkt sie, wenn ihr in ihre Falle tappt? Was ärgert sie, wenn ihr aussteigt?"),
 ("Mein Muster in Übergröße", "Jeder spielt sein eigenes Muster zehn Sekunden lang maßlos übertrieben vor. Nur das eigene, nie das des anderen."),
 ("Zeitlupe", "Spielt den Moment kurz vor einem typischen Streit in Zeitlupe nach. An welcher Stelle hätte einer aussteigen können? Spult zurück und spielt den Ausstieg."),
 ("Der Wetterbericht", "Moderiert gemeinsam den Beziehungswetterbericht der Woche: Wo gab es Sonne, wo Nebel, wo zieht ein Tief auf?"),
 ("Die Schleife zeichnen", "Zeichnet eure Schleife als Fabelwesen. Welche Farbe hat sie, was frisst sie, wovor hat sie Angst?"),
 ("Die Gebrauchsanweisung", "Jeder schreibt drei Zeilen Gebrauchsanweisung für sich selbst: „Bei Hunger nicht ansprechen. Bei Müdigkeit Tee reichen.“ Vorlesen."),
]

# Ereigniskarten, zufällig im Kompassabend
EREIGNIS = [
 ("Blitzlicht", "Jeder sagt sofort einen Satz: Warum bin ich heute froh, hier mit dir zu sitzen?"),
 ("Platztausch", "Tauscht die Plätze. Die nächste Runde spielt ihr aus der Sicht des anderen."),
 ("Kompliment-Duell", "Abwechselnd ein konkretes Kompliment, bis einem keins mehr einfällt. Gewonnen haben beide."),
 ("Kleine Pause", "Holt euch beide etwas zu trinken. Wer zurückkommt, bringt dem anderen etwas mit, das er nicht bestellt hat."),
 ("High Five", "Gebt euch ein High Five für etwas, das ihr in dieser Woche als Team geschafft habt. Benennt es."),
 ("Lieblingsgeräusch", "Jeder macht das Geräusch, das der andere macht, wenn er zufrieden ist. Bewertet die Imitation von 1 bis 10."),
 ("Zeitreise", "Was hätte dein Ich vor zehn Jahren zu uns heute gesagt?"),
 ("Glücksfund", "Die Schleife stolpert. Sie geht ein Feld zurück."),
 ("Rückenwind", "Ihr dürft ein Herz auf eine beliebige Perspektive legen, wenn jeder dem anderen einen Dank ausspricht."),
 ("Song des Abends", "Wählt gemeinsam einen Song, der jetzt laufen darf. Wer nicht einverstanden ist, darf ein Veto einlegen, aber nur eins."),
 ("Ein Wort", "Beschreibt euch gegenseitig mit genau einem Wort. Dann erklärt jeder, warum er dieses gewählt hat."),
 ("Stopp und Atmen", "Drei tiefe Atemzüge zusammen. Dann geht es weiter."),
]

# Warmer Abschluss
ABSCHLUSS = [
 "Heute habe ich an dir gemocht, dass …",
 "Ein Moment von heute Abend, den ich mitnehme, ist …",
 "Danke, dass du heute …",
 "Ich freue mich auf …, mit dir.",
 "Was ich dir noch nie so deutlich gesagt habe: …",
 "Morgen werde ich eine Kleinigkeit für dich tun: …",
]

# Bewunderungs-Bingo (Algoe: Dankbarkeit, Gottman: Zuneigung und Bewunderung)
BINGO = [
 "hat mich zum Lachen gebracht", "hat an etwas gedacht, ohne dass ich fragen musste", "hat mir zugehört, als ich genervt war",
 "hat mir etwas abgenommen", "hat sich für etwas bedankt", "hat mich gelobt", "hat einen Vorschlag von mir aufgegriffen",
 "hat sich entschuldigt oder etwas repariert", "hat mich zur Begrüßung angeschaut", "hat mich berührt, einfach so",
 "hat mir eine schöne Nachricht geschrieben", "war geduldig mit mir", "hat Neues ausprobiert",
 "hat seinen eigenen Anteil benannt", "hat sich mit mir gefreut", "hat Zeit mit mir verbracht, ohne Handy",
]

# Saison: sechs Wochen, angelehnt an die Buchkapitel
SAISON = [
 ("Ankommen", "Kapitel 1 und 18", "Wo stehen wir? Ihr macht den ersten Check und lernt die sechs Perspektiven kennen.", "kompass", "Kompassabend in der Intensität Leicht",
  ["Was war der Grund, warum du heute mitspielst?", "Welche Perspektive ist dir gerade am wichtigsten?", "Woran würdest du in sechs Wochen merken, dass sich das Spielen gelohnt hat?"]),
 ("Muster sehen", "Kapitel 2 und 3", "Beobachtung und Deutung trennen, die eigene Schleife finden und ihr einen Namen geben.", "detektiv", "Musterdetektiv",
  ["Wann hast du diese Woche gemerkt, dass dein Kopf schneller war als die Kamera?", "Welcher Moment hätte fast zur Schleife geführt, und was hat sie verhindert?", "Welchen Namen hat eure Schleife, und wie fühlt sich der Name an?"]),
 ("Ja und Nein", "Kapitel 4 und 5", "Ehrliche Zustimmung, ehrliches Nein und die Anpassungsbilanz.", "naehe", "Nähe-Runde mit Berührungskarten",
  ["Wann hast du diese Woche ein ehrliches Vielleicht gesagt?", "Was hast du gern für mich angepasst?", "Wo war die Anpassung mit Preis?"]),
 ("Reparieren", "Kapitel 6 und 7", "Nach dem Streit reparieren und Veränderungen am Verhalten sehen statt an Worten.", "reparatur", "Reparatur oder Gesprächstraining",
  ["Welcher kleine Bruch dieser Woche wurde gut repariert?", "Welche Veränderung an mir hast du bemerkt?", "Was ist bei uns noch Absicht und was schon ein Muster?"]),
 ("Lebendig bleiben", "Kapitel 11 und 14", "Neugier, Neuland, gute Nachrichten. Nähe braucht Pflege und neue Erfahrungen.", "fuenf", "Jeden zweiten Abend der Fünf-Minuten-Abend",
  ["Was hast du diese Woche Neues an mir entdeckt?", "Welche gute Nachricht von mir hat dich gefreut?", "Welches Neuland-Erlebnis wollen wir wiederholen?"]),
 ("Ausblick", "Kapitel 16 und 17", "Was nehmt ihr mit? Zweiter Check, 12-Monats-Brief, nächste Saison planen.", "check", "Beziehungscheck und Rückblick",
  ["Was hat sich in sechs Wochen verändert?", "Welche Gewohnheit wollen wir behalten?", "Was wünschst du dir für die nächste Saison?"]),
]

# Kurzer Beziehungscheck, angelehnt an kurze Zufriedenheitsskalen (kein Diagnoseinstrument)
CHECK = [
 "Wie zufrieden bist du insgesamt mit unserer Beziehung?",
 "Wie nah hast du dich mir in den letzten zwei Wochen gefühlt?",
 "Wie gut sind wir mit Meinungsverschiedenheiten umgegangen?",
 "Wie viel Freude hatten wir miteinander?",
]

# Stressgespräch (Bodenmann: dyadisches Coping)
STRESS_HINWEISE = [
 "Es geht um Stress von außen: Arbeit, Familie, Gesundheit, Geld, Freunde. Nicht um euch beide.",
 "Wer zuhört, stellt sich auf die Seite des anderen. Kein „Ja, aber“, keine Verteidigung der Chefin.",
 "Ratschläge nur, wenn danach gefragt wird.",
 "Hilfreiche Sätze: „Das klingt anstrengend.“, „Was hat dich daran am meisten getroffen?“, „Wir zwei gegen den Rest.“",
]
