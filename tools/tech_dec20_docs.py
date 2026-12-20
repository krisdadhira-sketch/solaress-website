# -*- coding: utf-8 -*-
"""Technical page 20 Dec 2026 (Kris: publish these articles in the next schedule):
 1) Safety & protection: why every load must be after the MDB main breaker (PEA 2562, วสท. 3.5, Grid Code 2569, NEC/BS 7671/AS-NZS 3000, backfeed cases)
 2) Case studies: a 5 kWp grid-tied plant (postcode 75110) whose yield halved - findings and what to check (owner and exact location withheld)
EN PDF on the EN page, TH PDF on the TH page. Between <!--t1220a--> / <!--t1220b--> markers at the top of each topic. Idempotent.
Run: python3 tools/tech_dec20_docs.py && python3 tools/news_latest.py && python3 tools/site_search.py"""
import re, subprocess
from pathlib import Path
from PIL import Image
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
DOCS = [
 dict(mark="t1220a", topic="topic-safety", nid="loads-after-mdb-main-breaker",
  en=dict(pdf="Solar-ESS-Loads-After-MDB-Main-Breaker_Rev05_WM_20261220.pdf", kind="Technical report", rev="Rev05",
   h2="Why every load must be after the main breaker in the MDB",
   p="What the PEA regulation, the Thai Electrical Installation Standard and the PEA Grid Code 2569 say about connecting anything ahead of the main breaker, how wiring codes in other countries handle it, and what goes wrong when a source is not controlled by the main breaker.",
   lis=["PEA Regulation on Electricity Use and Service B.E. 2562: clauses 25.1–25.4, 36 and 51.1", "วสท. 022001-22 section 3.5: nothing on the supply side of the service disconnect, and the exceptions", "USA (NEC 230.82, 705.11), UK (BS 7671) and Australia/NZ (AS/NZS 3000) compared", "Backfeed cases, six reasons, compliant vs not-compliant diagrams and 8 references"],
   open="Open PDF", dl="Download", pg="pages", lang="English", note="By Solar ESS Working Group.", alt="First page of", date="20 Dec 2026"),
  th=dict(pdf="Solar-ESS-Loads-After-MDB-Main-Breaker-TH_Rev05_WM_20261220.pdf", kind="รายงานทางเทคนิค", rev="Rev05",
   h2="ทำไมทุกโหลดต้องต่ออยู่หลังเมนเบรกเกอร์ในตู้ MDB",
   p="ระเบียบ กฟภ. มาตรฐานการติดตั้งทางไฟฟ้าสำหรับประเทศไทย และ Grid Code กฟภ. 2569 กำหนดอย่างไรเรื่องการต่ออุปกรณ์ก่อนเมนเบรกเกอร์ มาตรฐานของต่างประเทศเป็นอย่างไร และเกิดอะไรขึ้นเมื่อแหล่งจ่ายไม่ได้ถูกควบคุมด้วยเมนเบรกเกอร์",
   lis=["ระเบียบ กฟภ. ว่าด้วยการใช้ไฟฟ้าและบริการ พ.ศ. 2562: ข้อ 25.1–25.4, 36 และ 51.1", "วสท. 022001-22 หัวข้อ 3.5: ห้ามต่ออุปกรณ์ด้านไฟเข้าของเครื่องปลดวงจรประธาน และข้อยกเว้น", "เปรียบเทียบสหรัฐฯ (NEC 230.82, 705.11) อังกฤษ (BS 7671) และออสเตรเลีย/นิวซีแลนด์ (AS/NZS 3000)", "กรณีไฟย้อน เหตุผล 6 ข้อ แผนภาพแบบถูกและไม่ถูก และเอกสารอ้างอิง 8 รายการ"],
   open="เปิด PDF", dl="ดาวน์โหลด", pg="หน้า", lang="ภาษาไทย", note="โดย คณะทำงาน Solar ESS", alt="หน้าแรกของ", date="20 ธ.ค. 2569")),
 dict(mark="t1220b", topic="topic-cases", nid="case-5kwp-yield-halved-75110",
  en=dict(pdf="Solar-ESS-Case-5kWp-Yield-Halved-Postcode-75110_Rev02_WM_20261220.pdf", kind="Plant performance review", rev="Rev02",
   h2="Postcode 75110 · A 5 kWp grid-tied plant whose yield halved, with no inverter alarm",
   p="A 4.995 kWp grid-tied system in Samut Songkhram gave 851 kWh/kWp in 2024 but about 500 in 2026. The inverter reports no fault; the monitoring data and a live string reading point to the panel side.",
   lis=["Yearly and monthly specific yield, 2024–2026, with a chart", "Peak power of 1.5–2.1 kW where about 3.5 kW is expected", "String PV1 about one panel short on voltage", "Likely causes and a step-by-step site visit plan"],
   open="Open PDF", dl="Download", pg="pages", lang="English", note="Owner's name and exact location withheld. Solar ESS Working Group.", alt="First page of", date="20 Dec 2026"),
  th=dict(pdf="Solar-ESS-Case-5kWp-Yield-Halved-Postcode-75110-TH_Rev02_WM_20261220.pdf", kind="รายงานทบทวนประสิทธิภาพระบบ", rev="Rev02",
   h2="รหัสไปรษณีย์ 75110 · ระบบออนกริด 5 kWp ที่ผลิตไฟลดลงครึ่งหนึ่ง โดยอินเวอร์เตอร์ไม่แจ้งเตือน",
   p="ระบบออนกริด 4.995 kWp ในจังหวัดสมุทรสงคราม ผลิตได้ 851 kWh/kWp ในปี 2567 แต่เหลือประมาณ 500 ในปี 2569 อินเวอร์เตอร์ไม่แจ้งความผิดปกติ ข้อมูลจากระบบติดตามและค่าที่วัดได้จากสตริงชี้ว่าปัญหาอยู่ฝั่งแผงโซลาร์",
   lis=["ผลผลิตต่อ kWp รายปีและรายเดือน ปี 2567–2569 พร้อมกราฟ", "กำลังสูงสุดเพียง 1.5–2.1 kW จากที่ควรได้ประมาณ 3.5 kW", "แรงดันสตริง PV1 ขาดไปประมาณ 1 แผง", "สาเหตุที่เป็นไปได้ และขั้นตอนการเข้าตรวจหน้างาน"],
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
