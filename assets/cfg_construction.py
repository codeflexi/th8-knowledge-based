# Config for gen_capmap.py — Thai general contractor (building, infrastructure, design-build), our own draft
BASE = 'construction-capability-map-l1-l4'
TITLE = 'Construction Capability Map'
SURF = 'MSEOPA'
SYS = ['SAP', 'BIM', 'SCH', 'EST', 'FLD', 'EAM', 'FC']
COL = dict(A='#2b5fb4', B='#0e8a8a', C='#d2471f', D='#7a52c4', E='#b3261e', F='#1f7a3f', G='#8a5a1c', H='#5a6b2a', I='#4a5a73', J='#6b5a8a')
TAG = dict(M=('smartphone', 'Owner · buyer app', '#2b5fb4'), S=('engineering', 'Site app · foreman, QC, safety', '#d2471f'),
           E=('sensors', 'Equipment & IoT · telematics, sensors', '#5a6b2a'), O=('api', 'Partner API · subcontractor, supplier, government', '#1f7a3f'),
           P=('desktop_windows', 'Ops Portal', '#a86a00'), A=('smart_toy', 'AI Agent', '#7a52c4'))
SYSN = dict(SAP=('database', 'SAP S/4HANA', 'light-dark(#1d4e89,#7fb0e8)'), BIM=('view_in_ar', 'BIM / CDE', 'light-dark(#0b6e6e,#6fd0d0)'),
            SCH=('calendar_month', 'Scheduling (P6)', 'light-dark(#b23c12,#f08c66)'), EST=('calculate', 'Estimating & cost', 'light-dark(#1f6f3a,#7fd39a)'),
            FLD=('construction', 'Field & QHSE', 'light-dark(#a01e5a,#f08cbc)'), EAM=('local_shipping', 'Equipment / EAM', 'light-dark(#4d5e1a,#b5c97a)'),
            FC=('insights', 'Prediction', 'light-dark(#7a2a8c,#d08be0)'))
SYSDESC = dict(
    SAP='ERP และ system of record: โครงการและต้นทุน (PS) จัดซื้อ (MM) บัญชี (FI/CO) การรับรู้รายได้ตามความสำเร็จ ผู้ขาย สินทรัพย์',
    BIM='โมเดล BIM และ CDE (ที่เก็บข้อมูลกลาง): แบบ โมเดล การตรวจการชน เอกสาร RFI และข้อมูลส่งมอบ',
    SCH='แผนงานหลักและแผนล่วงหน้า (เช่น Primavera P6): WBS สายงานวิกฤต baseline และความล่าช้า',
    EST='ประมาณราคา ถอดปริมาณ และควบคุมต้นทุน: ราคาต่อหน่วย งานเพิ่มลด พยากรณ์ต้นทุนถึงจบ',
    FLD='app หน้างานและ QHSE: รายงานประจำวัน ITP NCR ความปลอดภัย ข้อบกพร่อง แรงงาน',
    EAM='เครื่องจักรและทรัพย์สิน: ทะเบียน telematics ซ่อมบำรุง และ CAFM หลังส่งมอบ',
    FC='พยากรณ์ความล่าช้า ต้นทุนถึงจบ ความต้องการวัสดุ เครื่องเสีย ผลทดสอบผิดปกติ และอุบัติเหตุ')
H1 = '<h1>Construction Capability Map L1–L4<small>แผนที่ความสามารถธุรกิจรับเหมาก่อสร้าง L1–L4 จากประมูลถึงส่งมอบและดูแลอาคาร <span class="tag">ตัวอย่าง · ร่างแรก</span></small></h1>'
LEAD = ('ร่างของเราเองสำหรับผู้รับเหมาหลักในไทยที่ทำงานอาคาร โครงสร้างพื้นฐาน และ design-build มีทั้งงานรัฐ (e-GP) และงานเอกชน ใช้ผู้รับเหมาช่วงและแรงงานจำนวนมาก ครอบคลุมงานขาย (A4) งานซื้อ (D1, D4) สต็อก (D2.3, D5) และการเงินบัญชี (J) บางรายมีโรงงานชิ้นส่วนสำเร็จรูป (ไม่ใช่ข้อมูลภายในของบริษัทใด) '
        'ทุก L3 มีป้ายว่าสร้างบนช่องทางไหน และทุก L2 มีป้ายระบบหลัก: <b>SAP S/4HANA</b>, <b>BIM / CDE</b>, <b>Scheduling</b>, <b>Estimating &amp; cost</b>, <b>Field &amp; QHSE</b>, <b>Equipment / EAM</b> และ <b>Prediction</b> · '
        'Our own draft for a Thai general contractor, tagged by build surface and core system.')
SEARCH = 'ค้นหา เช่น BIM, RFI, NCR, precast, ค่า K, crane, C3.2'
LANES = '''<div class="lane"><b>ประตูเข้า · Access</b><div class="its"><span class="it">API gateway</span><span class="it">Subcontractor &amp; supplier portal</span><span class="it">e-GP / government submissions</span><span class="it">Telematics &amp; sensor gateway</span><span class="it">Agent tools (MCP / API) + policy</span></div></div>
 <div class="arrow ms" aria-hidden="true">south</div>
 <div class="lane"><b>ออกแบบและวางแผน · Design &amp; plan</b><div class="its"><span class="it"><span class="sy yBIM">BIM / CDE</span> โมเดลและเอกสาร</span><span class="it"><span class="sy ySCH">Scheduling (P6)</span> แผนงาน</span><span class="it"><span class="sy yEST">Estimating &amp; cost</span> ราคาและต้นทุน</span><span class="it"><span class="sy yFC">Prediction</span> พยากรณ์และ AI</span></div></div>
 <div class="arrow ms" aria-hidden="true">south</div>
 <div class="lane"><b>หน้างาน · Site</b><div class="its"><span class="it"><span class="sy yFLD">Field &amp; QHSE</span> รายงาน คุณภาพ ความปลอดภัย</span><span class="it"><span class="sy yEAM">Equipment / EAM</span> เครื่องจักร</span><span class="it">โดรน · เลเซอร์สแกน · กล้อง</span><span class="it">sensor ฝุ่น เสียง แรงสั่น</span></div></div>
 <div class="arrow ms" aria-hidden="true">south</div>
 <div class="lane core-l"><b>Core · SAP S/4HANA</b><div class="its"><span class="it">PS: project &amp; WBS cost</span><span class="it">MM: purchasing &amp; stock</span><span class="it">FI/CO: POC revenue, retention</span><span class="it">PM: plant maintenance</span><span class="it">HCM / payroll</span></div></div>
 <p class="rule-box"><b>กติกาสำหรับ AI agent:</b> agent สรุปรายงานประจำวัน ถอดปริมาณ ตรวจเอกสาร ชี้ความเสี่ยงล่าช้า และร่างหนังสือหรือ claim แล้ว <b>เสนอ</b> ให้คนตรวจ การอนุมัติงวดเงิน การสั่งซื้อ การรับรองแบบโดยวิศวกรผู้มีใบอนุญาต การสั่งหยุดงานด้านความปลอดภัย และการส่งหนังสือตามสัญญา ต้องทำโดยคนที่มีสิทธิ์ · Agents draft and flag; licensed engineers and authorised staff sign, pay and stop work.</p>'''
PANELS = '''<section class="panel wide"><h2>ตัวอย่างงานพยากรณ์และ AI ที่ต่อกัน · How prediction flows</h2>
<table><thead><tr><th>พยากรณ์อะไร</th><th>ใช้ข้อมูลจาก</th><th>ผลไปที่</th><th>capability</th></tr></thead><tbody>
<tr><td>กิจกรรมที่จะล่าช้า</td><td>แผน P6 · รายงานประจำวัน · RFI ค้าง · สภาพอากาศ</td><td>แผนเร่งงานและการปลดข้อติดขัดในแผน 3 สัปดาห์</td><td>C1.3.2 → C1.2.2 → C1.3.3</td></tr>
<tr><td>ต้นทุนและกำไรเมื่อจบโครงการ</td><td>ต้นทุนผูกพันและจริงใน SAP · earned value · งานเพิ่มลด</td><td>รายงานต้นทุนรายเดือนและการตัดสินใจเรียกร้อง</td><td>C2.2 → C2.3.2 → C3.2.1</td></tr>
<tr><td>วัสดุที่ต้องสั่งและเวลาส่ง</td><td>แผนงาน · ปริมาณจากโมเดล · สต็อกหน้างาน</td><td>ใบขอวัสดุและคิวส่งของ</td><td>D2.1.1 → D1.3.1 → D2.2.1</td></tr>
<tr><td>เครื่องจักรที่จะเสีย</td><td>telematics · ชั่วโมงใช้งาน · ประวัติซ่อม</td><td>ใบงานซ่อมในช่วงที่ไม่กระทบงาน</td><td>G2.3.2 → G2.3.3 → G1.2.1</td></tr>
<tr><td>ผลทดสอบคอนกรีตที่ผิดแนวโน้ม</td><td>ผลลูกปูนจากแล็บ · ใบส่งคอนกรีต</td><td>เตือน QC และผู้ขายก่อนเทชั้นถัดไป</td><td>F1.2.3 → D2.2.3 → F1.3.1</td></tr>
<tr><td>จุดเสี่ยงอุบัติเหตุ</td><td>รายงานเหตุเกือบเกิด · กล้อง PPE · แผนงานเสี่ยง</td><td>เน้นตรวจและ toolbox talk ในโซนนั้น</td><td>F2.2.2 → F2.3.1 → F2.1.1</td></tr>
</tbody></table></section>

<section class="panel wide"><h2>กฎของไทยที่กระทบ capability · Thai rules to build in</h2>
<table><thead><tr><th>เรื่อง</th><th>ที่พบ</th><th>สถานะ</th><th>capability</th></tr></thead><tbody>
<tr><td>BIM ในงานรัฐ</td><td>มีงานวิจัยเรื่องข้อกำหนด BIM ใน TOR งานออกแบบอาคารรัฐ แต่ยังไม่พบประกาศที่บังคับใช้ BIM กับทุกโครงการรัฐ (<a href="https://so04.tci-thaijo.org/index.php/archkmitl/article/view/283010">ThaiJO</a>)</td><td class="part">ไม่พบข้อบังคับ ต้องดู TOR แต่ละงาน</td><td class="ids">B2.1 · B1.3.3 · H1.2.2</td></tr>
<tr><td>ควบคุมอาคารและใบอนุญาต</td><td>ใบอนุญาตก่อสร้าง ขุดดิน และใบรับรองการใช้อาคาร (กรมโยธาธิการและผังเมือง / ท้องถิ่น)</td><td class="todo">ยังไม่ได้ตรวจรายละเอียดกฎ</td><td class="ids">E1.1.1 · B1.2.2 · H1.2.3</td></tr>
<tr><td>จัดซื้อจัดจ้างภาครัฐ</td><td>ประกาศและยื่นซองผ่าน e-GP · การปรับราคาค่า K</td><td class="todo">ยังไม่ได้ตรวจรายละเอียดกฎ</td><td class="ids">A2.1.1 · A3.3 · D1.3.3 · I2.2.3</td></tr>
<tr><td>ความปลอดภัยในการทำงาน</td><td>งานที่สูง นั่งร้าน ปั้นจั่น ที่อับอากาศ และการรายงานอุบัติเหตุ (กรมสวัสดิการและคุ้มครองแรงงาน)</td><td class="todo">ยังไม่ได้ตรวจรายละเอียดกฎ</td><td class="ids">F2.1.2 · F2.1.3 · E2.2.2 · F2.3.3</td></tr>
<tr><td>แรงงานต่างด้าว</td><td>ใบอนุญาตทำงานและการตรวจเอกสารคนงานหน้างาน</td><td class="todo">ยังไม่ได้ตรวจรายละเอียดกฎ</td><td class="ids">E4.1.1 · I2.2.2</td></tr>
<tr><td>สิ่งแวดล้อม</td><td>มาตรการ EIA ฝุ่น PM2.5 เสียง และแรงสั่นสะเทือน</td><td class="todo">ยังไม่ได้ตรวจรายละเอียดกฎ</td><td class="ids">F3.1 · F3.3</td></tr>
</tbody></table>
<p class="note">ตารางนี้บอกว่ากฎไปลงที่ capability ไหน ไม่ใช่คำแนะนำทางกฎหมาย ต้องตรวจกับตัวกฎหมายและหน่วยงานก่อนออกแบบระบบ</p></section>'''
FOOT = 'ร่าง (ตัวอย่าง) เขียนเองจากความรู้ทั่วไปด้านงานก่อสร้าง ไม่ได้คัดลอกโมเดลแบบเสียเงินของผู้ใด และไม่ใช่ข้อมูลภายในของบริษัทใด · ชื่อระบบเป็นประเภท ต้องยืนยันกับทีมไอทีและทีมโครงการก่อนออกแบบ integration'

# Alternative core: Odoo Enterprise instead of SAP S/4HANA (checked 2026-12-06)
ALT = dict(name='Odoo Enterprise', short='Odoo', file='odoo_construction.txt',
    levels={'Y': ('ครบในตัว · native', '#1f7a3f', 'check_circle'),
            'P': ('เสริมโมดูลหรือตั้งค่า · add-on / config', '#a86a00', 'extension'),
            'N': ('ทำเองหรือระบบเฉพาะ · build / specialist', '#b3261e', 'build'),
            'X': ('นอกขอบเขต ERP · other system', '#6b7280', 'remove_circle')},
    title='ถ้าเปลี่ยน core จาก SAP เป็น Odoo · Odoo Enterprise coverage by L2',
    panel_note='<p class="note">ประเมินของเราเองระดับ L2 ไม่ใช่ fit-gap จริง · ภาษีไทย: Odoo l10n_th มี VAT, หัก ณ ที่จ่าย, ภ.พ.30 (Excel), ภ.ง.ด.3/53 (CSV) แต่ไม่ออก 50 ทวิ และแบบยื่นเอง (<a href="https://www.odoo.com/documentation/19.0/applications/finance/fiscal_localizations/thailand.html">Odoo docs</a>) · โมดูลชุมชน <a href="https://pypi.org/project/odoo-addon-l10n-th-account-tax/">OCA l10n_th_account_tax</a> (Beta) · เงินเดือนไทยเป็นโมดูล partner <a href="https://apps.odoo.com/apps/modules/19.0/th_payroll">th_payroll</a> · e-Tax invoice ไม่พบในเอกสารทางการ · โมดูล partner ทุกตัวต้องตรวจเวอร์ชันและผู้ดูแลก่อนใช้</p>')
