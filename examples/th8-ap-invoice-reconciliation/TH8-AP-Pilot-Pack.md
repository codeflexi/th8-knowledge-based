# TH8 AP Invoice Matching — ชุดตัวอย่างก่อนเสนอราคา

> **สถานะ:** mock สำหรับสาธิตและเตรียมงานขาย ไม่ใช่ผลงานลูกค้า ไม่ใช่ข้อมูลจริง และไม่พิสูจน์ผลธุรกิจ การตัดสินใจ ราคา และช่อง `[TBD ลูกค้า]` ต้องยืนยันกับลูกค้าก่อนเสนอ/เริ่มงาน

## Use case ที่เลือก

ช่วยทีม Accounts Payable (AP) ตรวจจับความไม่ตรงกันระหว่างใบแจ้งหนี้ (invoice), ใบสั่งซื้อ (PO) และหลักฐานรับสินค้า/บริการ (GRN) ก่อนส่งให้ผู้มีอำนาจอนุมัติจ่าย

**เหตุผลที่เลือก:** มี workflow และผู้รับผิดชอบชัด วัดเวลาตรวจและอัตรา exception ได้ และเริ่มทดลองแบบ shadow mode โดยไม่ให้ AI อนุมัติ/สั่งจ่ายเงินได้

**สมมติฐานตลาดที่ยังต้องตรวจ:** ผู้ซื้อที่เป็นไปได้คือ CFO/Finance Director หรือ COO; เจ้าของ workflow คือ AP Manager; pain อาจเป็นเวลาตรวจเอกสาร งานแก้ซ้ำ และพบ duplicate/mismatch ช้า

## 1. One-page offer

### AP Invoice Matching Pilot

**ปัญหา:** เจ้าหน้าที่ AP ใช้คนอ่านและเทียบ invoice กับ PO/GRN; รายการไม่ครบ/ไม่ตรงทำให้ค้นหลักฐาน ถามกลับ และเสี่ยงพบข้อผิดปกติช้า

**ขอบเขตตัวอย่าง 4 สัปดาห์:** หน่วยงานเดียว, invoice/PO/GRN หนึ่ง workflow, supplier subset ที่ลูกค้าเลือก, ข้อมูลย้อนหลังที่อนุมัติ, ทดลองใน shadow mode ด้วยกฎจับคู่ที่อธิบายได้ และส่ง exception ให้คนตรวจ

**สิ่งส่งมอบ:**

1. Current/future workflow และ decision/control map
2. Baseline + scorecard ที่เจ้าของ metric ลูกค้ารับรอง
3. Prototype/วิธีจัดคิว match candidate และ exceptions พร้อมแหล่งหลักฐาน
4. ผลทดสอบกับชุดตัวอย่างที่ AP ตรวจ label รวม false match/missed exception
5. คู่มือและ handover พร้อมคำแนะนำ go / adjust / stop

**ระยะ:** 4 สัปดาห์หลัง data access, owner, baseline, security approval และ test sample พร้อม

**ราคาอ้างอิงจากหน้า TH8 ปัจจุบัน:** Diagnostic ฿25,000; Pilot Sprint เริ่ม ฿80,000 และหน้าเดิมระบุ launch offer ฿45,000 สำหรับสามรายแรก ราคานี้เป็นราคาเสนอของ TH8 ไม่ใช่หลักฐานว่าตลาดยอมจ่าย ต้องตรวจต้นทุนจริง, capacity, scope, ภาษี, license, integration และยืนยันว่า offer ยังใช้ได้ก่อนส่ง proposal

**ลูกค้าจัดให้:** sponsor, AP process owner, AP reviewer, metric/control owner, data/system owner, ตัวอย่างที่อนุมัติ, mapping ระหว่าง invoice-PO-GRN, ground truth และเวลาให้ feedback

**นอก scope:** อนุมัติ/จ่ายเงิน, เปลี่ยน ERP, เขียนบัญชีหรือภาษีแทนผู้เชี่ยวชาญ, production integration, รับรองกฎหมาย/ภาษี, ตัดสินข้อพิพาท supplier หรือแก้ข้อมูลต้นทาง

**หยุดเมื่อ:** ไม่มีสิทธิ์ข้อมูล, ground truth ไม่พร้อม, sponsor/owner ถอนตัว, control หรือ security ไม่ผ่าน, พบ critical false match, scope/ต้นทุนเปลี่ยนโดยไม่อนุมัติ หรือผลไม่คุ้มกับต้นทุนต่อเนื่อง

## 2. Discovery pack

### คำถามสัมภาษณ์

1. invoice เข้ามาทางไหน และขั้นตอนตั้งแต่รับจนจ่ายมีอะไรบ้าง?
2. จำนวน invoice ต่อเดือน/ช่วงปิดงบเท่าไร? ใช้เวลากี่นาทีต่อรายการ แยกเวลาทำกับเวลารอได้หรือไม่?
3. สัดส่วนที่ตรงตั้งแต่ครั้งแรกและสาเหตุ exception ที่พบบ่อยคืออะไร?
4. มี duplicate, amount/quantity/price/tax mismatch หรือ missing receipt บ่อยแค่ไหน และรู้ได้อย่างไร?
5. ปัจจุบันใช้ ERP/OCR/workflow อะไร และปัญหาของวิธีเดิมคืออะไร?
6. ใครเป็นเจ้าของผล AP, ใครอนุมัติงบ, ใครอนุมัติข้อมูล/เครื่องมือ และใครอนุมัติจ่าย?
7. นิยาม match, tolerance, partial receipt, PO amendment, credit note, currency และภาษีอย่างไร?
8. ผลขั้นต่ำอะไรทำให้คุ้มทดลอง? ผลใดทำให้หยุด?
9. มีข้อมูล/ตัวอย่างที่อนุญาตให้ใช้และ AP reviewer สำหรับ ground truth หรือไม่?
10. มีช่วงปิดงบ/security/procurement ที่กระทบกำหนดการไหม?
11. process-only หรือฟังก์ชันในระบบเดิมแก้ได้ก่อนหรือไม่?

### Workflow — สมมติฐานให้ลูกค้าแก้

```text
รับ invoice → ลงทะเบียน/ตรวจซ้ำ → อ่าน supplier, invoice no., date, PO, amount, tax
→ ค้น PO และ GRN → เทียบ supplier/รายการ/จำนวน/ราคา/ยอดรวม
→ ตรงตามกฎ? ใช่: ส่ง approver ตามอำนาจ → อนุมัติ → ERP จ่าย
             ไม่ใช่: AP ตรวจ/ถาม buyer หรือ supplier → แก้/ขอเอกสาร → ตรวจซ้ำ
```

### Workflow pilot ที่เสนอ

```text
สำเนาข้อมูลที่อนุมัติ → ตรวจฟิลด์ → กฎจับคู่แบบ deterministic
→ match candidate / needs review / missing evidence พร้อมเหตุผลและที่มา
→ AP ยืนยันหรือแก้ label → เก็บ exception/ผลตรวจ
→ ผู้อนุมัติเดิมเป็นผู้ตัดสินการจ่าย (ระบบไม่เขียนกลับ ERP)
```

### Stakeholder / decision owner

| บทบาท | ชื่อ/ทีม | ความรับผิดชอบ | สถานะ |
|---|---|---|---|
| Sponsor / economic buyer (CFO/COO) | [TBD ลูกค้า] | งบ, เป้าหมาย, go/stop | ยังไม่ยืนยัน |
| Process owner (AP lead) | [TBD ลูกค้า] | workflow, acceptance | ยังไม่ยืนยัน |
| Metric owner | [TBD ลูกค้า] | นิยามและ baseline | ยังไม่ยืนยัน |
| System/data owner | [TBD ลูกค้า] | access, quality, retention | ยังไม่ยืนยัน |
| Security/privacy/procurement | [TBD ลูกค้า] | อนุมัติเครื่องมือและวิธีทำ | ยังไม่ยืนยัน |
| AP reviewer | [TBD ลูกค้า] | ยืนยัน ground truth / ใช้งาน | ยังไม่ยืนยัน |
| Payment approver | [TBD ลูกค้า] | อำนาจอนุมัติจ่ายเดิม | คงเดิม |
| TH8 delivery owner | [TBD] | ออกแบบ/ทำ demo/handover | ต้อง capacity check |

### Baseline sheet (ห้ามใส่เลขสมมติแทนลูกค้า)

| Metric candidate | นิยามที่ต้องตกลง | Baseline | ช่วง/ขนาดตัวอย่าง | Source | Owner |
|---|---|---:|---|---|---|
| Active handling time/invoice | median นาทีทำงานจริง ไม่รวมเวลารอ | [TBD] | [TBD] | time study/case log | [TBD] |
| First-pass match rate | AP ยืนยันตรงโดยไม่แก้/ส่งกลับ ÷ invoice ใน scope | [TBD] | [TBD] | AP case log | [TBD] |
| Exception handling time | median active นาทีต่อ exception แยกประเภท | [TBD] | [TBD] | time study | [TBD] |
| Critical false match | ระบบบอก match แต่ reviewer พบว่าควร exception ÷ proposed match | [TBD] | [TBD] | adjudicated sample | [TBD] |

### Data/system inventory

| Asset | ฟิลด์ที่ต้องใช้ | System/format | Owner/access | คำถามคุณภาพ |
|---|---|---|---|---|
| Invoice | supplier ID, invoice no., date, currency, line, amount/tax | [TBD] | [TBD] | duplicate key? credit note? |
| PO | PO no./line, item, qty, unit price, currency | [TBD] | [TBD] | amendment/version? |
| GRN/service entry | PO line, received qty/date, acceptance | [TBD] | [TBD] | partial receipt? |
| Supplier master | supplier ID, legal name, terms | [TBD] | [TBD] | ตัด bank data ออกจาก pilot |
| AP case/status log | timestamps, exception, return, approval | [TBD] | [TBD] | timestamps ครบไหม? |
| Approval policy | tolerance, role, limit, escalation | [TBD] | [TBD] | owner/version? |

### Risk and dependency log

| ความเสี่ยง/พึ่งพา | ผล | วิธีคุม/เจ้าของ | Gate |
|---|---|---|---|
| ไม่มี ground truth | วัด false match ไม่ได้ | AP adjudicate sample | ก่อน scorecard final |
| key invoice-PO-GRN ไม่เสถียร | coverage ต่ำ/ผิดคู่ | profile keys; จำกัด supplier subset | สัปดาห์ 1 |
| amendment/partial receipt/tax | rule ผิด | Finance ยืนยัน rule; แยก exception | ก่อน test |
| PII/ข้อมูลบัญชีรั่ว | กระทบความลับ | approved environment, minimization, least privilege | ก่อนรับข้อมูล |
| คนเข้าใจ match ว่าอนุมัติจ่าย | จ่ายผิด | shadow mode; no write-back; human approval | ทุกช่วง |
| SME/ผู้ใช้ไม่มีเวลา | ผลใช้ไม่ได้ | จองเวลาและ reviewer สำรอง | ก่อนเริ่ม |
| integration โตเกิน scope | ล่าช้า/ต้นทุนเพิ่ม | ใช้ไฟล์จำลองหรือ sandbox; change control | ก่อนเสนอราคา |
| อ้างประหยัดเกินจริง | ลงทุนผิด | แยกเวลาที่คืนได้จากเงินสด; CFO รับรอง | ปิดงาน |

## 3. Pilot scorecard

| Metric | Baseline | Target | วิธี/ความถี่ | Owner |
|---|---:|---:|---|---|
| Active handling time/invoice | [TBD ลูกค้า] | ลูกค้ากำหนด [TBD] | time sample, weekly | AP lead |
| First-pass match rate | [TBD ลูกค้า] | ลูกค้ากำหนด [TBD] | AP adjudicated cases, weekly | AP lead |
| Critical false-match rate | [TBD ลูกค้า] | threshold ลูกค้ากำหนด; guardrail หลัก | review ทุก case | Finance control owner |
| Exception handling time | [TBD ลูกค้า] | ลูกค้ากำหนด [TBD] | case log, weekly | AP lead |

**Measurement:** ลูกค้าอนุมัติ sample, definition, ช่วง baseline/shadow, excluded records และ reviewer ก่อนเริ่ม; รายงานจำนวนตัวอย่าง, supplier mix, peak/normal, partial receipt, missing evidence และการกระจายผลด้วย ห้ามเรียกผลจาก sample เล็กว่า causal impact

**Go:** ถึงเป้าลูกค้าและ guardrail, AP ยืนยัน, มี owner/operator และอนุมัติ security/data/ต้นทุนต่อเนื่อง

**Adjust:** false match อยู่ในขอบเขตที่ตกลงแต่ coverage/เวลาไม่ถึงเป้า หรือมี subset ที่เหมาะกว่า

**Stop:** critical false match เกิน threshold, ground truth ไม่พอ, data permission ถูกถอน, human review ใช้ไม่ได้, พบข้อมูลรั่ว หรือค่าใช้จ่ายไม่คุ้ม

Sponsor: [TBD] · Metric owner: [TBD] · Control approver: [TBD] · วันที่รับรอง: [TBD]

## 4. Demo ที่พูดความจริง

ติดป้ายทุกหน้า: **“ข้อมูลจำลองเพื่อสาธิตกฎจัดประเภทเท่านั้น ไม่ใช่ข้อมูลหรือผลลูกค้า ไม่ใช่ความแม่นยำหรือ ROI”**

Demo 7 นาที: (1) เปิด workflow และย้ำว่าไม่เชื่อม ERP จริง (2) แสดงฟิลด์จำลอง (3) ใช้ exact supplier/PO/amount/qty rules (4) แสดง match candidate, quantity mismatch, duplicate candidate, missing GRN พร้อมเหตุผล (5) ให้ AP reviewer ยืนยัน label (6) ย้ำไม่มีการอนุมัติหรือจ่ายเงิน (7) ถามลูกค้าเรื่องนิยาม, tolerance, baseline, data rights

**ห้ามอ้าง:** ลดเวลา X%, accuracy, ลูกค้าจริง, production-ready, audit/legal compliance หรือผลตอบแทนจากข้อมูลจำลอง

**ปิด demo:** “ตัวอย่างนี้แสดงวิธีแยกรายการและเหตุผลของ exception เท่านั้น ขั้นต่อไปต้องให้ AP owner ยืนยัน workflow, tolerance, baseline และสิทธิ์ข้อมูลก่อน ถ้าระบบเดิมหรือการปรับ process แก้ได้ดีกว่า เราจะแนะนำทางนั้น”

ไฟล์จำลองอยู่ใน `demo_data.csv` มีรายการสาธิต 11 แถว: 6 match candidate, 2 quantity mismatch, 2 duplicate candidate และ 1 missing GRN ทั้งหมดสร้างขึ้นเองและไม่ได้ใช้ประเมินโมเดล

## 5. ตัวอย่าง deliverables (mock)

### 5A. Mock diagnostic — สมมติฐาน

**โจทย์ตัวอย่าง:** AP ใช้การตรวจเอกสารด้วยมือก่อนจ่าย

**สิ่งที่รู้:** มีเพียงโจทย์สมมติในตัวอย่างนี้ ไม่มีสัมภาษณ์ ไม่มีข้อมูลลูกค้า ไม่มี baseline

**สิ่งที่ต้องตรวจ:** ปริมาณ invoice, handling/wait time, สัดส่วน first pass, exception, cost/error impact, system/data permission และผู้ตัดสินใจ

**ทางเลือก:** ปรับ process/control; ใช้ feature ใน ERP/OCR เดิม; ซื้อ tool; ทำ prototype แบบ shadow; หรือไม่ทำ หากไม่มี baseline/owner

**คำแนะนำ:** ยังไม่ควรเสนอ solution หรือ ROI; นัด discovery กับ CFO/AP owner ก่อน

### 5B. Workflow before/after

**ก่อน (สมมติ):** รับ → ลงทะเบียน → อ่าน/เทียบ invoice-PO-GRN → ค้นหลักฐาน/ถามกลับเมื่อไม่ตรง → approver ตรวจ → จ่าย

**หลัง pilot ที่เสนอ:** copy ข้อมูลที่ได้รับอนุมัติ → extract/validate → deterministic rules จัดกลุ่ม → AP reviewer ตรวจ evidence/exception → เก็บผล → approver เดิมตัดสินจ่าย

### 5C. Decision log (ตัวอย่างเปล่า)

| วันที่ | คำถาม | ตัวเลือก | ผู้ตัดสิน/หลักฐาน | การตัดสินใจ | ผลกระทบ/ทบทวน |
|---|---|---|---|---|---|
| [TBD] | tolerance สำหรับราคา/จำนวน | ใช้ policy เดิม / กำหนดใหม่ / ส่ง review | Finance owner [TBD] | [TBD ลูกค้า] | [TBD] |
| [TBD] | ข้อมูลใดนำเข้า test | masked sample / synthetic / no data | Data/security owner [TBD] | [TBD ลูกค้า] | [TBD] |

ห้ามเติมชื่อหรือการตัดสินใจสมมติแล้วนำเสนอว่าเป็นลูกค้าจริง

### 5D. Dashboard mock

| Tile | ค่าตัวอย่าง | คำอธิบาย |
|---|---:|---|
| invoices ใน mock | 11 | จำนวนแถวสาธิต ไม่ใช่ monthly volume |
| match candidate | 6 | rule จัดกลุ่มเพื่อให้ reviewer ดู ไม่ใช่ accuracy |
| quantity mismatch | 2 | ตัวอย่าง qty invoice มากกว่า GRN |
| duplicate candidate | 2 | คู่ invoice จำลองเลขซ้ำ ต้องคนตรวจ |
| missing GRN | 1 | ตัวอย่างไม่มีหลักฐานรับสินค้า |
| handling time / savings | N/A | ไม่มี baseline หรือการจับเวลา |

### 5E. Handover plan

1. ทบทวนผลและข้อยกเว้นกับ AP/Finance; ลูกค้ารับรอง metric และ sample limitations
2. ส่ง workflow, rules/config, decision log, คู่มือ reviewer และ known limitations
3. ส่งมอบรายการ data access/retention ที่ใช้และผู้รับผิดชอบปิด/เก็บข้อมูลหลัง pilot
4. ระบุ operator, escalation, rule change approver, audit evidence และการทบทวนรายสัปดาห์ หากลูกค้าตัดสินใจทำต่อ
5. ปิด access ที่ไม่ต้องใช้; ยืนยันการลบ/คืนข้อมูลตามข้อตกลง
6. บันทึก go/adjust/stop; production deployment ต้องเป็นงาน/อนุมัติแยก

## 6. Proposal / SOW ตัวอย่าง (ต้องตรวจโดยผู้เชี่ยวชาญก่อนใช้จริง)

**ลูกค้า/ผู้อนุมัติ:** [TBD] · **ช่วงเวลา:** 4 สัปดาห์หลัง prerequisites · **Fee:** [TBD หลังตรวจ effort/cost] · **Payment milestones:** ตัวอย่าง 40% เริ่มงาน, 40% เมื่อ prototype พร้อมทดสอบ, 20% เมื่อส่งมอบ; ใช้ได้ต่อเมื่อทั้งสองฝ่ายตกลงและตรวจเงื่อนไขแล้ว

### Scope / acceptance

- Scope: one AP workflow, one entity, agreed supplier/document subset, approved sample, shadow mode
- Acceptance: ส่ง workflow, scorecard/result report, prototype demonstration, exception evidence, handover pack ตามรายการ; ไม่รับประกัน business outcome/accuracy target ที่ยังไม่ผ่าน test
- Client dependencies: sponsor, AP/Finance SMEs, approved data/environment, ground truth, policy/tolerance, feedback ตามกำหนด
- Exclusions: live payment, ERP write-back, production deployment, tax/legal opinion, integrations not listed, third-party license

### Change / stop

เปลี่ยน scope เมื่อพบ system/data เพิ่มหรือ rule ใหม่: บันทึก impact ต่อราคา/เวลา/ความเสี่ยงและรออนุมัติเป็นลายลักษณ์อักษรก่อนทำต่อ

พัก/หยุดหาก access ไม่อนุมัติ, data quality/ground truth ไม่พอ, control/security issue, critical false match, client dependency ล่าช้า หรือ scope เกินกำลัง; บันทึกงานที่ทำ ค่าใช้จ่าย/การคืนทรัพย์สินและ next decision ตามสัญญาที่ผู้เชี่ยวชาญตรวจแล้ว

### Confidentiality / data handling checklist

- กำหนด data controller/processor roles และวัตถุประสงค์กับลูกค้าตามที่ผู้เชี่ยวชาญแนะนำ
- ใช้ข้อมูลเท่าที่จำเป็น; ตัด/ปิดข้อมูลบัญชีธนาคารและข้อมูลส่วนบุคคลที่ไม่ต้องใช้
- ระบุ environment, approved tools, access, encryption/transfer, retention, deletion/return, incident contact, subprocessor และห้ามใช้ข้อมูลฝึกโมเดลโดยไม่มีอนุมัติชัดเจน
- ทำ data/security review และข้อตกลงที่เกี่ยวข้องก่อนรับข้อมูล; template นี้ไม่ใช่สัญญาหรือคำแนะนำทางกฎหมาย

### Payment, cancellation, acceptance

กำหนด due dates, ภาษี/ค่าใช้จ่าย, invoice requirements, acceptance review window, defect vs change request, cancellation/termination, payment for completed work, confidentiality, IP/license และ dispute process โดยผู้เชี่ยวชาญตรวจและคู่สัญญาอนุมัติก่อนใช้จริง

## 7. Capacity check (ตัวอย่างประมาณการ ต้องแทนด้วยข้อมูลจริง)

| งาน | ชั่วโมงตัวอย่าง | ต้องใส่ข้อมูลจริง |
|---|---:|---|
| Discovery + workflow | 6–10 | [TBD] |
| Data/sample profiling + rules | 8–14 | [TBD] |
| Prototype/demo + exception UX | 12–20 | [TBD] |
| Test/label review support | 8–12 | [TBD] |
| Reporting + handover | 6–10 | [TBD] |
| Project/security coordination | 6–10 | [TBD] |
| **รวมตัวอย่าง** | **46–76** | ต้อง timebox และตัด scope ให้ตรง capacity |

**ก่อนเสนอราคาให้บวก:** sales/prep, rework, travel, cloud/license, specialist/partner, tax/accounting, support หลัง pilot และ contingency ตามหลักฐานของ TH8 ไม่คิดจากตัวเลข mock นี้ตรง ๆ

**Partner ที่อาจต้องใช้:** AP/ERP specialist, security/privacy reviewer, integration engineer หรือ legal/contracts reviewer เมื่อ scope ต้องใช้ความเชี่ยวชาญนั้น

**WIP:** งาน pilot พร้อมกันที่รับไหว = [TBD] หลังหักเวลาขาย/บริหาร/พักและงานลูกค้าเดิม; หากไม่มี reviewer/partner ที่จำเป็น ให้เลื่อนหรือปฏิเสธงาน

## สิ่งที่ต้องทำก่อนใช้กับ prospect

1. ให้ผู้ซื้อยืนยัน pain และ workflow ด้วย discovery จริง
2. กรอก baseline และให้ metric owners รับรอง; ห้ามใช้ค่าตัวอย่างแทน
3. ยืนยันราคา ต้นทุน เวลา และขีดรับงานของ TH8
4. ให้ลูกค้าอนุมัติ data/security path และให้ผู้เชี่ยวชาญตรวจ proposal/SOW
5. แสดงทุก demo พร้อมป้ายข้อมูลสาธิตสมมติ; ขออนุญาตก่อนเก็บหรือเผยแพร่ข้อมูลลูกค้า
