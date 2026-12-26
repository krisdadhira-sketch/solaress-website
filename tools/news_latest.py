# -*- coding: utf-8 -*-
"""3 Dec 2026: "Newly published" list at the top of the News page (EN /news.html, TH /th/news.html).
Kris could not find newly published stories, so the News page now opens with the latest items from across the
site, each with its date, a one-line description and a link:
- the newest news articles, read from the page itself (eyebrow date, headline, first sentence of the lede);
- new public pages from elsewhere on the site, listed in SITE below (projects, partners, ongoing projects).
Admin-only pages (Monthly Report, Plants) are never listed here.
Re-run after publishing anything new (add public non-news pages to SITE). Idempotent: replaces the block between
<!--latest--> and <!--/latest-->. Run: python3 tools/news_latest.py, then tools/site_search.py"""
import re
from datetime import date
from html import unescape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SHOW = 10

# Public pages published outside the news feed: (date, en title, en text, en link, th title, th text, th link)
SITE = [
 (date(2026, 12, 26), 'Case study 90110: 90% fewer units from PEA, and a battery alarm near full charge',
  'A home with 7.8 kWp of solar and a 16 kWh battery buys about 90% less from PEA; the alarm cause still needs checking.', "/technical-notes.html#case-90110-battery-alarm-near-full",
  'กรณีศึกษา 90110: ซื้อไฟจาก PEA ลดลง 90% และการแจ้งเตือนเมื่อแบตเตอรี่ใกล้เต็ม',
  'บ้านที่มีแผงโซลาร์ 7.8 kWp และแบตเตอรี่ 16 kWh ซื้อไฟจาก PEA ลดลงราว 90% สาเหตุการแจ้งเตือนยังต้องตรวจที่หน้างาน', "/th/technical-notes.html#case-90110-battery-alarm-near-full"),
 (date(2026, 12, 26), 'Energy Critics: Same sunshine, different benefits – Italy vs Thailand',
  'A new video summary: Italy gets less sun than Thailand but makes far more of its electricity from solar.', "/critics.html#v-1q3rDxj9yAQ",
  'Energy Critics: แสงแดดเดียวกัน แต่ประโยชน์ต่างกัน อิตาลีกับไทย',
  'สรุปวิดีโอใหม่: อิตาลีมีแดดน้อยกว่าไทย แต่ผลิตไฟฟ้าจากแสงอาทิตย์ได้มากกว่ามาก', "/th/critics.html#v-1q3rDxj9yAQ"),
 (date(2026, 12, 25), 'Solar backup without a battery: what to expect',
  'Why panel-only backup cuts out when clouds pass, what manufacturers say, and which loads suit it.', "/technical-notes.html#solar-backup-without-battery",
  'ไฟสำรองจากโซลาร์โดยไม่มีแบตเตอรี่: ใช้ได้แค่ไหน',
  'ทำไมไฟสำรองจากแผงอย่างเดียวจึงดับเมื่อเมฆผ่าน ผู้ผลิตระบุไว้อย่างไร และเครื่องใช้ใดเหมาะ', "/th/technical-notes.html#solar-backup-without-battery"),
 (date(2026, 12, 25), '58000 follow-up: the breaker trips when the battery is full and there is no load',
  'Data from a 15 kW three-phase hybrid points to false grid readings from the CTs, not the battery.', "/technical-notes.html#case-58000-breaker-trips-battery-full",
  '58000 ภาคต่อ: เบรกเกอร์ตัดเมื่อแบตเตอรี่เต็มและไม่มีโหลด',
  'ข้อมูลจากระบบไฮบริด 3 เฟส 15 kW ชี้ว่าต้นเหตุน่าจะเป็นค่ากริดที่ไม่จริงจาก CT ไม่ใช่แบตเตอรี่', "/th/technical-notes.html#case-58000-breaker-trips-battery-full"),
 (date(2026, 12, 25), 'Backup power for a forest temple, installed in one day',
  'A backup inverter and battery for a temple at the far end of the power line, with a poem and photos.', "/wat-khun-puai.html",
  'ไฟสำรองสำหรับวัดป่า ติดตั้งเสร็จในวันเดียว',
  'อินเวอร์เตอร์และแบตเตอรี่สำรองสำหรับวัดปลายสายไฟฟ้า พร้อมบทกวีและภาพ (หน้าภาษาอังกฤษ)', "/wat-khun-puai.html"),
 (date(2026, 12, 23), 'Wiring guide: HE100 motor drive and automatic transfer switch (ATS)',
  'Colour diagrams and numbered steps for the 1-phase and 3-phase HE100 drive and a 2-pole or 4-pole ATS.', "/technical-notes.html#he100-motor-drive-and-ats-wiring-guide",
  'คู่มือต่อสาย: ไดรฟ์มอเตอร์ HE100 และสวิตช์สลับแหล่งจ่ายอัตโนมัติ (ATS)',
  'ภาพวงจรสีและขั้นตอนการต่อสายไดรฟ์ HE100 รุ่น 1 เฟสและ 3 เฟส พร้อม ATS แบบ 2 โพลและ 4 โพล', "/th/technical-notes.html#he100-motor-drive-and-ats-wiring-guide"),
 (date(2026, 12, 23), 'Case study 84320: when battery charging holds the solar panels back',
  'Why a 14.19 kWp hybrid system with healthy panels produced less than it could, from eight months of data.', "/technical-notes.html#case-84320-solar-held-back-by-battery-charging",
  'กรณีศึกษา 84320: เมื่อการชาร์จแบตเตอรี่จำกัดการผลิตของแผงโซลาร์',
  'ทำไมระบบไฮบริด 14.19 kWp ที่แผงปกติจึงผลิตไฟได้น้อยกว่าที่ควร จากข้อมูล 8 เดือน', "/th/technical-notes.html#case-84320-solar-held-back-by-battery-charging"),
 (date(2026, 12, 23), 'MCB or MCCB? Breaker guide for 6 to 16 kW single-phase hybrid and off-grid inverters',
  'Which breaker to use on the battery, grid, backup and solar sides of a 48 V system, with suggested sizes.', "/technical-notes.html#breaker-guide-mcb-or-mccb-6-16kw",
  'MCB หรือ MCCB? คู่มือเลือกเบรกเกอร์สำหรับอินเวอร์เตอร์ไฮบริดและออฟกริด 1 เฟส 6 ถึง 16 kW',
  'ควรใช้เบรกเกอร์แบบใดที่ฝั่งแบตเตอรี่ ไฟเข้า ไฟสำรอง และแผงโซลาร์ของระบบ 48 V พร้อมขนาดที่แนะนำ', "/th/technical-notes.html#breaker-guide-mcb-or-mccb-6-16kw"),
 (date(2026, 12, 23), 'Comparison: two 3 kW single-phase on-grid inverters for homes',
  'Side by side, with the better result for each item in green and a guide to which one fits your site.', "/technical-notes.html#on-grid-inverter-3kw-solis-vs-huawei",
  'เปรียบเทียบอินเวอร์เตอร์ออนกริด 1 เฟส 3 kW สำหรับบ้านสองรุ่น',
  'เทียบกันรายการต่อรายการ ผลที่ดีกว่าเป็นสีเขียว พร้อมแนวทางเลือกให้เหมาะกับหน้างาน', "/th/technical-notes.html#on-grid-inverter-3kw-solis-vs-huawei"),
 (date(2026, 12, 21), 'New project: Hybrid in Mae Hong Son, 16.9 kWp with 32 kWh of batteries',
  'A 15 kW three-phase hybrid with a backup circuit, shown in photos from the delivery truck to the earth rod.', "/mae-hong-son-hybrid.html",
  'ผลงานใหม่: ระบบไฮบริดที่แม่ฮ่องสอน 16.9 kWp พร้อมแบตเตอรี่ 32 kWh',
  'ระบบไฮบริด 3 เฟส 15 kW พร้อมวงจรไฟสำรอง ชมภาพตั้งแต่รถขนของจนถึงหลักดิน', "/th/mae-hong-son-hybrid.html"),
 (date(2026, 12, 21), 'Case study: when the meter reads 20 times too high, CT ratio and CT direction',
  'Why a new 15 kW three-phase hybrid showed export at night, how it was corrected, and an on-site checklist.', "/technical-notes.html#case-ct-ratio-58000",
  'กรณีศึกษา: เมื่อมิเตอร์อ่านค่าสูงเกินจริง 20 เท่า ค่า CT ratio และทิศทาง CT',
  'ทำไมระบบไฮบริด 3 เฟส 15 kW แสดงว่าขายไฟตอนกลางคืน วิธีแก้ไข และรายการตรวจสอบหน้างาน', "/th/technical-notes.html#case-ct-ratio-58000"),
 (date(2026, 12, 21), 'Featured package: 3.9 kWp microinverter rooftop, 1 phase',
  'For homes and small shops with a single-phase supply and a metal-sheet roof, with no high-voltage DC string on the roof.', "/package.html",
  'แพ็กเกจแนะนำ: ระบบรูฟท็อปไมโครอินเวอร์เตอร์ 3.9 kWp 1 เฟส',
  'สำหรับบ้านและร้านค้าขนาดเล็ก ไฟ 1 เฟส หลังคาเมทัลชีท ไม่มีสาย DC แรงดันสูงบนหลังคา', "/th/package.html"),
 (date(2026, 12, 21), 'Build story in photos: Homestay in Chiangrai',
  'From the first mounting rails to the finished roofs, the inverter and the labelled switchboard.', "/homestay-chiangrai.html",
  'เรื่องราวการติดตั้งพร้อมภาพ: โฮมสเตย์ที่เชียงราย',
  'ตั้งแต่วางรางยึดแผงวันแรกจนถึงหลังคาที่เสร็จสมบูรณ์ อินเวอร์เตอร์ และตู้ไฟที่ติดป้ายชัดเจน', "/th/homestay-chiangrai.html"),
 (date(2026, 12, 21), 'Build story in photos: Residential Solar Roof in Hadyai',
  'East and west arrays on a hip roof, with the inverter, battery and main board on one frame under the eaves.', "/hatyai-residential.html",
  'เรื่องราวการติดตั้งพร้อมภาพ: โซลาร์รูฟบ้านพักอาศัยที่หาดใหญ่',
  'แผงด้านตะวันออกและตะวันตกบนหลังคาปั้นหยา อินเวอร์เตอร์ แบตเตอรี่ และตู้เมนบนโครงเดียวกันใต้ชายคา', "/th/hatyai-residential.html"),
 (date(2026, 12, 20), 'Technical report: why every load must be after the main breaker in the MDB',
  'PEA rules, the Thai installation standard, other countries\' codes and backfeed cases on connections ahead of the main breaker.', "/technical-notes.html#loads-after-mdb-main-breaker",
  'รายงานทางเทคนิค: ทำไมทุกโหลดต้องต่ออยู่หลังเมนเบรกเกอร์ในตู้ MDB',
  'ระเบียบ กฟภ. มาตรฐานการติดตั้งของไทย มาตรฐานต่างประเทศ และกรณีไฟย้อน เรื่องการต่ออุปกรณ์ก่อนเมนเบรกเกอร์', "/th/technical-notes.html#loads-after-mdb-main-breaker"),
 (date(2026, 12, 20), 'Case study: a 5 kWp plant whose yield halved, with no inverter alarm',
  'Monitoring data from 2024 to 2026, a low string reading, likely causes and a site visit plan.', "/technical-notes.html#case-5kwp-yield-halved-75110",
  'กรณีศึกษา: ระบบ 5 kWp ที่ผลิตไฟลดลงครึ่งหนึ่ง โดยอินเวอร์เตอร์ไม่แจ้งเตือน',
  'ข้อมูลจากระบบติดตามปี 2567–2569 ค่าสตริงที่ต่ำ สาเหตุที่เป็นไปได้ และแผนการเข้าตรวจหน้างาน', "/th/technical-notes.html#case-5kwp-yield-halved-75110"),
 (date(2026, 12, 19), 'Energy Critics: Will 2026 be the hottest year on record? James Hansen\'s forecast',
  'A new video summary: 2026 overtook 2024 from July, and Hansen expects 2027 to be hotter still.', "/critics.html#v-vzv39IRaGeU",
  'Energy Critics: ลุ้น ปี 2026 จะเป็นปีที่โลกร้อนที่สุดในประวัติศาสตร์หรือไม่',
  'สรุปวิดีโอใหม่: ปี 2026 เริ่มแซงปี 2024 ตั้งแต่กรกฎาคม และ ดร.แฮนเซน คาดว่าปี 2027 จะร้อนกว่านี้อีก', "/th/critics.html#v-vzv39IRaGeU"),
 (date(2026, 12, 19), 'New page: National Park Sites Map, from Ratchaburi to Trang',
  'Map of 48 national park offices and ranger stations, with head-office addresses and how to get there by road or boat.', "/national-park-sites.html",
  'หน้าใหม่: แผนที่หน่วยงานอุทยานแห่งชาติ ตั้งแต่ราชบุรีถึงตรัง',
  'แผนที่ที่ทำการและหน่วยพิทักษ์อุทยานแห่งชาติ 48 แห่ง พร้อมที่อยู่และวิธีเดินทางทางรถหรือทางเรือ', "/th/national-park-sites.html"),
 (date(2026, 12, 18), 'Illustrated comparison: Solis 18K vs GoodWe 20K, three-phase hybrids for 48 V batteries',
  'Battery power, solar inputs, uneven phase loads and backup compared, with a guide to which fits your site.', "/technical-notes.html#hybrid-inverter-solis-18k-vs-goodwe-20k",
  'เปรียบเทียบพร้อมภาพประกอบ: Solis 18K กับ GoodWe 20K ไฮบริด 3 เฟส สำหรับแบตเตอรี่ 48 V',
  'เปรียบเทียบกำลังแบตเตอรี่ อินพุตโซลาร์ โหลดไม่สมดุล และการสำรองไฟ พร้อมแนวทางเลือกให้เหมาะกับหน้างาน', "/th/technical-notes.html#hybrid-inverter-solis-18k-vs-goodwe-20k"),
 (date(2026, 12, 18), 'Illustrated guide: upgrading your electricity meter for a home EV charger (PEA areas)',
  'Which meter size you need, the TOU option, the five steps with PEA, the wiring to have ready and the documents.', "/technical-notes.html#ev-charger-meter-upgrade-pea",
  'คู่มือภาพประกอบ: ขยายมิเตอร์ไฟฟ้าเพื่อติดตั้งเครื่องชาร์จ EV ที่บ้าน (เขต กฟภ.)',
  'ต้องใช้มิเตอร์ขนาดไหน ทางเลือก TOU ขั้นตอน 5 ข้อกับ กฟภ. ระบบไฟที่ต้องเตรียม และเอกสาร', "/th/technical-notes.html#ev-charger-meter-upgrade-pea"),
 (date(2026, 12, 18), 'Illustrated comparison: AIKO, LONGi or Jinko, which solar panel should you choose?',
  'Three Tier-1 panels compared on cell technology, efficiency, heat and shading, with our pick for each kind of roof.', "/technical-notes.html#panel-comparison-aiko-longi-jinko",
  'เปรียบเทียบพร้อมภาพประกอบ: AIKO, LONGi หรือ Jinko ควรเลือกแผงโซลาร์ยี่ห้อไหน',
  'เปรียบเทียบแผง Tier-1 สามยี่ห้อ ทั้งเทคโนโลยีเซลล์ ประสิทธิภาพ ความร้อน และเงาบัง พร้อมแผงที่เราเลือกสำหรับหลังคาแต่ละแบบ', "/th/technical-notes.html#panel-comparison-aiko-longi-jinko"),
 (date(2026, 12, 17), 'Illustrated guide: how off-grid AC coupling works',
  'Drawings show a full day, how frequency controls the solar, and what to plan for when the battery is full or empty.', "/technical-notes.html#offgrid-ac-coupling-illustrated",
  'คู่มือภาพประกอบ: AC Coupling แบบออฟกริดทำงานอย่างไร',
  'ภาพประกอบแสดงการทำงานตลอดวัน การใช้ความถี่ควบคุมโซลาร์ และสิ่งที่ต้องเตรียมเมื่อแบตเตอรี่เต็มหรือหมด', "/th/technical-notes.html#offgrid-ac-coupling-illustrated"),
 (date(2026, 12, 17), 'Sample drawing: AC coupling and DC coupling on one single-line diagram, 16 kW',
  'An A3 sample drawing of one off-grid system that uses both, shaded in two colours to show the difference.', "/technical-notes.html#sld-ac-dc-coupling-16kw",
  'แบบตัวอย่าง: AC Coupling และ DC Coupling ใน Single-Line Diagram เดียวกัน 16 kW',
  'แบบตัวอย่างขนาด A3 ของระบบออฟกริดที่ใช้ทั้งสองวิธี แรเงาสองสีให้เห็นความแตกต่างได้ง่าย', "/th/technical-notes.html#sld-ac-dc-coupling-16kw"),
 (date(2026, 12, 17), 'Off-grid single-line diagram set: 5 kW to 200 kW, AC-coupled and DC-coupled',
  'Nine A3 sample sheets for four system sizes, each with a DC-coupled and an AC-coupled drawing.', "/technical-notes.html#sld-set-ac-dc-coupled",
  'ชุด Single-Line Diagram ออฟกริด 5 kW ถึง 200 kW ทั้ง AC และ DC Coupling',
  'แบบตัวอย่างขนาด A3 เก้าแผ่น สำหรับระบบสี่ขนาด แต่ละขนาดมีทั้งแบบ DC Coupling และ AC Coupling', "/th/technical-notes.html#sld-set-ac-dc-coupled"),
 (date(2026, 12, 17), 'New page: Product datasheets, in one place',
  'Makers’ datasheets for equipment in our designs, with the key figures listed beside each file.', "/datasheets.html",
  'หน้าใหม่: ดาต้าชีตอุปกรณ์ รวมไว้ในที่เดียว',
  'ดาต้าชีตจากผู้ผลิตของอุปกรณ์ในงานออกแบบของเรา พร้อมค่าสำคัญข้างแต่ละไฟล์', "/th/datasheets.html"),
 (date(2026, 12, 17), 'Single-line diagram: off-grid AC-coupled system, 33.8 kWp and 64 kWh',
  'A sample A3 drawing with breaker, cable and settings tables for an off-grid solar, battery and generator system.', "/technical-notes.html#sld-offgrid-ac-coupled",
  'ไดอะแกรมเส้นเดียว (SLD): ระบบออฟกริดแบบ AC Coupling 33.8 kWp แบตเตอรี่ 64 kWh',
  'แบบตัวอย่าง A3 พร้อมตารางเบรกเกอร์ สายไฟ และค่าตั้ง สำหรับระบบออฟกริดโซลาร์ แบตเตอรี่ และเครื่องปั่นไฟ', "/th/technical-notes.html#sld-offgrid-ac-coupled"),
 (date(2026, 12, 17), 'Off-grid AC coupling with mixed inverters and microinverters',
  'How different inverter brands can share one off-grid hybrid, and where the limit is.', "/technical-notes.html#ac-coupling-mixed-inverters",
  'AC Coupling แบบออฟกริด เมื่อใช้อินเวอร์เตอร์หลายยี่ห้อร่วมกับไมโครอินเวอร์เตอร์',
  'อินเวอร์เตอร์ต่างยี่ห้อใช้ไฮบริดออฟกริดเครื่องเดียวกันได้อย่างไร และขีดจำกัดอยู่ที่ไหน', "/th/technical-notes.html#ac-coupling-mixed-inverters"),
 (date(2026, 12, 17), 'Off-grid AC coupling in pairs: growing from 16 kW to 96 kW',
  'A building-block design with a size table from one to six pairs, single-phase or three-phase.', "/technical-notes.html#ac-coupling-pairs",
  'AC Coupling แบบออฟกริดเป็นคู่: ขยายระบบจาก 16 kW ถึง 96 kW',
  'การออกแบบเป็นชุด พร้อมตารางขนาดหนึ่งถึงหกคู่ ทั้งแบบ 1 เฟสและ 3 เฟส', "/th/technical-notes.html#ac-coupling-pairs"),
 (date(2026, 12, 17), 'Off-grid single-phase AC coupling: three hybrids in parallel, 48 kW',
  'Three hybrid inverters in parallel with 78 kWp of solar and 240 kWh of storage, and the limits that matter.', "/technical-notes.html#ac-coupling-1phase-offgrid",
  'AC Coupling ออฟกริด 1 เฟส: ไฮบริดสามเครื่องต่อขนาน 48 kW',
  'ไฮบริดสามเครื่องต่อขนาน โซลาร์ 78 kWp แบตเตอรี่ 240 kWh และข้อจำกัดที่ต้องรู้', "/th/technical-notes.html#ac-coupling-1phase-offgrid"),
 (date(2026, 12, 17), 'Off-grid three-phase AC coupling: can a hybrid run a grid-tied inverter?',
  'How single-phase hybrids make a three-phase supply that grid-tied inverters can connect to.', "/technical-notes.html#ac-coupling-3phase-offgrid",
  'AC Coupling ออฟกริด 3 เฟส: ไฮบริดจ่ายไฟให้อินเวอร์เตอร์แบบออนกริดทำงานได้หรือไม่',
  'ไฮบริด 1 เฟสสร้างไฟ 3 เฟสให้อินเวอร์เตอร์ออนกริดต่อเข้าได้อย่างไร', "/th/technical-notes.html#ac-coupling-3phase-offgrid"),
 (date(2026, 12, 17), 'Three-phase AC coupling with the grid: 48 kW and 240 kWh',
  'Where to connect AC-coupled solar so that it keeps running in a power cut.', "/technical-notes.html#ac-coupling-3phase-grid",
  'AC Coupling 3 เฟสที่ต่อกับการไฟฟ้า: 48 kW แบตเตอรี่ 240 kWh',
  'ควรต่อโซลาร์แบบ AC Coupling ที่จุดใด เพื่อให้ทำงานต่อได้เมื่อไฟดับ', "/th/technical-notes.html#ac-coupling-3phase-grid"),
 (date(2026, 12, 15), "Technical review: How AC coupling works",
  "An illustrated review of how solar, battery and grid share the load through the day, and what happens in a power cut.", "/technical-notes.html#ac-coupling-explained",
  "บทวิเคราะห์ทางเทคนิค: AC Coupling ทำงานอย่างไร",
  "บทวิเคราะห์พร้อมภาพประกอบ การแบ่งโหลดระหว่างโซลาร์ แบตเตอรี่ และกริดตลอดวัน และสิ่งที่เกิดขึ้นเมื่อไฟดับ", "/th/technical-notes.html#ac-coupling-explained"),
 (date(2026, 12, 15), "Wiring guide: 350 W water pump on a 50 m supply line",
  "A wiring diagram, technical comparison and bill of materials for two cable and breaker options.", "/technical-notes.html#water-pump-350w-50m-supply-line",
  "คู่มือเดินสาย: ปั๊มน้ำ 350 W สายป้อนยาว 50 ม.",
  "แผนผังการเดินสาย ตารางเปรียบเทียบทางเทคนิค และรายการวัสดุ สำหรับสายไฟและ RCBO 2 ทางเลือก", "/th/technical-notes.html#water-pump-350w-50m-supply-line"),
 (date(2026, 12, 15), "Technical review: Why aged and new lithium batteries should not be connected in parallel",
  "How the weaker battery drags the whole bank down, and what to do instead. Illustrated, with 12 sources.", "/technical-notes.html#aged-vs-new-battery-parallel",
  "บทวิเคราะห์ทางเทคนิค: ทำไมไม่ควรต่อแบตเตอรี่ลิเธียมเก่ากับแบตเตอรี่ใหม่แบบขนาน",
  "ทำไมก้อนที่อ่อนกว่าฉุดทั้งชุด และควรทำอย่างไรแทน พร้อมภาพประกอบ อ้างอิง 12 แหล่ง", "/th/technical-notes.html#aged-vs-new-battery-parallel"),
 (date(2026, 12, 15), "Tariff guide: PEA peak demand charge explained",
  "A factory case study showing why one 15-minute peak can cost more than the energy, with four options compared.", "/technical-notes.html#pea-peak-demand-charge-explained",
  "คู่มืออัตราค่าไฟ: อธิบายค่าความต้องการพลังไฟฟ้า กฟภ.",
  "กรณีศึกษาโรงงาน ทำไมพีค 15 นาทีเดียวจึงแพงกว่าค่าพลังงาน พร้อมเปรียบเทียบ 4 ทางเลือก", "/th/technical-notes.html#pea-peak-demand-charge-explained"),
 (date(2026, 12, 15), "Wiring diagram: a 5.5 kW VFD from a solar hybrid inverter",
  "A one-page drawing for running a 380 V three-phase pump motor from a single-phase solar hybrid system.", "/technical-notes.html#vfd-5-5kw-wiring-diagram",
  "แผนผังการเดินสาย: VFD 5.5 kW จากอินเวอร์เตอร์โซลาร์ไฮบริด",
  "แบบหน้าเดียวสำหรับเดินมอเตอร์ปั๊ม 380 V 3 เฟส จากระบบโซลาร์ไฮบริด 1 เฟส", "/th/technical-notes.html#vfd-5-5kw-wiring-diagram"),
 (date(2026, 12, 13), "Energy Critics: 2026 may be the hottest year on record, but 2027 is likely to be hotter",
  "A new video summary: November 2026 passed 2°C above pre-industrial, and El Niño may make 2027 hotter still.", "/critics.html#v-BI2CxUud5ww",
  "Energy Critics: ปี 2026 มีโอกาสสูงที่ร้อนที่สุดในประวัติศาสตร์ แต่ปี 2027 จะร้อนกว่าปีนี้",
  "สรุปวิดีโอใหม่: พฤศจิกายน 2026 ร้อนกว่ายุคก่อนอุตสาหกรรมเกิน 2 องศา และเอลนีโญอาจทำให้ปี 2027 ร้อนกว่าเดิม", "/th/critics.html#v-BI2CxUud5ww"),
 (date(2026, 12, 8), "Technical guide: Bifacial panels and PID",
  "A plain-language guide for homeowners and business owners on real bifacial gains and how to stop PID power loss.", "/technical-notes.html#bifacial-panels-and-pid-guide",
  "คู่มือเทคนิค: แผงโซลาร์สองหน้า (Bifacial) และ PID",
  "คู่มือเข้าใจง่ายสำหรับเจ้าของบ้านและกิจการ เรื่องพลังงานที่ได้เพิ่มจริงจากแผงสองหน้า และการหยุดการสูญเสียกำลังจาก PID", "/th/technical-notes.html#bifacial-panels-and-pid-guide"),
 (date(2026, 12, 5), "New TSIA partners: GPSS and Songkla Solar Cell",
  "Our partners in Songkhla: GPSS for large-scale solar roofs, and Songkla Solar Cell for optimised residential systems.", "/team.html#net-songkla-solar-cell",
  "พันธมิตร TSIA ใหม่: GPSS และ Songkla Solar Cell",
  "พันธมิตรของเราในสงขลา GPSS เชี่ยวชาญหลังคาโซลาร์ขนาดใหญ่ และ Songkla Solar Cell เชี่ยวชาญการปรับแต่งระบบขนาดบ้านพักอาศัย", "/th/team.html#net-songkla-solar-cell"),
 (date(2026, 12, 4), "Technical note: a 39 kWp hybrid design with 64.4 kWh battery and whole-building backup",
  "A design that covers a whole monthly power bill all year, with English and Thai summaries and a single-line diagram.", "/technical-notes.html#hybrid-39kwp-goodwe-20kw-64kwh-chiang-rai",
  "ข้อมูลเทคนิค: ระบบไฮบริด 39 kWp แบตเตอรี่ 64.4 kWh สำรองไฟทั้งอาคาร",
  "การออกแบบที่ครอบคลุมค่าไฟทั้งหมดทุกเดือนตลอดปี พร้อมบทสรุปภาษาอังกฤษและภาษาไทย และ Single Line Diagram", "/th/technical-notes.html#hybrid-39kwp-goodwe-20kw-64kwh-chiang-rai"),
 (date(2026, 12, 4), "Technical note: 20 kW three-phase hybrid inverters compared",
  "One page comparing four brands for a 39 kWp array with a 48 V battery and whole-building backup.", "/technical-notes.html#hybrid-inverter-comparison-20kw-3phase",
  "ข้อมูลเทคนิค: เปรียบเทียบไฮบริดอินเวอร์เตอร์ 3 เฟส 20 kW",
  "เอกสาร 1 หน้าเปรียบเทียบ 4 ยี่ห้อ สำหรับแผง 39 kWp แบตเตอรี่ 48 V และสำรองไฟทั้งอาคาร", "/th/technical-notes.html#hybrid-inverter-comparison-20kw-3phase"),
 (date(2026, 12, 4), "Ongoing projects: hybrid system with battery near Mae Hong Son",
  "A 15 kW three-phase hybrid, 16.90 kWp of panels and 32 kWh of batteries on a two-storey building.", "/ongoing.html#mae-hong-son",
  "โครงการที่กำลังดำเนินการ: ระบบไฮบริดพร้อมแบตเตอรี่ ใกล้ตัวเมืองแม่ฮ่องสอน",
  "ไฮบริดอินเวอร์เตอร์ 15 kW 3 เฟส แผงโซลาร์ 16.90 kWp และแบตเตอรี่ 32 kWh บนอาคาร 2 ชั้น", "/th/ongoing.html#mae-hong-son"),
 (date(2026, 12, 4), "Energy Critics: The Petroleum Mafia",
  "A new video summary on oil and gas prices, refining margins and energy policy in Thailand.", "/critics.html#v-EhA0SNgbrHM",
  "Energy Critics: ปิโตรเลียมมาเฟีย",
  "สรุปวิดีโอใหม่เรื่องราคาน้ำมันและก๊าซ ค่าการกลั่น และนโยบายพลังงานของไทย", "/th/critics.html#v-EhA0SNgbrHM"),
 (date(2026, 12, 3), "New project: Homestay in Chiangrai, a 100% off-grid resort",
  "15.6 kWp of solar, a 16 kW inverter and 64 kWh of batteries power four guest houses with no grid at all.", "/homestay-chiangrai.html",
  "ผลงานใหม่: โฮมสเตย์ในเชียงราย รีสอร์ตออฟกริด 100%",
  "แผงโซลาร์ 15.6 kWp อินเวอร์เตอร์ 16 kW และแบตเตอรี่ 64 kWh จ่ายไฟให้บ้านพัก 4 หลัง โดยไม่ต่อไฟ กฟภ. เลย", "/th/homestay-chiangrai.html"),
 (date(2026, 12, 3), "New project: Residential Solar Roof in Hadyai, 7.8 kWp with battery",
  "Twelve panels and a 16 kWh battery on a family home in Hat Yai, installed by GPSS (Green Power Solar Cell System Co., Ltd.).", "/hatyai-residential.html",
  "ผลงานใหม่: โซลาร์รูฟบ้านพักอาศัย หาดใหญ่ 7.8 kWp พร้อมแบตเตอรี่",
  "แผง 12 แผงและแบตเตอรี่ 16 kWh บนบ้านพักอาศัยที่หาดใหญ่ ติดตั้งโดย GPSS (Green Power Solar Cell System Co., Ltd.)", "/th/hatyai-residential.html"),
 (date(2026, 12, 3), "New project: Sustainable Farm in Songkhla",
  "Two long rows of panels on the farm's main building, installed by GPSS (Green Power Solar Cell System Co., Ltd.) and Songkla Solar Cell.", "/songkhla-farm.html",
  "ผลงานใหม่: ฟาร์มยั่งยืนในสงขลา",
  "แผงโซลาร์ 2 แถวยาวบนอาคารหลักของฟาร์ม ติดตั้งโดย GPSS (Green Power Solar Cell System Co., Ltd.) และ Songkla Solar Cell", "/th/songkhla-farm.html"),
 (date(2026, 12, 2), "Our new affiliated partner in water supply management",
  "Elevated water towers and filter systems from our partner, with a solar-powered pump system from Solar ESS.", "/water-partner.html",
  "พันธมิตรใหม่ด้านการจัดการน้ำประปา",
  "หอถังสูงและระบบกรองน้ำจากพันธมิตร พร้อมระบบปั๊มน้ำพลังงานแสงอาทิตย์จาก Solar ESS", "/th/water-partner.html"),
 (date(2026, 12, 2), "Ongoing projects: Chiang Rai off-grid homestay finished",
  "Phase 2 (16 kW off-grid, 48 kWh) is handed over; the Mae Khao Tom off-grid resort and the Chonburi rooftop continue.", "/ongoing.html",
  "โครงการที่กำลังดำเนินการ: โฮมสเตย์ออฟกริดในเชียงรายเสร็จแล้ว",
  "เฟส 2 (ออฟกริด 16 kW แบตเตอรี่ 48 kWh) ส่งมอบแล้ว ส่วนรีสอร์ตออฟกริดแม่ข้าวต้มและหลังคาโซลาร์ที่ชลบุรียังดำเนินต่อ", "/th/ongoing.html"),
]

EN_M = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
TH_M = ["มกราคม", "กุมภาพันธ์", "มีนาคม", "เมษายน", "พฤษภาคม", "มิถุนายน", "กรกฎาคม", "สิงหาคม", "กันยายน", "ตุลาคม", "พฤศจิกายน", "ธันวาคม"]
T = {
 "en": dict(h="Newly published", sub="The latest stories, projects and pages on solaress.org.", read="Read →",
            fmt=lambda d: f"{d.day} {EN_M[d.month - 1]} {d.year}", news="news.html"),
 "th": dict(h="เผยแพร่ล่าสุด", sub="เรื่องราว ผลงาน และหน้าใหม่ล่าสุดบน solaress.org", read="อ่าน →",
            fmt=lambda d: f"{d.day} {TH_M[d.month - 1]} {d.year + 543}", news="th/news.html"),
}
CSS = """<style id="nlatest-css">
.nlatest{max-width:960px;margin:8px 0 48px;border:1.5px solid var(--line);border-top:5px solid var(--navy);background:var(--white);padding:20px 22px}
.nlatest h2{font-size:clamp(22px,2.6vw,30px);margin:0}.nlatest .sub{color:var(--mute);margin:4px 0 12px}
.nlatest ol{list-style:none;margin:0;padding:0}
.nlatest li{display:grid;grid-template-columns:150px 1fr;gap:4px 16px;padding:12px 0;border-top:1px solid var(--line)}
.nlatest time{color:var(--mute);font-size:14px;padding-top:2px}
.nlatest a{font-weight:700;color:inherit}.nlatest p{margin:2px 0 0;font-size:15px;color:var(--mute)}
@media(max-width:640px){.nlatest li{grid-template-columns:1fr}}
</style>
"""


def parse_date(txt, lang):
    months = EN_M if lang == "en" else TH_M
    m = re.match(r"\s*(\d{1,2})\s+(\S+)\s+(\d{4})", txt)
    if not m or m.group(2) not in months:
        return None
    y = int(m.group(3)) - (543 if lang == "th" else 0)
    return date(y, months.index(m.group(2)) + 1, int(m.group(1)))


def first_sentence(html_text, limit=170):
    t = unescape(re.sub(r"<[^>]+>", "", html_text)).strip()
    m = re.match(r"(.+?[.!?])(\s|$)", t)
    s = m.group(1) if m else t
    if len(s) > limit:
        s = s[:limit].rsplit(" ", 1)[0] + "…"
    return s


def build(lang):
    t = T[lang]
    f = ROOT / t["news"]
    s = f.read_text(encoding="utf-8")
    items = []
    page = "/" + t["news"]
    for m in re.finditer(r'<article id="([^"]+)"[^>]*>\s*<p class="eyebrow">([^<]*)</p>\s*<h2[^>]*>(.*?)</h2>\s*'
                         r'(?:<p class="lede"[^>]*>(.*?)</p>)?', s, re.S):
        d = parse_date(m.group(2), lang)
        if d:
            title = unescape(re.sub(r"<[^>]+>", "", m.group(3))).strip()
            items.append((d, 1, title, first_sentence(m.group(4) or ""), f"{page}#{m.group(1)}"))
    for d, et, ex, el, tt, tx, tl in SITE:
        items.append((d, 0, et if lang == "en" else tt, ex if lang == "en" else tx, el if lang == "en" else tl))
    items = sorted(items, key=lambda x: x[0], reverse=True)[:SHOW]  # newest first; stable, so same-day order is kept
    lis = "".join(f'<li><time datetime="{d.isoformat()}">{t["fmt"](d)}</time><div><a href="{link}">{title}</a>'
                  f'{f"<p>{desc}</p>" if desc else ""}</div></li>' for d, _, title, desc, link in items)
    block = (f'<!--latest--><section class="nlatest" id="latest" aria-labelledby="latest-h"><h2 id="latest-h">{t["h"]}</h2>'
             f'<p class="sub">{t["sub"]}</p><ol>{lis}</ol></section><!--/latest-->\n')
    s = re.sub(r"<!--latest-->.*?<!--/latest-->\n?", "", s, flags=re.S)
    s = re.sub(r'<style id="nlatest-css">.*?</style>\n?', "", s, flags=re.S)
    s = s.replace("</head>", CSS + "</head>", 1)
    i = s.index('<nav class="ntopics"')
    s = s[:i] + block + s[i:]
    # hide the list while a topic filter is on (#topic-...), show it for "All news"
    js = '<script id="nlatest-js">(function(){function f(){var e=document.getElementById("latest");if(e)e.style.display=location.hash.indexOf("#topic-")===0?"none":""}addEventListener("hashchange",f);f()})();</script>\n'
    s = re.sub(r'<script id="nlatest-js">.*?</script>\n?', "", s, flags=re.S)
    s = s.replace('<script id="ntopics-js">', js + '<script id="ntopics-js">', 1)
    f.write_text(s, encoding="utf-8")
    print(f"{t['news']}: {len(items)} latest items")


if __name__ == "__main__":
    build("en"); build("th")
