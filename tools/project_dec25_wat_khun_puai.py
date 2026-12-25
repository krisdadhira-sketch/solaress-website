# -*- coding: utf-8 -*-
"""25 Dec 2026 (Kris: publish with pictures as project for Wat Khun Puai): backup inverter + battery at the temple,
with Kris's poem. English only for now (Kris: "just english"), so no /th page and no hreflang to one.
 -> /wat-khun-puai.html and a card at the end of the home-page project grid (EN; no kWp, so listed last).
Facts shown are only what the photos prove: Deye single-phase hybrid inverter, Felicity FLA48100 51.2 V 5.12 kWh LFP.
No solar panels are claimed. Photos: small corner logo instead of the diagonal watermark (never across the Buddha image), GPS removed,
forest view on the home-page card, chosen/cropped so that no face is recognisable.
Photo source: WAT_SRC (default /home/claude/wat/src/1..6.jpg). Idempotent.
Run: python3 tools/project_dec25_wat_khun_puai.py, then tools/analytics_tag.py, tools/accessibility.py,
tools/site_search.py, tools/build_share.py"""
import os, re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from PIL import Image  # noqa: E402
import project_pages_dec02 as pp  # noqa: E402

POEM = [
 ["We travelled far, my team and I,", "to where Khun Puai's tall forests lie,", "to bring my Master, in one day,",
  "a light when power slips away.", "The inverter hums, the battery's strong;", "no blackout night need feel so long."],
 ["A year ago the word reached me:", "he sat in darkness, quietly.", "I thought of what my hands could do;",
  "the thought became a promise, too.", "But business is a restless sea.", "I drifted, and it followed me."],
 ["Then came the day, the plan, the crew,", "as busy as bees, with work to do.", "A promise late still asks its due;",
  "we paid the cost and saw it through.", "Now light of heart, I'm free to roam", "and find the next mission. That's life. Then home."],
 ["Yet I am not quite satisfied.", "It serves for now; I'll come back to guide", "it further, till the temple whole",
  "has power for every lamp and hall.", "Here at the line's far end, I know,", "the voltage sags, the lights burn low.",
  "But I will wait till they can see,", "and ask, themselves, for energy", "that is their own: independent, free."]]

WAT = dict(
 plant=dict(code="", postcode="", province="Chiang Mai", area="", platform=""),
 slug="wat-khun-puai", src=os.environ.get("WAT_SRC", "/home/claude/wat/src"), before=None, suf="_Rev01_20261225.jpg",
 names=["buddha-statue", "forest-aerial", "building", "team", "equipment", "terrace"],
 sizes={"buddha-statue": (1600, 1200), "forest-aerial": (1600, 1200), "building": (1477, 1108), "team": (1477, 1108),
        "equipment": (748, 1300), "terrace": (1600, 1200)},
 og="buddha-statue",
 en=dict(
  title="Wat Khun Puai: backup power for a forest temple | Solar ESS",
  desc="A promise kept: a backup inverter and battery installed in one day by the Solar ESS team at Wat Khun Puai, a forest temple in Chiang Mai.",
  eyebrow="Projects · Wat Khun Puai", h1="A promise kept<br>at Khun Puai.",
  lede="Wat Khun Puai is a temple in the forest, at the far end of the electricity line. "
       "The Solar ESS team installed a backup inverter and battery there in one day, so that a blackout no longer means a night in the dark.",
  call="Call us", go="See the photos ↓",
  facts=[("1 day", "From start to backup power"), ("Inverter", "Deye single-phase hybrid"),
         ("5.12 kWh", "Felicity 51.2 V LiFePO4 battery"), ("Backup", "Keeps the lights on when the line fails")],
  fh="The system", fsub="A first step that serves the need today, with room to grow for the whole temple.",
  gh="The temple and the work", gsub="Click a picture to open it full size.",
  caps=[("The Buddha and the Dharma wheel", "The statue at the heart of the temple grounds, among tall forest trees."),
        ("A temple in the forest", "Seen from the air: three red terraces and a wooden hall, with forest on every side."),
        ("The building", "The wooden building on the hillside where the backup system is installed."),
        ("At work", "The Solar ESS team wiring the boxes under the building."),
        ("Inverter and battery", "The hybrid inverter on its steel frame, with the battery below, during installation."),
        ("The upper terrace", "The statue and its garden, with prayer flags strung between the trees.")],
  hh="", steps=[],
  ch="Do you know a temple, school or home at the end of the line?",
  cp="Tell us what has to stay on when the power fails. We size the inverter and battery for it, and leave room to add solar later.",
  cbtn="Book a free consultation", cform="/#consult",
  card=("Backup power", "Wat Khun Puai", "Chiang Mai, Thailand")))

CSS = """<style id="poem-css">
.poem{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,400px),1fr));gap:34px 56px;margin-top:34px}
.poem p{font-size:clamp(17px,1.7vw,20px);line-height:1.7;margin:0}
#equipment img{object-fit:contain}
</style>
"""

def corner(src,dst,logo=ROOT / 'images/logo-solar-ess.jpg'):
    im=Image.open(src).convert('RGB'); w,h=im.size
    if w>1600: im=im.resize((1600,round(h*1600/w)),Image.LANCZOS); w,h=im.size
    L=Image.open(logo).convert('RGBA'); lw=round(w*.13) if w>h else round(w*.2); L=L.resize((lw,round(L.height*lw/L.width)),Image.LANCZOS)
    p=round(lw*.07); box=Image.new('RGBA',(L.width+2*p,L.height+2*p),(255,255,255,235)); box.alpha_composite(L,(p,p))
    m=round(w*.015); out=im.convert('RGBA'); out.alpha_composite(box,(w-box.width-m,h-box.height-m))
    out.convert('RGB').save(dst,'JPEG',quality=85,optimize=True,progressive=True)


if __name__ == "__main__":
    p = WAT
    src = Path(p["src"])
    if src.exists():
        for i, n in enumerate(p["names"]):
            f = src / f"{i + 1}.jpg"
            if f.exists():
                corner(f, ROOT / pp.img(p, n).lstrip("/"))
        shutil.copy(ROOT / pp.img(p, "forest-aerial").lstrip("/"), ROOT / "images" / f"project-{p['slug']}.jpg")
    pp.build(p, "en")
    f = ROOT / f"{p['slug']}.html"
    s = f.read_text(encoding="utf-8")
    # the poem takes the place of the "how it works" steps
    poem = ('<section class="dark band" id="poem"><div class="wrap"><p class="eyebrow">In the words of the founder\'s team</p>'
            '<h2 class="svh2">A Promise Kept at Khun Puai</h2><div class="poem">'
            + "".join("<p>" + "<br>".join(v) + "</p>" for v in POEM) + "</div></div></section>").replace(
            "In the words of the founder's team", "The story, as a poem")
    s, k = re.subn(r'<section class="band light"(?:(?!<section).)*?<ol class="svsteps"></ol>.*?</section>', "", s, flags=re.S)
    assert k == 1, k
    assert s.count('<section class="band" id="photos"') == 1
    s = s.replace('<section class="band" id="photos"', poem + '<section class="band" id="photos"', 1)
    s = s.replace("</head>", CSS + "</head>", 1)
    # English only: no Thai page exists, so the language links go to the Thai / Chinese home pages
    s = re.sub(r'<link rel="alternate" hreflang="th"[^>]*>\n?', "", s)
    s = re.sub(r'<span class="langsw">.*?</span></nav>', lambda m: m.group(0).replace(f"/th/{p['slug']}.html", "/th/")
               .replace(f'<a href="/{p["slug"]}.html" lang="zh-Hans"', '<a href="/zh/" lang="zh-Hans"'), s, flags=re.S)
    f.write_text(s, encoding="utf-8")
    pp.grid("index.html", p, p["en"]["card"], f"/{p['slug']}.html")
    sm = ROOT / "sitemap.xml"; x = sm.read_text(encoding="utf-8")
    if f"/{p['slug']}</loc>" not in x:
        x = x.replace("</urlset>", f"  <url>\n    <loc>https://solaress.org/{p['slug']}</loc>\n    <lastmod>2026-12-25</lastmod>\n  </url>\n</urlset>")
        sm.write_text(x, encoding="utf-8")
