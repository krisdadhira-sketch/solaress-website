# -*- coding: utf-8 -*-
"""Technical > Inverters (18 Dec 2026): Solis S6-EH3P18K02-NV-YD-L vs GoodWe GW20K-ET-L-G10 (three-phase, 48 V battery).
EN PDF on the EN page, TH PDF on the TH page. No prices, no supplier names. Between <!--t1218inv--> markers. Idempotent."""
import re, subprocess
from pathlib import Path
from PIL import Image
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
NID = "hybrid-inverter-solis-18k-vs-goodwe-20k"
E = dict(pdf="Solar-ESS-Hybrid-Inverter-Comparison-Solis-18K-vs-GoodWe-20K-LV_Rev01_WM_20261218.pdf", kind="Illustrated comparison",
 h2="Solis 18K vs GoodWe 20K: three-phase hybrids for 48 V batteries",
 p="Two low-voltage hybrid inverters compared on battery power, solar inputs, uneven phase loads and backup, with a guide to which fits your site and what to confirm before ordering.",
 lis=["Battery power: about 16 kW (320 A) vs about 21 kW (416 A)", "2 high-current MPPTs vs 4 MPPTs: matching the roof directions", "Backup per phase: 50% of rated power vs the maker's stated 150%", "7 references: datasheets, IEC standards, HTW Berlin and IEEE research"],
 open="Open PDF", dl="Download", pg="pages", lang="English", note="By Solar ESS Working Group.", alt="First page of", date="18 Dec 2026")
T = dict(pdf="Solar-ESS-Hybrid-Inverter-Comparison-Solis-18K-vs-GoodWe-20K-LV-TH_Rev01_WM_20261218.pdf", kind="เปรียบเทียบพร้อมภาพประกอบ",
 h2="Solis 18K กับ GoodWe 20K: ไฮบริด 3 เฟส สำหรับแบตเตอรี่ 48 V",
 p="เปรียบเทียบไฮบริดอินเวอร์เตอร์แรงดันต่ำสองรุ่น ทั้งกำลังแบตเตอรี่ อินพุตโซลาร์ โหลดไม่สมดุล และการสำรองไฟ พร้อมแนวทางเลือกให้เหมาะกับหน้างาน และสิ่งที่ต้องยืนยันก่อนสั่งซื้อ",
 lis=["กำลังแบตเตอรี่: ราว 16 kW (320 A) เทียบราว 21 kW (416 A)", "2 MPPT กระแสสูง เทียบ 4 MPPT: เลือกให้ตรงกับทิศหลังคา", "การสำรองไฟต่อเฟส: 50% ของพิกัด เทียบ 150% ตามที่ผู้ผลิตระบุ", "เอกสารอ้างอิง 7 รายการ: ดาต้าชีต มาตรฐาน IEC งานวิจัย HTW Berlin และ IEEE"],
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
        s = re.sub(r"<!--t1218inv-->.*?<!--/t1218inv-->\n?", "", s, flags=re.S)
        m = re.search(r'(<section class="topicsec" id="topic-inverters"><h2 class="th">[^<]*<small>)(\d+)( [^<]*</small></h2><div class="notes">\n?)', s)
        c = s[m.end():s.index("</section>", m.end())].count('class="tnote"') + 1
        s = s[:m.start()] + m[1] + str(c) + m[3] + "<!--t1218inv-->" + entry(u, img) + "<!--/t1218inv-->\n" + s[m.end():]
        f.write_text(s, encoding="utf-8"); print(name, "inverters now", c)
