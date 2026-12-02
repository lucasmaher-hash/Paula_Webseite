# Paula-Bilder, 02.12.2026 · Codex / Imagegen

Quellen: zehn von Lucas bereitgestellte WhatsApp-Bilddateien aus Downloads, Zuordnung und native Pixelmaße in `sources.json`. Webdateien: `Ammers website v1/images/paula-2026-12/` und `Paula's website/images/paula-2026-12/`.

## Unverändertes Hero-Original

`paula-hero-original.jpeg` ist eine bytegenaue Kopie von `WhatsApp Image 2026-12-01 at 10.59.32.jpeg` (1086 × 1448 px).

SHA-256: `860c057b469881b1ae7016af0f171070442a74c479fa017d29679f180beb4625`.

Es wird auf der Website als eigene Bilddatei geladen, mobil vollständig 3:4, am Desktop rechts vollständig und proportional. Kein KI-Render, Filter, Farbüberzug oder Maskieren des Originalfotos.

## Endgültige Hintergrund-Ergänzung

Werkzeug: eingebautes Imagegen, Edit-Modus. Eingabe: eine 2686 × 1448 px große PNG-Leinwand, links 1600 px transparent, rechts das unveränderte Original-JPEG ohne Skalierung. Der erzeugte Porträtbereich wird vollständig verworfen. Nur die vorher transparente linke Ergänzung wird ausgeschnitten und gespeichert. Original-JPEG und Ergänzung bleiben getrennte Dateien.

Finaler Prompt:

> OUTPAINT THE TRANSPARENT AREA ONLY. Input canvas is 2686x1448 pixels. The RIGHTMOST 1086x1448 rectangle is an EXISTING PROTECTED ORIGINAL PHOTOGRAPH; all its pixels, their location, size, colors and texture must stay EXACTLY fixed and must not be redrawn. The LEFTMOST 1600x1448 rectangle is transparent and is the ONLY editable region. Fill the transparent LEFT rectangle by seamlessly continuing the real beige wall with soft sunlight and window shadows from the source boundary. Match the exact lighting/color at the original left edge of the photograph. Where hair and the blazer are cut by that edge at the bottom, continue those cut-off edge details only inside the transparent area. Do not mirror the woman or her hair. Do not add horizontal wall rails, molding, lines, objects, another person, text or new decorative elements. Do not move or scale or retouch anything in the protected original rectangle. This is pixel-preserving canvas extension, never a new portrait. Maintain the input canvas ratio and exact original image placement. Deliver highest possible resolution. Only the previously transparent part should be synthesized.

Ausgabe von Imagegen: 2031 × 774 px. Genutzt wird ausschließlich der linke Ausschnitt (1210 × 774 px), **ohne Porträt**. Ein 36 px schmaler Farbangleich am rechten Rand findet nur in dieser Ergänzung statt, niemals im Original. Keine Spiegelung. PNG-Master: `hero-background-extension-v1.png`; Webdatei: `hero-background-extension.webp`. Die Darstellung streckt nur den Hintergrund passend zur jeweiligen freien Fläche, nicht Paulas Foto.

## Verworfene Ansätze

1. Outpainting nur mit dem ungepolsterten Porträt als Referenz: Das Werkzeug änderte auch das Porträt und fügte eine waagerechte Wandleiste hinzu. Von Lucas abgelehnt.
2. Lokales Entfernen der Wandleiste: Linie entfernt, Porträt war weiterhin nicht pixelidentisch. Nicht als Hero verwendet.
3. Breiter zeilenweiser Farbabgleich / gespiegelter Übergang innerhalb der Erweiterung: sichtbare Streifen bzw. doppelte Haarstrukturen, verworfen.

Die endgültige Architektur sichert die Originaltreue unabhängig vom Modell: Originaldatei unverändert laden, ausschließlich zusätzliche Hintergrundpixel separat verwenden.
