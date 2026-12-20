# -*- coding: utf-8 -*-
"""Technical page, case study added 20 Dec 2026 for the 21 Dec publish (Kris: publish tomorrow with the Thai version):
 Case studies: CT ratio and CT direction on a 3-phase hybrid (postcode 58000) - meter read 20x too high (owner and exact location withheld)
EN PDF on the EN page, TH PDF on the TH page. Between <!--t1221a--> markers at the top of the topic. Idempotent.
Run: python3 tools/tech_dec21_ct_ratio.py && python3 tools/news_latest.py && python3 tools/site_search.py"""
import re, subprocess
from pathlib import Path
from PIL import Image
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
DOCS = [
 dict(mark="t1221a", topic="topic-cases", nid="case-ct-ratio-58000",
  en=dict(pdf="Solar-ESS-CT-Ratio-Case-Study-Postcode-58000_Rev03_WM_20261220.pdf", kind="Case study", rev="Rev03",
   h2="Postcode 58000 · When the meter reads 20 times too high: CT ratio and CT direction on a 3-phase hybrid",
   p="On its first evening on the grid, a new 15 kW 3-phase hybrid in Mae Hong Son showed a 53 kW load, 43 kW of grid import, and 21.7 kW of export at night with no sun. The CT ratio was set 20 times too high for the 500 A / 5 A CTs fitted, and the import/export sign had flipped. Setting the ratio to 100 brought readings back to realistic values.",
   lis=["How a CT ratio works: rated input ÷ rated output, with a diagram", "What SolisCloud showed through the evening, reported vs real", "Three CT faults that look alike: wrong ratio, reversed CT, CT on the wrong phase", "On-site checklist, CT compatibility, CT safety, site photos and 10 references"],
   open="Open PDF", dl="Download", pg="pages", lang="English", note="Owner's name and exact location withheld. Solar ESS Working Group.", alt="First page of", date="20 Dec 2026"),
  th=dict(pdf="Solar-ESS-CT-Ratio-Case-Study-Postcode-58000-TH_Rev02_WM_20261220.pdf", kind="กรณีศึกษา", rev="Rev02",
   h2="รหัสไปรษณีย์ 58000 · เมื่อมิเตอร์อ่านค่าสูงเกินจริง 20 เท่า: ค่า CT ratio และทิศทาง CT ในระบบไฮบริด 3 เฟส",
   p="ในคืนแรกที่ต่อกับระบบไฟ ระบบไฮบริด 3 เฟส 15 kW แห่งใหม่ในแม่ฮ่องสอนแสดงโหลด 53 kW ซื้อไฟจากกริด 43 kW และแสดงว่าขายไฟ 21.7 kW ตอนกลางคืนทั้งที่ไม่มีแดด สาเหตุคือค่า CT ratio ตั้งสูงกว่า CT 500 A / 5 A ที่ติดตั้งจริง 20 เท่า และเครื่องหมายซื้อ/ขายไฟกลับทิศ เมื่อตั้ง ratio เป็น 100 ค่าที่อ่านได้กลับมาสมจริง",
   lis=["CT ratio ทำงานอย่างไร: พิกัดเข้า ÷ พิกัดออก พร้อมแผนภาพ", "ค่าที่ SolisCloud แสดงตลอดช่วงค่ำ เทียบกับค่าจริง", "ปัญหา CT สามแบบที่อาการคล้ายกัน: ตั้ง ratio ผิด CT กลับทิศ และ CT ผิดเฟส", "รายการตรวจสอบหน้างาน ความเข้ากันได้ของ CT ความปลอดภัย ภาพหน้างาน และเอกสารอ้างอิง 10 รายการ"],
   open="เปิด PDF", dl="ดาวน์โหลด", pg="หน้า", lang="ภาษาไทย", note="สงวนชื่อเจ้าของและที่ตั้งที่แน่นอน โดย คณะทำงาน Solar ESS", alt="หน้าแรกของ", date="20 ธ.ค. 2569")),
]


def entry(nid, u, img_name):
    path = ROOT / "downloads" / u["pdf"]; img = ROOT / "images" / img_name
    if not img.exists():
        subprocess.run(["pdftoppm", "-scale-to", "585", "-jpeg", "-jpegopt", "quality=85", "-f", "1", "-l", "1", "-singlefile", str(path), str(img.with_suffix(""))], check=True)
    w, h = Image.open(img).size; href = f"/downloads/{u['pdf']}"
    return (f'<article class="tnote" id="{nid}"><a href="{href}"><img src="/images/{img.name}" alt="{u["alt"]} {u["h2"]}" width="{w}" height="{h}" loading="lazy"></a>\n'
            f'<div><p class="meta">{u["kind"]} · {u["date"]} · {len(PdfReader(path).pages)} {u["pg"]} · {u["rev"]} · PDF · {u["lang"]}</p><h2>{u["h2"]}</h2>\n<p>{u["p"]}</p>\n<ul>{"".join(f"<li>{x}</li>" for x in u["lis"])}</ul>\n'
            f'<p class="meta" style="margin-top:10px">{u["note"]}</p>\n'
            f'<div class="acts"><a class="btn" href="{href}">{u["open"]}</a><a class="btn ghost" href="{href}" download>{u["dl"]}</a></div></div></article>\n')


if __name__ == "__main__":
    for lang, name in (("en", "technical-notes.html"), ("th", "th/technical-notes.html")):
        f = ROOT / name; s = f.read_text(encoding="utf-8")
        for d in DOCS:
            mk = d["mark"]
            s = re.sub(rf"<!--{mk}-->.*?<!--/{mk}-->\n?", "", s, flags=re.S)
            m = re.search(rf'(<section class="topicsec" id="{d["topic"]}"><h2 class="th">[^<]*<small>)(\d+)( [^<]*</small></h2><div class="notes">\n?)', s)
            c = s[m.end():s.index("</section>", m.end())].count('class="tnote"') + 1
            img = f"note-{d['nid']}{'' if lang == 'en' else '-th'}.jpg"
            s = s[:m.start()] + m[1] + str(c) + m[3] + f"<!--{mk}-->" + entry(d["nid"], d[lang], img) + f"<!--/{mk}-->\n" + s[m.end():]
            print(name, d["topic"], "now", c)
        f.write_text(s, encoding="utf-8")
