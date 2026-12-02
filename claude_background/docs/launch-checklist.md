# PM Beauty: Veröffentlichung · 02.12.2026

Aktuell nach Lucas’ späterer Entscheidung: **zwei aktive Fassungen**, offizielle Hauptseite unter `/` (v1-Look ohne animierte Konturen, mit Paulas Inhalten) und Ammers Kursversion unter `/v2/`. V1 ist auf Lucas’ Wunsch vollständig gelöscht; alte HTML-Links leiten auf die Hauptseite um. Neuester Prüfbericht: [qa-two-sites-2026-12-02.json](qa-two-sites-2026-12-02.json). Die Dreifach-Prüfung unten dokumentiert den vorangegangenen Stand.

Statische HTML/CSS/JavaScript-Website auf GitHub Pages mit bestehender Domain paula-maher.de. Kein Backend, kein eigenes Kundenkonto und keine neue Hosting-Einrichtung erforderlich. 🤖 = Agent · 🧑 = Lucas/Paula · 🤝 = gemeinsam. Restdauer nach Paulas Antworten: ungefähr 15–25 Minuten.

- [x] 🤝 **Offizielle Fassung festlegen, 1 Minute.** Lucas: Die aktuelle Hauptwebsite unter `/` bleibt offiziell; die neuen Inhalte werden auch dort eingearbeitet und v1 aktualisiert. V2 bleibt die Kursfassung. **Erkennbar daran:** Das bestehende Pages-Deployment liefert weiterhin `/`, `/v1/` und `/v2/` aus.
- [x] 🤖 **Paulas Inhalte und Bildquellen einbauen, erledigt.** Hauptseite und v1 enthalten die bestätigten neuen Texte, Bilder, Kontaktdaten und vier Behandlungsgruppen. Das Hero-JPEG ist byteidentisch mit der Vorlage. **Erkennbar daran:** Adresse Sternstr. 17 und die neuen Gruppen erscheinen in beiden Fassungen.
- [x] 🤖 **Technischen Browsercheck abschließen, erledigt.** Chrome bei 375/900/1440 px, WebKit (Safari-Engine) bei 375/1440 px; Menüs, aufgeklappte Inhalte, Bilder, Buchungslinks, interne Ziele und Rechtsseiten prüfen. **Prompt:** „Prüfe alle drei Fassungen auf Lade-/JS-Fehler, seitliches Scrollen, Tastatur-/Touch-Bedienung und funktionierende Buchungswege; behebe konkrete Fehler und dokumentiere die geprüften Grenzen.“ **Erkennbar daran:** QA-Bericht ohne offene technische Fehler in den geprüften Abläufen.
- [ ] 🧑 **Fehlende Angaben bei Paula erfragen, Antwortzeit offen.** Öffentliche Kontakt-E-Mail sowie Steuerstatus bzw. tatsächlich vorhandene USt-ID. Lucas hat diese Rückfrage ausdrücklich zum Merken beauftragt; sie steht auch in der Obsidian-Notiz „Designfabrik“. **Erkennbar daran:** Es liegen bestätigte Angaben statt Vermutungen vor.
- [ ] 🤝 **Rechtstexte vervollständigen, ca. 10 Minuten nach Antwort.** E-Mail und zutreffende Unternehmensangaben einsetzen; noch offene Angaben zu Aufsicht/Beruf nur anhand von Paulas tatsächlicher Situation klären. Der tatsächliche Hoster ist aus dem Deployment bekannt und wurde eingetragen; der veraltete OS-Plattform-Verweis wurde entfernt. **Prompt:** „Trage die von Paula bestätigten Angaben in Impressum und Datenschutz ein, entferne nur nachweislich unzutreffende Vorlagenabschnitte und prüfe alle Kontaktlinks.“ **Erkennbar daran:** Keine offenen AUSFÜLLEN-Felder in den veröffentlichten Rechtstexten. Eine technische Prüfung bestätigt keine pauschale rechtliche Vollständigkeit.
- [x] 🤖 **Änderungen ausliefern, erledigt.** Laufzeit-Revision `dba92f4` auf main committet und gepusht; das vorhandene GitHub-Pages-Deployment wird dadurch automatisch angestoßen. Nicht auf den Abschluss warten, solange Lucas dies nicht ausdrücklich verlangt. **Prompt:** „Committe die geprüften Änderungen auf main und pushe sie; melde ehrlich gepusht/Deployment angestoßen.“ **Erkennbar daran:** Push bestätigt; Veröffentlichung erst bei einer späteren bestätigten Live-Prüfung als erfolgt bezeichnen.
- [ ] 🧑 **Auf einem echten iPhone prüfen, ca. 5 Minuten.** paula-maher.de in Safari öffnen, eine Behandlung lesen und bis zur Beautinda-Buchungsseite wechseln. Keine Buchung oder Zahlung zum Test auslösen. **Erkennbar daran:** Inhalt, Menü und Buchungsübergang funktionieren auf Paulas tatsächlichem Gerät.

Bereits überprüfte technische Fakten / Quellen:
- Deployment und Domain: `.github/workflows/pages.yml`, `Paula's website/CNAME`.
- GitHub Pages protokolliert IP-Adressen zu Sicherheitszwecken: [GitHub Pages-Dokumentation](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages#data-collection).
- Anbieteradresse und Datenverarbeitung: [GitHub-Datenschutzerklärung](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement).
- Die EU-OS-Plattform wurde eingestellt; deshalb wurde der veraltete Link entfernt: [EU-Kommission](https://consumer-redress.ec.europa.eu/site-relocation_en).

## Technischer Prüfstand

- 15 Startseiten-Konfigurationen: Chrome 375/900/1440 px, WebKit 375/1440 px, jeweils alle drei Fassungen; 260 Einzelprüfungen.
- 24 Unterseiten-Konfigurationen: Impressum, Datenschutz, Styleguide und Markenprofil in beiden Engines und allen drei Fassungen. Die gefundenen Styleguide-Überläufe wurden korrigiert und gezielt nachgeprüft.
- Zusätzliche Touch-/Hover-/Escape- und Reduced-Motion-Prüfungen bestanden. V2-Hero mobil nun im vorhandenen hellen Vordergrundton.
- 389 lokale Verweise im nachgebauten GitHub-Pages-Dateistand ohne fehlendes Ziel. Beautinda-Buchungsseite und alle drei bestehenden öffentlichen Adressen liefern HTTP 200; keine echte Buchung ausgelöst.
- Alle 27 längeren Behandlungs-Absätze aus Paulas Text in Hauptseite und v1 enthalten. Hero-JPEGs stimmen bytegenau mit ihrer Vorlage überein.
- Lokale Desktop-Scrollstichprobe: Median etwa 16,7 ms pro Frame (rund 60 Bilder/s), kein Frame über 100 ms. Das ist eine Stichprobe auf diesem Mac, keine Garantie für jedes Kundengerät.
- Prüfbericht: [qa-2026-12-02.json](qa-2026-12-02.json). Sechs finale Ansichten: Ordner `qa-2026-12-02/`.

Offen bleiben Paulas E-Mail und die zutreffenden Unternehmens-/Steuerangaben sowie die abschließende Prüfung auf einem echten iPhone. Die veröffentlichte Erreichbarkeit der bisherigen Seiten ist bestätigt; die neue Laufzeit-Revision ist gepusht, der Abschluss ihres Deployments wurde nicht abgewartet.
