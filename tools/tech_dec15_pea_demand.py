# -*- coding: utf-8 -*-
"""Technical page, System design & energy topic (15 Dec 2026): PEA peak demand charge explained (case study).
Kris: "publish this article tonight". Public version of the ROLLER 600 tariff report: site name removed
("a factory in northern Thailand"), PEA tariff figures are public rates; bill figures are estimates for an unnamed case.
EN page links the English PDF, TH page the Thai PDF. Idempotent (<!--t1215pea--> markers).
Run, then tools/site_search.py, tools/analytics_tag.py."""
import re, subprocess
from pathlib import Path
import pymupdf as fitz

ROOT = Path(__file__).resolve().parents[1]
PDF = {"en": "downloads/Solar-ESS-PEA-Peak-Demand-Explained-EN_Rev01_WM_20261215.pdf",
       "th": "downloads/Solar-ESS-PEA-Peak-Demand-Explained-TH_Rev01_WM_20261215.pdf"}
NID = "pea-peak-demand-charge-explained"

T = {
 "en": ("Tariff guide · case study", "PEA peak demand charge explained: why one 15-minute peak can cost more than the energy",
        "How PEA bills a medium business on the time-of-use tariff, applied to a factory whose 47 kW heated roller machine pushes it over 30 kW. One Wednesday warm-up at 09:00 sets a demand charge of about 9,870 baht a month, around half of the estimated bill. Moving that run to the weekend, when the whole day is off-peak, saves about half.",
        ["Small (Schedule 2) vs medium business (Schedule 3): the 30 kW threshold and how to return to Schedule 2",
         "Schedule 3.2 TOU rate table for each voltage level: demand charge (peak period only), peak and off-peak energy",
         "Peak 09:00–22:00 Mon–Fri; weekends and public holidays off-peak all day",
         "The 70% 12-month minimum charge, power factor charge, Ft and VAT",
         "Four options compared and six actions ranked by effect: move run days, cap the peak below 30 kW, heater savings, run in daylight"]),
 "th": ("คู่มืออัตราค่าไฟ · กรณีศึกษา", "อธิบายค่าความต้องการพลังไฟฟ้า กฟภ.: ทำไมพีค 15 นาทีเดียวจึงแพงกว่าค่าพลังงาน",
        "กฟภ. คิดค่าไฟกิจการขนาดกลางอัตรา TOU อย่างไร ยกตัวอย่างโรงงานที่เครื่องลูกกลิ้งความร้อน 47 kW ทำให้เกิน 30 kW การอุ่นเครื่องวันพุธเวลา 09:00 เพียงครั้งเดียวทำให้เกิดค่าความต้องการพลังไฟฟ้าราว 9,870 บาทต่อเดือน หรือราวครึ่งหนึ่งของค่าไฟโดยประมาณ การย้ายไปเดินเครื่องวันหยุดสุดสัปดาห์ซึ่งเป็น Off-peak ทั้งวัน ช่วยลดค่าไฟได้ราวครึ่งหนึ่ง",
        ["กิจการขนาดเล็ก (ประเภท 2) และขนาดกลาง (ประเภท 3): เกณฑ์ 30 kW และการกลับไปประเภท 2",
         "ตารางอัตรา TOU ประเภท 3.2 ทุกระดับแรงดัน: ค่าความต้องการพลังไฟฟ้า (เฉพาะช่วง Peak) ค่าพลังงาน Peak และ Off-peak",
         "Peak 09:00–22:00 จันทร์–ศุกร์ วันเสาร์ อาทิตย์ และวันหยุดราชการเป็น Off-peak ทั้งวัน",
         "ค่าไฟขั้นต่ำ 70% ย้อนหลัง 12 เดือน ค่าเพาเวอร์แฟคเตอร์ ค่า Ft และ VAT",
         "เปรียบเทียบ 4 ทางเลือก และ 6 คำแนะนำเรียงตามผล: ย้ายวันเดินเครื่อง จำกัดพีคต่ำกว่า 30 kW ลดพลังงานฮีตเตอร์ เดินเครื่องช่วงมีแดด"]),
}
UI = {"en": dict(open="Open PDF", dl="Download", pg="pages", lang="English (Thai on the Thai page)", note="Site name and customer details removed; bill figures are estimates.", alt="First page of", date="15 Dec 2026"),
      "th": dict(open="เปิด PDF", dl="ดาวน์โหลด", pg="หน้า", lang="ภาษาไทย", note="ไม่ระบุชื่อสถานที่และข้อมูลลูกค้า ตัวเลขค่าไฟเป็นการประมาณการ", alt="หน้าแรกของ", date="15 ธ.ค. 2569")}


def thumb(lang):
    out = ROOT / "images" / f"note-{NID}-{lang}.jpg"
    if not out.exists():
        subprocess.run(["pdftoppm", "-r", "50", "-jpeg", "-jpegopt", "quality=85", "-f", "1", "-l", "1", "-singlefile",
                        str(ROOT / PDF[lang]), str(out.with_suffix(""))], check=True)
    d = fitz.open(ROOT / PDF[lang]); r = d[0].rect
    return f"images/{out.name}", round(r.width * 50 / 72), round(r.height * 50 / 72), d.page_count


def entry(lang):
    u = UI[lang]; kind, h2, p, lis = T[lang]
    pre = "" if lang == "en" else "/"
    img, w, h, n = thumb(lang); pdf = PDF[lang]
    return (f'<article class="tnote" id="{NID}"><a href="{pre}{pdf}"><img src="{pre}{img}" alt="{u["alt"]} {h2}" width="{w}" height="{h}" loading="lazy"></a>\n'
            f'<div><p class="meta">{kind} · {u["date"]} · {n} {u["pg"]} · Rev01 · PDF · {u["lang"]}</p><h2>{h2}</h2>\n<p>{p}</p>\n'
            f'<ul>{"".join(f"<li>{x}</li>" for x in lis)}</ul>\n'
            f'<p class="meta" style="margin-top:10px">{u["note"]} Solar ESS Working Group.</p>\n'
            f'<div class="acts"><a class="btn" href="{pre}{pdf}">{u["open"]}</a><a class="btn ghost" href="{pre}{pdf}" download>{u["dl"]}</a></div></div></article>\n')


for lang, path in (("en", "technical-notes.html"), ("th", "th/technical-notes.html")):
    f = ROOT / path
    s = f.read_text(encoding="utf-8")
    s = re.sub(r"<!--t1215pea-->.*?<!--/t1215pea-->\n?", "", s, flags=re.S)
    m = re.search(r'(<section class="topicsec" id="topic-design"><h2 class="th">[^<]*<small>)(\d+)( [^<]*</small></h2><div class="notes">\n?)', s)
    body_end = s.index("</section>", m.end())
    count = s[m.end():body_end].count('class="tnote"') + 1
    s = s[:m.start()] + m.group(1) + str(count) + m.group(3) + "<!--t1215pea-->" + entry(lang) + "<!--/t1215pea-->\n" + s[m.end():]
    f.write_text(s, encoding="utf-8")
    print(path, "design now", count)
