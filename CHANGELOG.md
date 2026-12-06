# Changelog

## v2.3.1 – 06.12.2026
- Korrektur zu v2.3.0 (Wunsch Matthias: „nur das Symbol“): **App-Schrift wieder Systemschrift**, `fonts/` entfernt. Stattdessen **App-Symbol** nach Designkonzept 06.12.2026: KARTEN jetzt in **Manrope** halbfett (bisher Inter), sonst gleich (Pale Gray, Charcoal, Querstrich Mint). Schrift für den Generator: `werkzeuge/Manrope-SemiBold.ttf` (OFL).
- `sw.js` karten-7, Symbol `?v=4`. Geprüft: `tests/browser.js` ohne Fehler. Am iPhone: neues Symbol erscheint erst nach Löschen und Neuanlegen auf dem Home-Bildschirm (vorher Liste kopieren!).

## v2.3.0 – 06.12.2026
- **Designkonzept Stand 06.12.2026** (jetzt eigenes Repository `dilitzd/Designkonzept`): Schrift **Manrope** statt Systemschrift, auch für Nummern unter den Codes (Ziffern gleich breit). Farben, Akzent (Standard Soft Mint) und Aprikot unverändert.
- Manrope (SIL Open Font License) lokal in `fonts/` (ca. 40 KB), im Offline-Speicher enthalten (`sw.js` karten-6). Kein Laden aus dem Netz.
- Geprüft: `tests/browser.js` ohne Fehler, Manrope geladen, zxing liest EAN-13, QR und Code 128 in Liste und großer Ansicht. Am iPhone noch ungetestet.

## v2.2.0 – 05.12.2026
- **Neues Designkonzept** (`dilitzd/Widgets` → `design/Designkonzept.md`): Grau als Hauptfarbe, keine Verläufe, keine Beige-/Brauntöne. Oberfläche jetzt **hell und dunkel** nach Systemeinstellung (bisher fest dunkel; Entscheidung Matthias 5.12.2026). Schrift bleibt Systemschrift.
- Akzent Soft Mint `#87AF9F` („+“, Speichern, Auswahl; Text darauf Charcoal). Fehler als Aprikot-Fläche mit „⚠“ statt Pastellrot.
- Karten flach in der Geschäftsfarbe (ohne Verlauf), Rundung 20. Karten ohne Farbe: Stone Gray `#BDBEBF` statt `#4A4A4A`. Code bleibt dunkel auf Weiß.
- App-Symbol neu: Pale Gray, KARTEN in Charcoal, Querstrich Mint. `sw.js` karten-5.
- Geprüft: `tests/browser.js` ohne Fehler, zxing liest alle Codes, `codes.js | codes.py` ok. Am iPhone noch ungetestet (Dunkelmodus, Statusleiste, Scan an der Kasse).

## v2.1.1 – 17.11.2026
- **App-Symbol neu:** Schriftzug KARTEN in gesperrten Versalien (weiß) mit Querstrich in Sand auf Grauverlauf – wie die Profilbilder, ohne Strichcode. Generator `werkzeuge/symbol.py`.

## v2.1.0 – 17.11.2026
- **Neu: Karte aus Foto.** Knopf „Aus Foto lesen“ im Formular und Menüpunkt „+ Karte aus Foto“: Foto aufnehmen oder wählen → Code und Art automatisch (EAN-13, UPC-A → EAN-13, Code 128, QR; andere als Nummer mit Hinweis), Farbe aus der Bildmitte vorgeschlagen (häufigster kräftiger Farbton, sonst Schwarz/Grau). Name trägt man selbst ein.
- Lese-Bibliothek zxing-wasm 3.1.6 (MIT) lokal in `lib/` (ca. 1 MB), lädt erst beim ersten Foto, im Offline-Speicher enthalten (`sw.js` karten-3). Kein Online-Dienst, Foto wird nicht gespeichert.
- Prüfung: nachgestellte Fotos (schräg, unscharf, JPEG) – EAN-13, QR (mit Umlauten) und Code 128 richtig erkannt, Farben passend, Foto ohne Code mit Hinweis; bisherige Tests weiter ohne Fehler. Am iPhone noch ungetestet (echte Fotos, HEIC).

## v2.0.0 – 17.11.2026
- Umzug aus dem Repository `Widgets` (dort `web/karten`, v1.25.0) in eigenes Repository für GitHub Pages.
- **Farben je Karte** (Geschäft/Verein) statt Hell-/Dunkelmodus; feste dunkle Seite im Grauverlauf; Schrift auf der Karte passt sich der Farbe an.
- **„+“-Knopf** oben rechts: Formular mit Name, Farbe (12 Vorgaben + Farbrad), Art als Knöpfe (EAN-13, Code 128, QR-Code, nur Nummer), Code, Nummer, Beschreibung und Live-Vorschau; Art wird beim Tippen vorgeschlagen.
- Code immer dunkel auf weißem Feld (Liste und große Ansicht); große Ansicht mit Band in der Kartenfarbe.
- Liste (JSON) mit neuem Feld `farbe`; alte Listen ohne Farbe bleiben gültig (Grau).
- Prüfung: Playwright (iPhone 14) ohne Fehler, Daten bleiben nach Neuladen, falsche EAN-Prüfziffer wird abgelehnt; zxing liest EAN-13, QR und Code 128 aus Liste und großer Ansicht.
