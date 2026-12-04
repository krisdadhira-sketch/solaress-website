# -*- coding: utf-8 -*-
"""News articles (4 Dec 2026), EN /news.html and TH /th/news.html, newest first:
  1. thailand-two-tier-tariff-jan-apr-2027 - ERC two-tier electricity tariff for Jan-Apr 2027 (homes 3.86, others 4.73).
  2. ja-solar-longi-patent-injunction-europe - JA Solar seeks a provisional injunction against LONGi at the UPC.
Kris: "go through all pdf and stories we have created today and publish on website" (nightly publish at 11 pm).
Idempotent. Run: python3 tools/news_dec04_tariff_patent.py, then tools/news_topics.py, tools/news_latest.py,
tools/build_share.py, tools/site_search.py, tools/news_menu.py, tools/analytics_tag.py"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SEP = 'style="max-width:760px;margin-top:64px;padding-top:48px;border-top:1.5px solid var(--navy)"'

ARTS = [
 ("ja-solar-longi-patent-injunction-europe", "innovation",
  [("PV Tech", "https://www.pv-tech.org/ja-solar-longi-patent-back-contact-injunction-united-patent-court/"),
   ("Mysteel", "https://www.mysteel.net/news/5149994-flash-ja-solar-seeks-eu-injunction-against-longi"),
   ("pv magazine", "https://www.pv-magazine.com/2026/12/04/jinkosolar-files-patent-suit-against-tongwei-ja-solar-takes-legal-action-against-longi-in-europe/")], {
  "en": dict(eyebrow="4 December 2026 · Innovation",
   h2="JA Solar asks a European court to stop LONGi over a solar cell patent",
   lede="JA Solar's Spanish subsidiary has asked Europe's Unified Patent Court for a provisional injunction against LONGi and its European subsidiaries. The patent concerned is European patent EP3185307.",
   pts=[("Where", "The Düsseldorf division of the Unified Patent Court, whose rulings can apply across the court's member states in Europe."),
        ("When", "Filed on 12 October 2026. LONGi had until 8 December to object, and a hearing may follow on 11 February 2027."),
        ("What is at stake", "The court has not published the claims. Back-contact (BC) cell technology is central to LONGi's panels, so the case is being watched closely."),
        ("Not unusual", "Patent fights between the big Chinese panel makers are common, and many end in settlement: LONGi and JinkoSolar, and JA Solar and Astronergy, ended their disputes in 2025 with cross-licensing deals."),
        ("What it means in Thailand", "The case is about sales in Europe. We expect no direct effect on installations, supply or warranties in Thailand, and Solar ESS will update customers if anything changes.")],
   cta=("/#consult", "Ask us about panel choice"), src="Sources:", tail="Summary by Solar ESS Working Group."),
  "th": dict(eyebrow="4 ธันวาคม 2569 · นวัตกรรม",
   h2="JA Solar ยื่นศาลยุโรปขอคำสั่งคุ้มครองชั่วคราวต่อ LONGi เรื่องสิทธิบัตรเซลล์แสงอาทิตย์",
   lede="บริษัทลูกในสเปนของ JA Solar ยื่นขอคำสั่งคุ้มครองชั่วคราวต่อศาลสิทธิบัตรยุโรป (Unified Patent Court) ต่อ LONGi และบริษัทลูกในยุโรป เกี่ยวกับสิทธิบัตรยุโรปเลขที่ EP3185307",
   pts=[("ที่ไหน", "ศาลสิทธิบัตรยุโรป แผนกดุสเซลดอร์ฟ ซึ่งคำตัดสินมีผลได้ในประเทศสมาชิกของศาลในยุโรป"),
        ("เมื่อไร", "ยื่นคำร้องเมื่อ 12 ตุลาคม 2569 LONGi มีเวลาคัดค้านถึง 8 ธันวาคม และอาจมีการไต่สวนในวันที่ 11 กุมภาพันธ์ 2570"),
        ("ประเด็นสำคัญ", "ศาลยังไม่เปิดเผยรายละเอียดของข้อกล่าวหา แต่เทคโนโลยีเซลล์แบบ Back Contact (BC) เป็นหัวใจของแผง LONGi คดีนี้จึงเป็นที่จับตามอง"),
        ("ไม่ใช่เรื่องแปลก", "ข้อพิพาทสิทธิบัตรระหว่างผู้ผลิตแผงรายใหญ่ของจีนเกิดขึ้นบ่อย และหลายคดีจบด้วยการตกลงกัน เช่น LONGi กับ JinkoSolar และ JA Solar กับ Astronergy ที่ยุติข้อพิพาทในปี 2568 ด้วยการแลกเปลี่ยนสิทธิ์ใช้สิทธิบัตร"),
        ("ผลต่อประเทศไทย", "คดีนี้เกี่ยวกับการขายในยุโรป เราคาดว่าไม่มีผลโดยตรงต่องานติดตั้ง การจัดหาสินค้า หรือการรับประกันในประเทศไทย และ Solar ESS จะแจ้งลูกค้าหากมีความเปลี่ยนแปลง")],
   cta=("/th/#consult", "ปรึกษาเรื่องการเลือกแผง"), src="ที่มา:", tail="สรุปโดย โซลาร์ เอสส์")}),
 ("thailand-two-tier-tariff-jan-apr-2027", "consumption",
  [("Pattaya Mail", "https://www.pattayamail.com/latestnews/news/thailand-keeps-household-electricity-tariff-at-3-86-baht-while-businesses-face-4-73-baht-573661"),
   ("The Nation", "https://www.nationthailand.com/business/economy/40074088"),
   ("Kaohoon International", "https://www.kaohooninternational.com/?p=595841")], {
  "en": dict(eyebrow="4 December 2026 · Energy consumption",
   h2="Power bills from January to April 2027: homes stay at 3.86 baht, businesses go up to 4.73 baht",
   lede="Thailand's Energy Regulatory Commission (ERC) approved a two-tier electricity tariff for January–April 2027 at its meeting on 27 November. Households keep today's rate; most businesses pay more.",
   pts=[("Group 1: 3.86 baht per unit", "Households, small businesses and agricultural water pumping. Ft 16.23 satang per unit, so the average rate stays unchanged."),
        ("Group 2: 4.73 baht per unit", "All other users, including medium and large businesses, hotels, resorts and factories. Ft 103.34 satang per unit."),
        ("Before VAT", "Both rates exclude VAT. With 7% VAT, Group 2 pays about 5.06 baht per unit."),
        ("Why", "LNG prices remain uncertain. Gas from the Gulf of Thailand is set aside for Group 1, and EGAT keeps carrying about 36.4 billion baht of past costs on behalf of electricity users."),
        ("What it means for businesses", "Every kWh a business makes from its own solar now saves more. A hotel or factory using most of its power in the daytime earns back a rooftop system faster at 4.73 baht than at 3.86 baht."),
        ("What it means for homes", "Rates are frozen for now, but the tariff is reset every four months. Solar with a battery protects a household from the next rise.")],
   cta=("/#consult", "Check what solar saves you at the new rate"), src="Sources:", tail="Summary by Solar ESS Working Group."),
  "th": dict(eyebrow="4 ธันวาคม 2569 · การใช้พลังงาน",
   h2="ค่าไฟงวด ม.ค.–เม.ย. 2570: บ้านอยู่อาศัยคงที่ 3.86 บาท ธุรกิจขึ้นเป็น 4.73 บาท",
   lede="คณะกรรมการกำกับกิจการพลังงาน (กกพ.) อนุมัติค่าไฟฟ้าแบบ 2 อัตราสำหรับงวดมกราคม–เมษายน 2570 ในการประชุมวันที่ 27 พฤศจิกายน บ้านอยู่อาศัยจ่ายเท่าเดิม ส่วนธุรกิจส่วนใหญ่จ่ายเพิ่มขึ้น",
   pts=[("กลุ่มที่ 1: 3.86 บาทต่อหน่วย", "บ้านอยู่อาศัย กิจการขนาดเล็ก และสูบน้ำเพื่อการเกษตร ค่า Ft 16.23 สตางค์ต่อหน่วย ค่าไฟเฉลี่ยจึงเท่าเดิม"),
        ("กลุ่มที่ 2: 4.73 บาทต่อหน่วย", "ผู้ใช้ไฟอื่นทั้งหมด รวมถึงธุรกิจขนาดกลางและใหญ่ โรงแรม รีสอร์ท และโรงงาน ค่า Ft 103.34 สตางค์ต่อหน่วย"),
        ("ยังไม่รวม VAT", "ทั้ง 2 อัตรายังไม่รวม VAT เมื่อรวม VAT 7% กลุ่มที่ 2 จ่ายประมาณ 5.06 บาทต่อหน่วย"),
        ("เหตุผล", "ราคา LNG ยังไม่แน่นอน ก๊าซจากอ่าวไทยถูกจัดให้กลุ่มที่ 1 ก่อน และ กฟผ. ยังแบกต้นทุนค้างจ่ายแทนผู้ใช้ไฟประมาณ 36,400 ล้านบาท"),
        ("ผลต่อธุรกิจ", "ไฟทุกหน่วยที่ธุรกิจผลิตเองจากโซลาร์ประหยัดได้มากขึ้น โรงแรมหรือโรงงานที่ใช้ไฟกลางวันเป็นหลักคืนทุนโซลาร์บนหลังคาได้เร็วขึ้นที่ 4.73 บาท เทียบกับ 3.86 บาท"),
        ("ผลต่อบ้าน", "ค่าไฟถูกตรึงไว้ก่อน แต่มีการปรับทุก 4 เดือน โซลาร์พร้อมแบตเตอรี่ช่วยป้องกันบ้านจากการขึ้นค่าไฟครั้งต่อไป")],
   cta=("/th/#consult", "เช็คว่าโซลาร์ช่วยประหยัดได้เท่าไรที่ค่าไฟใหม่"), src="ที่มา:", tail="สรุปโดย โซลาร์ เอสส์")}),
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
