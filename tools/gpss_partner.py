"""Add GPSS (Green Power Solar Cell System Co., Ltd.) to the affiliated network
on the team pages (#net-gpss) and the company profile pages (EN/TH/ZH).
Idempotent. Run from the repo root, then tools/build_share.py and tools/analytics_tag.py."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

LOGO = '<img class="nlogo wide" src="/images/logo-gpss.jpg" alt="GPSS Green Power Solar Cell System logo" loading="lazy">'
TEAM = {
 'team.html': ('Songkhla · Southern Thailand', 'GPSS',
   'Green Power Solar Cell System Co., Ltd. (GPSS), an affiliate of Songkla Solar Cell, is our partner in southern Thailand and an expert in large-scale solar roofs. GPSS works with premium-quality materials and detail-oriented installation.',
   '<div><b>Large-scale</b>Solar roofs</div><div><b>Southern</b>Thailand</div>',
   'See their projects:', [('/songkhla-farm.html', 'Sustainable Farm in Songkhla'), ('/hatyai-residential.html', 'Residential Solar Roof in Hadyai')]),
 'th/team.html': ('สงขลา · ภาคใต้', 'GPSS',
   'บริษัท กรีนเพาเวอร์ โซล่าเซลล์ ซิสเต็ม จำกัด (GPSS) บริษัทในเครือของ Songkla Solar Cell เป็นพันธมิตรของเราในภาคใต้ และเชี่ยวชาญงานหลังคาโซลาร์ขนาดใหญ่ ใช้วัสดุคุณภาพพรีเมียม และติดตั้งอย่างพิถีพิถันทุกรายละเอียด',
   '<div><b>ขนาดใหญ่</b>หลังคาโซลาร์</div><div><b>ภาคใต้</b>ประเทศไทย</div>',
   'ดูผลงาน:', [('/th/songkhla-farm.html', 'ฟาร์มยั่งยืน สงขลา'), ('/th/hatyai-residential.html', 'หลังคาโซลาร์บ้านพัก หาดใหญ่')]),
 'zh/team.html': ('宋卡 · 泰国南部', 'GPSS',
   'Green Power Solar Cell System Co., Ltd.（GPSS）是 Songkla Solar Cell 的关联公司，也是我们在泰国南部的合作伙伴，专长大型屋顶太阳能项目，选用优质材料，安装注重每一个细节。',
   '<div><b>大型</b>屋顶太阳能</div><div><b>南部</b>泰国</div>',
   '查看项目：', [('/songkhla-farm.html', 'Sustainable Farm in Songkhla'), ('/hatyai-residential.html', 'Residential Solar Roof in Hadyai')]),
}
PROFILE = {
 'profile.html': ('Songkhla', 'Partner in southern Thailand (affiliate of Songkla Solar Cell), expert in large-scale solar roofs with premium materials and detail-oriented installation.'),
 'th/profile.html': ('สงขลา', 'พันธมิตรในภาคใต้ (บริษัทในเครือ Songkla Solar Cell) เชี่ยวชาญงานหลังคาโซลาร์ขนาดใหญ่ ใช้วัสดุพรีเมียม ติดตั้งพิถีพิถัน'),
 'zh/profile.html': ('宋卡', '泰国南部合作伙伴（Songkla Solar Cell 关联公司），专长大型屋顶太阳能，选用优质材料，安装注重细节。'),
}

for f, (reg, name, body, st, see, links) in TEAM.items():
    s = open(f, encoding='utf-8').read()
    if 'id="net-gpss"' in s:
        continue
    a = s.index('id="net-krabi-solar-ess"')
    end = s.index('</article>', a) + len('</article>')
    lk = ' · '.join(f'<a href="{u}">{t}</a>' for u, t in links)
    card = (f'<article class="ncard" id="net-gpss"><div class="nwrap">{LOGO}<div class="reg">{reg}</div>'
            f'<h3>{name}</h3><p>{body}</p></div><div class="st">{st}</div>'
            f'<p style="margin-top:14px;font-size:14px">{see} {lk}</p></article>')
    s = s[:end] + card + s[end:]
    open(f, 'w', encoding='utf-8').write(s)
    print('team:', f)

for f, (reg, body) in PROFILE.items():
    s = open(f, encoding='utf-8').read()
    if '<h3>GPSS</h3>' in s:
        continue
    a = s.index('<h3>Krabi Solar ESS</h3>')
    end = s.index('</article>', a) + len('</article>')
    s = s[:end] + f'<article class=""><div class="reg">{reg}</div><h3>GPSS</h3><p>{body}</p></article>' + s[end:]
    open(f, 'w', encoding='utf-8').write(s)
    print('profile:', f)
