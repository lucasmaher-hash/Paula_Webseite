# Workflow: PM Beauty · Kurzprojekt 1 (Identität) und 2 (Website)

## Kurzprojekt 2 (Website): Überblick

Nachträglich zusammengefasst am 31.10.2026 aus dem Logbuch unten, damit die Website-Arbeit ohne den gesamten Identity-Verlauf lesbar ist. Einzelheiten stehen in den datierten Einträgen.

**Stand:** Onepager mit neun Abschnitten, live über GitHub Pages. Daneben eine experimentelle Variante (`index-experimentell.html`, Vorschau `/1/`) mit Three.js-Panels für die Behandlungen. Seitenmodell und Reihenfolge: `seitenplan.md`. Gestaltungsregeln: `design.md`. Briefing: `briefing.md`.

**Verlauf:**
- 18.10.: Redesign nach Paulas Referenz, Claude Code baut die Seite, Messung im eingebauten Browser.
- 20.–21.10.: Typografie (Gambarino als Überschrift), Monogramm, getönte Fotos, Collage. Mischung aus Claude (Cloud und lokal) und Codex.
- 21.10.: Codex baut interaktive Nagel-Panels (Three.js) für die Maniküre.
- 27.10.: Briefing ausgefüllt (Claude), danach von Lucas und Codex überarbeitet; experimentelle Basis neben die Hauptseite gestellt.
- 28.10.: Codex mit Bildgenerierung liefert Porträts und Schulungsmotive; 3D-Panels für alle Leistungen in der Vorschau.
- 31.10.: Kurs- und Projektordner zusammengeführt, `design.md`, `seitenplan.md` und Briefing-Bereinigung (Claude).
- 02.12.: Auf Lucas’ Wunsch v1 auf Italiana Regular für Überschriften und große Zahlen umgestellt (Codex); v1-Styleguide nachgeführt.

**Was die KI getan hat und was ich:** Code, Bildvarianten und Messungen kamen von Claude und Codex. Entschieden haben Lucas (Logo, Farben, was wieder entfernt wird) und Paula (Inhalte, keine Preise). Fakten über das Studio kommen nur von Paula.

**Noch offen für Montag:** Gutschein-Kaufweg (Platzhalter-Links), Test auf echtem Handy, Impressum/Datenschutz-Angaben. Animationen sind bewusst auf nächste Woche verschoben.

## Logbuch

### 18.10.2026 · Wortmarke mit eigenem E
- **Versucht:** PM Beauty mit Cormorant Unicase Regular als echte Vektorpfade konstruieren; das nach oben gerichtete E anhand von Lucas' Skizze individuell zeichnen und in der Gesamtbreite zentrieren.
- **Funktioniert:** Fontkonturen mit fontTools übernommen, E als symmetrischen Bézierpfad gezeichnet, schwarze und weiße SVGs sowie separates E erstellt. Vorschau gerendert und angesehen; SVG-Struktur und geometrische Mitte geprüft.
- **Nicht funktioniert / offen:** Direkter Figma-Zugriff war in dieser Sitzung nicht verfügbar. Lucas beauftragte ausdrücklich die Konstruktion außerhalb von Figma. Ein zunächst versuchter Rasterrenderer zog einen unnötigen Build nach sich und wurde abgebrochen; die Vorschau wurde mit dem vorhandenen Sharp gerendert. Freigabe, Figma-Import und eine für kleine Größen angepasste Fassung stehen aus.

### 18.10.2026 · Proportionen verfeinert (Entwurf 02)
- **Versucht:** Auf Lucas' Wunsch B etwas verbreitern, A etwas verschmälern und A–U enger setzen, bei weiterhin exakt mittigem E.
- **Funktioniert:** B horizontal +8 %, A −6 %, A–U-Abstand 8 → 3 SVG-Einheiten; M–B-Abstand automatisch zum Breitenausgleich reduziert. SVGs und Vorschau neu erzeugt, tatsächliche Pfadgrenzen auf Zentrierung geprüft. Entwurf 01 archiviert.
- **Nicht funktioniert / offen:** Keine technische Blockade; gestalterische Freigabe steht aus.

### 18.10.2026 · PM enger gesetzt (Entwurf 03)
- **Versucht:** Auf Lucas' Wunsch den P–M-Abstand verringern und das E weiterhin exakt mittig halten.
- **Funktioniert:** P–M von 48 auf 32 Einheiten reduziert, die 16 Einheiten in den Wortabstand M–B verschoben. SVGs und Vorschau erneuert; Pfadgrenzen bestätigen die unveränderte Gesamtbreite und E-Mitte. Entwurf 02 archiviert.
- **Nicht funktioniert / offen:** Keine technische Blockade; gestalterische Freigabe steht aus.

### 18.10.2026 · Parallelfassung mit Claude Code: E parametrisch, drei Höhen, Figma-Import
- **Versucht:** Gleiche Aufgabe parallel in Claude Code. Das E entsteht als parametrischer Pfad aus den Maßen des Cormorant-E: Rücken (64) wird Balken, Arme werden Außenstriche, Mittelarm wird Kelch-Stiel. Höhen 2,0 / 2,7 / 3,5 × Versalhöhe. Zentrierung rechnerisch (Abweichung 0), Laufweite links +45 / rechts −45 als optischer Ausgleich für A, T, Y, der Rest über den Wortabstand. Import nach Figma als Vektoren über die Plugin-API.
- **Funktioniert:** Glyphen per fontTools, Vorschau über einen lokalen Server im Browser-Pane, Figma-Import (Wortmarke und E als getrennte Vektoren). Lucas' Korrektur nach der ersten Runde umgesetzt: Balken auf der Grundlinie, Füße darunter, Kerbe unter dem Stiel wie in der Skizze, Stiel nur 0,54 × Versalhöhe (am Italiana-Entwurf gemessen), Striche 50 % dicker.
- **Nicht funktioniert / offen:** Die erste Runde hat die Skizze falsch gelesen (Balken über der Grundlinie, keine Kerbe, Stiel zu hoch). Die Quick-Look-Vorschau beschnitt die SVGs quadratisch und war unbrauchbar. Es gibt jetzt zwei parallele Logo-Stände (Codex und Claude). Welcher weitergeführt wird, ist nicht entschieden.

### 18.10.2026 · E kräftiger und Serifen länger (Entwurf 04)
- **Versucht:** E insgesamt etwas kräftiger und die beiden nach unten zeigenden Serifen rund 30 % länger gestalten.
- **Funktioniert:** Hauptstrichstärken um 15 % erhöht; Serifenüberstand unter der Grundlinie von 12 auf 15,6 Einheiten verlängert. SVG-Pfadgrenzen geprüft: E weiterhin mittig, andere Buchstaben unverändert. Vorschau gerendert und angesehen; Entwurf 03 archiviert.
- **Nicht funktioniert / offen:** Keine technische Blockade; gestalterische Freigabe steht aus.

### 18.10.2026 · E vergrößert und Strichkontrast angepasst (Entwurf 05)
- **Versucht:** Unteren Balken um 40 % verdicken, Mittelsteg um 30 % verschmälern und anschließend das gesamte E um 30 % vergrößern, weiterhin mittig.
- **Funktioniert:** Konturen angepasst und Skalierung um Grundlinie/Mittelachse in den Pfad eingerechnet. Nachbargruppen je 15 Einheiten nach außen versetzt. Pfadgrenzen bestätigen Breite und Höhe +30 % sowie die exakte Zentrierung; Vorschau gerendert und angesehen. Entwurf 04 archiviert.
- **Nicht funktioniert / offen:** Keine technische Blockade; gestalterische Freigabe steht aus.

### 18.10.2026 · Claude-Fassung: 2,7× gewählt, Feinschliff Laufweite
- **Versucht:** Lucas wählte die Höhe 2,7 × Versalhöhe. Claude kritisierte selbst: Das Loch zwischen „PM“ und „B“ war rund 3,7-mal so breit wie der Buchstabenabstand, das E wirkte heller als die Buchstaben. Umgesetzt wurden E-Striche 32 → 40 und Stiel 38 → 48, außerdem drei Laufweiten-Optionen A/B/C (Laufweite 200, Ausgleich links/rechts ±70/±90/±110), alle in Figma.
- **Funktioniert:** E bleibt in allen 18 Exporten rechnerisch exakt mittig (Abweichung 0). Option C senkt das Verhältnis Wortabstand zu Buchstabenabstand auf etwa 2,0; die Wortmarke liest sich als ein Wort.
- **Nicht funktioniert / offen:** Mehr Laufweite allein hilft kaum (Verhältnis 3,7 → 3,1 selbst bei Laufweite 240), weil „AUTY“ 539 Einheiten breiter ist als „PM B“. Das Loch lässt sich nur gegen ungleiche Laufweite links und rechts tauschen. Vorschläge „kürzere Füße“ und „Stiel auf Höhe des B-Querstrichs“ hat Lucas abgelehnt. Wahl zwischen A/B/C steht aus.

### 18.10.2026 · Codex-Entwürfe v1–v6 nach Figma
- **Versucht:** Die sechs Codex-Fassungen (`versions/v1`–`v6`) als Vektoren in die Figma-Datei holen, auf gleicher Versalhöhe und gleicher Karte wie die Claude-Fassungen, damit beide Stände direkt vergleichbar sind.
- **Funktioniert:** Alle sechs liegen im Rahmen „PM BEAUTY · Codex-Entwürfe v1–v6“, Buchstaben als einzelne benannte Vektoren. v6 (Italiana) stimmt mit Codex' eigener Vorschau überein.
- **Nicht funktioniert / offen:** Wegen des Größenlimits pro Figma-Aufruf wurden die Pfade auf zwei Nachkommastellen gerundet. v3–v5 wurden aus den v2-Glyphen plus den in den Dateien gemessenen Verschiebungen (−16, ±15) zusammengesetzt und nicht byteweise übernommen. Stichproben stimmen, ein Pixelvergleich fehlt. Ordner `01`–`04` sind identische Kopien von v1–v4.

### 18.10.2026 · Finales Logo gewählt und für Code exportiert
- **Versucht:** Lucas hat in Figma das finale Logo gewählt (Knoten `1:32`: Italiana-Schriftzug, E aus zwei 3,5-px-Linien, 0,8-px-Mittelstrich und geschwungenem Fuß, von Hand in Figma gebaut). Ziel war ein exakter, schriftunabhängiger Export für die Website.
- **Funktioniert:** Figma-Export mit Text als Pfaden. Die Linien wurden als exakte Rechtecke nachgebaut, die Farbe läuft über `currentColor`. Im Pixelvergleich gegen den Original-Export bei 8-facher Auflösung weichen 0 von 1,68 Mio. Pixeln ab. Dateien liegen in `branding/assets/logo-final/`.
- **Nicht funktioniert / offen:** Figmas `outlineStroke()` hängte die umgewandelten Striche nicht in die Gruppe, deshalb wurden sie von Hand als Rechtecke gesetzt. Die Geometrie zeigt Unregelmäßigkeiten aus Figma: E 2,07 Einheiten links der Mitte, Mittelstrich 0,35 neben der E-Mitte, Fuß links 0,5 kürzer. Sie sind bewusst nicht korrigiert, die Entscheidung liegt bei Lucas.

### 18.10.2026 · Korrigierte Kopie des finalen Logos
- **Versucht:** Auf Lucas' Wunsch eine Kopie mit exakt mittigem E, mittigem Mittelstrich und symmetrischem Fuß. Das Original bleibt erhalten.
- **Funktioniert:** Der Ausgleich läuft über den Wortabstand PM|B (+3,691). B|E und E|A sind gleich (5,102), der Fuß ist spiegelsymmetrisch mit gemittelten Figma-Kontrollpunkten. Im Browser per `getBBox` gemessen: E-Mitte = Tintenmitte = viewBox-Mitte (Abweichung 0,001). Die Datei `pm-beauty-logo-korrigiert.svg` liegt im Ordner, in Figma steht sie als Knoten `11:2` über dem Original.
- **Nicht funktioniert / offen:** Keine Blockade. Ob der minimal breitere Wortabstand sichtbar ist, muss Lucas am Bild beurteilen.

### 18.10.2026 · Logo auf der Live-Website (Kurzprojekt 2 vorgezogen)
- **Versucht:** Das korrigierte Logo kommt auf die Website. Beim Öffnen steht es groß und mittig, beim Scrollen fährt es gerade nach oben in die mittige Nav. Die Nav ist transparenter. Klickbare Texte bekommen beim Hover einen Unterstrich, der sich von der Mitte aus öffnet und danach Serifen nach unten bildet wie der Fuß des E (0,7 s). Auf Lucas' Ansage wird ab jetzt automatisch committet und gepusht.
- **Funktioniert:** Gemessen in 1280 px und 375 px: Das Logo landet exakt im Nav-Platz (Position und Breite gleich auf zwei Nachkommastellen), am Anfang ist nur das Logo zu sehen, kein horizontales Scrollen, keine Konsolenfehler. Commit `4f4bed8` ist auf GitHub.
- **Nicht funktioniert / offen:** Der Browser hielt die alte CSS im Cache, ein Neuladen ohne Cache war nötig. Auf dem Handy brach der Button um, er heißt dort jetzt „Buchen“. Auf einem echten Handy ist es nicht getestet; die einblendende Adressleiste kann die Intro-Höhe leicht verschieben. Ob `branding/` ins öffentliche Repo darf, ist weiter offen.

### 18.10.2026 · Schärfe, Nav-Linie, dünneres Logo
- **Versucht:** Lucas fand das Intro-Logo unscharf. Ursache: Es war 96 px breit gesetzt und wurde etwa 8-fach hochskaliert. Außerdem sollte die Nav-Linie erst kurz vor dem Andocken erscheinen, und es sollte eine Logo-Fassung mit dünneren senkrechten Strichen entstehen.
- **Funktioniert:** Das Logo wird jetzt groß gesetzt und nur noch verkleinert, angedockt ohne `scale()`. Commit `c4f2692`. Die Nav-Linie blendet auf den letzten 12 % des Scrollwegs ein (`1092dc6`). Das dünne Logo entsteht durch waagrechtes Verschieben der Konturpunkte nach innen, gewichtet mit Normalenrichtung und Strichbreite, sodass Kurven, Spitzen und Haarlinien bleiben. Im Browser gemessen: alle Mitten bei 136,665.
- **Nicht funktioniert / offen:** Der erste Ansatz für das dünne Logo (Flächen-Erosion mit shapely) erzeugte Zacken am M und an der A-Spitze und wurde verworfen. In Figma liegt ein fremdes Duplikat `12:2` des korrigierten Logos, das unangetastet blieb. Das dünne Logo ist noch nicht auf der Website.

### 18.10.2026 · E-Überstand kürzer, neues Logo auf der Website
- **Versucht:** Lucas wollte die E-Striche über den Buchstaben 40 % kürzer haben und dieses Logo auf der Website.
- **Funktioniert:** Der Überstand ist von 51,28 auf 30,77 Einheiten gekürzt, viewBox und Seitenverhältnis des Nav-Platzes sind angepasst. Commit `4eb2ea0` ist gepusht. Gemessen: Das Intro-Logo ist mittig, angedockt sitzt es exakt im Platz. In Figma liegt die Fassung als `16:15`.
- **Nicht funktioniert / offen:** Der erste Figma-Versuch hat die Buchstaben gestaucht: SVG-Rahmen in Figma skalieren ihren Inhalt beim Ändern der Größe. Der Knoten wurde gelöscht und neu aufgebaut, mit Constraints auf MIN vor dem Resize. Ich habe angenommen, dass die Kürzung für das dünne Logo gilt.

### 18.10.2026 · Easing für die Logo-Bewegung
- **Versucht:** Lucas wollte eine natürlichere Bewegung statt eines linearen Gleitens. Zuerst kam easeInOutCubic zum Einsatz, dazu eine leichte, bildratenunabhängige Nachführung gegen das Ruckeln der Mausrad-Rasten.
- **Funktioniert:** Gewählt ist easeInOutSine. Gemessen bewegt sich das Logo bei 10/25/50/75/90 % des Scrollwegs um 2,4/14,7/50/85,3/97,6 %. Angedockt sitzt es exakt (Abweichung 0). Commit `3a34e08`.
- **Nicht funktioniert / offen:** Cubic war zu träge: Bei 10 % Scrollweg bewegte sich das Logo nur um 0,4 %, das wirkt beim Scrollen wie „hängt“. Das Vorschaufenster liefert nur etwa 6 Bilder pro Sekunde, deshalb wurde die Kurve rechnerisch über `resize` geprüft. Wie die Nachführung sich auf einem echten Gerät mit 60/120 Hz anfühlt, ist nicht getestet.

### 18.10.2026 · Ruckeln reduziert
- **Versucht:** Lucas fand die Bewegung gut, aber leicht ruckelig. Verdächtigt waren CSS-Variablen auf `:root` in jedem Frame und `resize`-Events der mobilen Adressleiste, die das Logo mitten im Scrollen springen ließen.
- **Funktioniert:** Die Variablen stehen jetzt am Header und werden nur bei Änderung geschrieben. Gemessen sinkt die Stil-Neuberechnung von 0,65 ms auf 0,03 ms pro Frame. Die Intro-Position hängt an der stabilen Intro-Höhe (100svh), reine Höhen-Resizes werden ignoriert. Commit siehe Git-Log.
- **Nicht funktioniert / offen:** Das Ruckeln selbst lässt sich im Vorschaufenster (rund 6 fps) nicht nachstellen. Lucas hat bestätigt, dass es jetzt flüssig läuft (18.10.2026).

### 18.10.2026 · Intro entfernt
- **Versucht:** Lucas hat entschieden, dass das Logo-Intro wegfällt. Das Logo steht von Anfang an oben links in der Nav.
- **Funktioniert:** Intro-Fläche, fixiertes Logo und Scroll-JS sind entfernt. Der Header ist wieder eine einfache Sticky-Leiste: Logo links, Links mittig, Button rechts. Transparenter Hintergrund und Hover-Unterstrich bleiben. Geprüft in 1280 px und 375 px, ohne Konsolenfehler. Commit `78d4f92`.
- **Nicht funktioniert / offen:** Nichts technisch offen. Die Arbeit an Intro, Easing und Ruckel-Fix (vier Commits) steckt in der Git-Historie, falls das Intro später doch zurückkommen soll.

### 18.10.2026 · Redesign nach Referenz (Kurzprojekt 2)
- **Versucht:** Paula gefällt novafacesmunich.com. Übernommen wurden nur Layout-Muster, keine Texte: Labels mit Punkt, große Karten mit ↗, ein Bilderstreifen, Pillen-Buttons mit Pfeilkreis, eine Dropdown-Nav und ein Vollbild-Menü auf dem Handy. Die Farben blieben. Neu: Abschnitt Schulungen (Platzhaltertext auf Lucas' Wunsch), Behandlungen ohne Preise (Link zu Beautinda), echte Fotos statt Platzhalter, Hero mit Paula und links verlängerter Wand, dünne Hover-Linie ohne Serifen.
- **Funktioniert:** Vor dem Bauen wurden vier Inhaltsfragen per Fragebogen geklärt (Schulungen-Inhalt, Hero-Foto, Gutschein-Beträge, Einwilligung der Kundinnen). Mobil zuerst getestet: kein horizontales Scrollen, Menü inklusive Unterpunkten, Sprung zur Kategorie öffnet das Akkordeon. Danach Desktop mit 1440 px. Commit `4fb42aa`, Deploy bestätigt.
- **Nicht funktioniert / offen:** Die erste Bildverlängerung ergab einen harten braunen Streifen, weil unten am Bildrand Haar ist. Gelöst über den Wandton aus der oberen Bildhälfte; Lucas ersetzt das später durch ein KI-Outpainting. Ein Bug in der ersten Fassung: Das `height`-Attribut der Bilder setzte `aspect-ratio` außer Kraft, behoben mit `height:auto`. Offen: echte Inhalte für Schulungen, Stripe-Links für Gutscheine, ein Studio-Foto.

### 18.10.2026 · Schulungen ergänzt, Übergabe an Codex
- **Versucht:** Paulas zwei Kurse eingebaut: Korean Lash & Browlifting Intensiv-Schulung und Masterclass Russian Manicure & Gel, mit ihren Texten. Bilder vorläufig aus dem Studio, die Kursgrafiken bewusst noch nicht. Danach hat Lucas die Weiterarbeit an Codex übergeben.
- **Funktioniert:** Kurskarten mit Checkliste und vier Icon-Kacheln wie in Paulas Instagram-Grafiken, mobil und auf dem Desktop geprüft. Instagram-Links auf das aktive Konto `@pm_beauty___` umgestellt. Für die Übergabe: `docs/HANDOFF.md` (Stand, Aufbau, Regeln, Bildaufgaben), `AGENTS.md` als Codex-Einstieg, Originalfotos ohne Metadaten in `branding/assets/photos/originals/` und das Bildskript `make_images.py` reproduzierbar im Repo.
- **Nicht funktioniert / offen:** Zeitweise arbeiteten zwei Claude-Sessions parallel im selben Ordner (Restsession nach Neustart). Das ging ohne Konflikt, ist aber riskant, sobald Codex dazukommt. Ab jetzt sollte nur ein Agent schreiben. Offen bleiben Hero-Outpainting, Kursgrafiken, Studiofoto, Stripe-Links und die Felder in Impressum/Datenschutz.

### 18.10.2026 · Codex: Hero-Outpainting für Desktop und Handy
- **Versucht:** Paulas Originalfoto mit dem eingebauten Imagegen nach links und seitlich erweitern, damit die Schulter natürlich ausläuft; für das Handy zusätzlich Wand über dem Kopf ergänzen. Nach Lucas' Feedback die Schultern etwas schmaler und die linke Desktop-Bildhälfte dunkler machen.
- **Funktioniert:** Lucas hat die zweite Fassung zur Umsetzung freigegeben. Zwei neue JPEGs eingebunden, Originalbilder erhalten. Im Browser bei 375 px und 1440 px geprüft: passende Bildquelle geladen, kein horizontales Scrollen, keine JavaScript-Fehler; mobiles Menü und Behandlungs-Akkordeon funktionieren. Bildgenerierung ist keine pixelgenaue Erhaltung des Originalporträts.
- **Nicht funktioniert / offen:** Playwrights Standard-Browser fehlte; Prüfung mit installiertem Chrome erfolgreich. Die alten Hero-Dateien und das bisherige Bildskript bleiben erhalten; letzteres erzeugt weiterhin nur die frühere Notlösung. Prompts und neue Dateinamen stehen unter `branding/assets/photos/HERO-OUTPAINT.md`.

### 18.10.2026 · Codex: Mehr Kopffreiheit im Desktop-Hero
- **Versucht:** Den Desktop-Hero nach oben erweitern, weil die Navigation Paulas Haare verdeckte.
- **Funktioniert:** Neue Bildfassung v3 mit zusätzlicher Taupe-Wand oben eingebunden und Desktop-Bildausschnitt oben ausgerichtet; CSS-Cache-Version auf 16 erhöht. Bei 375, 1024, 1440 und 1920 px geprüft: korrekte Bildquelle, kein horizontales Scrollen und keine JavaScript-Fehler. Desktop-Screenshots bei 1024 und 1920 px visuell geprüft, Kopf unterhalb der Navigation sichtbar. Handy-Bild unverändert.
- **Nicht funktioniert / offen:** Keine technische Blockade; frühere Bildfassungen bleiben erhalten.

### 18.10.2026 · Codex: Exakte Handy-Bildvorlage übernommen
- **Versucht:** Lucas' hochgeladenes JPEG unverändert als mobiles Hero-Bild verwenden und dessen Seitenverhältnis erhalten.
- **Funktioniert:** Datei bytegleich kopiert (1148 × 1795), feste 4:5-Beschneidung entfernt und CSS-Version auf 17 erhöht. Bei 375 px beträgt die Bildfläche 375 × 586,34 px entsprechend dem Originalverhältnis. Mobil und bei 1440 px korrekte Bildquelle, keine JavaScript-Fehler und kein horizontales Scrollen; mobilen Screenshot angesehen. Desktop verwendet weiterhin v3.
- **Nicht funktioniert / offen:** Keine technische Blockade.

### 18.10.2026 · Codex: Desktop-Framing korrigiert und Reload-Sprung behoben
- **Versucht:** Auf Lucas' Korrektur die übertriebene obere Erweiterung zurücknehmen und verhindern, dass Neuladen zum Schulungsbereich springt.
- **Funktioniert:** Desktop verwendet wieder v2, beginnt direkt unter der 72-px-Navigation und erhält ausreichend Höhe für das vollständige Bild ohne vertikalen Beschnitt. Mobiles Bild bleibt unverändert. Reload-Fehler im Browser reproduziert: nach Schulungslink bei y=3588 statt 0. Frühes Entfernen des URL-Ankers plus Scroll-Reset im ersten Frame nach pageshow behebt den Sprung. Bei 375, 1440 und 1920 px geprüft: Reload nach Anker und nach manuellem Scrollen landet oben, direkte Abschnittslinks funktionieren weiterhin, keine JavaScript-Fehler. Desktop-Framing bei 1920 px visuell geprüft; kein zusätzlicher vertikaler Beschnitt. CSS-Version 18.
- **Nicht funktioniert / offen:** Die vorherige v3-Erweiterung war gestalterisch übertrieben. Ein Reset direkt im pageshow-Handler wurde von der nachfolgenden Browser-Wiederherstellung überschrieben; Ausführung per requestAnimationFrame löst dies in den geprüften Chrome-Fällen.

### 18.10.2026 · Codex: Drei Bereichs-Karten entfernt
- **Versucht:** Auf Lucas' Wunsch die drei Übersichtskarten für Behandlungen, Schulungen und Gutscheine entfernen.
- **Funktioniert:** Den Kartenabschnitt vollständig aus dem HTML entfernt. Die eigentlichen Inhaltsbereiche und Navigationslinks bleiben erhalten. Mobil und Desktop geprüft: keine Bereichskarten mehr, Ergebnisse gehen direkt in den Über-Paula-Abschnitt über, kein horizontales Scrollen und keine JavaScript-Fehler.
- **Nicht funktioniert / offen:** Keine technische Blockade.

### 18.10.2026 · Nav-Feinschliff nach Codex-Session (Claude)
- **Versucht:** Lucas arbeitete zwischendurch in Codex weiter (Hero-Outpainting, Übersichtskarten entfernt, aufklappbare Kurskarten auf dem Handy). Danach meldete er: Instagram-Button und Buchungspfeil in der Desktop-Nav sitzen nicht mittig. Außerdem sollte der Kreis hinter den Pfeilen in allen Buttons weg.
- **Funktioniert:** Gemessen statt geschätzt. Vertikal lag alles exakt auf der Leistenmitte. Das Instagram-Icon saß aber 1 px vom linken und 23 px vom rechten Kreisrand entfernt. Ursache war die eigene Regel `.hide-mobile{display:inline-flex}`, die das Grid des Kreises überschrieb; sie blendet jetzt nur noch aus. Die Pfeile stehen ohne Kreis in Textfarbe (weiß auf dunklen Buttons) mit symmetrischem Innenabstand. Codex' noch nicht committete Kurskarten wurden auf Lucas' Ansage mit übernommen.
- **Nicht funktioniert / offen:** Zwei Werkzeuge (Codex und Claude) schrieben zeitweise in dieselben Dateien. Vor dem Bearbeiten wurde deshalb geprüft, ob Codex noch aktiv ist, und Lucas gefragt. Auf hellen Buttons ist der Pfeil dunkel statt weiß, weil Weiß dort nicht sichtbar wäre.

### 18.10.2026 · Mobiler Hero: Nav-Transparenz, Infos aufs Bild, schwarze Knöpfe
- **Versucht:** Auf dem Handy sollte die Nav-Leiste über dem Hero-Bild gleichmäßig transparent sein und erst danach oben deckend werden. Außerdem: „Top Rated auf Beautinda" entfernen, Bewertung und Öffnungszeiten als reinen Text oben rechts aufs Bild setzen, beide Hero-Knöpfe schwarz machen.
- **Funktioniert:** Ein IntersectionObserver auf das Hero-Bild setzt am Header die Klasse `over-hero`; der Verlauf greift nur ohne diese Klasse. Für die Textfarbe auf dem Bild wurde vorher der Bildton oben rechts gemessen (#715e50): heller Text kommt auf 6,2:1, dunkler nur auf 2,8:1, also Creme mit leichtem Schatten. Am Desktop bleiben die zwei Badges unter den Knöpfen.
- **Nicht funktioniert / offen:** Die Pfeilkreise, die Lucas erneut ansprach, waren bereits seit `c87f54f` entfernt. Vermutlich sah sein Handy eine zwischengespeicherte Version. Auf einem echten Handy ist das noch nicht getestet.

### 18.10.2026 · Weißer Hero-Text am Desktop, Akkordeon gleitet in die Mitte
- **Versucht:** Am Desktop sollte der Text auf dem Hero-Bild weiß sein, der Hintergrund dafür minimal dunkler. Eine geöffnete Behandlungs-Kategorie sollte weich in die Bildschirmmitte gleiten; Kategorien, die länger als der Bildschirm sind, sollten oben anfangen.
- **Funktioniert:** Vorher den Kontrast gerechnet. Weiß auf dem Taupe kommt nur auf 2,6:1; „minimal" abdunkeln (15 %) reicht für die Überschrift, nicht für den Absatz. Deshalb wird nur die linke Seite hinter dem Text um rund 28 % abgedunkelt, das läuft zu Paula hin auf 0 aus. Akkordeon: Nach dem Öffnen wartet das Skript zwei Frames (bis die andere Kategorie zu ist) und scrollt dann weich. Gemessen am Desktop: Augenbrauen 230/230 px Abstand, Permanent Make-up 70/70 px, Maniküre (länger als der Bildschirm) 16 px unter der Leiste. Am Handy gleich.
- **Nicht funktioniert / offen:** Das bisherige „automatische Scrollen" war kein Code, sondern der Browser, der beim Schließen der vorherigen Kategorie die Seite nachzieht. Der Absatz im Hero liegt mit Weiß knapp unter dem WCAG-Wert für Fließtext. Echte Gerätetests stehen aus.

### 18.10.2026 · Mehr Luft mobil, Umbruch in Kategorien, Behandlungen pink
- **Versucht:** Auf dem Handy mehr Abstand zwischen den Abschnitten. Kategorie-Titel wie „Wimpernbehandlungen" sollen nicht mehr mit „7 Leistungen" überlappen, sondern umbrechen. Der Behandlungen-Bereich bekommt dasselbe Pink wie die Bewertungen.
- **Funktioniert:** Abschnitte auf dem Handy 104 statt 72 px oben und unten. Titel mit `hyphens:auto` (Seite ist `lang="de"`) und `overflow-wrap:anywhere` als Rückfall. Getestet im Extremfall (340 px Breite, vergrößerte Schrift): sauberer Umbruch mit Bindestrich, keine Überlappung. Hintergrund #EFD9D6.
- **Nicht funktioniert / offen:** In Chrome ließ sich die Überlappung bei 375 und 430 px nicht nachstellen. Vermutlich tritt sie nur in Safari auf Lucas' iPhone auf, das Schrift und Breite etwas anders rechnet. Dort ist der Fix noch nicht geprüft.

### 18.10.2026 · Akkordeon-Scroll repariert, Linie mobil, Kurskarten mit Bild
- **Versucht:** Lucas meldete: Öffnet man unten eine Kategorie, scrollt die Seite hoch statt nach unten. Die Scroll-Animation sollte halb so schnell sein. Auf dem Handy blieb die Linie unter der Kategorie nach dem Schließen stehen. Bei den Schulungen sollte mobil im eingeklappten Zustand Bild, Titel und die drei Badges zu sehen sein, mit dem Bild oben.
- **Funktioniert:** Den Fehler zuerst nachgestellt: War oben eine lange Kategorie offen, schloss sie sich beim Klick, und der angeklickte Titel sprang von 500 auf −972 px aus dem Bild. Jetzt wird der Titel nach dem Schließen an seiner Stelle gehalten, danach gleitet die Seite in einer eigenen Animation (etwa 0,9 s statt rund 0,4 s, easeInOutCubic, abbrechbar durch Scrollen). Messung: Titel bleibt bei 500 px und gleitet nach unten in die Mitte (163/162 px). Die Linie hing an einem auf Touch „klebenden" Hover; Hover gilt jetzt nur bei `hover:hover`, auf Touch hängt die Linie am Zustand „offen", mit doppelter Dauer. Kurskarten: Das Bild steht mobil oben und bleibt sichtbar, nur der Inhalt klappt.
- **Nicht funktioniert / offen:** Wie sich 0,9 s auf dem echten Gerät anfühlen, ist nicht geprüft; das Vorschaufenster läuft mit wenigen Bildern pro Sekunde.

### 18.10.2026 · Akkordeon-Gleiten ohne Ruckeln (FLIP statt JS-Scroll)
- **Versucht:** Lucas: Das Gleiten zur geöffneten Kategorie funktioniert, ruckelt aber stark. Ursache war der eigene Ansatz: Scrollen per JavaScript in jedem Frame läuft auf dem Haupt-Thread und konkurriert in Safari mit dem Neuzeichnen der Nav-Leiste mit Weichzeichner.
- **Funktioniert:** Umbau auf FLIP. Die Seite springt sofort an die Zielposition, `<main>` wird per `translate3d` an die alte Lage geschoben und gleitet per CSS-Transition (0,9 s) zurück. Das rechnet die GPU. Header und Menü liegen außerhalb von `<main>` und bleiben unberührt. Eine laufende Bewegung wird vor jeder neuen Messung beendet, damit Mehrfachklicks nicht falsch landen. Gemessen: Titel 500 → 466 → 281 → 236 px, Ende mittig (163/162 px), danach ist der Transform entfernt.
- **Nicht funktioniert / offen:** Lucas hat bestätigt, dass es auf dem iPhone jetzt flüssig läuft (18.10.2026). Scrollt man während der Bewegung selbst, springt der Inhalt sofort ans Ziel.

### 18.10.2026 · Kategorien klappen animiert auf, Hero mobil schmaler
- **Versucht:** Das Öffnen und Schließen der Behandlungs-Kategorien sollte nicht mehr sofort passieren, sondern Zeit brauchen. Außerdem sollte das Hero-Bild auf dem Handy links und rechts um je 10 % beschnitten werden.
- **Funktioniert:** Der Inhalt jeder Kategorie steckt jetzt in einem eigenen Panel. Die Höhe wird per Web Animations API animiert: Öffnen 0,5 s, Schließen 0,4 s, mit Einblenden. Gleichzeitig läuft das GPU-Gleiten der Seite, das Ziel wird vor dem Start im Endzustand gemessen. Liegt eine offene Kategorie über der angeklickten, schließt sie sofort, damit der Titel nicht wegrutscht; liegt sie darunter, schrumpft sie sichtbar. Messung: Öffnen 20 → 606 → 781 px, Wechsel mit Titel fest bei 500 px und Ende mittig (163/162 px), Schließen mit Linie, die beim Schrumpfen verschwindet. Hero mobil per `aspect-ratio:918/1795`: genau 10,0 % pro Seite weg.
- **Nicht funktioniert / offen:** Höhen-Animationen laufen technisch nie auf der GPU, sind bei kurzen Listen aber unkritisch. Das schmalere Hero-Bild ist auf dem Handy 733 statt 586 px hoch, die Überschrift liegt dadurch unter dem ersten Bildschirm.

### 18.10.2026 · Neues Foto von Paula im „Über mich", „Qualität." weiß
- **Versucht:** Lucas lieferte ein Foto von Paula im Studio (schwarzer Blazer, Handschuhe) für den Abschnitt „Hey, ich bin Paula". Außerdem sollte „Qualität." im Desktop-Hero weiß statt beige sein.
- **Funktioniert:** Foto als `images/paula-studio.jpg` (43 KB), Original in `branding/assets/photos/originals/`. Es ersetzt die zwei Behandlungsfotos: am Desktop max. 460 px breit, auf dem Handy volle Breite. Akzentwort jetzt in derselben Weißstufe wie die Überschrift.
- **Nicht funktioniert / offen:** Das Foto hat nur 675 × 925 px. Auf Retina-Desktops (doppelte Pixeldichte, ~920 px nötig) wirkt es leicht weich. Eine größere Version wäre besser.

### 18.10.2026 · Hero mobil nur 5 % Beschnitt
- **Versucht:** Lucas wollte den seitlichen Beschnitt des Hero-Bilds auf dem Handy von 10 % auf 5 % pro Seite verringern.
- **Funktioniert:** `aspect-ratio:1033/1795`, gemessen 5,0 % pro Seite. Das Bild ist bei 375 px Breite jetzt 652 statt 733 px hoch.
- **Nicht funktioniert / offen:** Nichts.

### 18.10.2026 · Lokaler Server fürs Handy, Wechsel auf Cloud-Workflow
- **Versucht:** Der lokale Server war vom Handy aus nicht mehr erreichbar. Er war im Benutzerordner statt im Repo gestartet, und Safari erreichte `localhost:8080` nicht. Der Pfad `~/Paula_Webseite` existiert auf Lucas' Mac nicht, deshalb schlug der `cd` fehl.
- **Funktioniert:** In der Cloud geprüft: Die Seite selbst hat bei 375, 430 und 1440 px keine Konsolenfehler und kein horizontales Scrollen. Lucas hat entschieden, ab jetzt in der Cloud-Sitzung zu arbeiten, direkt auf `main` zu pushen und Änderungen nach dem Pages-Deploy auf der Live-Seite zu prüfen.
- **Nicht funktioniert / offen:** Der lokale Server ist nicht repariert. Nächste Schritte dafür: das Repo per `find` finden, den Server dort starten und `127.0.0.1` statt `localhost` öffnen.

### 18.10.2026 · Hover-Linie nur unter dem Kategorienamen, „Behandlungen“ in der Nav klickbar
- **Versucht:** Lucas fiel auf, dass die Hover-Linie unter einer Behandlungskategorie über die ganze Zeile lief statt nur unter dem Namen. Außerdem sollte ein Klick auf „Behandlungen“ in der Kopfzeile zum Behandlungsabschnitt springen. Die Unterkategorien im Dropdown sollen wie bisher auswählbar bleiben.
- **Funktioniert:** Die Überschrift dehnt sich nicht mehr über die Zeile (`flex:0 1 auto`), deshalb ist die Linie so breit wie der Text. Gemessen sind es 356 px bei „Gesichts- & Körperbehandlungen“ statt der vollen Zeile, Zähler und Plus bleiben rechts. In der Nav öffnet Hover die Liste wie bisher, ein Klick springt zum Abschnitt. Per Tastatur öffnet der erste Klick die Liste, der zweite springt. Die Unterkategorien öffnen weiter ihre Kategorie. Geprüft bei 375, 430 und 1440 px: keine Konsolenfehler, kein horizontales Scrollen.
- **Nicht funktioniert / offen:** Nichts.

### 18.10.2026 · Instagram-Knopf dunkel, Auszeichnungen unter dem Hero
- **Versucht:** Der Instagram-Knopf in der Kopfzeile soll dieselbe Farbe haben wie „Termin buchen“. Unter dem Hero sollen etwa vier kleine Auszeichnungs-Badges stehen, angelehnt an Lucas' Screenshot mit Lorbeerkränzen.
- **Funktioniert:** Der Instagram-Knopf ist dunkel mit hellem Symbol (`.icon-btn-primary`). Die Lorbeerkränze sind per Python als ein SVG-Symbol erzeugt (Blätter entlang eines Kreisbogens, gespiegelt, Stern unten) und in Akzentfarbe gesetzt. Es gibt vier Badges: 5.0 ★ auf Beautinda, 26 Bewertungen, Top Rated · Beautinda, 38 Behandlungen (nachgezählt in der Leistungsliste). Auf dem Handy stehen sie 2 × 2, auf dem Desktop in einer Reihe. Geprüft bei 375, 430 und 1440 px: keine Konsolenfehler, kein horizontales Scrollen.
- **Nicht funktioniert / offen:** Lucas' Beispiele „10 Jahre Erfahrung“ und „Anzahl Zertifikate“ sind nicht eingebaut. Dafür gibt es keine belegten Zahlen. Wenn Paula sie nennt, können sie zwei der Badges ersetzen. Beim ersten Entwurf waren die Blätter schwarz, weil `fill` fehlte.

### 18.10.2026 · „Arbeiten aus dem Studio“ als Collage, Regel für Stockfotos
- **Versucht:** Lucas wollte „Arbeiten aus dem Studio“ auf dem Desktop als Collage in zwei Reihen statt als Scroll-Streifen, mit etwa acht Bildern. Fehlende Bilder sollen ab jetzt durch kostenlose Stockfotos als Platzhalter ersetzt werden.
- **Funktioniert:** Ab 900 px ist die Fläche ein Raster mit 4 × 2 Feldern. Das erste und das letzte Foto gehen hoch über beide Reihen, die vier anderen füllen die Mitte. So füllen die 6 echten Fotos die Fläche ohne Lücke. Auf dem Handy bleibt der Wischstreifen. Die Stockfoto-Regel steht in `docs/HANDOFF.md`: Quelle und Lizenz festhalten, Stockfotos nie als Paulas Arbeit ausgeben. Geprüft bei 375, 430, 1024 und 1440 px: keine Konsolenfehler, kein horizontales Scrollen.
- **Nicht funktioniert / offen:** Die Netzwerk-Policy der Cloud-Umgebung sperrt Unsplash, Pexels und Pixabay, daher sind noch keine Stockfotos eingebaut. Sobald die Hosts freigegeben sind, kann die Collage auf 8 Bilder gehen.

### 18.10.2026 · Drei Auszeichnungen, Hero ohne Labels, Öffnungszeiten bei den Behandlungen
- **Versucht:** Lucas hat die Zahlen für die Auszeichnungen genannt: 5 Jahre Erfahrung, 5-Sterne-Bewertungen, 4 Weiterbildungen. Es sollen nur diese drei Badges sein. Die Labels „5.0 ★ 26 Bewertungen“ und „Mo–Fr · 10–20 Uhr“ im Hero sollen weg, die Öffnungszeiten stattdessen in die Kopfzeile der Behandlungen.
- **Funktioniert:** Die drei Badges stehen auf allen Breiten in einer Reihe. Auf dem Handy sind die Unterzeilen normal geschrieben (nicht in Großbuchstaben) und kleiner, „Weiter-bildungen“ wird per weichem Trennstrich umbrochen, damit nichts in die Blätter läuft. Die Hero-Labels sind samt CSS entfernt (Handy-Text oben rechts im Bild, Desktop-Badges). Die Kopfzeile der Behandlungen lautet jetzt „Behandlungen · Mo–Fr 10–20 Uhr“. Geprüft bei 375, 430 und 1440 px: keine Konsolenfehler, kein horizontales Scrollen.
- **Nicht funktioniert / offen:** Der erste Handy-Entwurf mit Großbuchstaben ragte in die Blätter. Außerdem stand die Desktop-Regel vor der Basisregel und wurde von ihr überschrieben. Beides ist behoben.

### 18.10.2026 · Schulungen klappen mobil animiert auf
- **Versucht:** Auf dem Handy sollen die zwei Schulungskarten nicht mehr sofort auf- und zuspringen, sondern dieselbe Animation haben wie die Behandlungskategorien. Lucas' Idee, die Gutscheine mobil zu versetzen, hat er wieder verworfen.
- **Funktioniert:** Der Karteninhalt animiert Höhe, Innenabstand und Deckkraft per Web Animations API, mit derselben Dauer und Kurve wie die Kategorien (500 ms auf, 400 ms zu). Gemessen bei 375 px: Die Höhe wächst in etwa 500 ms von 0 auf 783 px und fällt in etwa 300 ms auf 0. Schnelles Doppeltippen endet sauber geschlossen. Am Desktop bleibt alles sichtbar. Keine Konsolenfehler, kein horizontales Scrollen.
- **Nicht funktioniert / offen:** Die Seite gleitet beim Öffnen einer Schulung nicht mit, wie sie es bei den Kategorien tut. Das war nicht verlangt.

### 18.10.2026 · Schulungskarten als zwei Rahmen, brauner DM-Knopf
- **Versucht:** Lucas wollte die Kurskarten wie auf der Referenz (NovaFaces, Korean Lashlift): Bild und Text als zwei eigene abgerundete Rahmen dicht nebeneinander statt einer Karte. Die Abschnitte „Das erwartet dich“ und „Was dich erwartet“ sollen weg. „Per DM anfragen“ soll bräunlich sein wie dort, aber ohne Kreis um den Pfeil. Bild links und rechts im Wechsel bleibt.
- **Funktioniert:** Die Karte selbst hat keinen Hintergrund mehr. Das Bild ist ein eigener Rahmen, Überschrift und Inhalt bilden zusammen den zweiten (oben bzw. unten abgerundet, aufgeklappt mobil ohne Naht). Abstand am Desktop 10 px, am Handy 8 px. Die Checklisten sind samt CSS entfernt. Der neue `.btn-brown` nutzt die Akzentfarbe `#8A6D57` mit weißer Schrift, beim Hover `#74594a`. Geprüft bei 375, 430 und 1440 px: keine Konsolenfehler, kein horizontales Scrollen.
- **Nicht funktioniert / offen:** Nichts.

### 18.10.2026 · Panel-Look für „Über mich“ und Kontakt
- **Versucht:** Lucas möchte die ganze Seite mehr im Panel-Look wie NovaFaces: abgerundete Flächen dicht nebeneinander. Konkret sollen „Besuch mich im Studio“ und „Öffnungszeiten“ zwei Panels nebeneinander werden, die Öffnungszeiten etwas dunkler. Dasselbe gilt für „Über mich & Studio“.
- **Funktioniert:** In „Über mich“ sind Foto und Text je ein eigenes abgerundetes Panel. Am Desktop füllt das Foto die volle Höhe neben dem Textpanel. Im Kontakt ist der linke Block ein Panel in `--color-surface`, die Öffnungszeiten liegen in einem dunkleren Panel (`#DED5C8`, Trennlinien `#CBBFAF`). Abstand 10 px am Desktop, 8 px am Handy, wie bei den Schulungen. Geprüft bei 375, 430 und 1440 px: keine Konsolenfehler, kein horizontales Scrollen.
- **Nicht funktioniert / offen:** Weitere Abschnitte (Gutscheine, Bewertungen) könnten denselben Look bekommen. Noch nicht umgesetzt.

### 18.10.2026 · Mehr Luft zwischen den Leistungen
- **Versucht:** In einer aufgeklappten Kategorie standen die Leistungen zu dicht, viel Text auf wenig Fläche. Lucas wollte etwa 30 % mehr Abstand.
- **Funktioniert:** Der Innenabstand pro Leistung ist von 14 auf 18 px oben und unten gestiegen. Der Abstand zwischen zwei Leistungen wächst damit von 28 auf 36 px (+29 %). Keine Konsolenfehler, kein horizontales Scrollen bei 375, 430 und 1440 px.
- **Nicht funktioniert / offen:** Nichts.

### 18.10.2026 · Styleguide-Seite
- **Versucht:** Lucas' Aufgabenstellung verlangt neben der Website eine eigene Styleguide-Seite für die Marke: Logo, Farben, Schrift, Bausteine und Arbeitsweise. Das alte `docs/design.html` war veraltet (andere Radien, Space Mono auf Buttons).
- **Funktioniert:** Die neue Seite `styleguide.html` liegt im Repo-Root und ist live erreichbar. Sie lädt dieselbe `css/style.css` wie die Website, deshalb sind alle Farben, Buttons, Badges, Panels, Lorbeer-Badges und das Akkordeon echte Bausteine und keine Nachbauten. Kapitel: Marke, Logo (hell/dunkel, Größen, Schutzzone, Regeln), Farben (12 Töne mit Einsatz und Kontrastwerten nach WCAG), Schrift, Abstände und Radien, Komponenten, Bewegung (Dauern und Kurve), Bildsprache, Sprache, Verfahren. Logo und Lorbeer sind aus `index.html` übernommen. Die Seite ist auf `noindex` gesetzt. Geprüft bei 375 und 1440 px: keine Konsolenfehler, kein horizontales Scrollen.
- **Nicht funktioniert / offen:** Die Kontrastprüfung ergab: Muted `#75695C` auf Surface `#EAE3D8` hat nur 4,2 : 1 und liegt damit knapp unter AA für kleinen Text. Das steht als Hinweis im Styleguide. `docs/design.md` und `docs/design.html` sind weiterhin veraltet.

### 18.10.2026 · Handy: weniger Rundung, Schulung wieder eine Karte, Teilwertungen raus
- **Versucht:** Auf dem Handy sollten die Rahmen von Panels und Fotos etwa 30 % weniger rund sein. Die Schulungen sollen dort wieder eine einzige Karte sein (Bild nicht separat). Unter Bewertungen sollen Service, Sauberkeit und Pünktlichkeit weg.
- **Funktioniert:** Unter 900 px gilt `--rounded-xl` 22 statt 32 px und `--rounded-lg` 17 statt 24 px. Buttons, Badges und Kacheln bleiben unverändert. Die Schulungskarte ist mobil wieder eine Fläche mit Bild oben, am Desktop bleiben es zwei Rahmen. Die drei Teilwertungs-Badges sind entfernt, „5.0 · 26 Bewertungen auf Beautinda“ bleibt. Geprüft bei 375, 430 und 1440 px: keine Konsolenfehler, kein horizontales Scrollen.
- **Nicht funktioniert / offen:** Nichts.

### 18.10.2026 · Handy: Foto im Rahmen bei „Über mich“ und den Schulungen
- **Versucht:** Lucas wollte auf dem Handy „Über mich & Studio“ als einen einzigen Rahmen, in dem das Foto mit etwas Abstand sitzt (Referenzbild), und zwar von Rand zu Rand ohne seitlichen Abstand. Die Schulungskarten sollen dasselbe Prinzip bekommen, aber in der bisherigen Breite: das Foto mit kleinem Abstand links, rechts und oben, alle Ecken rund.
- **Funktioniert:** Unter 900 px ist `.about-grid` selbst die Fläche (ohne Container-Rand, Radius 22 px). Das Foto sitzt 10 px eingerückt mit 12 px Radius, also Außenradius minus Abstand, damit die Rundungen parallel laufen. Bei den Schulungen hat das Foto oben, links und rechts 10 px Abstand und ebenfalls 12 px Radius. Am Desktop bleibt alles wie vorher. Geprüft bei 375, 430 und 1440 px: keine Konsolenfehler, kein horizontales Scrollen. Der Styleguide ist nachgezogen.
- **Nicht funktioniert / offen:** Nichts.

### 18.10.2026 · Schulungs-Kacheln nur mit Kontur
- **Versucht:** Die vier hellen Kacheln in den Schulungskarten (Ratenzahlung, Zertifikat, Starterpaket, Betreuung) sollen keine eigene helle Fläche mehr haben, sondern nur eine dünne Kontur in der Farbe der Karte.
- **Funktioniert:** Die Kacheln sind transparent mit 1 px Kontur `#CBBFAF`, dem gleichen Ton wie die Trennlinien der Öffnungszeiten. Die Fläche hat damit die Kartenfarbe. Geprüft bei 375 und 1440 px: keine Konsolenfehler, kein horizontales Scrollen.
- **Nicht funktioniert / offen:** Nichts.

### 18.10.2026 · Schulungen per Tipp auf den Namen aufklappen
- **Versucht:** Auf dem Handy sollen sich die Schulungskarten auch öffnen, wenn man auf den Namen tippt, nicht nur über den Pfeil-Knopf rechts. So funktionieren auch die Behandlungskategorien.
- **Funktioniert:** Der ganze Kopf der Karte (Badges und Titel) löst jetzt denselben Knopf aus, mit derselben Animation. Ein Tipp auf den Pfeil selbst wird nicht doppelt gezählt. Am Desktop passiert nichts, dort sind die Karten immer offen. Getestet bei 375 und 430 px mit Touch: Titel öffnet, Badge schließt, Pfeil öffnet und schließt. Keine Konsolenfehler, kein horizontales Scrollen.
- **Nicht funktioniert / offen:** Nichts.

### 18.10.2026 · Gutscheine: Bestseller, Geschenk-Icon, Drift am Desktop, versetzt am Handy
- **Versucht:** Lucas wollte die 100-€-Karte etwa 30 % größer als die beiden anderen, mit dem Label „Bestseller“ statt „Gutschein“. Bei 50 € und 150 € soll das Label wegfallen, und auf alle Karten kommt ein Geschenk-Icon. Am Desktop sollen die Karten beim Erreichen des Abschnitts leicht senkrecht auseinanderdriften und beim Weiterscrollen wieder zusammen, ausgelöst durch das Erreichen und nicht an den Scrollweg gekoppelt. Am Handy sollen die Karten schmaler und versetzt stehen (links, rechts, links), 100 € etwas größer.
- **Funktioniert:** Das Geschenk-Icon ist selbst gezeichnet, im Stil der anderen Linien-Icons (1,3 px, Accent), weil Icon-Seiten aus der Cloud nicht erreichbar sind. Das Bestseller-Badge ist eine Pille in Accent mit weißer Schrift. Am Desktop sind die Spalten im Verhältnis 1 : 1,3 : 1, Beträge 2,6 rem und 3,4 rem. Ein IntersectionObserver (40 % sichtbar) setzt `.spread`: Die äußeren Karten sinken 36 px, die mittlere steigt 14 px, in 1,4 s über die CSS-Eigenschaft `translate`. So kommt sich die Bewegung nicht mit dem Einblenden (`transform`) in die Quere. Am Handy sind die Karten 80 % breit, 100 € ist 90 % breit und steht rechts. Gemessen bei 1440 px: drin `36 / −14 / 36 px`, nach dem Wegscrollen wieder 0. Bei 375, 430 und 1440 px keine Konsolenfehler, kein horizontales Scrollen.
- **Nicht funktioniert / offen:** Lucas' Nachricht brach ab bei „dass der 100-Euro-Ding ein bisschen …“. Ich habe „etwas größer“ angenommen. Am Handy gibt es keinen Drift.

### 18.10.2026 · Studio-Collage versetzt wie die Referenz, Zoom beim Hover
- **Versucht:** Die Collage „Arbeiten aus dem Studio“ soll am Desktop versetzt angeordnet sein wie auf Lucas' Referenzbild (NovaFaces: vier Spalten, hohe und kurze Bilder im Wechsel, rechts unten Luft). Beim Hover mit der Maus soll das Bild im Rahmen leicht hineinzoomen, ohne dass sich der Rahmen bewegt.
- **Funktioniert:** Das Raster hat 4 Spalten und 10 Zeilen-Einheiten mit 10 px Abstand. Spalte 1 ist ein hohes Bild über die volle Höhe, Spalte 2 hoch und darunter kurz, Spalte 3 kurz und darunter hoch, Spalte 4 hoch mit Luft darunter. Die Referenz hat 7 Bilder, es gibt aber nur 6 echte, deshalb ist Spalte 1 ein einziges Bild statt zwei. Der Radius sitzt jetzt am Rahmen (`figure`, `overflow:hidden`), das Bild skaliert beim Hover in 0,8 s auf 106 %. Gemessen bei 1024 und 1440 px: Rahmen unverändert, Bild `scale(1.06)`. Zoom nur bei Geräten mit Maus, bei „Bewegung reduzieren“ ohne Übergang. Am Handy bleibt der Wischstreifen. Keine Konsolenfehler, kein horizontales Scrollen.
- **Nicht funktioniert / offen:** Mit einem 7. Foto ließe sich die Referenz genau nachbauen (Spalte 1 kurz und hoch).

### 18.10.2026 · Pinker Glow hinter dem Mauszeiger
- **Versucht:** Lucas wollte einen Effekt wie auf yedeni.com/en/contact: Ein leichter farbiger Schein folgt der Maus, bei uns in Pink. Die Seite war aus der Cloud nicht erreichbar (DNS gesperrt), der Code konnte also nicht gelesen werden. Der Effekt ist nach der üblichen Technik nachgebaut.
- **Funktioniert:** Ein fixierter Kreis (520 px, radialer Verlauf in Pink `#D9A8A4`, nach außen transparent) folgt der Maus. Er läuft per `requestAnimationFrame` mit 12 % des Restwegs pro Frame nach und wirkt dadurch weich. Er erscheint erst bei der ersten Mausbewegung und blendet aus, wenn die Maus das Fenster verlässt. Nur bei Geräten mit Maus (`hover: hover` und `pointer: fine`), nicht bei „Bewegung reduzieren“, nicht auf dem Handy. Gemessen: Nach der Bewegung hängt der Kreis etwa 67 px hinterher und sitzt nach rund 1 s genau unter der Maus.
- **Nicht funktioniert / offen:** Hinter dem Inhalt (`z-index:-1`) war der Glow kaum zu sehen, weil fast die ganze Fläche aus Panels besteht. Jetzt liegt er als Tönung darüber (`mix-blend-mode:multiply`, unter dem Header): Helle Flächen werden zart pink, Text bleibt dunkel. Fotos werden dabei ebenfalls leicht getönt.

### 18.10.2026 · Pinker Glow wieder entfernt
- **Versucht:** Lucas hat den Glow live angesehen und will ihn nicht.
- **Funktioniert:** Element, CSS, JavaScript und die Zeile im Styleguide sind entfernt. Der Eintrag oben bleibt als Dokumentation stehen.
- **Nicht funktioniert / offen:** Nichts.

### 19.10.2026 · Codex · Italiana, zwei Farbwelten und Farbregler
- **Versucht:** Lucas wollte Italiana für wichtige Überschriften, unveränderten Fließtext, ruhige Braun- und Pink-Paletten nach den NovaFaces-Screenshots sowie feine, leicht kontrastierende Rahmen. Getrennte Regler sollten Farben, Helligkeit und Deckkraft direkt auf der Seite abstimmen lassen.
- **Funktioniert:** Italiana lokal eingebunden, Instrument Sans für Fließtext und Bedienelemente erhalten. Vollständige Farbrollen je Palette ersetzen verstreute Einzelwerte, einschließlich Header, Buttons und Hover. Panels und Bildrahmen erhalten 1-px-Konturen. Unter `?tune=1` gibt es je sieben Regler mit lokaler Speicherung, Reset und CSS-Export; der Styleguide verlinkt darauf. Bei 375 und 1440 px kein horizontales Scrollen. Mobiles Menü, Behandlungs-Akkordeon, Kurs-Toggle, getrennte Farbänderung, Speicherung nach Neuladen, Export und Reset im Browser geprüft. Standard-Buttonkontraste rechnerisch 4,67:1 (Braun) und 5,23:1 (Pink). Keine Browserfehler beim Desktop-Test.
- **Nicht funktioniert / offen:** Reglerwerte sind eine persönliche Vorschau; Änderungen werden erst durch Übernahme des Exports und ein Deployment öffentlich. Stark aufgehellte individuelle Einstellungen können den Textkontrast verringern. Die eigene Vorschau ist kein Ersatz für Paulas gestalterische Freigabe.

### 19.10.2026 · Codex · Dezenter Maus-Glow im Panel-Hintergrund
- **Versucht:** Lucas wollte auf Desktop eine kleine, etwas dunklere Farbabweichung hinter der Maus, innerhalb der Inhalts-Panels und auf derselben Ebene wie deren Hintergrundfarbe. Bilder und Schrift sollen nicht überlagert werden.
- **Funktioniert:** Radialer CSS-Hintergrund mit 190 px Radius, maximal 10 % Deckkraft und dem jeweiligen Braun-/Pink-Farbton. Die Hintergrundebene liegt von selbst unter allen Inhalten und wird an den abgerundeten Panelrändern begrenzt. Nur das innerste Panel reagiert; Kurskopf und Kursinhalt erhalten gemeinsame Mauskoordinaten. Positionsupdates werden pro Animationsframe gebündelt. Im Desktop-Browser beide Farbwelten und unveränderte Schriftfarbe geprüft; beim Verlassen verschwindet der Effekt. Bei 375 px kein Glow und kein horizontales Scrollen, keine Browserfehler. Styleguide und Cache-Versionen aktualisiert.
- **Nicht funktioniert / offen:** Keine technischen Blocker. Die dezente Stärke ist eine gestalterische Ausgangseinstellung für Lucas' Beurteilung. Auf Touch-Geräten und bei reduzierter Bewegung bleibt der Effekt aus.

### 19.10.2026 · Codex · Lucas’ exportierte Farbwerte übernommen
- **Versucht:** Die von Lucas übermittelten 14 Reglerwerte exakt als öffentliche Standardpalette setzen.
- **Funktioniert:** Braun und Pink ohne weitere gestalterische Änderungen übernommen. Styleguide, Panel-Glow und Buttons verwenden dieselben Farbvariablen; Browser-Themefarbe und CSS-Cacheversion aktualisiert. Alle 14 Quellwerte auf exakte Übereinstimmung geprüft.
- **Nicht funktioniert / offen:** Nichts. Gespeicherte persönliche Regler-Vorschauen bleiben erhalten; „Zurücksetzen“ lädt die neuen veröffentlichten Standardwerte.

### 19.10.2026 · Farbregler entfernt
- **Versucht:** Lucas hat seine endgültigen Farbwerte geschickt und wollte, dass der Regler danach verschwindet.
- **Funktioniert:** Alle 14 Werte standen schon so in `css/style.css` (Braun 16/38/−1/37/51/100/24, Pink 351/35/−4/32/47/100/22). Entfernt sind `css/color-tuner.css`, `js/color-tuner.js`, ihre Einbindung in `index.html`, der Link „Farben direkt auf der Website anpassen“ und der Regler-Text im Styleguide. Stattdessen nennt der Styleguide die festgelegten Werte. Nebenbei sind im Styleguide-Text drei versehentliche `css/style.css?v=46` wieder zu `css/style.css` geworden. Geprüft bei 375, 430 und 1440 px: keine Konsolenfehler, kein horizontales Scrollen.
- **Nicht funktioniert / offen:** Nichts.

### 19.10.2026 · Panel-Glow größer, stärker und mit Verzögerung
- **Versucht:** Lucas wollte den Maus-Glow in den Panels (von Codex) mit 60 % mehr Fläche, 20 % stärker und so, dass er dem Cursor leicht hinterherläuft.
- **Funktioniert:** Der Radius ist von 190 auf 240 px gewachsen. Die Fläche wächst mit dem Quadrat des Radius, also +60 %. Die Deckkraft ist von 0,10/0,04 auf 0,12/0,048 gestiegen (+20 %). Die gemalte Mitte läuft dem Cursor jetzt per `requestAnimationFrame` nach und holt pro Frame 14 % des Abstands auf. Wechselt der Glow in ein anderes Panel, startet er direkt unter dem Cursor. Gemessen nach einem Sprung um 300 px: kurz danach steht er bei 271/190 statt 450/250, nach 0,8 s genau unter dem Cursor. Bei 375, 430 und 1440 px keine Konsolenfehler, kein horizontales Scrollen.
- **Nicht funktioniert / offen:** Der erste Test schien zu zeigen, dass der Glow nicht anspringt. Ursache war das weiche Scrollen im Test: Jedes Scroll-Event blendet den Glow aus, und das ist Absicht. Falls „60 %“ den Durchmesser meinte, wäre der Radius 304 px.

### 19.10.2026 · Rahmen 20 % schwächer, Italiana ohne engere Laufweite
- **Versucht:** Lucas wollte die feinen Rahmen in Braun und Pink 20 % schwächer. Außerdem fragte er, warum die Italiana auf der Website anders aussieht als in Figma.
- **Funktioniert:** Der Rahmenwert bestimmt die Deckkraft der Rahmenfarbe. Er ist von 24 auf 19,2 (Braun) und von 22 auf 17,6 (Pink) gesunken, also beide −20 %. Das gilt für alle 1-px-Linien, die `--color-border` nutzen, auch die Trennlinien in Listen. Ursache für den anderen Eindruck der Italiana: Auf der Website war sie um −0,015 em enger gesetzt, in Figma läuft sie mit 0 %. Jetzt steht sie auch auf der Website auf 0. Ein künstlicher Fettschnitt ist ausgeschlossen (`font-weight:400`, `font-synthesis:none`). Styleguide und HANDOFF sind nachgezogen. Bei 375, 430 und 1440 px keine Konsolenfehler, kein horizontales Scrollen.
- **Nicht funktioniert / offen:** Die Wortmarke selbst ist keine gesetzte Italiana, sondern bearbeitete Pfade (dünnere Striche, eigenes E). Sie sieht deshalb immer etwas anders aus als Italiana-Text. Ein Skriptfehler hat diesen Logbuch-Eintrag zunächst verhindert, der Commit mit den CSS-Änderungen lief trotzdem. Die Dokumentation ist im Folge-Commit nachgeholt.

### 19.10.2026 · Zwei neue Bilder in der Studio-Collage
- **Versucht:** Lucas hat vier Bilder geschickt und gesagt, sie dürfen unter die Bilder oben gemischt werden, ohne dass alle genutzt werden müssen.
- **Funktioniert:** Eingebaut sind das rote Nageldesign mit Blütenmotiv und Gold sowie die Gesichtsmaske, als `images/nails-art.jpg` und `images/facial-mask.jpg` (1200 px hoch, Kopien in `branding/assets/photos/originals/`). Mit 8 Bildern ist das versetzte Raster jetzt vollständig: Spalte 1 kurz und hoch, 2 hoch und kurz, 3 kurz und hoch, 4 hoch und kurz. Die neuen Bilder liegen zwischen den bisherigen, damit nicht drei Lippenbilder nebeneinanderstehen. Am Handy bleibt der Wischstreifen mit 8 Bildern. Bei 375, 1024 und 1440 px keine Konsolenfehler, kein horizontales Scrollen, der Zoom beim Hover funktioniert weiter.
- **Nicht funktioniert / offen:** Das Vorher/Nachher-Bild der Haut ist nicht verwendet. Es trägt das Wasserzeichen „@skincitylabnyc“, ist also die Arbeit eines anderen Studios und darf nicht als Paulas Ergebnis erscheinen. Das Bild mit Wimpern und Brauen ist noch nicht genutzt. Die Bilder kamen als komprimierte Chat-Anhänge (etwa 1000 px breit); für die Kacheln reicht das. Ob Nageldesign und Gesichtsmaske Paulas eigene Arbeiten sind, ist noch nicht bestätigt.

### 19.10.2026 · Kontakt als Raster mit zwei Raumbildern
- **Versucht:** Lucas hat eine Skizze geschickt: 3 Spalten, 2 Reihen. Oben links der Text „Besuch mich im Studio“, oben Mitte ein Bild, unten links ein Bild, unten Mitte Adresse, Instagram und Buchung, rechts über beide Reihen die Öffnungszeiten. Dazu zwei Raumfotos (Glastüren, rosa Lichtschrank).
- **Funktioniert:** Am Desktop ist die Fläche ein Raster nach der Skizze (Spalten 1 : 1 : 0,9, 10 px Abstand). Der Termin-Button steht beim Text, die Kontaktdaten haben ein eigenes Panel. Am Handy kommen Text und Kontaktdaten zuerst, dann die beiden Bilder als Quadrate nebeneinander, dann die Öffnungszeiten. Auf dem Lichtschrank-Foto war eine Tür mit der Aufschrift „LABOR“ zu sehen. Das Bild ist deshalb auf die runde, beleuchtete Schrankecke zugeschnitten. Ein erster Zuschnitt zeigte nur eine flache Wand und wurde verworfen. Originale liegen in `branding/assets/photos/originals/`. Bei 375, 430, 1024 und 1440 px keine Konsolenfehler, kein horizontales Scrollen.
- **Nicht funktioniert / offen:** Die beiden Fotos zeigen nicht Paulas Studio. Sie sind im HTML als vorläufige Stimmungsbilder markiert und haben ein leeres `alt`, damit sie nicht als Studio beschrieben werden. Sobald es Fotos vom echten Studio gibt, sollten sie ersetzt werden.

### 19.10.2026 · Collage: Brauen oben links, unten rechts frei
- **Versucht:** Lucas wollte das Brauenbild von vorher oben links in der Studio-Collage und das Bild unten rechts ganz aus dem Raster entfernt haben.
- **Funktioniert:** Aus dem Bild mit Wimpern und Brauen ist die untere Hälfte mit der Braue als `images/brow.jpg` zugeschnitten (978 × 578), das Original liegt in `branding/assets/photos/originals/lashes-brows.jpg`. Es ersetzt oben links ein Lippenbild. Das Lippenbild unten rechts ist entfernt. Spalte 4 hat jetzt ein hohes Bild mit Luft darunter, wie in der ursprünglichen Referenz. Die Collage hat 7 Bilder, am Handy auch. Bei 375, 1024 und 1440 px keine Konsolenfehler, kein horizontales Scrollen.
- **Nicht funktioniert / offen:** Wie bei den anderen Chat-Bildern ist noch nicht bestätigt, dass die Braue Paulas Arbeit ist.

### 19.10.2026 · Bewertungen: Panel-Abstände wie im Kontakt, „Alle Bewertungen“-Panel
- **Versucht:** Lucas wollte zwischen den Bewertungs-Panels denselben Abstand wie im Kontakt-Raster, dazu eine weitere Bewertung und ein etwas dunkleres Panel „Alle ansehen“.
- **Funktioniert:** Der Abstand ist jetzt 8 px am Handy und 10 px am Desktop. Am Desktop stehen die Panels in 3 Spalten. Das neue Panel „Alle Bewertungen“ (5.0 ★, „Alle 26 Bewertungen auf Beautinda ansehen ↗“) ist als Ganzes ein Link und ersetzt den bisherigen Button darunter. Es nutzt `--color-surface-deep` (wie die Öffnungszeiten) und füllt am Desktop die letzten zwei Spalten. Die erste Fassung war nicht dunkler, weil die allgemeine `.review`-Regel weiter unten stand. Behoben mit `.review.review-all`. Bei 375, 430, 1024 und 1440 px keine Konsolenfehler, kein horizontales Scrollen.
- **Nicht funktioniert / offen:** Die zusätzliche Bewertung fehlt. Auf der Seite stehen schon alle vier echten Zitate aus `docs/prd.md`, Beautinda ist aus der Cloud gesperrt, und Bewertungen werden nicht erfunden. Kommt ein fünfter echter Text, wird er vor dem Panel eingefügt und `.review-all` verliert die Doppelspalte (3 + 3).

### 19.10.2026 · Adresse zweizeilig, „Erfahrung · 5 Jahre“ statt „Status“
- **Versucht:** Im Kontakt rutschte die Adresse unter das Label „Adresse“. Lucas wollte das Label links und „München“ in der Zeile darunter, rechtsbündig. In „Über mich“ sollte „Status · Top Rated · Beautinda“ durch die 5 Jahre Erfahrung ersetzt werden.
- **Funktioniert:** Die Adresszeile bricht nicht mehr um (`.fact-address`). Rechts steht „Fürstenrieder Str. 11,“ und darunter „München ↗“, beides als ein Link. In „Über mich“ steht jetzt „Erfahrung · 5 Jahre“, die Zahl hatte Lucas schon für die Auszeichnungen genannt. Bei 375, 430, 1024 und 1440 px keine Konsolenfehler, kein horizontales Scrollen.
- **Nicht funktioniert / offen:** Lucas' Nachricht endete mit „Structure the …“. Der Rest fehlt noch.

### 19.10.2026 · Kontakt flacher, „Termin buchen“ bei den Öffnungszeiten; Glow nur hinter den Bewertungen
- **Versucht:** Lucas wollte im Kontakt „Termin buchen“ unter den Öffnungszeiten und die beiden Bilder breiter und flacher, damit die ganze Fläche niedriger wird. Bei den Bewertungen soll nur die Fläche dahinter leuchten, nicht die einzelnen Bewertungs-Panels.
- **Funktioniert:** Der Button sitzt am Desktop unten im Öffnungszeiten-Panel, am Handy direkt unter der Tabelle. Die Spalten sind jetzt 1,2 : 1,2 : 0,85 statt 1 : 1 : 0,9, die Mindesthöhe der Bilder ist 220 statt 280 px. Weil der Button aus dem Textpanel raus ist, ist die obere Reihe niedriger. Die erste Fassung hatte den Button nicht unten, weil die allgemeine Regel nach der Desktop-Regel stand. Behoben mit `.hours .hours-actions`. Die Bewertungs-Panels sind aus der Glow-Auswahl entfernt. Gemessen: Über einem Panel leuchtet nur `.reviews`. Bei 375, 430, 1024 und 1440 px keine Konsolenfehler, kein horizontales Scrollen.
- **Nicht funktioniert / offen:** Nichts.

### 19.10.2026 · „Erfahrung“ um die Weiterbildungen ergänzt
- **Versucht:** Lucas wollte in „Über mich“ bei „Erfahrung · 5 Jahre“ die 4 Weiterbildungen ergänzen.
- **Funktioniert:** Die Zeile lautet jetzt „Erfahrung · 5 Jahre & 4 Weiterbildungen“. Die Zahlen stammen von Lucas, wie bei den Auszeichnungen. Bei 375, 430 und 1440 px keine Konsolenfehler, kein horizontales Scrollen.
- **Nicht funktioniert / offen:** Nichts.

### 19.10.2026 · Lorbeerkränze wachsen beim Scrollen
- **Versucht:** Die drei Lorbeer-Auszeichnungen sollen sich öffnen, wenn man den Abschnitt erreicht: Sie wachsen in etwa einer Sekunde aus der Mitte, ausgelöst durch das Erreichen und nicht an den Scrollweg gekoppelt.
- **Funktioniert:** Ein IntersectionObserver (35 % sichtbar) setzt einmalig `.grown`. Die Kränze wachsen dann in 1 s von 45 % auf 100 % und blenden ein. Die drei sind um je 0,15 s versetzt, Zahl und Text erscheinen danach. Gemessen nach 0,4 s: 0,93 / 0,82 / 0,56, nach 1,6 s alle fertig. Den Startzustand setzt ein kleines Skript im `<head>` (`html.js`), damit die Kränze nicht erst groß erscheinen und dann schrumpfen. Ohne JavaScript oder mit „Bewegung reduzieren“ stehen sie sofort fertig da. Bei 375 und 1440 px keine Konsolenfehler.
- **Nicht funktioniert / offen:** Die erste Fassung setzte die Startklasse erst per JavaScript. Dadurch schrumpften die Kränze nach dem Laden sichtbar, bevor sie wuchsen. Behoben.

### 19.10.2026 · Header blendet über pinken Abschnitten zu Pink
- **Versucht:** Liegt die Navigationsleiste über einem pinken Bereich, soll sie weich zu Pink überblenden und beim Verlassen zurück, in etwa 1 s.
- **Funktioniert:** Im Header liegt eine zusätzliche Schicht `.header-tint` mit der Pink-Palette (`theme-pink`). Sie liegt über dem braunen Hintergrund und blendet per `opacity` in 1 s ein und aus. Ein IntersectionObserver beobachtet eine 1 px hohe Linie auf Höhe der Header-Mitte und setzt `.over-pink`, solange Behandlungen oder Bewertungen darunter liegen. Bei einer Größenänderung des Fensters wird die Linie neu berechnet. Die Schicht kopiert auch den mobilen Verlauf, damit es am Handy gleich aussieht. Gemessen bei 375 und 1440 px: oben 0, in Behandlungen nach 0,3 s etwa 0,45 und nach 1,2 s 1, in Schulungen 0, in Bewertungen 1. Bei „Bewegung reduzieren“ ohne Übergang. Keine Konsolenfehler, kein horizontales Scrollen.
- **Nicht funktioniert / offen:** „Mit einer Verzögerung von 1 Sekunde“ ist als 1 s Überblendung umgesetzt, nicht als 1 s Wartezeit vor dem Start.

### 19.10.2026 · Glow wirkt auch auf die Fläche hinter einem Panel
- **Versucht:** Hovert man über ein Panel, das auf einer anderen leuchtenden Fläche liegt (zum Beispiel eine Kategorie auf dem pinken Behandlungs-Hintergrund), wurde nur das obere Panel dunkler. Lucas wollte, dass die Fläche darunter trotzdem an der Cursor-Stelle dunkler wird, als läge der Cursor direkt auf ihr.
- **Funktioniert:** Der Glow sammelt jetzt alle passenden Flächen vom Panel unter dem Cursor bis zum äußersten Abschnitt und malt den Schein auf jeder an derselben Stelle. Gemessen: Über „Permanent Make-up“ leuchten die Kategorie und `.services`. Über einer Bewertung leuchtet nur `.reviews`, weil die Bewertungs-Panels seit vorhin ausgenommen sind. Bei den Schulungen leuchten Kopf und Inhalt zusammen. Keine Konsolenfehler.
- **Nicht funktioniert / offen:** Nichts.

### 19.10.2026 · Hover-Linie unter beiden Adresszeilen
- **Versucht:** Die Hover-Linie unter der zweizeiligen Adresse lief nur unter der zweiten Zeile, dafür über die volle Blockbreite. Lucas wollte unter jeder Zeile eine eigene Linie, so lang wie der Text.
- **Funktioniert:** Dieser Link ist jetzt `inline` statt `inline-block`, und die Linie ist ein Hintergrundverlauf mit `box-decoration-break: clone`. So bekommt jede Zeile ihre eigene Linie, die wie die anderen Hover-Linien von der Mitte wächst (0,35/0,45 s). Gemessen: zwei Zeilenrechtecke mit 138 und 81 px, jede mit eigener Linie. Die erste Fassung griff nicht, weil die allgemeine Hover-Linien-Regel weiter unten steht. Behoben mit `.fact.fact-address a`.
- **Nicht funktioniert / offen:** Nichts.

### 19.10.2026 · Pinker Header deutlicher
- **Versucht:** Lucas meldete, der pinke Header funktioniere nicht.
- **Funktioniert:** Technisch lief der Wechsel, er war aber kaum zu sehen. Gemessen: RGB 245/234/233 ohne und 242/227/228 mit Tönung. Der Header ist zu 68 % deckend und lag ohnehin über einer pinken Fläche. Die Tönung nutzt jetzt die pinke Flächenfarbe `--color-surface` mit 90 % Deckkraft, auch im mobilen Verlauf. Gemessen danach: 233/210/213 gegenüber 245/234/233, im Screenshot klar als Pink erkennbar. Keine Konsolenfehler.
- **Nicht funktioniert / offen:** Safari konnte hier nicht getestet werden (nur Chromium in der Cloud).

### 19.10.2026 · Glow setzt schon in der Nähe eines Panels ein
- **Versucht:** Der Glow soll auch wirken, wenn der Cursor außerhalb einer Fläche ist. Nähert man sich, soll die Fläche allmählich dunkler werden statt beim Betreten plötzlich zu springen.
- **Funktioniert:** Der Glow sucht nicht mehr nach dem Panel unter dem Cursor. Er malt jede Glow-Fläche an, deren Rand weniger als 240 px (= Radius des Verlaufs) von der Glow-Mitte entfernt ist, und zwar an genau dieser Stelle. Nähert man sich, erscheint der Schein zuerst nur am Rand und wird mit kleinerem Abstand kräftiger. Verschachtelte Flächen leuchten weiterhin mit. Beim Scrollen wird neu gemalt statt gelöscht, damit der Schein bei ruhendem Cursor nicht verschwindet. Gemessen: 150 px über dem Kontakt-Panel ist es schon beleuchtet, 300 px darüber nicht. Über einer Kategorie leuchten Kategorien und `.services`. Keine Konsolenfehler.
- **Nicht funktioniert / offen:** Nichts.

### 19.10.2026 · Schulungstexte gekürzt, „Alle Bewertungen“ dunkler
- **Versucht:** Lucas wollte die Texte in den Schulungskarten kürzer haben und das „Alle Bewertungen“-Panel etwas dunkler.
- **Funktioniert:** Die vier Absätze sind auf ihren Kern gekürzt, ohne neue Aussagen. Lashlift: „Lerne Korean Lashlift, die neueste Technik auf dem Markt, in Theorie und Praxis.“ und „Für den Einstieg in die Beauty-Branche oder als Ergänzung deines Angebots.“ Masterclass: Die fette Zeile bleibt, danach „Perfektioniere deine Technik und kreiere Ergebnisse, die für sich sprechen.“ und „Technik und Verständnis, mit denen du dich langfristig weiterentwickelst. Für Einsteigerinnen und alle, die ihre Fähigkeiten perfektionieren möchten.“ Das Panel mischt jetzt 14 % Akzentfarbe in `--color-surface-deep`. Bei 375, 430 und 1440 px keine Konsolenfehler, kein horizontales Scrollen.
- **Nicht funktioniert / offen:** Paula sollte die gekürzten Texte noch freigeben. Die Originale stehen in der Git-Historie.

### 19.10.2026 · Header: nur Schrift und Buttons werden pink, nicht die Leiste
- **Versucht:** Lucas hatte den pinken Header anders gemeint: Nicht die Leiste soll pink werden, sondern Schrift, Logo und Buttons darauf sollen von Braun zu Pink wechseln.
- **Funktioniert:** Die pinke Schicht `.header-tint` ist entfernt. `.site-header.over-pink` setzt jetzt nur die Text-, Akzent- und Button-Farben auf die Pink-Palette (gleiche Formeln wie die Farbrollen, mit den Pink-Werten). Der Hintergrund `--color-background` bleibt unverändert. Logo, Nav-Links, Instagram-Knopf und „Termin buchen“ blenden Farbe, Hintergrund und Rahmen in 1 s über. Gemessen bei 1440 px: Logo von RGB 116/84/73 zu 99/64/70, Button von 161/116/99 zu 147/93/101, Leiste unverändert. Der IntersectionObserver von vorher bleibt. Bei „Bewegung reduzieren“ ohne Übergang. Keine Konsolenfehler.
- **Nicht funktioniert / offen:** Die 1-s-Übergänge im Header gelten auch für den Hover der Buttons dort. Der Hover wirkt dadurch etwas träger als im Rest der Seite.

### 19.10.2026 · Handy: Kalender- und Menüknopf in Braun bzw. Pink
- **Versucht:** Die beiden Knöpfe im mobilen Header (Termin und Menü) waren hell. Sie sollen wie die anderen Header-Knöpfe braun sein und über pinken Abschnitten pink.
- **Funktioniert:** Beide haben jetzt `.icon-btn-primary`, also die Button-Farbe mit hellem Symbol. Über Behandlungen und Bewertungen wechseln sie mit dem übrigen Header in 1 s zu Pink. Geprüft bei 375 und 430 px: keine Konsolenfehler, kein horizontales Scrollen.
- **Nicht funktioniert / offen:** Nichts.

### 19.10.2026 · Übergabe aus der Cloud-Sitzung
- **Versucht:** Lucas möchte nicht mehr in der Cloud weiterarbeiten, sondern in einem normalen Chat auf seinem Mac.
- **Funktioniert:** `docs/HANDOFF.md` ist auf den aktuellen Stand gebracht: Aufbau aller Abschnitte, Cache-Versionen, Glow, pinker Header, Bildquellen mit offenen Rechtefragen, offene Punkte (5. Bewertung, Freigabe der gekürzten Schulungstexte, echte Studiofotos, veraltetes Logbuch-Ende, Abgleich mit `kurs/KURS.md`). Ein neuer Chat startet mit `git pull` und dieser Datei. Beim Umbau war der Abschnitt „Gestaltung“ kurz verloren gegangen. Er ist aus Git wiederhergestellt und aktualisiert.
- **Nicht funktioniert / offen:** Ein Chatverlauf lässt sich nicht als lokaler Chat weiterführen, nur die Arbeit über das Repo.

### 19.10.2026 · Styleguide: Prinzip, Moodboard, Farbbedeutung, Anwendung (Claude lokal)
- **Versucht:** Claude hat den Styleguide gegen Ammers Abgabeliste vom 15.10. geprüft. Es fehlten Moodboard, die Bedeutung der Farben, ein klar benanntes Gestaltungsprinzip und eine Visualisierung der Anwendung. Lucas: „Mach die fehlenden Styleguide-Punkte.“ Vorher wurde das Markenprofil committet.
- **Funktioniert:** Vier neue Abschnitte in `styleguide.html`. **02 Gestaltungsprinzip „Die Mitte“** (aus dem Markenprofil übernommen): Das E im Logo mit Mittelachse, dazu drei laufende Beispiele aus der Website (Hover-Linie wächst aus der Mitte, Lorbeerkranz öffnet sich aus dem Zentrum, Kategorie gleitet in die Bildschirmmitte) und vier Regeln samt „Test ohne Logo“. **03 Moodboard** aus Paulas Fotos, den zwei Raum-Referenzen (als Referenz beschriftet), Schrift-, Farb- und Wortkacheln. Das Brauenfoto ist bewusst nicht dabei, weil die Rechte offen sind. **Farben:** Bedeutung je Farbwelt (Braun = Studio und Paula, Pink = Behandlung und Ergebnis, Taupe = Wand aus dem Porträt) und Harmonie mit Farbkreis: 16° und 351° liegen 25° auseinander, die Sättigung ist fast gleich, also eine analoge Harmonie. **11 Anwendung:** Handy mit der echten Website als iframe, Visitenkarte und Terminkarte, Gutschein 100 €, Instagram-Beitrag, alles direkt aus den CSS-Variablen gebaut. Geprüft bei 375 und 1440 px: kein horizontales Scrollen, keine Konsolenfehler.
- **Nicht funktioniert / offen:** Das E und die Logos blieben zuerst unsichtbar. Ursache: Das äußere SVG hatte dieselbe verschobene viewBox wie das Symbol, dadurch lag die Grafik außerhalb des Bildes. Behoben mit `viewBox="0 0 …"`. Die Mockups sind gerenderte HTML-Szenen, keine Fotos. Für „Foto und/oder Video“ fehlt noch ein echtes Foto- oder Video-Mockup (z. B. per KI-Bildgenerierung oder Bildschirmaufnahme).

### 19.10.2026 · Workflow-Ende neu, Logo-Prompt mit Bewertungskriterien (Claude lokal)
- **Versucht:** Die Abschnitte Werkzeuge, Wichtige Prompts, Wendepunkte und Fazit beschrieben noch den ersten Cormorant-Entwurf. Außerdem fehlte aus der Aufgabe vom 12.10. der Logo-Prompt mit Bewertungskriterien.
- **Funktioniert:** Claude hat das ganze Logbuch ausgewertet und die vier Abschnitte nach Ammers Vorlage neu geschrieben, Titel jetzt „Kurzprojekt 1 (Identität) und 2 (Website)“. Neu ist `branding/logo-prompt.md`: ein nachträglich formulierter Prompt, neun Kriterien mit Prüfmethode und eine gemessene Bewertung des finalen Logos. Ergebnis: Mitte, Gleichmaß und Technik sind erfüllt. Nicht erfüllt sind die Lesbarkeit klein (Mittelstrich des E im Header nur 0,2 px breit) und das Wortbild (Wortabstand 0,79 × Versalhöhe).
- **Nicht funktioniert / offen:** Der Prompt ist rückwirkend formuliert, das Logo ist nicht aus ihm entstanden. So steht es auch in der Datei. Der Charakter-Test mit fremden Personen (K6) ist nicht gemacht. Ob es eine Kleinfassung für den Header gibt, entscheidet Lucas.

### 19.10.2026 · Kleinfassung des Logos für den Header (Claude lokal)
- **Versucht:** Die Bewertung im Logo-Prompt zeigte: Im Header ist der Mittelstrich des E nur 0,2 px breit, der Wortabstand zu groß. Lucas: „Entwirf eine Kleinfassung für den Header: Mittelstrich breiter, Wortabstand enger, zum Vergleich neben dem Original.“
- **Funktioniert:** Drei Fassungen in `branding/assets/logo-small/`, alle auf der normalen statt der dünnen Strichstärke, Mittelstrich 1,75 statt 0,56: A nur kräftiger, B mit Wortabstand 0,5 × Versalhöhe (E dafür 1,5 % neben der Mitte), C mit Wortabstand −4 und A/U/T/Y je 1 enger (E bleibt exakt mittig). Die Vergleichsseite `vergleich.html` zeigt alle vier in Echtgröße im Header, über Pink und als gerastertes Pixelbild. Gemessen in diesem Pixelbild: Der Mittelstrich erreicht im Original 20 % des vollen Kontrasts, in den Kleinfassungen 61 bis 70 %. Bei 375 und 1440 px kein horizontales Scrollen, keine Konsolenfehler.
- **Nicht funktioniert / offen:** Auf einem echten Handy-Display ist es nicht angesehen. Claude empfiehlt C, die Wahl trifft Lucas. Die Website ist unverändert.

### 19.10.2026 · Dynamisches Logo, erster Prototyp (Claude lokal)
- **Versucht:** Lucas: „danach direkt weiter machen mit dem nächsten Schritt“. Offen aus Kurzprojekt 1 waren das dynamische Logo und die Animation, die auf ihre Umgebung reagiert. Claude hat dafür einen Prototyp auf dem Gestaltungsprinzip „Die Mitte“ gebaut, ohne vorher Varianten abzufragen.
- **Funktioniert:** `branding/dynamic-logo/index.html`. Zwei Reize aus der Umgebung: (1) Maus, Finger oder die Neigung des Handys lenken den Mittelstrich des E bis 14° aus, eine gedämpfte Feder holt ihn exakt auf die Achse zurück. (2) Die Uhrzeit in München (Europe/Berlin) gegen die Öffnungszeiten aus `docs/prd.md` (Mo–Fr 10–20 Uhr): Ist das Studio offen, steht der Mittelstrich voll und die Seite wechselt in die Pink-Welt (`.theme-pink`). Ist es geschlossen, steht der Strich auf einem Drittel und die Seite bleibt braun, mit 1 s Übergang. Eine Simulation (Wochentag, Uhrzeit) erlaubt die Vorführung im Kurs, außerdem eine Header-Vorschau mit 112 und 96 px. Bei „Bewegung reduzieren“ schwingt nichts. Gemessen: Auslenkung bis etwa 9° bei schneller Bewegung, danach Rückkehr gegen 0°. Mo 3:44 echt = geschlossen, Mo 11:00 simuliert = offen und pink. Bei 375 und 1280 px kein horizontales Scrollen, keine Konsolenfehler.
- **Nicht funktioniert / offen:** Der Mittelstrich mit 0,56 Einheiten war als bewegtes Teil kaum zu sehen, im Prototyp ist er deshalb 1,75 breit. Das Vorschaufenster lief mit etwa 4 Bildern pro Sekunde, Federgefühl und Neigung auf iPhone/Android sind nicht getestet. Noch nicht im Styleguide und nicht auf der Website. Ob das Konzept trägt, entscheidet Lucas, eventuell mit Ammer.

### 19.10.2026 · Kleinfassung C auf der Website, dynamisches Logo im Styleguide (Claude lokal)
- **Versucht:** Lucas: „Nimm Kleinfassung C für den Header auf der Website und nimm das dynamische Logo in den Styleguide auf.“
- **Funktioniert:** Header, mobiles Menü und Footer zeigen das Logo alle mit 96/112 px, deshalb steht C an allen drei Stellen (Regel aus dem HANDOFF: Logo immer an allen drei Stellen ersetzen). Gemessen: 96 × 28 px am Handy, 112 × 33 px am Desktop, knapp 1 px höher als vorher. Kein horizontales Scrollen, keine Konsolenfehler. Im Styleguide zeigen „Größen“ bei 96 und 112 px jetzt C, dazu die Regel „bis 160 px Kleinfassung“. Neuer Unterabschnitt „Dynamisches Logo“ mit Live-Fläche (Feder zur Mitte, Öffnungszeiten, Simulation). Drei veraltete Logo-Regeln korrigiert: Logofarbe ist die Textfarbe der Farbwelt statt „Fast-Schwarz #221C16“, Pink ist in der Pink-Welt erlaubt, das E darf sich nur im dynamischen Logo ändern. Styleguide nur am Desktop geprüft (Lucas' Regel).
- **Nicht funktioniert / offen:** Auf einem echten Handy ist das neue Header-Logo nicht angesehen. In Figma liegt C noch nicht.

### 19.10.2026 · Dynamisches Logo im Website-Header (Claude lokal)
- **Versucht:** Lucas: „Bau das dynamische Logo in den Website-Header ein (Feder + Öffnungszeiten), ruhig und dezent.“ Claude hat den Farbwechsel bewusst weggelassen: Der Header wird schon über den pinken Abschnitten pink, ein zusätzliches Pink während der Öffnungszeiten hätte diese Bedeutung überlagert. Die Neigung am Handy fehlt ebenfalls, weil iOS dafür eine Erlaubnisabfrage zeigt.
- **Funktioniert:** Nur im Header-Logo ist der Mittelstrich eine eigene Gruppe. CSS: `.site-header.studio-closed` kürzt ihn auf 32 % (Drehpunkt unten mittig über `transform-box: fill-box`), Übergang 1 s. JS am Ende von `main.js`: Öffnungszeiten nach Münchner Uhrzeit, jede Minute neu. Eine Feder (max. 8°) reagiert auf Mausbewegung (der Strich bleibt wie ein Stab etwas zurück) und auf Scrollgeschwindigkeit, läuft nur bei Bewegung und bei „Bewegung reduzieren“ gar nicht. Gemessen: Geschlossen 2,55 statt 7,96 px hoch, Fußpunkt und Mitte unverändert. Scrollen kippt auf etwa −6°, nach 1 s noch etwa 1°. Maus nach rechts −5,9°. Bei 375 und 1440 px kein horizontales Scrollen, keine Konsolenfehler. CSS v61, JS v35.
- **Nicht funktioniert / offen:** Das Vorschaufenster war ausgeblendet. Dort laufen weder Transitionen noch Animationsframes oder Scroll-Events. Getestet wurde deshalb mit synthetischen Events und einem Timer statt `requestAnimationFrame`. Wie es sich auf einem echten Gerät anfühlt, ist nicht gesehen. Dezent heißt hier auch: Ohne Erklärung erkennt kaum jemand, dass der kurze Strich „geschlossen“ bedeutet. Feiertage werden nicht berücksichtigt.

### 19.10.2026 · Dynamisches Logo nur noch im Styleguide (Claude lokal)
- **Versucht:** Lucas: „integriere das in den Styleguide, nicht eine separate Seite“. Gemeint war die Prototyp-Seite `branding/dynamic-logo/`.
- **Funktioniert:** Der Styleguide-Abschnitt „Dynamisches Logo“ hat jetzt alles, was die Seite konnte, außer der Handy-Neigung: große Live-Fläche (volle Fassung, 14°, Pink bei Öffnung), Uhrzeit-Simulation und neu zwei Header-Vorschauen mit Kleinfassung C bei 112 und 96 px, die wie auf der Website nur die Höhe ändern und mit 8° mitkippen. Die Prototyp-Seite ist gelöscht (`git rm`, bleibt in der Historie). Gemessen: geschlossen 13,24/2,97/2,55 px, offen 41,38/9,28/7,96 px Strichhöhe (Fläche/112/96 px), bei Mausbewegung 9,5° groß und 5,4° in den Headern. Desktop 1440 px ohne horizontales Scrollen und ohne Konsolenfehler.
- **Nicht funktioniert / offen:** Den Neigungs-Knopf gibt es nicht mehr, weil der Styleguide nur für den Desktop gilt. Die Vergleichsseite der Kleinfassungen (`branding/assets/logo-small/vergleich.html`) ist weiterhin eine eigene Seite.

### 19.10.2026 · Kleinfassungs-Vergleich im Styleguide (Claude lokal)
- **Versucht:** Lucas: „Integriere die Vergleichsseite der Kleinfassungen auch in den Styleguide und lösche die separate Seite.“
- **Funktioniert:** Neuer Unterabschnitt „Kleinfassung: Vergleich“ im Logo-Abschnitt (`styleguide.html#kleinfassung`), vor der Schutzzone: vier Karten (Original, A, B, C) mit 96 und 112 px, gerastertem Pixelbild, großer Ansicht mit Mittelachse und Messwerten. C ist als „Auf der Website“ markiert. Der Hinweis unter „Größen“ verlinkt jetzt auf diesen Anker. `vergleich.html` ist gelöscht (bleibt in der Git-Historie), das README in `logo-small/` ist angepasst. Bei 1440 px kein horizontales Scrollen, keine Konsolenfehler, alle vier Pixelbilder gerendert.
- **Nicht funktioniert / offen:** Nichts.

### 19.10.2026 · Mittelstrich wächst beim Hover statt nach Öffnungszeiten (Claude lokal)
- **Versucht:** Lucas: Der mittlere Strich soll nicht mehr je nach Tageszeit wachsen, sondern beim Hovern mit der Maus. Die bisher höchste Stufe ist die normale, beim Hover wächst er auf das Doppelte.
- **Funktioniert:** Öffnungszeiten-Logik aus `main.js`, CSS und Styleguide entfernt, ebenso Simulation, Statuszeile und Pink-Wechsel der großen Fläche. Normal steht der Strich in voller Höhe (22 Einheiten), beim Hover `scaleY(2)` nach oben, der Fuß bleibt (0,45 s hinein, 0,35 s zurück, wie die Hover-Linien). Website-Header, große Styleguide-Fläche und die Header-Vorschauen verhalten sich gleich, die Feder bleibt. Gemessen: Header 9,28 → 18,57 px, Oberkante bleibt unter den E-Stämmen, nach dem Wegziehen wieder 9,29 px. Styleguide-Fläche 41,38 → 82,75 px. Am Handy kein Hover, 7,96 px. Keine Konsolenfehler, kein horizontales Scrollen. CSS v62, JS v36.
- **Nicht funktioniert / offen:** Auf Touch-Geräten wächst nichts, dort bleibt nur die Feder beim Scrollen. Das Logo reagiert damit nicht mehr auf Daten (Uhrzeit), sondern nur noch auf Interaktion. Für Ammers „Animation, die auf ihre Umgebung reagiert“ zählen jetzt Maus und Scrollen als Umgebung.

### 19.10.2026 · Rahmen um die Collage behoben, Feder des Mittelstrichs entfernt (Claude lokal)
- **Versucht:** Lucas sah auf paula-maher.de „manchmal einen komischen Border“ um die Bilder bei „Arbeiten aus dem Studio“ (Screenshot). Danach: „remove the sideways movement of the middle line of the E in the logo“.
- **Funktioniert:** Der Rahmen war der Fokusrahmen des Bilderstreifens: `tabindex="0"` (für das seitliche Scrollen per Tastatur am Handy) plus `.strip:focus-visible`. Nach einem Klick oder Tab bekam der Streifen den Fokus. Jetzt setzt `main.js` den tabindex nur, solange der Streifen scrollbar ist. Gemessen: Handy tabindex 0 (1566 > 375 px), Desktop kein tabindex, Fokus nicht möglich. Die Feder (Kippen bei Maus und Scrollen) ist aus `main.js` und dem Styleguide entfernt. Der Mittelstrich wächst nur noch beim Hover auf seiner Achse (Header 9,28 → 18,57 px, Mitte unverändert). CSS v63, JS v38. Keine Konsolenfehler.
- **Nicht funktioniert / offen:** In Safari am echten Gerät ist der Rahmen-Fix nicht nachgestellt, der Screenshot kam aus Safari. Das Logo reagiert jetzt nur noch auf Hover, auf Touch-Geräten bewegt es sich gar nicht.

### 19.10.2026 · Linie unter geöffneter Kategorie bleibt (Claude lokal)
- **Versucht:** Lucas: „wenn eine Dienstleistungskategorie geöffnet ist, lass die Linie drunter, auch wenn die Maus weg geht.“
- **Funktioniert:** Am Handy gab es das schon (`@media(hover:none)`). Neu gilt `.accordion details[open] summary h3::after{transform:scaleX(1)}` für alle Geräte. Die Regeln fürs Zuklappen am Handy stehen danach und gewinnen dort weiter. Gemessen bei 1440 px: geöffnete Kategorie `scaleX(1)` ohne Hover, geschlossene `scaleX(0)`. Bei 375 px unverändert. CSS v64, Styleguide-Text angepasst.
- **Nicht funktioniert / offen:** Nichts.

### 19.10.2026 · Codex · Drei neue SVG-Logoalternativen
- **Versucht:** Lucas bat um drei neue Logoentwürfe als SVG direkt im Chat: breite Wortmarke, kompaktes Monogramm und weiches Studio-Emblem.
- **Funktioniert:** Drei getrennte Richtungen in `branding/assets/pm-beauty-logo/versions/v7/`: Editorial mit Italiana und Namenszusatz, ineinandergreifendes PM in Pink und individuell gezeichnetes kleines pm im offenen Oval. Schrift in Pfade umgewandelt; transparente SVGs plus Vorschauen auf der Seitenfarbe. Alle SVGs als XML geprüft und alle drei gerenderten Vorschauen visuell kontrolliert. Bisherige Logo-Versionen erhalten; das Website-Logo wurde nicht ersetzt.
- **Nicht funktioniert / offen:** Für die Instrument-Sans-WOFF2 musste die vorhandene Python-Umgebung um Brotli ergänzt werden. Auswahl und Freigabe durch Lucas/Paula stehen aus; Kleinstgrößen sind noch nicht optimiert.

### 19.10.2026 · Codex · Beauty-Logo-Recherche und drei weitere Varianten
- **Versucht:** Lucas wollte vor einer neuen Runde Beauty-Salon-Logos recherchieren. Projektseiten von Kriss, Moiselle und Hani Nails gelesen, deren Logos im Browser visuell verglichen; FACEGYM als zusätzliche typografische Referenz aus der Bildsuche.
- **Funktioniert:** Drei neue Richtungen in `branding/assets/pm-beauty-logo/versions/v8/`: Blüte (eigenes Symbol), Soft Type (kräftige Kleinbuchstaben) und Kontur (eigenes Gesichtsprofil). Übernommen wurden Gestaltungsprinzipien, keine fremden Zeichen oder Logo-Pfade. Alle drei Entwürfe in Paulas Farben als SVG mit Pfadschrift, plus Vorschauen und dokumentierte Quellen. SVG-Struktur geprüft und gerenderte Vorschauen visuell kontrolliert.
- **Nicht funktioniert / offen:** Ein Referenzbild ließ sich über die Websuche zunächst nicht laden, im Browser war es sichtbar. Auswahl und Freigabe bleiben offen; Namenszusätze brauchen für kleine Anwendungen eine eigene Adaption.

### 19.10.2026 · Markenprofil als Kurzfassung im Styleguide (Claude lokal)
- **Versucht:** Lucas wollte das Markenprofil als Kurzfassung mit Fokus auf die Kernwerte, als eigene Seite, erreichbar über einen dunklen Knopf oben rechts im Styleguide.
- **Funktioniert:** Neue Seite `markenprofil.html` im Look des Styleguides: Markenkern als dunkle Fläche („Präzise Schönheit, die bleibt.“ mit Paulas Leitsatz), die drei Werte groß als Karten, jeweils mit „Sichtbar in der Gestaltung“, dazu Charakter mit Tonalität und Abgrenzung mit der Begründung aus dem KI-Marktcheck. Alle Aussagen kommen aus `branding/markenprofil.md`, ohne neue Fakten. Der Pink-Widerspruch des Profils („höchstens eine pinke Fläche pro Ansicht“) ist in der Kurzfassung durch die heutige Regel ersetzt (Pink nur für Behandlungen und Bewertungen). Im Styleguide steht oben rechts ein dunkelbrauner Knopf „Markenprofil ↗“. Geprüft bei 1440 px: kein horizontales Scrollen, keine Konsolenfehler.
- **Nicht funktioniert / offen:** Die Langfassung `branding/markenprofil.md` sagt beim Pink noch das Alte und sollte angeglichen werden. Die Werte-Karten habe ich nur über das DOM geprüft, nicht optisch.

### 19.10.2026 · Styleguide präziser, Kategorien als Seitenleiste (Claude lokal)
- **Versucht:** Lucas fand den Styleguide zu lang und wollte die Kategorien links als Seitenleiste.
- **Funktioniert:** Gemessen 18,2 Bildschirmhöhen bei 1440 px. Gekürzt: Abschnitt „Verfahren“ raus (gehört ins Logbuch), Zielgruppe raus (steht im Markenprofil), Moodboard-Ja/Nein-Liste raus, „Abstimmung“ mit den Reglerwerten raus, Farbmuster als kompakte Reihe, Kleinfassungs-Vergleich ohne Pixelbild und Großansicht, „Panels nebeneinander“ und „Kacheln“ raus, Zeichenprobe und eine Typo-Zeile raus, Bewegungstabelle von 9 auf 6 Zeilen, alle Einleitungen auf ein bis zwei Sätze, Anwendungs-Mockups kleiner. Ergebnis: 14,0 Bildschirmhöhen (−23 %). Ab 1100 px stehen die Kategorien als feste Leiste links (220 px), die sichtbare Kategorie bekommt die Hover-Linie (IntersectionObserver). Darunter bleibt die alte Leiste oben (Styleguide nur Desktop). Nebenbei: Der Kopfbereich hatte keinen seitlichen Rand, das fiel erst mit der Leiste auf und ist behoben. Keine Konsolenfehler.
- **Nicht funktioniert / offen:** Die größten Abschnitte sind weiter Logo (inklusive Kleinfassungs-Vergleich und dynamischem Logo) und Anwendung. Weiter kürzen ginge nur durch das Streichen von Inhalten, die Lucas ausdrücklich im Styleguide haben wollte.

### 19.10.2026 · Moodboard mit Interieur-Richtung und Unsplash-Referenzen (Claude lokal)
- **Versucht:** Lucas wollte Bilder für das Moodboard (Nägel, Wimpern, Studio) in Creme, Beige und Pink. Claude hat Unsplash mit 16 Suchbegriffen durchsucht. Die Farbe jedes Vorschaubilds wurde aus Unsplashs 8×8-Platzhalter berechnet und mit der Palette verglichen. Unsplash+ wurde ausgeschlossen, 17 Kandidaten blieben übrig, alle auf einem Kontaktbogen gesichtet. Lucas gab acht Bilder frei und bestimmte ein eigenes Hauptbild: einen Instagram-Story-Screenshot eines Studio-Interieurs (Pilzlampe aus Stein, geriffeltes Nussholz-Sideboard, Bouclé). Laut Lucas liegt die Lizenz bei Paula.
- **Funktioniert:** Die acht Bilder liegen in 900 px als `images/mood-*.jpg` (zusammen 614 KB). Das Hauptbild ist ohne Instagram-Oberfläche und Text zugeschnitten (`images/mood-studio-direction.jpg`). Quellen, Fotografen und Lizenzen stehen in der neuen `images/STOCK.md`. Das Moodboard hat jetzt 30 Felder in 5 Reihen: das Hauptbild groß vorne, Paulas eigene Fotos und die Referenzen (als „Referenz“ beschriftet). Farbmuster jetzt Creme · Nussholz · Rosé. Raus sind das Glasbüro und die gemalten Kacheln, das echte Lampenlicht ersetzt sie. Die Beschriftungen auf hellen Bildern haben jetzt einen Verlauf. Geprüft bei 1440 px, keine Konsolenfehler.
- **Nachtrag:** Auf Lucas' Wunsch sind der Korbsessel und das Porträt mit geschlossenen Augen wieder raus (Dateien und STOCK.md). Das Raster ist neu verteilt und hat weiter 5 volle Reihen.
- **Nicht funktioniert / offen:** Die interne Such-API von Unsplash ist gesperrt, das Dekodieren der Bilder im ausgeblendeten Browserfenster hing. Die Platzhalter-Methode hat beides umgangen. Das Hauptbild ist ein WhatsApp-Screenshot mit 942 px Breite, in der großen Kachel also nicht ganz scharf. Die Lizenzangabe dazu habe ich nicht selbst geprüft.

### 19.10.2026 · Styleguide: Kapitel Bewegung mit Live-Karten, Logo schreibt sich (Claude lokal)
- **Versucht:** Lucas wollte das Kapitel Bewegung als Folge von Bewegungsbausteinen: je eine kleine Live-Vorschau und ein Satz. Dazu mehrere Aufräumschritte im Styleguide.
- **Funktioniert:** Vier Karten untereinander. (1) **Panel-Glow:** ein pinkes und ein braunes Panel mit derselben Logik wie `main.js` (240 px Radius, 14 % Nachführung), doppelte Deckkraft. (2) **Linie fährt aus:** Die Panel-Kontur zeichnet sich in 2 s im Uhrzeigersinn, in der Rahmenfarbe der Website (SVG-Rechteck mit `pathLength`). (3) **Hover-Linie:** das echte Kontakt-Panel, Adresse einzeilig. (4) **Logo schreibt sich:** ein neues E nach Lucas' Bild, mit hohem Mittelstrich und kürzeren Außenstrichen, nachgebaut aus der korrigierten Fassung (PNG ausgemessen). Erst fahren Mittelstrich, Fuß und Außenstriche aus, dann schreiben sich die Buchstaben von der Mitte aus als Fläche. Jeder Buchstabe ist maskiert, die Maske ist ein breiter Strich entlang seiner Kontur. Jede Kontur startet an ihrem dem E nächsten Punkt und wächst in beide Richtungen nach außen (Strichmuster `0 1 0 0` → `.5 0 .5 0`). Gesamt 2,5 s. Variante A (erst Kontur, dann Füllung) ist auf Lucas' Wunsch wieder raus. Außerdem entfernt: der Kleinfassungs-Vergleich, die Schutzzone, die doppelte Bühne um die Demo-Panels.
- **Nicht funktioniert / offen:** Im ausgeblendeten Vorschaufenster laufen keine Animationen. Geprüft wurde mit gespulten Standbildern (`currentTime`), die Bewegung selbst nicht. Das neue E ist eine Rekonstruktion, kein Original-Vektor. Der Maskenstrich folgt der Außenkontur, nicht einer echten Schreiblinie. Bei kleinen Buchstaben deckt er schnell alles ab.

### 20.10.2026 · Codex · Lesbarere Website-Typografie
- **Versucht:** Lucas meldete die Typografie als unleserlich. Die feine Italiana wurde für Überschriften und große Zahlen durch Lora 500 ersetzt; Instrument Sans bleibt für Fließtext und Bedienung, die gezeichnete Italiana-Wortmarke bleibt erhalten. Schriftdateien liegen lokal mit OFL-Lizenz.
- **Funktioniert:** Auf der Website bei 375 und 1440 px sowie im Styleguide und Markenprofil geprüft: Lora lädt, sichtbare Überschriften laufen nicht über, keine horizontale Seitenbreite und keine JavaScript-Fehler. Styleguide und Cache-Versionen sind angepasst.
- **Nicht funktioniert / offen:** Die Wirkung auf echten Geräten und Paulas Urteil zur Schrift sind noch nicht geprüft.

### 20.10.2026 · Codex · Gambarino und Melodrama als Website-Vorschau
- **Versucht:** Lucas wollte anhand zweier Fontshare-Screenshots Gambarino und Melodrama direkt auf der Website vergleichen. Zwei vollständige, getrennte Vorschauseiten angelegt; Schriftdateien kommen über die offizielle Fontshare-API. Das bestehende Logo, Fließtext und die Live-Startseite bleiben unverändert.
- **Funktioniert:** Gambarino 400 und Melodrama 600 laden in den Vorschauen. Bei 375 und 1440 px geprüft: keine sichtbaren überlaufenden Überschriften, keine horizontale Seitenbreite und keine JavaScript-Fehler.
- **Nicht funktioniert / offen:** Lucas hat noch keine der beiden Varianten ausgewählt. Die Vorschauen benötigen für die Display-Schrift eine Verbindung zu Fontshare.

### 21.10.2026 · Codex · Gambarino als Hauptschrift
- **Versucht:** Lucas wählte nach dem Vergleich mit Lora Gambarino. Die Display-Schrift der Hauptseite und des Styleguides wurde auf Gambarino 400 umgestellt; Instrument Sans und die gezeichnete Italiana-Wortmarke bleiben. Die Schrift kommt über die offizielle Fontshare-API, weil ihre Lizenz die Weitergabe der Datei über das öffentliche Repository ausschließt. Der Datenschutzhinweis wurde an die externe Schriftverbindung angepasst.
- **Funktioniert:** Die bestehende Gambarino-Vorschau diente als Vorlage für Schriftgewicht und Laufweite; Hauptseite, Styleguide und Markenprofil sind auf denselben Stand gebracht. Gambarino lädt bei 375 und 1440 px auf allen fünf Seiten, ohne sichtbare überlaufende Überschriften, horizontale Seitenbreite oder JavaScript-Fehler. Mobiles Menü und Behandlungs-Akkordeon funktionieren.
- **Nicht funktioniert / offen:** Die Datenschutzerklärung enthält weiterhin andere alte Platzhalter und benötigt eine fachliche Prüfung. Die Schrift hängt von der Erreichbarkeit von Fontshare ab; die lokal gespeicherte Lora ist Fallback.

### 21.10.2026 · Codex · Handskizze als neues PM-Monogramm
- **Versucht:** Lucas gab eine Bleistiftskizze als Website-Logo vor und bat um eine digitale Figma-Fassung; den schwarzen Strich rechts oben sollte ich ignorieren. Ich rekonstruierte den durchgehenden P-zu-M-Linienzug und den separaten P-Stamm als zwei Vektorpfade.
- **Funktioniert:** Editierbare Figma-Komponente `32:5` und Präsentationsrahmen `33:2`; SVG, Originalskizze, Vorschau und Notizen in `branding/assets/pm-beauty-logo/versions/v9/`. Header, mobiles Menü und Footer verwenden das neue Monogramm mit `currentColor`; CSS-Cache v67. Der aktuelle Styleguide und das Markenprofil beschreiben nun den neuen Stand. Figma- und Browser-Ansicht visuell kontrolliert.
- **Nicht funktioniert / offen:** Die frühere E-Schreibanimation bleibt als archiviertes Beispiel im Styleguide. Ein echter 375-px-Gerätetest auf dem Handy steht noch aus.

### 21.10.2026 · Reinzeichnung v10 des PM-Monogramms, Schreibanimation mit Reglern (Claude in der Cloud)
- **Versucht:** Lucas wollte die Skizze genauer und sauberer: ein perfektes Rechteck, aus dem nur der Schnörkel oben links und der Schwung unten rechts herausragen, die M-Spitzen auf Höhe der oberen Linie, unten links eine fast spitze Ecke. Gebaut als Mittellinie aus Geraden und Kreisbögen mit eigener Breite pro Abschnitt, gerastert und per potrace zum Vektor. Nach Rückmeldung: mehr Schwung (größere Radien, leicht gebogene Diagonalen, Breitenwechsel nur in den Kurven) und unten rechts kein Punkt am Strich, sondern ein Tropfen wie in der Skizze. Dazu ein Regler für die Strichstärke und eine Schreibanimation im Styleguide, deren Dauer, Kurve und Pausen Lucas selbst einstellt.
- **Funktioniert:** Die Rahmenmaße werden per Messung gelöst (Spitzen und Linie oben exakt auf y 137, V und Grundlinie unten auf 897). Der Regler tauscht zwischen 21 vorab gerenderten Stärken (60–160 %), damit jede Stufe ein sauberer Vektor bleibt. Die Animation legt eine Maske aus 173 kurzen Mittellinien-Stücken über den Umriss und schreibt sie per `stroke-dashoffset` nacheinander: erst der Zug von links nach rechts, Absetzen, zuletzt der P-Stamm (Reihenfolge auf Lucas' Wunsch: der abgesetzte Stamm kommt als Letztes). Die Kurve gilt wahlweise für den ganzen Zug oder für jeden Teilstrich zwischen zwei Ecken; „Werte kopieren“ gibt die Einstellung als Text aus. Geprüft bei 1440 px: keine JavaScript-Fehler, Zwischenbilder zeigen die richtige Reihenfolge.
- **Nicht funktioniert / offen:** Zwei frühere Fassungen wurden verworfen: zuerst kantige Übergänge zwischen dünnen und dicken Strichen, dann ein Schnörkel unten rechts als gespiegelter Haken oben links, der nicht zur Skizze passte. Dort, wo sich zwei Striche eng berühren (V-Spitze, Kopf des Schnörkels), erscheint der folgende Strich ein paar Pixel früher. v10 ist noch nicht auf der Website; die Werte der Animation stehen noch nicht fest.

### 21.10.2026 · Neues Raumbild im Kontakt, Farblisten gekürzt, P-Stamm zuletzt (Claude in der Cloud)
- **Versucht:** Lucas schickte ein neues Stimmungsbild (rosa Ausstellungsraum mit Kleid) für das Bild unten links im Kontakt, bei gleichem Rahmen. Im Styleguide sollen Braun und Pink nur noch je fünf Farben zeigen, und die Schreibanimation soll den abgesetzten P-Stamm als Letztes zeichnen.
- **Funktioniert:** `images/studio-pink.jpg` (ganzes Querformat, 1080 × 810) ersetzt `studio-light.jpg`; der Rahmen und sein Ausschnitt (`object-position` 50 % 40 %) blieben, am Desktop (427 × 283) sitzen Vitrinen, Kleid und Blumenwand im Bild, am Handy (164 × 164) das Kleid mittig. Die Farbreihen zeigen Background, Surface, Text, Accent und Button; Raised, Muted und Border sind aus der Liste raus (die CSS-Rollen gibt es weiter). Die Animation schreibt erst den Zug von links nach rechts, setzt ab und zieht dann den P-Stamm; der Regler heißt jetzt „Absetzen vor P“.
- **Nicht funktioniert / offen:** Die Farbbalken unter „Bedeutung“ zeigen weiter sechs Töne (mit Taupe bzw. dem mittleren Pink). Auch das neue Raumbild ist nicht Paulas Studio.

### 21.10.2026 · v10 auf der Website, Styleguide nur noch mit v10, fünf Töne in „Bedeutung“ (Claude in der Cloud)
- **Versucht:** Lucas entschied sich für die Reinzeichnung v10: Sie ersetzt die Handzeichnung v9 auf der Website, und v9 verschwindet ganz aus dem Styleguide. Die Farbbalken unter „Bedeutung“ sollen wie die Listen nur fünf Töne zeigen.
- **Funktioniert:** `index.html` trägt v10 einmal als Symbol, Header, mobiles Menü und Footer verweisen darauf; `currentColor` und der pinke Header funktionieren unverändert. Im Styleguide zeigen Logo-Abschnitt, Größen, Inhaltsleiste, Prinzip-Kachel, Visitenkarte, Gutschein und Instagram-Vorschau v10; der Strichstärke-Regler wirkt auf alle. Die Balken zeigen Background, Surface, Accent, Button und Text (Taupe und das mittlere Pink sind raus, Taupe bleibt im Text erklärt). Geprüft bei 375 und 1440 px: Logo 64 × 38 bzw. 72 × 43 px, keine horizontale Scrollbreite, keine JavaScript-Fehler.
- **Nicht funktioniert / offen:** v10 ist im Verhältnis etwas breiter als v9 (1,67 : 1 statt 1,6 : 1), bei gleicher Logobreite also 2 px flacher. Ein Test auf dem echten Handy steht aus.

### 21.10.2026 · Neue Collage „Arbeiten aus dem Studio“ mit acht Fotos (Claude in der Cloud)
- **Versucht:** Lucas nahm vier Bilder heraus (Braue, orange Maske, ganzes Gesicht, dunkelroter Einzelnagel), schickte fünf neue (Brauen und Wimpern, Tuchmaske, Blüten-Nägel, Schildpatt-Nägel, Microneedling) und wollte die roten Lippen so eng, dass das Auge nicht mehr zu sehen ist. Neues Raster, gleicher Look, Luft unten rechts.
- **Funktioniert:** Raster jetzt 4 Spalten × 12 Einheiten, damit acht Bilder hineinpassen und die Formate zu den Fotos passen: Spalte 1 Lippen (fast quadratisch) über Brauen/Wimpern (hoch), Spalte 2 Lashlift (hoch) über Schildpatt (quadratisch), Spalte 3 Blüten-Nägel (quadratisch) über Microneedling (hoch), Spalte 4 Tuchmaske (4:5) über den roten Nägeln als flacher Streifen, darunter Luft. Jeder Ausschnitt wurde bei 1440, 1024 und 375 px angesehen: Gesichter, Nägel und Lippen bleiben ganz im Bild. Die Lippen sind ein neuer Ausschnitt aus dem Original (`lips-zoom.jpg`). CSS-Cache v68.
- **Nicht funktioniert / offen:** Ob die neuen Fotos Paulas eigene Arbeiten sind, ist nicht bestätigt (Abschnitt heißt „Arbeiten aus dem Studio“). Die entfernten Bilder liegen weiter in `images/`, der Styleguide nutzt teils noch `lashes.jpg` und `nails.jpg`.

### 21.10.2026 · Moodboard im Styleguide neu, Bilder leicht getönt (Claude in der Cloud)
- **Versucht:** Lucas wollte im Moodboard nur noch Fotos mit Menschen, die auch auf der Website stehen; Stimmungsbilder (Wand, Rose, Lack, Stoff, Interieur) bleiben. Alle Bilder sollen farblich in der braunen oder der pinken Palette liegen.
- **Funktioniert:** Getauscht: Rosé-Nägel → Blüten-Nägel, Nude-Hand → rote Nägel (flacher Ausschnitt), Lippen → `lips-zoom.jpg`, Wimpern-Referenz → Microneedling, Schokobraun-Nagel → Schildpatt, Wimpernverlängerung → Brauen und Wimpern; Paula im Studio und Lashlift bleiben. Die Tönung ist eine Farbfläche im Mischmodus „color“ über jedem Foto (28 % Deckkraft, Braun oder Pink aus den Quellwerten der Website), die Fotodateien bleiben unverändert und die Stärke ist in `--tint` einstellbar. „Aa“ heißt jetzt Gambarino statt Italiana. Geprüft bei 1440 px, ohne Fehler.
- **Nicht funktioniert / offen:** Die alten Referenzfotos mit Menschen (`mood-nails-pink`, `mood-nails-rose`, `mood-lashes`) liegen noch in `images/`, werden aber nicht mehr verwendet.

### 21.10.2026 · Website-Fotos getönt, Kurven-Werkzeug verständlicher (Claude in der Cloud)
- **Versucht:** Lucas wollte die Fotos auf der Website wie im Moodboard leicht in Braun oder Pink tönen. Außerdem war das Kurven-Werkzeug der Schreibanimation unverständlich (vier Zahlen x1/y1/x2/y2 und ein Kurvenbild mit Anfassern).
- **Funktioniert:** Die Tönung ist jetzt eine gemeinsame Klasse in `style.css`: Collage, Über-mich-Foto, beide Schulungsbilder und beide Raumbilder im Kontakt; am Handy liegt sie nur über dem Foto, nicht über dem 10-px-Rand. Der Hero bleibt ungetönt. CSS-Cache v69. Das Werkzeug spricht jetzt Alltagssprache: „Tempo“ mit benannten Vorschlägen, „Anlauf“ und „Auslauf“ als Regler mit Wörtern (sofort … sehr sanft), „Bremsen in Ecken“ ja/nein. Das Bild zeigt das Tempo des Stifts statt der abstrakten Kurve (hoch = schnell) mit einem Punkt, der beim Abspielen mitläuft. Die vier Kurvenwerte sind unter „Feineinstellung“ eingeklappt. Geprüft bei 1440 und 375 px, ohne Fehler.
- **Nicht funktioniert / offen:** Ein Test auf dem echten Handy steht aus.

### 21.10.2026 · Zwei Strichstärken für das Monogramm (Claude in der Cloud)
- **Versucht:** Lucas lud die 130-%-Fassung aus dem Styleguide herunter: Sie soll klein in der Ecke stehen, sonst gilt 120 % als Standard.
- **Funktioniert:** Die hochgeladene Datei ist identisch mit der 130-%-Stufe aus `pm-monogram-v10.json`. Website: Header und mobiles Menü 130 %, Footer 120 %. Styleguide: Regler startet bei 120 %, die kleinen Logos (Inhaltsleiste, 64- und 72-px-Größe, Instagram-Avatar) stehen fest auf 130 %. Geprüft bei 1440 px, ohne Fehler.
- **Nicht funktioniert / offen:** Ob 130 % im Header auf dem Handy-Display gut aussieht, ist noch am Gerät zu prüfen.

### 21.10.2026 · Kühle Fotos stärker getönt (Claude in der Cloud)
- **Versucht:** Lashlift und Tuchmaske wirkten trotz Tönung noch bläulich.
- **Funktioniert:** Die Wärme jedes Fotos gemessen (Rot minus Blau im Mittel) und die Mischung „color“ nachgerechnet: Die warmen Fotos liegen mit 28 % bei 55–80, die fast grauen nur bei 30–35. Deshalb tragen die kühlen Fotos eine stärkere Tönung inline (`--tint`): Lashlift .5, Tuchmaske .6, Paula im Studio .45 (bei .6 wirkte das Porträt sepia), im Moodboard zusätzlich Stoff und Lack .5. CSS-Cache v70.
- **Nicht funktioniert / offen:** –

### 21.10.2026 · Werte der Schreibanimation festgelegt (Claude in der Cloud)
- **Versucht:** Lucas hat die Schreibanimation mit den Reglern eingestellt und die Werte kopiert.
- **Funktioniert:** Sie sind jetzt der Standard im Styleguide: Kurve `cubic-bezier(.53, 0, .7, 1)` (Anlauf sanft, Auslauf kurz) als erster Vorschlag „Festgelegt“, bremst an jeder Ecke, Dauer 2,6 s, Pause vor dem P-Stamm 0,5 s, Stehen am Ende 1,6 s, Strichstärke 120 %. Die Bewegungstabelle nennt dieselben Werte.
- **Nicht funktioniert / offen:** Die Animation läuft bisher nur im Styleguide, nicht auf der Website.

### 21.10.2026 · Pinke Abschnitte im Styleguide (Claude in der Cloud)
- **Versucht:** Auf der Website wechseln Braun und Pink, im Styleguide war fast alles braun.
- **Funktioniert:** Prinzip, Schrift, Komponenten, Bildsprache und Sprache stehen jetzt in der pinken Farbwelt (`theme-pink`), als abgerundete Fläche wie Behandlungen und Bewertungen auf der Website; Panels darin eine Stufe heller. Dabei auch „Bildsprache“ auf die Fotos der Website umgestellt (vorher alte Lippen-, Nagel- und Wimpernbilder, die nicht mehr auf der Seite sind), mit Tönung. Geprüft bei 1440 px, ohne Fehler.
- **Nicht funktioniert / offen:** –

### 21.10.2026 · Pink nur an einzelnen Stellen statt als Abschnitts-Fläche (Claude in der Cloud)
- **Versucht:** Die pinken Flächen hinter ganzen Abschnitten gefielen Lucas nicht. Pink soll nur einzelne Panels und Schrift färben, und nur dort, wo es inhaltlich passt.
- **Funktioniert:** Flächen entfernt. Pink sind jetzt: das Panel „Qualität“ (echte Bewertungen), das Prinzip-Panel „Bewegung“ (Behandlungs-Kategorie), in „Schrift“ die Zeilen mit dem Behandlungsnamen und dem Label „Behandlungen“, das Akkordeon in „Komponenten“ und die Schrift im Abschnitt „Bildsprache“ (Ergebnisse). Alles wie auf der Website: Pink steht für Behandlung und Ergebnis.
- **Nicht funktioniert / offen:** –

### 21.10.2026 · Linie fährt aus und Logo schreibt sich auf der Website; zwei Styleguide-Abschnitte pink (Claude in der Cloud)
- **Versucht:** Die Bewegung „Linie fährt aus“ aus dem Styleguide sollte auf die Website, und das Header-Logo soll sich beim ersten Laden schreiben und bei Hover erneut. Im Styleguide sollten „Prinzip“ und „Abstände & Radien“ ganz pink werden (Panels und ihre Farben).
- **Funktioniert:** `js/frame-draw.js`: Kontakt-Panels, Öffnungszeiten, Gutscheine, Bewertungen und die beiden pinken Abschnitts-Flächen zeichnen ihren 1-px-Rahmen in 2 s im Uhrzeigersinn, sobald sie ins Bild kommen, mit Maus bei Hover erneut. `js/logo-write.js`: Das Header-Logo schreibt sich mit den festgelegten Werten (cubic-bezier(.53, 0, .7, 1), 2,6 s, 0,5 s Pause, zuletzt der P-Stamm), einmal pro Sitzung beim ersten Laden und mit Maus bei jedem Hover; bis zum Start ist es unsichtbar (Kopf-Skript, spätestens nach 4 s sichtbar). Bei „Bewegung reduzieren“ beides aus. Prinzip und Abstände & Radien stehen im Styleguide jetzt komplett in Pink (ohne Hintergrundfläche). CSS-Cache v71. Geprüft bei 1440 px: Zwischenbilder des Logos, Rahmen zur Hälfte und fertig gezeichnet, keine Fehler.
- **Nicht funktioniert / offen:** Test auf dem echten Handy steht aus (dort läuft das Logo nur beim ersten Laden, ohne Hover).

### 21.10.2026 · Codex · Tintenreferenzen, zentrierter P-Stamm und Schreibmaske
- **Versucht:** Lucas' zwei neuen Tintenreferenzen als gefüllte Vektorkonturen nachgezeichnet. Die Fassung ohne P-Stamm bestimmte die Hauptproportionen; der separate Stamm wurde 30 SVG-Einheiten unter seine nachgezeichnete Position gesetzt. Die Header-Schreibanimation auf die neue Kontur abgestimmt.
- **Funktioniert:** v11 enthält beide Varianten und ihren reproduzierbaren Quellcode. Figma-Komponenten `38:7` (mit Stamm) und `38:10` (ohne). Website und aktueller Styleguide zeigen v11. Die bisherige Animationsmaske deckte von v11 nur rund 51 % der Fläche; die neue Mittellinie deckt in der Rasterprüfung mehr als 99,9 % und erhält 2,6 s Schreibzeit plus 0,5 s Pause. Bei 375 px im Browser: 64 px Logo, kein horizontaler Überlauf; Start- und Endzustand der Animation geprüft. Ein fehlerhafter negativer `rootMargin` bei sehr kleiner Fensterhöhe ist abgefangen.
- **Nicht funktioniert / offen:** Bewegung auf einem physischen Handy bleibt ungeprüft. Der v10-Strichstärken-Regler und seine Schreibdemo bleiben im Styleguide als Archiv erhalten.

### 21.10.2026 · Codex · Korrektur: v10 beibehalten, nur P-Stamm und Animation
- **Versucht:** Lucas stellte klar, dass die bereits verwendete v10-Reinzeichnung die richtige Logoform war. Die irrtümlich aktivierte v11-Rekonstruktion wurde auf Website und Styleguide zurückgenommen. Auf Basis von v10 wurde eine neue, getrennte v12 erstellt, die ausschließlich den losen linken P-Stamm um 70 SVG-Einheiten nach unten verschiebt.
- **Funktioniert:** Die v10-Hauptkontur, die beiden festgelegten Strichstärken und das Timing der Schreibanimation bleiben erhalten. Der P-Stamm der Animationsmaske folgt derselben Verschiebung wie der sichtbare Pfad; dadurch stimmen Zwischenbild und fertiges Logo überein. v10 und v11 bleiben archiviert.
- **Nicht funktioniert / offen:** Die vorherige v11-Aktivierung war ein Missverständnis. Ein Test auf einem physischen Handy steht weiter aus.

### 21.10.2026 · Codex · Schreibmaske auf volle Logo-Breite angepasst
- **Versucht:** Den von Lucas gemeldeten Sprung zwischen dünner Animation und dicker Endfassung in einer frischen Browsersitzung reproduziert und Bilder direkt vor und nach Ende der Maske verglichen.
- **Funktioniert:** Die Mittellinien-Maske ist nun breit genug, um beim Schreiben die volle v10/v12-Vektorkontur freizulegen. Vorher/Nachher-Bilder bei 2,67 s und 3,22 s zeigen dieselbe Strichstärke. Die Styleguide-Demo nutzt dieselbe Maskenbreite. Logoform und P-Stamm-Position blieben unverändert.
- **Nicht funktioniert / offen:** Ein Test auf einem physischen Handy steht weiter aus.

### 21.10.2026 · Codex · Maniküre als interaktives Panel-Paar
- **Versucht:** Eigenständige HTML-Spielwiese mit den fünf Maniküre-Leistungen aus Lucas’ Screenshot: links nur Namen, rechts die bestehende Beschreibung. Zwei gleich hohe, vollständig sichtbare Desktop-Panels; Auswahl per Hover, Klick und Tastatur.
- **Funktioniert:** `branding/experiments/manicure-panels.html` enthält CSS, JavaScript und beide Schriftdateien eingebettet und funktioniert lokal ohne Netzwerkanfragen. Bewegte Auswahlfläche mit unterbrechbarer Feder, kurzer Textwechsel und reduzierte Bewegung berücksichtigt. Browserprüfung bei 375 px ohne horizontalen Überlauf sowie bei 1280 × 800 und 1440 × 900 ohne Seitenscrollen; Klick, Hover, Pfeiltasten und schnelle Wechsel geprüft, keine JavaScript-Fehler. Hauptseite unverändert.
- **Nicht funktioniert / offen:** Gestaltung und ausführlichere Inhalte des rechten Panels folgen Lucas’ nächster Rückmeldung. Für diesen ersten Stand bestehende Kurzbeschreibungen übernommen; Display-Schrift nutzt die bereits vorhandene lokale Lora-Fallbackschrift statt extern geladenem Gambarino. Erster Teststart scheiterte am fehlenden Playwright-Browser; mit installiertem Chrome erfolgreich geprüft.

### 21.10.2026 · Codex · Rechter Rahmen als abstrakter Nagel
- **Versucht:** Lucas’ Referenz direkt auf die Panel-Fläche übertragen: French als weiße Spitze mit geschwungener Oberkante, Babyboomer als weicher weißer Verlauf von unten nach oben. French/Babyboomer für den Vergleich in zwei auswählbare Einträge getrennt.
- **Funktioniert:** Rechtes Panel ist eine textfreie, abstrakte Nagelfläche; Spitze, Verlauf, Glanz und Farbfläche reagieren auf Hover, Klick und Tastatur. French ist der Startzustand. Lokale Einzeldatei bleibt offline nutzbar. Browserprüfung bei 375 px sowie 1280 × 800 und 1440 × 900: kein horizontaler Überlauf bzw. Desktop-Scrollen; French, Verlauf, Tastatur und reduzierte Bewegung geprüft, keine JavaScript-Fehler oder Netzwerkanfragen.
- **Nicht funktioniert / offen:** Glanz, Gel und Überlänge sind erste abstrakte Studien; weitere Gestaltung nach Lucas’ Rückmeldung. Die neuen unsichtbaren Beschreibungen erklären nur die Visualisierung, keine zusätzlichen Leistungsversprechen.

### 21.10.2026 · Codex · Schmaleres Nagel-Panel, Auffüllen und Glow
- **Versucht:** Rechten Rahmen gegenüber dem vorherigen Stand um 35 % verschmälert, linke Breite beibehalten. Für beide Auffüllen-Studien wächst die zunächst fehlende untere Panel-Partie in einer 4-Sekunden-Schleife nach; Überlänge startet mit größerem fehlendem Anteil. Glow als zusätzliche experimentelle Option nach Lucas’ beiden Referenzbildern.
- **Funktioniert:** Auffüllen bewegt die gerundete untere Rahmenkante ohne Layoutsprung; Glow zeigt eine rosa-perlmuttfarbene Fläche, Glanzreflexe und ein weich leuchtendes Band, das auf und ab wandert. Browserprüfung: rechte Breite bei 1280 und 1440 px jeweils 65 % des vorherigen Werts, kein Desktop-Scrollen, bei 375 px kein horizontaler Überlauf. Animationszustände und 4000-ms-Dauer geprüft; Hover/Klick und reduzierte Bewegung funktionieren, keine JavaScript-Fehler.
- **Nicht funktioniert / offen:** Glow ist eine abstrakte Materialstudie und keine neu behauptete Studio-Leistung. Visuelle Feinabstimmung folgt Lucas’ Rückmeldung.

### 21.10.2026 · Codex · Fünf Looks mit sichtbarer Beschreibung
- **Versucht:** Lucas’ neue Auswahl Basic, French, Color, Ornament und Glow umgesetzt. Sichtbare Überschrift und Beschreibung in das rechte Panel zurückgebracht. Rechtes Panel nochmals um 30 % gegenüber dem unmittelbar vorherigen Stand verschmälert, linke Breite beibehalten.
- **Funktioniert:** Bei 1440 px ist rechts die Breite von 371 auf 260 px reduziert, bei 1280 px von 330 auf 231 px. Color wechselt mit weichen Farbübergängen alle vier Sekunden zwischen Petrol, Pflaume, Terrakotta und Nachtblau; Ornament zeigt kleine facettierte Steine oben links, unten rechts und am rechten Rand. Alle fünf Beschreibungen sichtbar und innerhalb des Panels, Hover/Klick/Tastatur synchron. Browserprüfung bei 375, 1280 und 1440 px: kein horizontaler Überlauf, Desktop ohne Scrollen; Farbzustände, 16-Sekunden-Gesamtzyklus, reduzierte Bewegung und Offline-Nutzung geprüft, keine JavaScript-Fehler.
- **Nicht funktioniert / offen:** Die frühere textfreie Fassung entsprach nicht Lucas’ Wunsch nach Beschreibung. Auffüllen und Babyboomer sind in dieser Iteration durch die ausdrücklich gewünschten fünf Looks ersetzt; frühere Stände bleiben in Git erhalten. Texte beschreiben die experimentellen Looks, keine neuen Studio-Angebote.

### 21.10.2026 · Codex · Flache Nagel-Panels mit echtem 3D-Rand
- **Versucht:** Lucas’ Portfolio-Referenz in die Maniküre-Spielwiese übertragen: breite flache Vorderfläche, weich gerundeter Rand, glänzende farbige Lackoberfläche. Beide Panels gegenüber dem letzten Stand um 15 % verbreitert; alle Looks und das linke Panel haben denselben sanft durchgebogenen unteren Abschluss.
- **Funktioniert:** Three.js 0.184.0 rendert zwei flache Extrusionskörper mit geglätteter Fase, Clearcoat-Material, Studio-Umgebung und leichter mausabhängiger Beleuchtung. Überschriften und Beschreibungen bleiben als flaches HTML lesbar und bedienbar. French-Spitze liegt als Textur auf dem 3D-Körper, Color wechselt weiterhin alle vier Sekunden, Glow bewegt den Perlmuttschimmer; Ornament nutzt facettierte 3D-Steine. Look-Wechsel blenden in 450 ms über. Die HTML-Datei enthält Renderer, Schriften und MIT-Lizenz vollständig eingebettet, etwa 668 kB; editierbare Quelle und reproduzierbares Build-Skript liegen daneben. Browserprüfung bei 375, 1280 und 1440 px: kein horizontaler Überlauf, Desktop ohne Scrollen; +15 % Breite gemessen (rechts 299 statt 260 px bei 1440 px). Alle fünf Looks, sichtbare Texte, Farbwechsel, Tastatur, reduzierte Bewegung, Offline-Nutzung und interaktiver CSS-Fallback bei deaktiviertem WebGL geprüft; keine JavaScript-Fehler im 3D-Test.
- **Nicht funktioniert / offen:** Erste Beleuchtung war zu ausgewaschen und wurde reduziert. Beim Wechsel zur reduzierten Bewegung lief die Licht-Nachführung kurz weiter; korrigiert und erneut geprüft. Kein Leistungstest auf einem physischen Handy; Frontflächen sind bewusst flach, die Glanzwirkung kombiniert echte Materialreflexe mit weichen Reflextexturen. Hauptwebsite unverändert.

### 21.10.2026 · Codex · Nur der rechte Rahmen ist ein Nagel; Referenzlicht und Weinrot
- **Versucht:** Lucas’ 13 bereitgestellte Nagel-Referenzen gesichtet, insbesondere tiefrote Lacknägel, schmale geschlossene Lichtreflexe und French-Varianten. Die widersprüchliche Seitenangabe zur unteren Kurve als „links normales Panel, rechts Nagelform“ ausgelegt und Lucas vorab so mitgeteilt.
- **Funktioniert:** Linker Rahmen ist wieder eine flache pinke HTML-Fläche mit normalen 32-px-Ecken am Desktop; kein linkes 3D-Mesh und kein gemeinsamer Canvas mehr. Ausschließlich rechts wird der Nagel samt gekrümmtem unterem Rand gerendert. Glow hat eine tief weinrote Basis und einen mittigen Lichtschein, der vor den seitlichen Rändern ausläuft (Gradient-Radius 44 % der Breite, je 6 % Abstand). Lichtreflexe schmaler und um eine feine längliche Reflexkontur ergänzt; Nude-Looks haben dezent dunklere Ränder. Textschatten erhält die Lesbarkeit auf dem bewegten Schimmer. Browserprüfung: alle fünf Looks, unveränderte Panelmaße, 375 px ohne horizontalen Überlauf, Desktop ohne Scrollen; Farbwechsel, Tastatur, Offline-Nutzung, reduzierte Bewegung und WebGL-Fallback bestanden. Zusätzlich geprüft: Canvas nur rechts, linke Hintergrundfläche deckend und unterer Eckenradius wieder 32 px.
- **Nicht funktioniert / offen:** Die vorige gemeinsame 3D-Fläche war für das linke Panel zu viel. Referenzen dienen nur der Gestaltung und werden nicht in das öffentliche Repo übernommen. Kein Leistungstest auf einem physischen Handy.

### 21.10.2026 · Codex · Wiederkehrende Nagel-Animationen und runde Silbersteine
- **Versucht:** Lucas’ gewünschte Bewegung in die 3D-Fassung übertragen: French-Spitze einblenden, Basic von kürzerer Länge bis zur French-Endlänge wachsen lassen, Ornament-Steine nacheinander setzen. Neue Stein-Referenzen als runde, silbrig glänzende Schmucksteine interpretiert.
- **Funktioniert:** Vier-Sekunden-Schleifen: Basic wächst bei festgehaltener Oberkante von 78 % auf volle Länge, hält und setzt zurück; French blendet die weiße Spitze ein und aus. Zwölf Steine erscheinen innerhalb der bisherigen Cluster zeitversetzt mit je 160 ms Abstand und werden vor dem nächsten Durchgang zurückgesetzt. Steine sind jetzt runde 3D-Silberkuppeln mit dunklerem Metallrand und realen Materialreflexen statt länglicher facettierter Kristalle. HTML-Text bleibt unskaliert. Browser-Bildvergleiche bestätigen Basic-Wachstum, French-Fade und gestaffelte Ornament-Zustände; alle drei Looks stehen bei reduzierter Bewegung vollständig und statisch. Offline-Nutzung, Tastatur, mobiler Textsitz und WebGL-Fallback weiterhin geprüft; keine JavaScript-Fehler. Statische Basic-/Ornament-Texturen werden während der Geometriebewegung nicht unnötig neu gezeichnet.
- **Nicht funktioniert / offen:** Die vorige 3D-Fassung hatte für Basic und Ornament nur statische Endzustände. Bewegung auf einem physischen Handy bleibt ungeprüft.

### 21.10.2026 · Codex · Durchgehende bewegte Reflexe und sanfterer Glow
- **Versucht:** Lucas’ Wunsch nach beweglichem Glanz über alle Looks umgesetzt, ohne Neustart oder Positionssprung beim Wechsel. Den separaten Glow auf dem roten Nagel reduziert.
- **Funktioniert:** Gemeinsame, vom gewählten Look unabhängige Uhr bewegt Reflexstreifen, Reflexkontur und Studiolicht ruhig weiter. Basic kompensiert seine Längenänderung in den Reflexkoordinaten, damit das Licht beim Wechsel zur vollen Länge nicht mitspringt. Design-Crossfade und Glanz sind getrennt, sodass keine alte Reflexposition mitüberblendet wird. Die Deckkraft des roten Glow-Verlaufs ist ungefähr halbiert; der schmale Glanz bleibt sichtbar. Browserprüfung verfolgt tatsächlich gezeichnete Reflexpositionen: kontinuierliche Bewegung beim Wechsel durch French, Ornament, Color, Glow und Basic ohne Phasen-Reset. Reduzierte Bewegung steht still; Farbwechsel, Tastatur, mobiler Textsitz, Offline-Nutzung und WebGL-Fallback bestanden.
- **Nicht funktioniert / offen:** Eine erste Testannahme verlangte beim Wechsel zu reduzierter Bewegung zusätzlich die Position exakt null. Das war für die gewünschte statische Darstellung nicht erforderlich; der korrigierte Test prüft Stillstand zwischen zwei Messungen. Physisches Handy weiterhin ungeprüft.

### 24.10.2026 · Claude · Neue Aufgabe und ChatGPT-Briefing
- **Versucht:** Ammers Aufgabe für Mo 26.10. (Screenshot) in `KURS.md` übernommen und gegen den Repo-Stand abgeglichen. Für die fehlende Anwendungs-Visualisierung ein Briefing geschrieben (`branding/CHATGPT-BRIEFING.md`), damit ChatGPT Bilder und Video mit Marke, Farben und Regeln erzeugen kann.
- **Funktioniert:** Das Projekt hatte vorher keine Anleitung für ChatGPT, nur Codex-Anweisungen. Das Briefing legt Farbwerte, Logo-Regel (nie von der KI neu zeichnen lassen), Referenzdateien, harte Regeln (Paula ist real, keine erfundenen Fakten) und Startprompts fest.
- **Nicht funktioniert / offen:** Noch kein Mockup erzeugt. Ob ChatGPT das Logo sauber wiedergibt, ist ungeprüft, vermutlich nicht. Deshalb Logo und Text nachträglich selbst einsetzen.

### 26.10.2026 · Claude · Logo-Entscheidung für die Abgabe
- **Versucht:** Lucas entscheidet: Für die Präsentation gilt das gezeichnete PM-Monogramm, das sich von links nach rechts schreibt. Die frühere E-Wortmarke samt Animation bleibt im Styleguide, wird aber ausdrücklich als „ALT“ gekennzeichnet.
- **Funktioniert:** Monogramm und Schreibanimation standen schon im Styleguide, nur die Kennzeichnung der alten Animation war zu leise („Archiv“).
- **Nicht funktioniert / offen:** Die Live-Website zeigt im Header seit einem Commit vom 25.10. die Text-Wortmarke statt des Monogramms. Entscheidung offen, ob die Website angeglichen wird.

### 26.10.2026 · Codex · Vier Anwendungsfotos mit Direktblitz
- **Versucht:** Startprompts aus `branding/CHATGPT-BRIEFING.md` für Visitenkarten und Hand auf Leinen übernommen und um eine separate Terminkarte sowie eine Papierverpackung ergänzt. Vier Einzelgenerierungen mit dem eingebauten `image_gen.imagegen`; die konkrete Modell-ID wird vom Werkzeug nicht ausgegeben. Lucas' ausdrückliche Direktblitz-Vorgabe ersetzt für diese Motive die ältere weiche Lichtregel.
- **Funktioniert:** Vier PNGs in `branding/assets/mockups/`, jeweils 1536 × 1024 px. Visuell geprüft: warme Braun-/Beigepalette, harte Blitzschatten und glänzende Reflexe; keine Schrift, Logos oder Gesichter. Karten und Verpackung haben freie Flächen für Lucas' nachträglichen Logo-Einsatz; die Hand zeigt fünf plausibel angeordnete Finger. Vollständige verwendete Prompts, Werkzeug-/Modellangabe und Kennzeichnungshinweise in `branding/assets/mockups/PROMPTS.md`. Je Motiv ein Durchlauf ohne Nachbearbeitung. Keine Änderungen an Website-Dateien.
- **Nicht funktioniert / offen:** Logo und Texte fehlen absichtlich und werden von Lucas eingesetzt. Die Bilder sind KI-generierte Anwendungskonzepte, keine echten Studiofotos oder Arbeiten von Paula. Einbindung in den Styleguide mit Bildunterschrift „KI-generiertes Mockup“ steht noch aus; kein Video erzeugt.

### 26.10.2026 · Codex · Empfang mit Theken- und Wandlogo
- **Versucht:** Zwei zusätzliche Salon-Mockups nach Lucas' drei hochgeladenen Empfangsreferenzen: ein kleines Logo auf der Thekenfront und ein größeres Logo an der Rückwand. Layouts nur lose übernommen; Materialien, Rundungen und Braun-/Beigepalette auf PM Beauty abgestimmt, Direktblitz-Look beibehalten. Originales v12-SVG unverändert mit Quick Look als Bildvorlage gerendert und mit „use exactly, do not redraw“ an Imagegen übergeben.
- **Funktioniert:** Zwei Hochformat-PNGs mit jeweils 1024 × 1536 px in `branding/assets/mockups/`: `rezeption-thekenlogo-direktblitz-v1.png` und `rezeption-wandlogo-direktblitz-v1.png`. Beide visuell gesichtet: gewünschte Logo-Positionen, keine Personen, keine fremden Markenzeichen oder zusätzliche Schrift. Je Motiv ein Generierungsdurchlauf. Vollständige Prompts und verwendete Referenzen in `PROMPTS.md` ergänzt. Keine Website-Dateien geändert.
- **Nicht funktioniert / offen:** Die Räume sind frei entworfene KI-Anwendungskonzepte und zeigen nicht Paulas tatsächliches Studio. Logoform visuell gegen die Vorlage geprüft; pixel- bzw. vektorgetreue Einbettung ist durch die Generierung nicht belegt. Einbindung in den Styleguide und Kennzeichnung als „KI-generiertes Mockup“ bleiben offen.

### 26.10.2026 · Codex · Einheitliche Bildserie, Logo-Varianten und Styleguide-Integration
- **Versucht:** Lucas korrigiert die frühere Vorgabe „ohne Logo“ und wünscht mehr Pink. Karten und Tasche auf Basis der freigegebenen Bilder mit der originalen v12-Logovorlage bearbeitet, danach Logo auch auf dem pinken Anhänger ergänzt. Zusätzlich neun zusammenpassende Beauty-/Materialmotive, ein Glasbehälter mit eingearbeitetem Glaszeichen und eine pinke Wattestäbchen-Verpackung mit weißem Etikett/Deckel erzeugt. Kurztext „Wattestäbchen / Für kleine Details.“ mit Lucas' Freigabe formuliert. Anschließend auf ausdrücklichen Auftrag direkt im Styleguide eingebunden.
- **Funktioniert:** Moodboard mit elf KI-Fotomotiven, Bildsprache mit sechs Details und Anwendung mit sieben Foto-Mockups plus bestehender Handyvorschau umgesetzt. Alle neun neuen Serienbilder haben 1024 × 1536 px. Farben und frontaler Direktblitz sind gemeinsam gepromptet; keine zusätzliche Bildtönung. 17 WebP-Kopien für die Seite (zusammen rund 3,7 MB), Original-PNGs unverändert, reproduzierbarer Export in `branding/assets/mockups/make_web_images.py`. Renderprüfung bei 375 und 1440 px: alle Bilder geladen, keine JavaScript-Fehler, Navigation funktioniert, die drei bearbeiteten Abschnitte passen in die jeweilige Ansichtsbreite. Vollständige Prompts in `PROMPTS.md`, aktuelle Auswahl und Übergabe in `docs/HANDOFF-BILDER-2026-10-26.md`. Hauptwebsite und gemeinsame CSS-/JS-Dateien unverändert.
- **Nicht funktioniert / offen:** Die Variante mit Logo in der Keramikschüssel entsprach Lucas' Wunsch nicht und wurde ausdrücklich gelöscht; das ursprüngliche Handfoto ohne Logo steht im Moodboard. Tasche v3 ersetzt v2 in der Auswahl. Das eingebaute Browserfenster war nicht verfügbar; Renderprüfung deshalb mit separatem lokalem Headless Chrome. Der erste Navigationstest erwartete ein falsches URL-Muster und wurde korrigiert. Die überarbeitete mobile Ansicht zeigt vollständig geladene Bilder ohne JavaScript-Fehler; bestehende überbreite Demo-Inhalte außerhalb der drei bearbeiteten Bereiche wurden nicht umgebaut. Logo-Wiedergaben bleiben generierte Mockups; geometrische SVG-Identität ist nicht belegt. Kein Video erstellt.

### 26.10.2026 · Codex · Durchgehender Logo-Zug, längerer Auslauf und P-Punkt behoben
- **Versucht:** Lucas' Screenshot im Styleguide nachgestellt: Standard „nein, alles in einem Zug“, stärkeres Abbremsen nur am Ende des großen Zugs und kein sichtbarer Punkt des P-Stamms vor dessen Beginn. Rasterprüfung mit `node /tmp/pm-logo-dot-check.cjs` zeigte vor der Korrektur an sieben frühen Positionen bis zu 523 vorzeitig sichtbare P-Pixel. Eine isolierte P-Maske beseitigte den Punkt bereits im Diagnoseversuch und bestätigte die überlappende gemeinsame Maske als Ursache.
- **Funktioniert:** Hauptzug und P-Stamm haben getrennte Masken, wobei die P-Maske auf der äußeren Gruppe in denselben Koordinaten wie die verschobene Mittellinie sitzt. Standardmodus ist „whole“, Auslauf des Hauptzugs `cubic-bezier(.53, 0, .45, 1)`; er bremst vor der Pause vollständig ab. Der P-Stamm nutzt weiterhin seine bisherige Kurve `.53, 0, .7, 1` und dieselbe längenabhängige Dauer. Pixelprüfung nach Korrektur: null sichtbare P-Pixel an sämtlichen frühen Positionen. Bei 375 und 1440 px Wiederabspielen, Endbild, Pause und unabhängiges P-Tempo geprüft; keine JavaScript-Fehler. Endbild bei 120 und 160 % Strichstärke ohne Alpha-Abweichung zur unmaskierten Vorlage, bei 60 % lediglich ein Antialiasing-Randpixel. Logo-Geometrie und SVG-Quelldateien unverändert.
- **Nicht funktioniert / offen:** Die bisherige gemeinsame Maske konnte trotz ausgeblendeter P-Maskenstücke einen Teil des P-Stamms über den Hauptzug freilegen. Die frühere Whole-Kurve lief außerdem über Hauptzug und P-Stamm zusammen; dadurch saß das eigentliche Abbremsen am falschen Ende. Beides im Styleguide korrigiert. Prüfung mit separatem lokalem Headless Chrome; physisches Handy nicht geprüft.

### 26.10.2026 · Codex · Farbpaletten nach Helligkeit sortiert
- **Versucht:** Lucas wünscht die Farbwerte von hell nach dunkel, die Textfarbe ganz rechts.
- **Funktioniert:** Beide Paletten im Styleguide stehen jetzt in der Reihenfolge Background, Surface, Button, Accent, Text. Die kleinen Farbbalken unter „Bedeutung“ folgen derselben Reihenfolge. Farbwerte und Gestaltung unverändert.
- **Nicht funktioniert / offen:** Keine offenen Punkte für diese Umsortierung.

### 26.10.2026 · Codex · Generierte Bildwelt nur in der Vorschau unter /1/
- **Versucht:** Lucas möchte die zusammengehörigen Fotos auch auf der separaten Website mit Custom-URL sehen, ausdrücklich nicht auf Paulas offizieller Startseite. Die vorhandene Version `1/index.html` anhand der Git-Historie als die unter `/1/` erhaltene frühere Website identifiziert.
- **Funktioniert:** Ausschließlich dort acht Galerie-, zwei Schulungs- und zwei Kontaktbilder durch vorhandene WebP-Motive ersetzt. Neue Fotos ohne zusätzliche Braun-/Pink-Tönung; Kontakt zeigt Empfang mit Wandlogo und Pflanze im pinken Keramiktopf. Das Handfoto bleibt ohne Logo in der Schale. Galerie heißt „Bildwelt / Beauty, nah dran.“ und kennzeichnet die generierten Motive, ebenso die Kurs- und Kontaktbilder. Echte Paula-Porträts bleiben erhalten. Vorschau erhält `noindex, nofollow`; relativen OG-Bildpfad korrigiert. Prüfung bei 375 und 1440 px: alle zwölf generierten Bildeinbindungen geladen, keine JavaScript-Fehler oder horizontale Seitenüberläufe, mobiles Menü funktioniert. Offizielle `index.html` und sämtliche gemeinsamen CSS-/JS-Dateien per Git-Vergleich unverändert.
- **Nicht funktioniert / offen:** Der bisherige Desktop-Ausschnitt der achten Galerieposition war noch auf die frühere Nagelaufnahme eingestellt; den Bildausschnitt für das Nagellack-Stillleben lokal in `/1/` angepasst. Einbau in die offizielle Startseite ist ausdrücklich nicht beauftragt. Die Custom-URL ist eine getrennte Vorschau, kein Zugriffsschutz.

### 26.10.2026 · Codex · 3D-Nagelpanels im Styleguide unter Bewegung
- **Versucht:** Lucas möchte das bestehende Three.js-Experiment direkt im Styleguide zeigen, Auswahl und Nagel nebeneinander wie auf der Einzelseite.
- **Funktioniert:** Vollbreite Live-Einbettung am Anfang von „Bewegung“, erreichbar über `styleguide.html#nagelpanels`. Bestehendes Experiment per `?embed=1` eingebunden, ohne Renderer oder Animationen zu duplizieren. Einbettungsansicht blendet den eigenen Kopf-/Hinweistext aus und hält die Panels auch auf dem Handy nebeneinander; die eigenständige Ansicht ohne Parameter bleibt unverändert. Prüfung bei 375 und 1440 px: aktiver Three.js-WebGL-Renderer, alle fünf Looks und Tastaturwechsel funktionieren, Beschreibung passt in den Nagel, keine internen Scrollbalken oder JavaScript-Fehler.
- **Nicht funktioniert / offen:** Physisches Handy weiterhin nicht geprüft. Die Panels bleiben abstrakte Gestaltungsstudien, keine neu behaupteten Behandlungen. Original-Experiment zusätzlich über einen Link erreichbar. Reduzierte Bewegung und der CSS-Fallback bei fehlendem WebGL wurden ebenfalls geprüft.

### 26.10.2026 · Codex · Logo-Bewegung auf /1/ und Styleguide vereinheitlicht; gepflegte Eleganz
- **Versucht:** Lucas meldet, dass der Header unter `/1/` noch die alte Bewegung nutzt, und möchte die Styleguide-Logos genauso animieren. Anschließend präzisiert er den mittleren Markenwert in Richtung clean, feminin, gepflegt und leicht glänzend.
- **Funktioniert:** Das separate Header-Skript auf einen durchgehenden Hauptzug mit längerem Auslauf umgestellt, Pause und P-Tempo erhalten. Dasselbe Skript animiert nun auch das Seitenleistenlogo und beide großen Logo-Beispiele im Styleguide. Eigene Masken je Kontur verhindern vorzeitige P-Punkte; pro Logo eindeutige IDs, Originalpfade beim Abspielen frisch aus dem SVG-Symbol übernommen, sodass der Strichstärke-Regler berücksichtigt bleibt. Cache-Version auf 5 erhöht, Einmal-Abspielen je Seitenpfad getrennt gespeichert. Die frühere Kurve fiel in der reproduzierbaren Zeitprüfung durch; die neue entspricht der festgelegten Kurve. Prüfung beider Seiten bei 375 und 1440 px: Abspielen und Hover-Wiederholung funktionieren, keine JavaScript-Fehler; P-Stamm während Hauptzug/Pause vollständig unsichtbar und fertiges Logo bis auf höchstens ein Antialiasing-Randpixel identisch zur unmaskierten Kontur. Die mittlere Karte heißt „Gepflegte Eleganz“, mit klaren Formen, glänzenden Oberflächen und sanftem Pink; Markenprofil synchronisiert.
- **Nicht funktioniert / offen:** Die vorherige Änderung war nur in der einstellbaren Styleguide-Demo umgesetzt, nicht im separat geladenen Header-Skript. Jetzt gemeinsam genutzt, bei reduzierter Bewegung statische Logos. Paulas wörtlicher Leitsatz und die offizielle Startseite unverändert; physisches Handy nicht geprüft.

### 27.10.2026 · Claude · Briefing Kurzprojekt 2 (Website) gefüllt
- **Versucht:** Lucas legt `kurs/briefing.md` (Ammers Vorlage, Abgabe bis morgen) ab und bittet, zu prüfen, was daraus umsetzbar ist und was ich übernehmen kann. Vorlage für PM Beauty ausgefüllt: Ziel, Zielgruppe, Handlung, Inhalt, drei Seiten, Anforderungen, Kriterien.
- **Funktioniert:** Fakten aus `docs/prd.md` und `docs/HANDOFF.md` übernommen (38 Behandlungen in fünf Kategorien, Öffnungszeiten, Schulungen, Gutscheine, 5.0-Bewertung, Keine-Preise-Regel). Ergebnis in `branding/briefing-website.md`.
- **Nicht funktioniert / offen:** Zielgruppe (Alter 20–50, München) ist eine Annahme, nicht aus Paulas Angaben belegt; von Paula bestätigen lassen. Die Vorlage nennt Ammers Beispielfragen zur Seitenauswahl; die Auswahl Startseite, Behandlungen, Kontakt ist meine Empfehlung. Die Website selbst wurde nicht geändert.

### 27.10.2026 · Codex · Lucas’ überarbeitetes Briefing korrigiert
- **Versucht:** `briefing.md` auf Lucas’ Wunsch möglichst nah am Original sprachlich korrigieren.
- **Funktioniert:** Rechtschreibung, Grammatik und Zeichensetzung korrigiert; Inhalt und Aufbau beibehalten. Dateiname im Pages-Workflow an Lucas’ Umbenennung angepasst.
- **Nicht funktioniert / offen:** Die Angaben zu drei Seiten und einem Onepager bleiben zur inhaltlichen Klärung unverändert.

### 27.10.2026 · Codex · Ziel und Zielgruppe im Briefing präzisiert
- **Versucht:** Auf Lucas’ Wunsch die Abschnitte „Ziel“ und „Zielgruppe und Situation“ konkreter formulieren.
- **Funktioniert:** Ziel als Vertrauensaufbau, offizielle Anlaufstelle, Angebotsüberblick und Buchungsmöglichkeit formuliert; Zielgruppe über Qualitätsanspruch und Zahlungsbereitschaft beschrieben und die Situation vor der Buchung konkretisiert.
- **Nicht funktioniert / offen:** Keine neue Zielgruppenrecherche; Formulierungen beruhen auf Lucas’ Angaben und dem bestehenden Projektkontext.

### 27.10.2026 · Codex · Zielgruppe und Situation als Stichpunkte
- **Versucht:** Den Abschnitt auf Lucas’ Wunsch in Stichpunkte umwandeln.
- **Funktioniert:** Bestehende Angaben in sechs Stichpunkten aufbereitet; Inhalt beibehalten.
- **Nicht funktioniert / offen:** Keine.

### 27.10.2026 · Codex · Experimentelle Website neben die Hauptseite verschoben
- **Versucht:** Lucas möchte die experimentelle Kopie im selben Ordner wie die anderen Website-Dateien und mit einem verständlichen Dateinamen.
- **Funktioniert:** `website/1/index.html` nach `website/index-experimentell.html` verschoben und alle 23 relativen Datei- und Bildpfade angepasst. Inhalt und Hauptseite unverändert.
- **Nicht funktioniert / offen:** Die bisherige Adresse `/1/` entfällt; neue Adresse ist `/index-experimentell.html`.

### 27.10.2026 · Codex · Geschlossene Rahmenbewegung, getrennte Regler und Gutschein-Abstand
- **Versucht:** Lucas meldet uneinheitliche, nach innen versetzte Rahmen und überlappende Gutscheine. Maßgebliche Präzisierung: „Linie durchgehend herumfährt“, gleichbleibend breit, vorne dunkler und hinten heller, ohne leere Stelle; Braun und Pink sowie Vorder- und Hinterfarben unabhängig einstellbar.
- **Funktioniert:** Browser-Reproduktion zeigte 1 px Rahmenversatz und −12 px Abstand zum Gutschein-Hinweis. In der experimentellen Version die alten SVGs durch eine geschlossene, maskierte Verlaufskontur an der Außenkante ersetzt; Fotos mitsamt Rand beschnitten, Schulungstextteile als ein Panel gefasst, Gutschein-Verschiebung im Layout reserviert (jetzt 24 px Abstand). Getrennte Regler für Breite und Vorder-/Hinterfarbe beider Farbwelten, inkl. Schwarz/Weiß, breitem Zahlenbereich, lokalem Speichern, Reset, kopierbaren Werten, Ziehen und Einklappen. Chrome-Tests bei 375/1440 px, an der 899/900-px-Grenze und mit Touch-Emulation bestanden; Außenkante zusätzlich am Foto geprüft. Hauptseite unverändert. Lucas’ bereits vorhandene Kürzung der Inhaltsliste im Briefing wird auf seine Anweisung „alles direkt auf main“ mitcommittet.
- **Nicht funktioniert / offen:** Ein zu hoher Sichtbarkeitsschwellwert und eine unvollständige Elementauswahl hatten Teile der bisherigen Animation ausgelassen. Das SVG maß die Innenfläche; eine spätere CSS-Regel überschrieb den Gutschein-Abstand. Der neue Verlauf bleibt geschlossen und pausiert nur außerhalb des Bildschirms bzw. bei reduzierter Bewegung. Prüfung auf einem physischen Handy nicht durchgeführt; Regler bleiben vorläufig, bis Lucas Werte festlegt.

### 27.10.2026 · Codex · Logo-Tüte statt Blumentopf im Kontaktbereich
- **Versucht:** Lucas möchte unten in der experimentellen Website die Tüte mit Logo und pinkem Label statt des Blumentopfs zeigen.
- **Funktioniert:** Vorhandenes Verpackungs-Mockup v3 eingesetzt, Originalmaße und Bildbeschreibung übernommen sowie KI-Hinweis auf Empfang und Verpackung aktualisiert.
- **Nicht funktioniert / offen:** Kein neues Bild generiert; die Hauptseite bleibt unverändert.

### 27.10.2026 · Codex / Imagegen · Schulungsplakate statt Behandlungsfotos
- **Versucht:** Lucas möchte nach Recherche zu Beauty-Schulungen zwei passende Titelbilder, die ausdrücklich als Schulungsangebote auffallen und zur bestehenden Website-Bildsprache passen.
- **Funktioniert:** Kursflyer von The Lash Co Academy und Katie Barnes Education visuell recherchiert, weitere reduzierte Kursdarstellung von Level Up Beauty Academy gesichtet. Zwei zusammengehörige Plakate mit eingebautem Imagegen generiert: große Schulungskennzeichnung, vorhandene Titel und Dauer, braune Serifenschrift auf Beige, ein pinkes Direktblitz-Stillleben mit Übungsunterlagen/Werkzeugen. PNG-Originale und WebP-Versionen gespeichert, nur in der experimentellen Website eingebunden. Vollständige Prompts und Quellen in `claude_background/branding/assets/mockups/SCHULUNGSPLAKATE-2026-10-27.md`.
- **Nicht funktioniert / offen:** Generierte Schrift ist Teil des Bildes, keine echte Gambarino-Satzdatei. Die Lernmaterialien sind illustrative Motive, keine dokumentierten Schulungsunterlagen. Keine fremden Bilder, Preise oder Zertifizierungsversprechen übernommen; Hauptseite unverändert.

### 28.10.2026 · Codex / Imagegen · Freigegebene Rahmenwerte, neue Paula-Porträts und URL-Variante mit drei 3D-Panels
- **Versucht:** Lucas liefert feste Rahmenwerte, möchte die Regler vorerst ausblenden, Konturen von Bildern entfernen und die frühere Gutschein-Staffelung zurück. Außerdem ein anderes Behandlungsmotiv statt der Nagel-Dopplung, zwei schärfere Direktblitz-Porträts von Paula sowie eine dritte URL-Variante mit drei abwechselnden Text-/3D-Abschnitten.
- **Funktioniert:** Gewünschte 1,4-px-Werte samt vier Farben in JSON, CSS und Regler-Reset übernommen; Regler nur noch mit `?regler=1`. Bildkonturen entfernt. Gutschein-Anordnung mit größerer, höherer Mittelkarte aus `ee7d697^` rekonstruiert, aktuelle Beträge und Abstand zum Hinweis beibehalten. Zwei breite Paula-Porträts mit Originalfotos als Identitätsreferenzen und ein Aquafacial-Motiv per eingebautem Imagegen erzeugt; unbeschnittene Master und WebP-Dateien gespeichert, mobile Hero-Darstellung mit Ausblenden per CSS. Vollständige Prompts in `claude_background/branding/assets/BILDER-2026-10-28.md`. `/1/` aus derselben experimentellen HTML-Quelle erzeugt: 38 vorhandene Leistungen in drei Gruppen, bestehender Nagel-Renderer plus reduzierter Wimpern-/Brauenbogen und weiche Hautfläche. Browser-Tests bei 375/1440 px sowie mit Touch-Emulation bestanden: Werte, Regler, keine Bildkonturen/Überlappung, identischer übriger Inhalt, alle Leistungen, drei echte WebGL-Renderer, Auswahl/Tastatur/Hash und reduzierte Bewegung. Inhalte auch ohne WebGL nutzbar. Offizielle Hauptseite unverändert.
- **Nicht funktioniert / offen:** Ein Test zeigte, dass das Scrollen zu einer Kategorie eine zufällig unter dem stehenden Mauszeiger liegende Leistung aktivieren konnte. Auswahl reagiert deshalb auf tatsächliche Mausbewegung statt bloßem Pointer-Eintritt. Die Porträts sind KI-bearbeitet und keine neu fotografierten Aufnahmen. Identitätsreferenzen und Bildausschnitte visuell gesichtet, kein automatischer Identitätsnachweis; physisches Handy nicht geprüft. Die generierte `/1/`-HTML nie separat pflegen; beim lokalen Ändern der Basis den Generator erneut ausführen.

### 28.10.2026 · Codex / Imagegen · Dampfbehandlung aus neuer Perspektive
- **Versucht:** Lucas möchte das Aquafacial-Bild in der Galerie durch Dampf auf dem Gesicht ersetzen und eine andere Perspektive als bei den vorhandenen Motiven sehen.
- **Funktioniert:** Mit eingebautem Imagegen ein neues Direktblitz-Stimmungsbild von schräg hinter dem Kopf erzeugt: sichtbarer Dampf über dem Gesicht, warmes Beige und dezenter Pinkton. Original-PNG und WebP gespeichert, in der experimentellen Basis eingebunden; `/1/` wird daraus erzeugt. Der vollständige Prompt steht in `claude_background/branding/assets/mockups/PROMPTS.md`.
- **Nicht funktioniert / offen:** Das Bild ist eine illustrative KI-Szene und kein Beleg für eine konkret angebotene Dampfbehandlung. Das vorherige Aquafacial-Motiv bleibt als Datei erhalten.

### 28.10.2026 · Codex / Imagegen · Textfreie Schulungsmotive und versetzte Panels
- **Versucht:** Lucas möchte keine Schulungstexte auf den Bildern, nur das Logo, sowie schmale Hochformatbilder und abwechselnd außen Leerraum; dieselbe Anordnung für die 3D-Panels.
- **Funktioniert:** Zwei bestehende Plakatmotive mit eingebautem Imagegen zu textfreien Hochformat-Stillleben umgearbeitet und das vorhandene PM-Monogramm als SVG ergänzt. Die experimentellen Schulungen und die drei `/1/`-3D-Zeilen auf Desktop alternierend versetzt; Mobil untereinander. Prompts und Originale liegen in `branding/assets/mockups/`. Chrome-Prüfung auf 375 und 1440 px, 38 Leistungen und WebGL-Fallback.
- **Nicht funktioniert / offen:** Illustrative Lernmaterialien sind keine dokumentierten Schulungsunterlagen; kein Test auf einem physischen Handy.

### 28.10.2026 · Codex · Rahmen der Behandlungskategorien
- **Versucht:** Lucas möchte mehr Kontrast am Anfang der Linie und Bewegung nur bei geöffneten oder mit der Maus berührten Kategorien.
- **Funktioniert:** Kategorien geschlossen einfarbig und statisch; bei geöffnetem oder mit der Maus berührtem Panel läuft der Verlauf mit etwas dunklerem Anfang. Farbregler bleiben wirksam. Im Browser auf 375 und 1440 px, Öffnen, Hover, tatsächliche Bewegung und reduzierte Bewegung geprüft; übrige Rahmen unverändert.
- **Nicht funktioniert / offen:** Kein physisches Handy getestet.

### 28.10.2026 · Codex · KI-Hinweise in der Vorschau
- **Versucht:** Lucas möchte die sichtbaren Hinweise auf KI-generierte Bilder von der Seite entfernen.
- **Funktioniert:** Die drei Hinweistexte in Galerie, Schulungen und Kontaktbereich aus der experimentellen Basis entfernt; zugängliche Bildbeschreibungen behalten die Einordnung als Stimmungsbilder, illustratives Stillleben oder Raumkonzept. `/1/` wird aus derselben Basis erzeugt. Die Herkunft bleibt in der internen Dokumentation festgehalten.
- **Nicht funktioniert / offen:** Keine neuen Bilder erstellt; die offizielle Hauptseite blieb unverändert.

### 28.10.2026 · Codex · Freie 3D-Objekte nach Nagelreferenz
- **Versucht:** Lucas möchte die 3D-Objekte ohne Hintergrundrahmen und ohne den Hinweis „Abstrakte Visualisierung“; das Nagellayout soll der separaten Referenz folgen.
- **Funktioniert:** Die drei 3D-Hintergrundflächen und Hinweise entfernt. Die Nagelform füllt ihre Fläche und trägt die ausgewählte Beschreibung wie im separaten Maniküre-Experiment; die anderen Beschreibungen bleiben in ihren Textpanelen. Barrierefreie Beschreibung als eigenständiges Tabpanel. Browser-Prüfung bei 375 und 1440 px, Auswahl und Fallback ohne WebGL bestanden.
- **Nicht funktioniert / offen:** Die bestehende Referenz wurde auf die längere tatsächliche Leistungsliste übertragen; ein physisches Handy wurde nicht geprüft.

### 31.10.2026 · Claude · Ordner zusammengeführt, design.md, Seitenplan, Briefing
- **Versucht:** Kurs- und Projektordner zusammenführen, Aufgabe bis Montag auswerten, `design.md` nach Ammers Vorlage füllen, Briefing und Seitenmodell bereinigen.
- **Funktioniert:** Vorlagen nach `vorlagen/`, `kurs`-Symlink repariert. `design.md` aus `style.css` und Styleguide abgeleitet (Hex aus den HSL-Variablen berechnet). Briefing auf das Onepager-Modell festgelegt, `seitenplan.md` angelegt.
- **Nicht funktioniert / offen:** Kontrast nicht gemessen, kein Handy-Test, Gutschein-Links weiter Platzhalter (echte Links fehlen, nicht erfunden). Seitenskizze nur als Text, nicht als Bild.

### 31.10.2026 · Claude · Arbeitsregeln festgelegt
- **Versucht:** Ammers Website-Prompt (Discord, 28.10.) auf den Ist-Stand übertragen und Lucas' Arbeitsweise verbindlich festhalten.
- **Funktioniert:** Der Bau-Prompt (Plan, Startseite, Unterseite) entfällt, weil die Seite schon steht. Übernommen: eine Änderung pro Prompt, jede Änderung sofort ins Logbuch, bei Grundsätzlichem zuerst `design.md`. Regeln im Abschnitt „Arbeitsweise“ der `CLAUDE.md`, dazu zwei Memory-Einträge.
- **Nicht funktioniert / offen:** Nichts. Entscheidung Lucas: Gutschein-Links bleiben unverändert.

### 31.10.2026 · Lucas · Abschlussprüfung für Montag
- **Versucht:** Seite auf Handy und Desktop durchgegangen, Doppelungen und `workflow.md` gegengelesen.
- **Funktioniert:** Navigation und Bedienung auf beiden Geräten in Ordnung, keine Doppelungen, Workflow geprüft (Angabe von Lucas, nicht von Claude nachgemessen).
- **Nicht funktioniert / offen:** Nichts gemeldet.

### 31.10.2026 · Claude · Nagelpanels im Styleguide als Komponente, Experiment gelöscht
- **Versucht:** Lucas wollte das alte Einzel-Experiment `manicure-panels.html` löschen, weil die Komponente schon im Behandlungsbereich der Vorschau steckt. Der Styleguide band es aber per iframe ein (sonst 404).
- **Funktioniert:** Neue `js/styleguide-nails.js` baut dieselbe Struktur und Klassen wie `/1/` (`service-block`, `service-object`, `css/service-panels.css`) und lädt den gleichen Renderer `service-panels-3d.js`, mit den 14 Maniküre-Leistungen der Website. iframe und Link entfernt, `manicure-panels.html` gelöscht. Im Headless-Chrome bei 1440 und 390 px geprüft: WebGL-Renderer aktiv, Auswahl „Shellack mit French“ zeigt die French-Spitze. Außerdem lokal Symlink `website/branding`, damit `/branding/…` wieder lädt (nur lokal, nicht im Repo).
- **Nicht funktioniert / offen:** Die Hauptseite `index.html` enthält die 3D-Panels nicht, nur die Vorschau `/1/` (Lucas hatte „in der Webseite verbaut“ gesagt). `build-manicure-3d.cjs` schreibt noch in die gelöschte HTML-Datei und ist damit überholt. Kein physisches Handy getestet.

### 31.10.2026 · Claude · „Buchen“-Button neben die Überschrift der Behandlungs-Frames
- **Versucht:** Lucas wollte den breiten „Termin buchen“-Button unter den Behandlungs-Frames klein neben die Überschrift („Form, Farbe und Finish.“) setzen und in „Buchen“ umbenennen, in allen drei Frames.
- **Funktioniert:** In `js/service-variant.js` sitzt der Button jetzt in einer Kopfzeile (`.service-head`) rechts neben dem Titel, Klasse `btn-sm`, Beschriftung „Buchen“, `aria-label` bleibt „Termin buchen: <Bereich>“. Gilt für Maniküre, Wimpern & Brauen und Haut & PMU auf `/1/`; `/1/` neu generiert. Der Styleguide-Frame hat denselben Button. Bei 390 und 1440 px im Headless-Chrome angesehen; Cache-Versionen erhöht.
- **Nicht funktioniert / offen:** Haut & PMU nicht einzeln angesehen (gleicher Code). Die Hauptseite `index.html` ist nicht betroffen, weil sie diese Frames nicht enthält. Kein physisches Handy getestet.

### 31.10.2026 · Claude · Frames mit der Maus ziehen statt Regler
- **Versucht:** Die Regler (Eintrag davor) waren nicht, was Lucas wollte: Er wollte die Frames direkt mit der Maus ziehen.
- **Funktioniert:** `js/service-tuner.js` ersetzt die Regler durch Ziehgriffe an Text-Frame und Objekt-/Nagel-Frame (linke und rechte Kante, Unterkante, untere Ecken). Breite setzt `--sp-copy-w` bzw. `--sp-stage-w`, Höhe `--sp-row-h` (Liste scrollt, Objekt füllt den Frame). Aktiv automatisch lokal (localhost/LAN) oder mit `?regler=1`, auf der Live-Seite sonst nicht. Unten links „Kopieren“ (CSS-Block in die Zwischenablage) und „Zurücksetzen“, Werte bleiben im Browser. Per simulierter Maus im Headless-Chrome geprüft: Text-Frame 624→474 px, Objekt-Frame 324→535 px, Höhe 606→526 px.
- **Nicht funktioniert / offen:** Auf dem Handy (eine Spalte) wirkt nur die Höhe. Gezogene Werte sind noch nicht als CSS-Standard übernommen (dafür „Kopieren“ und mir schicken). Kein Test mit Touch.

### 31.10.2026 · Claude · Gezogene Maße als Standard festgelegt
- **Versucht:** Lucas hat die Frames per Maus eingestellt und die Werte `--sp-row-h:437px; --sp-copy-w:601px` geschickt.
- **Funktioniert:** In `css/service-panels.css` sind 437 px Zeilenhöhe und 601 px Text-Frame jetzt der feste Standard ab 800 px Breite (Objekt-Frame füllt den Rest, Liste scrollt). Ziehgriffe überschreiben das lokal, „Zurücksetzen“ führt auf diese Werte zurück. Alle drei Zeilen bei 1440 px angesehen.
- **Nicht funktioniert / offen:** Am Handy unverändert (eine Spalte, alte Höhen). Kein Touch-Test.

### 31.10.2026 · Claude · Erklärtexte unter Wimpern/Brauen und Haut/PMU ausgeblendet
- **Versucht:** Lucas wollte die Beschreibung unter der Liste (Name und Satz zur gewählten Leistung) in den beiden unteren Frames entfernen; wie sie dort angezeigt wird, klären wir später.
- **Funktioniert:** In `js/service-variant.js` wird die Beschreibung für Wimpern und Haut nicht mehr gezeigt (nur `hidden`, der Inhalt wird weiter gepflegt, damit die spätere Anzeige schnell geht). Maniküre unverändert (Text im Nagel). `/1/` neu generiert, Haut-Frame bei 1440 px angesehen.
- **Nicht funktioniert / offen:** Wo die Beschreibung für Wimpern und Haut künftig stehen soll, ist offen.

### 31.10.2026 · Claude · Seitenprofil für Haut & Permanent Make-up (zwei Varianten)
- **Versucht:** Lucas wollte im dritten Frame statt des 3D-Ovals ein abstraktes, helles Seitenprofil einer Frau: Wimpern verlängern sich, Lippen und Brauen werden dunkler. Zwei Varianten untereinander (Frame dupliziert, später eine löschen): 1 nur das Gesicht (Bildausschnitt wie sein Screenshot 1), 2 der ganze Kopf als Silhouette (Screenshot 2).
- **Funktioniert:** In `js/service-variant.js` und `css/service-panels.css` direkt eingebaut (keine separate Datei). Ein handgezeichneter SVG-Pfad dient für beide Varianten, nur der Bildausschnitt (`viewBox`) unterscheidet sich. Auswahl steuert den Zustand: Microblading/Powderbrows → Brauen dunkel; Lippenpigmentierung → Lippen dunkel; Nachbehandlung/Auffrischung → Brauen und Lippen dunkel, Wimpern verlängert; Remover → alles hell; Microneedling → Punktstruktur und Glow; übrige Gesichtsbehandlungen → Glow. Übergänge 0,7–0,9 s, bei „Bewegung reduzieren“ keine. Im Headless-Chrome alle Zustände bei 1440 px angesehen.
- **Nicht funktioniert / offen:** Das Profil ist eine einfache Handzeichnung (keine Vorlage nachgezeichnet, die Screenshots dienten nur als Ausschnitt-Idee); Nase und Kinn wirken noch glatt. Die Wimpern sind nur an Auffrischung/Nachbehandlung verlängert, weil die Leistungsliste dort keine Wimpernbehandlung hat. Die zweite Variante ist zum Löschen vorgesehen. Kein Test am Handy.

### 31.10.2026 · Claude · Profil-Umriss aus der Referenz extrahiert
- **Versucht:** Lucas lehnte die handgezeichnete Profilform ab („das ist nicht die Silhouette“) und verlangte, den Umriss aus seinen beiden Referenzbildern zu gewinnen.
- **Funktioniert:** Beide Bilder (Kopf mit Hals, Gesichtsausschnitt) per OpenCV geglättet, mit Schwellwert in Schwarz/Weiß getrennt, die größte Kontur verfolgt und als SVG-Pfad gespeichert (Kontrolle: Kontur grün über das Original gelegt, sitzt auf dem Rand). Lippen aus dem Umriss abgeleitet (Profil x(y) im Lippenbereich), Brauen, Lid und Wimpern an den im Bild gemessenen Stellen gesetzt. Beide Varianten in `service-variant.js` eingebettet; Zustände wie zuvor. Bei 1440 px angesehen.
- **Nicht funktioniert / offen:** Die Umrisse stammen aus fremden Fotos (Quelle unbekannt). Das Repo ist öffentlich; ob die Silhouetten so bleiben dürfen, ist nicht geklärt. Lippen wirken durch die Pixelkontur etwas kantig, Brauen- und Wimpernpositionen sind geschätzt. Bei der Gesichtsvariante bleibt die Bildkante links hart (wie im Ausschnitt). Kein Handytest.

### 31.10.2026 · Claude · Profil als reine Silhouette im 3D-Panel
- **Versucht:** Lucas wollte nur die Silhouette ohne Brauen, Lippen und Wimpern, und als 3D-Panel wie bei den Nägeln.
- **Funktioniert:** Brauen, Lippen, Wimpern und alle Zustände entfernt. In `claude_background/branding/experiments/service-panels-3d.js` neue Art `profile`: der extrahierte Umriss wird als abgerundete, glänzende Platte (ExtrudeGeometry mit Bevel, Klarlack, gleiche Beleuchtung wie die anderen Panels) gerendert, leichte Drehung nach Maus und langsames Schweben. Bundle `website/js/service-panels-3d.js` mit three 0.184.0 und esbuild neu gebaut (Nagel- und Wimpern-Panels unverändert). Beide Varianten bei 1440 px angesehen, Farbe auf Rosé nachgezogen, weil sie zuerst fast weiß wirkte.
- **Nicht funktioniert / offen:** Die Umrisse stammen weiter aus fremden Fotos. Die Auswahl in der Liste ändert die Platte noch nicht. Kein Handytest.

### 31.10.2026 · Claude · Gesichts-Variante entfernt, Kopf-Silhouette bleibt
- **Versucht:** Lucas entschied sich gegen die Variante „nur das Gesicht“.
- **Funktioniert:** Zweiter Frame samt Gesichts-Umriss aus `js/service-variant.js` entfernt; die Kopf-Silhouette ist jetzt der einzige Haut-&-PMU-Frame (Nr. 03, ID `gesicht`, damit die Menü-Anker wieder normal greifen). `/1/` neu generiert.
- **Nicht funktioniert / offen:** Nichts.

### 31.10.2026 · Claude · Kopf ohne feste Drehung
- **Versucht:** Lucas bemerkte, dass ich die Kopf-Silhouette gedreht hatte, und wollte keinen starren Blick nach vorn.
- **Funktioniert:** Die feste Drehung (−0,32 rad) ist weg: Ruhehaltung ist das exakte Profil der Vorlage. Der Kopf dreht sich nur bei Mausbewegung zum Zeiger (bis etwa 40°) und kehrt zurück. Bundle neu gebaut, Ruhehaltung bei 1440 px angesehen; die Maus-Drehung selbst nicht im Browser getestet.
- **Nicht funktioniert / offen:** Ich habe „don't just have a forward look“ als „nicht starr geradeaus“ gedeutet; falls etwas anderes gemeint war (z. B. dauerhaft geneigte Haltung), nachfragen. Kein Handytest, dort gibt es keine Mausdrehung.

### 31.10.2026 · Claude · Kopf statisch und vollständig im Frame
- **Versucht:** Lucas: Der Kopf bewegt und neigt sich beim Hover, Gesicht und Hinterkopf sind abgeschnitten.
- **Funktioniert:** Jede Bewegung entfernt (keine Mausdrehung, kein Schweben, keine Lichtbewegung). Der Kopf wird jetzt nach der Frame-Breite skaliert (`group.scale` in `resize()` aus Umrissbreite und Seitenverhältnis), sodass Nase und Hinterkopf nie am Rand abgeschnitten werden. Bundle neu gebaut, bei 1440 px angesehen: ganzer Kopf sichtbar.
- **Nicht funktioniert / offen:** Dadurch ist der Kopf im schmalen Objekt-Frame etwas kleiner; breiter über den Ziehgriff oder die Spaltenbreite. Kein Handytest.

### 10.11.2026 · Claude · Fließender Hintergrund nach tuxkarma.co auf `/1/`
- **Versucht:** Lucas wollte den Hintergrund von tuxkarma.co (Tux Creative House, Awwwards Site of the Day 16.10.2023) auf `/1/`, etwas leiser und in der PM-Palette, als Variante Braun und Pink, mit Regler. Claude hat deren `app.js` gelesen: Dort ist der Hintergrund ein Verlaufsvideo als Textur, mit halber Auflösung gerendert (daher weich). Darüber liegt eine unsichtbare Ebene aus weichen „Pinsel“-Flecken, die an der Maus und beim Scrollen an Panel-Kanten entstehen, wachsen, sich drehen und verblassen (×0,98 pro Bild). Deren Wert wird zu Winkel und Länge einer Verschiebung, das Bild verwirbelt.
- **Funktioniert:** Nachbau in reinem WebGL in `js/service-variant.js` (nur `/1/`), CSS in `service-panels.css`. Statt Video ein prozeduraler, verwirbelter Rauschverlauf aus den `design.md`-Farben (Braun: #F6EDEA, #EEDED8, #E7D2CA, tiefer #D9BCB0, Akzent Pink #E1C1C6; Pink: #F0E0E2, #E8CFD3, #E1C1C6, tiefer #D2A9B0, Akzent Braun #E7D2CA). Maus-Spur und Scroll-Wellen wie bei Tux, Verzerrung 0,08 statt 0,2. Körnung als CSS-Ebene. Regler „Hintergrund“ unten rechts (localhost, `?regler=1` oder `?hintergrund=1`): Variante, fünf Farben je Variante, 14 Bewegungs-/Oberflächenwerte, Kopieren, Zurücksetzen. Pausiert bei verstecktem Tab, steht still bei reduzierter Bewegung, ohne WebGL CSS-Verlauf. Geprüft mit Playwright bei 1440 und 375 px: beide Varianten, Ziehen, Einklappen, Zahl über dem Reglerbereich, Speichern, Reset; `index-experimentell.html` bleibt ohne Hintergrund.
- **Nicht funktioniert / offen:** Erster Versuch (Formgröße 1,1, drei Rauschoktaven) sah nach Marmor aus statt nach weichen Wolken; auf 0,5 und zwei Oktaven gesenkt. Kein Test auf dem echten Handy, Akku-/Wärmeverhalten dort ungeprüft. Ob Braun oder Pink Standard wird, entscheidet Lucas.

### 10.11.2026 · Claude · Hintergrund auf `/1/` neu, nach genauerer Analyse von tuxkarma.co
- **Versucht:** Lucas fand die erste Fassung schlecht, vor allem den Fluss. Claude hat diesmal auch das Video `fond.mp4` (1280×720, 14,6 s Schleife) in Einzelbildern angesehen und die drei Pinsel-PNGs geladen. Erkenntnis: Das Video zeigt große, glatte, gefaltete Farbbahnen mit hellen Kanten, kein Rauschen und keine Wolken. Die Pinsel sind Ringe aus fünf weichgezeichneten Klecksen (einer mit gefülltem Kern). Sie werden pro Bild in eine eigene, schwarz geleerte Ebene gestempelt, nicht als Formel berechnet; ihre Helligkeit wird zu Winkel und Länge der Verschiebung. Daher die Wirbel. Grain gibt es dort nicht (`.blurNoise` steht auf Deckkraft 0).
- **Funktioniert:** Neu gebaut in zwei WebGL-Durchgängen in `js/service-variant.js`: (1) Pinsel-Ebene mit nachgezeichneten Ring-Pinseln, Maus-Stempel pro Bild ab 4 px Bewegung, Werte wie bei Tux (450 px, 0,55 → hier 0,45, ×0,98, Wachstum auf 1,67, Drehung), beim Scrollen weiche Balken und Ringe an den Kanten der Panels; (2) gefaltete Farbbahnen aus verschachtelten Sinuswellen mit Glanz an den Falten, doppelt so schnell wie vorher. Verschiebung 0,12 statt Tux 0,2, Farben aus `design.md` plus je eine tiefere Stufe (#D4B0A2 / #CF9FA8). Regler um Kantenweichheit, Glanz und Faltung erweitert, Tux-Werte stehen an den Reglern. Playwright: 61 fps im Testbrowser bei 1440 und 375 px, Maus-Verwirbelung im Bild sichtbar.
- **Nicht funktioniert / offen:** Der Hintergrund scheint durch die halbtransparenten Panels (z. B. Behandlungen) leicht durch; das kommt von der bestehenden Panel-Deckkraft. Kein Test auf dem echten Handy.

### 10.11.2026 · Claude · 3D-Behandlungen auf `/1/` entfernt
- **Versucht:** Lucas wollte die Dienstleistungen mit den 3D-Objekten auf `/1/` weg und stattdessen die Darstellung der anderen Seiten.
- **Funktioniert:** Der Teil von `service-variant.js`, der den Abschnitt ersetzt hat, ist gelöscht; `/1/` zeigt jetzt dasselbe Akkordeon wie `/` und `index-experimentell.html`, der Three.js-Renderer wird nicht mehr geladen. Die Frame-Zieh-Leiste (`service-tuner.js`) erscheint nur noch, wenn es die alten Frames gibt. `design.md` (Bewegung) und die Übergabe angeglichen.
- **Nicht funktioniert / offen:** Der 3D-Nagel im Styleguide bleibt unverändert. Der alte Code ist nur noch in der Git-Historie.

### 10.11.2026 · Claude · Behandlungen als drei Ovale auf `/1/`
- **Versucht:** Lucas schickte zwei Screenshots von tuxkarma.co (Ovale als Kontur, beim Hover gefüllt) und wollte die Behandlungen so: drei Ovale nebeneinander, die rechte Hälfte des Screenshots gespiegelt, ruhend nur der Titel, beim Hover gefüllt mit etwa sechs Leistungen. Dazu die Ansage: ab jetzt alles direkt auf der Arbeitsseite, keine Extra-Versionen; der Regler ist deshalb auf `/1/` immer sichtbar.
- **Funktioniert:** `service-variant.js` ersetzt auf `/1/` das Akkordeon durch drei Ovale (Maniküre; Wimpern & Brauen; Haut & Permanent Make-up), je sechs echte Leistungsnamen aus dem Akkordeon, gekürzt um Klammerzusätze, plus „Alle N Leistungen“ zur Buchung. Ruhend 1 px Kontur in der Textfarbe, beim Hover/Fokus gefüllt (`--color-primary`, Text `--color-on-primary`), Titel blendet aus, Liste ein. Vierzackige Sterne zwischen den Ovalen wie im Screenshot. Abschnitt ohne eigenes Panel, die Ovale liegen direkt auf dem fließenden Hintergrund. Handy: untereinander, Antippen öffnet. Menü-Anker öffnen das passende Oval. Playwright 1440/375 px: Ovale 376×588 bzw. 330×458, Liste passt hinein, kein Querscrollen.
- **Nicht funktioniert / offen:** Erster Wurf: Prozent-Innenabstand bezog sich auf die Zeilenbreite, nicht das Oval; Inhalt saß schief und die Ovale wurden zu hoch. Behoben. Nur sechs von bis zu 14 Leistungen pro Oval sichtbar, der Rest über die Buchung. Kein echtes Handy getestet.

### 10.11.2026 · Claude · Drei getrennte Websites
- **Versucht:** Lucas hat die drei Fassungen benannt und getrennt: „Paula's website“ (echte Studio-Seite, nicht mehr anfassen), „Ammers website v1“ (abgeschlossene Kursfassung mit KI-Bildern und Behandlungsliste), „Ammers website v2“ (fließender Hintergrund, einzige Arbeitsfassung). Jede in einem eigenen Ordner.
- **Funktioniert:** `website/` heißt jetzt `Paula's website/`; `Ammers website v1/` und `Ammers website v2/` sind vollständige Kopien mit eigener `index.html` (aus `index-experimentell.html` bzw. der früheren `/1/`-Seite). `build-variants.py` gelöscht, v2 erzeugt sich nicht mehr aus v1. Der Pages-Workflow setzt `/`, `/v1/`, `/v2/` zusammen, alte Adressen `/index-experimentell.html` und `/1/` leiten weiter. Lokaler Server `claude_background/scripts/serve.py` bildet dieselben Pfade nach und schaltet den Browser-Cache ab (Chrome hatte eine alte `/1/` gezeigt). Geprüft: alle drei Seiten laden ohne Fehler, Paula-Seite unverändert.
- **Nicht funktioniert / offen:** Bilder und Schriften liegen jetzt dreifach im Repo (je ca. 9 MB). Alte Testskripte unter `claude_background/tests/` zeigen noch auf die alten Pfade.

### 10.11.2026 · Claude · v2: Seitenrand-Regler, Galerie-Wörter, Partikel-Übergang
- **Versucht:** Lucas: Inhalte am Desktop nicht bis an den Rand, Seitenrand per Regler (Hero bleibt randlos; Vorgabe per Screenshot bei 80 % Zoom). Galeriebilder unter dem Hero zeigen beim Hover ein Wort zur Leistung. Flächen wechseln nicht sofort, sondern Partikel fliegen ein und verschmelzen zur neuen Vollfarbe.
- **Funktioniert:** Nur in `Ammers website v2/`. Seitenrand als `--v2-side` (Standard 13,25 vw ≙ dem Screenshot: 212 px bei 1600 px Breite), gilt ab 900 px für alle Container, Galerie und das Bewertungs-Panel; Hero unverändert. Galerie: acht Wörter nach den Motiven (Lips, Lashes, Facials, Nails, Nail Art, Microneedling, Masks, Shellac), englisch wie in Lucas' Beispielen. Partikel-Übergang als gemeinsames Modul `pmParticleFill`: ein Canvas pro Fläche, Partikel auf einem leicht verschobenen Raster, starten versetzt (zufällig plus Abstand zum Einstiegspunkt der Maus), fliegen ein, wachsen und schließen die Fläche; beim Verlassen umgekehrt. Ovale nutzen es jetzt auch. Regler heißt „Regler“, neu: Layout > Seitenrand, Partikel > Dauer, Größe, Anflugweite, Staffelung. Playwright 1280/375 px: Zwischenbild und Endzustand angesehen, kein Querscrollen, Antippen am Handy füllt.
- **Nicht funktioniert / offen:** Wörter sind englisch, deutsche Fassung wäre ein Tausch in `index.html`. Andere Hover-Animationen unverändert, wie gewünscht. Kein echtes Handy getestet.

### 10.11.2026 · Claude · v2: Partikel als feines Korn
- **Versucht:** Lucas zeigte gather.be-of-dao.com als Vorbild: sehr, sehr feine Partikel wie Filmkorn, keine Kleckse.
- **Funktioniert:** Partikel-Übergang neu: jedes Gerätepixel ist ein Korn (ImageData statt gezeichneter Kreise). Jedes Korn hat einen Schwellwert aus Zufall und Abstand zum Einstiegspunkt der Maus; steigt der Fortschritt darüber, wird es farbig. So sammelt sich eine Kornwolke um den Mauspunkt und verdichtet sich zur Vollfläche, beim Verlassen löst sie sich auf. Ein Teil des Rauschens wird pro Bild neu gewürfelt, der Rand flimmert. Regler: Dauer (1100 ms), Korngröße (1 Gerätepixel), Flimmern am Rand, Staffelung. Gespeicherte Reglerwerte auf neuen Schlüssel gesetzt, damit alte Werte nicht stören. Zwischenbilder bei 1280 px angesehen.
- **Nicht funktioniert / offen:** Auf Retina sind die Körner halb so groß wie im Test (1 statt 2 CSS-Pixel pro Korn), dort also noch feiner; am echten Gerät nicht geprüft.

### 10.11.2026 · Claude · v2: Schulungen in Lucas' Skizzenformen
- **Versucht:** Lucas lieferte eine Handskizze auf Karopapier (`claude_background/branding/assets/sketches/2026-11-10-schulungen-formen.jpg`): links eine D-Form (runde Seite außen, gerade Seite mit kleinen Ecken), rechts ein Rechteck mit großen Ecken, gleich hoch. Die kleinere D-Form trägt das Bild; einmal rund links, einmal rund rechts.
- **Funktioniert:** Maße aus den Karos abgelesen (D ca. 7,5 × 9,7 Kästchen, Rechteck ca. 14 × 9,9, Abstand ca. 1). Umgesetzt mit `border-radius` in Prozent: D `64% 13% 13% 64% / 50% 10% 10% 50%` (gespiegelt für die zweite Schulung), Text-Rechteck `9% / 13%`, Spalten 35 : 65. Erste Schulung D links, zweite D rechts; das PM-Zeichen wandert bei der zweiten nach links unten, damit es nicht in die Rundung fällt. Handy: D-Form 80 % breit, abwechselnd links/rechts, Karte darunter, ohne gemeinsame Hintergrundkarte. Bei 1280/375 px angesehen.
- **Nicht funktioniert / offen:** Die Skizze ist freihändig; Kurvenverlauf ist angenähert (Ellipsenbogen), nicht nachgezeichnet. Kein echtes Handy.

### 10.11.2026 · Claude · v2: Schulungen nach zweiter Skizze (verzahnte Bilder)
- **Versucht:** Lucas ersetzte die erste Skizze durch eine zweite (`claude_background/branding/assets/sketches/2026-11-10-schulungen-formen-2.jpg`): vier Formen, versetzt in drei Spalten. Die zwei inneren sind die Bilder; sie teilen sich die Mittelspalte und greifen entlang einer schrägen Kante ineinander. Oben Bild + Text rechts (1. Schulung), unten Text links + Bild (2. Schulung).
- **Funktioniert:** Maße aus den Karos: Spalten 335 : 240 : 332, oberes Bild verliert die Ecke unten links, unteres die Ecke oben rechts, beide Schrägen mit gleicher Steigung (1,24), damit der Spalt gleich breit bleibt. Umsetzung als ein Raster für beide Schulungen (`display:contents` auf den Artikeln), Überlappungszeile 0,5 × Spaltenbreite, Bildzuschnitt per `clip-path: shape()` mit kleinen Rundungen an den Knicken, `polygon()` als Ersatz für ältere Browser. Texte kompakter gesetzt (kleinere Badges, Vorteile als Liste mit Symbol statt Kacheln), damit die Textflächen ungefähr die Skizzen-Proportion halten. Handy: untereinander, kleinere Schrägen.
- **Nicht funktioniert / offen:** Erst falsch: `cqw` auf dem Raster selbst bezog sich auf das Fenster statt auf den Container, die Überlappung war zu groß. Behoben (Container eine Ebene höher). Die Textflächen sind etwas höher als in der Skizze, weil der Inhalt nicht kürzer werden soll. Kein echtes Handy.

### 10.11.2026 · Claude · v2: Schulungen exakt gespiegelt, Abstände und Rundungen −30 %
- **Versucht:** Lucas: Die beiden Schulungen sollen perfekte Spiegelbilder sein (oben spiegelt unten), Abstände zwischen den Rahmen und Rundungen etwa 30 % kleiner.
- **Funktioniert:** Unteres Bild ist jetzt das obere um 180° gedreht (Schräge von oben 100 % − 0,76 Spaltenbreiten bis rechts 0,942), Außenspalten gleich breit (333,5 : 240 : 333,5), beide Zeilen gleich hoch (`1fr … 1fr`), dadurch Bilder und Textflächen je 237 × 473 bzw. 329 × 473 px bei 1280 px. Spalt 3,4 → 2,38 cqw, Eckradius 0,17 → 0,119, Knickrundung 0,09 → 0,063 Spaltenbreiten; Überlappung neu berechnet (0,494), damit der schräge Spalt so breit ist wie der gerade. Handy-Radien ebenfalls −30 %.
- **Nicht funktioniert / offen:** Kein echtes Handy.

### 10.11.2026 · Claude · v2: Lucas' Braun-Werte als Standard
- **Versucht:** Lucas hat den Hintergrund für Braun mit dem Regler eingestellt und die exportierten Werte geschickt: „save this for brown“.
- **Funktioniert:** Werte als Standard in `js/service-variant.js` übernommen (Grund #AF7A6A, Töne #E8CCBF / #D3B6A7 / #DAA995, Akzent #E6B7BE; Farbstärke 2,4, Tempo 0,3, Formgröße 2,3, Faltung 0,76, Scroll-Mitlauf 1, Auflösung 0,99, Körnung 0,08 usw.). Damit Braun und Pink sich nicht gegenseitig überschreiben, hat jetzt jede Variante eigene Hintergrund-Bewegungswerte; Seitenrand und Partikel (Korngröße 24, Flimmern 0,12) gelten für beide. Pink bleibt bei den bisherigen Werten. Neuer Speicherschlüssel, alte Browserwerte greifen nicht mehr. Geprüft: Start in Braun mit den neuen Werten, Wechsel zu Pink und zurück behält beide Sätze.
- **Nicht funktioniert / offen:** Der dunklere Grund (#AF7A6A) senkt den Kontrast für Text, der direkt auf dem Hintergrund steht (Überschriften, Eyebrows); nicht gemessen.

### 10.11.2026 · Claude · v2: Pink-Werte übernommen, Regler entfernt
- **Versucht:** Lucas schickte seine Pink-Einstellung (Formgröße 3,6 soll auch für Braun gelten) und wollte danach die Regler von der Seite.
- **Funktioniert:** Pink-Farben #F0E0E2 / #E5C2C9 / #C9A6AD / #AC8089, Akzent #E6D0C6, Bewegung wie Braun bis auf die Formgröße; Formgröße 3,6 jetzt für beide. Regler-Panel, sein CSS, die gespeicherten Browserwerte und die alte Frame-Zieh-Leiste (`service-tuner.js`) entfernt; die freigegebenen Werte stehen fest im Code. Braun bleibt Standard, `?bg=pink` zeigt Pink. Geprüft ohne gespeicherte Werte: beide Varianten laden mit den neuen Werten, kein Regler sichtbar, keine Fehler.
- **Nicht funktioniert / offen:** Der ältere Rahmen-Regler in `experiment-frames.js` erscheint weiterhin nur mit `?regler=1` (seit Kurzprojekt 1 so), sonst nie.

### 10.11.2026 · Claude · v2: Übergang wieder fein, dreimal schneller
- **Versucht:** Lucas: Der Übergang ist jetzt sehr pixelig, außerdem 3× schneller.
- **Funktioniert:** Ursache war die übernommene Korngröße 24 aus dem Regler-Export (24 Gerätepixel pro Korn = sichtbare Blöcke). Zurück auf 1 Gerätepixel, Dauer 1100 → 367 ms. Bei 2× Pixeldichte angesehen: feines Korn.
- **Nicht funktioniert / offen:** –

### 10.11.2026 · Claude · v2: Sterne weg, Oval-Kontur 3×, Hintergrund wechselt Braun ↔ Pink je Abschnitt
- **Versucht:** Lucas: Sterne zwischen den Ovalen entfernen, Konturen dreimal so dick, und der Hintergrund soll zwischen den Abschnitten von Braun zu Pink wechseln, weich und natürlich.
- **Funktioniert:** Sterne aus JS und CSS entfernt, Oval-Kontur 1 → 3 px. Hintergrund: Abschnitte mit Pink-Thema (Behandlungen, Bewertungen) gelten als Pink, alle anderen als Braun. Ziel ist der Pink-Anteil in einem Band um die Bildschirmmitte (±35 % Höhe), die gezeigte Mischung gleitet mit 0,9 s Zeitkonstante dorthin; Shader-Farben und Seitenfarbe werden zwischen Lucas' beiden Paletten gemischt. Gemessen: nach dem Scrollen zu den Behandlungen Seitenfarbe nach 0,4 / 0,8 / 1,5 / 2,5 s von #AF7A6A über #C49A90 und #DCC0BC zu #E9D6D6. `?bg=pink` bzw. `?bg=brown` hält eine Farbe fest.
- **Nicht funktioniert / offen:** Welche Abschnitte pink sind, folgt der bestehenden Zuordnung; andere Wünsche (z. B. abwechselnd) wären eine Zeile. Kein echtes Handy.

## Werkzeuge

Reihenfolge, wie sie tatsächlich gelaufen ist (18. und 19.10.2026):

1. **Lucas' Handskizze** → Form des gedrehten E.
2. **Codex und Claude Code parallel** → Wortmarke als Vektor: Python mit fontTools für die Schriftkonturen (erst Cormorant Unicase, dann Italiana), das E als eigener Pfad, Sharp für Vorschaubilder. Pillow erzeugt später die Web-Bilder (`make_images.py`). Zwei Agenten bekamen dieselbe Aufgabe, um Varianten zu vergleichen.
3. **Figma** (über die Plugin-API aus Claude Code befüllt) → alle Entwürfe nebeneinander auf einer Karte. Das finale E hat Lucas dort von Hand gebaut (`1:32`). Claude Code hat es exportiert, nachgemessen und eine zentrierte und eine dünne Fassung abgeleitet.
4. **Claude Code** → Website (statisches HTML/CSS/JS), gemessen im eingebauten Browser statt nach Augenmaß, live über GitHub Pages.
5. **Codex mit Bildgenerierung** → Hero-Outpainting von Paulas Porträt (Prompts in `branding/assets/photos/HERO-OUTPAINT.md`).
6. **Codex** → temporärer Farbregler auf der Website (`?tune=1`). Lucas hat die Farben selbst eingestellt, die Werte exportiert, dann wurde der Regler wieder entfernt.
7. **Claude mit Websuche** → KI-Marktcheck für das Markenprofil (Branchenbuch muenchen.de, Fresha, Treatwell).
8. **Claude Code** → Markenprofil, Styleguide, Logo-Prompt mit Bewertung, dieses Logbuch.

Kurz: Skizze → Codex + Claude (Logo-Code) → Figma (Auswahl, Handarbeit) → Claude Code (Website, Messen) → Bildmodell (Outpainting) → Codex-Regler (Farben) → Claude (Marktcheck, Markenprofil, Styleguide).

## Wichtige Prompts

Wörtlich zitiert ist nur, was in Anführungszeichen steht. Der Rest ist aus dem Logbuch sinngemäß wiedergegeben.

1. **Konstruktion statt Bildgenerierung:** „Konstruiere außerhalb von Figma … nutze die Schrift Cormorant Unicase … in Vektor“. Damit war klar: Das Logo entsteht als messbarer Pfad, nicht als Pixelbild. Das hat jede spätere Korrektur auf Zehntel genau möglich gemacht.
2. **Die Mitte als Bedingung:** Lucas wollte das E exakt mittig in der Wortmarke, die anderen Buchstaben sollten sich danach richten. Aus dieser einen Anweisung ist das Gestaltungsprinzip „Die Mitte“ geworden, das heute Logo, Hover-Linien, Kränze und das Akkordeon verbindet.
3. **Hero-Outpainting:** „Outpaint the original portrait into a wide 2.2:1 photographic website hero … Left side is empty continuous warm taupe wall approximately #A39588. Preserve face, hands, rings, hair …“ Damit ließ sich das Hochformat-Porträt als Desktop-Hero verwenden. Die Wandfarbe im Prompt ist dieselbe wie die CSS-Variable `--hero-wall`.
4. **Werkzeug statt Ergebnis:** Lucas bat Codex nicht um fertige Farben, sondern um Regler für Farbton, Sättigung, Helligkeit und Deckkraft beider Farbwelten direkt auf der Seite. Die KI hat das Werkzeug gebaut, gestaltet hat Lucas. Die 14 exportierten Werte sind seitdem die Palette.
5. **KI-Marktcheck:** Claude sollte prüfen, ob „Präzision“ ein Alleinstellungsmerkmal ist und was Konkurrenten in München machen (Ammers Vorschlag vom 15.10.). Ergebnis: Als Wort ist Präzision kein Merkmal, jedes PMU-Studio verspricht sie. Glaubwürdig wird sie erst durch die sichtbare Umsetzung. Das hat das Gestaltungsprinzip begründet.

Der nachträglich formulierte Logo-Prompt mit Bewertungskriterien steht in `branding/logo-prompt.md`.

## Wendepunkte

- **Die KI hat die Skizze falsch gelesen.** Die erste Claude-Fassung setzte den Balken über die Grundlinie, ohne Kerbe, mit zu hohem Stiel. Erst Lucas' Korrektur mit Maßen aus dem Italiana-Entwurf brachte die richtige Form. Skizzen allein reichen als Prompt nicht, es braucht Maße.
- **Zwei Agenten, keine Entscheidung.** Codex und Claude lieferten parallel zwölf Varianten (Codex v1 bis v6, Claude drei Höhen und drei Laufweiten A/B/C). Entschieden hat das keine KI: Lucas hat das finale E in Figma von Hand gebaut. Die KI war stark im Messen und Vergleichen, nicht im Wählen.
- **Rechnerische gegen optische Mitte.** „AUTY“ ist deutlich breiter als „PM B“. Ein exakt mittiges E kostet deshalb einen großen Wortabstand (heute 0,79 × Versalhöhe). Die KI konnte das berechnen, die Abwägung blieb bei Lucas. Ihre Vorschläge (kürzere Füße, Stiel auf Höhe des B-Querstrichs) hat er abgelehnt.
- **Bauen ist billig, Weglassen ist die Arbeit.** Ein Logo-Intro mit Scroll-Animation, Easing und Ruckel-Fix (vier Commits) und ein pinker Maus-Schein wurden gebaut, live angesehen und wieder entfernt. Geblieben ist ein viel leiserer Schein in den Panels. Weil die KI schnell baut, ist das Ausprobieren am echten Ergebnis günstiger als langes Diskutieren.
- **Bildgenerierung übertreibt.** Die dritte Outpainting-Runde (mehr Kopfraum) war gestalterisch zu viel und wurde zurückgenommen. Fürs Handy hat Lucas am Ende selbst ein Bild geliefert, das unverändert übernommen wurde.
- **Wo die KI kontraproduktiv war:** Das Vorschaufenster lief mit etwa 6 Bildern pro Sekunde, Bewegung ließ sich dort nicht beurteilen, nur am echten Gerät. Figma-Aufrufe sind in der Größe begrenzt, Pfade mussten gerundet und Striche von Hand nachgebaut werden. In der Cloud-Sitzung waren Stockfoto-Seiten und eine Referenzseite gesperrt. Ein „funktionierender“ pinker Header war technisch korrekt, aber unsichtbar: Erst die Messung der Farbwerte zeigte das.
- **Reihenfolge verkehrt.** Logo und Website entstanden am 18.10., das Markenprofil erst am 19.10. Das Profil beschreibt deshalb teilweise im Nachhinein, was schon gestaltet war. Ammers Reihenfolge (erst Profil, dann Logo) wäre sauberer gewesen.

## Fazit

**Wieder so:**
- Logo als Code konstruieren statt als Bild generieren. Messbare Pfade machen Präzision überprüfbar, und Präzision ist der Kern der Marke.
- Die KI messen lassen, selbst entscheiden. Jede Aussage wie „sitzt mittig“ oder „ist sichtbar“ wurde per Messung belegt, nicht geschätzt.
- Temporäre Werkzeuge bauen lassen (Farbregler), wenn eine Entscheidung nach Augenmaß fallen muss.
- Ein Logbuch, das nach jedem Schritt von der KI geschrieben und von mir gelesen wird. So ist der ganze Weg nachvollziehbar, auch über drei Werkzeuge hinweg (Codex, Claude in der Cloud, Claude lokal).

**Nicht wieder so:**
- Zwei Agenten gleichzeitig in denselben Dateien. Das ging gut, war aber riskant. Parallel nur in getrennten Ordnern oder Varianten.
- Erst gestalten, dann das Markenprofil schreiben.
- Fakten der KI überlassen. Leistungen, Zahlen und Zitate kommen nur von Paula; die KI hat mehrfach nachgefragt statt zu erfinden, das muss Regel bleiben.

**Offen:** Foto-Mockups und zusammenhängende Bildserie sind seit 26.10.2026 im Styleguide mit KI-Kennzeichnung eingebunden. Kein Video erstellt; Test des dynamischen Header-Logos auf echten Geräten weiterhin offen. Ein möglicher Austausch weiterer Bilder auf der Kundenwebsite ist nicht Teil dieser Styleguide-Integration.

### Claude (Sonnet 5.5), 10.11.2026: Bewertungen ohne Außenrahmen, Ovale ohne Linien, Rahmenfarben-Regler, Rahmen-Animation entfernt, Schulungen-Text links
- Versucht und umgesetzt (nur Ammers website v2): Außenrahmen der Bewertungen entfernt (Einzelkarten bleiben); Ovale: Trennlinien weg, „Alle N Leistungen“ weg, stattdessen ↗ hinter jeder Leistung; umlaufende Rahmen-Animation (experiment-frames.css) entfernt, Linie jetzt einfarbig; Regler „Rahmenfarben“ (Braun/Pink, Rahmenlinie + Innenfläche je Farbwähler und Hex, Reset, verschiebbar, einklappbar); Schulungen: Eyebrow „Schulungen · PM Beauty Academy“ entfernt, Überschrift + Text links neben die Korean-Lash-Karte (leere Fläche) verschoben.
- Funktioniert: per Playwright bei 1440 px geprüft (Animation none, Außenrahmen 0 px, Regler färbt Rahmen und Karten). Nicht geprüft: Handy.

### Claude (Sonnet 5.5), 10.11.2026: Ovale mit Abstand zwischen Kontur und Füllung
- Die Partikel-Füllung sitzt 3 px (= Konturstärke) innerhalb der Kontur, elliptisch beschnitten. Bei 1440 px geprüft (3x-Screenshot: Ring, Lücke, Füllung).

### Claude (Sonnet 5.5), 10.11.2026: Galerie-Panels mit Kontur und Abstand beim Füllen
- Wie bei den Ovalen: beim Hover erscheint eine 3-px-Kontur, 3 px Abstand, dann die Korn-Füllung; das Foto blendet aus, der Abstand zeigt den Seitenhintergrund. Bei 1440 px geprüft.

### Claude (Sonnet 5.5), 10.11.2026: Äußerer Rahmen für alle Panels und Fotos
- Jedes Panel und Foto hat im Ruhezustand eine 3-px-Linie außen, 3 px Abstand, dann das Panel (CSS outline, Farbe = Regler "Rahmenlinie"). Die dünne 1-px-Kontur entfällt. Galerie-Hover wieder ohne Innenring. Geprüft bei 1440 und 375 px. Ausnahme: Kursbilder (clip-path-Form) ohne Ring.

### Claude (Opus 5.5), 10.11.2026: Rahmen neu aufgebaut (ein sauberer Rahmen, gleiche Abstände)
- Problem (Lucas: „total verbockt“): Mein erster Versuch legte eine Outline über die alten 1-px-Rahmen. Dadurch überlagerten sich mehrere Rahmen, Abstände stimmten nicht.
- Entfernt: alle alten Panel-/Foto-Rahmen in style.css, die umlaufende Rahmen-Animation und ihr Skript (js/experiment-frames.js, js/frame-draw.js gelöscht; experiment-frames.css auf reine Layoutregeln gekürzt).
- Neu, ein System in service-panels.css: 3 px Linie, 3 px Abstand, dann Panel/Foto. Abstand zwischen benachbarten Panels überall 18 px (6 px frei zwischen den Linien), auch in Galerie, Kursen, Kontakt, Bewertungen, Gutscheinen. Handy: Über-mich als ein Panel mit Rand, damit der Rahmen nicht am Bildschirmrand verschwindet. Kursfotos (Diagonal-Form) bekommen denselben Rahmen als SVG, die der Form folgt.
- Geprüft per Playwright bei 1440 und 375 px: keine Panel-Rahmen mehr außer der neuen Linie, kein Abstand unter 18 px, Zoom 3x zeigt eine einzelne Linie.

### Claude (Opus 5.5), 10.11.2026: Rahmen in Panelfarbe, Fotos mit ausgeschnittenem Spalt
- Lucas: Rahmen hatten nicht genau die Panelfarbe; Fotos sollen keinen Textpanel-Rahmen bekommen, sondern einen Schnitt.
- Textpanels: Linienfarbe = jeweilige Panelfläche (Karte, „Alle Bewertungen“, Öffnungszeiten je eigene Farbe), per Messung identisch. Regler hat nur noch „Panelfarbe (Fläche und Rahmen)“.
- Fotos (Galerie, Über mich, Kontakt, Kursfotos inkl. Diagonalform): SVG-Maske schneidet 3 px innen einen 3 px breiten Spalt, der Fotorand bildet den Rahmen. Galerie-Hover: Rand und Fläche werden beide solide. Erst blieb die Maske wirkungslos (CSS-Masken lesen Alpha, nicht Helligkeit), gelöst mit einer Helligkeitsmaske innerhalb der SVG.
- Geprüft per Playwright bei 1440 und 375 px.

### Claude (Opus 5.5), 10.11.2026: Schulungen driften zusammen (wie Gutscheine)
- Desktop: Die zwei Kursfotos starten auseinander (Abstand an der Diagonale 72 px = 4x 18 px, je 43 px senkrecht versetzt) und gleiten beim Erreichen des Abschnitts in 1,4 s zusammen; beim Verlassen wieder auseinander. Jedes Textpanel hängt an seinem Foto. Zeitbasiert über IntersectionObserver (Schwelle 35 %), nicht an Scroll gekoppelt. Handy und reduzierte Bewegung: statisch.
- Geprüft per Playwright bei 1440 px: Versatz der Fotos 461 px -> 375 px nach dem Einrasten.

### Claude (Opus 5.5), 10.11.2026: Kurs-Panels mit Hover-Füllung „Per DM buchen“
- Desktop: Button „Per DM anfragen“ entfernt; beim Hover füllt sich das Panel mit Korn wie die Behandlungs-Ovale (Textfarbe, Rahmenlinie wird mit solide) und zeigt nur „Per DM buchen ↗“ in Gambarino. Das ganze Panel ist der Link (Instagram). Handy behält den Button, weil es dort kein Hover gibt.
- Geprüft per Playwright bei 1440 px (pf-on, Text sichtbar, keine Fehler).

### Claude (Opus 5.5), 10.11.2026: Ovale in hellem Pink
- Kontur und Hover-Füllung der drei Behandlungs-Ovale jetzt in der Panelfarbe Pink (wie Karten, folgt dem Regler), Schrift bleibt dunkel. Bei 1440 px geprüft.

### Claude (Opus 5.5), 10.11.2026: Hintergrundfarben wieder im Regler, Oval-Titel hell
- Regler heißt jetzt „Farben“: je Variante Panelfarbe plus fünf Hintergrundfarben (Grundton, Ton 1–3, Akzent) mit Farbwähler und Hex, live, gespeichert im Browser, Reset je Variante. Oval-Titel im Ruhezustand in hellem Pink (Panelfarbe), beim Hover dunkle Schrift auf heller Füllung. Geprüft per Playwright (Grundton ändert den Seitenhintergrund sofort, keine Fehler).

### Claude (Opus 5.5), 10.11.2026: Helligkeitsregler je Variante
- Regler „Farben“: Schieber Helligkeit −100 bis +100 % je Braun/Pink, mischt alle Farben der Variante (Panelfläche samt Rahmen, fünf Hintergrundfarben) Richtung Schwarz bzw. Weiß. Gespeichert, im Wertekasten, Reset je Variante. Geprüft per Playwright (−40, +30, −100, Reset).

### Claude (Opus 5.5), 10.11.2026: Zwei getrennte Helligkeitsregler, Panels bleiben
- Lucas: Regler waren an den Braun/Pink-Tab gekoppelt und dunkelten auch die Panels ab. Jetzt zwei feste Schieber „Helligkeit Hintergrund Braun“ und „… Pink“ (−100 bis +100 %), sie verschieben nur die Hintergrundfarben; Panels behalten ihre Farbe. Eigener Reset für die Helligkeit. Geprüft per Playwright (Braun −40, Pink +25, Panel unverändert, Reset).

### Claude (Opus 5.5), 10.11.2026: Farbwerte übernommen, Regler entfernt
- Lucas: „just use these settings“, dann „remove the dials“. Hintergrundpaletten fest um die Reglerwerte abgedunkelt (Braun −8 %: Grundton #a17062; Pink −6 %: Grundton #e2d3d4), Panelfarben unverändert (Standard). Regler-Skript und -Styles entfernt. Geprüft ohne localStorage: Hintergrund #a17062, kein Regler, Foto-Schnitte und Kurs-Hover laufen, keine Fehler.

### Claude (Opus 5.5), 10.11.2026: Ovale solide, Hover dreht sie um
- Die drei Behandlungs-Ovale sind jetzt immer gefüllt (3 px Linie, 3 px Abstand, helle Fläche, dunkler Titel). Beim Hover drehen sie sich in 0,8 s um 180° um die senkrechte Achse; die Rückseite zeigt die sechs Leistungen. Tastatur-Fokus und Tippen am Handy drehen ebenfalls (erster Tipp dreht, zweiter öffnet den Link). Korn-Füllung bei den Ovalen entfernt. Geprüft per Playwright bei 1440 px (Vorderseite, Drehung, Rückseite) und 375 px mit Touch.

### Claude (Opus 5.5), 10.11.2026: Nur die innere Fläche der Ovale dreht sich
- Die 3-px-Außenlinie bleibt beim Hover stehen, nur die innere Fläche (3 px Abstand) dreht sich um 180°. Geprüft per Playwright bei 1440 px mitten in der Drehung.

### Claude (Opus 5.5), 10.11.2026: Galerie und Kurs-Panels drehen sich wie die Ovale
- Gleicher Stil wie die Behandlungs-Ovale: feste 3-px-Linie in hellem Braun bzw. Pink, 3 px Abstand, die innere Fläche dreht sich beim Hover (0,8 s, 180°). Galerie: vorne das Foto, hinten helle Fläche mit dem Wort in Gambarino. Kurs-Panels (Desktop): vorne der Kurstext, hinten „Per DM buchen ↗“ als Link. Korn-Füllung dort entfernt. Tastatur und erster Tipp am Handy drehen ebenfalls. Geprüft per Playwright bei 1440 px (Galerie, Kurs) und 375 px Touch (Galerie).

### Claude (Opus 5.5), 10.11.2026: Kein Zurückdrehen beim Verlassen
- Ovale, Galerie und Kurs-Panels: Beim Verlassen springt die innere Fläche ohne Drehung zurück, die Rückseite liegt kurz darüber und blendet in 0,3 s aus (weiche Überblendung). Hover läuft jetzt für alle drei über eine gemeinsame Funktion (window.pmFlip). Geprüft per Playwright: 60 ms nach dem Verlassen keine Drehung mehr, Rückseite halb ausgeblendet, danach Vorderseite.

### Claude (Opus 5.5), 10.11.2026: Kein Zoom der Galeriefotos
- Beim Hover zoomte das Foto auf der Vorderseite noch hinein (alte Regel aus style.css griff auch auf die Kopie). Für die Galerie abgeschaltet. Geprüft: transform none beim Hover.

### Claude (Opus 5.5), 10.11.2026: Hintergrund-Regler komplett zurück
- Der frühere Hintergrund-Regler ist wieder da (unten rechts, verschiebbar, einklappbar): Umschalter Braun/Pink, je fünf Farben, dazu Farbe (Farbstärke, Akzent, Kantenweichheit, Glanz), Fluss (Tempo, Formgröße, Faltung, Scroll-Mitlauf), Maus und Scroll (Verzerrung, Spur, Nachleuchten, Wachstum, Scroll-Wellen) und Oberfläche (Körnung, Auflösung). Ausgangswerte = aktuelle Standards (inkl. der abgedunkelten Farben). Werte im Browser gespeichert, Kopieren und Zurücksetzen. Seitenrand- und Partikelregler weggelassen (Partikel werden nicht mehr genutzt). Geprüft per Playwright: Grundton ändert den Hintergrund live, Reset stellt #a17062 wieder her.

### Claude (Opus 5.5), 10.11.2026: Panels hell mit Kurztitel, Hover füllt solide; Glanz nur beim Hover
- Keine Drehung mehr. Alle Text-Panels (Ovale, Kurse, Gutscheine, Bewertungen, Kontakt, Adresse, Öffnungszeiten, Über mich am Desktop) zeigen im Ruhezustand nur die fast weiße 3-px-Linie und einen kurzen Titel (z. B. Geschenk-Icon + Preis, „Korean Lashlift“, „Russian Manicure“, „Öffnungszeiten“). Hover, Fokus oder Tippen füllt sie fast weiß (Panelfarbe 35 %, Rest Weiß) und blendet alle Infos ein. Beide Ebenen liegen in einer Rasterzelle, die Größe springt nicht. Galerie: Foto bleibt, beim Hover blendet die helle Fläche mit dem Wort ein.
- Hintergrund-Regler: Glanz jetzt zweimal, „normal“ (Standard 0) und „Hover mit Maus“ (Standard 0,97, dein letzter Wert); der Glanz gleitet in ~0,35 s um, solange ein Panel geöffnet ist. Gespeicherter alter Glanzwert wird zum Hover-Wert.
- Geprüft per Playwright bei 1440 px (Ruhe/Hover je Abschnitt, Glanz nur im Hover) und 375 px Touch (Gutschein).

### Claude (Opus 5.5), 10.11.2026: Texte außerhalb der Rahmen hell
- Überschriften, Einleitungen, Eyebrows, Bewertungszahl, Gutschein-Hinweis und Footer stehen jetzt im gleichen fast Weiß wie die Rahmen. Hero, Header, Buttons und Inhalte in Panels behalten ihre Farben. Geprüft per Playwright bei 1440 px (Schulungen, Bewertungen, Gutscheine, Kontakt/Footer, Behandlungen).

### Claude (Opus 5.5), 10.11.2026: Kein Spalt mehr zwischen Rahmen und Fläche
- Überall entfernt: Text-Panels (Linie direkt an der Kante), Ovale, Galerie (Linie direkt am Foto) und die Fotos mit ausgeschnittenem Spalt (Über mich, Kontakt, Kursbilder sind jetzt normale Fotos; Masken-Skript entfernt). Ruhe = nur die Linie, Hover = eine solide Fläche. Abstand zwischen Panels auf 12 px (3 + 6 frei + 3). Geprüft per Playwright bei 1440 px.

### Claude (Opus 5.5), 10.11.2026: Bewertungen immer sichtbar
- Einzelne Bewertungen ohne Hover: Rahmen und Text in fast Weiß, Inhalt immer sichtbar. Nur „Alle Bewertungen“ bleibt ein Hover-Panel. Geprüft per Playwright bei 1440 px.

### Claude (Opus 5.5), 10.11.2026: Galeriefotos ohne Rahmen
- Helle Linie um die Galeriefotos entfernt; Fotos randlos, beim Hover wird das ganze Feld fast weiß mit dem Wort.

### Claude (Opus 5.5), 10.11.2026: Glanz getrennt nach Maus statt nach Panel
- Lucas: der normale Glanz-Regler wirkte auf beide Zustände. Neu im Shader: Glanz (normal) gilt überall, Glanz (wo die Maus ist) dort, wo die Mausspur liegt (weicher Übergang über die Spurstärke). Die Panel-Hover-Kopplung ist entfernt. Geprüft per Playwright: normal 0, Maus 3 -> Glanz nur entlang der Mausspur.

### Claude (Opus 5.5), 10.11.2026: Neue Hintergrundwerte als Standard
- Lucas' Reglerwerte für Braun (Grund #744334, Farbstärke 0,33, Glanz 0,08/0,6, Formgröße 3,55, Faltung 1,02 …) und Pink (Grund #c19093, Glanz 0,08/0,75 …) fest eingetragen. Regler bleibt. Geprüft ohne localStorage: Hintergrund #744334.

### Claude (Opus 5.5), 10.11.2026: Galerie-Hover transparent
- Beim Hover blendet das Foto aus; übrig bleiben nur 3-px-Rahmen und Wort in fast Weiß, der Hintergrund scheint durch. Geprüft per Playwright bei 1440 px.

### Claude (Sonnet 5.5), 10.11.2026: Pink-Werte fest, Regler entfernt
- Lucas' Pink-Werte (Grund #825558, Töne #915f69/#8b656e/#754851, Akzent #d8c4ba; Bewegung unverändert) als Standard eingetragen. Hintergrund-Regler samt Skript, Styles und gespeichertem Zustand entfernt; `?bg=pink` zeigt weiter die Pink-Variante. Syntax geprüft, Seite nicht im Browser neu durchgeklickt.

### Claude (Sonnet 5.5), 10.11.2026: Schulungs-Panels reduziert
- Aufgedeckte Kurs-Panels zeigen nur noch Titel, Beschreibung und „Per DM anfragen“; Badges, zweiter Absatz und Perks entfernt. Inhalt mittig im Rahmen, größere Schrift.

### Claude (Sonnet 5.5), 10.11.2026: Aufklapp-Übergang der Panels
- Statt Überblenden bleibt der Titel (Icon + Preis, Wort) stehen und rutscht nach oben, während der Rest darunter aufklappt (Grid-Zeilen 0fr→1fr, 0,5 s) und der Hintergrund einfärbt. Gilt für Gutscheine, Schulungen, „Alle Bewertungen“, Kontakt, Adresse, Öffnungszeiten, Über mich. Eine unsichtbare Kopie im Panel hält die Größe stabil (Höhen vor/nach Hover identisch, 1440 px geprüft); doppelte Überschriften bleiben nur für Screenreader.

### Claude (Sonnet 5.5), 10.11.2026: Termin-Button, Header zieht sich ein, Panel-Feinschliff
- Runder „Termin buchen“-Button unten rechts, immer sichtbar; hellbraun auf braunen, hellpink auf pinken Abschnitten (Übergang 1 s, Beobachtungslinie am unteren Rand). Header fährt beim Runterscrollen nach oben raus und beim Hochscrollen wieder ein (bleibt bei offenem Menü/Fokus). Geprüft bei 1190 und 375 px per Playwright; im ersten Anlauf fehlte dem Button die Farbfolge, weil das Skript vor dem Element lief (Element nach oben verschoben).
- Aufklapp-Panels: Fakten (Adresse, Über mich) jetzt zentriert, doppeltes „Adresse“-Label entfernt, „Behandlungen“ im Menü bricht nicht mehr um, Hover-Helligkeitsfilter auf „Alle Bewertungen“ entfernt. Für „Alle Bewertungen“ konnte ich den gemeldeten Fehler nicht nachstellen (Hover öffnet/schließt bei 1440, 1024, 820, Tippen bei 375).

### Claude (Sonnet 5.5), 10.11.2026: Gutschein-Hinweis und Button-Pfeil entfernt
- Hinweistext unter den Gutscheinen („Nach dem Kauf erhältst du …“) und der Pfeil im runden Termin-Button entfernt.

### Codex, 10.11.2026: Titel bewegt sich, Panel-Inhalt blendet an fester Position ein
- Versucht und umgesetzt (nur Ammers website v2): Lucas möchte beim Hover keine aufwärts scrollenden Details. Die Detailbereiche behalten deshalb dauerhaft ihre aufgeklappte Anordnung und wechseln nur ihre Deckkraft. Nur der bereits sichtbare Kurztitel bewegt sich aus der Mitte an seine Position über dem Inhalt; seine Strecke folgt der tatsächlichen Inhaltshöhe, auch nach Größen- oder Schriftänderungen. Gilt ebenso für Fokus und erstes Antippen. Cache-Versionen erhöht.
- Funktioniert: Mit Chrome/Playwright bei 375 px (9 Panels, Touch-Emulation), 1440 und 1024 px (je 10 Panels, Maus) während der Animation gemessen: Detailposition und Panelhöhe bleiben innerhalb von 1 px stabil, der Titel bewegt sich aufwärts, die Details durchlaufen Zwischenwerte der Deckkraft; Öffnen und Schließen funktionieren. Tastaturfokus auf „Alle Bewertungen“ und ausgeschaltete Übergänge bei reduzierter Bewegung geprüft; Desktop-Screenshot angesehen. JS-Syntax und Git-Diff geprüft.
- Grenze der Prüfung: Kein echtes iPhone getestet. Bei 1024 px besteht ein horizontaler Überlauf von 19 px am Header-Buchungsbutton. Gegenprobe mit CSS/JS aus dem vorherigen Commit zeigt exakt denselben Überlauf; gehört nicht zu dieser Änderung. Keine Änderung an Markenwerten, Briefing oder Seitenaufbau.

### Codex, 10.11.2026: Deployment läuft nach dem Push ohne Wartezeit weiter
- Lucas arbeitet und verifiziert lokal. Die frühere Pflicht, nach jedem Push auf das Pages-Deployment zu warten, entfällt ausdrücklich. Künftig lokal angemessen prüfen, committen und pushen, dann abschließen; nur auf ausdrücklichen Wunsch auf Actions/Pages warten. Projektregeln und Übergabe entsprechend aktualisiert, ebenso die lokalen globalen Codex-Präferenzen.
- Die lokale Statusbeobachtung wurde beendet; das GitHub-Deployment selbst wurde dadurch nicht abgebrochen. „Gepusht / Deployment angestoßen“ bleibt vom bestätigten Status „live“ unterschieden. Keine Website-Dateien geändert.

### Codex, 10.11.2026: Lokaler Regler für die Transparenz der Navigationsleiste
- Lucas möchte die Glastransparenz selbst einstellen. In v2 ein lokales, verschiebbares und einklappbares Panel ergänzt (auch im privaten LAN): Transparenz 0–100 %, Zahlenfeld, Ausgangswert-Markierung, Presets und Reset sowie kopierbare Werte. Einstellungen und Position werden im Browser gespeichert; Tippen außerhalb klappt das Panel ein. Schrift, Buttons und Unschärfe bleiben unabhängig. Öffentliche Seiten zeigen den Regler nicht. Referenz für das Werkzeug: Soft-UI-Bedienpanel aus design-examples; die PM-Beauty-Seite behält ihre Gestaltung.
- Lokal mit Chrome/Playwright bei 375 und 1440 px geprüft: Start unten rechts über dem Buchungsbutton, Zahlenwert und Slider synchron, 0/100 %, Presets und Reset, Verschieben per Touch bzw. Maus, Einklappen durch Außenklick, Wiederöffnen, Speicherung nach Neuladen, Erreichbarkeit nach Verkleinern auf 320×340 px. Öffentliche Host-Adresse simuliert: kein Regler. Keine JS-Laufzeitfehler. Screenshot angesehen. Keine Änderung an Briefing oder Seitenaufbau.

### Codex, 10.11.2026: Lorbeerkränze wachsen in einer Sekunde aus Stielen und Blättern
- Lucas beschreibt ein Wachstum wie bei einem Baum: unten mittig starten, nach links/rechts oben wachsen, die Linie kurz vor den Blättern. Die bestehenden Blattkonturen deshalb aus dem SVG-Symbol in einzeln animierbare Pfade übernommen. Beide Stiele beginnen jetzt unten mittig und zeichnen sich in 820 ms; jedes Blatt skaliert an seinem Ansatz, 25 ms nachdem die Linie dort ankommt, für 155 ms. Auch die letzten Blätter sind bei 1000 ms fertig. Alle drei Kränze starten zusammen beim Erreichen des Abschnitts. Kränze und Texte stehen voll deckend im gleichen hellen Textton. Reduzierte Bewegung zeigt den fertigen Kranz direkt.
- Lokal mit Chrome/Playwright bei 375 und 1440 px geprüft: drei Kränze mit je 42 Blättern und zwei Stielen, maximale Animationsdauer inklusive Verzögerung exakt 1000 ms. Zwischenstände bei 0/150/400/650/1000 ms kontrolliert: Stiel wächst vor den Blättern, untere Blätter stehen bereits, während obere noch fehlen; am Ende alle vollständig sichtbar. Farbe stimmt mit der Schrift überein, Deckkraft 1. Bei reduzierter Bewegung fertige Kränze ohne Animation. Zwischen- und Endbilder angesehen, keine JS-Laufzeitfehler. Gambarino, Markenpaletten und Seitenaufbau bleiben erhalten; die neue Bewegungsfolge und Farbe entsprechen Lucas' Vorgabe. Physisches iPhone nicht getestet.

### Codex, 10.11.2026: Titel schneller hoch, Inhalt etwas später einblenden
- Lucas meldet noch Überlagerung von Titelbewegung und Reveal. Dauer der Titelbewegung um 30 % von 500 auf 350 ms verkürzt; Wartezeit vor dem Einblenden um 25 % von 120 auf 150 ms erhöht. Das Einblenden selbst dauert weiterhin 350 ms, die Details bleiben an fester Position. CSS-Cache-Version erhöht; keine Änderung an Designwerten oder Seitenaufbau.
- Lokal in Chrome bei 375 und 1440 px alle 9 bzw. 10 Textpanels abgeglichen: angewendete Titelbewegung 350 ms, Reveal-Verzögerung 150 ms und Einblenddauer 350 ms. Git-Diff geprüft. Die Änderung reduziert die zeitliche Überlappung; die gewünschte Feinabstimmung bleibt lokal sichtbar.

### Codex, 10.11.2026: Kränze erst bei vollständiger Sichtbarkeit starten
- Sichtbarkeitsschwelle für die Kranzreihe von 35 auf 100 % erhöht und im Observer ausdrücklich geprüft, damit auch dessen erste Meldung bei nur teilweiser Sichtbarkeit keine Animation startet. Die drei Kränze wachsen weiterhin einmalig und gleichzeitig in einer Sekunde. JS-Cache-Version erhöht.
- Lokal in Chrome bei 375 und 1440 px geprüft: Bei halb sichtbarer Kranzreihe startet die Animation nicht, nach vollständigem Hereinscrollen startet sie. JS-Syntax und Git-Diff geprüft. Keine Änderung an Designwerten oder Seitenaufbau.

### Codex, 10.11.2026: Glastransparenz 95 %, weicher Schriftwechsel und Hero unter der Navigation
- Lucas' Screenshotwert von 95 % Transparenz als Standard fest übernommen, unabhängig von lokal gespeicherten Versuchen. Lokalen Regler samt Ausgangspunkt, Frosted-Preset und Reset angepasst; die öffentlichen Dateistandards benötigen keinen Browserspeicher. Im Hero sind Logo und Navigationslinks um 10 % dunkler; außerhalb wechseln sie über die bestehende Farbtransition von einer Sekunde zum hellen Textton. Gefüllte Buttons und deren Schrift behalten ihre Farblogik.
- Fehler reproduziert: Das Hero-Foto begann 72 px unter der Navigation, die Leiste zeigte oben deshalb die einfarbige Hero-Grundfläche. Gegenproben mit Ebenenisolation und deaktivierter Unschärfe änderten den Bildversatz nicht. Desktop-Inset und mobilen Abstand entfernt, sodass das Foto direkt unter der Leiste beginnt. Regressionstest vor der Korrektur fehlgeschlagen (Bildoberkante 72 statt 0 px).
- Lokal mit Chrome bei 375 und 1440 px geprüft: Foto startet auf derselben Höhe wie die Navigation (0 px); Regressionstest jetzt erfolgreich. Trotz gespeicherter alter 32-%-Versuche gelten 95 %, ebenso nach Reset. Dunkler Hero-Ton, sichtbarer Zwischenfarbwert während des Wechsels, heller Endwert und Rückkehr zum dunklen Ton geprüft; alle Desktop-Navigationslinks stimmen farblich überein. Öffentliche Host-Adresse ohne lokalen Regler simuliert: Glasfläche mit 5 % Deckkraft auch ohne Browserspeicher. Reduzierte Bewegung schaltet den Farbverlauf aus. Desktop-/Handy-Screenshots angesehen, keine JS-Laufzeitfehler in beiden Größen; Git-Diff und JS-Syntax geprüft. Neue Farb-/Transparenzwerte sind Lucas' ausdrückliche Vorgabe; Seitenaufbau und Typografie bleiben erhalten. Kein physisches iPhone getestet.

### Codex, 10.11.2026: Buttons rechts in der Navigation folgen der Schriftfarbe
- Die Buttonflächen oben rechts übernehmen den Farbton der Navigationsschrift: dunkelbraun im Hero, fast weiß außerhalb. 4 % der bisherigen Button-Akzentfarbe bleiben für einen dezenten warmen Stich erhalten (8 % beim Hover). Beschriftung und Symbole stehen jeweils in der Kontrastfarbe. Der bestehende Übergang von einer Sekunde gilt auch für diese Farben. Gilt für Instagram/Buchung am Desktop sowie Kalender/Menü am Handy.
- Lokal in Chrome bei 375 und 1440 px geprüft: beide sichtbaren Header-Buttons im Hero dunkelbraun (RGB 107/77/67) mit heller Schrift, außerhalb warmes Fast-Weiß (RGB 245/238/236) mit dunkler Schrift; Farb- und Flächenübergänge jeweils 1 s. Screenshot angesehen und Git-Diff geprüft. Nur Header-Buttons angepasst; Typografie und Seitenaufbau bleiben erhalten. Die Farbregel folgt Lucas' Vorgabe.

### Codex, 10.11.2026: Transparenz-Regler der Navigation entfernt
- Auf Lucas' Wunsch das komplette lokale Regler-Modul und alle zugehörigen Styles entfernt, einschließlich Bedienung, Presets und Speicherlogik. Die freigegebenen 95 % Transparenz sind fest im CSS übernommen, inklusive der bisherigen etwas dichteren mobilen Oberkante. Alte gespeicherte Reglerwerte werden nicht mehr gelesen. Cache-Versionen erhöht.
- Lokal in Chrome bei 375 und 1440 px geprüft: Regler und Eingabefelder fehlen vollständig, die Glasfläche hat weiterhin 5 % Deckkraft (95 % Transparenz). Selbst alte gespeicherte Werte mit 0 % Transparenz beeinflussen sie nicht. Keine JS-Laufzeitfehler; JS-Syntax und Git-Diff geprüft. Farben, Übergänge und Seitenaufbau bleiben erhalten.

### Codex, 10.11.2026: Kontakt-Einleitung dauerhaft ohne Rahmen und linksbündig
- Den oberen linken Kontakttext („Kontakt“, „Besuch mich im Studio.“ und Beschreibung) aus dem Panel-System genommen. Er bleibt an seiner Stelle im Kontaktraster, ist dauerhaft sichtbar, linksbündig und ohne Fläche oder Rahmen. Als freier Text verwendet er automatisch den bestehenden hellen Textton. Adresse und Öffnungszeiten behalten ihre Aufklapp-Panels. Cache-Versionen erhöht.
- Lokal in Chrome bei 375 und 1440 px geprüft: Text dauerhaft sichtbar, linksbündig, keine Panel-Klasse oder Duplikate, kein Rahmen, keine Fläche und kein Innenabstand; Hover ändert den Textblock nicht. Adresse und Öffnungszeiten weiterhin als Panels vorhanden, kein horizontaler Überlauf und keine JS-Laufzeitfehler. Desktop-Screenshot angesehen, JS-Syntax und Git-Diff geprüft. Gambarino, Abstände des Kontaktrasters und Seitenaufbau bleiben erhalten.

### Codex, 10.11.2026: Kundenbewertungen dauerhaft mit solider Fläche
- Die vier geschriebenen Kundenbewertungen erhalten eine vollständig deckende Fläche im bestehenden hellen Panelton und dunkle Schrift. Sie bleiben ohne Hover lesbar. „Alle Bewertungen“ behält seinen bisherigen Aufklapp-Zustand. CSS-Cache-Version erhöht.
- Lokal in Chrome bei 375 und 1440 px geprüft: alle vier Bewertungen mit vollständig deckendem hellem Hintergrund (Alpha 255) und dunklem Text, keine Änderung beim Hover. „Alle Bewertungen“ weiterhin als Aufklapp-Panel vorhanden. Desktop-Screenshot angesehen und Git-Diff geprüft. Vorhandene Panel- und Textfarben übernommen; Aufbau und Typografie bleiben erhalten.

### Codex · Imagegen, 10.11.2026: Mehr Luft über Paulas Kopf im Desktop-Hero
- Lucas meldet, dass die Navigationsleiste den Kopf im Desktop-Hero leicht anschneidet. Das vorhandene Porträt mit dem integrierten Imagegen-Werkzeug nach oben ergänzen lassen, als neue WebP-Datei `Ammers website v2/images/paula-hero-direktblitz-headroom-v2.webp` gespeichert und nur als Desktop-Quelle ab 900 px eingebunden. Originalbild und mobiler Ausschnitt bleiben erhalten. Das Werkzeug lieferte erneut 1536×1024 px mit etwas mehr Wand über dem Kopf, keine größere Canvas-Datei. Die WebP-Umwandlung erfolgte mit Pillow, ohne weitere Bildbearbeitung.
- Verwendeter Imagegen-Prompt: “Edit target: the provided original portrait photo, not a website screenshot. Use case: identity-preserve, extremely minimal upward outpainting for a website hero. Extend the canvas UPWARD ONLY by about 8% of the original photo height (approximately 80 extra pixels above a 1536 x 1024 photo, resulting aspect about 1536 x 1104). Continue the existing plain warm taupe wall and its photographic shading into this small new strip. Keep ALL original image content unchanged and in its original proportions: Paula's face, crown of head, every hair, expression, eyes, makeup, shoulders, black blazer, tattoo, body, original lighting, original wall. Do not zoom, retouch, redraw her, extend sideways or crop away the bottom. Position the entire original photo below the new strip. The sole visible change should be a small amount of additional plain wall above her head, to leave room for an overlapping 72px navigation bar. Preserve photo quality and warm color exactly. No text, frames, objects or watermark. Return only the extended photograph.”
- Lokal in Chrome geprüft: neue Desktop-Datei lädt bei 1024, 1440 und 1969 px, beginnt weiterhin direkt unter der Glasleiste und lässt den Kopf unterhalb der Navigation vollständig sichtbar. Screenshots in diesen drei Breiten angesehen. Bei 375 px wird weiterhin die unveränderte mobile Quelle geladen. Neue WebP ca. 74 KB; Git-Diff geprüft. Bildgenerierung kann das Porträt leicht neu interpretieren; eine pixelidentische Übernahme wird nicht behauptet. Schrift, Navigation und Seitenaufbau bleiben erhalten.

### Codex, 10.11.2026: Hintergrund wechselt an jedem Abschnitt zwischen Braun und Pink
- Die Hintergrundfarben folgen jetzt durchgehend der Reihenfolge: Hero Braun, Kränze Pink, Galerie Braun, Über mich Pink, Behandlungen Braun, Schulungen Pink, Gutscheine Braun, Bewertungen Pink, Kontakt Braun, Footer Pink. Die Abschnitte teilen diese Zuordnung mit Header und rundem Buchungsbutton. Bestehende feste Paletten und Panel-Farben bleiben erhalten, keine neue Variante oder Abfrageoption.
- Statt mehrere Abschnitte über eine große Fläche zu mitteln, bestimmt der Abschnitt in der Bildschirmmitte die Zielfarbe; dadurch erhalten auch kurze Abschnitte wie die Kränze einen vollständigen Farbwechsel. Die vorhandene weiche Annäherung (0,9 s Zeitkonstante) bleibt. Am Seitenende wird der Footer berücksichtigt. Auch bei reduzierter Bewegung oder ohne WebGL wechseln die statischen Farben passend zum Abschnitt.
- Lokal mit Chrome bei 375 und 1440 px alle zehn Bereiche einschließlich Footer geprüft: lückenlos abwechselnde Zuordnung und passende Hintergrundfarbe beim Scrollen (statische Darstellung bei reduzierter Bewegung). Header übernimmt die neuen pinken Schulungen und die jetzt braunen Behandlungen korrekt. Mit normaler Bewegung einen echten Zwischenfarbwert sowie Pink bei den kurzen Kränzen und anschließend Braun in der Galerie geprüft; Screenshots angesehen. Ohne WebGL wechseln die statischen Farben ebenfalls. Keine JS-Laufzeitfehler in den beiden Breiten; JS-Syntax und Git-Diff geprüft. Typografie und Seitenaufbau bleiben erhalten; die neue Farbfolge folgt Lucas' ausdrücklicher Vorgabe.

### Codex, 10.11.2026: Kränze beim Hover erneut wachsen lassen
- Jeder der drei Kränze unter dem Hero spielt beim Betreten mit dem Mauszeiger seine bestehende Ein-Sekunden-Animation erneut ab. Nur der berührte Kranz startet neu; die anderen bleiben stehen. Der erste Start wartet weiterhin auf vollständige Sichtbarkeit. Touch-Ereignisse und reduzierte Bewegung lösen keine Wiederholung aus. JS-Cache-Version erhöht.
- Lokal in Chrome bei 375 und 1440 px alle drei Kränze mit Maus geprüft: Hover startet nur den jeweiligen Kranz neu, die anderen bleiben fertig stehen; die Animation läuft auch nach Verlassen zu Ende, erneutes Betreten startet sie wieder. Reduzierte Bewegung löst keine Animation aus. JS-Syntax und Git-Diff geprüft. Bestehende Animationsfolge, Farbwerte, Schrift und Seitenaufbau bleiben erhalten.

### Codex, 10.11.2026: Geschenk-Icon links neben dem Preis
- Gutschein-Kurztitel als waagrechte Zeile angeordnet: Geschenk-Icon links, Preis rechts. Icon von 34 auf 44 px vergrößert, mit 12 px Abstand. Gilt im Ruhe- und geöffneten Zustand; andere Panel-Titel behalten ihre Anordnung. CSS-Cache-Version erhöht.
- Lokal in Chrome bei 375 und 1440 px alle drei Gutscheine geprüft: Icon 44×44 px, links neben dem Preis und vertikal mittig ausgerichtet. Git-Diff geprüft. Schrift, Farben und Gutschein-Inhalte bleiben erhalten.

### Codex, 10.11.2026: Flüssiges Erscheinen der großen Titel nach der Video-Referenz
- Lucas' lokale Aufnahme ausgewertet: 7,21 s, 262 decodierte Frames. Alle Frames extrahiert und in nummerierten Kontaktbögen geprüft; die Übergangsfolgen 1–40 und 181–262 zusätzlich größer betrachtet. Die Referenz beginnt mit kleinen Tinteninseln, die in die volle Schrifthöhe hineinwachsen. Zeilen folgen leicht versetzt. Referenzvideo, Einzelbilder und fremde Originalskripte bleiben außerhalb des öffentlichen Repos.
- Referenz: [bleibtgleich.dev](https://bleibtgleich.dev/). Dessen Zeilenanimation über Gaussian Blur und Alpha-Schwelle untersucht. Fertige React-/GSAP-/Lenis-Varianten sowie [SVG-Filter](https://developer.mozilla.org/en-US/docs/Web/SVG/Guides/Filters) recherchiert. Keine fremden Skripte oder neue Bibliotheken übernommen.
- Nicht funktioniert: Der erste lokale SVG-Versuch verbreiterte die Striche zusätzlich und erzeugte fast textgroße Farbmassen. Lucas lehnte ihn ausdrücklich als zu dick und ruckelig ab. Ansatz verworfen. Die anfängliche Flüssigkeit muss wesentlich kleiner sein und wachsen, statt nur aus einem großen Klecks scharf zu werden.
- Umsetzung: eine gemeinsame GPU-Textebene mit je einmal gerasterten Textzeilen und vorbereiteten Texturauflösungen ([WebGL-Texturen](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/Tutorial/Using_textures_in_WebGL)). Kleine Alpha-Inseln wachsen von 12 % Zeilenhöhe und 82 % Breite in die Originalschrift hinein, 780 ms je Zeile plus 90 ms Zeilenversatz. Keine Strichverdickung und keine laufenden SVG-Filter. Die GPU-Zeichenroutine wird vor der sichtbaren Animation vorbereitet. Am Ende werden Texturen freigegeben und die unveränderten HTML-Inhalte wieder angezeigt; die Ebene steht ohne laufende Animationsschleife still.
- Gilt einmalig beim Hereinscrollen für sichtbare Panel-Kurztitel, Oval-Titel und große h1/h2 außerhalb versteckter Hover-Details. Zeilen werden anhand des tatsächlich geladenen Fonts vermessen. Originaltext hält die Größe und bleibt für Screenreader erhalten. Hover/Fokus eines Panels beendet dessen Eingangseffekt zugunsten der sofort bedienbaren Originalschrift. Reduzierte Bewegung oder fehlendes WebGL zeigen den Text direkt. Die bisherigen Titelbewegungen und Detail-Reveals bleiben bestehen.
- Lokal geprüft: bei 375 und 1440 px jeweils alle 18 Titel, Original-Markup nach Abschluss identisch, Breite/Höhe innerhalb 1 px stabil, keine übrigen Filter oder Kopien, GPU-Ebene im Ruhezustand verborgen. Gutschein-Hover und Geschenk-Icon links/44 px weiterhin korrekt. Reduzierte Bewegung und WebGL-Ausfall zeigen normalen lesbaren Text. Keine JS-Laufzeitfehler in beiden Größen. Zwischenbilder bei 120, 260, 620 und 900 ms angesehen: schmale Tintenformen wachsen bis zur fertigen Originalschrift. Im Größenvergleich der ersten GPU-Fassung war die erste Kontaktzeile nach 120 ms 12 px statt zuvor 39 px hoch, fertige Schrift 33 px. Anschließend Anfangsformen feiner abgestimmt und den Übergang zur dünnen, scharfen Originalschrift vorgezogen; sämtliche Funktionstests mit diesen finalen Werten erneut bestanden. Keine verallgemeinerten Leistungswerte daraus ableiten: Headless-Chrome mit SwiftShader bildet Lucas' sichtbares Chrome-Ruckeln nicht vollständig nach. Der Test misst requestAnimationFrame-Abstände, keine garantierte reale Geräte-Bildrate.
- Pixeldichte 2 anhand eines Zwischenbildes geprüft; bei Größenwechsel während der Animation wird die Originalschrift ohne Laufzeitfehler wiederhergestellt. JS-Syntax und Git-Diff geprüft. CSS-/JS-Cache-Versionen erhöht. Typografie, Farben und Seitenaufbau bleiben erhalten.

### Codex, 10.11.2026: Feine Linie zwischen Rahmen und Füllung schließen
- Lucas zeigt eine dünne dunkle Linie an den runden Innenkanten gefüllter Panels. Lokal bei Pixeldichte 2 reproduziert: Outline und Hintergrund werden an ihrer gemeinsamen Kante getrennt geglättet, sodass ein Rest des Seitenhintergrundes durchscheint. Die 3-px-Outline überlappt die Füllung jetzt um 1 px; auch der mobile Über-mich-Rahmen. Die Füllung der Behandlungsovale reicht ebenfalls 1 px unter deren Rahmen. CSS-Cache-Version erhöht.
- Vergrößerte Vorher-/Nachher-Aufnahmen der Bewertungsecke zeigen die Linie vor der Korrektur und eine durchgehende Fläche danach. Lokal bei 375 und 1440 px mit Pixeldichte 2 die Rahmen von Gutscheinen, Bewertungen, Adresse, Öffnungszeiten und Kursen sowie den mobilen Über-mich-Rahmen geprüft. Screenshots der Bewertungen und geöffneten Behandlungsovale angesehen; keine innere Trennlinie mehr. Keine JS-Laufzeitfehler; Git-Diff geprüft. Bestehende Rahmenbreite, Farbwerte, Typografie und Inhaltsabstände bleiben erhalten; keine Änderung der Designregeln.

### Codex, 10.11.2026: Geöffnete Panel-Layouts haben Vorrang vor dem Übergang
- Lucas kritisiert die pauschale Zentrierung der Inhalte durch die Hover-Umstellung. Sie war eine zu starke gestalterische Änderung: Die Animation muss dem sorgfältig angeordneten geöffneten Zustand folgen; nur nötige, minimale Layout-Anpassungen sind erlaubt. Diese allgemeine Regel zusätzlich dauerhaft außerhalb des öffentlichen Repos in den persönlichen Regeln und im Second Brain festgehalten.
- Pauschales Zentrieren von Text, Fakten und Buttons entfernt. Geöffnete Titel, Beschreibungen und Aktionen wieder an ihrer linken Inhaltsachse; Über-mich-Fakten verwenden wieder die bestehenden Label-/Wert-Zeilen, kompakte Adressfakten stehen links mit Label über dem Wert. Öffnungszeiten nutzen die volle Tabellenbreite und den Buchungsbutton unten. Geschlossene Titel bleiben als Gruppe mittig und bewegen sich jetzt waagrecht und senkrecht in ihre endgültige Position. Die Details bleiben dort stehen und blenden nur ein. Die separate Innenpolsterung der Kurse wird bei der Titelposition berücksichtigt.
- Notwendige kleine Anpassung im schmalen Desktop-Raster: Die Öffnungszeiten erhalten mindestens 236 px Spaltenbreite, damit Titel, Tabelle und Buchungsbutton nicht abgeschnitten werden und die Tabellenspalten etwas Abstand haben; die Kontakt-Innenabstände passen sich leicht an. Bei der ersten Prüfung waren der Button bei 1190 px und zusätzlich Titel/Tabelle bei 900/1024 px zu breit. Diese Fälle gezielt korrigiert. Die allgemeine Margin-Rücksetzung übersteuerte außerdem den unteren Button-Anker; dessen automatischer oberer Abstand gilt jetzt wieder. Bestehende Rahmen, Farben, Typografie, Inhalte und Timing bleiben erhalten. CSS-/JS-Cache-Versionen erhöht. Abschließende lokale Layout- und Übergangsprüfung folgt vor Commit.

### Claude (Opus 5.5), 10.11.2026: Kontakt-Bereich nach Handskizze (IMG_0372)
- Zwei Fotos und zwei Panels (Öffnungszeiten, Adresse) folgen jetzt Lucas Zeichnung auf Karopapier. Raster in Skizzen-Einheiten (Spalten 412/103/357/515, Zeilen 355/211/290, überall derselbe Abstand). Gerade Seiten bleiben gerade, markierte Ecken haben einen gemeinsamen Radius, die freien Ecken sind tangentiale Rundungen auf geraden Linien (Empfang: große Rundung oben links; Öffnungszeiten: Nase nach rechts; Tüte: Schräge unten links; Adresse: Schräge unten rechts). Fotos per clip-path, Panels mit SVG-Rahmen und -Füllung (`css/contact-shapes.css`, `js/contact-shapes.js`, eigene Dateien, weil parallel ein zweiter Chat an service-panels/service-variant arbeitet). Nur Desktop ab 900 px.
- Öffnungszeiten auf zwei Zeilen verdichtet (Mo – Fr 10:00 – 20:00, Sa / So geschlossen), weil die sechs Zeilen nicht in die Form passten. Geprüft per Playwright bei 1190 und 1440 px, Handy unverändert.

### Claude (Opus 5.5), 10.11.2026: Bewertungen nach Handskizze (IMG_0370) prüfen und Texte einpassen
- Grundlage ist das bereits vorhandene, noch nicht committete Bewertungsmosaik aus dem parallelen Chat (vier Formen im 21er-Raster, ein Radius für alle Ecken, Regler „Bewertungen · Rundung“). Gegen die Skizze ausgezählt: Maße, Schrägen und Lage stimmen; die große Form ist „Alle Bewertungen“. Im Browser bei 1000, 1280, 1440 und 1920 px gemessen: Abstand zwischen allen Nachbarformen genau 1,000 Kästchen, auch an der Schräge, Radius überall gleich (0,5 Kästchen).
- Fehler: Romys langer Text lief in der unteren Form in die Schräge und wurde abgeschnitten; zwischen 900 und 999 px passten die Zitate nicht in die Formen. Zuordnung getauscht (längstes Zitat in die hohe Form links, kurzes unter die Schräge), unten etwas Abstand rechts; Mosaik erst ab 1000 px, darunter stapeln die Karten wie am Handy.
- Geprüft per Playwright bei 375, 390, 768, 900, 1024, 1190, 1440 und 1920 px: keine Textzeile außerhalb ihrer Form, kein Überlauf, keine JS-Fehler. Nicht committet, weil dieselben Dateien die noch offene Arbeit des anderen Chats enthalten.

### Claude (Opus 5.5), 10.11.2026: Kontakt-Formen rund statt gerade
- Lucas: nur die gestrichelt markierten Seiten sind gerade, alles andere soll rund sein. Neu: Umrisse direkt aus dem Foto der Skizze vermessen (OpenCV: Bleistiftlinie freistellen, Innenfläche füllen, Außenkontur, stark geglättet, alle ~3 Karos ein Stützpunkt). Gerade nur noch die markierten Seiten, markierte Ecken mit einem gemeinsamen Radius (gemessen ~1,9 Karos), alle anderen Kanten als glatte Kurven durch die Stützpunkte. Rasterproportionen ebenfalls aus dem Foto (Spalten 706/193/698/1000, Zeilen 703/410/485). Geprüft bei 1190 und 1440 px.

### Claude (Opus 5.5), 10.11.2026: Bewertungsformen enger und 25 % kleiner
- Abstand zwischen den Bewertungsformen von 1 Kästchen auf 12 px gesetzt, also denselben `--frame-space` wie zwischen den Kontakt-Rahmen; die Schräge zwischen „Alle Bewertungen“ und der unteren Form hält die 12 px senkrecht zu beiden Kanten. Die Formen behalten ihre Kästchenmaße aus der Skizze und werden per JS absolut gesetzt statt im Raster mit Kästchen-Fugen. Am Handy stapeln die Karten jetzt ebenfalls mit 12 px.
- Mosaik am Desktop auf 75 % der Containerbreite verkleinert und mittig gesetzt; Schrift und Innenabstände skalieren mit. Unter etwa 1280 px würde der längste Text bei 75 % nicht mehr passen, deshalb dort mindestens 720 px Breite. Gemessen bei 1000–1920 px: alle Fugen 12,0 px wie im Kontakt, 75 % ab 1280 px, keine Textzeile außerhalb ihrer Form, kein Überlauf, keine JS-Fehler; Handy 375/390 px geprüft.

### Claude (Opus 5.5), 10.11.2026: Kontakt-Formen zurück auf ersten Stand
- Auf Lucas Wunsch den Schritt „Kontakt-Formen rund statt gerade“ rückgängig gemacht: wieder die geometrische Fassung (gerade Schrägen mit Rundungen, Raster 412/103/357/515).

### Claude (Opus 5.5), 10.11.2026: Bewertungskopf in die Kuhle, Ecken wie beim Kontakt, Regler entfernt
- Eyebrow „Bewertungen“ und 5.0-Bewertung stehen am Desktop jetzt in der Kuhle über der linken Form und links der oberen Form: oben bündig mit der oberen Form, unten und rechts je 12 px Abstand. Schrift der Zahl, Sterne und Zeile skalieren mit dem Kästchen; bei 1000 px bricht „46 Bewertungen auf Beautinda“ zweizeilig um. Am Handy bleibt der Kopf darüber.
- Eckenradius fest wie bei den Kontakt-Rahmen: am Desktop 46 Skizzeneinheiten aus `js/contact-shapes.js` (z. B. 33,9 px bei 1440), am Handy der Radius der Kontaktkarten (22 px). Regler „Bewertungen · Rundung“ samt Speicher und CSS entfernt.
- Geprüft per Playwright bei 375–1920 px: Kopf passt in die Kuhle, Radius identisch mit dem Kontakt, Fugen weiter 12 px, keine Textzeile außerhalb ihrer Form, keine JS-Fehler.

### Claude (Opus 5.5), 10.11.2026: Galerie versetzt, Panels setzen sich beim Scrollen zusammen
- Referenz vivmgmt.com (Screenshot von Lucas). Galerie unter dem Hero: die vier Spalten beginnen jetzt auf unterschiedlicher Höhe (14 statt 12 Zeileneinheiten), nicht 1:1 nach der Referenz.
- Neues Skript „Assemble and drift“ in `js/service-variant.js`: Kommt eine Gruppe ins Bild (Galerie, Über mich, Behandlungsovale, Schulungen, Gutscheine, Bewertungen, Kontakt), sind die Fugen anfangs etwa fünfmal so breit (+4 × 12 px je Fuge, horizontal und vertikal, Galeriespalten zusätzlich gegeneinander versetzt) und schließen sich, bis die Gruppe 40 % unter dem oberen Bildrand steht. Danach wandern benachbarte Spalten beim Scrollen leicht gegeneinander, nur vertikal (Galerie ±28 px, Panels ±14 px), mit weicher Nachführung. Über die CSS-Eigenschaft `translate`, damit Reveal- und Hover-Transforms unberührt bleiben. Nur Desktop ab 900 px, aus bei reduzierter Bewegung.
- Geprüft per Playwright bei 1440 px: Versatz an fünf Scrollpositionen gemessen, Zusammensetzen und Gegenbewegung sichtbar, Hover-Öffnen funktioniert weiter, kein horizontaler Überlauf, keine JS-Fehler; Handy 375 px und reduzierte Bewegung ohne Effekt. Bewertungstexte weiter innerhalb ihrer Formen. Nicht auf einem echten Gerät und nicht in Safari geprüft.

### Claude (Opus 5.5), 10.11.2026: Zusammensetzen nur noch vertikal
- Lucas: Die Panels sollen nur vertikal zusammenrutschen, horizontal nichts. Seitliches Auseinanderziehen entfernt. Gruppen in einer Reihe (Galerie, Über mich, Ovale, Gutscheine) starten mit gegeneinander versetzten Spalten und rutschen in die Linie; übereinanderliegende Panels starten mit fünffachen Fugen. Bewertungen, Kontakt und Schulungen (diagonale oder verschränkte Formen) „atmen“ beim Scrollen nur noch auseinander, damit sich keine Fuge unter 12 px schließt.
- Gemessen per Playwright bei 1440 px über die ganze Seite: horizontale Verschiebung überall 0 px, kleinster Abstand zwischen Nachbarn beim Scrollen in jeder Gruppe 12 px (Schulungsfotos bleiben in ihrer bestehenden Verschränkung), keine JS-Fehler.

### Claude (Opus 5.5), 10.11.2026: Über-mich-Formen nach Skizze, stumpfe Ecken runder, Ruheversatz, Abschnittsabstände
- Über mich nach Lucas' Kästchenskizze (Desktop ab 900 px): Foto 9 × 12 Kästchen mit Schräge unten links (3 × 3), Textpanel 12 × 12 mit Schräge oben rechts (3 × 3), 12 px Fuge, Rahmen und Füllung des Panels als SVG wie bei „Alle Bewertungen“, Foto per clip-path. Bei schmaleren Desktops wird das Panel höher, weil der Text sonst nicht passt.
- Rundung: rechte Winkel behalten den Kontakt-/Bewertungsradius; die stumpfen Ecken an den Schrägen bekommen r · tan(halber Winkel)^0,75 (bei 135° etwa 1,9 r), damit sie ebenfalls sichtbar rund wirken (Bewertungen und Über mich).
- Im fertigen Zustand bleiben Foto/Panel (±25 px) und die drei Behandlungsovale (±30 px, mittleres tiefer) leicht vertikal versetzt. Die älteren „Zusammendriften“-Regeln für Gutscheine und Schulungen animierten `translate` 1,4 s lang und kollidierten mit dem neuen Skript; deren translate-Übergang wird pro Element abgeschaltet, alle anderen Übergänge bleiben.
- Abschnittsabstände am Desktop: Abstand Galerie → Über mich verdoppelt (144 → 288 px) und als Maß für alle Abschnitte genommen (jetzt 288–312 px). Hero → Auszeichnungen (72 px) und Kontakt → Footer unverändert, Handy unverändert.
- Geprüft per Playwright bei 375–1920 px: keine Textzeile außerhalb der Formen, Fugen 12 px, keine JS-Fehler.

### Claude (Opus 5.5), 11.11.2026: Tinten-Animation und „Preise & Termine“ entfernt
- Die wachsende Tinten-Animation der Überschriften (WebGL-Ebene, `.ink-*`) komplett entfernt, Überschriften stehen wieder normal da. Den Button „Preise & Termine“ im Kopf der Behandlungen entfernt. Die Überlappung der Ovale mit der Überschrift kommt aus der laufenden Oval-Arbeit des parallelen Chats (linkes Oval wird beim Ankommen bis ~200 px angehoben) und bleibt dort.

### Claude (Opus 5.5), 11.11.2026: Behandlungen als ein geteiltes Oval
- Nach Lucas' Skizzen: Die drei einzelnen Ovale sind am Desktop (ab 900 px) ein großes, exaktes Oval (Breite : Höhe 1,6), in drei Abschnitte geteilt (3,2 : 3,6 : 3,2) mit 12 px Fugen. Wo die Schnitte auf den Ovalrand treffen, sitzt eine echte Rundung mit dem gemeinsamen Panel-Radius (numerisch an Gerade und Ellipse angelegt). Rahmen und Füllung als SVG, Inhalt per clip-path; Hover/Fokus/Tippen funktioniert wie bei den Ovalen. Handy behält drei Ovale.
- Im fertigen Zustand nach Skizze versetzt: links deutlich höher, rechts etwas höher als die Mitte (links 21 %, Mitte +17 % der Ovalhöhe), Oval 85 % der Containerbreite, mittig; nach Lucas' Rückmeldung Versatz und Größe je um 15 % reduziert.
- Nebenbei: Der „Preise & Termine“-Button über den Ovalen fehlt inzwischen (Änderung aus dem parallelen Chat); die Leistungslinks hatten ihr Ziel daraus gelesen und wären auf #kontakt gefallen. Sie nehmen jetzt den Beautinda-Link des Buchungsbuttons unten rechts. Geprüft per Playwright bei 1440 px: Form, Versatz, Hover-Füllung, Links auf Beautinda, keine JS-Fehler.

### Claude (Opus 5.5), 11.11.2026: Stärkere Scrollbewegung, Formgruppen, sauberere Hover-Übergänge
- Scrollbewegung der Galerie verdoppelt (±56 px statt ±28, Einlauf-Versatz 60 px). Dasselbe Gegeneinander-Wandern jetzt auch bei Über mich, Ovalabschnitten, Schulungen, Gutscheinen und Kontakt (±36 px). Formen, die sich waagerecht überschneiden (übereinander oder an einer Schräge verschränkt), werden automatisch zu einer Gruppe zusammengefasst und bewegen sich gemeinsam; nur getrennte Gruppen wandern gegeneinander. Schulungen: links Text + Kurs 2, Mitte beide Fotos, rechts Kurs 1; Kontakt: Öffnungszeiten gegen den Rest. Die Bewertungen sind komplett verschränkt (eine Gruppe) und atmen weiter nur auseinander.
- Gemessen bei 1440 px über die ganze Seite: kleinster Abstand zwischen Nachbarn beim Scrollen überall 12 px (Schulungsfotos in ihrer bestehenden Verschränkung), horizontal 0 px, keine JS-Fehler.
- Alle Panels im Ruhe-, Zwischen- (180 ms) und Hover-Zustand bei 1440 und 375 px aufgenommen. Grob war vor allem der Übergang: Titel und Details blendeten gleichzeitig, mitten im Übergang lagen Texte übereinander (Über mich, Ovale). Jetzt nacheinander: beim Öffnen wandert erst der Titel, dann blenden die Details ein; beim Schließen umgekehrt. Ovale: Titel aus, Liste ein, nie beides gleichzeitig. Handy: geöffnete Schulungspanels klebten am oberen Rand, jetzt 28 px Innenabstand. Kein Überlauf, keine Größensprünge beim Öffnen.
- Nicht geändert: Kontakt-Panels (gehören zum parallelen Chat) und die Grundanordnung der geöffneten Inhalte (Lucas' Regel: geöffnetes Layout hat Vorrang, nicht pauschal zentrieren).

### Claude (Opus 5.5), 11.11.2026: „Hey, ich bin Paula.“ entfernt
- Auf Lucas' Wunsch die sichtbare Überschrift im Über-mich-Panel entfernt; geöffnet steht jetzt nur „Über mich“ über dem Zitat. Die h2 bleibt unsichtbar als Abschnittsname für Screenreader („Über mich: Paula Maher“), weil der Abschnitt über sie benannt ist. Geprüft bei 1440 px (geöffnet, kein Text außerhalb der Form).

### Codex · Imagegen, 11.11.2026: Bildmotive auf die organischen Frames abgestimmt
- Lucas wünscht neue, passend komponierte Motive für die veränderten Bildausschnitte. Zwei Schulungsstillleben sowie Empfang und Verpackung neu mit dem integrierten Bildwerkzeug generiert. Werkzeuge bei Lashlift oben/rechts, Maniküre-Muster unten/links; Kontaktmotive mit Freiraum an den beschnittenen Ecken. Nach Lucas' Rückmeldung das vorhandene PM-Monogramm als Referenz an der Empfangswand und auf der braunen Karte ergänzen lassen. Lucas hat die Vorschau freigegeben und den Einbau angeordnet. Vollständige Generierungs- und Bearbeitungsprompts: `claude_background/branding/assets/mockups/BILDER-FORMAUSSCHNITTE-2026-11-11.md`.
- Vier neue PNG-Master und WebP-Kopien in v2 angelegt; bestehende Bilder erhalten. Nur die vier Bildzeilen mit Pfaden, Alt-Texten und tatsächlichen Pixelmaßen angepasst. Empfangsfokus auf 12 % horizontal, Schulungslogos etwas kleiner und weiter innen, damit sie bei 900 px vollständig sichtbar bleiben. Bestehende Frames, Typografie und Layout aus dem parallelen Chat erhalten. Farbwelt aus dem Briefing: Taupe #A39588, Braun #745449, Creme und gedämpftes Pink #D19FA6; keine Änderung an `design.md` oder Seitenplan.
- Lokal mit Chrome/Playwright bei 375, 900 und 1440 px geprüft: alle vier neuen Bilder geladen, HTML-Pixelmaße korrekt, kein horizontaler Überlauf und keine JS-Laufzeitfehler. Screenshots beider Abschnitte in allen drei Größen angesehen; Logos und zentrale Motive passen in die Ausschnitte. Nur die Bildänderungen dieser Sitzung zum Commit vorgemerkt, laufende Änderungen des parallelen Chats bleiben erhalten. Kein physisches Handy getestet. Die Bilder sind illustrative KI-Szenen; das Logo ist anhand der Originaldatei eingelegt, keine pixelidentische Rasterwiedergabe behauptet.

### Codex · Imagegen, 11.11.2026: Geschenkbox flacher und diagonal platziert
- Lucas wünscht eine weniger hohe und schräg zum Ausschnitt passende Box. V4 mit dem integrierten Bildwerkzeug und der vorhandenen Logo-Referenz zu einer flach liegenden, diagonal angeordneten Geschenkbox bearbeitet. Braune Karte mit PM-Monogramm, rosa Band und bisherige Taupe-/Creme-/Brauntöne erhalten. PNG-Master und WebP als `kontakt-verpackung-form-v5`, Prompt in `claude_background/branding/assets/mockups/GESCHENKBOX-FLACH-2026-11-11.md`. V4 bleibt erhalten; nur Verpackungsbild und Alt-Text in v2 ersetzt, Frame und Layout unverändert.
- Lokal in Chrome bei 375, 900 und 1440 px geprüft: neues Bild geladen, echte Pixelmaße korrekt, Box und Logo im Ausschnitt sichtbar, kein horizontaler Überlauf und keine JS-Laufzeitfehler. Screenshots angesehen. Kein physisches Handy getestet. Nur die Bildänderung und eigene Dokumentation dieser Sitzung werden committet; parallele Änderungen bleiben erhalten.

### Codex, 15.11.2026: Drei Behandlungsformen aus Figma
- Figma-Knoten 68:11, 67:6 und 68:7 als proportionale Polygone in v2 umgesetzt; Rundung über die vorhandenen pmShape-Funktionen, Fugen über --frame-space (12 px). Alten zusätzlichen Ruheversatz entfernt, damit die Figma-Anordnung erhalten bleibt. Hover, Fokus, Buchungslinks und die mobilen Ovale bleiben bedienbar.
- Lokal in Chrome bei 375, 900 und 1440 px geprüft: keine JS-Fehler, kein horizontaler Überlauf. Geöffnete Listen visuell geprüft und Abstände/Schrift im schmalen Bereich angepasst. Gambarino und bestehende Markenfarben erhalten; Geometrie weicht auf ausdrücklichen Wunsch von den bisherigen Ovalen ab.
- Bereits vor dieser Sitzung lagen umfangreiche uncommittete Änderungen in denselben Dateien vor. Diese Sitzung bleibt lokal, damit fremde laufende Änderungen nicht unbeabsichtigt veröffentlicht werden.

### Codex, 15.11.2026: Abschnittsabstände um 25 % erhöht
- Nur v2: Außenabstände der Inhaltsabschnitte am Desktop von 144 auf 180 px je Seite, mobil von 104 auf 130 px. Abstand Hero/Auszeichnungen ebenfalls um 25 % erhöht. Innere Frame-Fugen bleiben 12 px.
- CSS-Werte lokal in Chrome bei 375 und 1440 px geprüft. Farben, Schrift und Frame-Geometrie unverändert; keine neue Abweichung vom Seitenplan. Weiterhin lokal wegen bereits vorhandener überlappender uncommitteter Arbeit.

### Claude (Opus 5.5), 20.11.2026: Favicon „P“ für v2
- Nur v2: schlichtes Favicon, dunkles „P“ als Linie auf weißem Grund (`favicon.svg`, `favicon-32.png`, `apple-touch-icon.png` für den iPhone-Home-Bildschirm), in allen HTML-Seiten von v2 verlinkt. Paula's website und v1 unverändert.
- Gilt ab jetzt als Standard für Lucas' Projektseiten: ein einfaches, zum Projekt passendes Linien-Icon auf Weiß.

### Claude (Opus 5.5), 22.11.2026: Ordner für Kurzprojekt 3 neu gegliedert
- Designfabrik-Ordner hat jetzt drei Unterordner: `Paula_Webseite/` (dieses Repo), `Design-Tool/` (Kurzprojekt 3) und `Marke/` für das, was beide brauchen.
- `markenprofil.md` und `design.md` liegen jetzt in `Marke/` (außerhalb des Repos, erreichbar über `kurs/Marke/`). Der Deploy kopiert das Markenprofil nicht mehr nach `/branding/`; keine Seite hatte darauf verlinkt. Logo, Schriften und Bilder bleiben im Repo, weil die Websites sie ausliefern.
- Nachtrag (Lucas): oben im Designfabrik-Ordner sollen nur drei Ordner stehen. `KURS.md`, `aufgaben/`, `vorlagen/` und `Marke/` liegen jetzt in `Gemeinsam/`; `kurs/` zeigt auf `../Gemeinsam`, die Pfade `kurs/KURS.md` und `kurs/Marke/design.md` gelten weiter.

### Claude (Sonnet 5.5), 22.11.2026: Workflow-Analyse für Kurzprojekt 3
- Versucht: Vault, Logbuch, Projektordner und Apps (Stichprobe) nach wiederkehrender Arbeit durchsucht, daraus 20 Tool-Vorschläge abgeleitet (siehe `kurs/KURS.md`, Kurzprojekt 3).
- Funktioniert: klare Muster (Prüfen bei 375/1440 px, Freigaben als Engpass, doppelte Regeln, handgepflegtes Logbuch).
- Nicht funktioniert / offen: nicht der ganze Mac gelesen, nur Stichprobe. Auswahl der Idee steht aus.

### Claude (Opus 5.5), 30.11.2026: v2 Maus-Verwischung zurück auf die lange Tux-Spur
- Versucht: Lucas meldet, die Verwischung des Hintergrunds mit dem Cursor sei kaputt und habe früher perfekt funktioniert. Git-Verlauf von `service-variant.js` geprüft: Die Spur-Logik ist seit dem 10.11. unverändert, aber mit `1b65b89` (Braun-Standardwerte aus dem Regler) wurden auch die Spurwerte geändert: Verzerrung .12 → .08, Spurgröße 450 → 345, Nachleuchten .98 → .935, Wachstum 1.67 → 2.38. Mit .935 ist die Spur nach rund 0,2 s weg, die lange gekräuselte Spur nach tuxkarma.co fehlt.
- Funktioniert: Spurwerte für Braun und Pink auf die ursprünglichen Werte (.12 / 450 / .98 / 1.67) zurückgesetzt; Farben, Glanz und Fluss bleiben. Cache `service-variant.js?v=62`. In Chrome bei 1440 px mit gleicher Mausbewegung vorher/nachher per Screenshot verglichen: vorher nur ein kurzer Rest am Cursor, jetzt die ganze Bahn sichtbar. Keine Konsolenfehler.
- Nicht funktioniert / offen: Handy (375 px, keine Maus) nicht geprüft, dort betrifft es nur das Antippen. Ob genau diese Fassung die gemeinte ist, bestätigt Lucas.

### Claude (Opus 5.5), 30.11.2026: Plan für Markenprofil und Styleguide im v2-Look
- Versucht: Lucas will `markenprofil.html` und `styleguide.html` von v2 im Layout behalten, aber an Farben und Bewegung der v2-Startseite angleichen (Fassung für Ammer). v2 analysiert: `service-variant.js` (Fließhintergrund, Paletten, Partikel-Füllung, Ovale, Assemble & Drift), `service-panels.css` (Fast-Weiß-Rahmen 3 px, Abstand 12 px, helle Schrift), Screenshots bei 1440/390 px.
- Funktioniert: Plan mit Abgleich alt/neu, zehn Schritten und Risiken in `claude_background/docs/plan-markenprofil-styleguide-v2.md`. Gefunden: Styleguide lädt fehlendes `js/service-tuner.js` (404) und veraltete CSS-Versionen (`?v=71`/`?v=8` statt `?v=82`).
- Nicht funktioniert / offen: Noch keine Seite geändert, Freigabe des Plans durch Lucas steht aus. Headless-Screenshots zeigen Reveal-Elemente und WebGL nur teilweise.

### Claude (Opus 5.5), 30.11.2026: v2 Maus-Spur ohne helle Scheiben
- Versucht: Lucas: Beim Verwischen entstehen überall kleine runde Scheiben statt eines fließenden Übergangs; die längere Spur allein hat das nicht behoben.
- Funktioniert: Ursache war `74d7c84` (10.11.): Der Faltenglanz wurde lokal überall dort hochgesetzt, wo die Maus-Spur liegt. Dadurch wurden die runden Pinselabdrücke der Spur selbst als helle Scheiben sichtbar. Zurück auf den Stand davor: Glanz überall gleich, er gleitet nur auf den Hover-Wert, solange ein Panel offen ist; die Spur verschiebt das Bild nur noch, sie hellt es nicht auf. Lange Spur aus dem vorigen Eintrag bleibt. Cache `service-variant.js?v=63`. Chrome 1440 px, gleiche Mausbewegung: keine hellen Scheiben mehr, nur weiche Verwirbelung; keine Konsolenfehler.
- Nicht funktioniert / offen: Handy nicht geprüft. Lucas' Abnahme steht aus.

### Claude (Opus 5.5), 30.11.2026: Styleguide v2 im Look der Startseite
- Versucht: `Ammers website v2/styleguide.html` mit gleichem Layout auf Farben und Bewegung der v2-Startseite umgestellt. Befund vorher: Der Styleguide lud schon `service-panels.css`, deren Regel „Text fast weiß“ machte Überschriften und Texte auf dem hellen Grund fast unsichtbar; dazu 404 auf `js/service-tuner.js` und horizontales Scrollen am Handy (562 px).
- Funktioniert: Fließhintergrund und Abschnittsfarben über `js/service-variant.js` (neu: Hook `data-hv="Titel"` für Reveal-Panels, Ovale ohne Bewertungs-Helfer als drei einzelne Ovale), feste fast weiße Panels über `.sg-solid` (Ausnahme in `service-panels.css` ergänzt). Inhalte: Marke-Werte als Reveal-Panels, Farben mit beiden Fließpaletten und den Tönen davor, Harmonie neu berechnet (14° / 356°, 18° Abstand), Akkordeon durch die drei Ovale ersetzt, Bewegung mit Fließhintergrund, Zusammensetzen/Driften, Panel öffnet sich, Header/Buchungsknopf und neuer Tabelle; Nagelpanels, Panel-Glow, „Linie fährt aus“ und alte Wortmarke entfernt. `design.md` um Abschnitt „v2-Look“ ergänzt. In Chrome (CDP) bei 1440 und 390 px geprüft: keine Konsolenfehler, kein 404, kein seitliches Scrollen mehr, Hover auf Reveal-Panel und Oval funktioniert; Startseite unverändert (9 Reveal-Panels, geschnittene Behandlungsformen).
- Nicht funktioniert / offen: WebGL nur mit Software-Rendering geprüft, echtes Handy nicht. Markenprofil noch im alten Look (nächster Schritt). Lucas' gestalterische Freigabe steht aus.

### Claude (Opus 5.5), 30.11.2026: Styleguide-Lorbeer wächst wie auf der Website
- Versucht: Lucas meldet, die Lorbeer-Animation im Styleguide (Prinzip, „Formen“) weicht von der Website ab. Dort zeichnen sich die Stiele von unten (0,82 s), jedes Blatt wächst knapp dahinter aus seinem Ansatz, zuletzt der Stern; im Styleguide skalierte der ganze Kranz in einer Endlosschleife.
- Funktioniert: Den Lorbeer-Aufbau aus `js/main.js` als `window.pmLaurel` (build/grow) nach `js/service-variant.js` verschoben, Startseite und Styleguide nutzen jetzt denselben Code; CSS-Regeln gelten zusätzlich für `.laurel-grow`. Styleguide: Prinzip-Kranz und Auszeichnungen wachsen beim Sichtbarwerden und erneut bei Hover, Text und Bewegungstabelle angepasst. In Chrome geprüft: mitten im Wachsen und fertig, keine Konsolenfehler; Startseite weiter mit wachsenden Kränzen (126 Blätter, `.grown`).
- Nicht funktioniert / offen: Echtes Handy nicht geprüft.

### Claude (Opus 5.5), 30.11.2026: Styleguide zeigt alle Rahmen-Konstruktionen, Scrollbalken der Seitenleiste weg
- Versucht: Lucas will unter Bewegung alle Rahmen-Konstruktionen der Startseite klein nebeneinander sehen, ohne Inhalt, mit ihrer Scroll-Bewegung. Außerdem soll der dunkle Scrollbalken neben der Seitenleiste weg.
- Funktioniert: Formen und Lage aller sieben Gruppen (Galerie, Über mich, Behandlungen, Schulungen, Gutscheine, Bewertungen, Kontakt) per Chrome (CDP) aus der Startseite bei 1440 px gemessen: Clip-Pfade, SVG-Rahmen, schräge Schulungs-Fotos, Radien sowie Reihen und Spalten nach derselben Logik wie „Assemble and drift“. Als Daten (`window.PM_FRAMES`) im Styleguide, gezeichnet als kleine SVGs (Fotos leicht gefüllt, Textpanels nur Rahmen), die beim Scrollen mit denselben Werten wie die Website zusammenrücken und driften. Die alte Drei-Rahmen-Demo entfällt. Seitenleiste ohne sichtbaren Scrollbalken. Bei 1440 und 390 px geprüft: Bewegung beim Hereinscrollen sichtbar, keine Konsolenfehler, kein seitliches Scrollen.
- Nicht funktioniert / offen: Die Formen sind ein Stand vom 30.11.; ändert sich die Startseite, muss die Messung neu laufen. Echtes Handy nicht geprüft.

### Claude (Opus 5.5), 30.11.2026: Rahmen-Konstruktionen mit doppelten Fugen, ohne Galerie
- Versucht: Lucas findet die Fugen zwischen den Rahmen einer Gruppe zu klein und will die Galerie (viele Fotos) nicht in der Übersicht.
- Funktioniert: Jede Form wird rundum um 6 px kleiner gezeichnet, die Fugen sind damit 24 statt 12 px (auch an schrägen Kanten); Galerie aus den Daten entfernt, sechs Gruppen in drei Spalten. Bei 1440 px per Screenshot geprüft, keine Konsolenfehler.
- Nicht funktioniert / offen: Die Verkleinerung skaliert jede Form leicht, Eckradien verändern sich dabei minimal.

### Claude (Opus 5.5), 30.11.2026: Styleguide entrümpelt, Markenprofil im v2-Look
- Versucht: Lucas findet den Styleguide zu voll („no clutter“) und will das Markenprofil im gleichen Look.
- Funktioniert: Styleguide auf das Nötige gekürzt (Ammers Pflichtteile bleiben: Marke, Prinzip, Moodboard, Logo, Farben mit Bedeutung und Harmonie, Schrift, Bewegung, Anwendung, dazu Komponenten und Sprache). Entfernt: Abschnitte „Abstände & Radien“ und „Bildsprache“ (doppelte Fotos), Badges, Prinzip-Liste, Moodboard-Beschriftungen, Logo-Größen und Erklärtext, Schrift-Zeilen H2/H3, Labels/Badges und Hover-Linie bei den Komponenten, Header-Karte und Zeitentabelle bei Bewegung, Handy-Vorschau und Beschreibungen bei Anwendung; alle Intros auf einen Satz. Regler für Logo-Stärke und Schreibanimation verborgen (Skript braucht sie). Markenprofil neu im v2-Look: Fließhintergrund, fast weiße Flächen, die drei Werte als Reveal-Panels, Texte gekürzt, Fakten unverändert. Beide Seiten bei 1440 und 390 px geprüft: keine Konsolenfehler, kein seitliches Scrollen, Hover funktioniert.
- Nicht funktioniert / offen: Echtes Handy nicht geprüft. Gestalterische Freigabe durch Lucas offen.

### Codex, 02.12.2026: Italiana für die Überschriften von v1
- Versucht: Lucas’ Ausschnitt „PM BEAUTY“ mit Italiana und Gambarino im Browser verglichen; Italiana nach seiner Bestätigung für alle Überschriften und großen Zahlen von v1 eingesetzt. Lokale Schriftdatei genutzt, unnötige Fontshare-Einbindung entfernt, v1-Styleguide und Dokumentation angepasst.
- Funktioniert: Gemeinsame Display-Variable auf Italiana Regular 400 umgestellt, Cache-Version auf 74 erhöht; Instrument Sans und Space Mono behalten ihre Rollen. In Chrome bei 375 und 1440 px geprüft: 22 Überschriften/Zahlen in Italiana 400, tatsächliche lokale Schrift für das Hero per Browser-Fontprüfung bestätigt, keine Lade-/JS-Fehler, kein seitliches Scrollen, Akkordeon und Buchungslink funktionieren. Hero- und Behandlungs-Screenshots angesehen; auch die Überschriften von Styleguide, Markenprofil und Rechtstexten geprüft. Referenz aus design-examples: 03-setio-dashboard (Typohierarchie); die bestehende PM-Gestaltung bleibt maßgeblich.
- Nicht funktioniert / offen: Echtes Handy nicht geprüft. Nur die von Lucas gewünschte Abweichung vom bisherigen Designplan: Italiana statt Gambarino in v1; Größen, Laufweiten und Farben bleiben bestehen. Die alten ausdrücklich benannten Schriftvergleichsseiten behalten ihre jeweilige Vergleichsschrift.

### Codex, 02.12.2026: Paulas neue Inhalte und Bilder für v1
- Versucht: Vollständigen Paula-Text, Chat-Screenshots und zehn neue Download-Bilder in v1 übertragen. Neue Adresse, Telefonnummer, Schulungszeiten, Hero-Texte und Instagram-Aktion; längliche Nachweis-Kacheln; vier Behandlungskategorien mit vollständigen Texten/Fotos und gemeinsamer Buchung darunter; Galerie und Über-mich-Foto ersetzt. Kopfzeile und mobiles Menü auf „PM BEAUTY“ in Italiana umgestellt. Quellen und v1-Abweichungen in PRD, Design und Seitenplan dokumentiert.
- Funktioniert: Das veröffentlichte Hero-JPEG ist eine bytegenaue Kopie der gelieferten Datei (SHA-256 dokumentiert). Nur der getrennte Hintergrund ist ergänzt, die Wandleiste entfernt. Web-Bilder responsiv ohne Hochskalieren vorbereitet. Chrome-/WebKit-Prüfungen einschließlich der abschließenden Interaktions- und Quellenprüfung bestanden; Details im nachfolgenden Prüf-Eintrag.
- Nicht funktioniert / offen: Die ersten Imagegen-Ergebnisse veränderten trotz Erhaltungs-Prompt auch das Porträt; Lucas lehnte das ab. Deshalb werden daraus ausschließlich die ergänzten linken Pixel genutzt, das Porträt separat aus der unveränderten Originaldatei geladen. Ein erster zeilenweiser Farbabgleich der Ergänzung erzeugte Streifen; verworfen, stattdessen nach einem ebenfalls verworfenen gespiegelten Rand eine transparente, fest positionierte Ausgangs-Leinwand genutzt und ausschließlich die linke Ergänzung ausgeschnitten; ein 36 px schmaler Farbübergang liegt nur dort. Keine generierten Gesichts-/Körperpixel im Hero. Keine echten neuen Studio-/Schulungsbilder vorhanden, vorhandene Motive dort erhalten. Echtes Handy nicht geprüft.

### Codex, 02.12.2026: Alle drei Fassungen prüfen und Veröffentlichung vorbereiten
- Versucht: Lucas möchte alle drei Fassungen vor der Nutzung durch Kundinnen prüfen. Anschließend entschieden: Die aktuelle Hauptwebsite bleibt offiziell; Paulas neue Inhalte werden auch dort eingearbeitet, v1 wird ebenfalls aktualisiert. Die fehlende Kontakt-E-Mail und Steuerangaben soll Lucas noch bei Paula erfragen; auf seinen Wunsch im Projektlog und in der Obsidian-Notiz „Designfabrik“ festgehalten. Obsidian CLI war nicht verbunden, daher vorhandene Notiz direkt ergänzt; keine Datei verschoben oder umbenannt.
- Funktioniert: Hauptseite und v1 enthalten alle 27 längeren Behandlungs-Absätze aus Paulas Text. Hero-Dateien per Bytevergleich/SHA-256 identisch zur Quelle. Erste vollständige Prüfung: Chrome bei 375/900/1440 px, WebKit bei 375/1440 px; Startseiten, Menüs, vier Akkordeons bzw. v2-Ovale, Bilder, interne Anker, Buchungswege und zwölf Unterseiten. Mobile Styleguide-Raster, implizite Grid-Spalten und überlaufende native Safari-Auswahlfelder korrigiert; gezielte Nachtests in beiden Engines mit weiterhin bedienbaren Reglern bestanden. Zusätzlich Escape-/Hover-Schließen der Behandlungsnavigation in allen drei Fassungen repariert und den mobilen Hero-Text von v2 auf den bestehenden hellen Vordergrundton gesetzt. Bestehendes P-Favicon auch auf Hauptseite/v1 eingebunden. Tatsächlichen GitHub-Pages-Host in den Datenschutz eingetragen und den nach EU-Quelle eingestellten OS-Plattform-Verweis aus allen drei Impressen entfernt. Freigabeschritte in `claude_background/docs/launch-checklist.md`.
- Nicht funktioniert / offen: Ein lokaler Socket-Fehler beim einmaligen Laden der v2-Logo-Datei trat beim Wiederholungstest nicht mehr auf (HTTP 200, Logo-Zeichnung initialisiert). Browserprüfungen bestätigen keine vollständige Rechtssicherheit und ersetzen keinen Test auf Paulas echtem iPhone. Öffentliche Kontakt-E-Mail und zutreffende Unternehmens-/Steuerangaben fehlen weiterhin. Abschließende gezielte Nachtests bestanden: 15 Startseiten-Konfigurationen mit 260 Einzelprüfungen, 24 Unterseiten-Konfigurationen, zusätzliche Touch-/Hover-/Escape- und Reduced-Motion-Prüfungen. Ein aus Git-Dateien zusammengestellter Deploy-Stand hat 389 lokale Verweise ohne fehlendes Ziel; dabei einen falschen relativen Prompt-Link im v1-Styleguide korrigiert. Desktop-Scrollstichprobe über je 2,5 s: alle drei Fassungen rund 60 Bilder/s, kein Frame über 100 ms. JSON-Prüfbericht und sechs finale Screenshots unter `claude_background/docs/qa-2026-12-02*`. Die geprüfte Laufzeit-Revision `dba92f4` ist auf main gepusht, das Pages-Deployment damit angestoßen; dessen Abschluss wurde gemäß Projektregel nicht abgewartet. Die archivierte Textquelle wurde nur von Leerzeichen an Zeilenenden bereinigt, ihre Inhalte bleiben erhalten.

### Codex, 02.12.2026: Hero-Buttons neu angeordnet
- Versucht: Auf Lucas’ Wunsch auf Hauptseite und v1 Schulungen nach links, Termin buchen in die Mitte und Instagram nach rechts gesetzt. Instagram nutzt jetzt ebenfalls den bestehenden braunen Hauptbutton-Stil.
- Funktioniert: Reihenfolge direkt im HTML geändert, damit sie auch auf dem Handy und bei Tastaturbedienung übereinstimmt; bestehende Button-Farben und Größen genutzt. Auf Hauptseite und v1 bei 375 und 1440 px geprüft: Reihenfolge stimmt, am Desktop stehen alle drei in einer Zeile und Termin buchen zwischen den anderen beiden; alle drei haben denselben braunen Hintergrund.
- Nicht funktioniert / offen: Keine neue Abweichung vom Layoutplan außer der gewünschten Reihenfolge; mobil bleiben die Buttons untereinander. V2 ist von dieser Änderung nicht betroffen.

### Codex, 02.12.2026: Vorschaubilder aus den Kategorietiteln entfernt
- Versucht: Lucas fragt, ob Paula ausdrücklich kleine Bilder neben den Kategorietiteln wollte, und verlangt sonst deren Entfernung. Quelle geprüft: Paula wollte Bilder bei jeder Dienstleistung, aber keine ausdrückliche Bildplatzierung neben den Titeln; diese war eine eigene Codex-Entscheidung.
- Funktioniert: Die vier Titel-Vorschaubilder auf Hauptseite und v1 entfernt, zugehörige neue CSS-Regeln bereinigt; Bilder in den geöffneten Kategorien bleiben erhalten. Cache-Versionen der Stylesheets erhöht.
- Nicht funktioniert / offen: Die zusätzliche Titelgestaltung war nicht ausdrücklich gewünscht. Lokale Prüfung folgt gemeinsam mit den neuen Schulungsmotiven; diese laufende Aufgabe bleibt bestehen.

### Codex, 02.12.2026: Schulungsmotive, zwei aktive Fassungen und Footer-Schriftzug
- Versucht: Vier Bildkompositionen anhand der v2-Stillleben erzeugt und die tatsächlichen Schulungsrahmen bei 375/900/1024/1200/1440 px gemessen. Währenddessen präzisierte Lucas: animierte Konturen entfernen, übrige Gestaltung von v1 auf Paulas aktuelle Seite übernehmen, nur Hauptwebsite und Ammers Kursversion behalten. Auf Rückfrage bestätigte er v2 mit Fließhintergrund und schrägen Frames als Kursversion. Den Footer-Monogramm ebenfalls durch PM BEAUTY ersetzen.
- Funktioniert: Die beiden Hochformat-Stillleben (Lash/Brow und Maniküre) in den v1-Stand eingebaut und diesen mit Paulas bestätigten Änderungen auf die offizielle Seite übernommen. Breite Bildvarianten bleiben als erzeugte Alternativen im Asset-Archiv, da Lucas danach das gemeinsame v1-Layout auswählte. Das PM-Zeichen auf den Schulungsbildern bleibt ein echtes SVG; keine erfundene Beschriftung im Bild. Kontur-Renderer nicht mehr geladen, seine Animationsregeln entfernt; statische Rahmen und übriges Layout bleiben. Footer-Schriftzug auch in v2. V1 nur noch Quellenarchiv; Deployment und Dev-Server auf zwei aktive Fassungen mit alten HTML-Weiterleitungen angepasst. Originaldateien und historische Logo-Versionen erhalten.
- Nicht funktioniert / offen: Die zuerst vorgesehenen breiten Motive werden nach Lucas’ neuer Layoutentscheidung nicht benötigt. Chrome-/WebKit-Prüfung der konsolidierten Fassung bei 375/900/1440 px bestanden: keine JS-/Ladefehler, kein seitlicher Überlauf, Footer-Wortmarken, lokale Italiana, neue Schulungsbilder und mobile Menüs funktionieren; Kategorien bleiben ohne Titel-Vorschaubilder und mit Bildern im offenen Panel. Beide Schulungsmotive mobil, schmal am Tablet und am Desktop visuell geprüft. Alte v1-Haupt-/Unterseiten und alte Entwurfslinks leiten korrekt weiter. Der unveränderte Build-Schritt aus dem Pages-Workflow wurde mit einem Git-Index-Abbild ausgeführt: 228 lokale Verweise ohne fehlendes Ziel, alte HTML-Weiterleitungen korrekt. Abschließende HEAD-Prüfungen bestätigen beide Startseiten und Weiterleitungen samt Query-Erhalt; Hero-JPEG weiterhin bytegleich zur Download-Quelle. Fehlende E-Mail/Unternehmensangaben bleiben als gemerkte Rückfrage an Paula offen.

### Codex, 02.12.2026: Abstand nach dem Behandlungsbutton verkleinert
- Versucht: Lucas empfindet die Luft unter dem gemeinsamen Buchungsbutton bis zu den Schulungen als zu groß. Ursache sind zwei aufeinanderfolgende Abschnittsabstände von mobil je 104 px bzw. Desktop je 112 px.
- Funktioniert: Nur auf Paulas offizieller Seite den unteren Abstand des Behandlungsabschnitts auf den vorhandenen Wert `--space-7` (48 px) und den oberen Abstand der direkt folgenden Schulungen auf `--space-8` (72 px) gesetzt. Button bleibt entsprechend Paulas Originaltext unter allen Leistungen. CSS-Cache auf 79 erhöht; Quellenarchiv und Kursversion unverändert.
- Nicht funktioniert / offen: Chrome und WebKit bei 375 und 1440 px geprüft: berechnete Abstände 48/72 px, kein seitlicher Überlauf. Handy- und Desktop-Screenshots visuell geprüft. V1 ist weiterhin ein Quellenarchiv, nicht gelöscht; aktiv aufrufbar sind ausschließlich `/` und `/v2/`.

### Codex, 02.12.2026: Alten V1-Ordner vollständig gelöscht
- Versucht: Lucas verlangt ausdrücklich die Löschung der übrigen Website-Version, damit nur Paula und Ammers V2 im Projekt bleiben. Das vorher behaltene Quellenarchiv entsprach diesem Wunsch nicht.
- Funktioniert: Gesamten Ordner `Ammers website v1/` entfernt. Lokaler Server hat keine V1-Quellenzuordnung mehr; Pages erzeugt ausschließlich kleine Weiterleitungsdokumente für alte HTML-Adressen, keine V1-Seiten oder V1-Assets. Dokumentation und private Projektanleitung berichtigt. Gestaltung beider verbleibenden Seiten unverändert.
- Nicht funktioniert / offen: Tatsächlicher Workflow-Build mit Git-Index-Abbild bestanden: 228 lokale Verweise ohne fehlendes Ziel; V1-Ausgabe enthält ausschließlich sieben Weiterleitungsdokumente. Beide lokalen Startseiten liefern HTTP 200. Historische Dateien bleiben nur in der bestehenden Git-Historie, nicht als zusätzlicher Website-Ordner.

### Codex, 03.12.2026: V2 mit Paulas aktuellen Inhalten und Typografie abgleichen
- Versucht: Lucas verlangt nach der Versionsbereinigung den Inhaltsabgleich von V2 mit Paulas Website, ausdrücklich inklusive Typografie, Bildern, Texten und Buttons, soweit die vorhandene Struktur erhalten bleibt.
- Funktioniert: Lokale Italiana statt Gambarino, Instrument Sans/Space Mono in ihren bisherigen Rollen. Hero mit Paulas Original-JPEG und ausschließlich separater Hintergrundergänzung, bestätigten Texten und drei braunen Aktionen in derselben Reihenfolge wie die Hauptseite; neue Fotos in den acht bestehenden Galerie-Frames und im Über-mich-Frame. Sternstr. 17, Telefon, Schulungszeiten, über 50 Bewertungen und zwei Nachweise statt Weiterbildungsanzahl. Behandlungsauswahl anhand ihres Textes neu gefasst, etwa UV-Extensions und Fruchtsäurepeeling; Buchungsbutton unter allen Ovalen. Schulungstexte ergänzt und am schmalen Desktop kompakt gehalten. Rechtsseiten und Styleguide angepasst. Fließhintergrund, drei Ovale, schräge Kursframes, Kontaktformen und dynamisches Header-Monogramm erhalten.
- Nicht funktioniert / offen: Die langen Behandlungstexte passen nicht sinnvoll in die Ovale; V2 zeigt die kompakte Auswahl, die Hauptseite weiterhin alle Erläuterungen. Ein erster Prüfablauf wartete auf unsichtbare, verzögert geladene Galerie-Quellbilder; den Prüfablauf zum expliziten Laden korrigiert, kein Website-Fehler. Anschließend sechs Startseiten-Konfigurationen (Chrome/WebKit × 375/900/1440) bestanden, keine JS-/Ladefehler oder horizontalen Überläufe, alle Bilder geladen; Hero-Dateien bytegleich. Geöffnete Kurs-/Kontaktpanels vermessen, Handy- und Desktop-Ansichten angesehen. Echte iPhone-Prüfung sowie fehlende E-Mail/Steuerangaben weiterhin offen. Kontakt-Rahmenminiatur im Styleguide anhand der neuen tatsächlichen Maße bei 1440 px aktualisiert (zusätzliche Kontaktzeile vergrößert den unteren Rahmen). Übrige Rahmenmaße erneut gemessen und bestätigt. 16 Unterseiten-Konfigurationen (Chrome/WebKit × Handy/Desktop × vier Seiten) bestanden; Workflow-Build mit 252 lokalen Verweisen ohne fehlendes Ziel.

### Codex, 03.12.2026: V2 mobil als eigene Formfamilie gestalten
- Versucht: Nach dem Inhaltsabgleich verlangt Lucas ausdrücklich eigene, vereinfachte mobile Kacheln statt vertikal gestapelter Desktop-Assets und alter Kreisformen. Referenz `02-equaliser-mobile.webp` aus design-examples für Gruppierung/Bedienhierarchie angesehen; vorhandene PM-Farben, Italiana und fließender Hintergrund bleiben maßgeblich.
- Funktioniert: Bestehende Dateien erweitert, keine neue Experiment-Seite. Gemeinsame kleine gerundete Diagonale (bis 24 px Schnitt, 10 px Radius) über die vorhandene Formgeometrie, Rahmen aus der tatsächlichen Kachelgröße. Zwei Nachweiskacheln, zweireihige Galerie, gemeinsame Über-mich-Karte, echte Behandlungs-Disclosures mit Plus/Minus und ARIA. Kursillustrationen als kleine Partner zum Titel, Text/CTA darunter; Gutscheine vergleichbar nebeneinander; lesbare Bewertungen; Kontakt in Faktenraster und Bildpaar. Permanente Buchungsleiste statt Kreis. Mobile Texte/Aktionen direkt sichtbar und ohne abgefangenen ersten Tipp; Hauptaktionen in bestehenden dunklen/hellen Farbrollen für höheren Kontrast. Desktop-Komposition und Hover bleiben ab 900 px erhalten.
- Nicht funktioniert / offen: Die alte Bewertungs-Clipmaske schnitt beim ersten Entwurf in den neuen Text; mobil entfernt. Eine zu breite Farbvererbung färbte auch Button-Schrift dunkel; eingegrenzt und dunkle mobile Aktionsflächen mit heller Schrift gesetzt. Acht Konfigurationen (Chrome/WebKit × 320/375/430/768 px) mit Touch-/Tastatur-Disclosures und ersten Link-Tipps bestanden; Resize nach Desktop und zurück ebenfalls. Der erste Hover-Resize-Test hatte den Mauszeiger schon über dem Ziel, deshalb den Eintritt beim Nachtest explizit ausgeführt. Menü, direkter Brauen-Anker und Fließhintergrund mit normaler Bewegung in beiden Engines geprüft. Alle zehn Gruppen der Desktop-Rahmenmaße bei 1440 px sind zum vorigen Stand exakt identisch; Resize entfernt die mobilen Rahmen wieder und stellt die Hover-Bedienung her. Vier finale Handy-Screenshots und JSON-Bericht gespeichert. Tatsächlicher Pages-Build mit 252 lokalen Verweisen ohne fehlendes Ziel bestanden. Echtes iPhone bleibt ungeprüft.
