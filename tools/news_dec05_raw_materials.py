# -*- coding: utf-8 -*-
"""News articles (5 Dec 2026) on solar raw materials, EN /news.html and TH /th/news.html, newest first:
  1. solar-raw-materials-prices-2026 - silver, polysilicon, module and lithium price moves in 2026 and what they mean.
  2. what-solar-panels-are-made-of - what a panel is made of by weight, and which materials drive its cost.
Kris: "research further and develop new articles on solar raw materials for Solar ESS" (nightly publish at 11 pm).
Idempotent. Run after tools/news_dec05_france_tcl.py, then tools/news_topics.py, tools/news_latest.py,
tools/build_share.py, tools/site_search.py, tools/news_menu.py"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SEP = 'style="max-width:760px;margin-top:64px;padding-top:48px;border-top:1.5px solid var(--navy)"'

ARTS = [
 ("what-solar-panels-are-made-of", "innovation",
  [("Union of Concerned Scientists", "https://blog.ucs.org/charlie-hoffs/how-are-solar-panels-made/"),
   ("pv magazine (silver share of module cost)", "https://www.pv-magazine.com/2026/01/26/silver-price-hits-all-time-high-of-108-17-an-ounce"),
   ("IEA, Solar PV Global Supply Chains", "https://www.iea.org/reports/solar-pv-global-supply-chains/executive-summary")], {
  "en": dict(eyebrow="5 December 2026 · Innovation",
   h2="What is a solar panel made of, and which materials set its price?",
   lede="A solar panel is mostly glass. The materials that cost the most are some of the smallest parts by weight. Knowing the difference helps explain why panel prices move.",
   pts=[("Glass, about 76% of the weight", "Tempered, low-iron glass protects the cells from rain, hail and dust for 25 years or more. It is cheap per kilogram but makes up most of the weight."),
        ("Polymers, about 10%", "The clear encapsulant (EVA or POE) that seals the cells, the backsheet or rear glass, and the junction box."),
        ("Aluminium frame, about 8%", "Gives the panel its strength and is where the mounting clamps grip. Some new large panels use steel frames instead."),
        ("Silicon, about 5%", "The thin wafers that turn sunlight into electricity. It starts as quartz sand, refined into ultra-pure polysilicon, then grown into ingots and sliced into wafers."),
        ("Copper, about 1%", "Ribbons and wires that join the cells and carry current to the junction box and cables."),
        ("Silver, less than 0.1%", "The fine printed lines on each cell that collect the current. Tiny by weight, but at about USD 70 per ounce silver was estimated at roughly 18–20% of a panel's total cost, which is why makers are switching part of it to copper."),
        ("Nearly all made in China", "Every main step, from polysilicon to finished panels, is over 80% made in China, which is why panel prices follow the Chinese market."),
        ("What it means for you", "The panel's price mostly follows polysilicon and silver, not glass or aluminium. Its quality depends on the cells, the encapsulant and the frame, so Solar ESS picks Tier-1 panels with full datasheets and long warranties.")],
   cta=("/#consult", "Ask us which panel fits your roof"), src="Sources:", tail="Summary by Solar ESS Working Group."),
  "th": dict(eyebrow="5 ธันวาคม 2569 · นวัตกรรม",
   h2="แผงโซลาร์ทำจากอะไร และวัสดุไหนกำหนดราคา?",
   lede="แผงโซลาร์ส่วนใหญ่คือกระจก ส่วนวัสดุที่แพงที่สุดกลับเป็นส่วนที่มีน้ำหนักน้อยที่สุด การรู้ความต่างนี้ช่วยอธิบายว่าทำไมราคาแผงจึงขึ้นลง",
   pts=[("กระจก ราว 76% ของน้ำหนัก", "กระจกนิรภัยชนิดเหล็กต่ำปกป้องเซลล์จากฝน ลูกเห็บ และฝุ่นได้ 25 ปีขึ้นไป ราคาต่อกิโลกรัมถูก แต่เป็นน้ำหนักส่วนใหญ่ของแผง"),
        ("พอลิเมอร์ ราว 10%", "แผ่นห่อหุ้มเซลล์แบบใส (EVA หรือ POE) แผ่นหลังหรือกระจกด้านหลัง และกล่องรวมสาย"),
        ("กรอบอะลูมิเนียม ราว 8%", "ให้ความแข็งแรงและเป็นจุดที่ตัวจับยึดแผง แผงขนาดใหญ่รุ่นใหม่บางรุ่นเปลี่ยนมาใช้กรอบเหล็ก"),
        ("ซิลิคอน ราว 5%", "เวเฟอร์บาง ๆ ที่เปลี่ยนแสงแดดเป็นไฟฟ้า เริ่มจากทรายควอตซ์ กลั่นเป็นโพลีซิลิคอนบริสุทธิ์สูง แล้วหลอมเป็นแท่งอินกอตและตัดเป็นเวเฟอร์"),
        ("ทองแดง ราว 1%", "ริบบอนและสายที่เชื่อมเซลล์ และนำกระแสไปยังกล่องรวมสายและสายไฟ"),
        ("เงิน น้อยกว่า 0.1%", "เส้นพิมพ์บาง ๆ บนเซลล์ที่เก็บกระแสไฟ น้ำหนักน้อยมาก แต่ที่ราคาเงินราว 70 ดอลลาร์ต่อออนซ์ มีการประเมินว่าเป็นต้นทุนราว 18–20% ของแผง ผู้ผลิตจึงเริ่มเปลี่ยนบางส่วนไปใช้ทองแดง"),
        ("เกือบทั้งหมดผลิตในจีน", "ทุกขั้นตอนหลัก ตั้งแต่โพลีซิลิคอนถึงแผงสำเร็จรูป ผลิตในจีนเกิน 80% ราคาแผงจึงขึ้นกับตลาดจีน"),
        ("ความหมายสำหรับคุณ", "ราคาแผงขึ้นกับโพลีซิลิคอนและเงินเป็นหลัก ไม่ใช่กระจกหรืออะลูมิเนียม ส่วนคุณภาพขึ้นกับเซลล์ แผ่นห่อหุ้ม และกรอบ Solar ESS จึงเลือกแผง Tier-1 ที่มีดาต้าชีตครบและรับประกันยาว")],
   cta=("/th/#consult", "ปรึกษาว่าแผงแบบไหนเหมาะกับหลังคาของคุณ"), src="ที่มา:", tail="สรุปโดย โซลาร์ เอสส์")}),
 ("solar-raw-materials-prices-2026", "adoption",
  [("pv magazine (silver)", "https://www.pv-magazine-india.com/2026/11/17/silver-prices-find-50-floor-as-solar-industry-seeks-to-accelerate-shift-toward-copper/"),
   ("FX Empire (silver in solar)", "https://www.fxempire.com/forecasts/article/silver-gets-a-little-breathing-room-in-solar-panels-1648975"),
   ("Mysteel (polysilicon)", "https://www.mysteel.net/news/5150622-polysilicon-prices-hold-despite-output-cuts"),
   ("pv magazine / OPIS (modules)", "https://now.solar/2026/11/21/chinas-topcon-solar-module-export-prices-slip-as-makers-clear-low-efficiency-stock-ahead-of-new-standard-pv-magazine-india/"),
   ("Benchmark Minerals (lithium)", "https://source.benchmarkminerals.com/article/lithium-price-reversal-gets-respite-then-deepens-q3-2026-lithium-price-review")], {
  "en": dict(eyebrow="5 December 2026 · Global Adoption of Solar Installation",
   h2="Solar raw materials in 2026: silver swings, polysilicon glut, lithium round trip",
   lede="Three raw materials moved solar and battery prices this year. Here is what happened to each, and what it means if you are planning a system for 2027.",
   pts=[("Silver: record, then retreat", "Silver hit an all-time high of about USD 121 per ounce in late January, then fell back. It ended November near USD 43, well below the peak but still far above 2024's average of about USD 28."),
        ("Less silver per panel", "High prices pushed makers to use less silver (about 5.5–5.9 mg per watt this year) and to switch part of it to copper paste. Solar's silver demand is forecast to fall from about 187 million ounces in 2025 to about 151 million in 2026."),
        ("Polysilicon: too much supply", "China's n-type dense polysilicon traded at CNY 37–42 per kg in late November. Inventories are high and producers are cutting output, but futures sit below spot, so traders expect prices to stay low."),
        ("Panels: cheap and stable", "China's export price for mainstream TOPCon panels was about USD 0.106 per watt in mid-November (OPIS). Cheaper silver and cells point to small further cuts rather than rises."),
        ("Lithium: up and down again", "Battery-grade lithium carbonate rose sharply in the first half of the year, then fell about 21% in Q3 to around CNY 128,000 per tonne. Energy-storage cell prices followed, with a delay."),
        ("What it means for you", "Panel and battery prices are low and steady going into 2027. Prices of raw materials can turn quickly, though, so a quote is best acted on within its validity. Solar ESS checks market prices every month before updating its price list.")],
   cta=("/#consult", "Get an up-to-date quotation"), src="Sources:", tail="Market figures as reported by the sources on the dates given. Summary by Solar ESS Working Group."),
  "th": dict(eyebrow="5 ธันวาคม 2569 · การติดตั้งโซลาร์ทั่วโลก",
   h2="วัตถุดิบโซลาร์ปี 2569: เงินผันผวน โพลีซิลิคอนล้นตลาด ลิเธียมขึ้นแล้วลง",
   lede="ปีนี้มีวัตถุดิบ 3 ตัวที่ขยับราคาแผงโซลาร์และแบตเตอรี่ สรุปว่าแต่ละตัวเกิดอะไรขึ้น และมีความหมายอย่างไรหากคุณวางแผนติดตั้งระบบในปี 2570",
   pts=[("เงิน: ทำสถิติแล้วถอย", "ราคาเงินขึ้นไปสูงสุดเป็นประวัติการณ์ราว 121 ดอลลาร์ต่อออนซ์ในปลายเดือนมกราคม แล้วปรับลง ปิดเดือนพฤศจิกายนที่ราว 43 ดอลลาร์ ต่ำกว่าจุดสูงสุดมาก แต่ยังสูงกว่าค่าเฉลี่ยปี 2567 ที่ราว 28 ดอลลาร์"),
        ("ใช้เงินน้อยลงต่อแผง", "ราคาที่สูงทำให้ผู้ผลิตใช้เงินน้อยลง (ราว 5.5–5.9 มิลลิกรัมต่อวัตต์ในปีนี้) และเปลี่ยนบางส่วนไปใช้เพสต์ทองแดง คาดว่าความต้องการเงินของอุตสาหกรรมโซลาร์จะลดจากราว 187 ล้านออนซ์ในปี 2568 เหลือราว 151 ล้านออนซ์ในปี 2569"),
        ("โพลีซิลิคอน: อุปทานล้น", "โพลีซิลิคอนชนิด n-type ในจีนซื้อขายที่ 37–42 หยวนต่อกิโลกรัมในปลายเดือนพฤศจิกายน สต็อกสูงและผู้ผลิตลดกำลังผลิต แต่ราคาฟิวเจอร์สต่ำกว่าราคาตลาดจริง ผู้ค้าจึงคาดว่าราคาจะยังต่ำ"),
        ("แผงโซลาร์: ถูกและนิ่ง", "ราคาส่งออกแผง TOPCon จากจีนอยู่ที่ราว 0.106 ดอลลาร์ต่อวัตต์ในกลางเดือนพฤศจิกายน (OPIS) ราคาเงินและเซลล์ที่ถูกลงบ่งชี้ว่าราคาแผงอาจลดลงอีกเล็กน้อย มากกว่าจะขึ้น"),
        ("ลิเธียม: ขึ้นแล้วลง", "ลิเธียมคาร์บอเนตเกรดแบตเตอรี่ขึ้นแรงในครึ่งปีแรก แล้วลดลงราว 21% ในไตรมาส 3 เหลือราว 128,000 หยวนต่อตัน ราคาเซลล์แบตเตอรี่สำหรับกักเก็บพลังงานปรับตามหลังมา"),
        ("ความหมายสำหรับคุณ", "ราคาแผงและแบตเตอรี่ต่ำและนิ่งเข้าสู่ปี 2570 แต่ราคาวัตถุดิบเปลี่ยนได้เร็ว ใบเสนอราคาจึงควรตัดสินใจภายในระยะเวลายืนราคา Solar ESS ตรวจราคาตลาดทุกเดือนก่อนปรับรายการราคา")],
   cta=("/th/#consult", "ขอใบเสนอราคาล่าสุด"), src="ที่มา:", tail="ตัวเลขตลาดตามที่แหล่งข่าวรายงาน ณ วันที่ระบุ สรุปโดย โซลาร์ เอสส์")}),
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
