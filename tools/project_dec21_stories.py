# -*- coding: utf-8 -*-
"""20 Dec 2026 (Kris: "publish this story also tomorrow"): the build stories of two projects already on the site are
added as new photos to their existing galleries (EN + TH), not as new pages, so no project is published twice.
 - Akao 2nd Phase  -> /homestay-chiangrai.html (Homestay in Chiangrai): roof work by day and night, the finished roof,
   the valley and dam, inverter and switchboards.  Source: AKAO_SRC (Pictures\\Akao Cafe\\Akao_2nd Phase)
 - Dr Bow story    -> /hatyai-residential.html (Residential Solar Roof in Hadyai): three more aerial views and the
   equipment wall.  Source: DRBOW_SRC (Pictures\\Dr Bow\\Dr Bow Story)
Figures are inserted at the end of the existing .pdgal gallery between <!--story1221--> markers (idempotent); the rest
of each page is left as it is. Photos watermarked (tools/plant_design_page.watermark), suffix _Rev01_20261220.jpg.
Run: python3 tools/project_dec21_stories.py, then tools/site_search.py"""
import os, re, sys
from pathlib import Path
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from plant_design_page import watermark  # noqa: E402

SUF = "_Rev01_20261220.jpg"
AK = os.environ.get("AKAO_SRC", "/mnt/user-data/uploads/Akao_2nd Phase")
DB = os.environ.get("DRBOW_SRC", "/mnt/user-data/uploads/Dr Bow Story")

STORIES = [
 dict(slug="homestay-chiangrai", src=AK, items=[
  ("DJI_0401.JPG", "build-roof-rails",
   ("Day one on the roof", "The crew sets out the mounting rails along the long roof of the new guest-house row, with the rice fields of Mae Suai below."),
   ("วันแรกบนหลังคา", "ช่างวางแนวรางยึดแผงตามหลังคายาวของแถวบ้านพักใหม่ เบื้องล่างคือนาข้าวของแม่สรวย")),
  ("DJI_0405.JPG", "build-roof-team",
   ("Safety first", "Every installer on the roof works in a high-visibility vest, with ladders and scaffolding at the eaves."),
   ("ความปลอดภัยมาก่อน", "ช่างทุกคนบนหลังคาสวมเสื้อสะท้อนแสง มีบันไดและนั่งร้านที่ชายคา")),
  ("DJI_0408.JPG", "build-roof-layout",
   ("Measuring before fixing", "Rails are lined up and checked across the roof sheets before any panel goes up."),
   ("วัดก่อนยึด", "ตรวจแนวรางให้ตรงทั่วทั้งหลังคาก่อนยกแผงขึ้น")),
  ("DJI_0444.JPG", "build-night-1",
   ("Working into the night", "To hand the system over on time, the team kept fitting panels after dark under floodlights."),
   ("ทำงานถึงกลางคืน", "เพื่อส่งมอบงานตรงเวลา ทีมงานติดตั้งแผงต่อหลังพลบค่ำภายใต้ไฟส่องสว่าง")),
  ("DJI_0449.JPG", "build-night-2",
   ("Panel by panel", "Each panel is lifted, set on the rails and clamped, with the crew working from the roof and from the scaffold."),
   ("ทีละแผง", "ยกแผงขึ้นวางบนรางและยึดด้วยแคลมป์ทีละแผง ช่างทำงานทั้งบนหลังคาและบนนั่งร้าน")),
  ("DJI_0459.JPG", "build-night-3",
   ("Almost there", "The last rows go in on the battery-room roof late in the evening."),
   ("ใกล้เสร็จแล้ว", "แผงแถวสุดท้ายบนหลังคาห้องแบตเตอรี่ติดตั้งเสร็จในช่วงค่ำ")),
  ("DJI_0484.JPG", "done-roof-top",
   ("The finished roof", "Seen straight down: two even blocks of panels on the two slopes of the battery-room roof."),
   ("หลังคาที่เสร็จสมบูรณ์", "มองตรงลงมา: แผงสองชุดเรียงเป็นระเบียบบนหลังคาทั้งสองด้านของห้องแบตเตอรี่")),
  ("DJI_0492.JPG", "done-valley",
   ("In the valley below the dam", "The homestay sits among rice fields in the Mae Suai valley, with the reservoir in the hills behind."),
   ("ในหุบเขาใต้เขื่อน", "โฮมสเตย์ตั้งอยู่ท่ามกลางนาข้าวในหุบเขาแม่สรวย มีอ่างเก็บน้ำอยู่บนเขาด้านหลัง")),
  ("DJI_0496.JPG", "done-site",
   ("The whole site", "The main house, the new guest-house row and the solar battery room, each in its place."),
   ("ภาพรวมพื้นที่", "บ้านหลัก แถวบ้านพักใหม่ และห้องแบตเตอรี่หลังคาโซลาร์ อยู่ในตำแหน่งของตัวเอง")),
  ("12827_0.jpg", "inverter",
   ("The inverter", "The off-grid hybrid inverter on the equipment wall, with its cables entering from below."),
   ("อินเวอร์เตอร์", "อินเวอร์เตอร์ไฮบริดออฟกริดบนผนังอุปกรณ์ สายไฟเข้าจากด้านล่าง")),
  ("13002_0.jpg", "switchboard",
   ("Inside the switchboard", "Breakers, a changeover switch and the earth bar, wired neatly with every conductor labelled by colour."),
   ("ภายในตู้ไฟ", "เบรกเกอร์ สวิตช์สลับ และบาร์กราวด์ เดินสายเป็นระเบียบ แยกสีสายชัดเจน")),
  ("13004_0.jpg", "changeover-switch",
   ("A clearly labelled changeover switch", "Its two positions are marked on the switch, so anyone on site can see which way the supply is set."),
   ("สวิตช์สลับที่มีป้ายชัดเจน", "ตำแหน่งทั้งสองมีป้ายบนตัวสวิตช์ ทุกคนที่หน้างานจึงเห็นได้ว่าตั้งแหล่งจ่ายไว้ทางไหน")),
  ("13007_0.jpg", "breakers",
   ("Main breakers", "Moulded-case breakers protect each incoming line and can switch it off safely."),
   ("เบรกเกอร์หลัก", "เบรกเกอร์แบบ MCCB ป้องกันสายเข้าแต่ละเส้น และตัดไฟได้อย่างปลอดภัย")),
 ]),
 dict(slug="hatyai-residential", src=DB, items=[
  ("DJI_0533.JPG", "story-top-down",
   ("Both arrays from straight above", "The east and west arrays sit on their own roof faces, clear of the hips and valleys."),
   ("แผงทั้งสองชุดจากมุมตรงด้านบน", "แผงด้านตะวันออกและด้านตะวันตกอยู่บนหลังคาด้านของตัวเอง เว้นจากสันและรางน้ำหลังคา")),
  ("DJI_0537.JPG", "story-oblique",
   ("From the driveway side", "The two arrays and the home's busy hip roof, seen from above the driveway."),
   ("มองจากฝั่งทางเข้า", "แผงทั้งสองชุดบนหลังคาทรงปั้นหยาหลายสันของบ้าน มองจากด้านบนทางเข้าบ้าน")),
  ("DJI_0552.JPG", "story-array-close",
   ("One array up close", "Panels set in a stepped block that follows the roof face, with tiles left clear around them."),
   ("แผงหนึ่งชุดระยะใกล้", "แผงจัดเรียงเป็นขั้นตามรูปหลังคา เว้นกระเบื้องรอบแผงไว้")),
  ("LINE_ALBUM_งานบ้านคุณหมอโบ24-281169_261129_20.jpg", "story-equipment",
   ("The equipment under the eaves", "Inverter, battery, DC combiner box and the main board with ATS on one steel frame, sheltered from sun and rain."),
   ("อุปกรณ์ใต้ชายคา", "อินเวอร์เตอร์ แบตเตอรี่ ตู้รวมสาย DC และตู้เมนพร้อม ATS บนโครงเหล็กเดียวกัน กันแดดกันฝน")),
  ("LINE_ALBUM_งานบ้านคุณหมอโบ24-281169_261129_21.jpg", "story-equipment-side",
   ("Ready for service", "Everything at working height on one frame, so checks and maintenance are quick and safe."),
   ("พร้อมสำหรับการดูแลรักษา", "อุปกรณ์ทุกชิ้นอยู่ในระดับที่ทำงานสะดวกบนโครงเดียว ตรวจเช็กและบำรุงรักษาได้รวดเร็วและปลอดภัย")),
 ]),
]


def fig(slug, name, w, h, cap):
    src = f"/images/project-{slug}-{name}{SUF}"
    return (f'<figure id="{name}"><a href="{src}" target="_blank" rel="noopener"><img src="{src}" alt="{cap[0]}" '
            f'width="{w}" height="{h}" loading="lazy" decoding="async"></a><figcaption><b>{cap[0]}</b><span>{cap[1]}</span></figcaption></figure>')


if __name__ == "__main__":
    for st in STORIES:
        figs = {"en": [], "th": []}
        for fn, name, en, th in st["items"]:
            out = ROOT / "images" / f"project-{st['slug']}-{name}{SUF}"
            if not out.exists():
                tmp = Path("/tmp") / f"upright-{name}.jpg"
                ImageOps.exif_transpose(Image.open(Path(st["src"]) / fn)).convert("RGB").save(tmp, quality=95)
                watermark(tmp, out)
            w, h = Image.open(out).size
            figs["en"].append(fig(st["slug"], name, w, h, en)); figs["th"].append(fig(st["slug"], name, w, h, th))
        for lang, path in (("en", f"{st['slug']}.html"), ("th", f"th/{st['slug']}.html")):
            f = ROOT / path; s = f.read_text(encoding="utf-8")
            s = re.sub(r"<!--story1221-->.*?<!--/story1221-->", "", s, flags=re.S)
            i = s.index('<div class="pdgal hs">'); j = s.index("</div>", i)
            s = s[:j] + "<!--story1221-->" + "".join(figs[lang]) + "<!--/story1221-->" + s[j:]
            f.write_text(s, encoding="utf-8")
            print(path, "+", len(figs[lang]), "photos")
