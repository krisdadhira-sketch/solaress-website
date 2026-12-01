# -*- coding: utf-8 -*-
"""Water Supply Partner page (2 Dec 2026): /water-partner.html and /th/water-partner.html.
"Our new affiliated partner in water supply management": steel elevated water towers, pressure filter tanks,
fabrication, transport and crane installation, with Solar ESS adding solar-powered pumping.
Built on the quotation page shell. Photos watermarked "SOLAR ESS / www.solaress.org" into
images/water-*_Rev01_20261202.jpg from originals in $WATER_SRC (default tools/water_src/, files 1.jpg..15.jpg in the
order Kris sent them). Photo 3 (whiteboard with contract number and signature) and photo 4 (village name painted on
the tank) are left out: no customer details or exact locations.
Also adds "Water Supply Partner" to the Solar ESS dropdown (after TSIA & Partners) on every page (EN/TH/ZH),
a pointer box on the team pages' network section, and the sitemap entries. Idempotent.
Run from the repo root:  python3 tools/water_partner_page.py
then  python3 tools/nps_everywhere.py && python3 tools/analytics_tag.py && python3 tools/form_ink.py
      && python3 tools/accessibility.py && python3 tools/build_share.py && python3 tools/site_search.py"""
import os, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
os.chdir(ROOT)
from service_pages import CSS as SVC_CSS, hero, section  # noqa: E402
from plant_design_page import watermark  # noqa: E402

SRC = Path(os.environ.get("WATER_SRC", str(ROOT / "tools" / "water_src")))
SUF = "_Rev01_20261202.jpg"
SLUG = "water-partner"
# (source number, image name) grouped by stage
GROUPS = [
    ("fab", [(10, "water-fab-cone-welding"), (14, "water-fab-tank-heads-columns"), (13, "water-fab-tank-heads-row"), (15, "water-fab-yard-painted-column")]),
    ("filter", [(12, "water-filter-pressure-tanks")]),
    ("move", [(6, "water-move-crane-truck"), (8, "water-move-crane-foundation")]),
    ("install", [(9, "water-install-lift-blue"), (11, "water-install-blue-white-tower"), (5, "water-install-purple-lying"),
                 (7, "water-install-purple-tower"), (1, "water-install-blue-tower-crane"), (2, "water-install-blue-tower-team")]),
]
OG_IMG = "water-install-blue-white-tower"

CSS = """<style id="wp-css">
.wpgal{columns:3 300px;column-gap:22px;margin-top:22px}
.wpgal figure{margin:0 0 22px;break-inside:avoid;background:var(--white);border:1.5px solid var(--line)}
.wpgal img{display:block;width:100%;height:auto}
.wpgal figcaption{padding:12px 14px 14px;line-height:1.5}
.wpgal figcaption b{display:block;font-size:17px;margin-bottom:2px}
.wpgal figcaption span{color:var(--mute);font-size:15px}
.wpgrp{margin-top:42px;font-size:24px}
.wpgrp:first-of-type{margin-top:18px}
.wpwhat{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,250px),1fr));gap:18px;margin-top:24px}
.wpwhat div{background:var(--white);border:1.5px solid var(--line);border-top:4px solid #3B4BDB;padding:18px 20px;line-height:1.55}
.wpwhat b{display:block;font-size:18px;margin-bottom:6px}
</style>
"""

L = {
 "en": dict(
  title="Our New Affiliated Partner in Water Supply Management | Solar ESS",
  desc="Solar ESS welcomes a new affiliated partner in water supply management: steel elevated water towers and pressure filter tanks, fabricated, delivered and installed, now with solar-powered pumping by Solar ESS.",
  eyebrow="Solar ESS · Affiliated network", h1="Our new affiliated partner<br>in water supply management.",
  lede="Solar ESS is glad to welcome a new partner to our affiliated network: a team that designs, fabricates and installs steel elevated water towers and water filter systems for villages, municipalities, farms and resorts. Together we can now offer clean water and clean energy in one project: the tower and treatment from our partner, and a solar-powered pump system from Solar ESS.",
  call="Call", go="See their work ↓",
  wh="What our partner does", wsub="From the first weld to the tower standing on its foundation, done by one team.",
  what=[("Elevated water towers", "Steel tower tanks on a single column, sized to the community's daily use, and painted in the colour the owner chooses."),
        ("Water filter systems", "Pressure filter tanks with full valve manifolds for backwash, to remove sediment, iron and odour before the water is stored."),
        ("Fabrication in their own yard", "Plates rolled, cut and welded in the partner's workshop: tank heads, cones and column sections built and painted before delivery."),
        ("Delivery and crane installation", "Sections carried by crane truck and lifted onto a reinforced concrete foundation with anchor bolts, then joined and finished on site.")],
  sh="Water + solar: what we offer together", ssub="Pumping is often the biggest electricity cost of a village or farm water system. Solar ESS can power it from the sun.",
  steps=["Survey of the water source, daily demand and the pump.",
         "Tower and filter system designed and built by our partner.",
         "Solar-powered pump (on-grid, hybrid or off-grid) designed and installed by Solar ESS.",
         "One point of contact, with monitoring and maintenance after handover."],
  gh="Their work", gsub="Recent projects, from fabrication to installation. Customer names and exact locations are not shown. Click a picture to open it full size.",
  g={"fab": "1. Fabrication", "filter": "2. Water filter tanks", "move": "3. Delivery", "install": "4. Installation"},
  caps={
   "water-fab-cone-welding": ("Welding the base cone", "The tank's conical bottom is welded from rolled steel plate around the column neck."),
   "water-fab-tank-heads-columns": ("Tank heads and columns", "Tank heads with their access ladders' rings fitted, next to finished blue columns."),
   "water-fab-tank-heads-row": ("Ready for painting", "Three tank heads and two painted columns in the yard, before final assembly."),
   "water-fab-yard-painted-column": ("Tank top and painted column", "A tank top shell beside a finished column and a filter tank on its stand."),
   "water-filter-pressure-tanks": ("Pressure filter tanks", "Two filter tanks piped with galvanised steel and ball valves for service and backwash."),
   "water-move-crane-truck": ("On the way to site", "A complete tower column with its tank base, carried on a crane truck."),
   "water-move-crane-foundation": ("At the foundation", "The column is laid out next to its round concrete foundation with anchor bolts, ready for the mobile crane."),
   "water-install-lift-blue": ("Lifting the tower", "A crane truck stands the column up, with the base flange guided onto the bolts."),
   "water-install-blue-white-tower": ("Blue and white tower", "The tower standing in a residential street, painted in blue and white bands."),
   "water-install-purple-lying": ("Purple tower before lifting", "A tower painted in the owner's colours, ready to be lifted into place."),
   "water-install-purple-tower": ("Purple tower in service", "The finished tower with its filter tank beside it on a concrete base."),
   "water-install-blue-tower-crane": ("Fitting the tank", "The tank is lowered onto the column by a mobile crane."),
   "water-install-blue-tower-team": ("Final checks", "The team checks alignment before the crane releases the load."),
  },
  ch="Need water and solar for your community or site?", cp="Tell us about your water source, how many people or animals it serves, and your electricity bill. We will reply with a joint proposal from Solar ESS and our water supply partner.",
  cbtn="Book consultation", cform="/#consult", net="See our affiliated network", netlink="/team.html#network"),
 "th": dict(
  title="พันธมิตรใหม่ด้านการบริหารจัดการระบบประปา | Solar ESS",
  desc="Solar ESS ยินดีต้อนรับพันธมิตรใหม่ด้านการบริหารจัดการระบบประปา: หอถังสูงเหล็กและถังกรองน้ำแรงดัน ผลิต ขนส่ง และติดตั้งครบ พร้อมระบบสูบน้ำพลังงานแสงอาทิตย์จาก Solar ESS",
  eyebrow="Solar ESS · เครือข่ายพันธมิตร", h1="พันธมิตรใหม่ของเรา<br>ด้านการบริหารจัดการระบบประปา",
  lede="Solar ESS ยินดีต้อนรับพันธมิตรใหม่สู่เครือข่ายของเรา: ทีมงานที่ออกแบบ ผลิต และติดตั้งหอถังสูงเหล็กและระบบกรองน้ำ ให้หมู่บ้าน เทศบาล ฟาร์ม และรีสอร์ต วันนี้เราจึงเสนอทั้งน้ำสะอาดและพลังงานสะอาดได้ในโครงการเดียว: หอถังและระบบกรองจากพันธมิตร และระบบสูบน้ำพลังงานแสงอาทิตย์จาก Solar ESS",
  call="โทร", go="ดูผลงาน ↓",
  wh="งานของพันธมิตร", wsub="ตั้งแต่รอยเชื่อมแรกจนหอถังตั้งบนฐานราก ทำโดยทีมเดียว",
  what=[("หอถังสูง", "ถังเหล็กบนเสาเดี่ยว ขนาดตามปริมาณใช้น้ำต่อวันของชุมชน ทาสีตามที่เจ้าของเลือก"),
        ("ระบบกรองน้ำ", "ถังกรองแรงดันพร้อมชุดวาล์วสำหรับล้างย้อน กรองตะกอน สนิมเหล็ก และกลิ่น ก่อนเก็บน้ำขึ้นหอ"),
        ("ผลิตในโรงงานของตนเอง", "รีด ตัด และเชื่อมเหล็กแผ่นในโรงงานของพันธมิตร: ตัวถัง กรวย และท่อนเสา ผลิตและทาสีเสร็จก่อนส่ง"),
        ("ขนส่งและติดตั้งด้วยเครน", "ขนด้วยรถเครน ยกตั้งบนฐานรากคอนกรีตเสริมเหล็กพร้อมสลักยึด แล้วประกอบและเก็บงานหน้างาน")],
  sh="น้ำ + โซลาร์: สิ่งที่เราทำร่วมกัน", ssub="ค่าไฟปั๊มน้ำมักเป็นต้นทุนใหญ่ที่สุดของระบบประปาหมู่บ้านหรือฟาร์ม Solar ESS ใช้พลังงานแสงอาทิตย์แทนได้",
  steps=["สำรวจแหล่งน้ำ ปริมาณใช้น้ำต่อวัน และปั๊ม",
         "หอถังและระบบกรอง ออกแบบและสร้างโดยพันธมิตรของเรา",
         "ระบบสูบน้ำพลังงานแสงอาทิตย์ (ออนกริด ไฮบริด หรือออฟกริด) ออกแบบและติดตั้งโดย Solar ESS",
         "ติดต่อจุดเดียว พร้อมติดตามระบบและบำรุงรักษาหลังส่งมอบ"],
  gh="ผลงาน", gsub="โครงการล่าสุด ตั้งแต่ผลิตจนติดตั้ง ไม่แสดงชื่อลูกค้าและตำแหน่งที่ตั้ง คลิกที่ภาพเพื่อดูขนาดเต็ม",
  g={"fab": "1. งานผลิต", "filter": "2. ถังกรองน้ำ", "move": "3. ขนส่ง", "install": "4. ติดตั้ง"},
  caps={
   "water-fab-cone-welding": ("เชื่อมกรวยฐานถัง", "ก้นถังทรงกรวยเชื่อมจากเหล็กแผ่นรีดโค้ง รอบคอเสา"),
   "water-fab-tank-heads-columns": ("ตัวถังและเสา", "ตัวถังพร้อมวงบันไดขึ้นซ่อม ข้างเสาสีน้ำเงินที่ทาสีเสร็จแล้ว"),
   "water-fab-tank-heads-row": ("รอทาสี", "ตัวถัง 3 ใบและเสาที่ทาสีแล้ว 2 ต้น ก่อนประกอบ"),
   "water-fab-yard-painted-column": ("ฝาถังและเสาที่ทาสีแล้ว", "เปลือกฝาถังข้างเสาที่เสร็จแล้ว และถังกรองบนขาตั้ง"),
   "water-filter-pressure-tanks": ("ถังกรองแรงดัน", "ถังกรอง 2 ใบ เดินท่อเหล็กอาบสังกะสีพร้อมบอลวาล์ว สำหรับบำรุงรักษาและล้างย้อน"),
   "water-move-crane-truck": ("ระหว่างขนส่ง", "เสาหอถังพร้อมฐานถัง บรรทุกบนรถเครน"),
   "water-move-crane-foundation": ("ถึงฐานราก", "วางเสาข้างฐานรากคอนกรีตทรงกลมพร้อมสลักยึด รอรถเครน"),
   "water-install-lift-blue": ("ยกตั้งหอถัง", "รถเครนยกเสาขึ้นตั้ง นำหน้าแปลนฐานลงสลักยึด"),
   "water-install-blue-white-tower": ("หอถังสีน้ำเงินขาว", "หอถังตั้งเสร็จในซอยชุมชน ทาสีแถบน้ำเงินสลับขาว"),
   "water-install-purple-lying": ("หอถังสีม่วงก่อนยก", "หอถังทาสีตามที่เจ้าของเลือก พร้อมยกเข้าที่"),
   "water-install-purple-tower": ("หอถังสีม่วงใช้งานจริง", "หอถังที่เสร็จแล้ว พร้อมถังกรองข้าง ๆ บนฐานคอนกรีต"),
   "water-install-blue-tower-crane": ("ประกอบตัวถัง", "รถเครนวางตัวถังลงบนเสา"),
   "water-install-blue-tower-team": ("ตรวจสอบขั้นสุดท้าย", "ทีมงานตรวจแนวก่อนปลดเครน"),
  },
  ch="ต้องการระบบประปาและโซลาร์ให้ชุมชนหรือสถานที่ของคุณ?", cp="บอกเราเรื่องแหล่งน้ำ จำนวนคนหรือสัตว์ที่ใช้น้ำ และบิลค่าไฟ เราจะตอบกลับด้วยข้อเสนอร่วมจาก Solar ESS และพันธมิตรด้านระบบประปา",
  cbtn="นัดปรึกษา", cform="/th/#consult", net="ดูเครือข่ายพันธมิตร", netlink="/th/team.html#network"),
}


def gallery(t):
    def fig(name):
        a, b = t["caps"][name]
        src = f"/images/{name}{SUF}"
        return (f'<figure id="{name}"><a href="{src}" target="_blank" rel="noopener"><img src="{src}" alt="{a}: {b}" loading="lazy" decoding="async"></a>'
                f'<figcaption><b>{a}</b><span>{b}</span></figcaption></figure>')
    return "".join(f'<h3 class="wpgrp">{t["g"][g]}</h3><div class="wpgal">{"".join(fig(n) for _, n in items)}</div>' for g, items in GROUPS)


def body(t):
    what = "".join(f"<div><b>{a}</b>{b}</div>" for a, b in t["what"])
    steps = "".join(f"<li>{s}</li>" for s in t["steps"])
    go = f'<a class="btn" href="#work" style="background:#16A34A;border-color:#16A34A">{t["go"]}</a>'
    return (hero(t["eyebrow"], t["h1"], t["lede"], t["call"], go)
            + section(t["eyebrow"].split("·")[0].strip(), t["wh"], t["wsub"], f'<div class="wpwhat">{what}</div>', paper=True)
            + section("Water + Solar", t["sh"], t["ssub"], f'<ol class="svsteps">{steps}</ol>')
            + section(t["eyebrow"].split("·")[-1].strip(), t["gh"], t["gsub"], gallery(t), paper=True).replace('<section class="band"', '<section class="band" id="work"', 1)
            + f'<section class="dark band" style="padding-block:56px"><div class="wrap"><h2 class="svh2">{t["ch"]}</h2>'
              f'<p class="lede" style="margin-top:10px">{t["cp"]}</p><div style="margin-top:22px;display:flex;gap:12px;flex-wrap:wrap">'
              f'<a class="btn" href="{t["cform"]}" style="background:#16A34A;border-color:#16A34A">{t["cbtn"]}</a>'
              f'<a class="btn ghost" href="{t["netlink"]}">{t["net"]}</a></div></div></section>')


def build(lang):
    t = L[lang]
    tpl = "th/quotation.html" if lang == "th" else "quotation.html"
    out = ROOT / (f"th/{SLUG}.html" if lang == "th" else f"{SLUG}.html")
    src = (ROOT / tpl).read_text(encoding="utf-8")
    head, rest = src.split("<!--/mnav-->", 1)
    foot = rest[rest.index("<footer"):]
    base = "https://solaress.org"
    url = f"{base}/th/{SLUG}" if lang == "th" else f"{base}/{SLUG}"
    head = re.sub(r"<title>.*?</title>", f"<title>{t['title']}</title>", head, flags=re.S)
    for k in ('<meta property="og:title" content="', '<meta name="twitter:title" content="'):
        head = re.sub(re.escape(k) + r'[^"]*', k + t["title"], head)
    for k in ('<meta property="og:description" content="', '<meta name="description" content="', '<meta name="twitter:description" content="'):
        head = re.sub(re.escape(k) + r'[^"]*', k + t["desc"], head)
    head = re.sub(r'(<meta property="og:url" content=")[^"]*', r"\g<1>" + url + ".html", head)
    for k in ('<meta property="og:image" content="', '<meta name="twitter:image" content="'):
        head = re.sub(re.escape(k) + r'[^"]*', k + base + f"/images/{OG_IMG}{SUF}", head)
    head = head.replace(f'{base}/quotation"', f'{base}/{SLUG}"').replace(f'{base}/th/quotation"', f'{base}/th/{SLUG}"')
    head = re.sub(r'<link rel="alternate" hreflang="zh-Hans"[^>]*>\n?', "", head)
    head = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', "", head, flags=re.S)
    head = head.replace("</head>", SVC_CSS + CSS + "</head>", 1)
    head = re.sub(r'<span class="langsw">.*?</span></nav>', lambda m: m.group(0).replace('/zh/quotation.html', f'/{SLUG}.html')
                  .replace('/th/quotation.html', f'/th/{SLUG}.html').replace('/quotation.html', f'/{SLUG}.html'), head, flags=re.S)
    out.write_text(head + "<!--/mnav-->\n" + body(t) + "\n" + foot, encoding="utf-8")
    print("wrote", out.relative_to(ROOT))


MENU = {"en": ('<a href="/team.html#network">TSIA &amp; Partners</a>', '/water-partner.html', 'Water Supply Partner'),
        "th": ('<a href="/th/team.html#network">TSIA และพันธมิตร</a>', '/th/water-partner.html', 'พันธมิตรระบบประปา'),
        "zh": ('<a href="/zh/team.html#network">TSIA 与合作伙伴</a>', '/water-partner.html', '供水合作伙伴')}


def menu():
    n = 0
    for p in ROOT.rglob("*.html"):
        if p.parts[len(ROOT.parts)] in ("data", "tools", "netlify", "node_modules"):
            continue
        s = p.read_text(encoding="utf-8")
        if "<!--wpm-->" in s:
            s = re.sub(r"<!--wpm-->.*?<!--/wpm-->", "", s, flags=re.S)
        new = s
        for anchor, href, label in MENU.values():
            new = new.replace(anchor, f'{anchor}<!--wpm--><a href="{href}">{label}</a><!--/wpm-->')
        if new != p.read_text(encoding="utf-8"):
            p.write_text(new, encoding="utf-8"); n += 1
    print("menu item on", n, "pages")


POINTER = {"team.html": ('<!--/tswho-->', '<div class="tsec" id="water-partner"><div style="background:var(--white);border:1px solid var(--line);border-left:5px solid #3B4BDB;border-radius:14px;padding:18px 20px"><b style="font-size:19px">New: our affiliated partner in water supply management</b><p style="margin:6px 0 10px;line-height:1.6">Steel elevated water towers and filter systems, fabricated and installed by our new partner, with solar-powered pumping from Solar ESS.</p><a class="btn" href="/water-partner.html">See the water supply partner</a></div></div>'),
           "th/team.html": ('<!--/tswho-->', '<div class="tsec" id="water-partner"><div style="background:var(--white);border:1px solid var(--line);border-left:5px solid #3B4BDB;border-radius:14px;padding:18px 20px"><b style="font-size:19px">ใหม่: พันธมิตรด้านการบริหารจัดการระบบประปา</b><p style="margin:6px 0 10px;line-height:1.6">หอถังสูงเหล็กและระบบกรองน้ำ ผลิตและติดตั้งโดยพันธมิตรใหม่ของเรา พร้อมระบบสูบน้ำพลังงานแสงอาทิตย์จาก Solar ESS</p><a class="btn" href="/th/water-partner.html">ดูพันธมิตรระบบประปา</a></div></div>')}


def pointer():
    for f, (anchor, html) in POINTER.items():
        p = ROOT / f
        s = re.sub(r"<!--wpp-->.*?<!--/wpp-->", "", p.read_text(encoding="utf-8"), flags=re.S)
        if anchor in s:
            s = s.replace(anchor, f"{anchor}<!--wpp-->{html}<!--/wpp-->", 1)
            p.write_text(s, encoding="utf-8"); print("pointer on", f)


def sitemap():
    p = ROOT / "sitemap.xml"
    s = p.read_text(encoding="utf-8")
    for u in ("https://solaress.org/water-partner", "https://solaress.org/th/water-partner"):
        if f"<loc>{u}</loc>" not in s and f"<loc>{u}.html</loc>" not in s:
            s = s.replace("</urlset>", f"  <url><loc>{u}</loc><lastmod>2026-12-02</lastmod></url>\n</urlset>")
    p.write_text(s, encoding="utf-8")


if __name__ == "__main__":
    if SRC.exists():
        for _, items in GROUPS:
            for num, name in items:
                s = SRC / f"{num}.jpg"
                if s.exists():
                    watermark(s, ROOT / "images" / f"{name}{SUF}")
    build("en"); build("th")
    menu(); pointer(); sitemap()
