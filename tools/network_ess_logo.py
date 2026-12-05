"""Put the Solar ESS logo on the Solar ESS (Chiang Rai), Bangkok Solar ESS and Krabi Solar ESS
network cards on the team pages (EN/TH/ZH). Idempotent. Then run tools/build_share.py for the share pages."""
import os, shutil
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
LOGO_FILE = 'images/logo-solar-ess.jpg'
if not os.path.exists(LOGO_FILE):
    shutil.copy('tools/partner_src/logo-solar-ess.jpg', LOGO_FILE)
LOGO = f'<img class="nlogo wide" src="/{LOGO_FILE}" alt="Solar ESS logo" loading="lazy">'
IDS = ['net-solar-ess', 'net-bangkok-solar-ess', 'net-krabi-solar-ess']
for f in ['team.html', 'th/team.html', 'zh/team.html']:
    s = open(f, encoding='utf-8').read()
    for i in IDS:
        a = s.index(f'id="{i}"'); a = s.index('>', a) + 1
        e = s.index('</article>', a)
        card = s[a:e]
        if LOGO_FILE in card:
            continue
        # wrap region + title + first paragraph with the logo, like the other partner cards
        p_end = card.index('</p>') + 4
        card = f'<div class="nwrap">{LOGO}' + card[:p_end] + '</div>' + card[p_end:]
        s = s[:a] + card + s[e:]
        print(f, i)
    open(f, 'w', encoding='utf-8').write(s)
