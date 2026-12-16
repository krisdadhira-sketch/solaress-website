# -*- coding: utf-8 -*-
"""Technical page, System design topic (17 Dec 2026): five AC-coupling design papers and one sample SLD (EN PDFs).
Kris, 16 Dec 2026: "publish all articles created tonight for tomorrow night". Latest revision of each only.
No prices, customer names, locations or supplier names. Idempotent (<!--t1217acs--> markers)."""
import re, subprocess
from pathlib import Path
import pymupdf as fitz

ROOT = Path(__file__).resolve().parents[1]
A = "downloads/Solar-ESS-AC-Coupling-"
# newest first: id, pdf, rev, en(kind, title, text, bullets), th(...)
N = [
 ("sld-offgrid-ac-coupled", "downloads/Solar-ESS-Sample-SLD-Offgrid-AC-Coupled_Rev02_WM_20261216.pdf", "Rev02",
  ("Sample drawing", "Single-line diagram: off-grid AC-coupled system, 33.8 kWp and 64 kWh",
   "An A3 sample drawing of a single-phase off-grid system: one 16 kW hybrid inverter with three AC-coupled solar sources, a battery bank and a generator through an ATS. The second sheet lists breakers, cables and settings. Sample only, not for construction.",
   ["Breaker, cable and earth sizes for every circuit", "A frequency and voltage relay with a contactor as the safety backup", "Why DC string breakers should be 25 A for 650 W panels", "A checklist to verify on site before work"]),
  ("แบบตัวอย่าง", "ไดอะแกรมเส้นเดียว (SLD): ระบบออฟกริดแบบ AC Coupling 33.8 kWp แบตเตอรี่ 64 kWh",
   "แบบตัวอย่างขนาด A3 ของระบบออฟกริด 1 เฟส ใช้ไฮบริดอินเวอร์เตอร์ 16 kW หนึ่งเครื่อง ร่วมกับแหล่งโซลาร์ที่ต่อแบบ AC Coupling สามชุด แบตเตอรี่ และเครื่องปั่นไฟผ่าน ATS แผ่นที่สองเป็นตารางเบรกเกอร์ สายไฟ และค่าตั้ง เป็นแบบตัวอย่างเท่านั้น ไม่ใช้สำหรับก่อสร้าง",
   ["ขนาดเบรกเกอร์ สายไฟ และสายดินของทุกวงจร", "รีเลย์ความถี่และแรงดันพร้อมคอนแทคเตอร์ เป็นระบบป้องกันสำรอง", "ทำไมเบรกเกอร์ DC ของสตริงแผง 650 W ควรเป็น 25 A", "รายการที่ต้องตรวจสอบหน้างานก่อนเริ่มทำงาน"])),
 ("ac-coupling-mixed-inverters", A + "Mixed-Inverters-Offgrid_Rev11_WM_20261216.pdf", "Rev11",
  ("Design paper", "Off-grid AC coupling with mixed inverters and microinverters",
   "Can one off-grid hybrid inverter run string inverters and microinverters of different brands? This paper works through a 16 kW hybrid with 14.4 kW of AC-coupled solar: the size limit, matching 650 W panels to each inverter, and how each one must cut back when the battery is full.",
   ["Why 14.4 kW fits on a 16 kW inverter, and why nothing more should be added", "Panel current and voltage checked against each inverter's limits", "Starting frequency settings for each unit, to be tested on site", "More panels do not mean more power at night: storage options"]),
  ("เอกสารออกแบบ", "AC Coupling แบบออฟกริด เมื่อใช้อินเวอร์เตอร์หลายยี่ห้อร่วมกับไมโครอินเวอร์เตอร์",
   "ไฮบริดอินเวอร์เตอร์ออฟกริดเครื่องเดียว ใช้ร่วมกับสตริงอินเวอร์เตอร์และไมโครอินเวอร์เตอร์ต่างยี่ห้อได้หรือไม่ เอกสารนี้คำนวณจากไฮบริด 16 kW กับโซลาร์แบบ AC Coupling 14.4 kW ทั้งขีดจำกัดขนาด การจับคู่แผง 650 W กับอินเวอร์เตอร์แต่ละเครื่อง และการลดกำลังเมื่อแบตเตอรี่เต็ม",
   ["ทำไม 14.4 kW จึงต่อกับอินเวอร์เตอร์ 16 kW ได้ และทำไมไม่ควรเพิ่มอีก", "ตรวจกระแสและแรงดันของแผงเทียบกับขีดจำกัดของอินเวอร์เตอร์แต่ละเครื่อง", "ค่าตั้งความถี่เริ่มต้นของแต่ละเครื่อง ต้องทดสอบหน้างาน", "แผงเพิ่มไม่ได้แปลว่ามีไฟกลางคืนเพิ่ม: ทางเลือกเพิ่มแบตเตอรี่"])),
 ("ac-coupling-pairs", A + "1-to-6-Pairs-Offgrid_Rev06_WM_20261216.pdf", "Rev06",
  ("Design paper", "Off-grid AC coupling in pairs: growing from 16 kW to 96 kW",
   "A building-block design: one 16 kW hybrid inverter plus one 10 kW AC-coupled inverter make a pair, and equal pairs are added up to six. With a size table from one to six pairs and diagrams for single-phase and three-phase.",
   ["Power, solar, storage and current for one to six pairs", "Why three-phase is the better choice from four pairs: 226 A per phase instead of 678 A", "Why each coupled inverter has its own meter", "What to prepare now so that pairs can be added later"]),
  ("เอกสารออกแบบ", "AC Coupling แบบออฟกริดเป็นคู่: ขยายระบบจาก 16 kW ถึง 96 kW",
   "การออกแบบเป็นชุด ไฮบริดอินเวอร์เตอร์ 16 kW หนึ่งเครื่องกับอินเวอร์เตอร์แบบ AC Coupling 10 kW หนึ่งเครื่องเป็นหนึ่งคู่ และเพิ่มคู่ที่เหมือนกันได้ถึงหกคู่ พร้อมตารางขนาดตั้งแต่หนึ่งถึงหกคู่ และแผนผังทั้งแบบ 1 เฟสและ 3 เฟส",
   ["กำลังไฟ โซลาร์ แบตเตอรี่ และกระแส ตั้งแต่หนึ่งถึงหกคู่", "ทำไมตั้งแต่สี่คู่ขึ้นไปควรใช้ 3 เฟส: 226 A ต่อเฟส แทน 678 A", "ทำไมอินเวอร์เตอร์ที่ต่อแบบ AC Coupling แต่ละเครื่องต้องมีมิเตอร์ของตัวเอง", "สิ่งที่ควรเตรียมไว้ก่อน เพื่อเพิ่มคู่ได้ในภายหลัง"])),
 ("ac-coupling-1phase-offgrid", A + "1-Phase-Offgrid_Rev05_WM_20261216.pdf", "Rev05",
  ("Design paper", "Off-grid single-phase AC coupling: three hybrids in parallel, 48 kW",
   "Three 16 kW hybrid inverters work in parallel as one 230 V supply, each with a 10 kW AC-coupled inverter that has its own battery. 78 kWp of solar and 240 kWh of storage, with the limits that matter.",
   ["How three inverters make one supply", "Busbar current up to 339 A, and what that means for the board", "Why the batteries on the coupled inverters are not a second backup", "Real battery sizes closest to 16 kWh"]),
  ("เอกสารออกแบบ", "AC Coupling ออฟกริด 1 เฟส: ไฮบริดสามเครื่องต่อขนาน 48 kW",
   "ไฮบริดอินเวอร์เตอร์ 16 kW สามเครื่องต่อขนานเป็นแหล่งจ่าย 230 V เดียวกัน แต่ละเครื่องจับคู่กับอินเวอร์เตอร์แบบ AC Coupling 10 kW ที่มีแบตเตอรี่ของตัวเอง รวมโซลาร์ 78 kWp แบตเตอรี่ 240 kWh พร้อมข้อจำกัดที่ต้องรู้",
   ["อินเวอร์เตอร์สามเครื่องทำงานเป็นแหล่งจ่ายเดียวได้อย่างไร", "กระแสบัสบาร์สูงสุด 339 A และผลต่อการเลือกตู้ไฟ", "ทำไมแบตเตอรี่ของอินเวอร์เตอร์ที่ต่อแบบ AC Coupling จึงไม่ใช่ไฟสำรองชุดที่สอง", "ขนาดแบตเตอรี่จริงที่ใกล้เคียง 16 kWh"])),
 ("ac-coupling-3phase-offgrid", A + "3-Phase-Offgrid_Rev04_WM_20261216.pdf", "Rev04",
  ("Design paper", "Off-grid three-phase AC coupling: can a hybrid run a grid-tied inverter?",
   "Yes, if the settings are right. With no utility grid, three single-phase hybrid inverters make L1, L2 and L3, and grid-tied inverters connect to that supply. This paper explains the size rule, frequency control and what happens when a battery is full or flat.",
   ["How three single-phase inverters make a three-phase supply", "Frequency control: the signal that slows the solar down", "Why one full battery can cut back solar on all three phases", "What to check before installation"]),
  ("เอกสารออกแบบ", "AC Coupling ออฟกริด 3 เฟส: ไฮบริดจ่ายไฟให้อินเวอร์เตอร์แบบออนกริดทำงานได้หรือไม่",
   "ได้ ถ้าตั้งค่าถูกต้อง เมื่อไม่มีไฟจากการไฟฟ้า ไฮบริดอินเวอร์เตอร์ 1 เฟสสามเครื่องสร้าง L1 L2 และ L3 แล้วอินเวอร์เตอร์แบบออนกริดต่อเข้ากับแหล่งจ่ายนั้น เอกสารนี้อธิบายกฎเรื่องขนาด การควบคุมด้วยความถี่ และสิ่งที่เกิดขึ้นเมื่อแบตเตอรี่เต็มหรือหมด",
   ["อินเวอร์เตอร์ 1 เฟสสามเครื่องสร้างไฟ 3 เฟสได้อย่างไร", "การควบคุมด้วยความถี่: สัญญาณที่สั่งให้โซลาร์ลดกำลัง", "ทำไมแบตเตอรี่เต็มเพียงเฟสเดียวทำให้โซลาร์ลดกำลังทั้งสามเฟส", "สิ่งที่ต้องตรวจสอบก่อนติดตั้ง"])),
 ("ac-coupling-3phase-grid", A + "3-Phase-With-Grid_Rev03_WM_20261216.pdf", "Rev03",
  ("Design paper", "Three-phase AC coupling with the grid: 48 kW and 240 kWh",
   "Three 16 kW single-phase hybrid inverters form a three-phase system, with a 5 kW on-grid inverter and an 8 kW hybrid AC-coupled on each phase. It shows where to connect them so that solar keeps running in a power cut.",
   ["The whole system on one page", "13 kW coupled on a 16 kW phase: why the margin matters", "Grid side or backup side: the difference in a power cut", "Export to the grid: what needs its own limiter"]),
  ("เอกสารออกแบบ", "AC Coupling 3 เฟสที่ต่อกับการไฟฟ้า: 48 kW แบตเตอรี่ 240 kWh",
   "ไฮบริดอินเวอร์เตอร์ 1 เฟส 16 kW สามเครื่องประกอบเป็นระบบ 3 เฟส แต่ละเฟสมีอินเวอร์เตอร์ออนกริด 5 kW และไฮบริด 8 kW ต่อแบบ AC Coupling แสดงจุดต่อที่ทำให้โซลาร์ทำงานต่อได้เมื่อไฟดับ",
   ["ทั้งระบบในหน้าเดียว", "ต่อร่วม 13 kW บนเฟสที่มี 16 kW: ทำไมต้องมีส่วนเผื่อ", "ต่อฝั่งกริดหรือฝั่งแบ็กอัพ: ต่างกันอย่างไรเมื่อไฟดับ", "การไหลย้อนเข้ากริด: อุปกรณ์ใดต้องมีตัวจำกัดของตัวเอง"])),
]
UI = {"en": dict(open="Open PDF", dl="Download", pg="pages", lang="English", note="By Solar ESS Working Group.", alt="First page of", date="17 Dec 2026"),
      "th": dict(open="เปิด PDF", dl="ดาวน์โหลด", pg="หน้า", lang="ภาษาอังกฤษ", note="โดย คณะทำงาน Solar ESS", alt="หน้าแรกของ", date="17 ธ.ค. 2569")}


def entry(n, lang):
    nid, pdf, rev, en, th = n
    u = UI[lang]; kind, h2, p, lis = en if lang == "en" else th
    pre = "" if lang == "en" else "/"
    out = ROOT / "images" / f"note-{nid}.jpg"
    doc = fitz.open(ROOT / pdf); r = doc[0].rect
    dpi = 50 if r.width < 700 else 35
    if not out.exists():
        subprocess.run(["pdftoppm", "-r", str(dpi), "-jpeg", "-jpegopt", "quality=85", "-f", "1", "-l", "1", "-singlefile",
                        str(ROOT / pdf), str(out.with_suffix(""))], check=True)
    px = fitz.Pixmap(str(out))
    return (f'<article class="tnote" id="{nid}"><a href="{pre}{pdf}"><img src="{pre}images/{out.name}" alt="{u["alt"]} {h2}" width="{px.width}" height="{px.height}" loading="lazy"></a>\n'
            f'<div><p class="meta">{kind} · {u["date"]} · {len(doc)} {u["pg"]} · {rev} · PDF · {u["lang"]}</p><h2>{h2}</h2>\n<p>{p}</p>\n'
            f'<ul>{"".join(f"<li>{x}</li>" for x in lis)}</ul>\n'
            f'<p class="meta" style="margin-top:10px">{u["note"]}</p>\n'
            f'<div class="acts"><a class="btn" href="{pre}{pdf}">{u["open"]}</a><a class="btn ghost" href="{pre}{pdf}" download>{u["dl"]}</a></div></div></article>\n')


if __name__ == "__main__":
    for lang, path in (("en", "technical-notes.html"), ("th", "th/technical-notes.html")):
        f = ROOT / path
        s = f.read_text(encoding="utf-8")
        s = re.sub(r"<!--t1217acs-->.*?<!--/t1217acs-->\n?", "", s, flags=re.S)
        m = re.search(r'(<section class="topicsec" id="topic-design"><h2 class="th">[^<]*<small>)(\d+)( [^<]*</small></h2><div class="notes">\n?)', s)
        end = s.index("</section>", m.end())
        count = s[m.end():end].count('class="tnote"') + len(N)
        s = s[:m.start()] + m.group(1) + str(count) + m.group(3) + "<!--t1217acs-->" + "".join(entry(n, lang) for n in N) + "<!--/t1217acs-->\n" + s[m.end():]
        f.write_text(s, encoding="utf-8")
        print(path, "design now", count)
