# -*- coding: utf-8 -*-
"""Technical page, System design topic (4 Dec 2026): hybrid 39 kWp + GoodWe GW20K-ET-L-G10 + 64.4 kWh, Chiang Rai 57100.
Kris: "go through all pdf and stories we have created today and publish on website".
PDFs built from the executive summary and SLD made on 4 Dec, with the PEA account number, customer location and all
prices (approximate total cost, cost-breakdown page) removed, then watermarked with tools/clean_quote_pdf.py --noprice.
  - EN executive summary (main), TH executive summary, SLD SESS-SLD-001 Rev02.
Idempotent (<!--t1204--> markers). Run, then tools/build_share.py, tools/site_search.py, tools/analytics_tag.py."""
import re, subprocess
from pathlib import Path
import pymupdf as fitz

ROOT = Path(__file__).resolve().parents[1]
D = "downloads/"
EN = D + "Solar-ESS-Hybrid-39kWp-GoodWe-20kW-64kWh-Executive-Summary_Rev01_WM_20261204.pdf"
TH = D + "Solar-ESS-Hybrid-39kWp-GoodWe-20kW-64kWh-Executive-Summary-TH_Rev01_WM_20261204.pdf"
SLD = D + "Solar-ESS-Hybrid-39kWp-GoodWe-20kW-SLD_Rev03_WM_20261204.pdf"
NID = "hybrid-39kwp-goodwe-20kw-64kwh-chiang-rai"

T = {
 "en": ("System design", "Postcode 57100 · Hybrid 39 kWp, GoodWe 20 kW and 64.4 kWh battery to cover a 14,740-baht monthly bill",
        "A site near Chiang Rai (postcode area 57100) pays about 14,740 baht a month for about 3,030 kWh. This design covers the whole bill in every month of the year and backs up the whole building in a power cut: 60 LONGi Hi-MO X10 650 W panels, a GoodWe GW20K-ET-L-G10 20 kW three-phase hybrid inverter and four GoodWe Lynx A G4 16.1 kWh batteries. Executive summary in English and Thai, and the single-line diagram.",
        ["Working back from a baht-only PEA bill to kWh with the PEA tariff blocks",
         "Day and night split: about 40 kWh used straight from the sun, about 60 kWh from the battery",
         "Sized for the rainy season: about 133 kWh a day in July–August against 106.5 kWh needed",
         "String check: 4 strings of 15 panels, one per MPPT; Voc 841 V at 5 °C against the 1,000 V limit",
         "Whole-building backup: ATS with Source A Normal (grid) and Source B Reserve (inverter backup) feeding the existing MDB",
         "Return: payback about 5.8 years, IRR about 17%, and 25-year cash flow"]),
 "th": ("ออกแบบระบบ", "รหัสไปรษณีย์ 57100 · ระบบไฮบริด 39 kWp อินเวอร์เตอร์ GoodWe 20 kW แบตเตอรี่ 64.4 kWh ครอบคลุมค่าไฟ 14,740 บาทต่อเดือน",
        "สถานที่ใกล้เชียงราย (รหัสไปรษณีย์ 57100) จ่ายค่าไฟประมาณ 14,740 บาทต่อเดือน ใช้ไฟประมาณ 3,030 หน่วย การออกแบบนี้ครอบคลุมค่าไฟทั้งหมดทุกเดือนตลอดปี และสำรองไฟทั้งอาคารเมื่อไฟดับ: แผง LONGi Hi-MO X10 650 W 60 แผง ไฮบริดอินเวอร์เตอร์ GoodWe GW20K-ET-L-G10 20 kW 3 เฟส และแบตเตอรี่ GoodWe Lynx A G4 16.1 kWh 4 ก้อน มีบทสรุปผู้บริหารภาษาอังกฤษและภาษาไทย และ Single Line Diagram",
        ["คำนวณย้อนจากบิล PEA ที่มีแต่จำนวนเงินเป็นหน่วยการใช้ไฟ ตามอัตราค่าไฟของ PEA",
         "แบ่งกลางวันกลางคืน: ใช้จากแดดโดยตรงประมาณ 40 หน่วย จากแบตเตอรี่ประมาณ 60 หน่วย",
         "ออกแบบตามฤดูฝน: ผลิตได้ประมาณ 133 หน่วยต่อวันในเดือน ก.ค.–ส.ค. เทียบกับความต้องการ 106.5 หน่วย",
         "ตรวจสตริง: 4 สตริง สตริงละ 15 แผง สตริงละ 1 MPPT แรงดัน Voc 841 V ที่ 5 °C เทียบขีดจำกัด 1,000 V",
         "สำรองไฟทั้งอาคาร: ATS ด้าน A ปกติ (ไฟกริด) ด้าน B สำรอง (Backup อินเวอร์เตอร์) จ่ายเข้าตู้ MDB เดิม",
         "ผลตอบแทน: คืนทุนประมาณ 5.8 ปี IRR ประมาณ 17% และกระแสเงินสด 25 ปี"]),
}
EXTRA = [(TH, "th", {"en": "Executive summary in Thai (Rev01)", "th": "บทสรุปผู้บริหาร ภาษาไทย (Rev01)"}),
         (SLD, "en", {"en": "Single-line diagram SESS-SLD-001 with selection and sizing notes (Rev03)", "th": "Single Line Diagram SESS-SLD-001 พร้อมคำอธิบายการเลือกขนาดอุปกรณ์ (Rev03)"})]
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
    meta = f'{kind} · {n} {u["pg"]} · PDF · {u["lang"]["en"]} <span class="pcode">{u["post"]} 57100</span>'
    items = "".join(f'<li><a href="{pre}{x}">{lab[lang]}</a> · PDF · {u["lang"][xl]}</li>' for x, xl, lab in EXTRA)
    return (f'<article class="tnote" id="{NID}"><a href="{pre}{EN}"><img src="{pre}{img}" alt="{u["alt"]} {h2}" width="{w}" height="{h}" loading="lazy"></a>\n'
            f'<div><p class="meta">{meta}</p><h2>{h2}</h2>\n<p>{p}</p>\n<ul>{"".join(f"<li>{x}</li>" for x in lis)}</ul>\n'
            f'<p class="meta" style="margin-top:10px"><b>{u["more"]}</b></p>\n<ul>{items}</ul>\n'
            f'<p class="meta" style="margin-top:10px">{u["note"]} Solar ESS Working Group.</p>\n'
            f'<div class="acts"><a class="btn" href="{pre}{EN}">{u["open"]}</a><a class="btn ghost" href="{pre}{EN}" download>{u["dl"]}</a></div></div></article>\n')


for lang, path in (("en", "technical-notes.html"), ("th", "th/technical-notes.html")):
    f = ROOT / path
    s = f.read_text(encoding="utf-8")
    s = re.sub(r"<!--t1204-->.*?<!--/t1204-->\n?", "", s, flags=re.S)
    m = re.search(r'(<section class="topicsec" id="topic-design"><h2 class="th">[^<]*<small>)(\d+)( [^<]*</small></h2><div class="notes">\n?)', s)
    block = entry(lang)
    body_end = s.index("</section>", m.end())
    count = s[m.end():body_end].count('class="tnote"') + 1
    s = s[:m.start()] + m.group(1) + str(count) + m.group(3) + "<!--t1204-->" + block + "<!--/t1204-->\n" + s[m.end():]
    f.write_text(s, encoding="utf-8")
    print(path, "design now", count)
