# Seitenplan: PM Beauty Website

Stand 31.10.2026. Nachträglicher Abgleich der gebauten Seite (`Paula's website/index.html`) mit dem Briefing, kein vorab durchlaufener Planungsschritt. Ersetzt die von Ammers Prompt vorgeschlagene `skizze.jpg` durch eine Textskizze.

## Modell

Onepager, Handy zuerst (375 px). Menü springt per Anker zu den Abschnitten. Zusätzlich `impressum.html` und `datenschutz.html`.

## Reihenfolge und Weg zur Buchung

```
┌ Header (sticky): Logo · Studio · Behandlungen ▾ · Schulungen · Gutscheine · [Termin buchen]
│
├ 1 Hero ............ Paula, Leitsatz, [Termin buchen] ─────────────────┐
├ 2 Auszeichnungen .. Lorbeer: 5,0 ★, Bewertungen                      │
├ 3 Ergebnisse ...... Nahaufnahmen aus dem Studio                      │
├ 4 Studio (#studio) Über Paula                                        │
├ 5 Behandlungen (#behandlungen)                                       │
│     fünf Kategorien als Akkordeon: Maniküre · Permanent Make-up ·    │
│     Gesicht & Körper · Wimpern · Augenbrauen                         │
│     jede Kategorie: Behandlungen mit Dauer, [Preise & Termin] ─────────────────┤
├ 6 Schulungen (#schulungen)  Korean Lash- & Browlift, Anfrage         │
├ 7 Gutscheine (#gutscheine)  Betragsstufen, [Kaufen]                  │
├ 8 Bewertungen (#bewertungen)                                         │
├ 9 Kontakt (#kontakt) Adresse, Öffnungszeiten, Karte, [Termin buchen] ┤
└ Footer: Instagram · Impressum · Datenschutz                          ▼
                                                    Beautinda (Buchungsseite)
```

Behandlung finden: Menü → Kategorie (1 Klick, öffnet das Akkordeon) → „Preise & Termin“ der Kategorie (2. Klick). Das erfüllt das Briefing-Kriterium „höchstens zwei Klicks“, getestet ist es noch nicht auf einem echten Handy.

## Wiederkehrende Komponenten

Eyebrow-Label · Akkordeon-Zeile · Pillen-Button (Hauptbutton braun, Zweitbutton soft) · Panel mit 1-px-Rahmen · Lorbeer · Mono-Label. Regeln in `kurs/Marke/design.md`.

## Abgleich mit dem Briefing

| Briefing | Seite | Stand |
|---|---|---|
| Hero mit Paula und Terminbutton | Abschnitt 1 | vorhanden |
| Fünf Behandlungskategorien | Abschnitt 5 | vorhanden |
| Über Paula & Studio | Abschnitt 4 | vorhanden |
| Schulungen | Abschnitt 6 | vorhanden |
| Gutscheine | Abschnitt 7 | vorhanden, **Kaufen-Buttons führen auf `PLATZHALTER`-Links** |
| Bewertungen | Abschnitt 8 | vorhanden |
| Kontakt | Abschnitt 9 | vorhanden |
| Keine Behandlungspreise | – | eingehalten (Gutschein-Beträge erlaubt) |
| Keine Dopplungen | Abschnitte 2 und 8 zeigen beide Bewertungen | **zu prüfen**: Auszeichnungen und Bewertungen sind teils dasselbe Thema |

## Offen

- Gutschein-Kaufweg: echte Stripe-Links von Paula oder ein Anfrageweg (z. B. Instagram-Nachricht).
- Impressum und Datenschutz: offene Felder, Angaben von Paula nötig.
- Test auf echtem Handy, Zielgruppenannahmen von Paula bestätigen lassen.

## Typografie v1, 02.12.2026

`Ammers website v1/`: Überschriften und große Zahlen in Italiana Regular 400, gemäß dem von Lucas bestätigten Schriftbeispiel. Reihenfolge, Komponenten und Buchungswege bleiben wie beschrieben. Details in `kurs/Marke/design.md`, Abschnitt „v1-Typografie“.

## Inhaltsupdate v1, 02.12.2026

Nur `Ammers website v1/`, nach Paulas Text und Lucas’ Chat-Screenshots:
- Header: Schriftzug PM BEAUTY; Hero: „The art of skin & beauty.“ mit unverändertem Paula-Porträt und drei Aktionen (Schulungen, Buchung, Instagram; Buchung mittig, alle drei braun).
- Nachweise: zwei längliche Kacheln, über 50 5-Sterne-Bewertungen und fünf Jahre Erfahrung. Weiterbildungs-Kachel und zusätzliche Erfahrungszeile im Studio entfallen.
- Galerie und Über-mich-Foto mit den neuen Vorlagen besetzt; noch fehlende Studio-/Schulungsbilder bleiben wie bisher.
- Behandlungen: Gesichtsbehandlungen → Wimpern & Augenbrauen → Nägel → Permanent Make-up. Vier aufklappbare Texte mit Bildern, ein gemeinsamer Buchungsbutton darunter. Keine Behandlungspreise.
- Bestehende echten Bewertungszitate übernommen; Anzahl nach Paula auf „über 50“ angehoben.
- Kontakt in Studio, Kontaktbereich und Rechtsseiten: Sternstr. 17, 80538 München; Telefon 0176 56844767; Termine Mo–Fr 10–20 Uhr, Sa/So Schulungen.

Die übrige Abschnittsreihenfolge bleibt bestehen. Nach Lucas’ anschließender Entscheidung gelten die neuen Inhalte und vier Kategorien auch für die offizielle Hauptwebsite unter `/`; ihre bestehende Gambarino-Typografie bleibt. Die frühere Fünfer-Kategorisierung oben ist seit diesem Update historisch.

## Zwei aktive Auftritte, 02.12.2026

- `/`: aktuelle Paula-Website mit dem v1-Layout, Italiana, PM-BEAUTY-Schriftzug im Header und Footer, neuen Hochformat-Schulungsstillleben und ohne animierte Konturen. Paulas bestätigte Inhalte bleiben maßgeblich; keine Titel-Vorschaubilder, Fotos nur im geöffneten Behandlungspanel.
- `/v2/`: Ammers Kursversion mit fließendem Hintergrund und schrägen Frames, Footer ebenfalls PM BEAUTY.
- V1 ist archiviert. `/v1/` und seine alten HTML-Unterseiten leiten auf die entsprechende Seite des offiziellen Auftritts um; keine dritte aktive Hauptseite. Alte Datei-Links bleiben kompatibel.

Ältere Versionsvergleiche und Fünfer-Kategorien oben sind historisch. Die vorhandene Abschnittsreihenfolge bleibt erhalten.

02.12.2026, Abstandsfeinschliff Hauptwebsite: Behandlungen unten 48 px, direkt folgende Schulungen oben 72 px; gemeinsamer Buchungsbutton bleibt unter den vier Kategorien.

02.12.2026, endgültige Bereinigung auf Lucas’ Wunsch: `Ammers website v1/` vollständig gelöscht, kein Quellenarchiv im Projekt mehr. Nur Paula und V2 bleiben als Website-Ordner. V1-HTML-Weiterleitungen werden ohne V1-Quelldateien erzeugt.

## V2-Inhaltsabgleich, 03.12.2026

Die bisherige V2-Abschnittsreihenfolge und Rahmen-Komposition bleiben. Übernommen werden Italiana, Hero mit unverändertem Originalfoto und separater Ergänzung, aktuelle Texte und drei Hero-Buttons, zwei Nachweise statt der Weiterbildungskachel, acht echte Galerie-Fotos, neues Über-mich-Foto, Sternstr. 17/Telefon/Schulungszeiten, aktuelle Behandlungsnamen in drei Ovalen und der gemeinsame Buchungsbutton darunter. Rechtsseiten und Styleguide führen dieselben Fakten. Die langen Behandlungserläuterungen bleiben auf der offiziellen Seite; in V2 bleibt die kompakte Auswahl.

## V2: eigene mobile Komposition, 03.12.2026

Unter 900 px eigene Kachellogik statt gestapelter Desktop-Silhouetten: zwei kleine Nachweiskacheln, zweireihige Wischgalerie, Porträt und Text in einer gemeinsamen Über-mich-Karte, drei kompakte Behandlungs-Disclosures mit echten Buttons. Schulungen kombinieren eine kleine Illustration neben dem Titel mit direkt sichtbarem Text und Aktion darunter. Gutscheinbeträge nebeneinander, individuelle Anfrage darunter. Bewertungen ohne komplexe Masken als lesbare Karten; Kontakt mit zweispaltigen Fakten und zwei kleinen Raumdetails. Buchungsaktion als schmale Leiste statt rundem Schwebeknopf. Inhalte und Buttons erfordern auf Touch keinen vorgeschalteten Öffnungstipp. Desktop ab 900 px unverändert, drei Ovale und schräge Frames bleiben dort.
