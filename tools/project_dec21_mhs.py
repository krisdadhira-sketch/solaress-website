# -*- coding: utf-8 -*-
"""20 Dec 2026 (Kris: "publish this project tomorrow"): the Mae Hong Son hybrid project, completed Dec 2026, gets its own
page and a card in the home-page project grid (EN/TH/ZH), built with the engine in tools/project_pages_dec02.py.
 -> /mae-hong-son-hybrid.html, /th/mae-hong-son-hybrid.html
System: Solis 15 kW three-phase hybrid, 26 x 650 W = 16.9 kWp, 2 x Solis 16 kWh = 32 kWh, ATS on one backup circuit.
Public rules: no customer name, no prices, approximate location only (Pang Mu area, 58000). Photos watermarked.
Photo source: MHS_PHOTOS (default /home/claude/mhs_src/1..15.jpg, already rotated upright).
Idempotent. Run: python3 tools/project_dec21_mhs.py, then tools/analytics_tag.py, tools/accessibility.py,
tools/site_search.py, tools/build_share.py"""
import os, re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import project_pages_dec02 as pp  # noqa: E402

N = ["delivery-truck", "delivery-load", "roof-array-west", "roof-array", "roof-ridge", "panel-earth-bond", "equipment-room",
     "ac-spd", "main-breaker", "ats", "pv-breakers-spd", "string-voltage-check", "cable-trench", "earth-box", "earth-box-close"]
SZ = {n: ((1108, 1477) if i in (0, 1, 12, 13, 14) else (1600, 2133)) for i, n in enumerate(N)}

MHS = dict(
 plant=dict(code="", postcode="58000", province="Mae Hong Son", area="Pang Mu", platform="SolisCloud"),
 slug="mae-hong-son-hybrid", src=os.environ.get("MHS_PHOTOS", "/home/claude/mhs_src"), before='["15.6 kWp off-grid',
 suf="_Rev01_20261220.jpg", names=N, sizes=SZ, og="roof-array",
 zh=("16.9 kWp 混合 + 32 kWh", "夜丰颂混合储能太阳能", "泰国夜丰颂府邦木"),
 en=dict(
  title="Hybrid solar in Mae Hong Son: 16.9 kWp, 15 kW three-phase and 32 kWh | Solar ESS",
  desc="A 16.9 kWp three-phase hybrid solar system with 32 kWh of battery storage on a two-storey centre in the Pang Mu area of Mae Hong Son, designed and installed by Solar ESS.",
  eyebrow="Projects · Hybrid in Mae Hong Son", h1="Sun on the roof,<br>power through the night.",
  lede="A two-storey centre in the Pang Mu area of Mae Hong Son, with one long roof facing southwest over the valley. "
       "Solar ESS designed the plant, brought every part up the mountain roads, and built it turnkey: "
       "the solar roof, the equipment room, the switchgear, the backup circuit and the earthing. Completed December 2026.",
  call="Call us", go="See the photos ↓",
  facts=[("16.9 kWp", "26 × 650 W solar panels on the southwest roof"), ("15 kW", "Solis three-phase hybrid inverter"),
         ("32 kWh", "2 × Solis 16 kWh LiFePO4 batteries"), ("Backup", "An automatic transfer switch keeps one circuit on during outages"),
         ("640 V DC", "String voltage measured at commissioning")],
  fh="The system", fsub="Solar first, battery next, the grid last: the building uses its own power day and night.",
  gh="From the delivery truck to the earth rod", gsub="Click a picture to open it full size.",
  caps=[("Loaded for the mountain road", "Rails, panels and boxed equipment packed tight for the long drive to Mae Hong Son."),
        ("Nothing left behind", "Conduit, rails and cartons checked off before the truck leaves, so the crew has every part on site."),
        ("The array over the valley", "Panels on the southwest roof, with the hills of Mae Hong Son behind."),
        ("Even rows", "Straight, evenly spaced rows clamped to rails on the roof, with room at the edges for cleaning."),
        ("Along the ridge", "The array follows the long roof. The ridge cap stays clear, so rain runs off freely."),
        ("Every rail bonded to earth", "A green-yellow earth wire bonds the rails and panel frames, so a fault goes to ground, not into a person."),
        ("The equipment room", "Inverter on the wall, the two batteries below, the AC-DC combiner box and the battery breaker box between them, all cables in conduit."),
        ("Surge protection, AC side", "Four-pole surge protective devices guard the inverter and the building against lightning surges from the line."),
        ("Main breaker", "A moulded-case circuit breaker on the main supply, so the whole system can be switched off safely."),
        ("Automatic transfer switch", "A 63 A four-pole ATS moves the backup circuit to the inverter when the grid fails, and back when it returns."),
        ("PV breakers and DC surge protection", "Each string has its own DC breaker, with DC surge protective devices beside them."),
        ("String voltage check: 640 V DC", "Every string is measured before switch-on and compared with the design value."),
        ("Cable trench", "Cables run underground in conduit, buried below the paths and protected from damage."),
        ("Earth box at the building", "A galvanised earth box set in a steel frame at the foot of the wall, where the earth conductor meets the rod."),
        ("Earth connection, close up", "The earth conductor enters the box in conduit, with the connection inside kept accessible for testing.")],
  hh="How it runs each day",
  steps=["Morning to afternoon: the panels power the building first and charge the 32 kWh battery with what is left.",
         "Evening and night: the battery carries the building, so little or nothing is bought from the grid.",
         "If the grid fails, the transfer switch keeps the backup circuit on from the battery and the panels.",
         "We follow the plant online and check production, battery level and grid readings. "
         "<a href=\"/technical-notes.html#case-ct-ratio-58000\">Read the CT ratio case study from this site →</a>"],
  ch="Planning solar with battery backup?",
  cp="Send us your electricity bill and a few photos of your roof. We size the panels and batteries for your real use, draw the plant, and build it turnkey anywhere in Thailand, even far from the city.",
  cbtn="Book a free consultation", cform="/#consult",
  card=("16.9 kWp + 32 kWh", "Hybrid in Mae Hong Son", "Pang Mu, Mae Hong Son")),
 th=dict(
  title="โซลาร์ไฮบริดที่แม่ฮ่องสอน: 16.9 kWp อินเวอร์เตอร์ 3 เฟส 15 kW แบตเตอรี่ 32 kWh | Solar ESS",
  desc="ระบบโซลาร์ไฮบริด 3 เฟส 16.9 kWp พร้อมแบตเตอรี่ 32 kWh บนอาคารสองชั้นในพื้นที่ตำบลปางหมู จังหวัดแม่ฮ่องสอน ออกแบบและติดตั้งโดย บริษัท โซลาร์ เอสส์ จำกัด",
  eyebrow="ผลงาน · ไฮบริดที่แม่ฮ่องสอน", h1="แดดบนหลังคา<br>ไฟใช้ได้ถึงกลางคืน",
  lede="อาคารสองชั้นในพื้นที่ตำบลปางหมู จังหวัดแม่ฮ่องสอน หลังคายาวผืนเดียวหันไปทางตะวันตกเฉียงใต้เหนือหุบเขา "
       "Solar ESS ออกแบบระบบ ขนอุปกรณ์ทุกชิ้นข้ามเส้นทางภูเขา และติดตั้งแบบครบวงจร "
       "ทั้งหลังคาโซลาร์ ห้องอุปกรณ์ ตู้ไฟ วงจรไฟสำรอง และระบบสายดิน แล้วเสร็จธันวาคม 2569",
  call="โทรหาเรา", go="ดูภาพผลงาน ↓",
  facts=[("16.9 kWp", "แผงโซลาร์ 650 W จำนวน 26 แผง บนหลังคาด้านตะวันตกเฉียงใต้"), ("15 kW", "อินเวอร์เตอร์ไฮบริด Solis 3 เฟส"),
         ("32 kWh", "แบตเตอรี่ลิเธียม LiFePO4 Solis 16 kWh × 2 ลูก"), ("ไฟสำรอง", "สวิตช์สลับแหล่งจ่ายอัตโนมัติ (ATS) จ่ายไฟให้วงจรสำรองเมื่อไฟดับ"),
         ("640 V DC", "แรงดันสตริงที่วัดได้ตอนเริ่มใช้งาน")],
  fh="ระบบที่ติดตั้ง", fsub="ใช้ไฟโซลาร์ก่อน ตามด้วยแบตเตอรี่ แล้วจึงใช้ไฟ กฟภ. อาคารจึงใช้ไฟของตัวเองได้ทั้งกลางวันและกลางคืน",
  gh="ตั้งแต่รถขนของจนถึงหลักดิน", gsub="คลิกที่ภาพเพื่อเปิดขนาดเต็ม",
  caps=[("พร้อมขึ้นเส้นทางภูเขา", "รางยึดแผง แผงโซลาร์ และอุปกรณ์ในกล่อง จัดเรียงแน่นสำหรับการเดินทางไกลไปแม่ฮ่องสอน"),
        ("ไม่ลืมสักชิ้น", "ตรวจท่อร้อยสาย รางยึด และกล่องอุปกรณ์ครบก่อนรถออก ช่างจึงมีของครบทุกชิ้นที่หน้างาน"),
        ("แผงเหนือหุบเขา", "แผงบนหลังคาด้านตะวันตกเฉียงใต้ ฉากหลังเป็นทิวเขาของแม่ฮ่องสอน"),
        ("แถวแผงเรียบร้อย", "แผงเรียงเป็นแถวตรง ระยะเท่ากัน ยึดบนรางบนหลังคา เว้นที่ขอบไว้สำหรับล้างแผง"),
        ("ตามแนวสันหลังคา", "แผงเรียงตามหลังคายาว เว้นครอบสันหลังคาไว้ น้ำฝนจึงไหลได้สะดวก"),
        ("รางทุกเส้นต่อลงดิน", "สายดินสีเขียวเหลืองต่อรางและกรอบแผงเข้าด้วยกัน เมื่อเกิดไฟรั่ว กระแสจึงไหลลงดิน ไม่ผ่านตัวคน"),
        ("ห้องอุปกรณ์", "อินเวอร์เตอร์บนผนัง แบตเตอรี่ 2 ลูกด้านล่าง ตู้รวมสาย AC-DC และตู้เบรกเกอร์แบตเตอรี่อยู่ระหว่างกลาง สายทุกเส้นเดินในท่อ"),
        ("อุปกรณ์ป้องกันเสิร์จฝั่ง AC", "SPD แบบ 4 ขั้วป้องกันอินเวอร์เตอร์และอาคารจากแรงดันเสิร์จจากฟ้าผ่าที่มาตามสายไฟ"),
        ("เมนเบรกเกอร์", "เบรกเกอร์แบบ MCCB บนสายเมน ตัดไฟทั้งระบบได้อย่างปลอดภัย"),
        ("สวิตช์สลับแหล่งจ่ายอัตโนมัติ", "ATS 4 ขั้ว 63 A สลับวงจรสำรองไปรับไฟจากอินเวอร์เตอร์เมื่อไฟ กฟภ. ดับ และสลับกลับเมื่อไฟมา"),
        ("เบรกเกอร์ PV และ SPD ฝั่ง DC", "แต่ละสตริงมีเบรกเกอร์ DC ของตัวเอง พร้อม SPD ฝั่ง DC ติดตั้งข้างกัน"),
        ("วัดแรงดันสตริง: 640 V DC", "วัดแรงดันทุกสตริงก่อนเปิดระบบ และเทียบกับค่าที่ออกแบบไว้"),
        ("ร่องเดินสาย", "สายไฟเดินใต้ดินในท่อ ฝังใต้ทางเดิน ป้องกันความเสียหาย"),
        ("บ่อดินที่ตัวอาคาร", "กล่องต่อหลักดินชุบกัลวาไนซ์บนโครงเหล็กที่โคนผนังอาคาร จุดที่สายดินต่อกับหลักดิน"),
        ("จุดต่อสายดินระยะใกล้", "สายดินเข้ากล่องในท่อ จุดต่อภายในเข้าถึงได้สำหรับการทดสอบ")],
  hh="ระบบทำงานอย่างไรในแต่ละวัน",
  steps=["เช้าถึงบ่าย: แผงโซลาร์จ่ายไฟให้อาคารก่อน และนำไฟส่วนที่เหลือชาร์จแบตเตอรี่ 32 kWh",
         "เย็นและกลางคืน: แบตเตอรี่จ่ายไฟให้อาคาร จึงซื้อไฟจาก กฟภ. น้อยมากหรือไม่ต้องซื้อเลย",
         "เมื่อไฟ กฟภ. ดับ สวิตช์สลับแหล่งจ่ายจะจ่ายไฟให้วงจรสำรองจากแบตเตอรี่และแผงโซลาร์",
         "เราติดตามระบบออนไลน์ ดูการผลิตไฟ ระดับแบตเตอรี่ และค่าที่วัดได้จากกริด "
         "<a href=\"/th/technical-notes.html#case-ct-ratio-58000\">อ่านกรณีศึกษาเรื่อง CT ratio จากหน้างานนี้ →</a>"],
  ch="กำลังวางแผนติดโซลาร์พร้อมแบตเตอรี่สำรองอยู่ใช่ไหม?",
  cp="ส่งบิลค่าไฟและภาพหลังคามาให้เรา เราคำนวณขนาดแผงและแบตเตอรี่ตามการใช้งานจริง ออกแบบระบบ และติดตั้งแบบครบวงจรได้ทั่วประเทศไทย แม้ในพื้นที่ห่างไกล",
  cbtn="ขอคำปรึกษาฟรี", cform="/th/#consult",
  card=("16.9 kWp + 32 kWh", "ไฮบริดที่แม่ฮ่องสอน", "ปางหมู แม่ฮ่องสอน")))

if __name__ == "__main__":
    p = MHS
    src = Path(p["src"])
    if src.exists():
        for i, n in enumerate(p["names"]):
            f, out = src / f"{i + 1}.jpg", ROOT / pp.img(p, n).lstrip("/")
            if f.exists() and not out.exists():
                pp.watermark(f, out)
        shutil.copy(ROOT / pp.img(p, p["og"]).lstrip("/"), ROOT / "images" / f"project-{p['slug']}.jpg")
    pp.build(p, "en"); pp.build(p, "th")
    for name in (f"{p['slug']}.html", f"th/{p['slug']}.html"):  # portrait photos: show the whole picture
        f = ROOT / name; s = f.read_text(encoding="utf-8")
        f.write_text(s.replace(".pdgal.hs a{aspect-ratio:4/3}", ".pdgal.hs a{aspect-ratio:3/4}"), encoding="utf-8")
    pp.grid("index.html", p, p["en"]["card"], f"/{p['slug']}.html")
    pp.grid("th/index.html", dict(p, before='["15.6 kWp ออฟกริด'), p["th"]["card"], f"/th/{p['slug']}.html")
    pp.grid("zh/index.html", dict(p, before='["15.6 kWp 离网'), p["zh"], f"/{p['slug']}.html")
    pp.sitemap(p["slug"])
    sm = ROOT / "sitemap.xml"; x = sm.read_text(encoding="utf-8")
    x = re.sub(rf"(<loc>https://solaress.org(?:/th)?/{p['slug']}</loc>\n    <lastmod>)2026-12-02", r"\g<1>2026-12-21", x)
    sm.write_text(x, encoding="utf-8")
