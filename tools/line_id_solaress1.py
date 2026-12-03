# -*- coding: utf-8 -*-
"""3 Dec 2026: Kris changed the site's LINE contact from the LINE Official Account @441hmruu to the LINE ID solaress1 (first written SolarESS1, changed to lowercase the same day).
Every LINE button, link, footer QR and text mention on solaress.org (all pages, generator scripts in tools/, search
indexes, function docs) now points to https://line.me/ti/p/~SolarESS1 and shows "solaress1".
New QR: images/line-qr-solaress1.png (same 264 px size as the old images/line-oa-qr.png, which is kept unused).
Idempotent. Run: python3 tools/line_id_solaress1.py, then tools/site_search.py"""
from pathlib import Path
import qrcode

ROOT = Path(__file__).resolve().parents[1]
URL = "https://line.me/ti/p/~solaress1"
SWAPS = [  # most specific first
    ("https://line.me/R/ti/p/@441hmruu", URL),
    ("LINE Official Account @441hmruu", "LINE ID SolarESS1"),
    ("LINE Official: @441hmruu", "LINE ID: SolarESS1"),
    ("/images/line-oa-qr.png", "/images/line-qr-solaress1.png"),
    ("images/line-oa-qr.png", "images/line-qr-solaress1.png"),
    ("@441hmruu", "SolarESS1"),
    ("@441HMRUU", "SolarESS1"),
    ("https://line.me/ti/p/~SolarESS1", URL),  # 3 Dec 2026: Kris asked for lowercase "solaress1"
    ("SolarESS1", "solaress1"),
]
EXT = {".html", ".py", ".js", ".json", ".xml", ".txt", ".md", ".toml"}


def main():
    qr = qrcode.QRCode(border=2, box_size=8, error_correction=qrcode.constants.ERROR_CORRECT_M)
    qr.add_data(URL); qr.make(fit=True)
    qr.make_image(fill_color="black", back_color="white").convert("1").resize((264, 264)).save(ROOT / "images" / "line-qr-solaress1.png")
    me = Path(__file__).resolve()
    n = 0
    for f in ROOT.rglob("*"):
        if ".git" in f.parts or not f.is_file() or f.suffix not in EXT or f.resolve() == me:
            continue
        s = f.read_text(encoding="utf-8", errors="strict")
        t = s
        for a, b in SWAPS:
            t = t.replace(a, b)
        if t != s:
            f.write_text(t, encoding="utf-8"); n += 1
    print(f"LINE ID SolarESS1: {n} files updated; QR -> {URL}")


if __name__ == "__main__":
    main()
