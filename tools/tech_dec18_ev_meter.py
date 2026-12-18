# -*- coding: utf-8 -*-
"""Technical > Safety & protection (18 Dec 2026): guide to upgrading the PEA meter for a home EV charger. EN PDF on the EN
page, TH PDF on the TH page. Between <!--t1218ev--> markers at the top of #topic-safety. Idempotent.
Run: python3 tools/tech_dec18_ev_meter.py && python3 tools/news_latest.py && python3 tools/site_search.py"""
import re, subprocess
from pathlib import Path
from PIL import Image
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
NID = "ev-charger-meter-upgrade-pea"
E = dict(pdf="Solar-ESS-EV-Charger-Meter-Upgrade-PEA-Guide_Rev01_WM_20261218.pdf", kind="Illustrated guide",
 h2="Upgrading your electricity meter for a home EV charger (PEA areas)",
 p="Which meter size a wallbox needs, why most homes must upgrade, the TOU and second-meter options, the five steps with PEA, the wiring to have ready, the documents and the costs.",
 lis=["1-phase 30(100)A or 3-phase 15(45)A: what the numbers mean and which to choose", "TOU meter: new PEA fees and On-Peak / Off-Peak hours", "Dedicated circuit, RCD Type B and earthing, with a wiring diagram", "Document checklists for individuals and companies, and 9 references"],
 open="Open PDF", dl="Download", pg="pages", lang="English", note="By Solar ESS Working Group.", alt="First page of", date="18 Dec 2026")
T = dict(pdf="Solar-ESS-EV-Charger-Meter-Upgrade-PEA-Guide-TH_Rev01_WM_20261218.pdf", kind="คู่มือภาพประกอบ",
 h2="ขยายมิเตอร์ไฟฟ้าเพื่อติดตั้งเครื่องชาร์จ EV ที่บ้าน (เขต กฟภ.)",
 p="ต้องใช้มิเตอร์ขนาดไหน ทำไมบ้านส่วนใหญ่ต้องขยาย ทางเลือกมิเตอร์ TOU และมิเตอร์ตัวที่ 2 ขั้นตอน 5 ข้อกับ กฟภ. ระบบไฟที่ต้องเตรียม เอกสาร และค่าใช้จ่าย",
 lis=["1 เฟส 30(100)A หรือ 3 เฟส 15(45)A: ตัวเลขหมายถึงอะไร และควรเลือกแบบไหน", "มิเตอร์ TOU: ค่าติดตั้งใหม่ของ กฟภ. และช่วงเวลา On-Peak / Off-Peak", "วงจรเฉพาะ RCD Type B และระบบสายดิน พร้อมแผนผังการเดินสาย", "รายการเอกสารสำหรับบุคคลธรรมดาและนิติบุคคล พร้อมเอกสารอ้างอิง 9 รายการ"],
 open="เปิด PDF", dl="ดาวน์โหลด", pg="หน้า", lang="ภาษาไทย", note="โดย คณะทำงาน Solar ESS", alt="หน้าแรกของ", date="18 ธ.ค. 2569")


def entry(u, img_name):
    path = ROOT / "downloads" / u["pdf"]; img = ROOT / "images" / img_name
    if not img.exists():
        subprocess.run(["pdftoppm", "-scale-to", "585", "-jpeg", "-jpegopt", "quality=85", "-f", "1", "-l", "1", "-singlefile", str(path), str(img.with_suffix(""))], check=True)
    w, h = Image.open(img).size; href = f"/downloads/{u['pdf']}"
    return (f'<article class="tnote" id="{NID}"><a href="{href}"><img src="/images/{img.name}" alt="{u["alt"]} {u["h2"]}" width="{w}" height="{h}" loading="lazy"></a>\n'
            f'<div><p class="meta">{u["kind"]} · {u["date"]} · {len(PdfReader(path).pages)} {u["pg"]} · Rev01 · PDF · {u["lang"]}</p><h2>{u["h2"]}</h2>\n<p>{u["p"]}</p>\n<ul>{"".join(f"<li>{x}</li>" for x in u["lis"])}</ul>\n'
            f'<p class="meta" style="margin-top:10px">{u["note"]}</p>\n'
            f'<div class="acts"><a class="btn" href="{href}">{u["open"]}</a><a class="btn ghost" href="{href}" download>{u["dl"]}</a></div></div></article>\n')


if __name__ == "__main__":
    for u, name, img in ((E, "technical-notes.html", f"note-{NID}.jpg"), (T, "th/technical-notes.html", f"note-{NID}-th.jpg")):
        f = ROOT / name; s = f.read_text(encoding="utf-8")
        s = re.sub(r"<!--t1218ev-->.*?<!--/t1218ev-->\n?", "", s, flags=re.S)
        m = re.search(r'(<section class="topicsec" id="topic-safety"><h2 class="th">[^<]*<small>)(\d+)( [^<]*</small></h2><div class="notes">\n?)', s)
        c = s[m.end():s.index("</section>", m.end())].count('class="tnote"') + 1
        s = s[:m.start()] + m[1] + str(c) + m[3] + "<!--t1218ev-->" + entry(u, img) + "<!--/t1218ev-->\n" + s[m.end():]
        f.write_text(s, encoding="utf-8"); print(name, "safety now", c)
