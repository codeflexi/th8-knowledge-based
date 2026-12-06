---
title: Banking capability heat map (ร่าง · ตัวอย่าง)
industry: Banking — ธนาคารพาณิชย์ไทยแบบครบวงจร
created: 2026-12-03
status: draft (ตัวอย่าง) — เป้าหมายและคะแนนทั้งหมดสมมติ ต้องให้ผู้บริหารยืนยัน
model: banking-heat-map.json (ตรวจและคำนวณด้วย capability-to-pilots/scripts/c2p.py)
tags: [#capability-map, #heat-map, #banking]
---

# Banking capability heat map

> ใช้กับ [banking-l1-l3.md](banking-l1-l3.md) (ใช้รหัสและชื่อ capability ชุดเดียวกัน) **เป้าหมาย คะแนน และผู้ยืนยันเป็น (ตัวอย่าง) ทั้งหมด** ใช้เพื่อดูวิธีคิดและเป็นจุดเริ่มคุยกับธนาคารจริง ห้ามนำไปอ้างเป็นคะแนนของธนาคารใด

## 1. เป้าหมายปีนี้ (ตัวอย่าง)
| ID | เป้าหมาย | ตัววัด |
|---|---|---|
| O1 | โตสินเชื่อ SME ผ่านช่องทางดิจิทัล | ยอดสินเชื่อ SME ใหม่ที่อนุมัติผ่านดิจิทัล · ต้องกำหนดเป้า |
| O2 | ลดความเสียหายจากบัญชีม้าและการหลอกโอนเงิน | มูลค่าความเสียหายจากการฉ้อโกงต่อเดือน · ต้องวัด baseline |
| O3 | คุมคุณภาพหนี้ | NPL ratio และสินเชื่อค้างชำระ 30 วันขึ้นไป · ต้องกำหนดเป้า |
| O4 | ลดต้นทุนการดำเนินงาน | cost-to-income ratio · ต้องกำหนดเป้า |

ใช้รหัส O เพื่อไม่ให้สับสนกับ capability กลุ่ม G

## 2. เกณฑ์ให้คะแนน
- **Maturity (current, target):** 1 ทำตามคน · 2 ทำซ้ำได้บางที่ ส่วนใหญ่ทำมือ · 3 มีมาตรฐานทั้งองค์กร · 4 มี KPI จัดการข้อยกเว้น อัตโนมัติบางส่วน · 5 ปรับจากข้อมูล อัตโนมัติเป็นส่วนใหญ่
- **Importance:** ให้คะแนนเทียบกับเป้าหมายปีนี้ ไม่ใช่ความสำคัญทั่วไป · 5 ถ้าไม่มีเป้าหมายล้ม · 4 ทำให้เป้าหมายช้าหรือแพงมาก · 3 เห็นผลชัด · 2 เล็กน้อย · 1 แทบไม่เกี่ยว
- **Zone:** Invest First = importance ≥ 4 และ current ≤ 3 · Strength-Maintain = ≥ 4 และ ≥ 4 · Watch = ≤ 3 และ ≥ 4 · Monitor = ≤ 3 และ ≤ 3
- **Gap score** = (target − current) × importance · High ≥ 10 · Medium 5–9 · Low ≤ 4
- **Shared VS:** จำนวน value stream ที่ใช้ capability นั้น (จาก 5 stream ในข้อ 5)

## 3. ภาพรวมตาม zone
| | current ≤ 3 | current ≥ 4 |
|---|---|---|
| **importance ≥ 4** | **Invest First** · G2 · D1 · I1 (ฐาน) · B1 · D4 · D5 · I2 · A3 · G3 · G1 · I3 · I4 | **Strength-Maintain** · B3 · E1 · C1 |
| **importance ≤ 3** | **Monitor** · H3 · B4 · B5 · D2 · D3 · A1 · A2 · B2 · H1 · H2 · I5 · A4 · C2 · D6 · E3 · E4 · F3 · G5 | **Watch** · E2 · G4 · C3 · F1 · F2 |

## 4. Heat map (เรียงตาม gap score)
คะแนนทุกแถวเป็น (ตัวอย่าง) · ผู้ยืนยันเป็นตำแหน่ง ไม่ใช่ชื่อคน

| Capability | Imp | Cur | Tgt | Gap | ระดับ | Zone | Shared VS | เป้าหมาย | ผู้ยืนยัน |
|---|---|---|---|---|---|---|---|---|---|
| G2 Financial Crime Management | 5 | 2 | 5 | 15 | High | Invest First | 3 | O2 | หัวหน้าป้องกันทุจริต |
| D1 Loan Origination | 5 | 2 | 5 | 15 | High | Invest First | 1 | O1 O3 | หัวหน้าสินเชื่อ SME |
| I1 Data Management & Governance | 5 | 2 | 4 | 10 | High | Invest First (ฐาน) | 2 | O1 O2 O3 | CDO |
| B1 Customer Onboarding & KYC | 5 | 3 | 5 | 10 | High | Invest First | 1 | O1 O2 | หัวหน้าปฏิบัติการ |
| D4 Collections & Recovery | 5 | 2 | 4 | 10 | High | Invest First | 1 | O3 | หัวหน้าติดตามหนี้ |
| D5 Credit Portfolio Management | 5 | 3 | 5 | 10 | High | Invest First | 1 | O3 | CRO |
| I2 Analytics & AI Management | 4 | 2 | 4 | 8 | Medium | Invest First | 3 | O1 O2 O3 | CDO |
| A3 Customer & Market Insight | 4 | 2 | 4 | 8 | Medium | Invest First | 1 | O1 | หัวหน้าการตลาด |
| H3 Workforce Management | 3 | 2 | 4 | 6 | Medium | Monitor | 0 | O4 | CHRO |
| B3 Channel Management | 4 | 4 | 5 | 4 | Low | Strength-Maintain | 4 | O1 O4 | หัวหน้าช่องทาง |
| E1 Domestic Payment Processing | 4 | 4 | 5 | 4 | Low | Strength-Maintain | 1 | O2 O4 | หัวหน้าธุรกิจชำระเงิน |
| G3 Regulatory Compliance | 4 | 3 | 4 | 4 | Low | Invest First | 1 | O2 | CCO |
| G1 Enterprise Risk Management | 4 | 3 | 4 | 4 | Low | Invest First | 0 | O3 | CRO |
| I3 Technology Service Management | 4 | 3 | 4 | 4 | Low | Invest First | 0 | O4 | CIO |
| I4 Cyber & Information Security | 4 | 3 | 4 | 4 | Low | Invest First | 0 | O2 | CISO |
| B4 Customer Service & Complaints | 3 | 3 | 4 | 3 | Low | Monitor | 1 | O2 | หัวหน้าบริการลูกค้า |
| B5 Sales Management | 3 | 3 | 4 | 3 | Low | Monitor | 1 | O1 | หัวหน้าธุรกิจ SME |
| D2 Collateral Management | 3 | 3 | 4 | 3 | Low | Monitor | 1 | O1 | หัวหน้าสินเชื่อ SME |
| D3 Loan Servicing | 3 | 3 | 4 | 3 | Low | Monitor | 1 | O4 | หัวหน้าปฏิบัติการ |
| A1 Strategy & Business Planning | 3 | 3 | 4 | 3 | Low | Monitor | 0 | O4 | CEO office |
| A2 Product & Proposition Management | 3 | 3 | 4 | 3 | Low | Monitor | 0 | O1 | หัวหน้าผลิตภัณฑ์ |
| B2 Customer Relationship Management | 3 | 3 | 4 | 3 | Low | Monitor | 0 | O1 | หัวหน้าธุรกิจ SME |
| H1 Finance & Accounting | 3 | 3 | 4 | 3 | Low | Monitor | 0 | O4 | CFO |
| H2 Procurement & Third-party Management | 3 | 2 | 3 | 3 | Low | Monitor | 0 | O4 | CFO |
| I5 Business Continuity & Resilience | 3 | 3 | 4 | 3 | Low | Monitor | 0 | – | CRO |
| C1 Deposit Account Management | 4 | 4 | 4 | 0 | Low | Strength-Maintain | 1 | O2 | หัวหน้าปฏิบัติการ |
| E2 Clearing & Settlement | 2 | 4 | 4 | 0 | Low | Watch | 1 | O4 | หัวหน้าปฏิบัติการ |
| G4 Regulatory & Risk Reporting | 3 | 4 | 4 | 0 | Low | Watch | 1 | O3 | CRO |
| C3 Card Management | 2 | 4 | 4 | 0 | Low | Watch | 0 | – | หัวหน้าธุรกิจบัตร |
| F1 Treasury & Balance Sheet Management | 2 | 4 | 4 | 0 | Low | Watch | 0 | – | CFO |
| F2 Trading & Markets | 1 | 4 | 4 | 0 | Low | Watch | 0 | – | หัวหน้าตลาดเงิน |
| A4 Brand & Marketing | 2 | 3 | 3 | 0 | Low | Monitor | 0 | – | หัวหน้าการตลาด |
| C2 Corporate Cash Management | 2 | 3 | 3 | 0 | Low | Monitor | 0 | – | หัวหน้าธุรกิจองค์กร |
| D6 Trade Finance | 2 | 3 | 3 | 0 | Low | Monitor | 0 | – | หัวหน้าธุรกิจองค์กร |
| E3 Cross-border Payments | 2 | 3 | 3 | 0 | Low | Monitor | 0 | – | หัวหน้าธุรกิจชำระเงิน |
| E4 Merchant Acquiring | 2 | 3 | 3 | 0 | Low | Monitor | 0 | – | หัวหน้าธุรกิจชำระเงิน |
| F3 Wealth & Investment Services | 2 | 3 | 3 | 0 | Low | Monitor | 0 | – | หัวหน้าธุรกิจ wealth |
| G5 Internal Audit & Assurance | 2 | 3 | 3 | 0 | Low | Monitor | 0 | – | หัวหน้าตรวจสอบภายใน |

11 capability ที่ไม่ผูกกับเป้าหมายปีนี้ (–) ยังให้คะแนนไว้ เพื่อให้เห็นว่าไม่ได้ถูกลืม แต่ไม่ใช่จุดลงทุนรอบนี้

## 5. Value stream ที่ผ่านจุด Invest First มากที่สุด
| Value stream | Invest First ที่ผ่าน | จำนวน | เป้าหมาย |
|---|---|---|---|
| VS2 ขอสินเชื่อถึงรับเงิน (SME) | A3 · D1 · I1 · I2 | 4 | O1 O3 |
| VS1 เปิดบัญชี | B1 · G2 · I1 | 3 | O1 O2 |
| VS4 ติดตามหนี้ | D4 · D5 · I2 | 3 | O3 |
| VS3 ชำระเงิน | G2 · I2 | 2 | O2 O4 |
| VS5 ร้องเรียนถึงปิดเรื่อง | G2 · G3 | 2 | O2 |

## 6. อ่านผลอย่างไร
1. **จุดลงทุนอันดับต้น (ตัวอย่าง):** G2 Financial Crime Management และ D1 Loan Origination (gap 15 เท่ากัน) ตามด้วย B1, D4, D5 (gap 10) · G2 ขึ้นก่อนเพราะใช้ร่วม 3 value stream
2. **ฐานที่ทุก pilot ใช้ร่วม:** I1 Data Management & Governance (gap 10) ไม่ยกเป็น pilot เดี่ยว ให้แต่ละ pilot สร้างข้อมูลเฉพาะส่วนที่ตัวเองใช้ I2 Analytics & AI Management ก็ทำหน้าที่คล้ายกัน เพราะผ่าน 3 stream
3. **Stream หลัก:** VS2 ขอสินเชื่อ SME ผ่านจุด Invest First มากที่สุด (4) และผูกกับ O1 กับ O3 โดยตรง
4. **สัญญาณที่ไม่ตรงกัน:** gap สูงสุดคือ G2 แต่ G2 ไม่อยู่ใน VS2 ถ้าผู้บริหารให้น้ำหนัก O2 (ความเสียหายจากบัญชีม้า) มากกว่า O1 ควรเลือก VS1 เปิดบัญชี เป็น stream หลักแทน เพราะได้ทั้ง B1 และ G2 ในที่เดียว ตัดสินใจจากว่าเป้าหมายไหนสำคัญกว่าในปีนี้ ไม่ใช่จากตัวเลข gap
5. **Invest First ที่ gap ต่ำ** (G1, G3, I3, I4: gap 4) อยู่ในโซนนี้เพราะสำคัญและยังอยู่ระดับ 3 แต่เป้าห่างเพียง 1 ขั้น ดูแลในงานปกติได้ ไม่ต้องตั้งโครงการแยก

## 7. ต้องยืนยันก่อนใช้จริง
- เป้าหมาย O1–O4 และตัววัดของธนาคารจริง (จากแผนกลยุทธ์หรือรายงานประจำปี)
- คะแนนแต่ละแถวกับผู้ยืนยันตามตำแหน่ง ถ้าผู้ประเมินสองคนให้ต่างกันเกิน 1 คะแนน ให้จดทั้งสองค่าแล้วคุยกับเจ้าของ capability
- รายการ stage ของ value stream ในข้อ 5 เป็นแบบย่อ ต้องตรวจกับกระบวนการจริง

## ถัดไป
- เลือก VS1 เปิดบัญชีเป็น stream หลักแล้ว (2026-12-03) · ทางแก้ L3 และ pilot อยู่ที่ [banking-vs1-pilots.md](banking-vs1-pilots.md)
- ร่าง pilot 1–3 ตัวด้วย capability-to-pilots ขั้น 4–6 เช่น ตรวจจับบัญชีม้าตอนเปิดบัญชี (B1 + G2) หรือพิจารณาสินเชื่อ SME จากข้อมูลบัญชี (D1 + I2)
- ทุกรอบไตรมาส นำผล pilot กลับมาปรับคะแนนในตารางนี้
