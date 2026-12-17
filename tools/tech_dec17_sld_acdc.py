# -*- coding: utf-8 -*-
"""Technical > System design (17 Dec 2026): illustrated off-grid AC-coupling guide, SLD-2A (AC + DC coupling) and the
nine-sheet SLD set. EN PDFs, EN/TH entries, between <!--t1217sld--> markers at the top of #topic-design. Idempotent.
Run: python3 tools/tech_dec17_sld_acdc.py && python3 tools/build_share.py && python3 tools/site_search.py"""
import re, subprocess
from pathlib import Path
from PIL import Image
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
N = [
 ("offgrid-ac-coupling-illustrated", "Solar-ESS-Off-Grid-AC-Coupling-Illustrated_Rev06_WM_20261217.pdf", "Rev06",
  ("Illustrated guide", "How off-grid AC coupling works, in pictures",
   "With no PEA supply, the hybrid inverter makes the 230 V grid and the on-grid inverters follow it. Drawings show a full day, how frequency controls the solar, and what to plan for when the battery is full or empty.",
   ["A day in five steps, from sunrise to night", "Sizing example: 14.5 kW of AC-coupled solar on a 16 kW hybrid", "Settings to check on each on-grid inverter", "Eight checks before switching on"]),
  ("คู่มือภาพประกอบ", "AC Coupling แบบออฟกริดทำงานอย่างไร ดูจากภาพ",
   "เมื่อไม่มีไฟจาก กฟภ. ไฮบริดอินเวอร์เตอร์จะสร้างไฟ 230 V เอง และอินเวอร์เตอร์ออนกริดทำงานตาม ภาพประกอบแสดงการทำงานตลอดวัน การใช้ความถี่ควบคุมโซลาร์ และสิ่งที่ต้องเตรียมเมื่อแบตเตอรี่เต็มหรือหมด",
   ["การทำงานหนึ่งวันในห้าขั้นตอน ตั้งแต่เช้าถึงกลางคืน", "ตัวอย่างการคำนวณขนาด: โซลาร์แบบ AC Coupling 14.5 kW กับไฮบริด 16 kW", "ค่าที่ต้องตรวจสอบในอินเวอร์เตอร์ออนกริดแต่ละเครื่อง", "แปดข้อที่ต้องตรวจก่อนเปิดระบบ"])),
 ("sld-ac-dc-coupling-16kw", "Solar-ESS-SLD-2A_16kW_AC-DC-Coupled_Off-Grid_Rev05_WM_20261217.pdf", "Rev05",
  ("Sample drawing", "AC coupling and DC coupling on one single-line diagram, 16 kW",
   "An A3 sample drawing of one off-grid system that uses both. The AC-coupled part is shaded blue and the DC-coupled part amber, so the difference is easy to see. Sample only, not for construction.",
   ["AC-coupled solar 14.5 kW, DC-coupled solar 15.6 kWp, battery 64 kWh", "Where the two parts join, at the AC bus", "Breaker and cable sizes for each circuit", "Starting settings and switch-on order"]),
  ("แบบตัวอย่าง", "AC Coupling และ DC Coupling ใน Single-Line Diagram เดียวกัน 16 kW",
   "แบบตัวอย่างขนาด A3 ของระบบออฟกริดที่ใช้ทั้งสองวิธี ส่วน AC Coupling แรเงาสีน้ำเงิน ส่วน DC Coupling แรเงาสีเหลืองอำพัน จึงเห็นความแตกต่างได้ง่าย เป็นแบบตัวอย่างเท่านั้น ไม่ใช่แบบก่อสร้าง",
   ["โซลาร์แบบ AC Coupling 14.5 kW แบบ DC Coupling 15.6 kWp แบตเตอรี่ 64 kWh", "จุดที่ทั้งสองส่วนมาเชื่อมกัน คือบัส AC", "ขนาดเบรกเกอร์และสายไฟของแต่ละวงจร", "ค่าตั้งต้นและลำดับการเปิดระบบ"])),
 ("sld-set-ac-dc-coupled", "Solar-ESS-SLD-Set_AC-and-DC-Coupled_Off-Grid_Rev03_WM_20261217.pdf", "Rev03",
  ("Sample drawings", "Off-grid single-line diagram set: 5 kW to 200 kW, AC-coupled and DC-coupled",
   "Nine A3 sheets for four system sizes: 5 kW and 16 kW single-phase, 50 kW and 200 kW three-phase. Each size has a DC-coupled and an AC-coupled drawing. Samples only, not for construction.",
   ["Index, symbols and general notes on the first sheet", "Design current, breaker and cable table on every drawing", "When to choose AC coupling and when to choose DC coupling", "Generator connected through an ATS, never in parallel with solar"]),
  ("ชุดแบบตัวอย่าง", "ชุด Single-Line Diagram ออฟกริด 5 kW ถึง 200 kW ทั้ง AC และ DC Coupling",
   "แบบขนาด A3 เก้าแผ่น สำหรับระบบสี่ขนาด: 5 kW และ 16 kW แบบ 1 เฟส 50 kW และ 200 kW แบบ 3 เฟส แต่ละขนาดมีทั้งแบบ DC Coupling และ AC Coupling เป็นแบบตัวอย่างเท่านั้น ไม่ใช่แบบก่อสร้าง",
   ["สารบัญ สัญลักษณ์ และหมายเหตุทั่วไปในแผ่นแรก", "ตารางกระแสออกแบบ เบรกเกอร์ และสายไฟในทุกแบบ", "เมื่อไรควรเลือก AC Coupling และเมื่อไรควรเลือก DC Coupling", "เครื่องปั่นไฟต่อผ่าน ATS ไม่ต่อขนานกับโซลาร์"])),
]
UI = {"en": dict(open="Open PDF", dl="Download", pg="pages", lang="English", note="By Solar ESS Working Group.", alt="First page of", date="17 Dec 2026"),
      "th": dict(open="เปิด PDF", dl="ดาวน์โหลด", pg="หน้า", lang="ภาษาอังกฤษ", note="โดย คณะทำงาน Solar ESS", alt="หน้าแรกของ", date="17 ธ.ค. 2569")}


def entry(n, lang):
    nid, pdf, rev, en, th = n; u = UI[lang]; kind, h2, p, lis = en if lang == "en" else th
    img = ROOT / "images" / f"note-{nid}.jpg"; path = ROOT / "downloads" / pdf
    if not img.exists():
        subprocess.run(["pdftoppm", "-scale-to", "585", "-jpeg", "-jpegopt", "quality=85", "-f", "1", "-l", "1", "-singlefile", str(path), str(img.with_suffix(""))], check=True)
    w, h = Image.open(img).size; href = f"/downloads/{pdf}"
    return (f'<article class="tnote" id="{nid}"><a href="{href}"><img src="/images/{img.name}" alt="{u["alt"]} {h2}" width="{w}" height="{h}" loading="lazy"></a>\n'
            f'<div><p class="meta">{kind} · {u["date"]} · {len(PdfReader(path).pages)} {u["pg"]} · {rev} · PDF · {u["lang"]}</p><h2>{h2}</h2>\n<p>{p}</p>\n<ul>{"".join(f"<li>{x}</li>" for x in lis)}</ul>\n'
            f'<p class="meta" style="margin-top:10px">{u["note"]}</p>\n'
            f'<div class="acts"><a class="btn" href="{href}">{u["open"]}</a><a class="btn ghost" href="{href}" download>{u["dl"]}</a></div></div></article>\n')


if __name__ == "__main__":
    for lang, name in (("en", "technical-notes.html"), ("th", "th/technical-notes.html")):
        f = ROOT / name; s = f.read_text(encoding="utf-8")
        s = re.sub(r"<!--t1217sld-->.*?<!--/t1217sld-->\n?", "", s, flags=re.S)
        m = re.search(r'(<section class="topicsec" id="topic-design"><h2 class="th">[^<]*<small>)(\d+)( [^<]*</small></h2><div class="notes">\n?)', s)
        c = s[m.end():s.index("</section>", m.end())].count('class="tnote"') + len(N)
        s = s[:m.start()] + m[1] + str(c) + m[3] + "<!--t1217sld-->" + "".join(entry(n, lang) for n in N) + "<!--/t1217sld-->\n" + s[m.end():]
        f.write_text(s, encoding="utf-8"); print(name, "design now", c)
