# -*- coding: utf-8 -*-
"""Technical page, Inverters topic (20 kW hybrid comparison). Based on: Technical page, System design topic (4 Dec 2026): hybrid 39 kWp + GoodWe GW20K-ET-L-G10 + 64.4 kWh, Chiang Rai 57100.
Kris: "go through all pdf and stories we have created today and publish on website".
PDFs built from the executive summary and SLD made on 4 Dec, with the PEA account number, customer location and all
prices (approximate total cost, cost-breakdown page) removed, then watermarked with tools/clean_quote_pdf.py --noprice.
  - EN executive summary (main), TH executive summary, SLD SESS-SLD-001 Rev02.
Idempotent (<!--t1204inv--> markers). Run, then tools/build_share.py, tools/site_search.py, tools/analytics_tag.py."""
import re, subprocess
from pathlib import Path
import pymupdf as fitz

ROOT = Path(__file__).resolve().parents[1]
D = "downloads/"
EN = D + "Solar-ESS-20kW-Hybrid-Inverter-Comparison-GoodWe-Deye-Solis-Growatt_Rev01_WM_20261204.pdf"
TH = D + "Solar-ESS-20kW-Hybrid-Inverter-Comparison-GoodWe-Deye-Solis-Growatt-TH_Rev01_WM_20261204.pdf"
NID = "hybrid-inverter-comparison-20kw-3phase"

T = {
 "en": ("Inverter comparison", "20 kW three-phase hybrid inverters compared: GoodWe, Deye, Solis and Growatt",
        "One page comparing the 20 kW three-phase hybrids of four brands for a 39 kWp array with a 48 V battery and whole-building backup: GoodWe GW20K-ET-L-G10, Deye SUN-20K-SG05LP3, Solis S6-EH3P20K-H and Growatt WIT 20K-HU. Only the GoodWe takes the full 60-panel array; Solis is the pick for a high-voltage battery.",
        ["Battery type: three take 48 V low-voltage batteries, Solis takes a high-voltage stack",
         "Maximum PV input: 40 kW for GoodWe against about 30–32 kW for the others",
         "Drawing 20 kW from a 48 V battery needs about 420 A: who can do it",
         "Unbalanced load, backup surge, enclosure and parallel operation",
         "Solar ESS field view on after-sales support in Thailand",
         "How to choose: match the battery, size the backup, check who handles warranty claims"]),
 "th": ("เปรียบเทียบอินเวอร์เตอร์", "เปรียบเทียบไฮบริดอินเวอร์เตอร์ 3 เฟส 20 kW: GoodWe, Deye, Solis และ Growatt",
        "เอกสาร 1 หน้าเปรียบเทียบไฮบริดอินเวอร์เตอร์ 3 เฟส 20 kW ของ 4 ยี่ห้อ สำหรับแผง 39 kWp แบตเตอรี่ 48 V และสำรองไฟทั้งอาคาร: GoodWe GW20K-ET-L-G10, Deye SUN-20K-SG05LP3, Solis S6-EH3P20K-H และ Growatt WIT 20K-HU มีเพียง GoodWe ที่รับแผง 60 แผงได้ครบ ส่วน Solis เหมาะเมื่อใช้แบตเตอรี่แรงดันสูง",
        ["ชนิดแบตเตอรี่: 3 ยี่ห้อใช้แบต 48 V แรงดันต่ำ Solis ใช้แบตแรงดันสูง",
         "กำลังรับ PV สูงสุด: GoodWe 40 kW ยี่ห้ออื่นประมาณ 30–32 kW",
         "ใช้ไฟ 20 kW จากแบต 48 V ต้องใช้กระแสประมาณ 420 A: รุ่นไหนทำได้",
         "โหลดไม่สมดุล กำลังสำรองกระชาก ตัวเครื่อง และการต่อขนาน",
         "มุมมองจากหน้างาน Solar ESS เรื่องบริการหลังการขายในไทย",
         "วิธีเลือก: เลือกแบตก่อน กำลังสำรองต้องพอ ถามว่าใครรับเคลม"]),
}
EXTRA = [(TH, "th", {"en": "Comparison in Thai (Rev01)", "th": "ฉบับภาษาไทย (Rev01)"})]
UI = {"en": dict(open="Open the PDF", dl="Download", more="More documents", post="Postcode area", lang={"en": "English", "th": "Thai"}, pg="pages",
                 note="Prices, names and customer details removed.", alt="First page of"),
      "th": dict(open="เปิด PDF", dl="ดาวน์โหลด", more="เอกสารเพิ่มเติม", post="รหัสไปรษณีย์", lang={"en": "ภาษาอังกฤษ", "th": "ภาษาไทย"}, pg="หน้า",
                 note="ตัดราคา ชื่อ และข้อมูลลูกค้าออกแล้ว", alt="หน้าแรกของ")}


def thumb(pdf):
    out = ROOT / "images" / f"note-{NID}.jpg"
    if not out.exists():
        subprocess.run(["pdftoppm", "-r", "70", "-jpeg", "-jpegopt", "quality=85", "-f", "1", "-l", "1", "-singlefile",
                        str(ROOT / pdf), str(out.with_suffix(""))], check=True)
    r = fitz.open(ROOT / pdf)[0].rect
    return f"images/note-{NID}.jpg", round(r.width * 70 / 72), round(r.height * 70 / 72)


def entry(lang):
    u = UI[lang]
    kind, h2, p, lis = T[lang]
    pre = "" if lang == "en" else "/"
    img, w, h = thumb(EN)
    n = len(fitz.open(ROOT / EN))
    meta = f'{kind} · {n} {u["pg"] if n > 1 else ("page" if lang == "en" else "หน้า")} · PDF · {u["lang"]["en"]}'
    items = "".join(f'<li><a href="{pre}{x}">{lab[lang]}</a> · PDF · {u["lang"][xl]}</li>' for x, xl, lab in EXTRA)
    return (f'<article class="tnote" id="{NID}"><a href="{pre}{EN}"><img src="{pre}{img}" alt="{u["alt"]} {h2}" width="{w}" height="{h}" loading="lazy"></a>\n'
            f'<div><p class="meta">{meta}</p><h2>{h2}</h2>\n<p>{p}</p>\n<ul>{"".join(f"<li>{x}</li>" for x in lis)}</ul>\n'
            f'<p class="meta" style="margin-top:10px"><b>{u["more"]}</b></p>\n<ul>{items}</ul>\n'
            f'<p class="meta" style="margin-top:10px">{u["note"]} Solar ESS Working Group.</p>\n'
            f'<div class="acts"><a class="btn" href="{pre}{EN}">{u["open"]}</a><a class="btn ghost" href="{pre}{EN}" download>{u["dl"]}</a></div></div></article>\n')


for lang, path in (("en", "technical-notes.html"), ("th", "th/technical-notes.html")):
    f = ROOT / path
    s = f.read_text(encoding="utf-8")
    s = re.sub(r"<!--t1204inv-->.*?<!--/t1204inv-->\n?", "", s, flags=re.S)
    m = re.search(r'(<section class="topicsec" id="topic-inverters"><h2 class="th">[^<]*<small>)(\d+)( [^<]*</small></h2><div class="notes">\n?)', s)
    block = entry(lang)
    body_end = s.index("</section>", m.end())
    count = s[m.end():body_end].count('class="tnote"') + 1
    s = s[:m.start()] + m.group(1) + str(count) + m.group(3) + "<!--t1204inv-->" + block + "<!--/t1204inv-->\n" + s[m.end():]
    f.write_text(s, encoding="utf-8")
    print(path, "inverters now", count)
