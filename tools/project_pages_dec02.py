# -*- coding: utf-8 -*-
"""2 Dec 2026: three new projects, each with its own page and a card in the home-page project grid (EN/TH/ZH):
- "Homestay in Chiangrai": 100% off-grid resort, Mae Suai area, Chiang Rai (15.6 kWp, Solis 16 kW, 64 kWh)
  -> /homestay-chiangrai.html, /th/homestay-chiangrai.html
- "Residential Solar Roof in Hadyai": 7.8 kWp + 16 kWh on a home roof in Hat Yai, Songkhla (installed by GPSS)
  -> /hatyai-residential.html, /th/hatyai-residential.html
- "Sustainable Farm in Songkhla": rooftop solar on a farm building (no size published, so listed last);
  installed by GPSS (Green Power Solar Cell System Co., Ltd.) and Songkla Solar Cell (credited as installers, 3 Dec 2026)
  -> /songkhla-farm.html, /th/songkhla-farm.html
Cards are inserted so the grid stays largest to smallest; a card links to its page (optional 5th field in the P list).
Hidden plant data: each page carries <script type="application/json" id="plant-meta"> with the plant code, postcode,
province and area (not displayed), for matching installers to nearby plants later.
Public rules: no customer name, no prices, approximate location only (GPS/date stamp cropped from source photos).
Photos: images/project-<slug>-<name>_Rev01_20261202.jpg, watermarked from <SRC>/1..n.jpg if present
(watermark() from tools/plant_design_page.py); the grid card uses images/project-<slug>.jpg.
The Songkhla farm photos are published without the watermark (_Rev02_20261203), as Kris asked on 3 Dec 2026.
Idempotent. Run: python3 tools/project_pages_dec02.py, then tools/analytics_tag.py, tools/accessibility.py,
tools/site_search.py, tools/build_share.py"""
import json, os, re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from plant_design_page import watermark, CSS as GAL_CSS  # noqa: E402
from service_pages import CSS as SVC_CSS, hero, section  # noqa: E402

SUF = "_Rev01_20261202.jpg"
PCSS = """<style id="hs-css">
.hsf{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,190px),1fr));gap:16px;margin-top:26px}
.hsf div{background:var(--white);border:1.5px solid var(--line);border-left:5px solid var(--navy);padding:16px 18px}
.hsf b{display:block;font-size:clamp(26px,3vw,34px);line-height:1.1}
.hsf span{color:var(--mute);font-size:15px}
.pdgal.hs{grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr))}
.pdgal.hs a{aspect-ratio:4/3}.pdgal.hs img{object-fit:cover}
</style>
"""

HOMESTAY = dict(
 plant=dict(code="SH-57180-16-01", postcode="57180", province="Chiang Rai", area="Mae Suai", platform="SolisCloud"),
 slug="homestay-chiangrai", src=os.environ.get("HOMESTAY_SRC", "/home/claude/homestay_src"), before='["13 kWp',
 names=["aerial", "building", "equipment-wall", "battery-room", "equipment-wall-wide", "earth-test"],
 sizes={"aerial": (1600, 1200), "building": (1600, 649), "equipment-wall": (1110, 1474), "battery-room": (960, 1706),
        "equipment-wall-wide": (869, 1881), "earth-test": (1108, 1477)},
 og="building", zh=("15.6 kWp 离网 + 64 kWh", "清莱民宿", "泰国清莱府湄素"),
 en=dict(
  title="Homestay in Chiangrai: a 100% off-grid resort | Solar ESS",
  desc="A 100% off-grid homestay resort in Mae Suai, Chiang Rai: 15.6 kWp of solar, a 16 kW Solis inverter and 64 kWh of LiFePO4 batteries, designed and installed by Solar ESS.",
  eyebrow="Projects · Homestay in Chiangrai", h1="A resort that runs<br>100% off the grid.",
  lede="Four new guest houses, a staff room and storage at a homestay in the Mae Suai area of Chiang Rai, with no grid connection at all. "
       "Solar ESS designed and built the whole system: the solar roof, the battery room, the switchboards and the earthing. Completed November 2026.",
  call="Call us", go="See the photos ↓",
  facts=[("15.6 kWp", "24 × LONGi 650 W solar panels"), ("16 kW", "Solis single-phase off-grid hybrid inverter"),
         ("64 kWh", "4 × Solis 16 kWh LiFePO4 batteries"), ("0 grid", "100% off-grid: no PEA connection"),
         ("4.77 Ω", "Earth resistance, 3-pole test (target ≤ 5 Ω)")],
  fh="The system", fsub="Everything the resort uses comes from the sun, stored in its own battery room.",
  gh="From the air to the earth rod", gsub="Click a picture to open it full size.",
  caps=[("The site from the air", "The new battery-room building with its solar roof sits beside the row of new guest houses. The main house keeps its own, separate solar system."),
        ("Battery room and solar roof", "24 panels on the roof of a purpose-built building: a closed battery room at one end, open shaded space under the rest of the roof."),
        ("The equipment wall", "Inverter in the centre, AC distribution on the left, the main switchboard on the right. The four batteries stand below with the DC box between them, on a galvanised steel frame, every cable in conduit or trunking."),
        ("Ready for handover", "A clean, ventilated room with a fire extinguisher by the door. Batteries sit on a raised base off the floor."),
        ("The full wall", "One frame carries everything, so the room stays clear and every part can be reached for checks and service."),
        ("Earth test: 4.77 Ω", "Measured with a 3-pole earth tester at the earth rod, below the 5 Ω we aim for. Good earthing protects people and equipment, and matters even more with no grid.")],
  hh="How it runs each day",
  steps=["Morning to afternoon: the panels power the guest houses and charge the batteries at the same time.",
         "Evening and night: the 64 kWh battery bank carries the rooms, lights, fridges and pumps until the sun comes back.",
         "Big loads such as water heaters are best run in the middle of the day, straight from the sun.",
         "We follow the plant online and check production, battery level and loads, so problems are seen early."],
  ch="Planning an off-grid resort or homestay?",
  cp="Send us your load list and a few photos of the site. We size the panels and batteries for your real use, draw the plant, and build it turnkey anywhere in Thailand.",
  cbtn="Book a free consultation", cform="/#consult",
  card=("15.6 kWp off-grid + 64 kWh", "Homestay in Chiangrai", "Mae Suai, Chiang Rai")),
 th=dict(
  title="โฮมสเตย์ในเชียงราย: รีสอร์ตออฟกริด 100% | Solar ESS",
  desc="รีสอร์ตโฮมสเตย์ออฟกริด 100% ที่แม่สรวย เชียงราย: แผงโซลาร์ 15.6 kWp อินเวอร์เตอร์ Solis 16 kW และแบตเตอรี่ LiFePO4 64 kWh ออกแบบและติดตั้งโดย Solar ESS",
  eyebrow="ผลงาน · โฮมสเตย์ในเชียงราย", h1="รีสอร์ตที่ใช้ไฟ<br>ออฟกริด 100%",
  lede="บ้านพักใหม่ 4 หลัง ห้องพนักงาน และห้องเก็บของ ของโฮมสเตย์ในพื้นที่แม่สรวย เชียงราย ที่ไม่ต่อไฟ กฟภ. เลย "
       "Solar ESS ออกแบบและติดตั้งทั้งระบบ ตั้งแต่หลังคาโซลาร์ ห้องแบตเตอรี่ ตู้ไฟ ไปจนถึงระบบสายดิน แล้วเสร็จพฤศจิกายน 2569",
  call="โทรหาเรา", go="ดูภาพผลงาน ↓",
  facts=[("15.6 kWp", "แผงโซลาร์ LONGi 650 W จำนวน 24 แผง"), ("16 kW", "อินเวอร์เตอร์ออฟกริดไฮบริด Solis 1 เฟส"),
         ("64 kWh", "แบตเตอรี่ลิเธียม LiFePO4 Solis 16 kWh × 4 ลูก"), ("0 กริด", "ออฟกริด 100% ไม่ต่อไฟ กฟภ."),
         ("4.77 Ω", "ค่าความต้านทานดิน วัดแบบ 3 ขั้ว (เป้าหมาย ≤ 5 Ω)")],
  fh="ระบบที่ติดตั้ง", fsub="ไฟทุกหน่วยที่รีสอร์ตใช้มาจากแสงแดด และเก็บไว้ในห้องแบตเตอรี่ของตัวเอง",
  gh="ตั้งแต่ภาพมุมสูงจนถึงหลักดิน", gsub="คลิกที่ภาพเพื่อเปิดขนาดเต็ม",
  caps=[("ภาพมุมสูง", "อาคารห้องแบตเตอรี่หลังคาโซลาร์ตั้งอยู่ข้างแถวบ้านพักใหม่ ส่วนบ้านหลักยังใช้ระบบโซลาร์เดิมของตัวเองแยกกัน"),
        ("ห้องแบตเตอรี่และหลังคาโซลาร์", "แผง 24 แผงบนหลังคาอาคารที่สร้างขึ้นใหม่ ด้านหนึ่งเป็นห้องแบตเตอรี่แบบปิด ส่วนที่เหลือเป็นพื้นที่โล่งใต้หลังคา"),
        ("ผนังอุปกรณ์", "อินเวอร์เตอร์อยู่ตรงกลาง ตู้จ่ายไฟ AC ด้านซ้าย ตู้เมนด้านขวา แบตเตอรี่ 4 ลูกอยู่ด้านล่างโดยมีตู้ DC อยู่ตรงกลาง ทั้งหมดติดบนโครงเหล็กชุบกัลวาไนซ์ สายทุกเส้นเดินในท่อหรือราง"),
        ("พร้อมส่งมอบ", "ห้องสะอาด ระบายอากาศดี มีถังดับเพลิงข้างประตู แบตเตอรี่วางบนฐานยกสูงจากพื้น"),
        ("ภาพผนังอุปกรณ์ทั้งหมด", "โครงเดียวรับอุปกรณ์ทุกชิ้น ห้องจึงโล่ง และเข้าถึงทุกจุดเพื่อตรวจเช็กและบำรุงรักษาได้ง่าย"),
        ("ทดสอบสายดิน: 4.77 Ω", "วัดด้วยเครื่องทดสอบความต้านทานดินแบบ 3 ขั้วที่หลักดิน ได้ต่ำกว่าเป้าหมาย 5 Ω ระบบสายดินที่ดีปกป้องทั้งคนและอุปกรณ์ และยิ่งสำคัญเมื่อไม่มีไฟ กฟภ.")],
  hh="ระบบทำงานอย่างไรในแต่ละวัน",
  steps=["เช้าถึงบ่าย: แผงโซลาร์จ่ายไฟให้บ้านพัก และชาร์จแบตเตอรี่ไปพร้อมกัน",
         "เย็นและกลางคืน: แบตเตอรี่ 64 kWh จ่ายไฟให้ห้องพัก ไฟส่องสว่าง ตู้เย็น และปั๊มน้ำ จนถึงเช้า",
         "โหลดใหญ่ เช่น เครื่องทำน้ำร้อน ควรใช้ช่วงกลางวันที่มีแดดโดยตรง",
         "เราติดตามระบบออนไลน์ ดูการผลิตไฟ ระดับแบตเตอรี่ และโหลด เพื่อพบปัญหาได้เร็ว"],
  ch="กำลังวางแผนรีสอร์ตหรือโฮมสเตย์ออฟกริดอยู่ใช่ไหม?",
  cp="ส่งรายการเครื่องใช้ไฟฟ้าและภาพหน้างานมาให้เรา เราคำนวณขนาดแผงและแบตเตอรี่ตามการใช้งานจริง ออกแบบระบบ และติดตั้งแบบครบวงจรได้ทั่วประเทศไทย",
  cbtn="ขอคำปรึกษาฟรี", cform="/th/#consult",
  card=("15.6 kWp ออฟกริด + 64 kWh", "โฮมสเตย์ในเชียงราย", "แม่สรวย เชียงราย")))

HATYAI = dict(
 plant=dict(code="SH-90110-10-02", postcode="90110", province="Songkhla", area="Khlong Hae, Hat Yai", platform="SolisCloud",
            installer="GPSS (Green Power Solar Cell System Co., Ltd.)"),
 slug="hatyai-residential", src=os.environ.get("HATYAI_SRC", "/home/claude/hatyai_src"), before='["5.0 kWp',
 names=["roof-top", "roof-wide", "house", "roof-arrays", "roof-angle"],
 sizes={n: (1600, 1200) for n in ["roof-top", "roof-wide", "house", "roof-arrays", "roof-angle"]},
 # 3 Dec 2026: size corrected from "10 kWp" to the as-built 7.8 kWp (12 panels) + 10 kW inverter + 16 kWh battery
 # (SolisCloud plant SH-90110-10-02); installer GPSS credited, as Kris asked.
 og="house", zh=("7.8 kWp + 16 kWh", "合艾住宅屋顶太阳能", "泰国宋卡府合艾"),
 en=dict(
  title="Residential Solar Roof in Hadyai, Songkhla: 7.8 kWp with battery | Solar ESS",
  desc="A 7.8 kWp hybrid solar roof with a 16 kWh battery on a family home in Hat Yai, Songkhla, installed by GPSS (Green Power Solar Cell System Co., Ltd.).",
  eyebrow="Projects · Residential Solar Roof in Hadyai", h1="7.8 kWp and a battery<br>on a family home in Hat Yai.",
  lede="A two-storey family home in Hat Yai, Songkhla, with a busy hip tile roof. Twelve panels sit in two arrays, one on the east roof and one on the west, "
       "clear of the ridges and valleys, with the cables run in conduit to the equipment. A 10 kW hybrid inverter and a 16 kWh battery keep solar power for the evening. "
       "<b>Installed by GPSS (Green Power Solar Cell System Co., Ltd.)</b>, a partner in our network in the south.",
  call="Call us", go="See the photos ↓",
  facts=[("7.8 kWp", "12 solar panels in two arrays, east and west roofs"), ("10 kW", "Solis single-phase hybrid inverter"),
         ("16 kWh", "Battery storage for the evening and night"), ("Installer", "GPSS (Green Power Solar Cell System Co., Ltd.)")],
  fh="The system", fsub="A home roof with many hips and valleys: the layout follows the roof, not the other way round.",
  gh="The roof from above", gsub="Drone photos after installation. Click a picture to open it full size.",
  caps=[("Two arrays, two roof faces", "Each array sits on its own roof face, set back from the ridges, hips and valleys so rain runs off freely and the tiles stay easy to service."),
        ("Straight down", "From directly above, the arrays fill the clear part of each face and leave room to walk around them for cleaning and checks."),
        ("The home from the street", "From the front the panels sit high on the main roof and keep the look of the house tidy."),
        ("Tidy cable runs", "The DC cables run in conduit along the roof and down to the equipment, protected from sun and rain."),
        ("From another angle", "The two arrays and the cable route seen together, with the garden and the back roof below.")],
  hh="How it works for the family",
  steps=["The panels make most of their power from late morning to mid-afternoon.",
         "The house uses that solar power first, and what is left charges the 16 kWh battery.",
         "In the evening the battery runs the house, so less is bought from the grid.",
         "Production and battery level can be followed online, so problems are seen early."],
  ch="Thinking about solar for your home?",
  cp="Send us your electricity bill and a few photos of your roof. Together with partners such as GPSS, we design the layout for your roof and install it turnkey anywhere in Thailand.",
  cbtn="Book a free consultation", cform="/#consult",
  card=("7.8 kWp + 16 kWh", "Residential Solar Roof in Hadyai", "Hat Yai, Songkhla")),
 th=dict(
  title="โซลาร์รูฟบ้านพักอาศัย หาดใหญ่ สงขลา: 7.8 kWp พร้อมแบตเตอรี่ | Solar ESS",
  desc="โซลาร์รูฟไฮบริด 7.8 kWp พร้อมแบตเตอรี่ 16 kWh บนบ้านพักอาศัยที่หาดใหญ่ สงขลา ติดตั้งโดย GPSS (Green Power Solar Cell System Co., Ltd.)",
  eyebrow="ผลงาน · โซลาร์รูฟบ้านพักอาศัย หาดใหญ่", h1="7.8 kWp พร้อมแบตเตอรี่<br>บนบ้านพักอาศัยที่หาดใหญ่",
  lede="บ้านสองชั้นที่หาดใหญ่ จังหวัดสงขลา หลังคากระเบื้องทรงปั้นหยาที่มีหลายสัน แผง 12 แผงแบ่งเป็น 2 ชุด บนหลังคาด้านตะวันออกและด้านตะวันตก "
       "เว้นระยะจากสันและรางน้ำหลังคา และเดินสายในท่อไปยังอุปกรณ์ อินเวอร์เตอร์ไฮบริด 10 kW กับแบตเตอรี่ 16 kWh เก็บไฟโซลาร์ไว้ใช้ตอนเย็น "
       "<b>ติดตั้งโดย GPSS (Green Power Solar Cell System Co., Ltd.)</b> พันธมิตรในเครือข่ายของเราในภาคใต้",
  call="โทรหาเรา", go="ดูภาพผลงาน ↓",
  facts=[("7.8 kWp", "แผงโซลาร์ 12 แผง 2 ชุด หลังคาด้านตะวันออกและตะวันตก"), ("10 kW", "อินเวอร์เตอร์ไฮบริด Solis 1 เฟส"),
         ("16 kWh", "แบตเตอรี่เก็บไฟไว้ใช้ตอนเย็นและกลางคืน"), ("ผู้ติดตั้ง", "GPSS (Green Power Solar Cell System Co., Ltd.)")],
  fh="ระบบที่ติดตั้ง", fsub="หลังคาบ้านที่มีหลายสันและรางน้ำ: วางแผงให้เข้ากับหลังคา ไม่ใช่ปรับหลังคาให้เข้ากับแผง",
  gh="หลังคาจากมุมสูง", gsub="ภาพจากโดรนหลังติดตั้งเสร็จ คลิกที่ภาพเพื่อเปิดขนาดเต็ม",
  caps=[("แผง 2 ชุด บนหลังคา 2 ด้าน", "แต่ละชุดอยู่บนหลังคาด้านของตัวเอง เว้นระยะจากสันหลังคาและรางน้ำ น้ำฝนไหลได้สะดวก และดูแลกระเบื้องได้ง่าย"),
        ("มุมตรงจากด้านบน", "มองจากด้านบน แผงเต็มพื้นที่โล่งของหลังคาแต่ละด้าน และเหลือที่เดินรอบแผงสำหรับล้างและตรวจเช็ก"),
        ("บ้านจากด้านหน้า", "จากหน้าบ้าน แผงอยู่สูงบนหลังคาหลัก บ้านยังดูเรียบร้อย"),
        ("เดินสายเรียบร้อย", "สาย DC เดินในท่อบนหลังคาลงไปยังอุปกรณ์ ป้องกันแดดและฝน"),
        ("อีกมุมหนึ่ง", "เห็นแผงทั้ง 2 ชุดและแนวเดินสายพร้อมกัน กับสวนและหลังคาด้านหลัง")],
  hh="ระบบช่วยครอบครัวอย่างไร",
  steps=["แผงผลิตไฟได้มากที่สุดช่วงสายถึงบ่าย",
         "บ้านใช้ไฟจากโซลาร์ก่อน ส่วนที่เหลือชาร์จเข้าแบตเตอรี่ 16 kWh",
         "ตอนเย็นแบตเตอรี่จ่ายไฟให้บ้าน จึงซื้อไฟจาก กฟภ. น้อยลง",
         "ติดตามการผลิตไฟและระดับแบตเตอรี่ได้ทางออนไลน์ เพื่อพบปัญหาได้เร็ว"],
  ch="กำลังคิดติดโซลาร์ที่บ้านอยู่ใช่ไหม?",
  cp="ส่งบิลค่าไฟและภาพหลังคาบ้านมาให้เรา เราร่วมกับพันธมิตรอย่าง GPSS ออกแบบการวางแผงให้เข้ากับหลังคา และติดตั้งแบบครบวงจรได้ทั่วประเทศไทย",
  cbtn="ขอคำปรึกษาฟรี", cform="/th/#consult",
  card=("7.8 kWp + 16 kWh", "โซลาร์รูฟบ้านพักอาศัย หาดใหญ่", "หาดใหญ่ สงขลา")))

FN = ["site-front", "site-oblique", "site-overhead", "roof-rows", "roof-top", "roof-top-2", "roof-oblique", "roof-close"]
FARM = dict(
 plant=dict(code="", postcode="", province="Songkhla", area="", platform="", installer="GPSS (Green Power Solar Cell System Co., Ltd.) and Songkla Solar Cell"),  # postcode to add
 watermark=False, suf="_Rev02_20261203.jpg",  # 3 Dec 2026: Kris asked for no watermark (photos of a partner's install)
 slug="songkhla-farm", src=os.environ.get("FARM_SRC", "/home/claude/farm_src"), before=None,  # no size given: listed last
 names=FN, sizes={n: (1600, 1200) for n in FN},
 og="site-front", zh=("屋顶太阳能", "宋卡可持续农场", "泰国宋卡府"),
 en=dict(
  title="Sustainable Farm in Songkhla: rooftop solar | Solar ESS",
  desc="Rooftop solar on the main building of a sustainable farm in Songkhla, southern Thailand, installed by GPSS (Green Power Solar Cell System Co., Ltd.) and Songkla Solar Cell.",
  eyebrow="Projects · Sustainable Farm in Songkhla", h1="A farm that grows<br>its own power.",
  lede="A farm set among oil palm and rubber plantations in Songkhla, southern Thailand. Two long rows of panels run along the sunny side of its main building, "
       "so the farm makes its own clean power right where it uses it, during the working day. "
       "<b>Installed by GPSS (Green Power Solar Cell System Co., Ltd.) and Songkla Solar Cell</b>, partners in our network in the south.",
  call="Call us", go="See the photos ↓",
  facts=[("Rooftop", "Two long rows of panels on the main farm building"), ("Metal sheet", "Rails clamped to the roof seams, no extra roof load on the ground"),
         ("Daytime use", "Solar power is used on site while the farm works"), ("Installer", "GPSS (Green Power Solar Cell System Co., Ltd.) and Songkla Solar Cell")],
  fh="The system", fsub="A big, open roof facing the sun: the best place for a farm's power plant.",
  gh="The farm from the air", gsub="Drone photos after installation. Click a picture to open it full size.",
  caps=[("The farm and its surroundings", "The solar building in the middle of the farm, with plantations all around."),
        ("From the other side", "The panels run almost the full length of the main building."),
        ("Straight down", "Seen from above, the arrays sit on the side of the roof that gets the most sun."),
        ("Two rows, one roof", "Two long rows follow the roof steps, with walkways left between them for cleaning and checks."),
        ("Neat lines", "Panels set in straight runs along the roof, clear of the edges and the ridge."),
        ("Ready for service", "The layout leaves space at the ends and between rows, so every panel can be reached."),
        ("The full roof", "The arrays and the farm's service buildings and cooling units beside the main hall."),
        ("Close up", "Panels clamped to rails on the metal-sheet roof, set in long, even rows.")],
  hh="How it works for the farm",
  steps=["The panels make most of their power from late morning to mid-afternoon, when the farm is busiest.",
         "That power is used on site first, so less is bought from the grid during the working day.",
         "Running pumps, cooling and other big loads in the daytime raises the savings.",
         "Production can be followed online, so any drop is seen early and fixed quickly."],
  ch="Thinking about solar for your farm or factory?",
  cp="Send us your electricity bill and a photo of your roof. Together with partners such as GPSS and Songkla Solar Cell, we design the plant for your roof and your loads, and build it turnkey anywhere in Thailand.",
  cbtn="Book a free consultation", cform="/#consult",
  card=("Rooftop solar", "Sustainable Farm in Songkhla", "Songkhla, Thailand")),
 th=dict(
  title="ฟาร์มยั่งยืนในสงขลา: โซลาร์รูฟท็อป | Solar ESS",
  desc="โซลาร์รูฟท็อปบนอาคารหลักของฟาร์มยั่งยืนในจังหวัดสงขลา ภาคใต้ ติดตั้งโดย GPSS (Green Power Solar Cell System Co., Ltd.) และ Songkla Solar Cell",
  eyebrow="ผลงาน · ฟาร์มยั่งยืนในสงขลา", h1="ฟาร์มที่ผลิต<br>ไฟฟ้าใช้เอง",
  lede="ฟาร์มท่ามกลางสวนปาล์มและสวนยางในจังหวัดสงขลา ภาคใต้ แผงโซลาร์ 2 แถวยาวติดตั้งตลอดด้านที่รับแดดของอาคารหลัก "
       "ฟาร์มจึงผลิตไฟสะอาดใช้เองตรงจุดที่ใช้งาน ในช่วงเวลาทำงาน "
       "<b>ติดตั้งโดย GPSS (Green Power Solar Cell System Co., Ltd.) และ Songkla Solar Cell</b> พันธมิตรในเครือข่ายของเราในภาคใต้",
  call="โทรหาเรา", go="ดูภาพผลงาน ↓",
  facts=[("รูฟท็อป", "แผง 2 แถวยาวบนอาคารหลักของฟาร์ม"), ("หลังคาเมทัลชีท", "รางยึดกับลอนหลังคา ไม่ต้องใช้พื้นที่บนดิน"),
         ("ใช้ไฟกลางวัน", "ใช้ไฟโซลาร์ในฟาร์มขณะทำงาน"), ("ผู้ติดตั้ง", "GPSS (Green Power Solar Cell System Co., Ltd.) และ Songkla Solar Cell")],
  fh="ระบบที่ติดตั้ง", fsub="หลังคากว้างที่หันรับแดด คือที่ที่ดีที่สุดสำหรับโรงไฟฟ้าของฟาร์ม",
  gh="ฟาร์มจากมุมสูง", gsub="ภาพจากโดรนหลังติดตั้งเสร็จ คลิกที่ภาพเพื่อเปิดขนาดเต็ม",
  caps=[("ฟาร์มและพื้นที่โดยรอบ", "อาคารโซลาร์อยู่กลางฟาร์ม ล้อมรอบด้วยสวนปาล์มและสวนยาง"),
        ("มองจากอีกด้าน", "แผงเรียงเกือบตลอดความยาวของอาคารหลัก"),
        ("มุมตรงจากด้านบน", "มองจากด้านบน แผงอยู่บนหลังคาด้านที่รับแดดมากที่สุด"),
        ("2 แถว บนหลังคาเดียว", "แผง 2 แถวยาวตามระดับหลังคา เว้นทางเดินระหว่างแถวสำหรับล้างและตรวจเช็ก"),
        ("แนวแผงเรียบร้อย", "แผงเรียงเป็นแนวตรงตามหลังคา เว้นระยะจากขอบและสันหลังคา"),
        ("พร้อมดูแลรักษา", "เว้นพื้นที่ที่ปลายแถวและระหว่างแถว เข้าถึงแผงได้ทุกแผง"),
        ("หลังคาทั้งหมด", "แผงโซลาร์กับอาคารบริการและเครื่องทำความเย็นของฟาร์มข้างอาคารหลัก"),
        ("ภาพใกล้", "แผงยึดกับรางบนหลังคาเมทัลชีท เรียงเป็นแถวยาวสม่ำเสมอ")],
  hh="ระบบช่วยฟาร์มอย่างไร",
  steps=["แผงผลิตไฟได้มากที่สุดช่วงสายถึงบ่าย ซึ่งเป็นช่วงที่ฟาร์มทำงานมากที่สุด",
         "ฟาร์มใช้ไฟจากโซลาร์ก่อน จึงซื้อไฟจาก กฟภ. น้อยลงในช่วงทำงาน",
         "ใช้ปั๊มน้ำ ระบบทำความเย็น และโหลดใหญ่อื่น ๆ ช่วงกลางวัน จะยิ่งประหยัดมากขึ้น",
         "ติดตามการผลิตไฟได้ทางออนไลน์ เมื่อการผลิตลดลงจึงพบและแก้ไขได้เร็ว"],
  ch="กำลังคิดติดโซลาร์ที่ฟาร์มหรือโรงงานอยู่ใช่ไหม?",
  cp="ส่งบิลค่าไฟและภาพหลังคามาให้เรา เราร่วมกับพันธมิตรอย่าง GPSS และ Songkla Solar Cell ออกแบบระบบตามหลังคาและโหลดของคุณ และติดตั้งแบบครบวงจรได้ทั่วประเทศไทย",
  cbtn="ขอคำปรึกษาฟรี", cform="/th/#consult",
  card=("โซลาร์รูฟท็อป", "ฟาร์มยั่งยืนในสงขลา", "สงขลา ประเทศไทย")))

PROJECTS = [HOMESTAY, HATYAI, FARM]


def plain(src, dst):
    """Same size and quality as watermark(), without the Solar ESS mark."""
    from PIL import Image
    im = Image.open(src).convert("RGB")
    w, h = im.size
    if w > 1600:
        im = im.resize((1600, round(h * 1600 / w)), Image.LANCZOS)
    im.save(dst, "JPEG", quality=85, optimize=True, progressive=True)


def img(p, n):
    return f"/images/project-{p['slug']}-{n}{p.get('suf', SUF)}"


def body(p, t):
    facts = "".join(f"<div><b>{a}</b><span>{b}</span></div>" for a, b in t["facts"])
    figs = "".join(f'<figure id="{n}"><a href="{img(p, n)}" target="_blank" rel="noopener"><img src="{img(p, n)}" alt="{a}" '
                   f'width="{p["sizes"][n][0]}" height="{p["sizes"][n][1]}" loading="lazy" decoding="async"></a>'
                   f'<figcaption><b>{a}</b><span>{b}</span></figcaption></figure>' for n, (a, b) in zip(p["names"], t["caps"]))
    steps = "".join(f"<li>{s}</li>" for s in t["steps"])
    go = f'<a class="btn" href="#photos" style="background:#16A34A;border-color:#16A34A">{t["go"]}</a>'
    return (hero(t["eyebrow"], t["h1"], t["lede"], t["call"], go)
            + section(t["eyebrow"].split("·")[0].strip(), t["fh"], t["fsub"], f'<div class="hsf">{facts}</div>')
            + section("", t["gh"], t["gsub"], f'<div class="pdgal hs">{figs}</div>', paper=True).replace(
                '<section class="band"', '<section class="band" id="photos"', 1).replace('<p class="eyebrow"></p>', "")
            + section("1 → 4", t["hh"], "", f'<ol class="svsteps">{steps}</ol>')
            + f'<section class="dark band" style="padding-block:56px"><div class="wrap"><h2 class="svh2">{t["ch"]}</h2>'
              f'<p class="lede" style="margin-top:10px">{t["cp"]}</p><div style="margin-top:22px;display:flex;gap:12px;flex-wrap:wrap">'
              f'<a class="btn" href="{t["cform"]}" style="background:#16A34A;border-color:#16A34A">{t["cbtn"]}</a></div></div></section>')


def build(p, lang):
    t, slug = p[lang], p["slug"]
    tpl = "th/quotation.html" if lang == "th" else "quotation.html"
    out = ROOT / (f"th/{slug}.html" if lang == "th" else f"{slug}.html")
    src = (ROOT / tpl).read_text(encoding="utf-8")
    head, rest = src.split("<!--/mnav-->", 1)
    foot = rest[rest.index("<footer"):]
    base = "https://solaress.org"
    url = f"{base}/th/{slug}" if lang == "th" else f"{base}/{slug}"
    head = re.sub(r"<title>.*?</title>", f"<title>{t['title']}</title>", head, flags=re.S)
    for k in ('<meta property="og:title" content="', '<meta name="twitter:title" content="'):
        head = re.sub(re.escape(k) + r'[^"]*', k + t["title"], head)
    for k in ('<meta property="og:description" content="', '<meta name="description" content="', '<meta name="twitter:description" content="'):
        head = re.sub(re.escape(k) + r'[^"]*', k + t["desc"], head)
    head = re.sub(r'(<meta property="og:url" content=")[^"]*', r"\g<1>" + url + ".html", head)
    for k in ('<meta property="og:image" content="', '<meta name="twitter:image" content="'):
        head = re.sub(re.escape(k) + r'[^"]*', k + base + img(p, p["og"]), head)
    w, h = p["sizes"][p["og"]]
    head = re.sub(r'(<meta property="og:image:width" content=")[^"]*', rf"\g<1>{w}", head)
    head = re.sub(r'(<meta property="og:image:height" content=")[^"]*', rf"\g<1>{h}", head)
    head = head.replace(f'{base}/quotation"', f'{base}/{slug}"').replace(f'{base}/th/quotation"', f'{base}/th/{slug}"')
    head = re.sub(r'<link rel="alternate" hreflang="zh-Hans"[^>]*>\n?', "", head)
    head = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', "", head, flags=re.S)
    head = re.sub(r'<style id="(pd|hs)-css">.*?</style>\n?', "", head, flags=re.S)
    head = head.replace("</head>", SVC_CSS + GAL_CSS + PCSS + "</head>", 1)
    head = re.sub(r'<span class="langsw">.*?</span></nav>', lambda m: m.group(0).replace('/zh/quotation.html', f'/{slug}.html')
                  .replace('/th/quotation.html', f'/th/{slug}.html').replace('/quotation.html', f'/{slug}.html'), head, flags=re.S)
    # hidden plant data (not shown on the page) so installers can be matched by area later
    meta = ('<script type="application/json" id="plant-meta">'
            + json.dumps(dict(p.get("plant", {}), project=slug), ensure_ascii=False) + "</script>\n")
    out.write_text(head + "<!--/mnav-->\n" + body(p, t) + "\n" + meta + foot, encoding="utf-8")
    print("wrote", out.relative_to(ROOT))


RENDER_OLD = "<h3>${p[1].replace('&','&amp;')}</h3>"
RENDER_NEW = "<h3>${p[4]?`<a href=\"${p[4]}\" style=\"color:inherit\">${p[1].replace('&','&amp;')} →</a>`:p[1].replace('&','&amp;')}</h3>"


def grid(path, p, card, href):
    f = ROOT / path
    s = f.read_text(encoding="utf-8")
    m = re.search(r'const P=\[(.*?)\];', s, re.S)
    items = [it for it in re.findall(r'\[[^\[\]]*\]', m.group(1)) if f'"{p["slug"]}"' not in it]  # idempotent
    i = len(items) if p["before"] is None else next(k for k, it in enumerate(items) if it.startswith(p["before"]))
    items.insert(i, '["%s","%s","%s","%s","%s"]' % (card[0], card[1], card[2], p["slug"], href))
    s = s[:m.start(1)] + ",".join(items) + s[m.end(1):]
    s = s.replace(RENDER_OLD, RENDER_NEW)
    s = s.replace('.jpg)" role="img" aria-label=', '.jpg)" ${p[4]?\'\':\'role="img"\'} aria-label=')  # a card with a link is not an image
    f.write_text(s, encoding="utf-8")
    print("card on", path, f"({len(items)} projects)")


def sitemap(slug):
    sm = ROOT / "sitemap.xml"
    x = sm.read_text(encoding="utf-8")
    if f"/{slug}</loc>" in x:
        return
    alt = (f'    <xhtml:link rel="alternate" hreflang="en" href="https://solaress.org/{slug}"/>\n'
           f'    <xhtml:link rel="alternate" hreflang="th" href="https://solaress.org/th/{slug}"/>\n'
           f'    <xhtml:link rel="alternate" hreflang="x-default" href="https://solaress.org/{slug}"/>\n')
    entry = "".join(f"  <url>\n    <loc>https://solaress.org{b}/{slug}</loc>\n    <lastmod>2026-12-02</lastmod>\n{alt}  </url>\n" for b in ("", "/th"))
    sm.write_text(x.replace("</urlset>", entry + "</urlset>"), encoding="utf-8")


if __name__ == "__main__":
    for p in PROJECTS:
        src = Path(p["src"])
        if src.exists():
            for i, n in enumerate(p["names"]):
                f = src / f"{i + 1}.jpg"
                if f.exists():
                    (watermark if p.get("watermark", True) else plain)(f, ROOT / img(p, n).lstrip("/"))
            shutil.copy(ROOT / img(p, p["og"]).lstrip("/"), ROOT / "images" / f"project-{p['slug']}.jpg")
        build(p, "en"); build(p, "th")
        grid("index.html", p, p["en"]["card"], f"/{p['slug']}.html")
        grid("th/index.html", p, p["th"]["card"], f"/th/{p['slug']}.html")
        grid("zh/index.html", p, p["zh"], f"/{p['slug']}.html")
        sitemap(p["slug"])
