# -*- coding: utf-8 -*-
"""Technical > Safety (23 Dec 2026): HE100 motor drive and ATS wiring guide.
EN PDF on the EN page, TH PDF on the TH page. Between <!--t1223wir--> markers. Idempotent."""
import re, subprocess
from pathlib import Path
from PIL import Image
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
NID = "he100-motor-drive-and-ats-wiring-guide"
E = dict(pdf="Solar-ESS-HE100-Drive-and-ATS-Wiring-Guide_Rev02_WM_20261223.pdf", kind="Wiring guide",
 h2="How to wire an HE100 motor drive and an automatic transfer switch (ATS)",
 p="Clear colour diagrams and numbered steps for the HE100 AC drive, 1-phase and 3-phase, and for a 2-pole or 4-pole DIN-rail ATS. General guidance only; a qualified electrician must do the work and the full manuals take priority.",
 lis=["Power wiring for the 220 V and 380 V drives, in Thai standard wire colours", "Control wiring: run switch, speed knob, sensor, relay and RS485", "ATS wiring with main supply A and backup supply B", "Using the ATS and drive together, and checks before switching on"],
 open="Open PDF", dl="Download", pg="pages", lang="English", note="By Solar ESS Working Group.", alt="First page of", date="23 Dec 2026")
T = dict(pdf="Solar-ESS-HE100-Drive-and-ATS-Wiring-Guide-TH_Rev02_WM_20261223.pdf", kind="คู่มือต่อสาย",
 h2="วิธีต่อสายไดรฟ์มอเตอร์ HE100 และสวิตช์สลับแหล่งจ่ายอัตโนมัติ (ATS)",
 p="ภาพวงจรสีและขั้นตอนการต่อสายไดรฟ์ HE100 ทั้งรุ่น 1 เฟสและ 3 เฟส พร้อม ATS แบบติดราง DIN 2 โพลและ 4 โพล เป็นแนวทางทั่วไป งานนี้ต้องทำโดยช่างไฟฟ้าที่มีคุณสมบัติ และให้ยึดคู่มือฉบับเต็มเป็นหลัก",
 lis=["สายกำลังของไดรฟ์ 220 V และ 380 V ตามสีสายมาตรฐานไทย", "สายควบคุม: สวิตช์เดินเครื่อง ปุ่มปรับความเร็ว เซนเซอร์ รีเลย์ และ RS485", "การต่อ ATS กับแหล่ง A (ไฟหลัก) และแหล่ง B (ไฟสำรอง)", "การใช้ ATS ร่วมกับไดรฟ์ และรายการตรวจก่อนเปิดไฟ"],
 open="เปิด PDF", dl="ดาวน์โหลด", pg="หน้า", lang="ภาษาไทย", note="โดย คณะทำงาน โซลาร์ เอสส์", alt="หน้าแรกของ", date="23 ธ.ค. 2569")


def entry(u, img_name):
    path = ROOT / "downloads" / u["pdf"]; img = ROOT / "images" / img_name
    if not img.exists():
        subprocess.run(["pdftoppm", "-scale-to", "585", "-jpeg", "-jpegopt", "quality=85", "-f", "1", "-l", "1", "-singlefile", str(path), str(img.with_suffix(""))], check=True)
    w, h = Image.open(img).size; href = f"/downloads/{u['pdf']}"
    return (f'<article class="tnote" id="{NID}"><a href="{href}"><img src="/images/{img.name}" alt="{u["alt"]} {u["h2"]}" width="{w}" height="{h}" loading="lazy"></a>\n'
            f'<div><p class="meta">{u["kind"]} · {u["date"]} · {len(PdfReader(path).pages)} {u["pg"]} · Rev02 · PDF · {u["lang"]}</p><h2>{u["h2"]}</h2>\n<p>{u["p"]}</p>\n<ul>{"".join(f"<li>{x}</li>" for x in u["lis"])}</ul>\n'
            f'<p class="meta" style="margin-top:10px">{u["note"]}</p>\n'
            f'<div class="acts"><a class="btn" href="{href}">{u["open"]}</a><a class="btn ghost" href="{href}" download>{u["dl"]}</a></div></div></article>\n')


if __name__ == "__main__":
    for u, name, img in ((E, "technical-notes.html", f"note-{NID}.jpg"), (T, "th/technical-notes.html", f"note-{NID}-th.jpg")):
        f = ROOT / name; s = f.read_text(encoding="utf-8")
        s = re.sub(r"<!--t1223wir-->.*?<!--/t1223wir-->\n?", "", s, flags=re.S)
        m = re.search(r'(<section class="topicsec" id="topic-safety"><h2 class="th">[^<]*<small>)(\d+)( [^<]*</small></h2><div class="notes">\n?)', s)
        c = s[m.end():s.index("</section>", m.end())].count('class="tnote"') + 1
        s = s[:m.start()] + m[1] + str(c) + m[3] + "<!--t1223wir-->" + entry(u, img) + "<!--/t1223wir-->\n" + s[m.end():]
        f.write_text(s, encoding="utf-8"); print(name, "safety now", c)
