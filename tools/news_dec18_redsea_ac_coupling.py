# -*- coding: utf-8 -*-
"""18 Dec 2026: Solar ESS Research Brief RB-2026-01 "Energy independence through AC coupling: lessons from the Red Sea
off-grid solar-storage microgrid" (EN + TH, Kris: publish both languages; findings supported by citations).
Newest article on /news.html and /th/news.html (id redsea-ac-coupling-research-brief), with the watermarked PDFs.
Also adds the id to the Innovation topic in tools/news_topics.py. Idempotent.
Run, then tools/news_topics.py, tools/build_share.py, tools/news_latest.py, tools/site_search.py, tools/news_menu.py"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ID = "redsea-ac-coupling-research-brief"
SEP = 'style="max-width:760px;margin-top:64px;padding-top:48px;border-top:1.5px solid var(--navy)"'
PDF = {"en": "/downloads/Solar-ESS-Research-Brief-RedSea-AC-Coupling-Energy-Independence-EN_Rev01_WM_20261218.pdf",
       "th": "/downloads/Solar-ESS-Research-Brief-RedSea-AC-Coupling-Energy-Independence-TH_Rev01_WM_20261218.pdf"}
IMG = {"en": "/images/research-redsea-ac-coupling-en.jpg", "th": "/images/research-redsea-ac-coupling-th.jpg"}
SRCS = [("pv magazine", "https://www.pv-magazine.com/2026/09/01/worlds-largest-solar-storage-microgrid-goes-online-in-saudi-arabia/"),
        ("PV Tech", "https://www.pv-tech.org/acwa-power-starts-commercial-operations-340mw-off-grid-solar-plus-storage-project/"),
        ("Guinness World Records", "https://www.guinnessworldrecords.com/world-records/771279-highest-capacity-off-grid-battery-based-energy-storage-facility"),
        ("ESS News", "https://www.ess-news.com/2024/09/18/huawei-unveils-worlds-largest-microgrid-featuring-1-3-gwh-of-battery-storage/"),
        ("IEEE Power and Energy Magazine 22(6), 2024", "https://doi.org/10.1109/MPE.2024.3433318"),
        ("NREL Research Roadmap on Grid-Forming Inverters, 2020", "https://www.nrel.gov/docs/fy21osti/73476.pdf")]
T = {
 "en": dict(eyebrow="18 December 2026 · Innovation · Solar ESS research brief",
  h2="Energy independence through AC coupling: lessons from the world's largest off-grid solar and battery microgrid",
  lede="The Red Sea project in Saudi Arabia runs an entire tourism destination on solar power and batteries, with no connection to the national grid. Our new research brief analyses it as an AC-coupled system and shows what its design means for homes and businesses in Thailand.",
  pts=[("The system", "340–358 MWac of solar and about 1,227 MWh of batteries, the largest off-grid battery installation in the world (1,125.18 MWh verified by Guinness World Records in May 2025), in commercial operation since September 2026."),
       ("How it works", "Grid-forming battery inverters set the voltage and frequency for the whole network; the solar inverters follow that grid and are turned down when the batteries are full. This is AC coupling at the scale of a region."),
       ("Finding 1", "The battery is sized to carry one night at average load: our model of an average day needs about 990 of the 1,227 MWh installed, leaving about 20% margin."),
       ("Finding 2", "“100% renewable” describes the energy, not the supply: the project keeps 112.5 MW of backup generation, about 1.3 times its average load, for long low-sun spells."),
       ("Finding 3", "The published output (up to 760,000 MWh a year) and CO₂ savings (about 600,000 t) agree with each other; some vendor figures do not, and we explain why."),
       ("For your home or business", "The same three roles, a grid-forming hybrid inverter, grid-following solar and a backup source, work at home scale. Our two-house design in Chiang Rai follows the same rules: storage for one night with margin, and PEA as the backup.")],
  dl=("Full research brief (PDF, 6 pages)", "Project profile, architecture diagram, six findings with the calculations, a day-long energy model, the residential comparison, open questions and 15 references.", "Download the brief (PDF) ↓"),
  alt="First page of the Solar ESS research brief on the Red Sea AC-coupled microgrid",
  cta=("/#consult", "Ask about AC coupling for your site"), src="Sources:", tail="Research brief by Solar ESS Working Group; the findings are our calculations from published data."),
 "th": dict(eyebrow="18 ธันวาคม 2569 · นวัตกรรม · บทความวิจัย Solar ESS",
  h2="อิสระทางพลังงานด้วย AC Coupling: บทเรียนจากไมโครกริดโซลาร์และแบตเตอรี่นอกระบบสายส่งที่ใหญ่ที่สุดในโลก",
  lede="โครงการ Red Sea ในซาอุดีอาระเบียจ่ายไฟให้แหล่งท่องเที่ยวทั้งพื้นที่ด้วยพลังงานแสงอาทิตย์และแบตเตอรี่ โดยไม่เชื่อมต่อระบบสายส่งแห่งชาติ บทความวิจัยใหม่ของเราวิเคราะห์โครงการนี้ในฐานะระบบ AC Coupling และอธิบายว่าการออกแบบนี้มีความหมายอย่างไรต่อบ้านและธุรกิจในประเทศไทย",
  pts=[("ระบบ", "โซลาร์ 340–358 MWac และแบตเตอรี่ประมาณ 1,227 MWh ระบบแบตเตอรี่นอกระบบสายส่งที่ใหญ่ที่สุดในโลก (Guinness World Records รับรอง 1,125.18 MWh เมื่อพฤษภาคม 2568) เริ่มดำเนินการเชิงพาณิชย์เดือนกันยายน 2569"),
       ("หลักการทำงาน", "อินเวอร์เตอร์แบตเตอรี่แบบ grid-forming กำหนดแรงดันและความถี่ให้ทั้งโครงข่าย อินเวอร์เตอร์โซลาร์ทำงานตามกริดนั้น และถูกลดกำลังเมื่อแบตเตอรี่เต็ม นี่คือ AC Coupling ในระดับภูมิภาค"),
       ("ข้อค้นพบที่ 1", "แบตเตอรี่ออกแบบให้จ่ายไฟได้หนึ่งคืนที่โหลดเฉลี่ย แบบจำลองวันเฉลี่ยของเราใช้ประมาณ 990 จาก 1,227 MWh ที่ติดตั้ง เหลือส่วนเผื่อประมาณ 20%"),
       ("ข้อค้นพบที่ 2", "“พลังงานหมุนเวียน 100%” หมายถึงพลังงาน ไม่ใช่ความต่อเนื่องของการจ่ายไฟ โครงการยังมีเครื่องกำเนิดไฟฟ้าสำรอง 112.5 MW ประมาณ 1.3 เท่าของโหลดเฉลี่ย สำหรับช่วงแดดน้อยต่อเนื่อง"),
       ("ข้อค้นพบที่ 3", "พลังงานต่อปีที่เผยแพร่ (สูงสุด 760,000 MWh) และการลด CO₂ (ประมาณ 600,000 ตัน) สอดคล้องกัน แต่ตัวเลขจากผู้ขายบางข้อไม่สอดคล้อง และเราอธิบายเหตุผลไว้"),
       ("สำหรับบ้านหรือธุรกิจของคุณ", "สามบทบาทเดียวกัน คืออินเวอร์เตอร์ไฮบริดแบบ grid-forming โซลาร์แบบ grid-following และแหล่งไฟสำรอง ใช้ได้ในระดับบ้าน ระบบบ้านสองหลังที่เราออกแบบในเชียงรายใช้หลักการเดียวกัน คือแบตเตอรี่สำหรับหนึ่งคืนพร้อมส่วนเผื่อ และใช้ไฟ กฟภ. เป็นไฟสำรอง")],
  dl=("บทความวิจัยฉบับเต็ม (PDF 6 หน้า)", "ข้อมูลโครงการ แผนภาพสถาปัตยกรรม ข้อค้นพบ 6 ข้อพร้อมการคำนวณ แบบจำลองพลังงานตลอดวัน การเปรียบเทียบกับระบบบ้าน คำถามที่ยังเปิดอยู่ และเอกสารอ้างอิง 15 รายการ", "ดาวน์โหลดบทความ (PDF) ↓"),
  alt="หน้าแรกของบทความวิจัย Solar ESS เรื่องไมโครกริด AC Coupling ทะเลแดง",
  cta=("/th/#consult", "ปรึกษาเรื่อง AC Coupling สำหรับพื้นที่ของคุณ"), src="ที่มา:", tail="บทความวิจัยโดย คณะทำงาน Solar ESS ผลการวิเคราะห์เป็นการคำนวณของเราจากข้อมูลที่เผยแพร่"),
}


def article(lang):
    t = T[lang]
    lis = "".join(f'<li style="margin-bottom:10px"><b>{a}:</b> {b}</li>' for a, b in t["pts"])
    srcs = " · ".join(f'{n} <a href="{u}" rel="noopener">↗</a>' for n, u in SRCS)
    box = (f'<div class="rptdl" style="display:grid;grid-template-columns:150px minmax(0,1fr);gap:20px;align-items:center;margin-top:22px;padding:18px;border:1.5px solid var(--line);background:#fff">'
           f'<a href="{PDF[lang]}" target="_blank" rel="noopener"><img src="{IMG[lang]}" alt="{t["alt"]}" loading="lazy" style="width:100%;height:auto;display:block;border:1px solid var(--line)"></a>'
           f'<div><b style="font-size:18px">{t["dl"][0]}</b><p style="margin:6px 0 12px;color:var(--mute)">{t["dl"][1]}</p>'
           f'<a class="btn" href="{PDF[lang]}" download>{t["dl"][2]}</a></div></div>')
    return (f'<article id="{ID}" data-topics="innovation" style="max-width:760px">\n'
            f'<p class="eyebrow">{t["eyebrow"]}</p><h2 style="font-size:clamp(26px,3.6vw,40px)">{t["h2"]}</h2>\n'
            f'<p class="lede" style="margin-top:16px;opacity:1">{t["lede"]}</p>\n'
            f'<ul style="margin-top:22px;padding-left:20px">{lis}</ul>\n{box}\n'
            f'<p style="margin-top:22px;display:flex;gap:10px;flex-wrap:wrap"><a class="btn" href="{t["cta"][0]}">{t["cta"][1]}</a></p>\n'
            f'<p style="margin-top:28px;font-size:14px;color:var(--mute)">{t["src"]} {srcs}. {t["tail"]}</p>\n</article>\n')


for lang, path in (("en", "news.html"), ("th", "th/news.html")):
    p = ROOT / path
    s = p.read_text(encoding="utf-8")
    s = re.sub(rf'<article id="{ID}".*?</article>\n?', "", s, flags=re.S)
    m = re.search(r'<article id="([^"]+)"( data-topics="[^"]*")? style="[^"]*">', s)
    first = re.sub(r'style="[^"]*"', SEP, m.group(0))
    s = s[:m.start()] + article(lang) + first + s[m.end():]
    p.write_text(s, encoding="utf-8")
    print("article on", path, "before", m.group(1))

# topic tag (news_topics.py rewrites data-topics from its TOPICS lists)
tp = ROOT / "tools/news_topics.py"
s = tp.read_text(encoding="utf-8")
if f"'{ID}'" not in s:
    s = s.replace(" 'innovation': [", f" 'innovation': ['{ID}', ", 1)
    tp.write_text(s, encoding="utf-8")
    print("added to Innovation topic")
