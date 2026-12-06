# CLAUDE.md – Karten

Web-App „Karten“ von Matthias Dilitz: Kunden- und Mitgliedskarten (EAN-13, Code 128, QR-Code, nur Nummer) für den Home-Bildschirm des iPhones, ohne Netz nutzbar. Ausgelagert aus dem Repository `dilitzd/Widgets` (dort bis v1.25.0 unter `web/karten`, entfernt in v1.30.0).

## Zuerst
1. `SESSIONPROTOKOLL.md` lesen (Stand, offene Punkte, Verlauf), dann `README.md` und `CHANGELOG.md`.
2. Gestaltung: Designkonzept im Repository `dilitzd/Designkonzept` (`README.md`, CSS in `tokens.css`), mit den Ausnahmen unten. Karten gehört zu keinem Ort → Akzent Standard Soft Mint.

## Wie ich arbeiten will
- Deutsch, kurz, gezielt, einfache Sprache; Fachbegriffe wo nötig. **Keine Fakten erfinden** – Unklares offen sagen.
- Ich lese oft am iPhone: Ergebnis zuerst, Vorschau als Bild.
- Vor größeren Umbauten kurz nachfragen; kleine Korrekturen direkt umsetzen.

## Feste Regeln
- **Hell und dunkel nach Systemeinstellung** (`prefers-color-scheme`, Farben als CSS-Variablen aus dem Designkonzept). Seite Pale Gray `#EDEEF0` (dunkel `#353636`), Dialoge Snow White, Text Charcoal `#2B2C2D` / Nebentext `#696A6B` (dunkel `#FAFBFC` / `#BCBDBE`), keine Verläufe. Akzent Soft Mint `#87AF9F` („+“-Knopf, Auswahl; Text/Symbol darauf Charcoal), Mint nie als Textfarbe. Fehler: Aprikot-Fläche `#EDC9AD` mit Charcoal-Text und „⚠“. Schrift Manrope, lokal in `fonts/` (OFL, nie von einem CDN). Die große Ansicht bleibt immer hell (Weiß, für Kassenscanner).
- **Jede Karte in der Farbe ihres Geschäfts/Vereins** (Feld `farbe`, `#RRGGBB`; fehlt sie: Stone Gray `#BDBEBF`). Schrift auf der Karte automatisch Charcoal/Snow White (`textFarbe()`). Karten ohne Verlauf.
- **Code immer dunkel (`#111111`) auf Weiß** – in Liste und großer Ansicht, sonst lesen Kassenscanner nicht. Nie umgekehrt (hell auf dunkel).
- Keine Logos oder Markenzeichen von Geschäften nachbauen – nur Name und frei gewählte Farbe.
- **Datenschutz:** Karten liegen nur im Gerät (`localStorage`, Schlüssel `karten-v1`). Nie echte Kartennummern in Code, Tests, Commits oder Chat-Ausgaben ablegen; Tests nur mit Testdaten.
- Keine externen Bibliotheken oder Online-Dienste ohne Rückfrage – Codes erzeugt `codes.js` lokal, die App muss offline laufen. Freigegeben (17.11.2026): zxing-wasm in `lib/` zum Lesen von Codes aus Fotos, lokal abgelegt, nie von einem CDN laden.
- Format der Liste (JSON) abwärtskompatibel halten: `name`, `format` (`ean13`/`code128`/`qr`/`nummer`), `code`, `nummer`, `beschreibung`, `farbe`.

## Aufbau
| Datei | Inhalt |
|---|---|
| `index.html` | App: Liste, Formular („+“), große Ansicht, Menü (Liste einfügen/kopieren) |
| `codes.js` | Code-Erzeuger EAN-13, Code 128, QR |
| `fonts/` | Schrift Manrope (OFL), unverändert aus npm – siehe `fonts/LIESMICH.txt` |
| `lib/` | zxing-wasm (Lesen aus Fotos), unverändert aus npm – siehe `lib/LIESMICH.txt` |
| `sw.js` | Offline-Speicher – **bei jeder Änderung `VERSION` erhöhen** |
| `manifest.webmanifest`, `symbol-*.png` | Name und Symbol für den Home-Bildschirm – Symbol: KARTEN in Charcoal auf Pale Gray + Querstrich Soft Mint, erzeugt `werkzeuge/symbol.py` |
| `tests/` | `browser.js` (Playwright, iPhone 14), `codes.js` + `codes.py` (zxing liest Codes zurück) |

## Prüfen vor Auslieferung
- `python3 -m http.server 8799 &` im Repository-Ordner, dann `node tests/browser.js <ausgabeordner>` – keine Fehler, Daten bleiben nach Neuladen.
- Codes in den Bildern mit zxing-cpp lesen (`pip install zxing-cpp`); bei Änderungen an `codes.js`: `node tests/codes.js | python3 tests/codes.py` – alles „ok“.
- Vorschau (Liste, Formular, große Ansicht) als Bild an Matthias schicken.
- Echter Test (Home-Bildschirm, Scan an der Kasse) nur am iPhone möglich – Ungetestetes in `CHANGELOG.md` bzw. im Abschluss offen nennen.

## Abschluss jeder Änderung
1. Datei(en) ändern, Kopfkommentar in `index.html` aktuell halten, `VERSION` in `sw.js` erhöhen.
2. `CHANGELOG.md`: neuer Eintrag oben (`## vX.Y.Z – Datum`), Minor = neue Funktion, Patch = Korrektur.
3. `README.md` bei neuen Funktionen/Dateien anpassen.
4. `SESSIONPROTOKOLL.md`: Stand, offene Punkte und Verlauf aktualisieren.
5. Commit und Push **direkt auf `main`** (GitHub Pages veröffentlicht von dort). `main` muss immer lauffähig sein. Nie `--force`; bei abgelehntem Push erst `git pull --rebase origin main`.

## Veröffentlichung
Läuft seit 17.11.2026 über GitHub Pages (`main`, `/ (root)`): https://dilitzd.github.io/dilitzd-karten/ – Repository dafür öffentlich (nur Code, keine Karten). Jeder Push auf `main` ist nach 1–2 Minuten live; am iPhone holt die App die neue Fassung beim nächsten Start mit Netz.
