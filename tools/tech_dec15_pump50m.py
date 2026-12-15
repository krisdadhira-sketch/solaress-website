# -*- coding: utf-8 -*-
"""Technical page, Safety & protection (15 Dec 2026): 350 W water pump on a 50 m supply line, two cable/RCBO options with BOM.
Kris: "please publish this article tonight". Public version: no prices, names or customer details. Idempotent (<!--t1215pump--> markers)."""
import re, subprocess
from pathlib import Path
import pymupdf as fitz

ROOT = Path(__file__).resolve().parents[1]
PDF = "downloads/Solar-ESS-350W-Pump-50m-Wiring-BOM_Rev01_WM_20261215.pdf"
NID = "water-pump-350w-50m-supply-line"

T = {
 "en": ("Wiring guide", "350 W water pump on a 50 m supply line: 2.5 mm² + 10 A RCBO or 4 mm² + 16 A RCBO",
        "Wiring diagram, technical comparison and bill of materials for feeding a 350 W automatic water pump (220 V, about 2.4 A running, about 10 A at start) over 50 m. Option A is enough for a line that feeds only the pump; Option B leaves room to add outdoor lights or sockets later.",
        ["Wiring from the load centre through a 30 mA Type C RCBO to the pump, with earthing",
         "Voltage drop over 50 m when running and at start for both cable sizes",
         "Why a 10 A Type C RCBO does not trip when the pump starts",
         "Bill of materials for both options: RCBO, VCT cable, conduit, junction box, ground rod",
         "Underground runs: conduit at least 30 cm deep, or NYY cable"]),
 "th": ("คู่มือเดินสาย", "ปั๊มน้ำ 350 W สายป้อนยาว 50 ม.: สาย 2.5 ตร.มม. + RCBO 10 A หรือ สาย 4 ตร.มม. + RCBO 16 A",
        "แผนผังการเดินสาย ตารางเปรียบเทียบทางเทคนิค และรายการวัสดุ สำหรับจ่ายไฟปั๊มน้ำอัตโนมัติ 350 W (220 V กระแสขณะทำงานราว 2.4 A ขณะสตาร์ทราว 10 A) ระยะ 50 ม. ทางเลือก A เพียงพอสำหรับสายที่จ่ายเฉพาะปั๊ม ทางเลือก B เผื่อเพิ่มไฟสนามหรือเต้ารับภายนอกในอนาคต (เอกสารภาษาอังกฤษ)",
        ["การเดินสายจากตู้ไฟผ่าน RCBO 30 mA Type C ไปยังปั๊ม พร้อมระบบกราวด์",
         "แรงดันตกระยะ 50 ม. ขณะทำงานและขณะสตาร์ท ของสายทั้ง 2 ขนาด",
         "ทำไม RCBO 10 A Type C จึงไม่ตัดตอนปั๊มสตาร์ท",
         "รายการวัสดุทั้ง 2 ทางเลือก: RCBO สาย VCT ท่อร้อยสาย กล่องต่อสาย หลักดิน",
         "การเดินสายใต้ดิน: ร้อยท่อฝังลึกอย่างน้อย 30 ซม. หรือใช้สาย NYY"]),
}
UI = {"en": dict(open="Open PDF", dl="Download", pg="pages", lang="English", note="No prices, names or customer details.", alt="First page of", date="15 Dec 2026"),
      "th": dict(open="เปิด PDF", dl="ดาวน์โหลด", pg="หน้า", lang="ภาษาอังกฤษ", note="ไม่มีราคา ชื่อ หรือข้อมูลลูกค้า", alt="หน้าแรกของ", date="15 ธ.ค. 2569")}


def thumb():
    out = ROOT / "images" / f"note-{NID}.jpg"
    if not out.exists():
        subprocess.run(["pdftoppm", "-r", "50", "-jpeg", "-jpegopt", "quality=85", "-f", "1", "-l", "1", "-singlefile",
                        str(ROOT / PDF), str(out.with_suffix(""))], check=True)
    r = fitz.open(ROOT / PDF)[0].rect
    return f"images/{out.name}", round(r.width * 50 / 72), round(r.height * 50 / 72)


def entry(lang):
    u = UI[lang]; kind, h2, p, lis = T[lang]
    pre = "" if lang == "en" else "/"
    img, w, h = thumb()
    return (f'<article class="tnote" id="{NID}"><a href="{pre}{PDF}"><img src="{pre}{img}" alt="{u["alt"]} {h2}" width="{w}" height="{h}" loading="lazy"></a>\n'
            f'<div><p class="meta">{kind} · {u["date"]} · 3 {u["pg"]} · Rev01 · PDF · {u["lang"]}</p><h2>{h2}</h2>\n<p>{p}</p>\n'
            f'<ul>{"".join(f"<li>{x}</li>" for x in lis)}</ul>\n'
            f'<p class="meta" style="margin-top:10px">{u["note"]} Solar ESS Working Group.</p>\n'
            f'<div class="acts"><a class="btn" href="{pre}{PDF}">{u["open"]}</a><a class="btn ghost" href="{pre}{PDF}" download>{u["dl"]}</a></div></div></article>\n')


for lang, path in (("en", "technical-notes.html"), ("th", "th/technical-notes.html")):
    f = ROOT / path
    s = f.read_text(encoding="utf-8")
    s = re.sub(r"<!--t1215pump-->.*?<!--/t1215pump-->\n?", "", s, flags=re.S)
    m = re.search(r'(<section class="topicsec" id="topic-safety"><h2 class="th">[^<]*<small>)(\d+)( [^<]*</small></h2><div class="notes">\n?)', s)
    body_end = s.index("</section>", m.end())
    count = s[m.end():body_end].count('class="tnote"') + 1
    s = s[:m.start()] + m.group(1) + str(count) + m.group(3) + "<!--t1215pump-->" + entry(lang) + "<!--/t1215pump-->\n" + s[m.end():]
    f.write_text(s, encoding="utf-8")
    print(path, "safety now", count)
