# -*- coding: utf-8 -*-
"""25 Dec 2026 (Kris: "publish all articles created today"): Technical page, EN + TH.
- Batteries: Solar backup without a battery. - Case studies: 58000 follow-up (breaker trips at full battery).
- Adds a visible correction to case-ct-ratio-58000. Idempotent. Then run tools/site_search.py."""
import re
from pathlib import Path
R=Path(__file__).resolve().parents[1]; M='<!--t1225-->'
A=[('topic-batteries','solar-backup-without-battery','Solar-ESS-Backup-Without-Battery',2,{
'en':('Technical note','Solar backup without a battery: what to expect','Some hybrid inverters can run a house from the panels alone, but only while the sun is strong enough for whatever is switched on. This note explains why the power cuts out, what manufacturers say, and how to use such a system.',['Limits and restart times published by Solis, SMA and Enphase','Why clouds matter: sunlight can change by more than 300 W/m² in one second','Which loads suit it and which to leave to a generator','Four questions to ask the manufacturer before buying, with 10 references'],'General guidance only; a qualified electrician must confirm the design. Solar ESS Working Group.'),
'th':('บันทึกทางเทคนิค','ไฟสำรองจากโซลาร์โดยไม่มีแบตเตอรี่: ใช้ได้แค่ไหน','อินเวอร์เตอร์ไฮบริดบางรุ่นจ่ายไฟให้บ้านจากแผงอย่างเดียวได้ แต่ไฟมีเฉพาะตอนที่แดดแรงพอสำหรับเครื่องใช้ที่เปิดอยู่ บันทึกนี้อธิบายว่าทำไมไฟจึงดับ ผู้ผลิตระบุไว้อย่างไร และควรใช้งานแบบใด',['ข้อจำกัดและเวลาเริ่มใหม่ที่ Solis, SMA และ Enphase ระบุไว้','ทำไมเมฆจึงมีผล: ความเข้มแสงเปลี่ยนได้เกิน 300 W/m² ใน 1 วินาที','เครื่องใช้ใดเหมาะ และเครื่องใช้ใดควรให้เครื่องปั่นไฟจ่าย','4 คำถามที่ต้องถามผู้ผลิตก่อนซื้อ พร้อมเอกสารอ้างอิง 10 รายการ'],'เป็นแนวทางทั่วไป ช่างไฟฟ้าที่มีคุณสมบัติต้องยืนยันแบบ โดย คณะทำงาน โซลาร์ เอสส์')}),
('topic-cases','case-58000-breaker-trips-battery-full','Solar-ESS-Case-Study-58000-Breaker-Trips-Battery-Full',3,{
'en':('Case study','58000 follow-up: the breaker trips when the battery is full and there is no load','A 15 kW three-phase hybrid lost its grid supply on two afternoons after the battery filled. The data points to false grid readings from 5 A CTs on milliamp inputs, not to the battery. It also corrects our note of 20 December. The finding still has to be confirmed on site.',['Per-phase data: readings stuck near 10 kW whatever the real current','Why the inverter goes to about 29 A once the battery is full','Seven-step repair and test list','The same symptom at other sites: what to look for, with references'],'Owner’s name and exact location withheld. Solar ESS Working Group.'),
'th':('กรณีศึกษา','58000 ภาคต่อ: เบรกเกอร์ตัดเมื่อแบตเตอรี่เต็มและไม่มีโหลด','ระบบไฮบริด 3 เฟส 15 kW ไฟกริดหายสองบ่ายหลังแบตเตอรี่เต็ม ข้อมูลชี้ว่าต้นเหตุน่าจะเป็นค่ากริดที่ไม่จริงจาก CT ชนิด 5 A ที่ต่อกับช่องรับระดับมิลลิแอมป์ ไม่ใช่แบตเตอรี่ และแก้ไขข้อสรุปในบันทึกวันที่ 20 ธันวาคม ข้อสรุปนี้ยังต้องยืนยันที่หน้างาน',['ข้อมูลรายเฟส: ค่าค้างใกล้ 10 kW ไม่ว่ากระแสจริงเป็นเท่าใด','ทำไมอินเวอร์เตอร์จ่ายประมาณ 29 A เมื่อแบตเตอรี่เต็ม','ขั้นตอนแก้ไขและทดสอบ 7 ข้อ','อาการเดียวกันที่หน้างานอื่นต้องตรวจอะไร พร้อมเอกสารอ้างอิง'],'สงวนชื่อเจ้าของและที่ตั้งที่แน่นอน โดย คณะทำงาน โซลาร์ เอสส์')})]
W={'en':('25 Dec 2026','pages','English','Open PDF','Download','First page of ','notes','technical-notes.html','','/technical-notes.html'),'th':('25 ธ.ค. 2569','หน้า','ภาษาไทย','เปิด PDF','ดาวน์โหลด','หน้าแรกของ ','เรื่อง','th/technical-notes.html','-TH','/th/technical-notes.html')}
C={'en':'<b>Correction, 25 Dec 2026:</b> later data shows the ratio change did not fix the readings. See the <a href="#case-58000-breaker-trips-battery-full">58000 follow-up</a>.','th':'<b>แก้ไข 25 ธ.ค. 2569:</b> ข้อมูลภายหลังแสดงว่าการเปลี่ยน ratio ยังไม่ได้ทำให้ค่าถูกต้อง ดู <a href="#case-58000-breaker-trips-battery-full">58000 ภาคต่อ</a>'}
for L,(d,pw,lg,op,dl,fp,nw,f,sx,_) in W.items():
    p=R/f; s=p.read_text(encoding='utf-8')
    for sec,i,pdf,n,t in A:
        if f'id="{i}"' in s: continue
        k,h,b,li,by=t[L]; u=f'/downloads/{pdf}{sx}_Rev01_WM_20261225.pdf'; assert (R/u[1:]).exists()
        a=f'''{M}<article class="tnote" id="{i}"><a href="{u}"><img src="/images/note-{i}{sx.lower()}.jpg" alt="{fp}{h}" width="414" height="585" loading="lazy"></a>
<div><p class="meta">{k} · {d} · {n} {pw} · Rev01 · PDF · {lg}</p><h2>{h}</h2>
<p>{b}</p>
<ul>{''.join(f'<li>{x}</li>' for x in li)}</ul>
<p class="meta" style="margin-top:10px">{by}</p>
<div class="acts"><a class="btn" href="{u}">{op}</a><a class="btn ghost" href="{u}" download>{dl}</a></div></div></article>
'''
        j=s.index(f'id="{sec}"'); m=re.compile(r'<small>(\d+) '+nw+r'</small></h2><div class="notes">\s*').search(s,j)
        s=s[:m.start()]+m.group(0).replace(m.group(1),str(int(m.group(1))+1),1)+a+s[m.end():]
    if '<!--corr58000-->' not in s:
        j=s.index('id="case-ct-ratio-58000"'); q=s.index('</h2>',j)+5
        s=s[:q]+'\n<!--corr58000--><p style="border-left:4px solid #6366f1;padding:6px 12px">'+C[L]+'</p>'+s[q:]
    p.write_text(s,encoding='utf-8')
