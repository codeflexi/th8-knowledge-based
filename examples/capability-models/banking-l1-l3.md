---
title: Banking capability model L1 → L2 → L3 (ร่าง · ตัวอย่าง)
industry: Banking — ธนาคารพาณิชย์ไทยแบบครบวงจร (ลูกค้ารายย่อย · SME · องค์กร)
created: 2026-12-03
status: draft (ตัวอย่าง) — ยังไม่ได้ยืนยันกับธนาคารจริง
tags: [#capability-map, #banking, #enterprise-architecture]
---

# Banking capability model — L1 → L2 → L3

> **ร่างตัวอย่าง** สำหรับเริ่มทำ capability map ของธนาคารพาณิชย์ไทย ร่างเองจากโครงเริ่มต้นใน skill capability-to-pilots และความรู้สาธารณะ ใช้ BIAN เป็นกรอบเทียบ ไม่ได้คัดลอกโมเดลที่มีขาย ทุกแถวเป็น **(ตัวอย่าง)** จนกว่าธนาคารจะยืนยัน

**ขอบเขต:** ธนาคารพาณิชย์แบบครบวงจร ไม่รวมบริษัทลูก (ประกัน บลจ. หลักทรัพย์) ยกเว้นงานที่ธนาคารขายแทน
**กติกาการตั้งชื่อ:** ชื่อ capability เป็นคำนามของ "ความสามารถ" ไม่ใช่ชื่อฝ่ายหรือชื่อระบบ · L1 มี 9 กลุ่ม · L2 รวม 38 · L3 ประมาณ 4 ต่อ L2
**รหัส:** ตัวอักษร L1 (A–I) · ตัวเลข L2 (A1) · จุด L3 (A1.1) ใช้รหัสเดิมตลอดเมื่อนำไปทำ heat map หรือ pilot

## L1 ภาพรวม
| L1 | Capability | ชื่อไทย | ประเภท | L2 |
|---|---|---|---|---|
| A | Strategy & Proposition | กลยุทธ์และข้อเสนอ | Strategic | 4 |
| B | Customer & Channel Management | ลูกค้าและช่องทาง | Core | 5 |
| C | Deposits, Accounts & Cards | เงินฝาก บัญชี และบัตร | Core | 3 |
| D | Lending & Credit | สินเชื่อ | Core | 6 |
| E | Payments & Transaction Services | การชำระเงินและธุรกรรม | Core | 4 |
| F | Treasury, Markets & Wealth | บริหารเงิน ตลาดเงิน และความมั่งคั่ง | Core | 3 |
| G | Risk, Compliance & Financial Crime | ความเสี่ยง กำกับ และอาชญากรรมทางการเงิน | Core (ควบคุม) | 5 |
| H | Enterprise Support | งานสนับสนุนองค์กร | Enabling | 3 |
| I | Data, Technology & Resilience | ข้อมูล เทคโนโลยี และความต่อเนื่อง | Enabling | 5 |

---

## A · Strategy & Proposition — กลยุทธ์และข้อเสนอ
| L2 | Capability | ชื่อไทย | L3 |
|---|---|---|---|
| A1 | Strategy & Business Planning | วางกลยุทธ์และแผนธุรกิจ | A1.1 Corporate strategy formulation · A1.2 Annual plan & target setting · A1.3 Partnership & M&A management · A1.4 Transformation portfolio management |
| A2 | Product & Proposition Management | บริหารผลิตภัณฑ์และข้อเสนอ | A2.1 Product design · A2.2 Product approval & governance · A2.3 Pricing & fee setting · A2.4 Product performance review & retirement |
| A3 | Customer & Market Insight | เข้าใจลูกค้าและตลาด | A3.1 Customer segmentation · A3.2 Customer analytics & propensity · A3.3 Market & competitor monitoring · A3.4 Customer feedback analysis |
| A4 | Brand & Marketing | แบรนด์และการตลาด | A4.1 Brand management · A4.2 Campaign management · A4.3 Loyalty & rewards management · A4.4 Marketing content review (fair disclosure) |

## B · Customer & Channel Management — ลูกค้าและช่องทาง
| L2 | Capability | ชื่อไทย | L3 |
|---|---|---|---|
| B1 | Customer Onboarding & KYC | รับลูกค้าใหม่และรู้จักลูกค้า | B1.1 Identity verification (e-KYC, เช่น NDID) · B1.2 Customer due diligence (CDD/EDD) · B1.3 Customer risk rating · B1.4 Periodic KYC review |
| B2 | Customer Relationship Management | บริหารความสัมพันธ์ลูกค้า | B2.1 Customer profile (single view) · B2.2 Relationship manager portfolio · B2.3 Needs-based advice · B2.4 Consent & preference management (PDPA) |
| B3 | Channel Management | บริหารช่องทาง | B3.1 Branch network management · B3.2 Digital banking (mobile, internet) · B3.3 Contact centre management · B3.4 ATM/CDM network · B3.5 Banking agent & partner channels |
| B4 | Customer Service & Complaints | บริการและเรื่องร้องเรียน | B4.1 Service request handling · B4.2 Complaint management & escalation · B4.3 Dispute & chargeback handling · B4.4 Customer notification |
| B5 | Sales Management | บริหารการขาย | B5.1 Lead & opportunity management · B5.2 Next best offer · B5.3 Sales performance & incentive · B5.4 Market conduct monitoring (ขายอย่างเป็นธรรม) |

## C · Deposits, Accounts & Cards — เงินฝาก บัญชี และบัตร
| L2 | Capability | ชื่อไทย | L3 |
|---|---|---|---|
| C1 | Deposit Account Management | บริหารบัญชีเงินฝาก | C1.1 Account opening & maintenance · C1.2 Interest calculation & accrual · C1.3 Dormant & unclaimed account handling · C1.4 Account closure · C1.5 Statement & certificate issuance |
| C2 | Corporate Cash Management | บริหารเงินสดสำหรับลูกค้าธุรกิจ | C2.1 Liquidity pooling & sweeping · C2.2 Collection services (virtual account) · C2.3 Payroll & bulk disbursement · C2.4 Cash logistics |
| C3 | Card Management | บริหารบัตร | C3.1 Card issuance & lifecycle · C3.2 Card authorization · C3.3 Credit limit management · C3.4 Card rewards · C3.5 Card billing & statement |

## D · Lending & Credit — สินเชื่อ
| L2 | Capability | ชื่อไทย | L3 |
|---|---|---|---|
| D1 | Loan Origination | ขอและพิจารณาสินเชื่อ | D1.1 Application capture · D1.2 Credit bureau & income verification (เช่น NCB) · D1.3 Credit scoring & assessment · D1.4 Credit decision & approval authority · D1.5 Offer & loan documentation |
| D2 | Collateral Management | บริหารหลักประกัน | D2.1 Collateral appraisal · D2.2 Collateral registration (จดจำนอง) · D2.3 Collateral monitoring & revaluation · D2.4 Collateral insurance tracking |
| D3 | Loan Servicing | บริการหลังอนุมัติสินเชื่อ | D3.1 Disbursement · D3.2 Repayment scheduling & billing · D3.3 Rate & term change · D3.4 Early settlement & payoff |
| D4 | Collections & Recovery | ติดตามหนี้และฟื้นฟู | D4.1 Early delinquency management · D4.2 Debt restructuring · D4.3 Legal recovery · D4.4 NPL disposal |
| D5 | Credit Portfolio Management | บริหารพอร์ตสินเชื่อ | D5.1 Limit & exposure management · D5.2 Early warning monitoring · D5.3 Expected credit loss provisioning (TFRS 9) · D5.4 Concentration management |
| D6 | Trade Finance | สินเชื่อเพื่อการค้า | D6.1 Letter of credit · D6.2 Bank guarantee · D6.3 Documentary collection · D6.4 Trade loan & supply chain finance |

## E · Payments & Transaction Services — การชำระเงินและธุรกรรม
| L2 | Capability | ชื่อไทย | L3 |
|---|---|---|---|
| E1 | Domestic Payment Processing | ชำระเงินในประเทศ | E1.1 Real-time transfer (เช่น PromptPay) · E1.2 Bulk & batch payment · E1.3 Bill payment · E1.4 Standing order & direct debit |
| E2 | Clearing & Settlement | หักบัญชีและชำระดุล | E2.1 Interbank clearing · E2.2 High-value settlement (เช่น BAHTNET) · E2.3 Nostro/vostro reconciliation · E2.4 Payment exception handling |
| E3 | Cross-border Payments | ชำระเงินระหว่างประเทศ | E3.1 Outward & inward remittance · E3.2 FX conversion for payment · E3.3 Cross-border QR payment · E3.4 Correspondent banking management |
| E4 | Merchant Acquiring | รับชำระเงินให้ร้านค้า | E4.1 Merchant onboarding · E4.2 Acceptance (QR, EDC, e-commerce) · E4.3 Merchant settlement · E4.4 Merchant risk monitoring |

## F · Treasury, Markets & Wealth — บริหารเงิน ตลาดเงิน และความมั่งคั่ง
| L2 | Capability | ชื่อไทย | L3 |
|---|---|---|---|
| F1 | Treasury & Balance Sheet Management | บริหารเงินและงบดุล (ALM) | F1.1 Liquidity management (LCR, NSFR) · F1.2 Funding management · F1.3 Interest rate risk in banking book · F1.4 Funds transfer pricing |
| F2 | Trading & Markets | ค้าเงินและตลาดทุน | F2.1 FX dealing · F2.2 Fixed income trading · F2.3 Derivatives hedging for clients · F2.4 Trading limit control |
| F3 | Wealth & Investment Services | บริหารความมั่งคั่งและการลงทุน | F3.1 Investment advice & suitability · F3.2 Mutual fund distribution · F3.3 Bancassurance distribution · F3.4 Custody services |

## G · Risk, Compliance & Financial Crime — ความเสี่ยง กำกับ และอาชญากรรมทางการเงิน
| L2 | Capability | ชื่อไทย | L3 |
|---|---|---|---|
| G1 | Enterprise Risk Management | บริหารความเสี่ยงองค์กร | G1.1 Risk appetite setting · G1.2 Credit risk modelling · G1.3 Market risk measurement · G1.4 Operational risk (RCSA, loss events) |
| G2 | Financial Crime Management | ป้องกันอาชญากรรมทางการเงิน | G2.1 AML transaction monitoring · G2.2 Sanctions screening · G2.3 Fraud & mule account detection · G2.4 Case investigation & suspicious transaction reporting (เช่น ส่ง ปปง.) |
| G3 | Regulatory Compliance | กำกับดูแลให้เป็นไปตามกฎ | G3.1 Regulatory change management · G3.2 Compliance testing · G3.3 Data privacy compliance (PDPA) · G3.4 Responsible lending & market conduct |
| G4 | Regulatory & Risk Reporting | รายงานทางการและความเสี่ยง | G4.1 Regulatory data submission (ธปท.) · G4.2 Capital adequacy calculation (Basel III) · G4.3 Stress testing · G4.4 Public risk disclosure (Pillar 3) |
| G5 | Internal Audit & Assurance | ตรวจสอบภายใน | G5.1 Audit planning · G5.2 Audit execution · G5.3 Issue & remediation tracking · G5.4 Board & committee reporting |

## H · Enterprise Support — งานสนับสนุนองค์กร
| L2 | Capability | ชื่อไทย | L3 |
|---|---|---|---|
| H1 | Finance & Accounting | การเงินและบัญชี | H1.1 General ledger & close · H1.2 Profitability & management accounting · H1.3 Tax management · H1.4 Financial reporting (TFRS) |
| H2 | Procurement & Third-party Management | จัดซื้อและบริหารผู้ให้บริการภายนอก | H2.1 Sourcing & purchasing · H2.2 Contract management · H2.3 Outsourcing & third-party risk · H2.4 Facilities & property management |
| H3 | Workforce Management | บริหารบุคลากร | H3.1 Workforce planning · H3.2 Licence & qualification tracking (เช่น ผู้แนะนำการลงทุน) · H3.3 Performance & reward · H3.4 Learning & capability building |

## I · Data, Technology & Resilience — ข้อมูล เทคโนโลยี และความต่อเนื่อง
| L2 | Capability | ชื่อไทย | L3 |
|---|---|---|---|
| I1 | Data Management & Governance | บริหารและกำกับข้อมูล | I1.1 Master data (customer, product) · I1.2 Data quality management · I1.3 Data catalogue & lineage · I1.4 Data access & privacy control |
| I2 | Analytics & AI Management | วิเคราะห์ข้อมูลและกำกับ AI | I2.1 Model development · I2.2 Model risk validation · I2.3 AI use-case governance · I2.4 Model monitoring (MLOps) |
| I3 | Technology Service Management | บริหารบริการเทคโนโลยี | I3.1 Core banking operations · I3.2 Incident & problem management · I3.3 Change & release management · I3.4 Capacity & performance management |
| I4 | Cyber & Information Security | ความมั่นคงปลอดภัยไซเบอร์ | I4.1 Identity & access management · I4.2 Security monitoring (SOC) · I4.3 Vulnerability management · I4.4 Threat intelligence |
| I5 | Business Continuity & Resilience | ความต่อเนื่องทางธุรกิจ | I5.1 Business continuity planning · I5.2 Disaster recovery · I5.3 Crisis management · I5.4 Resilience testing |

---

## ใช้ต่ออย่างไร
- **Heat map:** ร่างแล้วที่ [banking-heat-map.md](banking-heat-map.md) (โมเดล [banking-heat-map.json](banking-heat-map.json)) · pilot ของ VS1 เปิดบัญชีที่ [banking-vs1-pilots.md](banking-vs1-pilots.md) · เป้าหมายและคะแนนทั้งหมดเป็น (ตัวอย่าง) จนผู้บริหารยืนยัน
- **Cards ละเอียด + mapping กับ Thought Machine:** [banking-cards-thought-machine.md](banking-cards-thought-machine.md)
- **Value stream ที่มักใช้กับโมเดลนี้:** เปิดบัญชี (B1 → C1) · ขอสินเชื่อถึงรับเงิน (D1 → D2 → D3) · ชำระเงิน (E1 → E2) · ติดตามหนี้ (D4 → D5) · ร้องเรียนถึงปิดเรื่อง (B4 → G3)
- **L3 เต็มชุด** ใช้เฉพาะ L2 ที่อยู่ในช่วงคอขวดของ value stream ที่เลือก ไม่ต้องให้คะแนนครบทุกข้อ
- **Capability ฐานที่ทุก pilot ใช้ร่วม:** I1 Data Management & Governance และ I3 Technology Service Management ให้ถือเป็นฐาน ไม่ต้องยกเป็น pilot แยก

## ต้องยืนยันกับธนาคาร
1. ธนาคารมีบัตรเครดิตและ merchant acquiring เองไหม หรืออยู่ในบริษัทลูก (C3, E4)
2. Wealth และ bancassurance เป็นงานขายแทน หรือมีหน่วยธุรกิจของตัวเอง (F3)
3. Trade finance และ cash management แยกเป็นสายธุรกิจองค์กรไหม (C2, D6)
4. ชื่อ capability ที่ธนาคารใช้อยู่แล้ว เพื่อใช้ชื่อเดียวกัน ไม่ตั้งใหม่

## แหล่งและกรอบที่ใช้เทียบ
- โครงเริ่มต้นสำหรับธนาคารใน skill capability-to-pilots (`references/capability-starters.md`)
- BIAN Service Landscape: กรอบอ้างอิงงานธนาคาร จัดเป็น business area → business domain → service domain · [bian.org](https://bian.org/deliverables/service-landscape/) · ฉบับล่าสุดที่พบคือ v14 ([release notes](https://bian.org/wp-content/uploads/2026/02/BIAN-v14.0-Release-Notes-v1.0_-Final-Version.pdf)) · ร่างนี้ไม่ได้ map ราย service domain
- ชื่อระบบและหน่วยงานไทยในวงเล็บ (PromptPay, BAHTNET, NCB, NDID, ปปง., ธปท., TFRS 9) ใส่ไว้เป็นตัวอย่างบริบท ยังไม่ได้ตรวจรายละเอียดกติกาล่าสุด
- ดัชนีโมเดลตามอุตสาหกรรม (อ้างอิงส่วนตัว): `private/industry-capability-models-replica.html`
