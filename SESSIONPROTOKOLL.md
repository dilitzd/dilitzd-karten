# Sessionprotokoll – Karten

Zweck: Kontext für neue Chats. Zu Beginn sagen: „Lies `SESSIONPROTOKOLL.md` im Repository dilitzd/dilitzd-karten und arbeite dort weiter.“
Neue Sitzungen tragen oben im Abschnitt „Verlauf“ ein (neueste zuerst). Regeln und Aufbau: `CLAUDE.md`, Funktionen: `README.md`.

## 1. Stand (v2.3.1)
- Web-App für Kunden- und Mitgliedskarten, veröffentlicht über GitHub Pages: https://dilitzd.github.io/dilitzd-karten/ (Repository öffentlich, enthält keine Karten).
- Am iPhone über Safari → „Zum Home-Bildschirm“ als Web-App installiert (von Matthias bestätigt).
- Funktionen: Farbe je Karte, „+“-Formular mit Vorschau (EAN-13, Code 128, QR-Code, nur Nummer), Karte aus Foto (zxing-wasm lokal in `lib/`), große Ansicht zum Scannen, Liste einfügen/kopieren, offline nutzbar.
- Gestaltung nach Designkonzept (Repository `dilitzd/Designkonzept`, Stand 6.12.2026): hell/dunkel nach System, Akzent Mint, Fehler Aprikot; App-Schrift Systemschrift, App-Symbol mit Manrope.
- Karten liegen nur im iPhone (`localStorage`). Sicherung: „⋯“ → „Liste kopieren“ → in Notizen.

## 2. Offene Punkte
- **Neues Symbol (Manrope) am iPhone:** Symbol vom Home-Bildschirm löschen und neu hinzufügen – vorher Liste kopieren.
- **v2.2.0/v2.3.0 am iPhone prüfen:** Hell/Dunkel, Statusleiste im Home-Bildschirm-Modus, neues Symbol (altes Symbol löschen und neu hinzufügen – vorher Liste kopieren!).
- Farbvorgaben der Karten enthalten noch alte Töne (Sand, Hellblau, Grün, Fast-Schwarz) – als Geschäftsfarben belassen; bei Bedarf entfernen.
- **Am iPhone testen:** Start ohne Netz (Flugmodus); Scan an der Kasse (EAN-13, z. B. Supermarkt) und QR bei Kontrolle; „Aus Foto lesen“ mit echten Fotos (auch HEIC) – stimmen Code und Farbvorschlag?
- Prüfen, ob die Karten nach Löschen/Neuanlegen des Home-Bildschirm-Symbols erhalten bleiben (nicht sicher bekannt) – vorher Liste kopieren.
- Altes Scriptable-Skript/Widget „Karten“ am iPhone von Hand löschen (Matthias).

## 3. Verlauf
### 2026-12-06
- **v2.3.0:** Designkonzept Stand 06.12.2026 übernommen („Karten mit neuem Design aktualisieren“). Einzige Änderung für Karten: Schrift Manrope statt Systemschrift, lokal in `fonts/`. Akzent bleibt Mint (kein Ort). App-Symbol unverändert.
- **v2.3.1:** Matthias: „Ich meine nur Icon.“ → App-Schrift zurück auf Systemschrift, `fonts/` entfernt; nur das App-Symbol auf Manrope umgestellt.

### 2026-12-05
- **v2.2.0:** Umstellung auf das neue Designkonzept (Grau, hell/dunkel, Mint, Aprikot), Wunsch Matthias „überall, strikt“. Schrift bleibt Systemschrift; Geschäftsfarben und Code schwarz auf Weiß bleiben.

### 2026-11-17 (Start des Repositorys)
- **v2.0.0:** App aus `Widgets` (`web/karten`, v1.25.0) hierher umgezogen. Wunsch Matthias: kein Hell/Dunkel, sondern Farbe je Geschäft; „+“-Knopf mit Eingabefeldern für Strichcodes und QR-Codes. Umgesetzt: 12 Farbvorgaben + Farbrad, Schrift passt sich der Kartenfarbe an, Code immer dunkel auf Weiß, Art wird beim Tippen vorgeschlagen, Live-Vorschau. In `Widgets` alles zu Karten entfernt (v1.30.0).
- `CLAUDE.md` angelegt.
- **Veröffentlichung:** Pages ging zunächst nicht (privates Repository braucht bezahltes Abo) → Matthias hat das Repository öffentlich gestellt und Pages (`main`, `/ (root)`) eingeschaltet. Läuft, am iPhone bestätigt. Alternative „als Claude-Artifact“ besprochen und verworfen (braucht Netz/Anmeldung, Daten sicherer nur im Gerät).
- **v2.1.0:** Karte aus Foto – Code und Art automatisch, Farbe aus der Bildmitte vorgeschlagen, Name von Hand. Bibliothek zxing-wasm 3.1.6 (MIT) lokal in `lib/`, von Matthias freigegeben. Geprüft mit nachgestellten Fotos (schräg, unscharf): EAN-13, QR, Code 128 richtig.
- **v2.1.1:** App-Symbol neu: Schriftzug KARTEN mit Querstrich in Sand (statt Strichcode) – von Matthias bestätigt.
