# -*- coding: utf-8 -*-
"""Technical page, Safety & protection topic (15 Dec 2026): VFD 5.5 kW wiring diagram (DWG VFD-5R5-01 Rev01, Thai).
Kris: "create watermark with solar ess logo and publish tonight". Source PDF watermarked with the Solar ESS logo
(faded, centred) + www.solaress.org, saved as downloads/...-TH_Rev01_WM_20261215.pdf.
No prices, names, customer details or exact locations. Idempotent (<!--t1215vfd--> markers).
Run, then tools/build_share.py, tools/site_search.py, tools/analytics_tag.py."""
import re, subprocess
from pathlib import Path
import pymupdf as fitz

ROOT = Path(__file__).resolve().parents[1]
PDF = "downloads/Solar-ESS-VFD-5.5kW-Wiring-Diagram-TH_Rev01_WM_20261215.pdf"
NID = "vfd-5-5kw-wiring-diagram"

T = {
 "en": ("Wiring diagram", "Wiring a 5.5 kW VFD from a solar hybrid inverter: 220 V single-phase in, 380 V three-phase out, with overload protection",
        "One-page drawing for running a 380 V three-phase pump motor from a single-phase solar hybrid system. Power and control circuits, cable and device sizing, and the VFD settings, with two layers of overload protection (the VFD's motor overload function and a thermal overload relay that drops the RUN command).",
        ["Power circuit: inverter, MCB, RCCB, SPD, VFD, overload relay and motor, with grounding",
         "Control terminals: RUN/STOP, float or pressure switch, external fault and fault alarm relay",
         "Sizing table: inverter (≥ 10 kW, ≥ 50 A continuous), breaker, RCD, cables and motor connection (Y or Δ)",
         "VFD settings for pumps: acceleration, 25–50 Hz range, carrier frequency",
         "Safety notes: nothing switched on U V W, 5-minute wait after power-off, control cable separation"]),
 "th": ("แผนผังการเดินสาย", "แผนผังการเดินสาย VFD 5.5 kW จากอินเวอร์เตอร์โซลาร์ไฮบริด: เข้า 220 V 1 เฟส ออก 380 V 3 เฟส พร้อมการป้องกันโหลดเกิน",
        "แบบหน้าเดียวสำหรับเดินมอเตอร์ปั๊ม 380 V 3 เฟส จากระบบโซลาร์ไฮบริด 1 เฟส ครบทั้งวงจรกำลัง วงจรควบคุม ขนาดอุปกรณ์และสาย และการตั้งค่า VFD พร้อมการป้องกันโหลดเกิน 2 ชั้น (ฟังก์ชัน motor overload ใน VFD และ thermal overload relay ที่ตัดคำสั่ง RUN)",
        ["วงจรกำลัง: อินเวอร์เตอร์ MCB RCCB SPD VFD overload relay และมอเตอร์ พร้อมระบบกราวด์",
         "ขั้วควบคุม: RUN/STOP สวิตช์ลูกลอยหรือสวิตช์แรงดัน external fault และรีเลย์แจ้งเตือน fault",
         "ตารางขนาด: อินเวอร์เตอร์ (≥ 10 kW, ≥ 50 A ต่อเนื่อง) เบรกเกอร์ RCD สาย และการต่อมอเตอร์ (Y หรือ Δ)",
         "การตั้งค่า VFD สำหรับปั๊ม: เวลาเร่ง ช่วงความถี่ 25–50 Hz และ carrier frequency",
         "ข้อควรระวัง: ห้ามตัด-ต่อที่ด้าน U V W รอ 5 นาทีหลังตัดไฟ แยกสายควบคุมจากสายกำลัง"]),
}
UI = {"en": dict(open="Open PDF (Thai)", dl="Download", pg="page", lang="Thai", note="No prices, names or customer details.", alt="First page of", date="15 Dec 2026"),
      "th": dict(open="เปิด PDF", dl="ดาวน์โหลด", pg="หน้า", lang="ภาษาไทย", note="ไม่มีราคา ชื่อ หรือข้อมูลลูกค้า", alt="หน้าแรกของ", date="15 ธ.ค. 2569")}


def thumb():
    out = ROOT / "images" / f"note-{NID}.jpg"
    if not out.exists():
        subprocess.run(["pdftoppm", "-r", "50", "-jpeg", "-jpegopt", "quality=85", "-f", "1", "-l", "1", "-singlefile",
                        str(ROOT / PDF), str(out.with_suffix(""))], check=True)
    r = fitz.open(ROOT / PDF)[0].rect
    return f"images/{out.name}", round(r.width * 50 / 72), round(r.height * 50 / 72)


def entry(lang):
    u = UI[lang]; kind, h2, p, lis = T[lang]
    pre = "" if lang == "en" else "/"
    img, w, h = thumb()
    return (f'<article class="tnote" id="{NID}"><a href="{pre}{PDF}"><img src="{pre}{img}" alt="{u["alt"]} {h2}" width="{w}" height="{h}" loading="lazy"></a>\n'
            f'<div><p class="meta">{kind} · {u["date"]} · 1 {u["pg"]} · DWG VFD-5R5-01 Rev01 · PDF · {u["lang"]}</p><h2>{h2}</h2>\n<p>{p}</p>\n'
            f'<ul>{"".join(f"<li>{x}</li>" for x in lis)}</ul>\n'
            f'<p class="meta" style="margin-top:10px">{u["note"]} Solar ESS Working Group.</p>\n'
            f'<div class="acts"><a class="btn" href="{pre}{PDF}">{u["open"]}</a><a class="btn ghost" href="{pre}{PDF}" download>{u["dl"]}</a></div></div></article>\n')


for lang, path in (("en", "technical-notes.html"), ("th", "th/technical-notes.html")):
    f = ROOT / path
    s = f.read_text(encoding="utf-8")
    s = re.sub(r"<!--t1215vfd-->.*?<!--/t1215vfd-->\n?", "", s, flags=re.S)
    m = re.search(r'(<section class="topicsec" id="topic-safety"><h2 class="th">[^<]*<small>)(\d+)( [^<]*</small></h2><div class="notes">\n?)', s)
    body_end = s.index("</section>", m.end())
    count = s[m.end():body_end].count('class="tnote"') + 1
    s = s[:m.start()] + m.group(1) + str(count) + m.group(3) + "<!--t1215vfd-->" + entry(lang) + "<!--/t1215vfd-->\n" + s[m.end():]
    f.write_text(s, encoding="utf-8")
    print(path, "safety now", count)
