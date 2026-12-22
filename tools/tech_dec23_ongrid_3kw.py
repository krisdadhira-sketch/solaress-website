# -*- coding: utf-8 -*-
"""Technical > Inverters (23 Dec 2026): 3 kW on-grid, Solis S6-GR1P3K-M vs Huawei SUN2000-3KTL-L1.
EN PDF on the EN page, TH PDF on the TH page. No prices, no supplier names. Between <!--t1223inv--> markers. Idempotent."""
import re, subprocess
from pathlib import Path
from PIL import Image
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
NID = "on-grid-inverter-3kw-solis-vs-huawei"
E = dict(pdf="Solar-ESS-3kW-OnGrid-Inverter-Comparison-Solis-vs-Huawei_Rev03_WM_20261222.pdf", kind="Comparison",
 h2="3 kW on-grid inverters compared: Solis S6-GR1P3K-M and Huawei SUN2000-3KTL-L1",
 p="Two single-phase on-grid inverters for homes, side by side. Differences are in brackets and the better result for each item is in green, with a guide to which one fits your site. For decision support only, not legally binding.",
 lis=["One MPPT or two: matching the roof directions and shade", "Input current: 14 A vs 12.5 A, and what that means for 680 W panels", "Efficiency, protection and manufacturer warranty compared", "What to confirm before ordering, with 6 references"],
 open="Open PDF", dl="Download", pg="pages", lang="English", note="By Solar ESS Working Group.", alt="First page of", date="23 Dec 2026")
T = dict(pdf="Solar-ESS-3kW-OnGrid-Inverter-Comparison-Solis-vs-Huawei-TH_Rev03_WM_20261222.pdf", kind="เอกสารเปรียบเทียบ",
 h2="เปรียบเทียบอินเวอร์เตอร์ออนกริด 3 kW: Solis S6-GR1P3K-M กับ Huawei SUN2000-3KTL-L1",
 p="เปรียบเทียบอินเวอร์เตอร์ออนกริด 1 เฟสสำหรับบ้านสองรุ่น ค่าที่ต่างกันอยู่ในวงเล็บ และผลที่ดีกว่าในแต่ละรายการเป็นสีเขียว พร้อมแนวทางเลือกให้เหมาะกับหน้างาน ใช้ประกอบการตัดสินใจเท่านั้น ไม่มีผลผูกพันทางกฎหมาย",
 lis=["MPPT 1 ชุดหรือ 2 ชุด: เลือกให้ตรงกับทิศหลังคาและเงาบัง", "กระแสขาเข้า 14 A เทียบ 12.5 A และผลต่อแผง 680 W", "เปรียบเทียบประสิทธิภาพ การป้องกัน และการรับประกันจากผู้ผลิต", "สิ่งที่ต้องยืนยันก่อนสั่งซื้อ พร้อมเอกสารอ้างอิง 6 รายการ"],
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
        s = re.sub(r"<!--t1223inv-->.*?<!--/t1223inv-->\n?", "", s, flags=re.S)
        m = re.search(r'(<section class="topicsec" id="topic-inverters"><h2 class="th">[^<]*<small>)(\d+)( [^<]*</small></h2><div class="notes">\n?)', s)
        c = s[m.end():s.index("</section>", m.end())].count('class="tnote"') + 1
        s = s[:m.start()] + m[1] + str(c) + m[3] + "<!--t1223inv-->" + entry(u, img) + "<!--/t1223inv-->\n" + s[m.end():]
        f.write_text(s, encoding="utf-8"); print(name, "inverters now", c)
