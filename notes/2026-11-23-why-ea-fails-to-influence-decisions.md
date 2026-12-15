---
title: ทำไม EA ไม่มีอิทธิพลต่อการตัดสินใจทางธุรกิจ — 6 จุดที่สายโซ่ขาด และวิธีต่อกลับ
source: "Why Enterprise Architecture Fails to Influence Business Decisions — And How to Fix It with a Strategy-Aligned, Value-Driven Enterprise Architecture" (infographic 12 ส่วน) และโพสต์ LinkedIn (ผู้เขียนไม่ระบุ น่าจะเป็นผู้เขียนเดียวกับภาพ EA–CEO/CIO/CFO เพราะใช้รูปแบบเดียวกัน)
source_date: unknown
captured: 2026-11-23
type: infographic
tags: [#enterprise-architecture, #EA-operating-model, #technology-economics]
related: [[2026-11-23-ea-function-influences-ceo-cio-cfo]], [[2026-11-11-ea-stop-enforcing-start-influencing]], [[2026-11-13-finops-financial-value-realization]], [[2026-11-13-strategy-to-capability-map]], [[2026-11-13-application-portfolio-assessment-7r]], [[2026-11-23-board-questions-architecture-spectrum]], [[2026-12-08-ea-capability-orbit]]
---

# ทำไม EA ไม่มีอิทธิพลต่อการตัดสินใจทางธุรกิจ — 6 จุดที่สายโซ่ขาด และวิธีต่อกลับ

**Infographic:** [why-ea-fails-to-influence-decisions.html](../assets/why-ea-fails-to-influence-decisions.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

**Replica:** [why-ea-fails-to-influence-decisions-replica.html](../assets/why-ea-fails-to-influence-decisions-replica.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

<!-- ═══ ชั้น 1: สรุปหน้าเดียว ═══ -->
## สรุปหน้าเดียว
**แก่นในประโยคเดียว:** EA ไม่มีอิทธิพลเพราะสายโซ่ที่ควรต่อกันขาดเป็นช่วง ๆ ได้แก่
- กลยุทธ์ไม่ถูกแปลเป็นสถาปัตยกรรม
- สถาปัตยกรรมไม่ผูกกับ business case
- governance ทำให้ช้า
- ไม่มีใครเป็นเจ้าของร่วม
- แผนไม่กลายเป็นผลที่วัดได้

ทางแก้คือต่อสายโซ่ตั้งแต่กลยุทธ์ไปจนถึงผลลัพธ์ และวัดผลด้วย baseline ที่ฝ่ายการเงินอนุมัติ

**ภาพเปรียบ:** เหมือนระบบประปาในตึกที่เจ้าของบอกว่าจะเปิดชั้นใหม่ แต่ช่างไม่ได้รับแบบ ท่อบางช่วงต่อไม่ถึงกัน และไม่มีมิเตอร์วัดว่าน้ำไปถึงจริงไหม ช่างทำงานหนักแค่ไหน น้ำก็ไม่ถึงก๊อก EA ที่ทำเอกสารสวยแต่ท่อไม่ต่อกันก็เป็นแบบเดียวกัน

**จำ 3 ข้อ**
1. **6 จุดที่ EA เสียอิทธิพล:**
   - **ไม่ผูกกับกลยุทธ์:** roadmap ไม่ได้ผูกกับ OKR
   - **ไม่ผูกกับการเงิน:** ไม่มี TCO, ROI หรือผลต่อ EBITDA
   - **พอร์ตซับซ้อน:** แอปซ้ำซ้อน
   - **governance ช้า:** ทำให้ทุกอย่างรอ
   - **ไม่มีเจ้าของร่วม:** ธุรกิจ การเงิน และเทคโนโลยีต่างคนต่างทำ
   - **ลงมือไม่เกิด:** target architecture ไม่กลายเป็นผลที่วัดได้
2. **ต่อสายโซ่ให้ครบ:** กลยุทธ์ (จะแข่งที่ไหน) → เป้าหมายธุรกิจ → architecture strategy → การลงมือ → ผลลัพธ์ทางธุรกิจ (รายได้ margin EBITDA resilience) โดยมี EA operating model และ "architecture intelligence" อยู่ตรงกลาง
3. **ตัดสินด้วยข้อมูลจริง ไม่ใช่เอกสาร:**
   - ทุกการลงทุนต้องมี business case ที่อนุมัติแล้ว
   - จัดลำดับ modernization ด้วยมูลค่า ความเสี่ยง และผลกระทบ
   - ผูก EA กับ PPM, FinOps/TBM และ transformation governance
   - ติดตามประโยชน์ด้วย baseline ที่ฝ่ายการเงินอนุมัติ

**คำช่วยจำ:** "กลยุทธ์ · เงิน · พอร์ต · ความเร็ว · เจ้าของ · ผลลัพธ์" (6 จุดที่ขาด)

**ภาพรวมเป็นขั้นตอน:** ผูก roadmap กับ OKR → ทุกโครงการมี business case → ทำแผนที่การพึ่งพากันของระบบ (dependency) และต้นทุนแบบ real-time → จัดลำดับด้วยมูลค่าและความเสี่ยง → ARB ตัดสินเร็วด้วยเกณฑ์ชัด → value realization office ติดตามผลกับฝ่ายการเงิน

**Think on Your Feet (60–90 วินาที)** — โครง: Problem → Cause → Solution
> หลายองค์กรลงทุนกับ EA มาก แต่เวลาตัดสินใจลงทุนเทคโนโลยี ผู้บริหารก็ยังไม่เห็นต้นทุน ความเสี่ยง และผลตอบแทนชัด ๆ
>
> สาเหตุคือ EA ถูกมองเป็นทีมทำเอกสารกับคุมมาตรฐาน และสายโซ่ขาดเป็นช่วง roadmap ไม่ผูกกับ OKR การตัดสินใจไม่มี TCO หรือ ROI การอนุมัติแบบช้า และไม่มีใครเป็นเจ้าของผลลัพธ์ร่วมกัน เหมือนท่อประปาที่ต่อไม่ถึงก๊อก
>
> ทางแก้คือต่อท่อให้ครบ ทุกการลงทุนต้องมี business case ทำแผนที่ว่าระบบไหนพึ่งระบบไหน และใช้ baseline ที่ฝ่ายการเงินอนุมัติวัดผล
>
> EA ของคุณมีอิทธิพลต่อการจัดสรรงบ หรือยังผลิตแค่เอกสารสถาปัตยกรรมอยู่ครับ

**ทำพรุ่งนี้ได้เลย:** หยิบ architecture decision 5 เรื่องล่าสุดมาไล่ดูทีละเรื่องว่าขาดตรงไหนใน 6 จุด
- ผูกกับ OKR ไหม
- มี TCO หรือ ROI ไหม
- ใช้เวลาอนุมัติกี่วัน
- ใครเป็นเจ้าของผล
- วัดผลได้หรือยัง

จุดที่ขาดบ่อยที่สุดคือจุดเริ่มแก้

**⚠️ ข้อควรระวัง**
- ตัวเลขทั้งหมดเป็นสถานการณ์สมมติตาม disclaimer และบางตัวไม่ตรงกันเอง เช่น time-to-market 12 → 6–8 สัปดาห์ คือเร็วขึ้น 33–50% ไม่ใช่ 40–60%
- ผลกระทบในส่วน "Impact of misaligned EA (typical)" ไม่มีแหล่งอ้างอิง เช่น ต้นทุนสูงขึ้น 10–20% และแอปซ้ำ 20–40% อย่ายกไปอ้างเป็นค่าทั่วไป

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## ต้นฉบับพูดว่า vs ตีความ
**ตอบคำถาม:** ทำไม EA ไม่มีอิทธิพลต่อการตัดสินใจทางธุรกิจ และต้องแก้อะไร
**ทำไมตอนนี้:** งบเทคโนโลยีถูกตั้งคำถามเรื่องผลตอบแทนมากขึ้น และพอร์ตแอปที่บวมขึ้นเรื่อย ๆ ทำให้ต้นทุนสูง

| ต้นฉบับพูดว่า | เราตีความว่า |
|---|---|
| EA ถูกมองเป็นงานเอกสารและ governance ไม่ใช่ผู้ช่วยขับเคลื่อนธุรกิจ | อาการคือ EA ถูกเรียกหลังตัดสินใจแล้ว ไม่ใช่ก่อน |
| 6 จุดขาด: strategy, financial, portfolio, governance delay, ownership, execution | 2 จุดแรกเป็นเรื่องภาษา (ไม่พูดเรื่อง OKR และเงิน) อีก 4 จุดเป็นเรื่องกลไก (อนุมัติช้า ไม่มีเจ้าของ ไม่วัดผล) (อนุมาน) |
| สายโซ่ strategy → objectives → architecture strategy → execution → outcomes | เป็นแนวคิดเดียวกับ strategy-to-capability map แต่เพิ่มปลายทางที่เป็นตัวเลขการเงิน |
| Architecture intelligence: portfolio insight, dependency &amp; impact, scenario, AI recommendation, cost &amp; value analytics, risk, investment prioritization | EA ต้องมีข้อมูลสดของพอร์ต ไม่ใช่แค่แผนภาพ จึงจะตอบคำถาม "ถ้าเปลี่ยน X จะกระทบอะไร เท่าไร" ได้ทันที |
| Governance: steering committee, ARB, architecture decision framework, ผูกกับ PPM/TBM, VRO, RACI | ข้อใหม่เมื่อเทียบกับภาพก่อนหน้า คือ decision framework ที่มีเกณฑ์ชัด (value, cost, risk, speed, compliance) ซึ่งช่วยแก้ปัญหา governance ช้า |
| use case 6 เรื่อง พร้อมเงินลงทุนและผลที่คาด | ใช้เป็นรายการตั้งต้นได้ แต่ผลรวมของแต่ละเรื่องไม่ถึงเป้ารวมที่อ้าง (ดูตรวจเลข) |

## หลักการสำคัญ
1. **ไม่มี business case ไม่มีงบ:** สถาปัตยกรรมทุกชิ้นต้องตอบได้ว่าคุ้มอย่างไร
2. **governance ต้องเร็วและมีเกณฑ์:** ถ้า ARB ทำให้ช้า ธุรกิจจะเลี่ยง EA
3. **ข้อมูลสดชนะเอกสาร:** dependency map และต้นทุนต่อแอปที่อัปเดตเอง ทำให้ EA ตอบคำถามผู้บริหารได้ในวันเดียว
4. **เจ้าของร่วมสามฝ่าย:** ธุรกิจ การเงิน และเทคโนโลยี ต้องลงชื่อผลลัพธ์ร่วมกันผ่าน RACI
5. **วัดจาก baseline ที่การเงินอนุมัติ:** ไม่อย่างนั้นผลที่อ้างจะไม่มีใครเชื่อ

## เฟรมเวิร์ก
**ส่วนที่ต่างจากภาพ EA–CEO/CIO/CFO ([[2026-11-23-ea-function-influences-ceo-cio-cfo]])**

| ส่วน | สาระ |
|---|---|
| 2. ทำไม EA ไม่มีอิทธิพล (7 ข้อ) | ถูกมองเป็นงานเอกสาร · ผูกกับกลยุทธ์และผลการเงินน้อย · งานช้า ซับซ้อน และเป็นทฤษฎี · ธุรกิจไม่ได้มีส่วนร่วม · วัดมูลค่าไม่ได้ · ทำงานแยกจาก product, finance, operations · ไม่มีข้อมูลสดเรื่องต้นทุน ความเสี่ยง และมูลค่า |
| 3. ผลของ EA ที่ไม่สอดคล้อง (typical) | ต้นทุนสูงขึ้น 10–20% · แอปซ้ำ 20–40% · ช้าลง 15–25% · ผลตอบแทนต่ำ (≤ 1.5 เท่า) · technical debt ≥ 25% · ล้มเหลวมากขึ้น · พลาดโอกาส (ไม่มีแหล่งอ้างอิง) |
| 4. EA ที่มีอิทธิพลเป็นอย่างไร | ผูกกับกลยุทธ์และ OKR · ขับรายได้ ต้นทุน ความเสี่ยง และประสบการณ์ลูกค้า · ให้ทางเลือกที่พร้อมตัดสินใจ · ฝังในการลงทุนและพอร์ต · ใช้ข้อมูลสด · เป็นเจ้าของร่วมกับธุรกิจและการเงิน · วัดด้วยมูลค่า ROI และ EBITDA |
| 5. Alignment framework 6 ขั้น | Strategy alignment → Capability design → Target architecture → Investment &amp; prioritization → Execution &amp; adoption → Value realization |
| 6. Strategy-to-execution | Enterprise strategy → Business objectives → Architecture strategy → Execution → Business outcomes · ตรงกลางคือ EA operating model (business, application, data &amp; AI, technology) และ architecture intelligence &amp; decisioning 7 อย่าง |
| 7. Governance 6 กลไก | EA steering committee (CxO) · ARB · Architecture decision framework · Portfolio &amp; investment linkage (PPM, TBM, capital allocation) · Value realization office · Operating model &amp; RACI |
| 8. Use case 6 เรื่อง | ลดแอป ($10M) · cloud ($8M) · data &amp; AI ($15M) · process reengineering ($8M) · integration ($7M) · security &amp; compliance ($5M) รวม $53M |
| 10. Roadmap 12–24 เดือน | Align &amp; baseline (0–3) → Design &amp; plan (3–6) → Execute &amp; deliver (6–12) → Scale &amp; optimize (12–24) |

## มองผ่าน 5 เลนส์
**Business**
- อิทธิพลของ EA วัดได้จากสัดส่วนงบที่ผ่าน EA ก่อนอนุมัติ ไม่ใช่จากจำนวนเอกสาร

ถ้าทำได้ จะเห็นว่าการลงทุนซ้ำซ้อนลดลง

**Process**
- ARB ตัดสินด้วยเกณฑ์ 5 ข้อ: value, cost, risk, speed, compliance
- กำหนดเวลาตอบที่ชัด เช่น ภายใน 10 วันทำการ (ตัวอย่าง)

ถ้าทำได้ จะเห็นว่าโครงการไม่ต้องหาทางเลี่ยง EA

**People**
- RACI ระบุเจ้าของผลลัพธ์จากฝั่งธุรกิจและการเงิน
- สถาปนิกต้องอ่านงบเป็น

ถ้าทำได้ จะเห็นว่ามีคนรับผิดเมื่อประโยชน์ไม่เกิด

**Technology**
- ใช้ repository ของสถาปัตยกรรมที่เชื่อมกับ CMDB, ข้อมูลต้นทุน (TBM/FinOps) และ PPM เพื่อทำ dependency และ impact analysis

ถ้าทำได้ จะเห็นว่าตอบคำถามว่า "ปิดระบบนี้กระทบอะไร" ได้ในชั่วโมงเดียว

**Life**
- แผนที่ไม่ผูกกับเป้าหมายและเงิน มักไม่มีใครทำตาม

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| OKR (Objectives and Key Results) | วิธีตั้งเป้าที่มีวัตถุประสงค์และผลลัพธ์ที่วัดได้ | เป้าว่าจะไปไหน และหลักกิโลที่บอกว่าไปถึงแล้ว | ใช้ผูก roadmap สถาปัตยกรรมกับกลยุทธ์ | O: ขยายสาขาต่างจังหวัด · KR: เปิด 40 สาขาใน 12 เดือน (ตัวอย่าง) | KR เป็นงานที่ต้องทำ ไม่ใช่ผลลัพธ์ |
| Technology Business Management (TBM) | วินัยและ taxonomy มาตรฐานสำหรับจัดต้นทุนเทคโนโลยีให้เห็นตามบริการและหน่วยธุรกิจ (TBM Taxonomy 4.1) | สมุดบัญชีที่แยกค่าไฟตามห้อง ไม่ใช่บิลรวมทั้งบ้าน | ทำให้รู้ต้นทุนต่อแอปและต่อ capability | แยกงบ IT 900 ล้านบาทเป็นต้นทุนต่อระบบขาย ระบบคลัง ระบบบัญชี (ตัวอย่าง) | ทำ taxonomy สวย แต่ข้อมูลต้นทุนไม่ครบ |
| Project portfolio management (PPM) | การจัดการโครงการทั้งพอร์ต ตั้งแต่คัดเลือก ให้งบ ไปจนถึงติดตาม | ตารางว่าบ้านหลังไหนจะสร้างก่อน ด้วยงบเท่าไร | จุดที่ EA ต้องผูกเพื่อมีผลต่อการจัดสรรงบ | ARB ให้คะแนนสถาปัตยกรรมเป็นเกณฑ์หนึ่งใน PPM | EA รีวิวหลังจาก PPM อนุมัติไปแล้ว |
| Architecture intelligence | การใช้ข้อมูลสดของพอร์ต (แอป การพึ่งพา ต้นทุน ความเสี่ยง) ช่วยตัดสินใจ แทนเอกสารที่ทำมือ | GPS ที่บอกทางเลี่ยงรถติด แทนแผนที่กระดาษ | ตอบคำถามผู้บริหารได้เร็วและมีตัวเลข | ระบบบอกว่าปิดแอป A จะกระทบ 14 interface และประหยัด 6 ล้านบาท (ตัวอย่าง) | ซื้อเครื่องมือ แต่ข้อมูลในเครื่องมือไม่มีใครดูแล |
| Dependency / impact analysis | การดูว่าระบบใดพึ่งระบบใด และถ้าเปลี่ยนจะกระทบอะไร | ปิดวาล์วน้ำตัวนี้ ห้องไหนน้ำไม่ไหลบ้าง | ลดความเสี่ยงตอน modernize และลดแอป | ย้าย ERP ต้องแก้ interface 30 ตัว (ตัวอย่าง) | แผนที่เก่า ไม่ตรงกับระบบจริง |

**คำที่มีอยู่แล้ว:**
- [[glossary#Cost-to-serve]]: ตัวชี้วัดในส่วนที่ 9
- [[glossary#Architecture Review Board (ARB)]]
- [[glossary#Value Realization Office (VRO)]]
- [[glossary#Application portfolio rationalization]]
- [[glossary#Technical debt]]
- [[glossary#EA-to-EBITDA value chain]]
- [[glossary#Decision rights]]

## ต้องใช้ AI ร่วมด้วยไหม
**คำตอบสั้น:** ช่วยได้มากในส่วน architecture intelligence (ความเห็น)

| ใช้ AI ช่วยได้ | ไม่ควรให้ AI ทำเอง |
|---|---|
| ดึงข้อมูลแอป interface และต้นทุนจากหลายแหล่งมาทำ dependency map | ตัดสินว่าจะปลดระบบไหน |
| ร่างทางเลือกและ scenario พร้อมตัวเลขเบื้องต้น | อนุมัติ business case |
| ตรวจความสอดคล้องระหว่าง roadmap กับ OKR และตัวเลขข้ามเอกสาร | ตั้ง baseline แทนฝ่ายการเงิน |

**สัญญาณเตือน:** ภาพมี "AI / GenAI recommendations" ในการตัดสินใจ ถ้าข้อมูลพอร์ตไม่ครบ AI จะให้คำแนะนำที่ฟังดูดีแต่ผิด

## มุมวิพากษ์
- **ภาพนี้กับภาพก่อนหน้าคือชุดเดียวกัน:** ใช้องค์กรสมมติคนละขนาด ($3.8B และ $5B) แต่โครงและเป้าเกือบเหมือนกัน ทั้งคู่จบด้วยการชวนจ้างงานที่ปรึกษา
- **ผลรวม use case ไม่ถึงเป้ารวม (ตรวจเลขเอง):**
  - เป้าลดงบ IT 20–30% ของ $300M คือ $60–90M
  - แต่ use case ที่บอกเป็นเงินประหยัดรวมได้แค่ $26–44M (แอป $12–18M + cloud $8–14M + process $6–12M)
- **ตัวเลขผลกระทบแบบ "typical" ไม่มีแหล่ง:** ใช้คำว่า typical ทำให้ดูเป็นค่ามาตรฐาน ทั้งที่ disclaimer บอกว่าเป็นสถานการณ์สมมติ
- **"Governance delays" เป็นปัญหาที่ EA สร้างเอง:** ภาพเสนอให้เพิ่มกลไก governance (6 กลไก) ซึ่งถ้าทำไม่ดีจะยิ่งช้า ต้องออกแบบให้เร็วด้วยเกณฑ์และเวลาตอบที่ชัด (ความเห็น) ([[2026-11-11-ea-stop-enforcing-start-influencing]])
- **Architecture intelligence ต้องลงทุนเรื่องข้อมูลก่อน:** repository, CMDB และข้อมูลต้นทุนที่ถูกต้องเป็นงานใหญ่ ภาพไม่ได้บอกต้นทุนส่วนนี้
- **บริบทไทย:**
  - องค์กรไทยหลายแห่งยังไม่มีข้อมูลต้นทุนรายแอป
  - ขั้นแรกจึงควรเป็นการทำ TBM แบบง่าย คือแยกงบ IT ตามระบบหลัก 20 ระบบ ก่อนจะคุยเรื่อง EBITDA (ความเห็น) ([[2026-11-13-finops-financial-value-realization]])

## นำไปใช้
**คำถามสำหรับประชุมพรุ่งนี้**
1. roadmap สถาปัตยกรรมของเราผูกกับ OKR ข้อไหนบ้าง
2. ARB ใช้เวลาตัดสินเฉลี่ยกี่วัน และใช้เกณฑ์อะไร
3. เรารู้ต้นทุนต่อปีของแอป 20 ตัวที่ใหญ่ที่สุดไหม
4. ถ้าปิดระบบหนึ่ง เราบอกได้ไหมว่ากระทบระบบอื่นกี่ตัว
5. ใครจากฝ่ายการเงินอนุมัติ baseline ของโครงการเทคโนโลยี

| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง (รวมการไม่ทำ) | ตัวชี้วัด (baseline) |
|---|---|---|---|
| ผูกทุกรายการใน roadmap กับ OKR หนึ่งข้อขึ้นไป | หัวหน้า EA + strategy office | รายการที่ผูกไม่ได้ถูกตัดทิ้ง ซึ่งอาจเป็นงานจำเป็นด้านความเสี่ยง | % รายการใน roadmap ที่ผูกกับ OKR (ต้องวัด baseline ก่อน) |
| ตั้ง architecture decision framework ที่มีเกณฑ์ 5 ข้อและเวลาตอบชัด | หัวหน้า EA + CIO | ไม่ทำ: ARB ช้าจนธุรกิจหาทางเลี่ยง | เวลาตัดสินเฉลี่ยของ ARB |
| แยกต้นทุน IT ตามระบบหลัก (TBM แบบง่าย) | FinOps + การเงิน | ข้อมูลไม่ครบ ตัวเลขผิดตั้งแต่ต้น | % งบ IT ที่ระบุได้ว่าเป็นของระบบใด |
| ทำ dependency map ของระบบสำคัญ 30 ระบบ | Domain architect | แผนที่ล้าสมัยถ้าไม่มีคนดูแล | % interface ที่บันทึกในแผนที่ |

**ตัวอย่างในบริบทไทย (สมมติ):** บริษัทประกันชีวิตมีแอป 300 ตัว และ ARB ใช้เวลาเฉลี่ย 6 สัปดาห์ (ตัวอย่าง)
1. **ลดเวลารอ:** ทีม EA ตั้งเกณฑ์ 5 ข้อ และแยกงานเป็น 2 ช่อง
   - ช่องเร็ว ตอบใน 5 วัน สำหรับโครงการที่ใช้ pattern มาตรฐาน
   - ช่องเต็มสำหรับที่เหลือ
2. **ทำ TBM แบบง่าย:** ฝ่ายการเงินช่วยแยกงบ IT ตามระบบหลัก
3. **ผลที่ตามมา:** พบระบบออกกรมธรรม์ซ้ำ 3 ระบบ จึงเสนอรวมระบบโดยมี business case ที่ฝ่ายการเงินลงชื่อ

## เล่าต่อ
**ปรับตามคนฟัง**
- **คนใกล้ตัว:** เหมือนช่างประปาที่ทำงานหนัก แต่ท่อต่อไม่ถึงก๊อก น้ำก็ไม่ไหล
- **ทีม:** ทุกข้อเสนอต้องผูกกับ OKR มี business case และระบุเจ้าของผล ถ้าขาดข้อใดข้อหนึ่ง อย่าเพิ่งเข้า ARB
- **ผู้บริหาร:** ให้ EA เข้าร่วมก่อนอนุมัติงบ และให้ฝ่ายการเงินรับรอง baseline แล้ว EA จะตอบได้ว่าเงินไปสร้างผลอะไร

**คำถามที่คนฟังอาจถาม**
- **ถาม (เข้าใจ):** ภาพนี้ต่างจากภาพ EA–CEO/CIO/CFO ยังไง → **ตอบ:** ภาพก่อนบอกว่า EA ที่ดีหน้าตาเป็นอย่างไร ภาพนี้บอกว่าทำไมยังไม่ดี (6 จุดขาด) และเพิ่มเรื่อง architecture intelligence กับ decision framework
- **ถาม (ท้าทาย):** เพิ่ม governance 6 กลไก จะไม่ยิ่งช้าหรือ → **ตอบ:** จะช้าถ้าไม่มีเกณฑ์และเวลาตอบ ควรมีช่องเร็วสำหรับงานที่ใช้ pattern มาตรฐาน
- **ถาม (ท้าทาย):** เชื่อเป้า ROI 2.5–4 เท่าได้ไหม → **ตอบ:** ไม่ควร เป็นตัวเลขสมมติ และผลรวม use case ในภาพเองก็ยังไม่ถึงเป้า
- **ถาม (เริ่มยังไง):** ทีมเล็กเริ่มตรงไหน → **ตอบ:** ไล่ดู 5 การตัดสินใจล่าสุดว่าขาดจุดไหน แล้วแก้จุดที่ขาดบ่อยที่สุดก่อน มักเป็นเรื่องไม่มี business case หรือ ARB ช้า

## ทบทวนความจำ
1. 6 จุดที่ EA เสียอิทธิพล → strategy · financial · portfolio complexity · governance delays · ownership gaps · execution failure
2. สายโซ่ strategy-to-execution → Enterprise strategy → Business objectives → Architecture strategy → Execution → Business outcomes
3. Architecture intelligence มีอะไรบ้าง → portfolio insight · dependency &amp; impact · scenario · AI recommendation · cost &amp; value analytics · risk &amp; compliance · investment prioritization
4. เกณฑ์ของ architecture decision framework → value · cost · risk · speed · compliance
5. ข้อผิดพลาดเชิงตัวเลขในภาพ → time-to-market 12 → 6–8 สัปดาห์ = 33–50% ไม่ใช่ 40–60% · ผลรวม use case $26–44M ไม่ถึงเป้า $60–90M

## เชื่อมโยง
- [[2026-11-23-ea-function-influences-ceo-cio-cfo]]: ภาพคู่กัน ภาพนั้นบอกว่า EA ที่ดีหน้าตาเป็นอย่างไร ส่วนภาพนี้บอกว่าทำไมยังไม่ดี
- [[2026-11-11-ea-stop-enforcing-start-influencing]]: governance ที่ช้าทำให้เกิดการเลี่ยง EA
- [[2026-11-13-strategy-to-capability-map]]: วิธีต่อสายโซ่ช่วงกลยุทธ์ → capability
- [[2026-11-13-finops-financial-value-realization]]: ฝั่ง FinOps/TBM ที่ภาพบอกให้ผูก
- [[2026-11-13-application-portfolio-assessment-7r]]: use case ลดแอปซ้ำซ้อน
- [[2026-11-23-board-questions-architecture-spectrum]] — ภาพนั้นบอกว่าทำไม EA ไม่มีอิทธิพล ส่วนโพสต์นี้ให้บททดสอบว่ามีหรือไม่ คือตอบคำถามบอร์ดได้ทันไหม
- [[2026-12-08-ea-capability-orbit]] — เหตุที่ EA ไม่มีอิทธิพล ซึ่งภาพนี้ไม่ได้พูด

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->
## ภาคผนวก
### ข้อความจากภาพ
**แหล่งภาพ:** ไม่ระบุผู้เขียน · ป้ายมุมขวาบน "Enterprise Architecture Strategy & Business Alignment · Connecting enterprise strategy to executable architecture"
**หัวเรื่อง:** Why Enterprise Architecture Fails to Influence Business Decisions (ส่วนท้ายสีเหลือง) · And How to Fix It with a Strategy-Aligned, Value-Driven Enterprise Architecture

**1. Executive Context (Illustrative Enterprise):**
- $3.8B Annual Revenue
- 52,000 Employees
- 1,240 Applications
- $300M Annual IT Spend
- 18 Countries
- 12% EBITDA Margin

**2. Why EA Fails to Influence Business Decisions (เครื่องหมาย ✗ สีแดง):**
- Seen as a technology documentation function, not a business enabler
- Weak linkage to enterprise strategy, growth and financial outcomes
- Delayed, complex and theory-heavy architecture artifacts
- Limited business stakeholder engagement and co-ownership
- No clear, quantifiable business value or ROI measurement
- Operates in silos from product, finance and operations
- Lacks real-time insights on cost, risk, value and investment trade-offs

**3. Impact of Misaligned EA (Typical) (สัญลักษณ์เตือน):**
- 10–20% higher technology operating cost
- 20–40% application redundancy & complexity
- 15–25% slower time-to-market for business initiatives
- Lower return on technology investments (≤ 1.5×)
- Higher technical debt (≥ 25% of portfolio)
- Increased change failure and operational risk
- Missed revenue and innovation opportunities

**4. What a Business-Influential EA Looks Like (✓ สีเขียว):**
- Directly aligned to enterprise strategy and OKRs
- Drives revenue, cost, risk and customer outcomes
- Provides decision-ready options and business impact
- Embedded in investment, product and portfolio decisions
- Uses real-time architecture and value analytics
- Co-owned by business, technology and finance leaders
- Measured through quantified value, ROI and EBITDA impact

**5. EA Strategy & Business Alignment Framework:**
1. Strategy Alignment: แปลงกลยุทธ์องค์กรเป็นเจตนาด้านสถาปัตยกรรม
2. Business Capability Design: แมปและปรับ value stream กับ capability
3. Target Architecture: ออกแบบสถาปัตยกรรมที่พร้อมอนาคตและสอดคล้องกับธุรกิจ
4. Investment & Prioritization: ผูกกับ business case, ROI และ value realization
5. Execution & Adoption: ส่งมอบผ่าน roadmap ที่มี governance และวัดได้
6. Value Realization: ติดตามผลทางธุรกิจ การเงิน และปฏิบัติการ (เช่น EBITDA)

**6. Strategy-to-Execution: EA Business Alignment Operating Model**
- **ลูกศร 5 ขั้น:**
  - Enterprise Strategy (Where to compete)
  - → Business Objectives (Growth, Cost, Risk, CX)
  - → Architecture Strategy (Capabilities, Platforms, Data, AI)
  - → Execution (Programs, Products, Platforms)
  - → Business Outcomes (Revenue, Margin, EBITDA, Resilience)
- **ซ้าย Enterprise Strategy & OKRs (Illustrative):**
  - Revenue growth +5–10%
  - EBITDA margin 12% → 16%
  - Operating cost −20–30%
  - Time-to-market −40–60%
  - Risk & compliance ≥ 95%
  - Customer NPS +10–15 pts
- **กลาง Enterprise Architecture Operating Model:**
  - Business Architecture (value streams, capabilities, operating model)
  - Application Architecture (portfolio, rationalization, modernization)
  - Data & AI Architecture (data products, analytics, AI, governance)
  - Technology Architecture (cloud, platforms, integration, security, resiliency)
- **Architecture Intelligence & Decisioning:**
  - Portfolio Insights
  - Dependency & Impact
  - Scenario Analysis
  - AI / GenAI Recommendations
  - Cost & Value Analytics
  - Risk & Compliance
  - Investment Prioritization
- **ขวา Business Impact (12–24 Months, Illustrative):**
  - Revenue uplift +5–10%
  - EBITDA improvement +3–6 percentage points
  - Technology cost −20–30%
  - Time-to-market −40–60%
  - Compliance & risk ≥ 95%
  - Customer NPS +10–15 pts

**7. Business-Aligned EA Governance:**
- EA Steering Committee (CxO: CEO/CFO/CIO/COO — strategy, investment, value oversight)
- Architecture Review Board (business, finance, product and technology representation)
- Architecture Decision Framework (value, cost, risk, speed and compliance criteria)
- Portfolio & Investment Linkage (integrate with enterprise PPM, TBM and capital allocation)
- Value Realization Office (track ROI, EBITDA and business outcomes)
- Operating Model & RACI (clear ownership, accountability and adoption)

**8. Business Use Cases & Value (Illustrative)** (use case · EA focus · investment · impact 12–24M):
- Application rationalization · portfolio & lifecycle · $10M · ลดแอป 30–50%, ประหยัด $12–18M
- Cloud optimization · infra, platform, cost · $8M · ลดค่า cloud 20–35%, ประหยัด $8–14M
- Data & AI enablement · data, analytics, AI · $15M · รายได้ +5–10%, EBITDA +1–2 pp
- Process reengineering · value streams & automation · $8M · ลด cycle time 30–50%, ประหยัด $6–12M
- Integration modernization · APIs, platforms, ecosystem · $7M · เร็วขึ้น 40–60%, productivity +10–15%
- Security & compliance · risk, regulatory, Zero Trust · $5M · compliance ≥ 95%, ลดความเสี่ยง 30–50%

**9. Financial Impact Summary (Illustrative)** (current → target 12–24M → impact):
- Annual IT spend $300M → $210M–$240M (20–30% ↓)
- EBITDA margin 12% → 15%–18% (+3–6 pp ↑)
- Application portfolio 1,240 → 620–870 (30–50% ↓)
- Technical debt 28% → ≤ 12% (−16 pp ↓)
- Time-to-market 12 weeks → 6–8 weeks (40–60% ↓)
- Investment ROI (EA programs) 1.2× → 2.5×–4.0× (≥ 2.1× ↑)
- Cost-to-serve (per transaction) $1.00 → $0.70–$0.80 (20–30% ↓)

**10. 12–24 Month Execution Roadmap**
- **Phase 1 Align & Baseline (0–3 M):**
  - Confirm enterprise strategy & OKRs
  - Establish EA operating model and governance
  - Baseline current state (apps, data, infra, cost)
  - Identify value levers and priority areas
- **Phase 2 Design & Plan (3–6 M):**
  - Define target architecture and capability roadmap
  - Build investment cases with ROI and EBITDA impact
  - Prioritize programs (application, data, cloud)
  - Establish metrics and value tracking
- **Phase 3 Execute & Deliver (6–12 M):**
  - Execute priority modernization programs
  - Drive rationalization, cloud and AI initiatives
  - Integrate with product and investment planning
  - Track value realization and operational benefits
- **Phase 4 Scale & Optimize (12–24 M):**
  - Scale across enterprise and business units
  - Embed real-time architecture intelligence
  - Optimize cost, risk and performance
  - Realize EBITDA and continuous improvement

**11. EA KPI Dashboard (Baseline → Target):**
- EBITDA Margin 12% → 15–18% (+3–6 pp)
- Tech Cost / Revenue 7.9% → 5.5–6.5% (−20–30%)
- Apps in Portfolio 1,240 → ≤ 870 (−30–50%)
- Time-to-Market 12 wks → ≤ 6 wks (−40–60%)
- Process Automation 20% → 50–70% (+30–50 pp)
- Compliance Coverage 82% → ≥ 95% (+13 pp)
- Investment ROI 1.2x → 2.5–4.0x (≥ 2.1x)
- Customer NPS +10–15 pts (Improvement)

**12. Business Outcomes & Strategic Impact:**
- Convert architecture investments into measurable EBITDA improvement
- Higher revenue growth and gross margin
- A simpler, rationalized and cost-efficient technology landscape
- Improved risk, security and regulatory posture
- Faster execution of strategic business initiatives
- Greater business agility, innovation and resilience
- A strategy-aligned, future-ready enterprise

**Disclaimer:** ตัวเลขการเงิน เปอร์เซ็นต์ ระยะเวลา และประโยชน์ทั้งหมดเป็นสถานการณ์สมมติขององค์กรขนาดใหญ่ทั่วไป ผลจริงขึ้นกับอุตสาหกรรม ความพร้อม และขอบเขต (เรียบเรียง)

**โครงสร้างภาพ:**
- **รูปแบบ:** dashboard 4 แถว
  - แถว 1: บริบท สาเหตุ ผลกระทบ หน้าตาที่ควรเป็น
  - แถว 2: framework, สายโซ่ strategy-to-execution, governance
  - แถว 3: use case, ตัวเลขการเงิน, roadmap
  - แถว 4: KPI, ผลลัพธ์
- **การอ่าน:** ปัญหา → ผลกระทบ → ภาพที่ต้องการ → วิธี → ตัวเลข
- **สารหลัก:** อยู่ที่สายโซ่ในส่วนที่ 6 ตรงกลาง

**สิ่งที่ภาพเพิ่มจากโพสต์:**
- ผลกระทบแบบ typical
- framework 6 ขั้น
- architecture intelligence
- use case พร้อมงบ
- roadmap

ส่วนโพสต์เพิ่มคำอธิบายของ 6 จุดขาดแบบสั้นกว่า

### ตรวจข้อเท็จจริง
ตัวเลขในภาพเป็นสถานการณ์สมมติตาม disclaimer ตารางนี้ตรวจการคำนวณภายในภาพ และตรวจชื่อมาตรฐานหนึ่งรายการ

| ข้อความ | ผล | วิธีตรวจ / แหล่ง |
|---|---|---|
| งบ IT $300M ต่อรายได้ $3.8B = 7.9% | ✅ | 300 ÷ 3,800 = 7.9% |
| งบ IT $300M → $210–240M = ลด 20–30% | ✅ | 1 − 240/300 = 20% · 1 − 210/300 = 30% |
| แอป 1,240 → 620–870 = ลด 30–50% | ✅ | 870 = ลด 29.8% · 620 = ลด 50% |
| EBITDA margin 12% → 15–18% = +3–6 pp | ✅ | หักลบตรง |
| Time-to-market 12 → 6–8 สัปดาห์ = เร็วขึ้น 40–60% | ❌ ไม่ตรง | = 33–50% · ส่วนที่ 11 เขียน 12 → ≤ 6 สัปดาห์ (≥ 50%) ซึ่งขัดกับส่วนที่ 9 |
| Tech cost/revenue 7.9% → 5.5–6.5% = −20–30% | ⚠️ ใกล้เคียง | = −18% ถึง −30% |
| ROI 1.2× → 2.5–4.0× = ≥ 2.1× | ✅ | 2.5 ÷ 1.2 = 2.08 |
| ผลรวม use case เทียบเป้ารวม | ❌ ไม่ถึง | งบรวม $53M · เงินประหยัดที่ระบุ $26–44M เทียบเป้าลดงบ IT $60–90M |
| ผลกระทบ "typical" ในส่วนที่ 3 | ⚠️ ไม่มีแหล่ง | ภาพไม่อ้างการศึกษาใด |
| TBM เป็นวินัยที่มี taxonomy มาตรฐาน | ✅ TBM Council เผยแพร่ TBM Taxonomy (เวอร์ชัน 4.1) สำหรับจัดต้นทุนเทคโนโลยี | [TBM Council](https://www.tbmcouncil.org/learn-tbm/tbm-taxonomy/) (primary) |

### แหล่งอ้างอิง
- โพสต์ LinkedIn และ infographic (ข้อความที่ผู้ใช้วางมา ผู้เขียนและวันที่ไม่ระบุ มี disclaimer ว่าเป็นตัวเลขสมมติ)
- TBM Council: TBM Taxonomy 4.1
- การตรวจเลขเป็นการคำนวณจากตัวเลขในภาพเอง
