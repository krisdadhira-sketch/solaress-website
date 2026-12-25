# -*- coding: utf-8 -*-
"""25 Dec 2026 (Kris): the owner's story as a poem, and the work behind the tidy roof (bird net, DC box, main board,
insulation tests, running inverter), added to /hatyai-residential.html (EN + TH) between <!--story1225--> markers,
after the photo gallery. The poem is in English on both pages; the Thai page has a Thai introduction.
Public rules: no customer name. Source: DRBOW_SRC (Pictures\\Dr Bow\\Dr Bow Story). Idempotent.
Run after tools/project_pages_dec02.py and tools/project_dec21_stories.py; then tools/site_search.py"""
import os, re, sys
from pathlib import Path
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from plant_design_page import watermark  # noqa: E402

SUF = "_Rev01_20261225.jpg"
SRC = Path(os.environ.get("DRBOW_SRC", "/mnt/user-data/uploads/Dr Bow Story"))
L = "LINE_ALBUM_งานบ้านคุณหมอโบ24-281169_261129_%d.jpg"
# file, name, part of the height kept (cuts a shoe / packing waste at the bottom edge), EN, TH
WIDE = [
 (L % 7, "work-bird-net", 1, ("Bird net and earth wire", "Mesh closes the gap under the panels, and a green earth wire links the metal frames."),
  ("ตาข่ายกันนกและสายดิน", "ตาข่ายปิดช่องใต้แผง และสายดินสีเขียวเชื่อมต่อโครงโลหะ")),
 (L % 9, "work-rails", .95, ("Rails on the tiles", "Aluminium rails hold the panels above the roof tiles, with the mesh fitted all along the edge."),
  ("รางบนหลังคากระเบื้อง", "รางอะลูมิเนียมยึดแผงให้อยู่เหนือกระเบื้อง พร้อมตาข่ายตลอดแนวขอบ")),
 (L % 34, "work-test-500v", 1, ("Cable test at 500 V", "Insulation resistance above 5.50 GΩ: the reading goes past the top of the tester's scale."),
  ("ทดสอบสายที่ 500 V", "ค่าความต้านทานฉนวนมากกว่า 5.50 GΩ เกินสเกลสูงสุดของเครื่องวัด")),
 (L % 36, "work-test-1000v", 1, ("Cable test at 1,000 V", "The same result at the higher voltage: above 5.50 GΩ."),
  ("ทดสอบสายที่ 1,000 V", "ผลเหมือนเดิมที่แรงดันสูงขึ้น: มากกว่า 5.50 GΩ")),
]
TALL = [
 (L % 22, "work-dc-box", .87, ("Inside the DC box", "Each of the two panel strings has its own breaker and surge protection."),
  ("ภายในตู้ DC", "แผงทั้งสองชุดมีเบรกเกอร์และอุปกรณ์ป้องกันไฟกระชากของตัวเอง")),
 (L % 24, "work-main-board", 1, ("Inside the main board", "Breakers, surge protection and the automatic transfer switch, with labelled cables."),
  ("ภายในตู้เมน", "เบรกเกอร์ อุปกรณ์ป้องกันไฟกระชาก และสวิตช์สลับแหล่งจ่ายอัตโนมัติ (ATS) พร้อมป้ายกำกับสาย")),
 (L % 44, "work-inverter-on", 1, ("What the owner sees", "One screen shows the sun, the battery, the house and the grid."),
  ("สิ่งที่เจ้าของบ้านเห็น", "หน้าจอเดียวแสดงแผงโซลาร์ แบตเตอรี่ บ้าน และไฟจาก กฟภ.")),
]
POEM = """She never dreamed of owning power.
It came by wire, hour by hour:
a switch, a light, a bill to pay,
and no more thought than that each day.

She is a doctor. Volts and amps
were things for those who mend the lamps.
A power plant? The words were grand,
for engineers to understand.

But sunlight asks for no degree.
It falls on every roof for free.
Twelve panels now face east and west,
and quietly they do the rest.

By day they feed the home below;
the battery keeps what's left, to glow
when evening comes and lamps are lit
with sunshine she has saved in it.

She need not learn what wires do.
We drive our cars, and so do you,
with engines we have never seen;
she reads her sunlight on a screen.

The dream she never had came true.
It may be waiting there for you:
no trade, no tools; a roof, the sun,
and independence has begun."""
T = {
 "en": dict(eb="The owner's story, as a poem", lead="The owner of this home is a doctor, not an electrician. You don't need to be one either to own a power plant.",
   h="What you don't see from the street", sub="The wiring, protection and tests that let the owner simply enjoy the sun. Click a picture to open it full size."),
 "th": dict(eb="เรื่องราวของเจ้าของบ้าน · บทกวีภาษาอังกฤษ", lead="เจ้าของบ้านหลังนี้เป็นหมอ ไม่ใช่ช่างไฟฟ้า และไม่เคยฝันว่าจะมีโรงไฟฟ้าเป็นของตัวเอง วันนี้บ้านผลิตไฟจากแสงแดดใช้เองได้ คุณก็เป็นเจ้าของได้โดยไม่ต้องเป็นช่าง",
   h="สิ่งที่มองไม่เห็นจากหน้าบ้าน", sub="งานเดินสาย อุปกรณ์ป้องกัน และการทดสอบ ที่ทำให้เจ้าของบ้านใช้ไฟจากแสงแดดได้อย่างสบายใจ คลิกที่ภาพเพื่อเปิดขนาดเต็ม"),
}
CSS = """<style id="story1225-css">
.poem{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,400px),1fr));gap:30px 56px;margin-top:32px}
.poem p{font-size:clamp(16px,1.5vw,18px);line-height:1.7;margin:0}
.pdgal.wk{grid-template-columns:repeat(auto-fit,minmax(min(100%,225px),1fr));gap:20px}
.pdgal.wk.tall{grid-template-columns:repeat(auto-fit,minmax(min(100%,280px),1fr))}
.pdgal.wk.tall a{aspect-ratio:3/4}
</style>
"""


def fig(item, k):
    fn, name, keep = item[:3]
    out = ROOT / "images" / f"project-hatyai-residential-{name}{SUF}"
    if not out.exists():
        im = ImageOps.exif_transpose(Image.open(SRC / fn)).convert("RGB")
        im = im.crop((0, 0, im.width, round(im.height * keep)))
        tmp = Path("/tmp") / f"{name}.jpg"; im.save(tmp, quality=95); watermark(tmp, out)
    w, h = Image.open(out).size
    cap = item[3 + k]; src = f"/images/{out.name}"
    return (f'<figure id="{name}"><a href="{src}" target="_blank" rel="noopener"><img src="{src}" alt="{cap[0]}" width="{w}" height="{h}" '
            f'loading="lazy" decoding="async"></a><figcaption><b>{cap[0]}</b><span>{cap[1]}</span></figcaption></figure>')


if __name__ == "__main__":
    for k, (lang, path) in enumerate((("en", "hatyai-residential.html"), ("th", "th/hatyai-residential.html"))):
        t = T[lang]; f = ROOT / path; s = f.read_text(encoding="utf-8")
        s = re.sub(r"<!--story1225-->.*?<!--/story1225-->", "", s, flags=re.S)
        s = re.sub(r'<style id="story1225-css">.*?</style>\n?', "", s, flags=re.S)
        poem = "".join("<p>" + v.replace("\n", "<br>") + "</p>" for v in POEM.split("\n\n"))
        new = ('<!--story1225--><section class="dark band" id="story"><div class="wrap"><p class="eyebrow">' + t["eb"] + '</p>'
               '<h2 class="svh2" lang="en">The Dream She Never Had</h2><p class="lede" style="margin-top:12px">' + t["lead"] + '</p>'
               '<div class="poem" lang="en">' + poem + '</div></div></section>'
               '<section class="band" id="behind-the-roof" style="padding-block:64px;background:var(--paper)"><div class="wrap">'
               f'<h2 class="svh2">{t["h"]}</h2><p class="svsub">{t["sub"]}</p>'
               '<div class="pdgal hs wk">' + "".join(fig(i, k) for i in WIDE) + '</div>'
               '<div class="pdgal hs wk tall">' + "".join(fig(i, k) for i in TALL) + '</div></div></section><!--/story1225-->')
        i = s.index("</section>", s.index('<section class="band" id="photos"')) + len("</section>")
        s = s[:i] + new + s[i:]
        s = s.replace("</head>", CSS + "</head>", 1)
        f.write_text(s, encoding="utf-8"); print("updated", path)
