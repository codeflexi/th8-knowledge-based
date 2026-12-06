# Config for gen_capmap.py — Thai private hospital group (OPD, IPD, surgery, check-up, international patients), our own draft
BASE = 'healthcare-capability-map-l1-l4'
TITLE = 'Healthcare Capability Map'
SURF = 'MCDOPA'
SYS = ['HIS', 'LIS', 'PACS', 'PHA', 'RCM', 'SAP', 'CRM', 'FC']
COL = dict(A='#2b5fb4', B='#0e8a8a', C='#b3261e', D='#7a52c4', E='#1f7a3f', F='#d2471f', G='#a86a00', H='#5a6b2a', I='#4a5a73', J='#6b5a8a')
TAG = dict(M=('smartphone', 'Patient app', '#2b5fb4'), C=('stethoscope', 'Clinician · bedside, EMR tablet', '#0e8a8a'),
           D=('monitor_heart', 'Medical device & IoT', '#5a6b2a'), O=('api', 'Partner API · payer, lab, referral, MOPH', '#1f7a3f'),
           P=('desktop_windows', 'Ops Portal', '#a86a00'), A=('smart_toy', 'AI Agent', '#7a52c4'))
SYSN = dict(HIS=('local_hospital', 'HIS / EMR', 'light-dark(#b3261e,#f08c80)'), LIS=('science', 'LIS', 'light-dark(#1f6f3a,#7fd39a)'),
            PACS=('radiology', 'RIS / PACS', 'light-dark(#3d4b61,#a9b6cc)'), PHA=('medication', 'Pharmacy', 'light-dark(#0b6e6e,#6fd0d0)'),
            RCM=('receipt_long', 'Billing & claims', 'light-dark(#a86a00,#f0c060)'), SAP=('database', 'SAP S/4HANA', 'light-dark(#1d4e89,#7fb0e8)'),
            CRM=('groups', 'CRM', 'light-dark(#a01e5a,#f08cbc)'), FC=('insights', 'Prediction', 'light-dark(#7a2a8c,#d08be0)'))
SYSDESC = dict(
    HIS='ระบบโรงพยาบาลและเวชระเบียนอิเล็กทรอนิกส์: ทะเบียนผู้ป่วย (HN) นัด การตรวจ คำสั่งรักษา บันทึกพยาบาล ห้องผ่าตัด',
    LIS='ระบบห้องปฏิบัติการ: สิ่งส่งตรวจ เครื่องวิเคราะห์ ยืนยันผล ค่าวิกฤต คุณภาพแล็บ',
    PACS='ระบบรังสี (RIS) และคลังภาพ (PACS): นัดตรวจ รายการงานเครื่อง ภาพ DICOM รายงานรังสีแพทย์',
    PHA='ระบบเภสัชกรรม: ตรวจคำสั่งยา จ่ายยา ตู้ยา ยาควบคุม บัญชียา',
    RCM='วงจรรายได้: สิทธิ์ ขออนุมัติ ค่าบริการ รหัส ICD/DRG วางบิล ส่งเบิก ติดตามการปฏิเสธจ่าย',
    SAP='ERP และ system of record ด้านการเงิน พัสดุ สินทรัพย์ บุคคล: FI/CO, MM, PM, HCM',
    CRM='ความสัมพันธ์ผู้ป่วยและลูกค้าองค์กร: ผู้สนใจ แคมเปญ ความยินยอม ผู้ป่วยต่างชาติ สมาชิก',
    FC='พยากรณ์ผู้ป่วยไม่มาตามนัด ความหนาแน่น วันกลับบ้าน อาการทรุด ความต้องการยาและพัสดุ เครื่องมือเสีย ค่าบริการตกหล่น')
H1 = '<h1>Healthcare Capability Map L1–L4<small>แผนที่ความสามารถธุรกิจโรงพยาบาลเอกชน L1–L4 จากการเข้าถึงบริการถึงวงจรรายได้ <span class="tag">ตัวอย่าง · ร่างแรก</span></small></h1>'
LEAD = ('ร่างของเราเองสำหรับกลุ่มโรงพยาบาลเอกชนในไทยที่มีผู้ป่วยนอก ผู้ป่วยใน ห้องฉุกเฉิน ผ่าตัด ตรวจสุขภาพ ผู้ป่วยต่างชาติ และรับสิทธิ์ประกันเอกชนกับสิทธิ์รัฐบางส่วน (ไม่ใช่ข้อมูลภายในของโรงพยาบาลใด) '
        'ครอบคลุมงานขาย (B5, G) งานซื้อ (H1, H4) สต็อก (D3.3, H5) และการเงินบัญชี (J) · ทุก L3 มีป้ายว่าสร้างบนช่องทางไหน และทุก L2 มีป้ายระบบหลัก: <b>HIS / EMR</b>, <b>LIS</b>, <b>RIS / PACS</b>, <b>Pharmacy</b>, <b>Billing &amp; claims</b>, <b>SAP S/4HANA</b>, <b>CRM</b> และ <b>Prediction</b> · '
        'Our own draft for a Thai private hospital group, tagged by build surface and core system.')
SEARCH = 'ค้นหา เช่น EMR, LIS, DRG, telemedicine, sepsis, JCI, G3.2'
LANES = '''<div class="lane"><b>ประตูเข้า · Access</b><div class="its"><span class="it">API gateway</span><span class="it">HL7 v2 / FHIR interface engine</span><span class="it">Payer &amp; insurer e-claim links</span><span class="it">Device integration (monitors, analysers)</span><span class="it">Agent tools (MCP / API) + policy</span></div></div>
 <div class="arrow ms" aria-hidden="true">south</div>
 <div class="lane"><b>คลินิก · Clinical</b><div class="its"><span class="it"><span class="sy yHIS">HIS / EMR</span> เวชระเบียนและคำสั่ง</span><span class="it"><span class="sy yLIS">LIS</span> แล็บ</span><span class="it"><span class="sy yPACS">RIS / PACS</span> ภาพ</span><span class="it"><span class="sy yPHA">Pharmacy</span> ยา</span></div></div>
 <div class="arrow ms" aria-hidden="true">south</div>
 <div class="lane"><b>รายได้และลูกค้า · Revenue &amp; engagement</b><div class="its"><span class="it"><span class="sy yRCM">Billing &amp; claims</span> วงจรรายได้</span><span class="it"><span class="sy yCRM">CRM</span> ผู้ป่วยและองค์กร</span><span class="it"><span class="sy yFC">Prediction</span> พยากรณ์และ AI</span><span class="it">Clinical data warehouse</span></div></div>
 <div class="arrow ms" aria-hidden="true">south</div>
 <div class="lane core-l"><b>Core · SAP S/4HANA</b><div class="its"><span class="it">FI/CO: ledger, doctor fee, case cost</span><span class="it">MM: medical supplies &amp; drugs stock</span><span class="it">PM / EAM: biomedical equipment</span><span class="it">HCM: staff &amp; licences</span></div></div>
 <p class="rule-box"><b>กติกาสำหรับ AI agent:</b> agent ร่างบันทึกการตรวจ สรุปเวชระเบียน ช่วยให้รหัส ชี้ผู้ป่วยเสี่ยงอาการทรุด และตอบคำถามทั่วไปของผู้ป่วยแล้ว <b>เสนอ</b> ให้คนตรวจ การวินิจฉัย การสั่งยา การยืนยันผลแล็บและภาพ การอนุมัติค่ารักษา และการเปิดข้อมูลผู้ป่วย ต้องทำโดยแพทย์ พยาบาล เภสัชกร หรือเจ้าหน้าที่ที่มีสิทธิ์ ข้อมูลสุขภาพเป็นข้อมูลอ่อนไหว agent เห็นได้เฉพาะที่จำเป็นต่องาน · Agents draft and flag; licensed clinicians diagnose, prescribe and sign.</p>'''
PANELS = '''<section class="panel wide"><h2>ตัวอย่างงานพยากรณ์และ AI ที่ต่อกัน · How prediction flows</h2>
<table><thead><tr><th>พยากรณ์อะไร</th><th>ใช้ข้อมูลจาก</th><th>ผลไปที่</th><th>capability</th></tr></thead><tbody>
<tr><td>ผู้ป่วยที่จะไม่มาตามนัด</td><td>ประวัตินัดใน HIS · ช่องทางติดต่อใน CRM</td><td>เตือนซ้ำ หรือเปิดช่องให้คนอื่น</td><td>B2.1.3 → B3.2.1 → B2.1.1</td></tr>
<tr><td>ความหนาแน่นห้องฉุกเฉินและ OPD</td><td>คิว · เวลารอ · ฤดูกาล</td><td>จัดคนและห้องตรวจเพิ่มก่อนแออัด</td><td>B2.3.3 → C2.1.3 → I1.1.2</td></tr>
<tr><td>ผู้ป่วยที่อาการจะทรุด</td><td>สัญญาณชีพจากเครื่อง · ผลแล็บ · บันทึกพยาบาล</td><td>เตือนทีมดูแลและทีมตอบสนองเร็ว</td><td>C2.3.1 → C2.3.2 → C2.3.3</td></tr>
<tr><td>วันกลับบ้านและเตียงว่าง</td><td>แผนการรักษา · ผลตรวจ · ประวัตินอนโรงพยาบาล</td><td>กระดานเตียงและแผนจำหน่าย</td><td>C3.1.3 → C3.1.2 → C3.3</td></tr>
<tr><td>ค่าบริการตกหล่นและการปฏิเสธจ่าย</td><td>คำสั่งรักษา · รหัส · ผลเบิกเดิม</td><td>ตรวจก่อนส่งเบิกและเติมเอกสาร</td><td>G2.1.3 → G3.2.3 → G3.3.1</td></tr>
<tr><td>ยาและพัสดุที่ต้องเติม</td><td>การใช้จริงต่อหอผู้ป่วย · ตารางผ่าตัด</td><td>ใบสั่งเติมและสต็อกตู้ยา</td><td>D3.3.3 → H1.2.3 → C4.1.1</td></tr>
</tbody></table></section>

<section class="panel wide"><h2>กฎและมาตรฐานของไทยที่กระทบ capability · Thai rules to build in</h2>
<table><thead><tr><th>เรื่อง</th><th>ที่พบ</th><th>สถานะ</th><th>capability</th></tr></thead><tbody>
<tr><td>มาตรฐาน HA</td><td>สถาบันรับรองคุณภาพสถานพยาบาล (สรพ.) ประกาศมาตรฐาน HA ฉบับที่ 6 เมื่อ 27 ม.ค. 2026 (<a href="https://www.ha.or.th/en/Posts/Post%20News/Details/1428">HA</a>)</td><td class="part">ข่าวจาก สรพ. ยังไม่ได้อ่านตัวมาตรฐาน</td><td class="ids">F1.1 · F1.2 · F2</td></tr>
<tr><td>JCI</td><td>โรงพยาบาลเอกชนหลายแห่งได้ JCI เช่น MedPark (ก.พ. 2026–ก.พ. 2029) และ Bangkok Hospital สำนักงานใหญ่ (ครั้งที่ 6, ก.พ. 2026) จากหน้าเว็บของโรงพยาบาลเอง (<a href="https://www.medparkhospital.com/ja-JP/news/jci-accreditation-certificate-2026">MedPark</a> · <a href="https://www.bangkokhospital.com/en/bangkok-heart/about-us/awards-accreditations/joint-commission-international-gold-seal-of-approval">Bangkok Hospital</a>)</td><td class="part">แหล่งเป็นหน้าเว็บโรงพยาบาล</td><td class="ids">F1.1 · F3.1 · B4</td></tr>
<tr><td>Telemedicine</td><td>ยังไม่มีกฎหมายหลักเฉพาะ ใช้ประกาศของกระทรวงสาธารณสุขและแพทยสภาเป็นแนวทาง (<a href="https://www.tilleke.com/insights/iba-telemedicine-survey-thailand-vietnam">Tilleke &amp; Gibbins</a>) · กระทรวงฯ ตั้งเป้าเพิ่ม telemedicine เป็นอย่างน้อย 30% ของ OPD (<a href="https://www.nationthailand.com/business/economy/40064294">Nation</a>)</td><td class="part">ยังไม่ได้อ่านตัวประกาศ</td><td class="ids">E1.1 · E1.2 · E1.3</td></tr>
<tr><td>ข้อมูลสุขภาพตาม PDPA</td><td>ข้อมูลสุขภาพเป็นข้อมูลอ่อนไหว ต้องมีฐานทางกฎหมายหรือความยินยอมชัดเจน และควบคุมการเข้าถึง</td><td class="todo">ยังไม่ได้ตรวจประกาศของ สคส. รอบนี้</td><td class="ids">I2.2 · B1.3 · I3.1.3</td></tr>
<tr><td>สิทธิ์รัฐและการเบิก</td><td>การเบิกตามสิทธิ์ สปสช. ประกันสังคม และข้าราชการ มีรูปแบบข้อมูลและรอบเบิกของแต่ละกองทุน</td><td class="todo">ยังไม่ได้ตรวจรายละเอียดรอบนี้</td><td class="ids">A3.2 · G1.1.2 · G3.2.2</td></tr>
<tr><td>โฆษณาสถานพยาบาลและราคา</td><td>โฆษณาสถานพยาบาลอยู่ภายใต้ พ.ร.บ.สถานพยาบาล (<a href="https://www.tilleke.com/insights/healthcare-locator-platforms-and-thailands-digital-platform-regulation">Tilleke &amp; Gibbins</a>)</td><td class="part">ยังไม่ได้ตรวจเรื่องการแสดงราคา</td><td class="ids">B1.1.3 · G1.3</td></tr>
</tbody></table>
<p class="note">ตารางนี้บอกว่ากฎไปลงที่ capability ไหน ไม่ใช่คำแนะนำทางกฎหมาย ต้องตรวจกับตัวประกาศและหน่วยงานก่อนออกแบบระบบ</p></section>'''
FOOT = 'ร่าง (ตัวอย่าง) เขียนเองจากความรู้ทั่วไปด้านโรงพยาบาล ไม่ได้คัดลอกโมเดลแบบเสียเงินของผู้ใด และไม่ใช่ข้อมูลภายในของโรงพยาบาลใด · ชื่อระบบเป็นประเภท ต้องยืนยันกับทีมไอที ทีมคลินิก และ DPO ก่อนออกแบบ integration'

# Alternative core: Odoo Enterprise instead of SAP S/4HANA (checked 2026-12-06)
ALT = dict(name='Odoo Enterprise', short='Odoo', file='odoo_healthcare.txt',
    levels={'Y': ('ครบในตัว · native', '#1f7a3f', 'check_circle'),
            'P': ('เสริมโมดูลหรือตั้งค่า · add-on / config', '#a86a00', 'extension'),
            'N': ('ทำเองหรือระบบเฉพาะ · build / specialist', '#b3261e', 'build'),
            'X': ('นอกขอบเขต ERP · other system', '#6b7280', 'remove_circle')},
    title='ถ้าเปลี่ยน core จาก SAP เป็น Odoo · Odoo Enterprise coverage by L2',
    panel_note='<p class="note">ประเมินของเราเองระดับ L2 ไม่ใช่ fit-gap จริง · ภาษีไทย: Odoo l10n_th มี VAT, หัก ณ ที่จ่าย, ภ.พ.30 (Excel), ภ.ง.ด.3/53 (CSV) แต่ไม่ออก 50 ทวิ และแบบยื่นเอง (<a href="https://www.odoo.com/documentation/19.0/applications/finance/fiscal_localizations/thailand.html">Odoo docs</a>) · โมดูลชุมชน <a href="https://pypi.org/project/odoo-addon-l10n-th-account-tax/">OCA l10n_th_account_tax</a> (Beta) · เงินเดือนไทยเป็นโมดูล partner <a href="https://apps.odoo.com/apps/modules/19.0/th_payroll">th_payroll</a> · e-Tax invoice ไม่พบในเอกสารทางการ · โมดูล partner ทุกตัวต้องตรวจเวอร์ชันและผู้ดูแลก่อนใช้</p>')
