# -*- coding: utf-8 -*-
"""Services > Products & Prices (/prices, /th/prices), 13 Dec 2026.
Customer price list "Solar ESS Products" (no product codes, no supplier column), locked with a password:
the PDF is served only by netlify/functions/pricelist after the password check (never as a static file).
Password = PRICELIST_PASSWORD in Netlify environment variables (the admin password MEMBERS_ADMIN_PASSWORD also opens it).
Page head, menu and footer are copied from care.html / th/care.html. Idempotent.
Run from the repo root:  python3 tools/prices_page.py [path/to/customer.pdf]
  (with a PDF path it also rewrites netlify/functions/pricelist/pricelist.json)"""
import base64, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REV = "Rev14 · 12 December 2026"
REV_TH = "Rev14 · 12 ธันวาคม 2569"
N_ITEMS = 476

if len(sys.argv) > 1:
    pdf = Path(sys.argv[1])
    out = ROOT / "netlify/functions/pricelist/pricelist.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps({"name": pdf.name, "rev": REV, "b64": base64.b64encode(pdf.read_bytes()).decode()}), encoding="utf-8")
    print("pricelist.json <-", pdf.name, pdf.stat().st_size, "bytes")

CSS = """<style>
.pr-grid{display:grid;gap:18px;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));margin-top:26px}
.pr-card{border:1px solid var(--line);background:var(--white);padding:22px}
.pr-card h3{margin:6px 0 8px;font-size:20px}.pr-card p{margin:0;font-size:15px}
.pr-num{font-family:var(--mono);font-size:12px;letter-spacing:.14em;color:var(--hot)}
.pr-badges{display:flex;flex-wrap:wrap;gap:10px;margin-top:24px}
.pr-badges span{font-family:var(--mono);font-size:12px;letter-spacing:.1em;text-transform:uppercase;border:1px solid rgba(255,255,255,.35);padding:8px 12px}
.pr-list{margin:14px 0 0;padding-left:20px}.pr-list li{margin:6px 0}
#plsave[hidden]{display:none!important}
</style>"""

T = {
 "en": dict(
  title="Products & Prices – Solar ESS price list",
  desc="Solar ESS price list: inverters, solar panels, batteries and installation materials from the brands we install. For registered customers, unlocked with a password.",
  url="https://solaress.org/prices", consult="/#consult", quote="/?free=quotation#consult", community="/community.html",
  eyebrow="Services · Products &amp; Prices", h1="Solar ESS Products price list",
  lede=f"Inverters, solar panels, batteries and installation materials from the brands we install: {N_ITEMS} items in one price list ({REV}).",
  badges=["Inverters", "Solar panels", "Batteries &amp; ESS", "Accessories", "Prices excl. VAT", "Updated monthly"],
  btn1="Open the price list", btn2="Ask for a quotation",
  in_eyebrow="What is inside", in_h2="Everything for a solar system, in one list.",
  cards=[("01–05", "Inverters", "On-grid, hybrid (48 V and high-voltage batteries), off-grid, micro and solar pump inverters from Deye, Solis, GoodWe and INVT, split by 1 or 3 phase and sorted by kW."),
         ("06", "Solar panels", "AIKO, JA Solar and Jinko modules from 540 W to 725 W, with the price per watt (฿/W) to compare value."),
         ("07–10", "Batteries &amp; ESS", "48 V and high-voltage batteries and complete storage systems, sorted by capacity with the price per kWh (฿/kWh)."),
         ("11–22", "Accessories", "Smart meters and CTs, monitoring, EV chargers, rapid shutdown, combiner boxes, mounting, cables, DC/AC protection, ATS and maintenance products.")],
  how_eyebrow="How to use it", how_h2="Built to find the right item fast.",
  how=["Page 1 is a clickable contents list; the PDF sidebar has a bookmark for every section.",
       "Page 2 compares inverter prices by brand at the same kW, for on-grid, hybrid 48 V and hybrid high-voltage models.",
       "Search the PDF (Ctrl+F) in Thai or English: model, brand or words such as “แบตเตอรี่ 16 kWh”.",
       "★ in front of a price marks the lowest price among items that can replace each other. Bulk prices are shown where they apply.",
       "Prices exclude VAT (add 7%), delivery and installation. Items are subject to stock; please confirm with Solar ESS before ordering."],
  lock_eyebrow="Registered customers", lock_h2="Open the price list",
  lock_p='The price list is for registered customers only. <a href="/community.html" style="color:#fff">Register with us</a> and we will send you the password. When you register as a business, please include your company profile and tax ID; buyers who are not a company are quoted retail prices.',
  pw="Password", open="Open price list", save="Save the PDF",
  m_enter="Enter the password.", m_check="Checking the password…", m_bad="That password is not right. Check it and try again, or contact us.",
  m_ok="Password accepted. Your download should start now; if it does not, use the button below.", m_err="The price list could not be loaded. Please try again in a moment.",
  end_h2="Not sure what you need?", end_p="Send us your electricity bill and a photo of your roof, and we will design the system and quote it for you, free.",
  end_btn="Get a free quotation"),
 "th": dict(
  title="สินค้าและราคา – รายการราคา Solar ESS",
  desc="รายการราคา Solar ESS: อินเวอร์เตอร์ แผงโซลาร์ แบตเตอรี่ และอุปกรณ์ติดตั้งจากแบรนด์ที่เราใช้ติดตั้ง สำหรับลูกค้าที่ลงทะเบียน เปิดด้วยรหัสผ่าน",
  url="https://solaress.org/th/prices", consult="/th/#consult", quote="/th/?free=quotation#consult", community="/th/community.html",
  eyebrow="บริการ · สินค้าและราคา", h1="รายการราคาสินค้า Solar ESS",
  lede=f"อินเวอร์เตอร์ แผงโซลาร์ แบตเตอรี่ และอุปกรณ์ติดตั้งจากแบรนด์ที่เราใช้ติดตั้ง รวม {N_ITEMS} รายการในเอกสารเดียว ({REV_TH})",
  badges=["อินเวอร์เตอร์", "แผงโซลาร์", "แบตเตอรี่และ ESS", "อุปกรณ์ประกอบ", "ราคาไม่รวม VAT", "อัปเดตทุกเดือน"],
  btn1="เปิดรายการราคา", btn2="ขอใบเสนอราคา",
  in_eyebrow="มีอะไรบ้าง", in_h2="ครบทุกอย่างสำหรับระบบโซลาร์ ในรายการเดียว",
  cards=[("01–05", "อินเวอร์เตอร์", "On-grid, Hybrid (แบตเตอรี่ 48 V และ High voltage), Off-grid, Micro และอินเวอร์เตอร์ปั๊มน้ำ จาก Deye, Solis, GoodWe และ INVT แยกตาม 1 เฟส / 3 เฟส เรียงตาม kW"),
         ("06", "แผงโซลาร์", "แผง AIKO, JA Solar และ Jinko ขนาด 540–725 W พร้อมราคาต่อวัตต์ (฿/W) ไว้เทียบความคุ้มค่า"),
         ("07–10", "แบตเตอรี่และ ESS", "แบตเตอรี่ 48 V, High voltage และระบบกักเก็บพลังงานแบบชุด เรียงตามความจุ พร้อมราคาต่อ kWh (฿/kWh)"),
         ("11–22", "อุปกรณ์ประกอบ", "Smart meter และ CT, ระบบมอนิเตอร์, ที่ชาร์จ EV, Rapid shutdown, ตู้ Combiner, ชุดยึดแผง, สายไฟ, อุปกรณ์ป้องกัน DC/AC, ATS และอุปกรณ์ดูแลรักษา")],
  how_eyebrow="วิธีใช้", how_h2="จัดไว้ให้หาสินค้าที่ต้องการได้เร็ว",
  how=["หน้า 1 เป็นสารบัญที่คลิกได้ และแถบด้านข้างของโปรแกรมอ่าน PDF มีบุ๊กมาร์กทุกหมวด",
       "หน้า 2 เทียบราคาอินเวอร์เตอร์แต่ละยี่ห้อในกำลัง (kW) เดียวกัน ทั้ง On-grid, Hybrid 48 V และ Hybrid High voltage",
       "ค้นหาใน PDF (Ctrl+F) ได้ทั้งภาษาไทยและอังกฤษ เช่น ชื่อรุ่น ยี่ห้อ หรือ “แบตเตอรี่ 16 kWh”",
       "★ หน้าราคา = ราคาต่ำสุดในกลุ่มสินค้าที่ใช้แทนกันได้ และมีราคาส่งสำหรับสินค้าที่ซื้อจำนวนมาก",
       "ราคาไม่รวม VAT (บวก 7%) ค่าขนส่ง และค่าติดตั้ง · สินค้าขึ้นอยู่กับสต็อก โปรดยืนยันกับ Solar ESS ก่อนสั่งซื้อ"],
  lock_eyebrow="ลูกค้าที่ลงทะเบียน", lock_h2="เปิดรายการราคา",
  lock_p='รายการราคานี้สำหรับลูกค้าที่ลงทะเบียนเท่านั้น <a href="/th/community.html" style="color:#fff">ลงทะเบียนกับเรา</a> แล้วเราจะส่งรหัสผ่านให้ หากลงทะเบียนในนามบริษัท กรุณาแนบหนังสือรับรอง/โปรไฟล์บริษัทและเลขประจำตัวผู้เสียภาษี ผู้ซื้อที่ไม่ใช่นิติบุคคลจะได้รับราคาขายปลีก',
  pw="รหัสผ่าน", open="เปิดรายการราคา", save="บันทึกไฟล์ PDF",
  m_enter="กรุณาใส่รหัสผ่าน", m_check="กำลังตรวจรหัสผ่าน…", m_bad="รหัสผ่านไม่ถูกต้อง กรุณาตรวจสอบแล้วลองใหม่ หรือติดต่อเรา",
  m_ok="รหัสผ่านถูกต้อง ไฟล์กำลังดาวน์โหลด หากไม่เริ่มดาวน์โหลด กดปุ่มด้านล่าง", m_err="โหลดรายการราคาไม่สำเร็จ กรุณาลองใหม่อีกครั้ง",
  end_h2="ยังไม่แน่ใจว่าต้องใช้อะไร?", end_p="ส่งบิลค่าไฟและรูปหลังคามาให้เรา เราออกแบบระบบและเสนอราคาให้ฟรี",
  end_btn="ขอใบเสนอราคาฟรี"),
}


def main_html(t):
    badges = "".join(f"<span>{b}</span>" for b in t["badges"])
    cards = "".join(f'<div class="pr-card"><span class="pr-num">{n}</span><h3>{h}</h3><p>{p}</p></div>' for n, h, p in t["cards"])
    how = "".join(f"<li>{x}</li>" for x in t["how"])
    js = json.dumps({k: t[k] for k in ("m_enter", "m_check", "m_bad", "m_ok", "m_err")}, ensure_ascii=False)
    return f'''<main id="main" tabindex="-1"><!--main--><section class="dark band" style="padding-block:72px"><div class="wrap"><p class="eyebrow">{t["eyebrow"]}</p><h1 style="font-size:clamp(36px,6vw,62px)">{t["h1"]}</h1><p class="lede" style="margin-top:18px">{t["lede"]}</p>
<div class="pr-badges">{badges}</div>
<p style="margin-top:28px"><a class="btn" href="#pricelist">{t["btn1"]}</a> <a class="btn" style="background:transparent;border:1px solid rgba(255,255,255,.5);margin-left:8px" href="{t["quote"]}">{t["btn2"]}</a></p></div></section>
<section class="band light"><div class="wrap"><p class="eyebrow">{t["in_eyebrow"]}</p><h2 style="font-size:clamp(28px,4vw,44px)">{t["in_h2"]}</h2><div class="pr-grid">{cards}</div></div></section>
<section class="band"><div class="wrap"><p class="eyebrow">{t["how_eyebrow"]}</p><h2 style="font-size:clamp(26px,3.6vw,40px)">{t["how_h2"]}</h2><ul class="pr-list">{how}</ul></div></section>
<section class="dark band" id="pricelist" style="padding-block:56px"><div class="wrap"><p class="eyebrow">{t["lock_eyebrow"]}</p><h2 style="font-size:clamp(24px,3.2vw,36px)">{t["lock_h2"]}</h2><p class="lede" style="margin-top:12px">{t["lock_p"]}</p>
<form id="plform" novalidate style="display:grid;gap:14px;max-width:420px;margin-top:22px"><label for="plpw" style="display:grid;gap:6px;font-size:12px;opacity:.85">{t["pw"]}<input id="plpw" type="password" autocomplete="off" required style="font:inherit;color:#fff;background:transparent;border:0;border-bottom:1.5px solid rgba(255,255,255,.4);padding:8px 0"></label>
<button class="btn" type="submit" id="plbtn">{t["open"]}</button><div id="plmsg" role="status" style="font-size:14px"></div><a id="plsave" class="btn ghost" hidden>{t["save"]}</a></form></div></section>
<script>(function(){{const M={js},f=document.getElementById('plform'),m=document.getElementById('plmsg'),b=document.getElementById('plbtn'),sv=document.getElementById('plsave');
f.addEventListener('submit',async e=>{{e.preventDefault();const pw=document.getElementById('plpw').value.trim();if(!pw){{m.textContent=M.m_enter;return}}
b.disabled=true;m.textContent=M.m_check;sv.hidden=true;
try{{const r=await fetch('/api/pricelist',{{headers:{{'x-pricelist-password':pw}},cache:'no-store'}});
if(r.status===401){{m.textContent=M.m_bad;b.disabled=false;return}}if(!r.ok)throw 0;
const cd=r.headers.get('content-disposition')||'',nm=(cd.match(/filename="([^"]+)"/)||[])[1]||'Solar-ESS-Products.pdf';
sv.href=URL.createObjectURL(await r.blob());sv.download=nm;sv.hidden=false;m.textContent=M.m_ok;sv.click();
if(window.gtag)gtag('event','price_list_download');}}catch(x){{m.textContent=M.m_err}}b.disabled=false;}});}})();</script>
<section class="band light"><div class="wrap"><h2 style="font-size:clamp(26px,3.6vw,40px)">{t["end_h2"]}</h2><p class="lede" style="margin-top:14px">{t["end_p"]}</p><p style="margin-top:14px">063 151 6694 · 089 632 5829 · LINE solaress1</p>
<p style="margin-top:24px"><a class="btn" href="{t["quote"]}">{t["end_btn"]}</a></p></div></section>
<!--/main--></main>'''


def build(lang, src, dst):
    t = T[lang]
    s = (ROOT / src).read_text(encoding="utf-8")
    i, j = s.index("<main"), s.index("</main>") + len("</main>")
    s = s[:i] + main_html(t) + s[j:]
    s = re.sub(r"<title>.*?</title>", f"<title>{t['title']}</title>", s, count=1, flags=re.S)
    s = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + t["title"], s, count=1)
    for pat in (r'(<meta property="og:description" content=")[^"]*', r'(<meta name="description" content=")[^"]*'):
        s = re.sub(pat, lambda m: m.group(1) + t["desc"], s, count=1)
    s = re.sub(r'(<meta property="og:url" content=")[^"]*', lambda m: m.group(1) + t["url"], s, count=1)
    s = re.sub(r'(<link rel="canonical" href=")[^"]*', lambda m: m.group(1) + t["url"], s, count=1)
    s = re.sub(r'(<meta property="og:image" content=")[^"]*', lambda m: m.group(1) + "https://solaress.org/images/care/breakers-stock.jpg", s, count=1)
    s = re.sub(r'<link rel="alternate" hreflang="zh-Hans"[^>]*>', '', s)
    s = re.sub(r'(<link rel="alternate" hreflang="(?:en|x-default)" href="https://solaress.org)/care"', r'\1/prices"', s)
    s = re.sub(r'(<link rel="alternate" hreflang="th" href="https://solaress.org)/th/care"', r'\1/th/prices"', s)
    s = re.sub(r'<span class="langsw">.*?</span>', ('<span class="langsw"><a href="/prices.html" lang="en"' + (' aria-current="true"' if lang == "en" else '') + '>EN</a>'
               '<a href="/th/prices.html" lang="th" style="font-family:var(--thai)"' + (' aria-current="true"' if lang == "th" else '') + '>ไทย</a>'
               '<a href="/zh/" lang="zh-Hans">中文</a></span>'), s, count=1, flags=re.S)
    if "pr-grid{" not in s:
        s = s.replace("</head>", CSS + "</head>", 1)
    (ROOT / dst).write_text(s, encoding="utf-8")
    print("wrote", dst)


build("en", "care.html", "prices.html")
build("th", "th/care.html", "th/prices.html")

# sitemap entry (EN + TH alternates)
sm = ROOT / "sitemap.xml"
x = sm.read_text(encoding="utf-8")
if "https://solaress.org/prices</loc>" not in x:
    entry = """  <url>
    <loc>https://solaress.org/prices</loc>
    <lastmod>2026-12-13</lastmod>
    <xhtml:link rel="alternate" hreflang="en" href="https://solaress.org/prices"/>
    <xhtml:link rel="alternate" hreflang="th" href="https://solaress.org/th/prices"/>
    <xhtml:link rel="alternate" hreflang="x-default" href="https://solaress.org/prices"/>
  </url>
"""
    x = x.replace("</urlset>", entry + "</urlset>")
    sm.write_text(x, encoding="utf-8")
    print("sitemap + /prices")
