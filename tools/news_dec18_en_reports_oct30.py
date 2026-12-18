# -*- coding: utf-8 -*-
"""18 Dec 2026: English version of the 30 Oct 2026 Thai-only news item #reports-zero-export-bc-panels
(Kris: always publish one article in English and one in Thai). Inserted in news.html at the same place as on
th/news.html (before #report-summary-50000). Idempotent. Then run tools/build_share.py, tools/site_search.py."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
SEP = 'style="max-width:760px;margin-top:64px;padding-top:48px;border-top:1.5px solid var(--navy)"'
Z = "/downloads/Solar-ESS-Zero-Export-Production-Phase-Balance-Review_Rev05_WM_20261113.pdf"
B = "/downloads/Solar-ESS-BC-Panel-Comparison-RAPD-670W-vs-AIKO-665W_Rev01_WM_20261111.pdf"
BOX = '<div class="rptdl" style="display:grid;grid-template-columns:150px minmax(0,1fr);gap:20px;align-items:center;margin-top:22px;padding:18px;border:1.5px solid var(--line);background:#fff">'
ART = f'''<article id="reports-zero-export-bc-panels" {SEP}>
<p class="eyebrow">30 October 2026 · Technical reports</p><h2 style="font-size:clamp(26px,3.6vw,40px)">Two new reports: zero export with unbalanced loads, and two back-contact panels</h2>
<p class="lede" style="margin-top:16px;opacity:1">We have published two illustrated reports. The first analyses four months of real data from a 20 kWp system that does not export to the grid. The second compares the RAPD 670W (BC) and AIKO 665W (ABC) panels for anyone choosing a panel.</p>
<p style="margin-top:22px"><b>1. Production report, July–October 2026: a 20 kWp factory in Chiang Rai</b></p>
<ul style="margin:8px 0 0;padding-left:22px"><li>The equipment works normally. On days when export was allowed, the system produced 3.5–4.3 kWh/kWp per day.</li><li>With zero export set, the inverter cuts its output to follow the building's load, so about 600–1,000 kWh a month is not produced.</li><li>The phases are about 80% unbalanced on normal days. Phase L1 hits the inverter's limit of 28.9 A per phase, while solar power on L2 and L3 cannot be used.</li><li>Recommendations: move machine work to the daytime, rebalance the single-phase loads, add a battery, or apply to sell surplus power to PEA.</li></ul>
{BOX}<a href="{Z}" target="_blank" rel="noopener"><img src="images/note-zero-export-production-review.jpg" alt="First page of the 20 kWp production report" loading="lazy" style="width:100%;height:auto;display:block;border:1px solid var(--line)"></a><div><b style="font-size:18px">Full illustrated report (PDF, 6 pages)</b><p style="margin:6px 0 12px;color:var(--mute)">Monthly and daily comparison, phase balance, inverter datasheet figures and recommendations.</p><a class="btn" href="{Z}" download>Download the report (PDF) ↓</a> <a class="pcode" href="/monthly-report.html#plant-SG-57100-20-01">Plant code SG-57100-20-01</a></div></div>
<p style="margin-top:28px"><b>2. RAPD 670W (BC) vs AIKO 665W (ABC): two back-contact panels</b></p>
<ul style="margin:8px 0 0;padding-left:22px"><li>Power and efficiency are almost the same (24.8% vs 24.6%). The real differences are electrical values, documents and warranty.</li><li>The RAPD's high current of 16.2 A is slightly above a 16 A MPPT input and about 15% above a 14 A input. The AIKO's 14.6 A sits comfortably within the limits.</li><li>The RAPD's lower voltage allows one more panel per string on a 600 V inverter.</li><li>We could not find a manufacturer's datasheet for the RAPD 670W back-contact panel, so ask for the datasheet and certificates before buying. AIKO gives a 15-year product warranty on its datasheet.</li></ul>
{BOX}<a href="{B}" target="_blank" rel="noopener"><img src="images/note-bc-panel-comparison.jpg" alt="First page of the RAPD 670W vs AIKO 665W comparison" loading="lazy" style="width:100%;height:auto;display:block;border:1px solid var(--line)"></a><div><b style="font-size:18px">Illustrated comparison (PDF, 5 pages)</b><p style="margin:6px 0 12px;color:var(--mute)">How back-contact cells work, spec table, inverter matching, heat, warranty and a checklist before you buy.</p><a class="btn" href="{B}" download>Download the report (PDF) ↓</a></div></div>
<p style="margin-top:18px;color:var(--mute)">See all reports on the <a href="/technical-notes.html">Technical</a> page.</p>
</article>
'''
p = ROOT / "news.html"; s = p.read_text(encoding="utf-8")
import re
s = re.sub(r'<article id="reports-zero-export-bc-panels".*?</article>\n?', "", s, flags=re.S)
i = s.index('<article id="report-summary-50000"')
s = s[:i] + ART + s[i:]
p.write_text(s, encoding="utf-8"); print("inserted before report-summary-50000")
