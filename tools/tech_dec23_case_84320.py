# -*- coding: utf-8 -*-
"""Technical > Case studies (23 Dec 2026): 84320, solar held back by battery charging. Anonymous: postcode only, no customer or place name.
EN PDF on the EN page, TH PDF on the TH page. Between <!--t1223cas--> markers. Idempotent."""
import re, subprocess
from pathlib import Path
from PIL import Image
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
NID = "case-84320-solar-held-back-by-battery-charging"
E = dict(pdf="Solar-ESS-Case-Study-84320-Solar-Held-Back-by-Battery-Charging_Rev02_WM_20261223.pdf", kind="Case study",
 h2="84320 · Why a solar system produces less than it could: when battery charging holds the panels back",
 p="A 14.19 kWp hybrid system with healthy panels was producing below its potential. With the grid on, the battery took only about 42 A although it allows 64 A, and no inverter setting explained it. An AC-coupled system had also stopped.",
 lis=["Eight months of production, use and grid figures", "Two charts that show an inverter holding back its panels", "Why adding panels does not help while the battery cannot take the power", "Three checks owners can make on their own system"],
 open="Open PDF", dl="Download", pg="pages", lang="English", note="By Solar ESS Working Group. Site identified by postcode only.", alt="First page of", date="23 Dec 2026")
T = dict(pdf="Solar-ESS-Case-Study-84320-Solar-Held-Back-by-Battery-Charging-TH_Rev02_WM_20261223.pdf", kind="กรณีศึกษา",
 h2="84320 · ทำไมระบบโซลาร์จึงผลิตไฟได้น้อยกว่าที่ควร: เมื่อการชาร์จแบตเตอรี่จำกัดการผลิตของแผง",
 p="ระบบไฮบริด 14.19 kWp ที่แผงไม่พบความผิดปกติ แต่ผลิตไฟได้ต่ำกว่าศักยภาพ เมื่อมีไฟจากการไฟฟ้า แบตเตอรี่รับไฟเพียงราว 42 A ทั้งที่รับได้ 64 A และไม่มีค่าที่ตั้งในอินเวอร์เตอร์ค่าใดอธิบายได้ ประกอบกับระบบ AC-coupled หยุดทำงาน",
 lis=["ข้อมูลการผลิต การใช้ไฟ และไฟจากการไฟฟ้า 8 เดือน", "กราฟ 2 ภาพที่แสดงว่าอินเวอร์เตอร์กำลังลดการผลิตของแผง", "ทำไมการเพิ่มแผงจึงไม่ช่วย หากแบตเตอรี่ยังรับไฟไม่ได้", "3 ข้อที่เจ้าของระบบตรวจได้เอง"],
 open="เปิด PDF", dl="ดาวน์โหลด", pg="หน้า", lang="ภาษาไทย", note="โดย คณะทำงาน โซลาร์ เอสส์ ระบุหน้างานด้วยรหัสพื้นที่เท่านั้น", alt="หน้าแรกของ", date="23 ธ.ค. 2569")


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
        s = re.sub(r"<!--t1223cas-->.*?<!--/t1223cas-->\n?", "", s, flags=re.S)
        m = re.search(r'(<section class="topicsec" id="topic-cases"><h2 class="th">[^<]*<small>)(\d+)( [^<]*</small></h2><div class="notes">\n?)', s)
        c = s[m.end():s.index("</section>", m.end())].count('class="tnote"') + 1
        s = s[:m.start()] + m[1] + str(c) + m[3] + "<!--t1223cas-->" + entry(u, img) + "<!--/t1223cas-->\n" + s[m.end():]
        f.write_text(s, encoding="utf-8"); print(name, "cases now", c)
