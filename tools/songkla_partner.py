"""Add Songkla Solar Cell as a TSIA partner in the affiliated network, on the team pages
(#net-songkla-solar-cell, after GPSS) and the company profile pages (EN/TH/ZH).
Also bumps the network footer count from eight to nine partners.
Photo: tools/partner_src/songkla-solar-cell.jpg -> images/partner-songkla-solar-cell_Rev01_20261205.jpg
(cropped to head and shoulders, small Solar ESS watermark in the corner).
Idempotent. Run from the repo root, then tools/build_share.py, tools/analytics_tag.py, tools/form_ink.py."""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

SRC = 'tools/partner_src/songkla-solar-cell.jpg'
IMG = 'images/partner-songkla-solar-cell_Rev01_20261205.jpg'
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'

if os.path.exists(SRC) and not os.path.exists(IMG):
    im = Image.open(SRC).convert('RGB')
    w, h = im.size
    # head-and-shoulders crop, 4:5
    top = int(h * 0.20); ch = int(h * 0.62); cw = int(ch * 0.8)
    left = max(0, (w - cw) // 2)
    im = im.crop((left, top, left + cw, top + ch)).resize((480, 600), Image.LANCZOS)
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    f = ImageFont.truetype(FONT, 18)
    t = 'SOLAR ESS · www.solaress.org'
    bb = d.textbbox((0, 0), t, font=f)
    d.text((im.width - (bb[2] - bb[0]) - 12, im.height - (bb[3] - bb[1]) - 14), t, font=f, fill=(255, 255, 255, 150))
    Image.alpha_composite(im.convert('RGBA'), lay).convert('RGB').save(IMG, 'JPEG', quality=86, optimize=True, progressive=True)
    print('photo:', IMG)

PHOTO = (f'<img class="nlogo nphoto" src="/{IMG}" alt="Songkla Solar Cell" loading="lazy" '
         'style="width:96px;max-width:96px;height:120px;object-fit:cover;border-radius:8px">')
TEAM = {
 'team.html': ('Songkhla · TSIA partner', 'Songkla Solar Cell',
   'Songkla Solar Cell is our TSIA partner in Songkhla and more than an installer: the team are experts in solar technicalities, fine-tuning each system to get the most out of residential-scale solar. Together with its affiliate GPSS, they installed our Sustainable Farm in Songkhla and Residential Solar Roof in Hadyai projects.',
   '<div><b>Residential</b>System optimisation</div><div><b>TSIA</b>Partner · Songkhla</div>',
   'See their projects:', [('/songkhla-farm.html', 'Sustainable Farm in Songkhla'), ('/hatyai-residential.html', 'Residential Solar Roof in Hadyai')]),
 'th/team.html': ('สงขลา · พันธมิตร TSIA', 'Songkla Solar Cell',
   'Songkla Solar Cell เป็นพันธมิตร TSIA ของเราในจังหวัดสงขลา ไม่ได้เป็นแค่ผู้ติดตั้ง แต่เป็นผู้เชี่ยวชาญด้านเทคนิคโซลาร์ ปรับแต่งระบบให้ได้ประสิทธิภาพสูงสุดสำหรับระบบขนาดบ้านพักอาศัย ร่วมกับบริษัทในเครือ GPSS ติดตั้งโครงการฟาร์มยั่งยืน สงขลา และหลังคาโซลาร์บ้านพัก หาดใหญ่',
   '<div><b>บ้านพักอาศัย</b>ปรับแต่งระบบให้คุ้มสุด</div><div><b>TSIA</b>พันธมิตร · สงขลา</div>',
   'ดูผลงาน:', [('/th/songkhla-farm.html', 'ฟาร์มยั่งยืน สงขลา'), ('/th/hatyai-residential.html', 'หลังคาโซลาร์บ้านพัก หาดใหญ่')]),
 'zh/team.html': ('宋卡 · TSIA 合作伙伴', 'Songkla Solar Cell',
   'Songkla Solar Cell 是我们在宋卡府的 TSIA 合作伙伴，不仅是安装商，更是太阳能技术专家，擅长优化住宅规模太阳能系统，使其发挥最佳性能。该团队与其关联公司 GPSS 共同安装了宋卡可持续农场和合艾住宅屋顶太阳能项目。',
   '<div><b>住宅</b>系统优化</div><div><b>TSIA</b>合作伙伴 · 宋卡</div>',
   '查看项目：', [('/songkhla-farm.html', 'Sustainable Farm in Songkhla'), ('/hatyai-residential.html', 'Residential Solar Roof in Hadyai')]),
}
COUNT = {'team.html': ('Eight partners, one shared mission', 'Nine partners, one shared mission'),
         'th/team.html': ('แปดพันธมิตร หนึ่งภารกิจ', 'เก้าพันธมิตร หนึ่งภารกิจ'),
         'zh/team.html': ('八家伙伴，一个使命', '九家伙伴，一个使命')}
PROFILE = {
 'profile.html': ('Songkhla', 'TSIA partner in Songkhla, southern Thailand; experts in solar technicalities who optimise residential-scale systems. With its affiliate GPSS, installer of our Songkhla farm and Hadyai residential projects.'),
 'th/profile.html': ('สงขลา', 'พันธมิตร TSIA ในจังหวัดสงขลา ภาคใต้ ผู้เชี่ยวชาญด้านเทคนิคโซลาร์ ปรับแต่งระบบขนาดบ้านพักอาศัยให้ได้ผลสูงสุด ร่วมกับบริษัทในเครือ GPSS ติดตั้งโครงการฟาร์มสงขลาและบ้านพักหาดใหญ่'),
 'zh/profile.html': ('宋卡', '宋卡府的 TSIA 合作伙伴；太阳能技术专家，擅长优化住宅规模系统；与关联公司 GPSS 共同安装了宋卡农场和合艾住宅项目。'),
}

for f, (reg, name, body, st, see, links) in TEAM.items():
    s = open(f, encoding='utf-8').read()
    if 'id="net-songkla-solar-cell"' not in s:
        a = s.index('id="net-gpss"')
        end = s.index('</article>', a) + len('</article>')
        lk = ' · '.join(f'<a href="{u}">{t}</a>' for u, t in links)
        card = (f'<article class="ncard" id="net-songkla-solar-cell"><div class="nwrap">{PHOTO}<div class="reg">{reg}</div>'
                f'<h3>{name}</h3><p>{body}</p></div><div class="st">{st}</div>'
                f'<p style="margin-top:14px;font-size:14px">{see} {lk}</p></article>')
        s = s[:end] + card + s[end:]
        print('team:', f)
    old, new = COUNT[f]
    s = s.replace(old, new)
    open(f, 'w', encoding='utf-8').write(s)

for f, (reg, body) in PROFILE.items():
    s = open(f, encoding='utf-8').read()
    if '<h3>Songkla Solar Cell</h3>' in s:
        continue
    a = s.index('<h3>GPSS</h3>')
    end = s.index('</article>', a) + len('</article>')
    s = s[:end] + f'<article class=""><div class="reg">{reg}</div><h3>Songkla Solar Cell</h3><p>{body}</p></article>' + s[end:]
    open(f, 'w', encoding='utf-8').write(s)
    print('profile:', f)

# --- GPSS: TSIA partner label + team photo (logo kept, moved under the stats) ---
GSRC = 'tools/partner_src/gpss.jpg'
GIMG = 'images/partner-gpss_Rev01_20261205.jpg'
if os.path.exists(GSRC) and not os.path.exists(GIMG):
    im = Image.open(GSRC).convert('RGB')
    w, h = im.size
    top = int(h * 0.12); ch = int(h * 0.70); cw = int(ch * 0.8)
    left = max(0, (w - cw) // 2)
    im = im.crop((left, top, left + cw, top + ch)).resize((480, 600), Image.LANCZOS)
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    f = ImageFont.truetype(FONT, 18)
    t = 'SOLAR ESS · www.solaress.org'
    bb = d.textbbox((0, 0), t, font=f)
    d.text((im.width - (bb[2] - bb[0]) - 12, im.height - (bb[3] - bb[1]) - 14), t, font=f, fill=(255, 255, 255, 160))
    Image.alpha_composite(im.convert('RGBA'), lay).convert('RGB').save(GIMG, 'JPEG', quality=86, optimize=True, progressive=True)
    print('photo:', GIMG)

GLOGO = '<img class="nlogo wide" src="/images/logo-gpss.jpg" alt="GPSS Green Power Solar Cell System logo" loading="lazy">'
GPHOTO = (f'<img class="nlogo nphoto" src="/{GIMG}" alt="GPSS Green Power Solar Cell System" loading="lazy" '
          'style="width:96px;max-width:96px;height:120px;object-fit:cover;border-radius:8px">')
GSMALL = '<img src="/images/logo-gpss.jpg" alt="GPSS logo" loading="lazy" style="display:block;width:120px;border-radius:6px;margin-top:12px">'
GREG = {'team.html': ('Songkhla · Southern Thailand', 'Songkhla · TSIA partner'),
        'th/team.html': ('สงขลา · ภาคใต้', 'สงขลา · พันธมิตร TSIA'),
        'zh/team.html': ('宋卡 · 泰国南部', '宋卡 · TSIA 合作伙伴')}
GBODY = {'team.html': ('is our partner in southern Thailand', 'is our TSIA partner in southern Thailand'),
         'th/team.html': ('เป็นพันธมิตรของเราในภาคใต้', 'เป็นพันธมิตร TSIA ของเราในภาคใต้'),
         'zh/team.html': ('也是我们在泰国南部的合作伙伴', '也是我们在泰国南部的 TSIA 合作伙伴')}
for f in GREG:
    s = open(f, encoding='utf-8').read()
    a = s.index('id="net-gpss"'); e = s.index('</article>', a)
    card = s[a:e]
    if GIMG not in card:
        card = card.replace(GLOGO, GPHOTO, 1)
        card = card.replace(f'<div class="reg">{GREG[f][0]}</div>', f'<div class="reg">{GREG[f][1]}</div>', 1)
        card = card.replace(GBODY[f][0], GBODY[f][1], 1)
        card = card + GSMALL
        s = s[:a] + card + s[e:]
        open(f, 'w', encoding='utf-8').write(s)
        print('gpss:', f)
