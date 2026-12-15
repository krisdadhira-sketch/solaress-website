# -*- coding: utf-8 -*-
"""Technical page, System design topic (15 Dec 2026): how AC coupling works, with history and references (EN illustrated, Rev02 WM).
Kris: "publish tonight". No prices, customer names or locations. Idempotent (<!--t1215acc--> markers)."""
import re, subprocess
from pathlib import Path
import pymupdf as fitz

ROOT = Path(__file__).resolve().parents[1]
PDF = "downloads/Solar-ESS-AC-Coupling-Explained_Rev02_WM_20261215.pdf"
NID = "ac-coupling-explained"

T = {
 "en": ("Technical review", "How AC coupling works: solar, battery and the hybrid inverter",
        "In an AC-coupled system the panels feed a separate on-grid inverter, and the hybrid inverter charges the battery from the surplus on the AC side. Using a real two-inverter plant, this review shows how solar, battery and grid share the load through the day, what happens in a power cut, and how the idea began in Kassel, Germany, in the 1990s. Illustrated, with 12 references.",
        ["Why the monitoring shows PV 0 kWh but AC Coupled 25 kWh, and how to read the screen",
         "A day in five steps: solar to loads, surplus to battery, battery in the evening, grid only for gaps",
         "AC vs DC coupling: retrofit, efficiency (5–10% loss on stored energy), expansion and power cuts",
         "Grid side vs backup port: why solar stops in a power cut and how to keep it running",
         "History: ISET, the University of Kassel and SMA; first systems on Kythnos Island in 2001; droop mode and frequency shift control"]),
 "th": ("บทวิเคราะห์ทางเทคนิค", "AC Coupling ทำงานอย่างไร: โซลาร์ แบตเตอรี่ และไฮบริดอินเวอร์เตอร์",
        "ในระบบ AC Coupling แผงโซลาร์ต่อเข้ากับออนกริดอินเวอร์เตอร์แยกต่างหาก และไฮบริดอินเวอร์เตอร์นำไฟส่วนเกินฝั่ง AC มาชาร์จแบตเตอรี่ บทวิเคราะห์นี้ใช้ข้อมูลจริงจากระบบที่มีอินเวอร์เตอร์ 2 เครื่อง แสดงการแบ่งโหลดระหว่างโซลาร์ แบตเตอรี่ และกริดตลอดวัน สิ่งที่เกิดขึ้นเมื่อไฟดับ และที่มาของแนวคิดนี้จากเมืองคัสเซิล ประเทศเยอรมนี ในทศวรรษ 1990 พร้อมภาพประกอบและเอกสารอ้างอิง 12 รายการ",
        ["ทำไมหน้าจอแสดง PV 0 kWh แต่ AC Coupled 25 kWh และวิธีอ่านหน้าจอ",
         "หนึ่งวันใน 5 ขั้นตอน: โซลาร์จ่ายโหลด ส่วนเกินเข้าแบตเตอรี่ แบตเตอรี่จ่ายช่วงค่ำ กริดเสริมเฉพาะส่วนที่ขาด",
         "AC Coupling เทียบ DC Coupling: การติดตั้งเพิ่ม ประสิทธิภาพ (สูญเสีย 5–10% สำหรับไฟที่เก็บ) การขยายระบบ และกรณีไฟดับ",
         "ต่อฝั่งกริด เทียบกับต่อพอร์ต Backup: ทำไมโซลาร์หยุดเมื่อไฟดับ และวิธีให้ทำงานต่อ",
         "ประวัติ: ISET มหาวิทยาลัยคัสเซิล และ SMA ระบบแรกบนเกาะคิทนอส ปี 2001 การควบคุมแบบ Droop และ Frequency Shift"]),
}
UI = {"en": dict(open="Open PDF", dl="Download", pg="pages", lang="English", note="By Solar ESS Working Group.", alt="First page of", date="15 Dec 2026"),
      "th": dict(open="เปิด PDF", dl="ดาวน์โหลด", pg="หน้า", lang="ภาษาอังกฤษ", note="โดย คณะทำงาน Solar ESS", alt="หน้าแรกของ", date="15 ธ.ค. 2569")}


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
            f'<div><p class="meta">{kind} · {u["date"]} · 5 {u["pg"]} · Rev02 · PDF · {u["lang"]}</p><h2>{h2}</h2>\n<p>{p}</p>\n'
            f'<ul>{"".join(f"<li>{x}</li>" for x in lis)}</ul>\n'
            f'<p class="meta" style="margin-top:10px">{u["note"]}</p>\n'
            f'<div class="acts"><a class="btn" href="{pre}{PDF}">{u["open"]}</a><a class="btn ghost" href="{pre}{PDF}" download>{u["dl"]}</a></div></div></article>\n')


for lang, path in (("en", "technical-notes.html"), ("th", "th/technical-notes.html")):
    f = ROOT / path
    s = f.read_text(encoding="utf-8")
    s = re.sub(r"<!--t1215acc-->.*?<!--/t1215acc-->\n?", "", s, flags=re.S)
    m = re.search(r'(<section class="topicsec" id="topic-design"><h2 class="th">[^<]*<small>)(\d+)( [^<]*</small></h2><div class="notes">\n?)', s)
    body_end = s.index("</section>", m.end())
    count = s[m.end():body_end].count('class="tnote"') + 1
    s = s[:m.start()] + m.group(1) + str(count) + m.group(3) + "<!--t1215acc-->" + entry(lang) + "<!--/t1215acc-->\n" + s[m.end():]
    f.write_text(s, encoding="utf-8")
    print(path, "design now", count)
