"""Build CoA + sample statements workbook for construction and private hospital (sample figures, million THB)."""
import sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

# (code, TH, EN, line, odoo_type, note, balance Dr+ / Cr-)
CON = [
 ('111100','เงินสดย่อยหน่วยงาน','Site petty cash','A01','asset_cash','D4.2.3 ซื้อด้วยเงินสดย่อย',3),
 ('111200','เงินฝากธนาคาร-กระแสรายวัน','Bank – current accounts','A01','asset_cash','J5.1',180),
 ('111300','เงินฝากธนาคาร-ออมทรัพย์','Bank – savings accounts','A01','asset_cash','J5.1',220),
 ('112100','ลูกหนี้ค่างวดงานก่อสร้าง','Progress billing receivable','A02','asset_receivable','J4.1 · E3.2',950),
 ('112200','ลูกหนี้ค่าขายห้องชุด','Unit sales receivable','A02','asset_receivable','A4.3',40),
 ('112300','ลูกหนี้อื่น','Other receivables','A02','asset_current','',25),
 ('112900','ค่าเผื่อผลขาดทุนด้านเครดิตที่คาดว่าจะเกิดขึ้น','Allowance for expected credit loss','A02','asset_receivable','J4.3.2',-30),
 ('113100','สินทรัพย์ที่เกิดจากสัญญา (งานทำแล้วยังไม่เรียกเก็บ)','Contract assets – unbilled work','A03','asset_current','J2.1.2 TFRS 15',620),
 ('113200','เงินประกันผลงานค้างรับ','Retention receivable','A04','asset_receivable','J4.3.1',410),
 ('114100','วัสดุก่อสร้าง-คลังกลาง','Materials – central warehouse','A05','asset_current','D5',160),
 ('114200','วัสดุคงเหลือที่หน่วยงาน','Materials – site stores','A05','asset_current','D2.3',140),
 ('114300','อะไหล่เครื่องจักร','Equipment spare parts','A05','asset_current','G2',30),
 ('114400','งานระหว่างทำ-โรงงานชิ้นส่วนสำเร็จรูป','Precast work in progress','A05','asset_current','D3',25),
 ('114500','สินค้าสำเร็จรูป-ชิ้นส่วนสำเร็จรูป','Precast finished goods','A05','asset_current','D3',20),
 ('114600','ต้นทุนโครงการอสังหาฯ และห้องชุดเหลือขาย','Real estate inventory – own developments','A05','asset_current','A4.3',300),
 ('115100','เงินจ่ายล่วงหน้าผู้รับเหมาช่วง','Advances to subcontractors','A06','asset_prepayments','J3.3.1',120),
 ('115200','ภาษีซื้อ','Input VAT','A06','asset_current','J6.1.1',45),
 ('115300','ภาษีซื้อยังไม่ถึงกำหนด','Undue input VAT','A06','asset_current','J6.1.1',30),
 ('115400','ภาษีเงินได้ถูกหัก ณ ที่จ่าย','Withholding tax deducted at source','A06','asset_current','J6.1.2',60),
 ('115500','ค่าใช้จ่ายจ่ายล่วงหน้า','Prepaid expenses','A06','asset_prepayments','',25),
 ('121100','เงินฝากติดภาระค้ำประกัน','Restricted deposits pledged for guarantees','A07','asset_non_current','J5.2',150),
 ('122100','เงินลงทุนในกิจการร่วมค้า','Investments in joint ventures','A08','asset_non_current','J1.1.3',180),
 ('123100','ที่ดิน','Land','A09','asset_fixed','J6.2',200),
 ('123200','อาคารและสำนักงาน','Buildings and offices','A09','asset_fixed','J6.2',260),
 ('123300','เครื่องจักรและอุปกรณ์ก่อสร้าง','Construction plant and equipment','A09','asset_fixed','G1 · J6.2.1',1400),
 ('123400','แบบหล่อและนั่งร้าน','Formwork and scaffolding','A09','asset_fixed','G3',260),
 ('123500','ยานพาหนะ','Vehicles','A09','asset_fixed','G1',180),
 ('123600','อุปกรณ์สำนักงานและไอที','Office and IT equipment','A09','asset_fixed','I3',90),
 ('123700','งานระหว่างก่อสร้าง (สินทรัพย์ของบริษัท)','Assets under construction','A09','asset_fixed','',40),
 ('123800','ค่าเสื่อมราคาสะสม','Accumulated depreciation','A09','asset_fixed','J6.2.2',-1050),
 ('124100','สินทรัพย์สิทธิการใช้','Right-of-use assets','A10','asset_non_current','J6.3 TFRS 16',180),
 ('124200','ค่าเสื่อมราคาสะสม-สินทรัพย์สิทธิการใช้','Accumulated depreciation – ROU','A10','asset_non_current','J6.3',-60),
 ('125100','สินทรัพย์ไม่มีตัวตน (ซอฟต์แวร์)','Intangible assets – software','A11','asset_non_current','I3',50),
 ('125200','ค่าตัดจำหน่ายสะสม','Accumulated amortisation','A11','asset_non_current','',-25),
 ('126100','สินทรัพย์ภาษีเงินได้รอการตัดบัญชี','Deferred tax assets','A12','asset_non_current','J6.1.3',35),
 ('211100','เงินเบิกเกินบัญชีและเงินกู้ยืมระยะสั้น','Bank overdrafts and short-term loans','L01','liability_current','J5.3',-350),
 ('212100','เจ้าหนี้การค้า-ผู้ขายวัสดุ','Trade payables – suppliers','L02','liability_payable','J3 · D4',-520),
 ('212200','เจ้าหนี้ผู้รับเหมาช่วง','Subcontractor payables','L02','liability_payable','J3.1.2 · E3.3',-380),
 ('212300','ต้นทุนงานก่อสร้างค้างจ่าย','Accrued construction costs','L02','liability_current','J1.2.1',-260),
 ('212400','เจ้าหนี้อื่น','Other payables','L02','liability_payable','',-40),
 ('213100','หนี้สินที่เกิดจากสัญญา (เรียกเก็บเกินงานที่ทำ)','Contract liabilities – billed in excess','L03','liability_current','J2.1.2 TFRS 15',-230),
 ('213200','เงินรับล่วงหน้าค่าก่อสร้าง','Advances received from project owners','L04','liability_current','A4.2.3 · J4.1.3',-420),
 ('213300','เงินรับจองและเงินดาวน์ห้องชุด','Unit booking and down payments','L04','liability_current','A4.3.2',-60),
 ('214100','เงินประกันผลงานค้างจ่าย','Retention payable to subcontractors','L05','liability_payable','J3.2.3',-210),
 ('215100','ภาษีขาย','Output VAT','L06','liability_current','J6.1.1',-50),
 ('215200','ภาษีขายยังไม่ถึงกำหนด','Undue output VAT','L06','liability_current','J6.1.1',-45),
 ('215300','ภาษีหัก ณ ที่จ่ายค้างนำส่ง','Withholding tax payable','L06','liability_current','J3.2.2 · J6.1.2',-15),
 ('215400','ภาษีเงินได้นิติบุคคลค้างจ่าย','Corporate income tax payable','L07','liability_current','J6.1.3',-12),
 ('216100','ประมาณการหนี้สินสัญญาที่คาดว่าขาดทุน','Provision for loss-making contracts','L08','liability_current','J1.2.1 · C2',-35),
 ('216200','ประมาณการค่ารับประกันผลงาน','Warranty and defects provision','L08','liability_current','H2',-30),
 ('217100','ส่วนของเงินกู้ยืมระยะยาวที่ถึงกำหนดใน 1 ปี','Current portion of long-term loans','L09','liability_current','J5.3',-150),
 ('217200','ส่วนของหนี้สินตามสัญญาเช่าที่ถึงกำหนดใน 1 ปี','Current portion of lease liabilities','L09','liability_current','J6.3.2',-40),
 ('221100','เงินกู้ยืมระยะยาว','Long-term loans','L10','liability_non_current','J5.3.1',-450),
 ('222100','หนี้สินตามสัญญาเช่า','Lease liabilities','L11','liability_non_current','J6.3.2',-85),
 ('223100','ภาระผูกพันผลประโยชน์พนักงาน','Employee benefit obligations','L12','liability_non_current','I1',-90),
 ('311100','ทุนที่ออกและชำระแล้ว','Issued and paid-up share capital','E01','equity','',-800),
 ('312100','ส่วนเกินมูลค่าหุ้น','Share premium','E02','equity','',-300),
 ('313100','สำรองตามกฎหมาย','Legal reserve','E03','equity','',-80),
 ('314100','กำไรสะสมยกมา','Retained earnings brought forward','E04','equity_unaffected','',None),
 ('411100','รายได้ค่าก่อสร้าง-งานภาครัฐ','Construction revenue – public sector','R01','income','J2.1 POC',-2300),
 ('411200','รายได้ค่าก่อสร้าง-งานเอกชน','Construction revenue – private sector','R01','income','J2.1 POC',-2200),
 ('411300','รายได้งานเพิ่มและการเรียกร้อง','Variation and claim revenue','R01','income','J2.1.3 · C3',-150),
 ('412100','รายได้จากการขายห้องชุด','Revenue from unit sales','R02','income','A4.3',-260),
 ('412200','รายได้จากการขายชิ้นส่วนสำเร็จรูป','Revenue from precast sales','R02','income','D3',-120),
 ('412300','รายได้งานบริการซ่อมบำรุงและตกแต่ง','Maintenance and fit-out service revenue','R02','income','A4.3.3',-60),
 ('421100','ดอกเบี้ยรับ','Interest income','R03','income_other','',-8),
 ('421200','กำไรจากการจำหน่ายสินทรัพย์','Gain on disposal of assets','R03','income_other','J6.2.3',-6),
 ('421300','รายได้อื่น (ขายเศษวัสดุ ฯลฯ)','Other income (scrap sales etc.)','R03','income_other','D5.3.3',-10),
 ('431100','ส่วนแบ่งกำไรจากกิจการร่วมค้า','Share of profit of joint ventures','R04','income_other','J1.1.3',-25),
 ('511100','ต้นทุนวัสดุก่อสร้าง','Construction materials cost','C01','expense_direct_cost','D2 · D4',1700),
 ('511200','ต้นทุนผู้รับเหมาช่วง','Subcontractor cost','C01','expense_direct_cost','E3.3',1350),
 ('511300','ค่าแรงทางตรง','Direct labour','C01','expense_direct_cost','E4',650),
 ('511400','ค่าเครื่องจักร (ค่าเช่า ค่าเสื่อม น้ำมัน)','Plant cost (hire, depreciation, fuel)','C01','expense_direct_cost','G1 · J2.2.2',290),
 ('511500','ค่าใช้จ่ายหน่วยงาน','Site overheads','C01','expense_direct_cost','E1',260),
 ('511600','ค่าประกันภัยและค่าหนังสือค้ำประกันโครงการ','Project insurance and bond fees','C01','expense_direct_cost','J5.2',20),
 ('511700','ผลขาดทุนที่คาดว่าจะเกิดจากสัญญา','Expected loss on contracts','C01','expense_direct_cost','J1.2.1',15),
 ('512100','ต้นทุนขายห้องชุด','Cost of units sold','C02','expense_direct_cost','A4.3',180),
 ('512200','ต้นทุนขายชิ้นส่วนสำเร็จรูป','Cost of precast sold','C02','expense_direct_cost','D3',95),
 ('512300','ต้นทุนงานบริการ','Cost of services','C02','expense_direct_cost','H2',40),
 ('611100','ค่าใช้จ่ายประมูลงานและการตลาด','Tendering and marketing expenses','S01','expense','A3 · A2',30),
 ('611200','ค่านายหน้าขายห้องชุด','Sales commissions – units','S01','expense','A4.3',10),
 ('621100','เงินเดือนและสวัสดิการสำนักงานใหญ่','Head-office salaries and benefits','S02','expense','I1',210),
 ('621200','ค่าเช่าและค่าบริการสำนักงาน','Office rent and services','S02','expense','',25),
 ('621300','ค่าเสื่อมราคาและค่าตัดจำหน่าย-สำนักงาน','Depreciation and amortisation – office','S02','expense_depreciation','J6.2.2',30),
 ('621400','ค่าที่ปรึกษาและค่าธรรมเนียมวิชาชีพ','Professional fees','S02','expense','',20),
 ('621500','ค่าใช้จ่ายไอที','IT expenses','S02','expense','I3',25),
 ('621600','ผลขาดทุนด้านเครดิตที่คาดว่าจะเกิดขึ้น','Expected credit loss','S02','expense','J4.3.2',8),
 ('621700','ค่าใช้จ่ายในการบริหารอื่น','Other administrative expenses','S02','expense','',22),
 ('631100','ดอกเบี้ยจ่าย','Interest expense','F01','expense','J5.3',55),
 ('631200','ดอกเบี้ยตามสัญญาเช่า','Interest on lease liabilities','F01','expense','J6.3',6),
 ('631300','ค่าธรรมเนียมธนาคารและหนังสือค้ำประกัน','Bank and guarantee fees','F01','expense','J5.2',18),
 ('711100','ค่าใช้จ่ายภาษีเงินได้','Income tax expense','T01','expense','J6.1.3',None),
]

HOS = [
 ('111100','เงินสด-แคชเชียร์','Cash on hand – cashiers','A01','asset_cash','J3.1.1',8),
 ('111200','เงินฝากธนาคาร','Bank deposits','A01','asset_cash','J3.3',650),
 ('111300','เงินลงทุนระยะสั้น','Short-term investments','A01','asset_cash','J3.3',400),
 ('112100','ลูกหนี้ผู้ป่วยชำระเอง','Self-pay patient receivables','A02','asset_receivable','G3.1',60),
 ('112200','ลูกหนี้บริษัทประกัน','Insurer receivables','A02','asset_receivable','G3.2.1 · J3.2.1',420),
 ('112300','ลูกหนี้คู่สัญญาองค์กร','Corporate contract receivables','A02','asset_receivable','A3 · J3.2.1',150),
 ('112400','ลูกหนี้สำนักงานประกันสังคม','Social Security Office receivables','A02','asset_receivable','G3.2.2 · J3.2.2',220),
 ('112500','ลูกหนี้ สปสช. และกรมบัญชีกลาง','NHSO and CSMBS receivables','A02','asset_receivable','G3.2.2 · J3.2.2',90),
 ('112600','ลูกหนี้ผู้ป่วยต่างชาติและเอเจนต์','International patient and agent receivables','A02','asset_receivable','B4',80),
 ('112700','ลูกหนี้อื่น','Other receivables','A02','asset_current','',30),
 ('112900','ค่าเผื่อผลขาดทุนด้านเครดิตที่คาดว่าจะเกิดขึ้น','Allowance for expected credit loss','A02','asset_receivable','J3.2.3',-45),
 ('113100','รายได้ค่ารักษาค้างรับ-ผู้ป่วยในยังไม่ออกบิล','Unbilled revenue – inpatients in house','A03','asset_current','J1.2.1',85),
 ('114100','ยาและเวชภัณฑ์-คลังกลาง','Drugs and medical supplies – central store','A05','asset_current','H5 · D3.3',110),
 ('114200','ยา-ห้องยาและหอผู้ป่วย','Drugs – pharmacies and wards','A05','asset_current','D3.3 · H1.2',45),
 ('114300','วัสดุการแพทย์และรากเทียม','Medical devices and implants','A05','asset_current','H1 · C4',60),
 ('114400','วัสดุสิ้นเปลืองทั่วไป','General consumables','A05','asset_current','H5',15),
 ('115100','ภาษีซื้อ (ส่วนที่ขอคืนได้)','Input VAT – recoverable portion','A06','asset_current','J5.1.1',10),
 ('115200','ค่าใช้จ่ายจ่ายล่วงหน้า','Prepaid expenses','A06','asset_prepayments','',30),
 ('115300','ภาษีเงินได้ถูกหัก ณ ที่จ่าย','Withholding tax deducted at source','A06','asset_current','J5.1.2',25),
 ('121100','เงินลงทุนในบริษัทร่วม','Investments in associates','A08','asset_non_current','J1.1.3',250),
 ('123100','ที่ดิน','Land','A09','asset_fixed','J5.2',1200),
 ('123200','อาคารโรงพยาบาล','Hospital buildings','A09','asset_fixed','J5.2',4200),
 ('123300','ระบบอาคารและงานตกแต่ง','Building systems and fit-out','A09','asset_fixed','H3',900),
 ('123400','เครื่องมือแพทย์','Medical equipment','A09','asset_fixed','H2 · J5.2.1',1800),
 ('123500','อุปกรณ์ไอทีและระบบ HIS','IT equipment and HIS','A09','asset_fixed','I2',300),
 ('123600','ยานพาหนะรวมรถพยาบาล','Vehicles incl. ambulances','A09','asset_fixed','C2',60),
 ('123700','งานระหว่างก่อสร้าง-อาคารใหม่','Construction in progress – new wing','A09','asset_fixed','A1',450),
 ('123800','ค่าเสื่อมราคาสะสม','Accumulated depreciation','A09','asset_fixed','J5.2.2',-3100),
 ('124100','สินทรัพย์สิทธิการใช้','Right-of-use assets','A10','asset_non_current','J5.3 TFRS 16',250),
 ('124200','ค่าเสื่อมราคาสะสม-สินทรัพย์สิทธิการใช้','Accumulated depreciation – ROU','A10','asset_non_current','J5.3',-80),
 ('125100','สินทรัพย์ไม่มีตัวตน (ซอฟต์แวร์)','Intangible assets – software','A11','asset_non_current','I2',120),
 ('125200','ค่าตัดจำหน่ายสะสม','Accumulated amortisation','A11','asset_non_current','',-60),
 ('126100','สินทรัพย์ภาษีเงินได้รอการตัดบัญชี','Deferred tax assets','A12','asset_non_current','J5.1.3',40),
 ('211100','เงินกู้ยืมระยะสั้น','Short-term borrowings','L01','liability_current','J3.3',-200),
 ('212100','เจ้าหนี้การค้า-ยาและเวชภัณฑ์','Trade payables – drugs and supplies','L02','liability_payable','J2.1 · H4',-380),
 ('212200','เจ้าหนี้การค้า-วัสดุการแพทย์','Trade payables – medical devices','L02','liability_payable','J2.1 · H4',-120),
 ('212300','ค่าแพทย์ค้างจ่าย','Doctor fees payable','L02','liability_payable','J2.2',-210),
 ('212400','ค่าใช้จ่ายค้างจ่าย','Accrued expenses','L02','liability_current','J1.2.1',-180),
 ('212500','เจ้าหนี้ค่าซื้อสินทรัพย์','Payables for asset purchases','L02','liability_payable','H2',-90),
 ('213100','เงินมัดจำผู้ป่วย','Patient deposits','L04','liability_current','J3.1.2 · G1.1.3',-45),
 ('213200','รายได้รับล่วงหน้า-แพ็กเกจและ voucher','Unearned revenue – packages and vouchers','L03','liability_current','B5.2.3',-70),
 ('213300','เงินรับล่วงหน้าจากผู้ป่วยต่างชาติ','Advances from international patients','L04','liability_current','B4',-25),
 ('215100','ภาษีขาย (บริการที่ไม่ได้รับยกเว้น)','Output VAT – non-exempt services','L06','liability_current','J5.1.1',-8),
 ('215200','ภาษีหัก ณ ที่จ่ายค้างนำส่ง (รวมค่าแพทย์)','Withholding tax payable incl. doctor fees','L06','liability_current','J2.3.2',-30),
 ('215300','ภาษีเงินได้นิติบุคคลค้างจ่าย','Corporate income tax payable','L07','liability_current','J5.1.3',-110),
 ('216100','ประมาณการหนี้สินจากข้อพิพาททางการแพทย์','Provision for medical claims','L08','liability_current','F2',-20),
 ('217100','ส่วนของเงินกู้ยืมระยะยาวที่ถึงกำหนดใน 1 ปี','Current portion of long-term loans','L09','liability_current','',-300),
 ('217200','ส่วนของหนี้สินตามสัญญาเช่าที่ถึงกำหนดใน 1 ปี','Current portion of lease liabilities','L09','liability_current','J5.3.3',-45),
 ('221100','เงินกู้ยืมระยะยาว','Long-term loans','L10','liability_non_current','A1',-1500),
 ('222100','หนี้สินตามสัญญาเช่า','Lease liabilities','L11','liability_non_current','J5.3.3',-150),
 ('223100','ภาระผูกพันผลประโยชน์พนักงาน','Employee benefit obligations','L12','liability_non_current','I1',-260),
 ('311100','ทุนที่ออกและชำระแล้ว','Issued and paid-up share capital','E01','equity','',-1600),
 ('312100','ส่วนเกินมูลค่าหุ้น','Share premium','E02','equity','',-1200),
 ('313100','สำรองตามกฎหมาย','Legal reserve','E03','equity','',-160),
 ('314100','กำไรสะสมยกมา','Retained earnings brought forward','E04','equity_unaffected','',None),
 ('411100','รายได้ผู้ป่วยนอก','Outpatient revenue','R01','income','C1 · G2',-2300),
 ('411200','รายได้ผู้ป่วยใน','Inpatient revenue','R01','income','C3 · C4 · G2',-3100),
 ('411300','รายได้ตรวจสุขภาพและแพ็กเกจ','Check-up and package revenue','R01','income','E3 · B5',-350),
 ('411400','รายได้เหมาจ่ายรายหัวประกันสังคม','Social Security capitation revenue','R01','income','G3.2.2',-450),
 ('411500','ส่วนลดและปรับลดตามสัญญาผู้จ่ายเงิน','Contractual allowances and discounts','R01','income','A3 · G3.3',180),
 ('412100','รายได้ร้านค้าและบริการอื่น','Retail and other operating revenue','R02','income','H3',-60),
 ('421100','ดอกเบี้ยรับ','Interest income','R03','income_other','',-15),
 ('421200','รายได้ค่าเช่าพื้นที่','Space rental income','R03','income_other','H3',-40),
 ('421300','รายได้อื่น','Other income','R03','income_other','',-15),
 ('431100','ส่วนแบ่งกำไรจากบริษัทร่วม','Share of profit of associates','R04','income_other','J1.1.3',-20),
 ('511100','ต้นทุนยา','Cost of drugs','C01','expense_direct_cost','D3 · H5.3.2',1150),
 ('511200','ต้นทุนวัสดุการแพทย์','Cost of medical supplies','C01','expense_direct_cost','H1 · H5.3.1',420),
 ('511300','ค่าแพทย์','Doctor fees','C01','expense_direct_cost','J2.2',1250),
 ('511400','เงินเดือนพยาบาลและบุคลากรทางการแพทย์','Nursing and clinical staff costs','C01','expense_direct_cost','I1',1050),
 ('511500','ค่าเสื่อมราคาอาคารและเครื่องมือแพทย์','Depreciation – buildings and medical equipment','C01','expense_depreciation','J5.2.2',420),
 ('511600','ค่าซ่อมบำรุงเครื่องมือแพทย์','Medical equipment maintenance','C01','expense_direct_cost','H2',90),
 ('511700','ค่าสาธารณูปโภค','Utilities','C01','expense_direct_cost','H3',140),
 ('511800','ค่าตรวจแล็บและส่งตรวจภายนอก','Outsourced lab and referral tests','C01','expense_direct_cost','D1',60),
 ('511900','ค่าอาหารผู้ป่วยและแม่บ้าน','Patient meals and housekeeping','C01','expense_direct_cost','H3',90),
 ('611100','ค่าการตลาดและโฆษณา','Marketing and advertising','S01','expense','B1',90),
 ('611200','ค่าคอมมิชชันเอเจนต์และตัวแทน','Agent and facilitator commissions','S01','expense','B5.3.3',35),
 ('621100','เงินเดือนและสวัสดิการสำนักงาน','Administrative salaries and benefits','S02','expense','I1',380),
 ('621200','ค่าเสื่อมราคาสำนักงานและไอที','Depreciation – office and IT','S02','expense_depreciation','J5.2.2',70),
 ('621300','ค่าที่ปรึกษาและค่ารับรองมาตรฐาน','Consulting and accreditation fees','S02','expense','F1',30),
 ('621400','ค่าใช้จ่ายไอทีและค่าลิขสิทธิ์ซอฟต์แวร์','IT and software licence costs','S02','expense','I2',60),
 ('621500','ผลขาดทุนด้านเครดิตที่คาดว่าจะเกิดขึ้น','Expected credit loss','S02','expense','J3.2.3',25),
 ('621600','ค่าใช้จ่ายในการบริหารอื่น','Other administrative expenses','S02','expense','',50),
 ('631100','ดอกเบี้ยจ่าย','Interest expense','F01','expense','',75),
 ('631200','ดอกเบี้ยตามสัญญาเช่า','Interest on lease liabilities','F01','expense','J5.3',10),
 ('711100','ค่าใช้จ่ายภาษีเงินได้','Income tax expense','T01','expense','J5.1.3',None),
]

GROUP = {'1': ('สินทรัพย์', 'Assets', 'Dr'), '2': ('หนี้สิน', 'Liabilities', 'Cr'), '3': ('ส่วนของผู้ถือหุ้น', 'Equity', 'Cr'),
         '4': ('รายได้', 'Revenue', 'Cr'), '5': ('ต้นทุนขายและบริการ', 'Cost of sales', 'Dr'), '6': ('ค่าใช้จ่าย', 'Expenses', 'Dr'), '7': ('ภาษีเงินได้', 'Income tax', 'Dr')}

def finish(rows):
    # tax = 20% of (PBT - share of JV/associate profit), rounded; then retained earnings brought forward balances the TB
    pl = sum(r[6] for r in rows if r[0][0] in '456' and r[6] is not None)
    share = sum(r[6] for r in rows if r[3] == 'R04')
    tax = round(0.2 * (-(pl) - (-share)))
    out = []
    for r in rows:
        r = list(r)
        if r[0] == '711100': r[6] = tax
        out.append(r)
    re = -sum(r[6] for r in out if r[6] is not None)
    for r in out:
        if r[0] == '314100': r[6] = re
    return out, tax

# statement layout: (kind, code_or_label, TH, EN, sign or formula spec)
def bs_pl(is_con):
    rev2 = ('รายได้จากการขายและบริการอื่น', 'Sales and other operating revenue') if is_con else ('รายได้ร้านค้าและบริการอื่น', 'Retail and other operating revenue')
    rev1 = ('รายได้ค่าก่อสร้าง', 'Construction contract revenue') if is_con else ('รายได้ค่ารักษาพยาบาล (สุทธิ)', 'Patient service revenue, net')
    c1 = ('ต้นทุนการก่อสร้าง', 'Cost of construction') if is_con else ('ต้นทุนค่ารักษาพยาบาล', 'Cost of hospital operations')
    c2 = ('ต้นทุนขายและบริการอื่น', 'Cost of other sales and services')
    a03 = ('สินทรัพย์ที่เกิดจากสัญญา', 'Contract assets') if is_con else ('รายได้ค่ารักษาค้างรับ', 'Unbilled patient revenue')
    a04 = ('เงินประกันผลงานค้างรับ', 'Retention receivable')
    a08 = ('เงินลงทุนในกิจการร่วมค้า', 'Investments in joint ventures') if is_con else ('เงินลงทุนในบริษัทร่วม', 'Investments in associates')
    l03 = ('หนี้สินที่เกิดจากสัญญา', 'Contract liabilities') if is_con else ('รายได้รับล่วงหน้า', 'Unearned revenue')
    l04 = ('เงินรับล่วงหน้าจากลูกค้า', 'Advances from customers') if is_con else ('เงินมัดจำและเงินรับล่วงหน้าจากผู้ป่วย', 'Patient deposits and advances')
    r04 = ('ส่วนแบ่งกำไรจากกิจการร่วมค้า', 'Share of profit of joint ventures') if is_con else ('ส่วนแบ่งกำไรจากบริษัทร่วม', 'Share of profit of associates')
    PL = [
        ('h', 'งบกำไรขาดทุน (ปีสิ้นสุด 31 ธ.ค., ตัวอย่าง)', 'Statement of profit or loss (sample year)'),
        ('l', 'R01', *rev1, -1), ('l', 'R02', *rev2, -1), ('t', 'REV', 'รวมรายได้', 'Total revenue', ['R01', 'R02']),
        ('l', 'C01', *c1, -1), ('l', 'C02', *c2, -1), ('t', 'GP', 'กำไรขั้นต้น', 'Gross profit', ['REV', 'C01', 'C02']),
        ('l', 'R03', 'รายได้อื่น', 'Other income', -1), ('l', 'S01', 'ค่าใช้จ่ายในการขาย', 'Selling expenses', -1),
        ('l', 'S02', 'ค่าใช้จ่ายในการบริหาร', 'Administrative expenses', -1), ('l', 'R04', *r04, -1),
        ('t', 'EBIT', 'กำไรก่อนต้นทุนทางการเงินและภาษี', 'Profit before finance costs and tax', ['GP', 'R03', 'S01', 'S02', 'R04']),
        ('l', 'F01', 'ต้นทุนทางการเงิน', 'Finance costs', -1), ('t', 'PBT', 'กำไรก่อนภาษีเงินได้', 'Profit before income tax', ['EBIT', 'F01']),
        ('l', 'T01', 'ค่าใช้จ่ายภาษีเงินได้', 'Income tax expense', -1), ('t', 'NP', 'กำไรสุทธิสำหรับปี', 'Profit for the year', ['PBT', 'T01']),
    ]
    A = [('h', 'งบแสดงฐานะการเงิน (ณ 31 ธ.ค., ตัวอย่าง)', 'Statement of financial position (sample)'),
         ('s', 'สินทรัพย์หมุนเวียน', 'Current assets'),
         ('l', 'A01', 'เงินสดและรายการเทียบเท่าเงินสด', 'Cash and cash equivalents', 1),
         ('l', 'A02', 'ลูกหนี้การค้าและลูกหนี้อื่น', 'Trade and other receivables', 1),
         ('l', 'A03', *a03, 1)]
    if is_con: A.append(('l', 'A04', *a04, 1))
    A += [('l', 'A05', 'สินค้าคงเหลือ', 'Inventories', 1), ('l', 'A06', 'สินทรัพย์หมุนเวียนอื่น', 'Other current assets', 1)]
    cur = ['A01', 'A02', 'A03'] + (['A04'] if is_con else []) + ['A05', 'A06']
    A += [('t', 'TCA', 'รวมสินทรัพย์หมุนเวียน', 'Total current assets', cur), ('s', 'สินทรัพย์ไม่หมุนเวียน', 'Non-current assets')]
    nc = []
    if is_con: A.append(('l', 'A07', 'เงินฝากที่มีภาระค้ำประกัน', 'Restricted deposits', 1)); nc.append('A07')
    A += [('l', 'A08', *a08, 1), ('l', 'A09', 'ที่ดิน อาคารและอุปกรณ์', 'Property, plant and equipment', 1),
          ('l', 'A10', 'สินทรัพย์สิทธิการใช้', 'Right-of-use assets', 1), ('l', 'A11', 'สินทรัพย์ไม่มีตัวตน', 'Intangible assets', 1),
          ('l', 'A12', 'สินทรัพย์ภาษีเงินได้รอการตัดบัญชี', 'Deferred tax assets', 1)]
    nc += ['A08', 'A09', 'A10', 'A11', 'A12']
    A += [('t', 'TNCA', 'รวมสินทรัพย์ไม่หมุนเวียน', 'Total non-current assets', nc), ('t', 'TA', 'รวมสินทรัพย์', 'Total assets', ['TCA', 'TNCA'])]
    L = [('s', 'หนี้สินหมุนเวียน', 'Current liabilities'),
         ('l', 'L01', 'เงินกู้ยืมระยะสั้น', 'Short-term borrowings', -1),
         ('l', 'L02', 'เจ้าหนี้การค้าและเจ้าหนี้อื่น', 'Trade and other payables', -1),
         ('l', 'L03', *l03, -1), ('l', 'L04', *l04, -1)]
    lc = ['L01', 'L02', 'L03', 'L04']
    if is_con: L.append(('l', 'L05', 'เงินประกันผลงานค้างจ่าย', 'Retention payable', -1)); lc.append('L05')
    L += [('l', 'L06', 'ภาษีมูลค่าเพิ่มและภาษีหัก ณ ที่จ่ายค้างจ่าย', 'VAT and withholding tax payable', -1),
          ('l', 'L07', 'ภาษีเงินได้ค้างจ่าย', 'Income tax payable', -1),
          ('l', 'L08', 'ประมาณการหนี้สิน', 'Provisions', -1),
          ('l', 'L09', 'ส่วนของหนี้สินระยะยาวที่ถึงกำหนดใน 1 ปี', 'Current portion of long-term debt and leases', -1)]
    lc += ['L06', 'L07', 'L08', 'L09']
    L += [('t', 'TCL', 'รวมหนี้สินหมุนเวียน', 'Total current liabilities', lc), ('s', 'หนี้สินไม่หมุนเวียน', 'Non-current liabilities'),
          ('l', 'L10', 'เงินกู้ยืมระยะยาว', 'Long-term borrowings', -1), ('l', 'L11', 'หนี้สินตามสัญญาเช่า', 'Lease liabilities', -1),
          ('l', 'L12', 'ภาระผูกพันผลประโยชน์พนักงาน', 'Employee benefit obligations', -1),
          ('t', 'TNCL', 'รวมหนี้สินไม่หมุนเวียน', 'Total non-current liabilities', ['L10', 'L11', 'L12']),
          ('t', 'TL', 'รวมหนี้สิน', 'Total liabilities', ['TCL', 'TNCL']),
          ('s', 'ส่วนของผู้ถือหุ้น', "Shareholders' equity"),
          ('l', 'E01', 'ทุนที่ออกและชำระแล้ว', 'Issued and paid-up capital', -1), ('l', 'E02', 'ส่วนเกินมูลค่าหุ้น', 'Share premium', -1),
          ('l', 'E03', 'สำรองตามกฎหมาย', 'Legal reserve', -1), ('l', 'E04', 'กำไรสะสมยกมา', 'Retained earnings brought forward', -1),
          ('t', 'E05', 'กำไรสุทธิปีนี้ (จากงบกำไรขาดทุน)', 'Profit for the year (from P&L)', ['NP']),
          ('t', 'TE', 'รวมส่วนของผู้ถือหุ้น', "Total shareholders' equity", ['E01', 'E02', 'E03', 'E04', 'E05']),
          ('t', 'TLE', 'รวมหนี้สินและส่วนของผู้ถือหุ้น', "Total liabilities and equity", ['TL', 'TE'])]
    return PL, A + L

HEAD = PatternFill('solid', fgColor='F3F3F3')
SUB = PatternFill('solid', fgColor='EAF1F8')
BOLD = Font(bold=True)
TOP = Border(top=Side(style='thin', color='999999'))

def coa_sheet(wb, name, rows):
    ws = wb.create_sheet(name)
    ws.append(['รหัสบัญชี · Code', 'ชื่อบัญชี (ไทย)', 'Account name (EN)', 'หมวด · Class', 'ด้านปกติ · Normal',
               'ยอดตัวอย่าง ล้านบาท (Dr + / Cr −)', 'บรรทัดในงบ · FS line', 'Odoo account type', 'ใช้กับ capability · หมายเหตุ'])
    for r in rows:
        g = GROUP[r[0][0]]
        normal = g[2] if not (r[6] is not None and ((g[2] == 'Dr' and r[6] < 0) or (g[2] == 'Cr' and r[6] > 0))) else ('Cr' if g[2] == 'Dr' else 'Dr') + ' (contra)'
        ws.append([r[0], r[1], r[2], f'{g[0]} · {g[1]}', normal, r[6], r[3], r[4], r[5]])
    n = len(rows) + 1
    ws.append(['รวม · Total (ต้องเป็น 0)', None, None, None, None, f'=SUM(F2:F{n})', None, None, None])
    for c in ws[1]: c.fill = HEAD; c.font = BOLD; c.alignment = Alignment(wrap_text=True, vertical='top')
    for c in ws[n + 1]: c.font = BOLD; c.border = TOP
    for row in ws.iter_rows(min_row=2, min_col=6, max_col=6):
        for c in row: c.number_format = '#,##0;(#,##0);-'
    for col, w in zip('ABCDEFGHI', [14, 40, 40, 22, 14, 16, 12, 20, 26]):
        ws.column_dimensions[col].width = w
    ws.freeze_panes = 'C2'
    return n + 1

def fs_sheet(wb, name, coa, PL, BS, is_con):
    ws = wb.create_sheet(name)
    ws.append(['รหัสบรรทัด · Line', 'รายการ (ไทย)', 'Line item (EN)', 'ล้านบาท · THB m (ตัวอย่าง)'])
    for c in ws[1]: c.fill = HEAD; c.font = BOLD
    where = {}
    def put(items):
        for it in items:
            if it[0] == 'h':
                ws.append([]); ws.append([None, it[1], it[2], None]); r = ws.max_row
                for c in ws[r]: c.font = Font(bold=True, size=12)
            elif it[0] == 's':
                ws.append([None, it[1], it[2], None]); r = ws.max_row
                for c in ws[r]: c.font = Font(italic=True, color='555555')
            elif it[0] == 'l':
                _, code, th, en, sign = it
                ws.append([code, th, en, None]); r = ws.max_row
                f = f"SUMIFS('{coa}'!$F:$F,'{coa}'!$G:$G,A{r})"
                ws.cell(r, 4).value = f'={"-" if sign < 0 else ""}{f}'
                where[code] = r
            else:
                _, code, th, en, parts = it
                ws.append([code, th, en, None]); r = ws.max_row
                if code in ('GP',):
                    expr = f'D{where["REV"]}-D{where["C01"]}-D{where["C02"]}'
                elif code == 'EBIT':
                    expr = f'D{where["GP"]}+D{where["R03"]}-D{where["S01"]}-D{where["S02"]}+D{where["R04"]}'
                elif code == 'PBT':
                    expr = f'D{where["EBIT"]}-D{where["F01"]}'
                elif code == 'NP':
                    expr = f'D{where["PBT"]}-D{where["T01"]}'
                else:
                    expr = '+'.join(f'D{where[p]}' for p in parts)
                ws.cell(r, 4).value = '=' + expr
                where[code] = r
                for c in ws[r]: c.font = BOLD
                ws.cell(r, 4).border = TOP
                if code in ('NP', 'TA', 'TLE'): ws.cell(r, 2).fill = SUB; ws.cell(r, 3).fill = SUB; ws.cell(r, 4).fill = SUB
    # P&L lines: costs/expenses shown positive (they are debits) -> sign handled: for C/S/F/T lines we want positive, so flip
    put(PL)
    for code in ('C01', 'C02', 'S01', 'S02', 'F01', 'T01'):
        r = where[code]; ws.cell(r, 4).value = ws.cell(r, 4).value.replace('=-', '=')
    put(BS)
    ws.append([]); ws.append([None, 'ตรวจสอบ', 'Checks', None])
    for c in ws[ws.max_row]: c.font = Font(bold=True, size=12)
    ws.append(['CHK1', 'สินทรัพย์ − (หนี้สิน + ส่วนของผู้ถือหุ้น) ต้องเป็น 0', 'Assets − (liabilities + equity) = 0', f'=D{where["TA"]}-D{where["TLE"]}'])
    ws.append(['CHK2', 'ผลรวมงบทดลองในผังบัญชีต้องเป็น 0', 'Trial balance total = 0', f"=SUM('{coa}'!F:F)"])
    ws.append([]); ws.append([None, 'อัตราส่วนสำคัญ', 'Key ratios', None])
    for c in ws[ws.max_row]: c.font = Font(bold=True, size=12)
    rat = [('RT1', 'อัตรากำไรขั้นต้น', 'Gross margin', f'=D{where["GP"]}/D{where["REV"]}', '0.0%'),
           ('RT2', 'อัตรากำไรสุทธิ', 'Net margin', f'=D{where["NP"]}/D{where["REV"]}', '0.0%'),
           ('RT3', 'อัตราส่วนสภาพคล่อง', 'Current ratio (x)', f'=D{where["TCA"]}/D{where["TCL"]}', '0.00'),
           ('RT4', 'หนี้สินต่อทุน', 'Debt to equity (x)', f'=D{where["TL"]}/D{where["TE"]}', '0.00')]
    if is_con:
        rat += [('RT5', 'ระยะเวลาเก็บหนี้รวมเงินประกันผลงานและงานยังไม่เรียกเก็บ (วัน)', 'Days receivable incl. retention and contract assets',
                 f'=(D{where["A02"]}+D{where["A03"]}+D{where["A04"]})/D{where["REV"]}*365', '0'),
                ('RT6', 'สัดส่วนผู้รับเหมาช่วงในต้นทุนก่อสร้าง', 'Subcontract share of construction cost',
                 f"=SUMIFS('{coa}'!$F:$F,'{coa}'!$A:$A,\"511200\")/D{where['C01']}", '0.0%')]
    else:
        rat += [('RT5', 'ระยะเวลาเก็บหนี้ (วัน)', 'Days receivable', f'=(D{where["A02"]}+D{where["A03"]})/D{where["REV"]}*365', '0'),
                ('RT6', 'ค่าแพทย์ต่อรายได้ค่ารักษา', 'Doctor fees to patient revenue',
                 f"=SUMIFS('{coa}'!$F:$F,'{coa}'!$A:$A,\"511300\")/D{where['R01']}", '0.0%')]
    for code, th, en, f, fmt in rat:
        ws.append([code, th, en, f]); ws.cell(ws.max_row, 4).number_format = fmt
    for row in ws.iter_rows(min_row=2, min_col=4, max_col=4):
        for c in row:
            if c.number_format == 'General': c.number_format = '#,##0;(#,##0);-'
    for col, w in zip('ABCD', [10, 46, 44, 18]):
        ws.column_dimensions[col].width = w
    ws.freeze_panes = 'A2'

def readme(wb):
    ws = wb.active; ws.title = 'อ่านก่อน'
    lines = [
        ('ผังบัญชีและงบตัวอย่าง · Chart of accounts and sample statements', True),
        ('ร่างของเราเองสำหรับผู้รับเหมาก่อสร้างไทยขนาดกลางถึงใหญ่ และกลุ่มโรงพยาบาลเอกชนไทย ตัวเลขทั้งหมดเป็นตัวอย่าง (ล้านบาท) ไม่ใช่ข้อมูลของบริษัทใด', False),
        ('Our own draft for a Thai general contractor and a Thai private hospital group. All figures are samples in THB million, not any company\'s data.', False),
        ('', False),
        ('วิธีอ่าน · How to read', True),
        ('1. แท็บผังบัญชีมีรหัส 6 หลัก: 1 สินทรัพย์ · 2 หนี้สิน · 3 ทุน · 4 รายได้ · 5 ต้นทุน · 6 ค่าใช้จ่าย · 7 ภาษีเงินได้', False),
        ('2. ยอดตัวอย่างเป็นงบทดลองก่อนปิดบัญชี: เดบิตเป็นบวก เครดิตเป็นลบ ผลรวมต้องเป็น 0', False),
        ('3. แท็บงบดึงยอดด้วย SUMIFS ตามคอลัมน์ "บรรทัดในงบ" แก้ยอดในผังบัญชีแล้วงบเปลี่ยนเอง และมีแถวตรวจว่าสินทรัพย์เท่ากับหนี้สินบวกทุน', False),
        ('4. คอลัมน์ Odoo account type ใช้ตั้งผังบัญชีใน Odoo ได้ตรง ๆ · คอลัมน์ capability โยงกับแผนที่ capability L1–L4 ของแต่ละธุรกิจ', False),
        ('', False),
        ('หลักออกแบบ · Design rules', True),
        ('• โครงการ หน่วยงาน สาขา แผนก และแพทย์ ไม่เปิดเป็นบัญชีแยก ให้ใช้มิติ (analytic / cost centre / WBS) แทน ผังบัญชีจึงสั้นและใช้ได้ทุกโครงการ', False),
        ('• ก่อสร้าง: รับรู้รายได้ตามความสำเร็จของงาน (TFRS 15) จึงมีสินทรัพย์และหนี้สินที่เกิดจากสัญญา เงินประกันผลงานแยกทั้งค้างรับและค้างจ่าย และประมาณการสัญญาที่คาดว่าขาดทุน', False),
        ('• โรงพยาบาล: แยกลูกหนี้ตามผู้จ่ายเงิน (ชำระเอง ประกัน องค์กร ประกันสังคม สปสช. ต่างชาติ) มีรายได้ผู้ป่วยในค้างรับ ค่าแพทย์ค้างจ่าย และส่วนลดตามสัญญาผู้จ่ายเงินหักจากรายได้', False),
        ('• ภาษีมูลค่าเพิ่ม: งานก่อสร้างเสีย VAT 7% · บริการรักษาพยาบาลของสถานพยาบาลได้รับยกเว้น VAT (ประมวลรัษฎากร ม.81) ภาษีซื้อส่วนใหญ่ของโรงพยาบาลจึงขอคืนไม่ได้ ควรให้ผู้สอบบัญชียืนยันการแยกสัดส่วน', False),
        ('• ภาษีเงินได้ตัวอย่างคิด 20% ของกำไรก่อนภาษีหลังหักส่วนแบ่งกำไรจากกิจการร่วมค้าหรือบริษัทร่วม · กำไรสะสมยกมาเป็นตัวเลขปิดงบทดลองให้สมดุล', False),
        ('', False),
        ('ยังไม่มี · Not included', True),
        ('งบกระแสเงินสดและงบการเปลี่ยนแปลงส่วนของผู้ถือหุ้น (ต้องมียอดปีก่อน) · หมายเหตุประกอบงบ เช่น หนังสือค้ำประกันที่ธนาคารออกให้ (ภาระนอกงบ) · ผังบัญชีนี้ยังไม่ได้ตรวจกับผู้สอบบัญชี', False),
    ]
    for t, b in lines:
        ws.append([t]); ws.cell(ws.max_row, 1).font = Font(bold=b, size=13 if b else 11)
        ws.cell(ws.max_row, 1).alignment = Alignment(wrap_text=True, vertical='top')
    ws.column_dimensions['A'].width = 120

wb = Workbook()
readme(wb)
con, ctax = finish(CON)
hos, htax = finish(HOS)
coa_sheet(wb, 'ผังบัญชี-ก่อสร้าง', con)
pl, bs = bs_pl(True); fs_sheet(wb, 'งบ-ก่อสร้าง', 'ผังบัญชี-ก่อสร้าง', pl, bs, True)
coa_sheet(wb, 'ผังบัญชี-โรงพยาบาล', hos)
pl, bs = bs_pl(False); fs_sheet(wb, 'งบ-โรงพยาบาล', 'ผังบัญชี-โรงพยาบาล', pl, bs, False)
wb.save(sys.argv[1])
# quick python-side check of balance sheet identity
for nm, rows in (('con', con), ('hos', hos)):
    lines = {}
    for r in rows: lines[r[3]] = lines.get(r[3], 0) + r[6]
    pl_np = -sum(v for k, v in lines.items() if k[0] in 'RCSFT')
    ta = sum(v for k, v in lines.items() if k[0] == 'A')
    tle = -sum(v for k, v in lines.items() if k[0] in 'LE') + pl_np
    print(nm, 'accounts', len(rows), 'NP', pl_np, 'TA', ta, 'TLE', tle, 'RE bf', [r[6] for r in rows if r[0] == '314100'][0], 'tax', [r[6] for r in rows if r[0] == '711100'][0])
