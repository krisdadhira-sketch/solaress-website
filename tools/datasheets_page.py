# -*- coding: utf-8 -*-
"""Datasheets page (17 Dec 2026): /datasheets.html and /th/datasheets.html.
Manufacturers' product datasheets with the Solar ESS watermark (tools/watermark_pdf.py), content otherwise unchanged.
Never name a supplier or distributor on this page; use the maker's model number.
Built on the Technical page shell. Also adds "Datasheets" to the Technical dropdown on every page (EN/TH/ZH) and the
sitemap entries. Idempotent. To add a datasheet: stamp the PDF into downloads/ with tools/watermark_pdf.py, add one row to D, re-run.
Run from the repo root:  python3 tools/datasheets_page.py && python3 tools/build_share.py && python3 tools/site_search.py"""
import re, subprocess
from pathlib import Path
from PIL import Image
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
# id, pdf, (kind, title, text, bullets) EN, same TH
D = [
 ("atmoce-mi-1250", "ATMOCE-MI-1250-Series-Microinverter-Datasheet_Rev1.0.0_WM_20261217.pdf",
  ("Microinverter · 2-in-1", "ATMOCE MI-1250 / 1100 / 1000 / 900 / 800", "One microinverter for two solar panels, with a separate tracker for each panel.",
   ["Output: 800 to 1,250 W", "Panel input: up to 60 V and 20 A, short circuit 25 A", "Peak efficiency 98.2%", "Frequency range 45 to 65 Hz", "IP67, 25-year warranty"]),
  ("ไมโครอินเวอร์เตอร์ · 2-in-1", "ATMOCE MI-1250 / 1100 / 1000 / 900 / 800", "ไมโครอินเวอร์เตอร์หนึ่งเครื่องสำหรับแผงโซลาร์สองแผง แยก MPPT ให้แต่ละแผง",
   ["กำลังไฟออก 800 ถึง 1,250 W", "อินพุตจากแผงสูงสุด 60 V และ 20 A กระแสลัดวงจร 25 A", "ประสิทธิภาพสูงสุด 98.2%", "ช่วงความถี่ 45 ถึง 65 Hz", "IP67 รับประกัน 25 ปี"])),
 ("atmoce-mi-500", "ATMOCE-MI-500-Series-Microinverter-Datasheet_Rev1.0.3_WM_20261217.pdf",
  ("Microinverter · 1-in-1", "ATMOCE MI-500 / 450 / 425 / 400", "One microinverter for one solar panel of up to 700 W.",
   ["Output: 400 to 500 W", "Panel input: up to 60 V and 16 A, short circuit 20 A", "Peak efficiency 97.4%", "Frequency range 45 to 65 Hz", "IP67, 25-year warranty"]),
  ("ไมโครอินเวอร์เตอร์ · 1-in-1", "ATMOCE MI-500 / 450 / 425 / 400", "ไมโครอินเวอร์เตอร์หนึ่งเครื่องสำหรับแผงโซลาร์หนึ่งแผง ขนาดไม่เกิน 700 W",
   ["กำลังไฟออก 400 ถึง 500 W", "อินพุตจากแผงสูงสุด 60 V และ 16 A กระแสลัดวงจร 20 A", "ประสิทธิภาพสูงสุด 97.4%", "ช่วงความถี่ 45 ถึง 65 Hz", "IP67 รับประกัน 25 ปี"])),
 ("huawei-sun2000-5ktl-l1", "Huawei-SUN2000-2-3-4-5KTL-L1-Datasheet_V01_WM_20261217.pdf",
  ("String inverter · 1-phase · battery-ready", "Huawei SUN2000-2/3/4/5KTL-L1", "Single-phase inverter with two trackers and a battery input.",
   ["Output: 2 to 5 kW", "PV input: up to 600 V, 12.5 A per tracker, short circuit 18 A", "Huawei battery: 5 to 30 kWh", "Maximum efficiency 98.4%", "IP65"]),
  ("สตริงอินเวอร์เตอร์ · 1 เฟส · รองรับแบตเตอรี่", "Huawei SUN2000-2/3/4/5KTL-L1", "อินเวอร์เตอร์ 1 เฟส มี MPPT สองชุด และช่องต่อแบตเตอรี่",
   ["กำลังไฟออก 2 ถึง 5 kW", "อินพุต PV สูงสุด 600 V, 12.5 A ต่อ MPPT กระแสลัดวงจร 18 A", "แบตเตอรี่ Huawei 5 ถึง 30 kWh", "ประสิทธิภาพสูงสุด 98.4%", "IP65"])),
 ("sun-5k-g", "SUN-5K-G-Single-Phase-String-Inverter-Datasheet_WM_20261217.pdf",
  ("String inverter · 1-phase", "SUN-5K-G single-phase string inverter", "On-grid inverter of 5 kW with two trackers and zero-export function.",
   ["Output: 5 kW rated, 5.5 kW maximum", "PV input: up to 550 V, 13 A per tracker, short circuit 19.5 A", "Maximum efficiency 97.5%", "Frequency range 47 to 52 Hz", "IP65, built-in AFCI"]),
  ("สตริงอินเวอร์เตอร์ · 1 เฟส", "SUN-5K-G สตริงอินเวอร์เตอร์ 1 เฟส", "อินเวอร์เตอร์ออนกริด 5 kW มี MPPT สองชุด และฟังก์ชันกันไฟย้อน",
   ["กำลังไฟออก 5 kW สูงสุด 5.5 kW", "อินพุต PV สูงสุด 550 V, 13 A ต่อ MPPT กระแสลัดวงจร 19.5 A", "ประสิทธิภาพสูงสุด 97.5%", "ช่วงความถี่ 47 ถึง 52 Hz", "IP65 มี AFCI ในตัว"])),
]
L = {
 "en": dict(src="technical-notes.html", out="datasheets.html", title="Datasheets | Solar ESS",
  desc="Manufacturers' datasheets for solar inverters and microinverters used in our designs: ATMOCE, Huawei and SUN-5K-G. Free PDF downloads.",
  eb="Technical · Datasheets", h1="Product datasheets,<br>in one place.", lede="Makers’ datasheets for equipment in our designs. The key figures are listed beside each file.",
  h2="Inverters", small="datasheets", pg="pages", lang="English", open="Open PDF", dl="Download", alt="First page of the datasheet:",
  note="Each datasheet belongs to its manufacturer. We added only the Solar ESS watermark. Specifications can change, so check the label on the unit before you design or install.",
  q="Not sure which one fits your site?", qp="Tell us about your loads and roof. We will check the match for you.", cta="Book a consultation", date="17 Dec 2026", added="Added"),
 "th": dict(src="th/technical-notes.html", out="th/datasheets.html", title="ดาต้าชีตอุปกรณ์ | Solar ESS",
  desc="ดาต้าชีตจากผู้ผลิตสำหรับอินเวอร์เตอร์และไมโครอินเวอร์เตอร์ที่ใช้ในงานออกแบบของเรา: ATMOCE, Huawei และ SUN-5K-G ดาวน์โหลด PDF ได้ฟรี",
  eb="ข้อมูลเทคนิค · ดาต้าชีต", h1="ดาต้าชีตอุปกรณ์<br>รวมไว้ในที่เดียว", lede="ดาต้าชีตจากผู้ผลิตของอุปกรณ์ในงานออกแบบของเรา พร้อมค่าสำคัญข้างแต่ละไฟล์",
  h2="อินเวอร์เตอร์", small="ไฟล์", pg="หน้า", lang="ภาษาอังกฤษ", open="เปิด PDF", dl="ดาวน์โหลด", alt="หน้าแรกของดาต้าชีต",
  note="ดาต้าชีตแต่ละฉบับเป็นของผู้ผลิต เราเพิ่มเฉพาะลายน้ำ Solar ESS เท่านั้น ข้อมูลจำเพาะอาจเปลี่ยนแปลงได้ โปรดตรวจสอบป้ายบนตัวเครื่องก่อนออกแบบหรือติดตั้ง",
  q="ไม่แน่ใจว่ารุ่นไหนเหมาะกับหน้างานของคุณ", qp="บอกเราเรื่องโหลดและหลังคาของคุณ เราจะช่วยตรวจสอบความเหมาะสมให้", cta="ขอคำปรึกษา", date="17 ธ.ค. 2569", added="เพิ่มเมื่อ"),
}


def entry(d, lang):
    i, pdf, en, th = d; u = L[lang]; kind, h, p, li = en if lang == "en" else th
    img = ROOT / "images" / f"datasheet-{i}.jpg"; path = ROOT / "downloads" / pdf
    if not img.exists():
        subprocess.run(["pdftoppm", "-scale-to-x", "440", "-scale-to-y", "-1", "-jpeg", "-jpegopt", "quality=85", "-f", "1", "-l", "1", "-singlefile", str(path), str(img.with_suffix(""))], check=True)
    w, hh = Image.open(img).size; n = len(PdfReader(path).pages); n_ = f"{n} {u['pg']}" if lang == "th" or n > 1 else "1 page"
    return (f'<article class="tnote" id="{i}"><a href="/downloads/{pdf}"><img src="/images/{img.name}" alt="{u["alt"]} {h}" width="{w}" height="{hh}" loading="lazy"></a>\n'
            f'<div><p class="meta">{kind} · {n_} · PDF · {u["lang"]} · {u["added"]} {u["date"]}</p><h2>{h}</h2>\n<p>{p}</p>\n<ul>{"".join(f"<li>{x}</li>" for x in li)}</ul>\n'
            f'<div class="acts"><a class="btn" href="/downloads/{pdf}">{u["open"]}</a><a class="btn ghost" href="/downloads/{pdf}" download>{u["dl"]}</a></div></div></article>\n')


def page(lang):
    u = L[lang]; s = (ROOT / u["src"]).read_text(encoding="utf-8")
    a = s.index("<!--main-->") + len("<!--main-->"); b = s.index("<!--/main-->")
    head, foot = s[:a], s[b:]
    old_t = re.search(r"<title>(.*?)</title>", head).group(1); old_d = re.search(r'<meta name="description" content="(.*?)">', head).group(1)
    head = head.replace(old_t, u["title"]).replace(old_d, u["desc"])
    head = re.sub(r'<link rel="alternate" hreflang="zh[^>]*>\n?', "", head)
    head = re.sub(r'(<meta (?:property="og:image"|name="twitter:image") content=")[^"]*', r"\1https://solaress.org/images/datasheet-atmoce-mi-1250.jpg", head)
    w, h = Image.open(ROOT / "images/datasheet-atmoce-mi-1250.jpg").size
    head = re.sub(r'(og:image:width" content=")\d+', rf"\g<1>{w}", head); head = re.sub(r'(og:image:height" content=")\d+', rf"\g<1>{h}", head)
    for x in ("https://solaress.org/technical-notes", "https://solaress.org/th/technical-notes"):
        head = head.replace(x, x.replace("technical-notes", "datasheets"))
    head = re.sub(r'(class="langsw">)(.*?)(</span>)', lambda m: m[1] + m[2].replace("/zh/technical-notes.html", "/zh/").replace("technical-notes.html", "datasheets.html") + m[3], head, flags=re.S)
    c = "/#consult" if lang == "en" else "/th/#consult"
    main = (f'<section class="dark band" style="padding-block:64px"><div class="wrap"><p class="eyebrow">{u["eb"]}</p><h1 style="font-size:clamp(36px,6vw,64px)">{u["h1"]}</h1><p class="lede" style="margin-top:18px">{u["lede"]}</p></div></section>\n'
            f'<section class="band light" style="padding-block:64px"><div class="wrap"><section class="topicsec" id="inverters"><h2 class="th">{u["h2"]} <small>{len(D)} {u["small"]}</small></h2><div class="notes">\n{"".join(entry(d, lang) for d in D)}</div></section>\n'
            f'<p style="margin-top:36px;max-width:70ch;color:var(--mute)">{u["note"]}</p></div></section>\n'
            f'<section class="band" style="background:var(--sky);padding-block:56px"><div class="wrap"><h2 style="font-size:clamp(24px,3.4vw,38px)">{u["q"]}</h2><p class="lede" style="margin-top:12px">{u["qp"]}</p><div style="margin-top:22px"><a class="btn" href="{c}">{u["cta"]}</a></div></div></section>\n')
    (ROOT / u["out"]).write_text(head + main + foot, encoding="utf-8")


MENU = (('<a href="/technical-notes.html#topic-cases">Case Study</a>', '<a href="/datasheets.html">Datasheets</a>'),
        ('<a href="/th/technical-notes.html#topic-cases">กรณีศึกษา</a>', '<a href="/th/datasheets.html">ดาต้าชีต</a>'),
        ('<a href="/zh/technical-notes.html#topic-cases">案例研究</a>', '<a href="/datasheets.html">产品规格书（英文）</a>'))


def menu():
    n = 0
    for f in sorted(ROOT.rglob("*.html")):
        if f.relative_to(ROOT).parts[0] in {".git", "tools", "s", "netlify", "node_modules"}:
            continue
        s = f.read_text(encoding="utf-8"); t = s
        for a, b in MENU:
            if a + b not in t:
                t = t.replace(a, a + b)
        if t != s:
            f.write_text(t, encoding="utf-8"); n += 1
    print("menu added on", n, "pages")


def sitemap():
    f = ROOT / "sitemap.xml"; s = f.read_text(encoding="utf-8")
    if "solaress.org/datasheets<" in s:
        return
    alt = ''.join(f'    <xhtml:link rel="alternate" hreflang="{l}" href="https://solaress.org/{p}"/>\n' for l, p in (("en", "datasheets"), ("th", "th/datasheets"), ("x-default", "datasheets")))
    x = ''.join(f"  <url>\n    <loc>https://solaress.org/{p}</loc>\n    <lastmod>2026-12-17</lastmod>\n{alt}  </url>\n" for p in ("datasheets", "th/datasheets"))
    f.write_text(s.replace("</urlset>", x + "</urlset>"), encoding="utf-8")


if __name__ == "__main__":
    menu()
    for d in D:
        entry(d, "en")
    for lang in L:
        page(lang)
    sitemap()
