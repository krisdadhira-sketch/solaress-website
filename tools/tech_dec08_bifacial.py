# -*- coding: utf-8 -*-
"""Technical page, Solar panels topic (8 Dec 2026): Bifacial panels and PID, a plain-language guide (EN + TH).
Kris: "generate solar ess pdf and translate into thai" -> "stage for publishing tomorrow night".
Source PDFs (Rev02_20261208, real Solar ESS logo in the header, made from the Claude Doc "Bifacial Panels and PID") are copied from PDF_SRC,
watermarked here (same mark as tools/clean_quote_pdf.py), and saved to downloads/ as _Rev02_WM_20261208.
No prices, names, customer details or exact locations in the guide.
Idempotent (<!--t1208pan--> markers). Run, then tools/build_share.py, tools/site_search.py, tools/analytics_tag.py."""
import os, re, subprocess
from pathlib import Path
import pymupdf as fitz

ROOT = Path(__file__).resolve().parents[1]
SRC = Path(os.environ.get("PDF_SRC", "/home/claude/pdfgen/out"))
D = "downloads/"
EN = D + "Solar-ESS-Bifacial-Panels-and-PID-Guide_Rev02_WM_20261208.pdf"
TH = D + "Solar-ESS-Bifacial-Panels-and-PID-Guide-TH_Rev02_WM_20261208.pdf"
SRC_FILES = {EN: "Solar_ESS_Bifacial_PID_Guide_EN_Rev02_20261208.pdf", TH: "Solar_ESS_Bifacial_PID_Guide_TH_Rev02_20261208.pdf"}
NID = "bifacial-panels-and-pid-guide"


def watermark(src, dst):
    d = fitz.open(src)
    for p in d:
        pr = p.rect
        c = fitz.Point(pr.width / 2, pr.height / 2)
        mat = fitz.Matrix(-30)
        p.insert_text(fitz.Point(c.x - 170, c.y + 20), "SOLAR ESS", fontsize=64, fontname="helv", color=(0.45, 0.45, 0.55),
                      fill_opacity=0.10, stroke_opacity=0.10, morph=(c, mat), overlay=True)
        p.insert_text(fitz.Point(c.x - 85, c.y + 55), "www.solaress.org", fontsize=20, fontname="helv", color=(0.36, 0.36, 0.84),
                      fill_opacity=0.14, stroke_opacity=0.14, morph=(c, mat), overlay=True)
    d.set_metadata({"title": "Bifacial Panels and PID - Solar ESS", "author": "Solar ESS Co. Ltd.", "subject": "www.solaress.org"})
    d.save(dst, garbage=4, deflate=True)


for dst, name in SRC_FILES.items():
    if not (ROOT / dst).exists():
        watermark(SRC / name, ROOT / dst)
        print("watermarked", dst)

T = {
 "en": ("Plain-language guide", "Bifacial panels and PID: what they really mean for your solar system",
        "A guide for homeowners and business owners. Bifacial panels only add real energy when light can reach the back: about 0–3% on a Thai home roof, 5–15% on raised carports and ground frames. PID is a slow, hidden power loss that Thailand's heat, humidity and coastal salt speed up; caught early it can be stopped, and often reversed.",
        ["Extra energy from bifacial panels by mounting type, from field research",
         "The three types of PID and which ones can be reversed",
         "Why encapsulant (POE vs EVA) matters more than dual glass",
         "Four real cases from field studies, each with a plain lesson",
         "Advice for Thai sites: home roofs, factories, carports, ground mounts, coastal resorts",
         "Seven common claims checked, and an 8-question buyer checklist"]),
 "th": ("คู่มือฉบับเข้าใจง่าย", "แผงโซลาร์สองหน้า (Bifacial) และ PID: มีผลกับระบบโซลาร์ของคุณอย่างไร",
        "คู่มือสำหรับเจ้าของบ้านและเจ้าของกิจการ แผงสองหน้าจะได้พลังงานเพิ่มจริงเมื่อแสงส่องถึงด้านหลังแผง บนหลังคาบ้านในไทยได้เพิ่มประมาณ 0–3% บนโรงจอดรถหรือโครงยกสูงบนพื้นได้ 5–15% ส่วน PID คือการสูญเสียกำลังผลิตอย่างช้า ๆ ที่มองไม่เห็น ซึ่งความร้อน ความชื้น และไอเกลือในไทยเร่งให้เกิดเร็วขึ้น หากตรวจพบเร็วจะหยุดได้ และมักแก้กลับได้",
        ["พลังงานที่ได้เพิ่มจากแผงสองหน้าตามรูปแบบการติดตั้ง จากงานวิจัยภาคสนาม",
         "PID สามชนิด และชนิดไหนแก้กลับได้",
         "ทำไมวัสดุห่อหุ้มเซลล์ (POE กับ EVA) สำคัญกว่ากระจกสองชั้น",
         "กรณีศึกษาจริง 4 กรณีจากงานวิจัยภาคสนาม พร้อมบทเรียน",
         "คำแนะนำสำหรับพื้นที่ในไทย: หลังคาบ้าน โรงงาน โรงจอดรถ ติดตั้งบนพื้น รีสอร์ตชายทะเล",
         "ตรวจสอบคำกล่าวอ้างที่พบบ่อย 7 ข้อ และรายการคำถาม 8 ข้อสำหรับผู้ซื้อ"]),
}
MAIN = {"en": EN, "th": TH}
OTHER = {"en": (TH, "th", "Guide in Thai (Rev02)"), "th": (EN, "en", "ฉบับภาษาอังกฤษ (Rev02)")}
UI = {"en": dict(open="Open the PDF", dl="Download", more="More documents", lang={"en": "English", "th": "Thai"}, pg="pages",
                 note="No prices, names or customer details.", alt="First page of"),
      "th": dict(open="เปิด PDF", dl="ดาวน์โหลด", more="เอกสารเพิ่มเติม", lang={"en": "ภาษาอังกฤษ", "th": "ภาษาไทย"}, pg="หน้า",
                 note="ไม่มีราคา ชื่อ หรือข้อมูลลูกค้า", alt="หน้าแรกของ")}


def thumb(lang, pdf):
    out = ROOT / "images" / f"note-{NID}{'' if lang == 'en' else '-th'}.jpg"
    if not out.exists():
        subprocess.run(["pdftoppm", "-r", "70", "-jpeg", "-jpegopt", "quality=85", "-f", "1", "-l", "1", "-singlefile",
                        str(ROOT / pdf), str(out.with_suffix(""))], check=True)
    r = fitz.open(ROOT / pdf)[0].rect
    return f"images/{out.name}", round(r.width * 70 / 72), round(r.height * 70 / 72)


def entry(lang):
    u = UI[lang]
    kind, h2, p, lis = T[lang]
    pre = "" if lang == "en" else "/"
    main = MAIN[lang]
    img, w, h = thumb(lang, main)
    n = len(fitz.open(ROOT / main))
    meta = f'{kind} · 8 Dec 2026 · {n} {u["pg"]} · PDF · {u["lang"][lang]}' if lang == "en" else f'{kind} · 8 ธ.ค. 2569 · {n} {u["pg"]} · PDF · {u["lang"][lang]}'
    ox, ol, olab = OTHER[lang]
    return (f'<article class="tnote" id="{NID}"><a href="{pre}{main}"><img src="{pre}{img}" alt="{u["alt"]} {h2}" width="{w}" height="{h}" loading="lazy"></a>\n'
            f'<div><p class="meta">{meta}</p><h2>{h2}</h2>\n<p>{p}</p>\n<ul>{"".join(f"<li>{x}</li>" for x in lis)}</ul>\n'
            f'<p class="meta" style="margin-top:10px"><b>{u["more"]}</b></p>\n<ul><li><a href="{pre}{ox}">{olab}</a> · PDF · {u["lang"][ol]}</li></ul>\n'
            f'<p class="meta" style="margin-top:10px">{u["note"]} Solar ESS Working Group.</p>\n'
            f'<div class="acts"><a class="btn" href="{pre}{main}">{u["open"]}</a><a class="btn ghost" href="{pre}{main}" download>{u["dl"]}</a></div></div></article>\n')


for lang, path in (("en", "technical-notes.html"), ("th", "th/technical-notes.html")):
    f = ROOT / path
    s = f.read_text(encoding="utf-8")
    s = re.sub(r"<!--t1208pan-->.*?<!--/t1208pan-->\n?", "", s, flags=re.S)
    m = re.search(r'(<section class="topicsec" id="topic-panels"><h2 class="th">[^<]*<small>)(\d+)( [^<]*</small></h2><div class="notes">\n?)', s)
    body_end = s.index("</section>", m.end())
    count = s[m.end():body_end].count('class="tnote"') + 1
    s = s[:m.start()] + m.group(1) + str(count) + m.group(3) + "<!--t1208pan-->" + entry(lang) + "<!--/t1208pan-->\n" + s[m.end():]
    f.write_text(s, encoding="utf-8")
    print(path, "panels now", count)
