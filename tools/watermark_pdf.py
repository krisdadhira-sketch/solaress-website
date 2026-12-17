# -*- coding: utf-8 -*-
"""Solar ESS watermark (logo + www.solaress.org) on every page of a PDF. Rule (Kris, 17 Dec 2026): every PDF and
publication carries it, makers' datasheets included.   python3 tools/watermark_pdf.py IN.pdf OUT.pdf [strength 0.13]"""
import io, sys
from pathlib import Path
from PIL import Image
from pypdf import PdfReader, PdfWriter, Transformation
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas

LOGO = Path(__file__).resolve().parent / "wm_logo.png"


def stamp(w, h, a):
    im = Image.open(LOGO).convert("RGBA"); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    b = io.BytesIO(); c = canvas.Canvas(b, pagesize=(w, h)); lw = min(w, h) * .56; lh = lw * im.height / im.width
    y = (h - lh) / 2 + lw * .03
    c.drawImage(ImageReader(im), (w - lw) / 2, y, lw, lh, mask="auto")
    c.setFillColorRGB(.29, .36, .83, alpha=a * 1.25); c.setFont("Helvetica-Bold", lw * .075)
    c.drawCentredString(w / 2, y - lw * .075, "www.solaress.org"); c.save(); b.seek(0)
    return PdfReader(b).pages[0]


def watermark(src, dst, a=.13):
    if Path(dst).exists():
        raise SystemExit(f"{dst} exists: use a new file name")
    r = PdfReader(src); o = PdfWriter(clone_from=r)
    for p in o.pages:
        if p.rotation:
            p.transfer_rotation_to_content()
        m = p.cropbox; s = stamp(float(m.width), float(m.height), a)
        p.merge_transformed_page(s, Transformation().translate(float(m.left), float(m.bottom)))
    o.write(dst); return len(r.pages)


if __name__ == "__main__":
    print(watermark(sys.argv[1], sys.argv[2], *(float(x) for x in sys.argv[3:4])), "pages")
