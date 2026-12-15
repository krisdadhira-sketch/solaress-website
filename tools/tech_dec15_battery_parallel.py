# -*- coding: utf-8 -*-
"""Technical page, Batteries topic (15 Dec 2026): why aged and new lithium batteries should not be paralleled (Thai illustrated review, Rev02 WM).
Kris: "publish tonight". No prices, names of customers or locations. Idempotent (<!--t1215batt--> markers)."""
import re, subprocess
from pathlib import Path
import pymupdf as fitz

ROOT = Path(__file__).resolve().parents[1]
PDF = "downloads/Solar-ESS-Aged-vs-New-Battery-Parallel-TH_Rev02_WM_20261215.pdf"
NID = "aged-vs-new-battery-parallel"

T = {
 "en": ("Technical review", "Why aged and new lithium batteries should not be connected in parallel",
        "Adding a new battery alongside an old one is a common upgrade, but in a parallel bank every unit is held at the same voltage, so differences in capacity and internal resistance turn into uneven current and state of charge. Published studies show the weaker unit drags the whole bank down: a 20% internal resistance mismatch cut pack cycle life by about 40%. Illustrated review with 12 sources.",
        ["Why the shared voltage of a parallel bank causes current and SOC imbalance, worst near full and near empty",
         "Cycle life: matched cells vs a 20% resistance mismatch (≈40% shorter life)",
         "The self-reinforcing loop of resistance, uneven heating and faster ageing; the weakest-link effect",
         "What manufacturers and industry advise (UPS, off-grid and home storage), including warranty risk",
         "Recommendations: replace as a matched set, or keep old and new on separate BMS and inverter channels"]),
 "th": ("บทวิเคราะห์ทางเทคนิค", "ทำไมไม่ควรต่อแบตเตอรี่ลิเธียมเก่ากับแบตเตอรี่ใหม่แบบขนาน",
        "การเพิ่มแบตเตอรี่ก้อนใหม่ข้างก้อนเดิมเป็นวิธีขยายระบบที่พบบ่อย แต่แบตเตอรี่ที่ต่อขนานถูกบังคับให้มีแรงดันเท่ากัน ความจุและความต้านทานภายในที่ต่างกันจึงกลายเป็นกระแสและ SOC ที่ไม่สมดุล งานวิจัยพบว่าก้อนที่อ่อนกว่าฉุดทั้งชุด ความต้านทานภายในต่างกัน 20% ทำให้อายุรอบของชุดลดลงราว 40% บทวิเคราะห์พร้อมภาพประกอบ อ้างอิง 12 แหล่ง",
        ["ทำไมแรงดันร่วมของการต่อขนานทำให้กระแสและ SOC ไม่สมดุล รุนแรงที่สุดช่วงใกล้เต็มและใกล้หมด",
         "อายุรอบ: เซลล์ที่จับคู่กัน เทียบกับความต้านทานต่างกัน 20% (อายุสั้นลงราว 40%)",
         "วงจรเร่งการเสื่อมจากความต้านทาน ความร้อนไม่เท่ากัน และพฤติกรรมจุดอ่อนที่สุด",
         "คำแนะนำของผู้ผลิตและอุตสาหกรรม (UPS ออฟกริด และระบบกักเก็บพลังงานในบ้าน) รวมถึงความเสี่ยงต่อการรับประกัน",
         "คำแนะนำ: เปลี่ยนทั้งชุดเป็นชุดที่จับคู่กัน หรือแยกก้อนเก่าและใหม่ด้วย BMS และอินเวอร์เตอร์คนละช่อง"]),
}
UI = {"en": dict(open="Open PDF (Thai)", dl="Download", pg="pages", lang="Thai", note="By Krisda Dhiradityakul, Solar ESS.", alt="First page of", date="15 Dec 2026"),
      "th": dict(open="เปิด PDF", dl="ดาวน์โหลด", pg="หน้า", lang="ภาษาไทย", note="โดย กฤศดา ธีราทิตยกุล บริษัท โซลาร์ เอสส์ จำกัด", alt="หน้าแรกของ", date="15 ธ.ค. 2569")}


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
            f'<div><p class="meta">{kind} · {u["date"]} · 5 {u["pg"]} · Rev02 · PDF · {u["lang"]}</p><h2>{h2}</h2>\n<p>{p}</p>\n'
            f'<ul>{"".join(f"<li>{x}</li>" for x in lis)}</ul>\n'
            f'<p class="meta" style="margin-top:10px">{u["note"]}</p>\n'
            f'<div class="acts"><a class="btn" href="{pre}{PDF}">{u["open"]}</a><a class="btn ghost" href="{pre}{PDF}" download>{u["dl"]}</a></div></div></article>\n')


for lang, path in (("en", "technical-notes.html"), ("th", "th/technical-notes.html")):
    f = ROOT / path
    s = f.read_text(encoding="utf-8")
    s = re.sub(r"<!--t1215batt-->.*?<!--/t1215batt-->\n?", "", s, flags=re.S)
    m = re.search(r'(<section class="topicsec" id="topic-batteries"><h2 class="th">[^<]*<small>)(\d+)( [^<]*</small></h2><div class="notes">\n?)', s)
    body_end = s.index("</section>", m.end())
    count = s[m.end():body_end].count('class="tnote"') + 1
    s = s[:m.start()] + m.group(1) + str(count) + m.group(3) + "<!--t1215batt-->" + entry(lang) + "<!--/t1215batt-->\n" + s[m.end():]
    f.write_text(s, encoding="utf-8")
    print(path, "batteries now", count)
