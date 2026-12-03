# -*- coding: utf-8 -*-
"""4 Dec 2026: add the Mae Hong Son project (Solis 15 kW 3-phase hybrid, 26 x LONGi Hi-MO X10 650 W = 16.90 kWp,
2 x Solis IntelliHome 16 kWh = 32 kWh) to the Ongoing projects page (EN /ongoing.html, TH /th/ongoing.html),
as project 3), with the site photo (watermarked) and links to the design PDF (Technical) and the news article.
Photo source: MHS_SRC (default /mnt/user-data/uploads/9969b0ee-image.jpg); skipped if the output already exists.
Idempotent. Run: python3 tools/ongoing_dec04_mhs.py   (after tools/ongoing_page.py if that is re-run)"""
import os, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from plant_design_page import watermark  # noqa: E402

IMG = "images/project-mae-hong-son-site_Rev01_20261204.jpg"
PDF = "/downloads/Solar-ESS-Hybrid-16.9kWp-15kW-32kWh-Design-BOM-Mae-Hong-Son-TH_Rev06_WM_20261125.pdf"
src = os.environ.get("MHS_SRC", "/mnt/user-data/uploads/9969b0ee-image.jpg")
if not (ROOT / IMG).exists():
    watermark(src, ROOT / IMG)

LI = '<li style="margin-bottom:8px">'
FIG = ('<figure style="margin:14px 0 0"><img src="/{img}" alt="{alt}" width="1477" height="1108" loading="lazy" '
       'style="width:100%;height:auto;border-radius:12px;border:1.5px solid var(--line)"><figcaption class="fine" '
       'style="margin-top:6px;opacity:.8">{cap}</figcaption></figure>')
T = {
 "ongoing.html": dict(
  h3="3) Two-storey centre near Mae Hong Son · Hybrid with battery, three-phase",
  fig=FIG.format(img=IMG, alt="Two-storey white building with a long gable roof near Mae Hong Son, the site of the hybrid solar project",
                 cap="The site: a two-storey building with one long gable roof. The panels go on the back roof, facing southwest."),
  items=[
   "<b>Inverter:</b> <b>Solis 15 kW</b> three-phase hybrid inverter, set to zero export, with a separate backup circuit that stays on during PEA outages.",
   "<b>Panels:</b> 26 × <b>LONGi Hi-MO X10</b> 650 W (16.90 kWp) in two rows of 13 on the back roof, out of sight from the room balconies.",
   "<b>Battery:</b> 2 × <b>Solis IntelliHome</b> 16 kWh LiFePO4 (32 kWh) for night-time use and backup.",
   "<b>Expected output:</b> about 55–58 kWh a day, around 20,500 kWh a year (conservative estimate).",
   f'<b>Where:</b> Pang Mu area, Mueang Mae Hong Son. <a href="{PDF}">Roof design and bill of materials (PDF) →</a> '
   '<a href="/news.html#upcoming-mae-hong-son-15kw-hybrid-32kwh">Project news →</a>',
  ], upd=("Updated 2 December 2026", "Updated 4 December 2026")),
 "th/ongoing.html": dict(
  h3="3) อาคาร 2 ชั้น ใกล้ตัวเมืองแม่ฮ่องสอน · ระบบไฮบริดพร้อมแบตเตอรี่ 3 เฟส",
  fig=FIG.format(img=IMG, alt="อาคารสีขาว 2 ชั้น หลังคาจั่วยาว ใกล้ตัวเมืองแม่ฮ่องสอน สถานที่ติดตั้งระบบโซลาร์ไฮบริด",
                 cap="หน้างาน: อาคาร 2 ชั้น หลังคาจั่วยาวผืนเดียว ติดตั้งแผงบนหลังคาด้านหลังที่หันทิศตะวันตกเฉียงใต้"),
  items=[
   "<b>อินเวอร์เตอร์:</b> ไฮบริดอินเวอร์เตอร์ <b>Solis 15 kW</b> 3 เฟส ตั้งค่าไม่ขายไฟคืน พร้อมวงจรสำรองแยกที่มีไฟใช้เมื่อไฟ กฟภ. ดับ",
   "<b>แผงโซลาร์:</b> <b>LONGi Hi-MO X10</b> 650 W จำนวน 26 แผง (16.90 kWp) 2 แถว แถวละ 13 แผง บนหลังคาด้านหลัง มองไม่เห็นจากระเบียงห้องพัก",
   "<b>แบตเตอรี่:</b> <b>Solis IntelliHome</b> 16 kWh LiFePO4 จำนวน 2 ชุด (32 kWh) สำหรับใช้ไฟกลางคืนและไฟสำรอง",
   "<b>คาดว่าผลิตได้:</b> ประมาณ 55–58 หน่วยต่อวัน หรือราว 20,500 หน่วยต่อปี (ประมาณการแบบอนุรักษ์)",
   f'<b>ที่ตั้ง:</b> บริเวณ ต.ปางหมู อ.เมืองแม่ฮ่องสอน <a href="{PDF}">แบบติดตั้งและรายการวัสดุ (PDF) →</a> '
   '<a href="/th/news.html#upcoming-mae-hong-son-15kw-hybrid-32kwh">ข่าวโครงการ →</a>',
  ], upd=("อัปเดต 2 ธันวาคม 2569", "อัปเดต 4 ธันวาคม 2569")),
}
for f, t in T.items():
    p = ROOT / f
    s = p.read_text(encoding="utf-8")
    if 'id="mae-hong-son"' in s:
        continue
    block = (f'<h3 id="mae-hong-son" style="margin-top:30px">{t["h3"]}</h3>\n{t["fig"]}\n'
             '<ul style="margin-top:12px;padding-left:20px">\n' + "\n".join(LI + i + "</li>" for i in t["items"]) + "\n</ul>\n")
    assert s.count('<p id="completed"') == 1, f
    s = s.replace('<p id="completed"', block + '<p id="completed"', 1)
    s = s.replace(*t["upd"])
    p.write_text(s, encoding="utf-8")
print("ok")
