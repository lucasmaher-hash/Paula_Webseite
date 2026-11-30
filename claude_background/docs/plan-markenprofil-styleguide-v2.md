---
erstellt: 2026-11-30
stand: umgesetzt 30.11.2026 (Styleguide, Markenprofil, design.md); danach auf Lucas’ Wunsch entrümpelt, Abschnitte Raster und Bildsprache gestrichen
---

# Plan: Markenprofil und Styleguide im Look von Ammers website v2

Ziel: `Ammers website v2/markenprofil.html` und `styleguide.html` behalten Layout und Gliederung (Lucas: „voll okay“), übernehmen aber Farben, Flächen und Bewegung der v2-Startseite. Diese Fassung geht an Ammer (live `https://paula-maher.de/v2/`).

## 1. Analyse: was v2 anders macht als die beiden Seiten

| Bereich | Markenprofil/Styleguide heute | v2-Startseite (`index.html`) | Quelle |
|---|---|---|---|
| Hintergrund | flaches Creme `#F6EDEA`, statisch | WebGL-Fließhintergrund: gefaltete Farbflächen, 14,6 s Loop; Abschnitte wechseln Braun/Pink und blenden in 0,9 s über | `js/service-variant.js` Z. 162–420 |
| Paletten | design.md-Hellwerte (Creme, Braun-Text `#745449`) | dunkel: Braun `#744334` · `#896b5d` · `#6f594d` · `#543327`, Akzent `#d4a8af`; Pink `#825558` · `#915f69` · `#8b656e` · `#754851`, Akzent `#d8c4ba` | `PALETTES` in `service-variant.js` |
| Textfarbe | Braun auf Creme | fast Weiß auf dunklem Grund (Titel, Intros, Eyebrows, Footer) | `service-panels.css` Z. 259 |
| Panels | gefüllte Creme-/Pink-Karten mit 1-px-Linie | Ruhe: transparent, 3-px-Rahmen in Fast-Weiß (`--hvc` = Fläche 35 % + Weiß), nur kurzer Titel mittig. Hover/Fokus/Tap: Partikel sammeln sich vom Zeiger aus zur vollen Fläche, Titel wandert an seinen Platz, Inhalt blendet ein | `.hv`, `pmParticleFill`, `pmFlip` |
| Abstände | eigene | `--frame-w:3px`, `--frame-space:12px` zwischen Rahmen, Seitenrand Desktop 13,25 vw, Abschnittsabstände +25 % | `service-panels.css` Z. 130, 202, 392 |
| Formen | Rechtecke mit Radien | Ovale (eine Ellipse 1,6:1 in drei Scheiben), Rechtecke mit abgeschnittener Ecke (Über mich, Bewertungen), gemeinsamer Eckradius `pmShape` | `service-variant.js` Z. 105, 472, 701, 728 |
| Bewegung | „Panel-Glow“, „Linie fährt aus“, Hover-Linie, fünf Looks, Monogramm schreibt sich | Zeiger-Spur verwirbelt den Hintergrund, Scroll-Wellen an Rahmenkanten, Partikel-Füllung, Titel-Reise, „Assemble & Drift“ (Lücken schließen sich beim Hereinscrollen, Spalten driften gegeneinander), Header fährt beim Runterscrollen ein, runder Buchungsbutton folgt der Abschnittsfarbe, Monogramm schreibt sich | `service-variant.js`, `main.js`, `logo-write.js` |
| Bilder | runde Ecken, Linie | ohne Linie; Galerie-Fotos mit fast weißem Rahmen, kippen auf Hover zu einem hellen Panel mit einem Wort | `service-variant.js` Z. 147 |

Bestätigte Mängel der jetzigen Seiten [geprüft am 30.11.]:
- `styleguide.html` lädt `js/service-tuner.js`, die Datei fehlt in v2 (404).
- Beide laden `style.css?v=71`, die Startseite `?v=82`; `service-panels.css?v=8` statt `?v=82`. Der Styleguide zeigt damit veraltete Bausteine.
- „Stand 21.10.2026“ / „Stand 19.10.2026“, Farbteil und Bewegungsteil beschreiben v1.

## 2. Vorgehen

Regel aus `Paula_Webseite/CLAUDE.md`: Grundsätzliches zuerst in `design.md`, dann die Seiten. Eine Änderung pro Schritt, jeder Schritt in `workflow.md`, danach Commit und Push.

1. **design.md angleichen** (`Gemeinsam/Marke/design.md`): Abschnitt „v2-Look“ mit Fließpaletten, Fast-Weiß-Rahmen, Textfarbe auf Dunkel, 3/12-px-Rahmenmaß, Formen, Bewegungsregeln. Alte Werte bleiben als Basis der Live-Seite stehen.
2. **Technische Basis**: beide Seiten laden dieselben CSS-Versionen wie `index.html` und `js/service-variant.js`. Die Skriptteile sind einzeln abgesichert (`if (!grid) return` usw.), Ovale/Bewertungen laufen dort also leer [vermutet, in Schritt 2 prüfen]. Den 404 auf `service-tuner.js` entfernen. Kein neues Skript, keine Kopie.
3. **Markenprofil** (klein, 9,6 KB, zuerst als Beispiel): Fließhintergrund, Markenkern-Panel als gefülltes v2-Panel, die drei Werte-Karten als `.hv`-Rahmen mit Titel in Ruhe und Partikel-Füllung, Listen-Panels im Rahmenstil, helle Schrift. Layout unverändert. **Lucas prüft, bevor es weitergeht.**
4. **Styleguide, Grundlook**: gleiche Behandlung für Hintergrund, Sidebar, Header-Buttons, Chips, Panels.
5. **Styleguide, Farben**: Fließpaletten Braun und Pink als Swatches (Basis, Ton 1–3, Akzent), Fast-Weiß-Rahmen, Text auf Dunkel; Farbkreis-Abstand neu berechnen; Hellwerte der Live-Seite als „Basis“ klein darunter.
6. **Styleguide, Bewegung**: alte Demos (Panel-Glow, fünf Looks, Linie fährt aus, alte Wortmarke) ersetzen durch Live-Demos: Fließhintergrund mit Zeiger-Spur, Partikel-Füllung, Titel-Reise, Assemble & Drift, Header/Buchungsbutton. Monogramm-Schreiben bleibt.
7. **Styleguide, Komponenten und Raster**: Rahmenpanel, Oval-Scheibe, Form mit abgeschnittener Ecke, Buttons/Chips im v2-Stil; Raster mit 3/12 px und 13,25 vw.
8. **Texte**: Stand-Datum auf 30.11.2026, Prinzip „Die Mitte“ um Fließen ergänzen. Fakten nur aus `prd.md`/`markenprofil.md`.
9. **Prüfen**: Chrome bei 375 px und 1440 px, Konsole ohne Fehler, reduzierte Bewegung, ohne WebGL (Fallback-Verlauf). Screenshots ansehen.
10. **Abschluss**: `workflow.md`-Eintrag, KURS.md-Log, Commit, Push. Danach die Kopie für Ammers Doku-Ordner (eigener Schritt).

## 3. Risiken

- WebGL-Hintergrund plus viele Partikel-Panels auf einer langen Seite (Styleguide 127 KB) kann am Handy ruckeln. Gegenmittel: Partikel nur für sichtbare Panels, sonst Fallback.
- Helle Schrift auf bewegtem Braun: Kontrast schwankt mit dem Hintergrund. Fließtext auf gefüllten Panels halten, nicht frei auf dem Hintergrund.
- Für Ammers Doku-Zip muss später Gambarino lokal liegen (Fontshare extern), Lizenz in design.md noch OFFEN.
- Zeit: Abgabe heute. Schnittlinie bei Zeitnot: Schritte 1–5 und 9–10, Bewegung (6) und Komponenten (7) reduziert.
