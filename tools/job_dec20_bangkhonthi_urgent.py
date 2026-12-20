# -*- coding: utf-8 -*-
"""Jobs page 20 Dec 2026: URGENT PV cleaning + string check, Bang Khonthi, Samut Songkhram (5 kWp).
Kris asked for an urgent PV cleaning job in the area after the plant review (yield about half of 2024, string PV1 low).
Built from the standing card pv-om-hw-bangkhonthi (same photo, area and pay guide), placed as the newest job.
Idempotent. Run: python3 tools/job_dec20_bangkhonthi_urgent.py, then tools/job_links.py, tools/job_search.py,
tools/pv_clean_photo.py, tools/job_order.py, tools/site_search.py, tools/analytics_tag.py"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC, NEW = "pv-om-hw-bangkhonthi", "pv-cleaning-bangkhonthi-urgent"

T = {
 "en": dict(
  kind_old="Project based · paid per job<span class=\"posted\"> · Posted 18 Oct 2026</span>",
  kind_new="Project based · paid per job · URGENT<span class=\"posted\"> · Posted 20 Dec 2026</span>",
  h3_old="<h3>PV cleaning + system audit & maintenance</h3>",
  h3_new="<h3>URGENT: PV cleaning + string check, 5 kWp (output down by about half)</h3>",
  hot='<div class="fact hot"><b>ASAP</b>Start</div>',
  fit=("Urgent visit. Monitoring shows this 5 kWp plant now produces about half of what it did in 2024, with no inverter alarm. "
       "Clean the panels and measure both strings before and after, so we can tell dirt from a faulty panel. "
       "Metal-sheet roof: use safe work-at-height practice. Do not open the inverter or DC isolator beyond taking readings."),
  dl_t="What to deliver", dl=[
   "Photos of the array and its surroundings before cleaning (shading from trees or buildings)",
   "Voc and Isc of string PV1 and string PV2 before cleaning, with the time and sun conditions",
   "Clean all panels with a soft brush and clean water (no detergent, no high-pressure jet)",
   "Voc and Isc of PV1 and PV2 again after cleaning, under good sun",
   "Inverter screen or app values of PV1/PV2 voltage and current, before and after",
   "Thermal scan of every panel in PV1 (then PV2) and of every MC4 connector, if you have a camera",
   "Check and tighten MC4 connectors, the DC isolator and the inverter DC terminals; note any heat marks",
   "Count the panels in each string and note the panel model from the label",
   "Photos after cleaning, and of your team working on site",
   "A written report on the Solar ESS form (download below) with findings and advice"],
  job="URGENT PV cleaning + string check – Bang Khonthi, Samut Songkhram (5 kWp)",
  go_old="Quote for this job →"),
 "th": dict(
  kind_old="งานรายโครงการ · จ่ายเป็นรายงาน<span class=\"posted\"> · ลงประกาศ 18 ต.ค. 2569</span>",
  kind_new="งานรายโครงการ · จ่ายเป็นรายงาน · ด่วน<span class=\"posted\"> · ลงประกาศ 20 ธ.ค. 2569</span>",
  h3_old="<h3>ล้างแผง + ตรวจสอบและบำรุงรักษาระบบ</h3>",
  h3_new="<h3>ด่วน: ล้างแผง + ตรวจสตริง ระบบ 5 kWp (ผลิตไฟลดลงประมาณครึ่งหนึ่ง)</h3>",
  hot='<div class="fact hot"><b>ด่วน</b>เริ่มงาน</div>',
  fit=("งานด่วน ข้อมูลจากระบบติดตามพบว่าระบบ 5 kWp นี้ผลิตไฟได้เพียงประมาณครึ่งหนึ่งของปี 2567 โดยอินเวอร์เตอร์ไม่แจ้งเตือน "
       "ล้างแผงและวัดค่าทั้งสองสตริงก่อนและหลังล้าง เพื่อแยกว่าเป็นเพราะแผงสกปรกหรือแผงเสีย "
       "หลังคาเมทัลชีท ต้องปฏิบัติตามหลักการทำงานบนที่สูง ห้ามเปิดอินเวอร์เตอร์หรือ DC isolator นอกจากเพื่อวัดค่า"),
  dl_t="สิ่งที่ต้องส่งมอบ", dl=[
   "ภาพแผงและบริเวณรอบ ๆ ก่อนล้าง (เงาจากต้นไม้หรืออาคาร)",
   "ค่า Voc และ Isc ของสตริง PV1 และ PV2 ก่อนล้าง พร้อมเวลาและสภาพแสงแดด",
   "ล้างแผงทุกแผงด้วยแปรงขนนุ่มและน้ำสะอาด (ห้ามใช้น้ำยาหรือเครื่องฉีดน้ำแรงดันสูง)",
   "ค่า Voc และ Isc ของ PV1 และ PV2 อีกครั้งหลังล้าง ในช่วงแดดดี",
   "ค่าแรงดันและกระแส PV1/PV2 จากหน้าจออินเวอร์เตอร์หรือแอป ก่อนและหลังล้าง",
   "ภาพถ่ายความร้อนของทุกแผงใน PV1 (แล้วตามด้วย PV2) และขั้วต่อ MC4 ทุกจุด (ถ้ามีกล้อง)",
   "ตรวจและขันขั้วต่อ MC4, DC isolator และขั้ว DC ที่อินเวอร์เตอร์ บันทึกรอยไหม้หรือความร้อน",
   "นับจำนวนแผงในแต่ละสตริง และจดรุ่นแผงจากฉลาก",
   "ภาพหลังล้าง และภาพทีมงานขณะทำงานที่หน้างาน",
   "รายงานตามแบบฟอร์มของ Solar ESS (ดาวน์โหลดด้านล่าง) สรุปสิ่งที่พบและคำแนะนำ"],
  job="ด่วน ล้างแผง + ตรวจสตริง – บางคนที สมุทรสงคราม (5 kWp)",
  go_old="เสนอราคางานนี้ →"),
}


def build(card, t):
    c = card.replace(f'id="{SRC}"', f'id="{NEW}"').replace('data-posted="2026-10-18"', 'data-posted="2026-12-20"')
    c = re.sub(r'data-q="([^"]*)"', lambda m: f'data-q="{m[1]} urgent ด่วน pv cleaning ล้างแผง string check ตรวจสตริง"', c, count=1)
    for k in ("kind", "h3"):
        assert t[k + "_old"] in c, (k, t[k + "_old"]); c = c.replace(t[k + "_old"], t[k + "_new"], 1)
    c = re.sub(r'(<div class="facts">.*?)(</div>\n)', lambda m: m[1] + t["hot"] + m[2], c, count=1, flags=re.S)
    c = re.sub(r'<p class="fit">.*?</p>', f'<p class="fit">{t["fit"]}</p>', c, count=1, flags=re.S)
    c = re.sub(r'<details class="dlv"><summary>.*?</details>',
               f'<details class="dlv" open><summary>{t["dl_t"]} <span>({len(t["dl"])})</span></summary><ul>' + "".join(f"<li>{x}</li>" for x in t["dl"]) + "</ul></details>",
               c, count=1, flags=re.S)
    c = re.sub(r'data-job="[^"]*"', f'data-job="{t["job"]}"', c, count=1)
    c = re.sub(r"<!--jl-->.*?<!--/jl-->", "", c, flags=re.S)  # job_links.py adds the admin link
    return c


for lang, path in (("en", "job.html"), ("th", "th/job.html")):
    p = ROOT / path
    s = p.read_text(encoding="utf-8")
    s = re.sub(rf'<article class="card p[^"]*" id="{NEW}".*?</article>\n?', "", s, flags=re.S)
    i = s.find(f'id="{SRC}"'); st = s.rfind("<article", 0, i); e = s.find("</article>", i) + len("</article>")
    new = build(s[st:e], T[lang])
    m = re.search(r'<article class="card p[^"]*" id="', s)
    s = s[:m.start()] + new + "\n" + s[m.start():]
    p.write_text(s, encoding="utf-8")
    print(path, "inserted", NEW)
