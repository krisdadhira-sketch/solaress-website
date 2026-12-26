# -*- coding: utf-8 -*-
"""26 Dec 2026 (Kris: "publish this in the afternoon"): Technical page, EN + TH, case study 90110.
Idempotent. Then run tools/site_search.py."""
import re
from pathlib import Path
R=Path(__file__).resolve().parents[1]; M='<!--t1226-->'
I='case-90110-battery-alarm-near-full'; P='Solar-ESS-Case-Study-90110-Battery-Alarm-Near-Full'
T={
'en':('technical-notes.html','','Case study · 26 Dec 2026 · 4 pages · Rev01 · PDF · English','90110: 90% fewer units from PEA, and a battery alarm near full charge','A family home with 7.8 kWp of solar and a 16 kWh battery now buys about 90% less from PEA. The monitoring data also shows a battery alarm on 10 of the last 11 days. The cause still has to be confirmed on site.',['Six months of PEA units before solar, compared with December after solar','A picture of where the energy went: house, battery and PEA','Alarm times by day, and what they may mean','Three checks to do next, with references'],'Owner’s name and exact location withheld. December is an estimate, not a PEA bill. Solar ESS Working Group.','Open PDF','Download','First page of ','notes'),
'th':('th/technical-notes.html','-TH','กรณีศึกษา · 26 ธ.ค. 2569 · 4 หน้า · Rev01 · PDF · ภาษาไทย','90110: ซื้อไฟจาก PEA ลดลง 90% และการแจ้งเตือนเมื่อแบตเตอรี่ใกล้เต็ม','บ้านพักอาศัยที่มีแผงโซลาร์ 7.8 kWp และแบตเตอรี่ 16 kWh ซื้อไฟจาก PEA ลดลงประมาณ 90% ข้อมูลจากระบบติดตามยังแสดงการแจ้งเตือนแบตเตอรี่ 10 วันจาก 11 วันล่าสุด สาเหตุยังต้องยืนยันที่หน้างาน',['หน่วยไฟ PEA 6 เดือนก่อนติดตั้ง เทียบกับเดือนธันวาคมหลังติดตั้ง','ภาพแสดงว่าพลังงานไปที่ไหนบ้าง: บ้าน แบตเตอรี่ และ PEA','เวลาที่เกิดการแจ้งเตือนในแต่ละวัน และสาเหตุที่เป็นไปได้','สิ่งที่ต้องตรวจสอบต่อ 3 ข้อ พร้อมเอกสารอ้างอิง'],'ไม่เปิดเผยชื่อเจ้าของและที่ตั้ง เดือนธันวาคมเป็นค่าประมาณ ไม่ใช่บิลของ PEA · Solar ESS Working Group','เปิด PDF','ดาวน์โหลด','หน้าแรกของ ','เรื่อง')}
for f,sx,meta,h,b,li,by,op,dl,fp,nw in T.values():
    p=R/f; s=p.read_text(encoding='utf-8')
    if f'id="{I}"' in s: continue
    u=f'/downloads/{P}{sx}_Rev01_WM_20261226.pdf'; assert (R/u[1:]).exists()
    a=f'''{M}<article class="tnote" id="{I}"><a href="{u}"><img src="/images/note-{I}{sx.lower()}.jpg" alt="{fp}{h}" width="702" height="496" loading="lazy"></a>
<div><p class="meta">{meta}</p><h2>{h}</h2>
<p>{b}</p>
<ul>{''.join(f'<li>{x}</li>' for x in li)}</ul>
<p class="meta" style="margin-top:10px">{by}</p>
<div class="acts"><a class="btn" href="{u}">{op}</a><a class="btn ghost" href="{u}" download>{dl}</a></div></div></article>
'''
    j=s.index('id="topic-cases"'); m=re.compile(r'<small>(\d+) '+nw+r'</small></h2><div class="notes">\s*').search(s,j)
    s=s[:m.start()]+m.group(0).replace(m.group(1),str(int(m.group(1))+1),1)+a+s[m.end():]
    p.write_text(s,encoding='utf-8')
