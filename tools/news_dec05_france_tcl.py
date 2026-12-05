# -*- coding: utf-8 -*-
"""News articles (5 Dec 2026), EN /news.html and TH /th/news.html, newest first:
  1. tcl-solar-c3-810w-back-contact - TCL Solar C3 back-contact module, 810 W / 26.1% (utility scale).
  2. france-ends-2006-2010-solar-fit-contracts - France plans to terminate ~222,000 legacy solar FiT contracts in 2027.
Kris: "summarize and publish" (nightly publish at 11 pm).
Idempotent. Run: python3 tools/news_dec05_france_tcl.py, then tools/news_topics.py, tools/news_latest.py,
tools/build_share.py, tools/site_search.py, tools/news_menu.py"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SEP = 'style="max-width:760px;margin-top:64px;padding-top:48px;border-top:1.5px solid var(--navy)"'

ARTS = [
 ("france-ends-2006-2010-solar-fit-contracts", "adoption",
  [("pv magazine", "https://www.pv-magazine.com/2026/12/05/france-seeks-to-terminate-feed-in-tariff-contracts-for-3-7-gw-of-solar/"),
   ("PV Tech", "https://www.pv-tech.org/france-terminate-3-5gw-solar-pv-contracts/"),
   ("Mercom", "https://mercomindia.com/france-proposes-ending-feed-in-tariffs-for-3-5-gw-of-solar-projects")], {
  "en": dict(eyebrow="5 December 2026 · Global Adoption of Solar Installation",
   h2="France moves to end its 2006–2010 solar feed-in tariff contracts",
   lede="The French government has proposed ending, by law, about 222,000 guaranteed solar feed-in tariff contracts signed under the 2006 and 2010 tariff orders: roughly 3.5 GW of capacity (some reports say 3.7 GW).",
   pts=[("Mostly small systems", "About 217,000 of the contracts belong to systems under 100 kW, around 1 GW in total: mainly homes and small businesses."),
        ("Timeline", "Contracts would end in three steps in 2027: 500 kW and above on 1 February, 100–500 kW on 1 July, and under 100 kW on 1 November."),
        ("Why", "Some contracts pay more than €500/MWh, while solar sold on the market for about €30/MWh on average in 2025. These contracts made about 5% of France's solar power but took about 60% of public solar support, around €1.8 billion a year."),
        ("What small owners get instead", "Systems under 100 kW could sign a new contract capped at €100/MWh until the original end date. Money already paid will not be clawed back."),
        ("Industry reaction", "The trade bodies Enerplan and SER strongly oppose the plan and asked senators to reject it, warning it damages trust among investors and banks."),
        ("Status", "Filed as an amendment to France's 2027 Finance Bill on 26 November 2026; the Senate was due to debate it at the end of November. The final outcome was not confirmed at the time of writing."),
        ("What it means in Thailand", "Guaranteed sell-back prices can change, even after a contract is signed. The safest return comes from using your own solar power and storing the surplus in a battery, which is how Solar ESS designs its systems.")],
   cta=("/#consult", "Plan a system that does not depend on sell-back"), src="Sources:", tail="Summary by Solar ESS Working Group."),
  "th": dict(eyebrow="5 ธันวาคม 2569 · การติดตั้งโซลาร์ทั่วโลก",
   h2="ฝรั่งเศสเตรียมยกเลิกสัญญารับซื้อไฟโซลาร์อัตราพิเศษ ปี 2006–2010",
   lede="รัฐบาลฝรั่งเศสเสนอให้ออกกฎหมายยกเลิกสัญญารับซื้อไฟฟ้าโซลาร์แบบอัตราคงที่ (Feed-in Tariff) ราว 222,000 สัญญา ที่ทำตามประกาศอัตรารับซื้อปี 2006 และ 2010 กำลังผลิตรวมประมาณ 3.5 GW (บางสำนักข่าวรายงาน 3.7 GW)",
   pts=[("ส่วนใหญ่เป็นระบบเล็ก", "ราว 217,000 สัญญาเป็นระบบขนาดต่ำกว่า 100 kW รวมประมาณ 1 GW ส่วนใหญ่เป็นบ้านและธุรกิจขนาดเล็ก"),
        ("กำหนดเวลา", "สัญญาจะสิ้นสุดเป็น 3 ช่วงในปี 2027 ระบบ 500 kW ขึ้นไป 1 กุมภาพันธ์ ระบบ 100–500 kW 1 กรกฎาคม และระบบต่ำกว่า 100 kW 1 พฤศจิกายน"),
        ("เหตุผล", "บางสัญญาจ่ายเกิน 500 ยูโรต่อ MWh ขณะที่ราคาตลาดเฉลี่ยของไฟโซลาร์ในปี 2025 อยู่ราว 30 ยูโรต่อ MWh สัญญากลุ่มนี้ผลิตไฟได้ราว 5% ของไฟโซลาร์ทั้งประเทศ แต่ได้เงินอุดหนุนโซลาร์จากรัฐราว 60% หรือประมาณ 1,800 ล้านยูโรต่อปี"),
        ("ระบบเล็กได้อะไรแทน", "ระบบต่ำกว่า 100 kW ทำสัญญาใหม่ได้ที่อัตราไม่เกิน 100 ยูโรต่อ MWh จนถึงวันสิ้นสุดของสัญญาเดิม และรัฐจะไม่เรียกเงินที่จ่ายไปแล้วคืน"),
        ("ปฏิกิริยาของภาคอุตสาหกรรม", "สมาคม Enerplan และ SER คัดค้านอย่างหนัก และขอให้วุฒิสภาปัดตกข้อเสนอ เพราะจะทำให้นักลงทุนและธนาคารขาดความเชื่อมั่น"),
        ("สถานะ", "ยื่นเป็นคำแปรญัตติในร่างกฎหมายงบประมาณปี 2027 เมื่อ 26 พฤศจิกายน 2569 และกำหนดให้วุฒิสภาอภิปรายช่วงปลายเดือนพฤศจิกายน ขณะเขียนข่าวนี้ยังไม่มีผลยืนยันขั้นสุดท้าย"),
        ("ข้อคิดสำหรับประเทศไทย", "ราคารับซื้อไฟที่รับประกันไว้ก็เปลี่ยนได้ แม้จะเซ็นสัญญาไปแล้ว ผลตอบแทนที่มั่นคงที่สุดมาจากการใช้ไฟโซลาร์เองและเก็บไฟส่วนเกินไว้ในแบตเตอรี่ ซึ่งเป็นแนวทางที่ Solar ESS ใช้ออกแบบระบบ")],
   cta=("/th/#consult", "วางระบบที่ไม่ต้องพึ่งการขายไฟคืน"), src="ที่มา:", tail="สรุปโดย โซลาร์ เอสส์")}),
 ("tcl-solar-c3-810w-back-contact", "innovation",
  [("pv magazine", "https://www.pv-magazine.com/2026/12/03/tcl-solar-unveils-810-w-back-contact-solar-module-with-26-1-efficiency/"),
   ("TaiyangNews", "https://taiyangnews.info/technology/tcl-solar-launches-810-w-bc-module-with-261-efficiency"),
   ("EnergyTrend", "https://www.energytrend.com/news/20261203-52672.html")], {
  "en": dict(eyebrow="5 December 2026 · Innovation",
   h2="TCL Solar launches an 810 W back-contact panel with 26.1% efficiency",
   lede="TCL Solar has launched its C3 series of back-contact (BC) solar modules. The flagship G12-66P, launched on 2 December, is rated at up to 810 W with 26.1% efficiency.",
   pts=[("The panel", "2,384 × 1,303 mm on 210 mm G12 wafers, about 80% bifaciality, and a steel frame rated for 8,100 Pa front and 3,600 Pa rear loads. Certified to IEC 61215 by TÜV SÜD and now in mass production, the company says."),
        ("Technology", "A new T-XBC platform combines Maxeon's back-contact know-how with TCL's own wafer, cell and module processes, including a print-based patterning step instead of lasers."),
        ("Claimed gains", "A UV-to-blue spectral conversion layer is said to add about 0.51% energy yield and cut UV-induced degradation by 60%. These are the manufacturer's figures."),
        ("Who it is for", "Utility-scale plants, including desert and offshore projects. TCL plans 20 GW of BC cell capacity, with full production from Q1 2027."),
        ("Market trend", "Back-contact cells, once a premium rooftop technology, are moving into large power plants, while TOPCon remains the volume choice."),
        ("What it means in Thailand", "At 1.3 m wide this panel is made for solar farms, not house roofs. For homes and businesses, Solar ESS still picks proven Tier-1 panels sized to fit the roof, with strong warranties and local support.")],
   cta=("/#consult", "Ask us which panel fits your roof"), src="Sources:", tail="Summary by Solar ESS Working Group."),
  "th": dict(eyebrow="5 ธันวาคม 2569 · นวัตกรรม",
   h2="TCL Solar เปิดตัวแผง Back Contact 810 W ประสิทธิภาพ 26.1%",
   lede="TCL Solar เปิดตัวแผงโซลาร์ซีรีส์ C3 แบบ Back Contact (BC) รุ่นเรือธง G12-66P เปิดตัวเมื่อ 2 ธันวาคม กำลังสูงสุด 810 W ประสิทธิภาพ 26.1%",
   pts=[("ตัวแผง", "ขนาด 2,384 × 1,303 มม. ใช้เวเฟอร์ G12 ขนาด 210 มม. ค่า Bifaciality ราว 80% โครงเหล็กรับแรงด้านหน้า 8,100 Pa และด้านหลัง 3,600 Pa ผ่านมาตรฐาน IEC 61215 จาก TÜV SÜD และผู้ผลิตระบุว่าเริ่มผลิตจำนวนมากแล้ว"),
        ("เทคโนโลยี", "แพลตฟอร์มใหม่ T-XBC รวมความรู้ด้าน Back Contact ของ Maxeon เข้ากับกระบวนการผลิตเวเฟอร์ เซลล์ และแผงของ TCL เอง รวมถึงการสร้างลวดลายเซลล์ด้วยการพิมพ์แทนเลเซอร์"),
        ("ข้ออ้างจากผู้ผลิต", "ชั้นแปลงแสง UV เป็นแสงสีน้ำเงินช่วยเพิ่มพลังงานที่ผลิตได้ราว 0.51% และลดการเสื่อมจากรังสี UV ลง 60% ตัวเลขเหล่านี้เป็นข้อมูลจากผู้ผลิต"),
        ("กลุ่มเป้าหมาย", "โรงไฟฟ้าโซลาร์ขนาดใหญ่ รวมถึงโครงการในทะเลทรายและนอกชายฝั่ง TCL วางแผนกำลังผลิตเซลล์ BC 20 GW เริ่มผลิตเต็มกำลังในไตรมาสแรกปี 2027"),
        ("ทิศทางตลาด", "เซลล์ Back Contact ซึ่งเคยเป็นเทคโนโลยีพรีเมียมสำหรับหลังคา กำลังขยายเข้าสู่โรงไฟฟ้าขนาดใหญ่ ขณะที่ TOPCon ยังเป็นตัวเลือกหลักของตลาด"),
        ("ผลต่อประเทศไทย", "แผงกว้าง 1.3 เมตรนี้ออกแบบมาสำหรับโซลาร์ฟาร์ม ไม่ใช่หลังคาบ้าน สำหรับบ้านและธุรกิจ Solar ESS ยังเลือกแผง Tier-1 ที่พิสูจน์แล้ว ขนาดเหมาะกับหลังคา พร้อมการรับประกันที่ดีและบริการในประเทศ")],
   cta=("/th/#consult", "ปรึกษาว่าแผงแบบไหนเหมาะกับหลังคาของคุณ"), src="ที่มา:", tail="สรุปโดย โซลาร์ เอสส์")}),
]


def article(aid, topic, srcs, t, first):
    lis = "".join(f'<li style="margin-bottom:10px"><b>{a}:</b> {b}</li>' for a, b in t["pts"])
    sl = " · ".join(f'{n} <a href="{u}" rel="noopener">↗</a>' for n, u in srcs)
    style = 'style="max-width:760px"' if first else SEP
    return (f'<article id="{aid}" data-topics="{topic}" {style}>\n'
            f'<p class="eyebrow">{t["eyebrow"]}</p><h2 style="font-size:clamp(26px,3.6vw,40px)">{t["h2"]}</h2>\n'
            f'<p class="lede" style="margin-top:16px;opacity:1">{t["lede"]}</p>\n'
            f'<ul style="margin-top:22px;padding-left:20px">{lis}</ul>\n'
            f'<p style="margin-top:22px;display:flex;gap:10px;flex-wrap:wrap"><a class="btn" href="{t["cta"][0]}">{t["cta"][1]}</a></p>\n'
            f'<p style="margin-top:28px;font-size:14px;color:var(--mute)">{t["src"]} {sl}. {t["tail"]}</p>\n</article>\n')


for lang, path in (("en", "news.html"), ("th", "th/news.html")):
    p = ROOT / path
    s = p.read_text(encoding="utf-8")
    for aid, *_ in ARTS:
        s = re.sub(rf'<article id="{aid}".*?</article>\n?', "", s, flags=re.S)
    m = re.search(r'<article id="([^"]+)"( data-topics="[^"]*")? style="[^"]*">', s)
    first_old = re.sub(r'style="[^"]*"', SEP, m.group(0))
    # ARTS is listed oldest first; the last one goes on top
    block = ""
    order = list(reversed(ARTS))
    for i, (aid, tp, sr, T) in enumerate(order):
        block += article(aid, tp, sr, T[lang], i == 0)
    s = s[:m.start()] + block + first_old + s[m.end():]
    p.write_text(s, encoding="utf-8")
    print("articles on", path, "before", m.group(1))
