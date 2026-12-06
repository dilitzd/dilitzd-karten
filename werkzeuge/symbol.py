"""App-Symbol „Karten“ nach dem Designkonzept (Repository dilitzd/Designkonzept, Stand 06.12.2026): Fläche Pale Gray ohne Verlauf,
KARTEN in gesperrten Versalien (Manrope SemiBold, Charcoal), darunter Querstrich in Soft Mint.
Schreibt symbol-180.png, symbol-192.png, symbol-512.png ins Repository.
Aufruf: python3 werkzeuge/symbol.py   (Schrift werkzeuge/Manrope-SemiBold.ttf, OFL – aus @fontsource-variable/manrope 5.3.2,
Gewicht 600 mit fontTools festgelegt; danach VERSION in sw.js
und ?v= am apple-touch-icon erhöhen)"""
import os
from PIL import Image, ImageDraw, ImageFont

WURZEL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
SCHRIFT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Manrope-SemiBold.ttf")
PALE, CHARCOAL, MINT = (0xED, 0xEE, 0xF0), (0x2B, 0x2C, 0x2D), (0x87, 0xAF, 0x9F)

def symbol(g, T=1024):
    """Zeichnet groß (T px) und verkleinert – saubere Kanten."""
    im = Image.new("RGB", (T, T), PALE); d = ImageDraw.Draw(im)
    font = ImageFont.truetype(SCHRIFT, 150); abstand = 34; text = "KARTEN"
    breite = sum(d.textlength(c, font=font) for c in text) + abstand * (len(text) - 1)
    x = (T - breite) / 2; oben, unten = font.getbbox("K")[1], font.getbbox("K")[3]
    y = T * 0.46 - (unten - oben) / 2 - oben
    for c in text:
        d.text((x, y), c, font=font, fill=CHARCOAL); x += d.textlength(c, font=font) + abstand
    lang, dick, ys = 420, 18, T * 0.46 + (unten - oben) / 2 + 70
    d.rectangle([(T - lang) / 2, ys, (T + lang) / 2, ys + dick], fill=MINT)
    return im.resize((g, g), Image.LANCZOS)

for g in (180, 192, 512):
    symbol(g).save(os.path.join(WURZEL, "symbol-%d.png" % g))
print("ok")
