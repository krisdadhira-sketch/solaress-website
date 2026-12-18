# -*- coding: utf-8 -*-
"""Technical > Solar panels (18 Dec 2026): illustrated comparison AIKO vs LONGi vs Jinko. EN PDF on the EN page,
TH PDF on the TH page (Kris: always publish one article in English and one in Thai). Web edition: no prices
(cost-per-watt shown as a ranking only), watermarked. Between <!--t1218pv--> markers at the top of #topic-panels.
Idempotent. Run: python3 tools/tech_dec18_panel_compare.py && python3 tools/news_latest.py && python3 tools/build_share.py
&& python3 tools/site_search.py"""
import re, subprocess
from pathlib import Path
from PIL import Image
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
NID = "panel-comparison-aiko-longi-jinko"
E = dict(pdf="Solar-ESS-Panel-Comparison-AIKO-LONGi-Jinko_Rev03_WM_20261218.pdf", kind="Illustrated comparison",
 h2="AIKO, LONGi or Jinko: which solar panel should you choose?",
 p="Three Tier-1 panels compared on cell technology, efficiency, heat, shading and cost per watt, with a 15 kWp home roof as the example and a simple guide to which one fits your roof.",
 lis=["How back-contact (AIKO ABC, LONGi HPBC 2.0) and TOPCon (Jinko) cells differ, in drawings",
      "Efficiency and power from the same roof area", "Output on a hot Thai roof at 65°C",
      "Our pick: LONGi Hi-MO X10 for most roofs, AIKO for small or shaded roofs, Jinko bifacial for large open areas",
      "13 references: peer-reviewed research (incl. two Thai field studies), IEC standards, independent test data and datasheets"],
 open="Open PDF", dl="Download", pg="pages", lang="English", note="By Solar ESS Working Group.", alt="First page of", date="18 Dec 2026")
T = dict(pdf="Solar-ESS-Panel-Comparison-AIKO-LONGi-Jinko-TH_Rev03_WM_20261218.pdf", kind="เปรียบเทียบพร้อมภาพประกอบ",
 h2="AIKO, LONGi หรือ Jinko: ควรเลือกแผงโซลาร์ยี่ห้อไหน",
 p="เปรียบเทียบแผง Tier-1 สามยี่ห้อ ทั้งเทคโนโลยีเซลล์ ประสิทธิภาพ ความร้อน เงาบัง และราคาต่อวัตต์ พร้อมตัวอย่างหลังคาบ้าน 15 kWp และแนวทางเลือกแผงให้เหมาะกับหลังคาของคุณ",
 lis=["เซลล์ Back-contact (AIKO ABC, LONGi HPBC 2.0) ต่างจากเซลล์ TOPCon (Jinko) อย่างไร ดูจากภาพ",
      "ประสิทธิภาพและกำลังผลิตจากพื้นที่หลังคาเท่ากัน", "กำลังผลิตบนหลังคาร้อนในไทยที่ 65°C",
      "แผงที่เราเลือก: LONGi Hi-MO X10 สำหรับหลังคาส่วนใหญ่ AIKO สำหรับหลังคาเล็กหรือมีเงาบัง Jinko สองหน้าสำหรับพื้นที่โล่งกว้าง",
      "เอกสารอ้างอิง 13 รายการ: งานวิจัยที่ผ่านการพิจารณา (รวมงานวิจัยภาคสนามในไทย 2 ชิ้น) มาตรฐาน IEC ผลทดสอบอิสระ และดาต้าชีต"],
 open="เปิด PDF", dl="ดาวน์โหลด", pg="หน้า", lang="ภาษาไทย", note="โดย คณะทำงาน Solar ESS", alt="หน้าแรกของ", date="18 ธ.ค. 2569")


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
        s = re.sub(r"<!--t1218pv-->.*?<!--/t1218pv-->\n?", "", s, flags=re.S)
        m = re.search(r'(<section class="topicsec" id="topic-panels"><h2 class="th">[^<]*<small>)(\d+)( [^<]*</small></h2><div class="notes">\n?)', s)
        c = s[m.end():s.index("</section>", m.end())].count('class="tnote"') + 1
        s = s[:m.start()] + m[1] + str(c) + m[3] + "<!--t1218pv-->" + entry(u, img) + "<!--/t1218pv-->\n" + s[m.end():]
        f.write_text(s, encoding="utf-8"); print(name, "panels now", c)
