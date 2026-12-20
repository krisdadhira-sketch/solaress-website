"""Featured package card: 3.9 kWp microinverter rooftop, 1 phase (21 Dec 2026 publish). Re-runnable (marker <!--pkg1221-->)."""
import re
EN=dict(f='package.html',pdf='/downloads/Solar-ESS-Package-3.9kWp-Microinverter-1P_Rev01_WM_20261220.pdf',
 eb='Featured package',h='3.9 kWp microinverter rooftop, 1 phase',
 sub='A ready-priced package for homes and small shops with a single-phase supply and a metal-sheet roof.',
 lv='New · Dec 2026',br='6 × LONGi 650 W panels with 3 ATMOCE MI-1250 microinverters and an MC100 combiner with gateway.',
 sz=['3.90 kWp','3.75 kW AC','1 phase'],
 li=['Each microinverter runs two panels on its own: no high-voltage DC string on the roof','Mounting, cables, protection and earthing','Installation, commissioning and phone monitoring','PEA grid-connection application','5 years of maintenance'],
 pr='99,147 THB excl. VAT',pr2='106,087 THB incl. 7% VAT',note='Price for a metal-sheet roof and up to 20 m of cable; confirmed in a written quotation after we see your bill and photos.',
 b1='Download the package (PDF)',b2='Ask for this package')
TH=dict(f='th/package.html',pdf='/downloads/Solar-ESS-Package-3.9kWp-Microinverter-1P-TH_Rev01_WM_20261220.pdf',
 eb='แพ็กเกจแนะนำ',h='ระบบรูฟท็อปไมโครอินเวอร์เตอร์ 3.9 kWp 1 เฟส',
 sub='แพ็กเกจพร้อมราคา สำหรับบ้านและร้านค้าขนาดเล็ก ไฟ 1 เฟส หลังคาเมทัลชีท',
 lv='ใหม่ · ธ.ค. 2569',br='แผง LONGi 650 W 6 แผง ไมโครอินเวอร์เตอร์ ATMOCE MI-1250 3 เครื่อง และตู้รวมไฟ MC100 พร้อม Gateway',
 sz=['3.90 kWp','AC 3.75 kW','1 เฟส'],
 li=['ไมโครอินเวอร์เตอร์ 1 เครื่องต่อ 2 แผง ไม่มีสาย DC แรงดันสูงบนหลังคา','ชุดยึดแผง สายไฟ อุปกรณ์ป้องกัน และระบบสายดิน','ติดตั้ง ทดสอบ และตั้งค่าแอปติดตามบนโทรศัพท์','ดำเนินการขออนุญาตเชื่อมต่อกับ กฟภ.','บำรุงรักษา 5 ปี'],
 pr='99,147 บาท ไม่รวม VAT',pr2='106,087 บาท รวม VAT 7%',note='ราคาสำหรับหลังคาเมทัลชีทและระยะสายไม่เกิน 20 ม. ยืนยันราคาในใบเสนอราคาหลังจากเราได้ดูบิลค่าไฟและรูปหน้างาน',
 b1='ดาวน์โหลดแพ็กเกจ (PDF)',b2='สอบถามแพ็กเกจนี้')
for d in (EN,TH):
    s=open(d['f']).read()
    s=re.sub(r'<!--pkg1221-->.*?<!--/pkg1221-->','',s,flags=re.S)
    li=''.join(f'<li>{x}</li>' for x in d['li']); sz=''.join(f'<span>{x}</span>' for x in d['sz'])
    sec=f'''<!--pkg1221--><section class="band" style="padding-block:56px"><div class="wrap"><p class="eyebrow">{d['eb']}</p><h2 class="svh2">{d['h']}</h2><p class="svsub">{d['sub']}</p><div class="svg" style="grid-template-columns:repeat(auto-fit,minmax(280px,1fr))"><div class="svc hl"><span class="lv">{d['lv']}</span><h3>{d['h']}</h3><p class="br">{d['br']}</p><div class="sz">{sz}</div><ul>{li}</ul></div><div class="svc"><h3 style="font-size:clamp(26px,3.4vw,38px);margin-top:8px">{d['pr']}</h3><p class="br" style="font-weight:600">{d['pr2']}</p><p class="br">{d['note']}</p><div class="go" style="display:flex;gap:10px;flex-wrap:wrap;margin-top:auto"><a class="btn" href="{d['pdf']}" target="_blank" rel="noopener">{d['b1']}</a><a class="btn ghost" href="/#consult">{d['b2']}</a></div></div></div></div></section><!--/pkg1221-->'''
    anchor='<section class="band" style="padding-block:64px;background:var(--paper)">'
    assert s.count(anchor)==1
    s=s.replace(anchor,sec+anchor)
    open(d['f'],'w').write(s); print(d['f'],'ok')
