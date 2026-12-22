# -*- coding: utf-8 -*-
"""Technical > Safety & protection (23 Dec 2026): breaker guide, MCB or MCCB, 1-phase hybrid/off-grid 6-16 kW.
EN PDF on the EN page, TH PDF on the TH page. No prices, no supplier names. Between <!--t1223brk--> markers. Idempotent."""
import re, subprocess
from pathlib import Path
from PIL import Image
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
NID = "breaker-guide-mcb-or-mccb-6-16kw"
E = dict(pdf="Solar-ESS-Breaker-Selection-Guide-6-16kW-1P_Rev03_WM_20261223.pdf", kind="Selection guide",
 h2="MCB or MCCB? Breaker guide for 6 to 16 kW single-phase hybrid and off-grid inverters",
 p="Which breaker to use on the battery, grid, backup and solar sides of a 48 V hybrid system, with suggested sizes for each inverter from 6 to 16 kW. General guidance only; a qualified electrician must confirm the design for each site.",
 lis=["Why a 48 V battery needs a DC MCCB: 135 to 290 A", "Size table for 6, 8, 10, 12, 14 and 16 kW, beside the values in the inverter manuals", "The cable rule: load current ≤ breaker ≤ cable capacity", "Illustrated: how to read a breaker nameplate, with CHINT MCB, MCCB and RCBO examples", "Six things to check every time, and what never to do"],
 open="Open PDF", dl="Download", pg="pages", lang="English", note="By Solar ESS Working Group.", alt="First page of", date="23 Dec 2026")
T = dict(pdf="Solar-ESS-Breaker-Selection-Guide-6-16kW-1P-TH_Rev03_WM_20261223.pdf", kind="คู่มือเลือกอุปกรณ์",
 h2="MCB หรือ MCCB? คู่มือเลือกเบรกเกอร์สำหรับอินเวอร์เตอร์ไฮบริดและออฟกริด 1 เฟส 6 ถึง 16 kW",
 p="ควรใช้เบรกเกอร์แบบใดที่ฝั่งแบตเตอรี่ ไฟเข้า ไฟสำรอง และแผงโซลาร์ ของระบบไฮบริด 48 V พร้อมขนาดที่แนะนำสำหรับอินเวอร์เตอร์แต่ละขนาดตั้งแต่ 6 ถึง 16 kW เป็นแนวทางทั่วไปเท่านั้น ช่างไฟฟ้าที่มีคุณสมบัติต้องยืนยันแบบของแต่ละหน้างาน",
 lis=["ทำไมแบตเตอรี่ 48 V ต้องใช้ DC MCCB: กระแส 135 ถึง 290 A", "ตารางขนาดสำหรับ 6, 8, 10, 12, 14 และ 16 kW เทียบกับค่าในคู่มืออินเวอร์เตอร์", "กฎของสายไฟ: กระแสโหลด ≤ พิกัดเบรกเกอร์ ≤ พิกัดสายไฟ", "ภาพประกอบวิธีอ่านแผ่นป้ายเบรกเกอร์ พร้อมตัวอย่าง MCB, MCCB และ RCBO ของ CHINT", "6 ข้อที่ต้องดูทุกครั้ง และสิ่งที่ห้ามทำ"],
 open="เปิด PDF", dl="ดาวน์โหลด", pg="หน้า", lang="ภาษาไทย", note="โดย คณะทำงาน โซลาร์ เอสส์", alt="หน้าแรกของ", date="23 ธ.ค. 2569")


def entry(u, img_name):
    path = ROOT / "downloads" / u["pdf"]; img = ROOT / "images" / img_name
    if not img.exists():
        subprocess.run(["pdftoppm", "-scale-to", "585", "-jpeg", "-jpegopt", "quality=85", "-f", "1", "-l", "1", "-singlefile", str(path), str(img.with_suffix(""))], check=True)
    w, h = Image.open(img).size; href = f"/downloads/{u['pdf']}"
    return (f'<article class="tnote" id="{NID}"><a href="{href}"><img src="/images/{img.name}" alt="{u["alt"]} {u["h2"]}" width="{w}" height="{h}" loading="lazy"></a>\n'
            f'<div><p class="meta">{u["kind"]} · {u["date"]} · {len(PdfReader(path).pages)} {u["pg"]} · Rev03 · PDF · {u["lang"]}</p><h2>{u["h2"]}</h2>\n<p>{u["p"]}</p>\n<ul>{"".join(f"<li>{x}</li>" for x in u["lis"])}</ul>\n'
            f'<p class="meta" style="margin-top:10px">{u["note"]}</p>\n'
            f'<div class="acts"><a class="btn" href="{href}">{u["open"]}</a><a class="btn ghost" href="{href}" download>{u["dl"]}</a></div></div></article>\n')


if __name__ == "__main__":
    for u, name, img in ((E, "technical-notes.html", f"note-{NID}.jpg"), (T, "th/technical-notes.html", f"note-{NID}-th.jpg")):
        f = ROOT / name; s = f.read_text(encoding="utf-8")
        s = re.sub(r"<!--t1223brk-->.*?<!--/t1223brk-->\n?", "", s, flags=re.S)
        m = re.search(r'(<section class="topicsec" id="topic-safety"><h2 class="th">[^<]*<small>)(\d+)( [^<]*</small></h2><div class="notes">\n?)', s)
        c = s[m.end():s.index("</section>", m.end())].count('class="tnote"') + 1
        s = s[:m.start()] + m[1] + str(c) + m[3] + "<!--t1223brk-->" + entry(u, img) + "<!--/t1223brk-->\n" + s[m.end():]
        f.write_text(s, encoding="utf-8"); print(name, "safety now", c)
