---
title: FDE launch sequence — แปดขั้นจากปัญหาถึง production ถาม · ชั่ง · ส่งของทุกขั้น
source: FDE launch sequence: problem to production — Selvanayaki Gurusamy — โพสต์ + ภาพที่ผู้ใช้แนบ
source_date: unknown
captured: 2026-12-15
type: infographic
tags: [#FDE, #ai-delivery, #pilot]
related: [[2026-11-30-fde-decision-making-framework]], [[2026-12-08-fde-eight-dimensions]], [[2026-12-01-nine-ai-pilot-debts-fde]], [[2026-12-15-agentic-orchestration-when-not-to]]
---

# FDE launch sequence — แปดขั้นจากปัญหาถึง production ถาม · ชั่ง · ส่งของทุกขั้น

**Infographic:** [2026-12-15-fde-launch-sequence-infographic.html](../assets/2026-12-15-fde-launch-sequence-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-15-fde-launch-sequence-infographic.html)

**Replica TH8 theme:** [2026-12-15-fde-launch-sequence-th8.html](../assets/2026-12-15-fde-launch-sequence-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-15-fde-launch-sequence-th8.html)

> **คำถามที่เรื่องนี้ตอบ:** ทำไมโครงการ AI ที่เดโมผ่าน ถึงไม่ได้ใช้จริงสักที และทีมที่เข้าไปช่วยลูกค้าควรเดินอย่างไร

## เข้าใจใน 2 นาที
ฝ่ายติดตามหนี้ของบริษัทลีสซิ่งรถอยากได้ AI agent โทรทวงหนี้ ทีม FDE (วิศวกรที่ไปนั่งทำงานกับทีมลูกค้า) เข้าไปแล้วพบว่าปัญหาจริงคือเจ้าหน้าที่ 12 คนตามลูกหนี้ค้าง 30 วันไม่ทัน ข้อมูลสัญญาอยู่ใน core แต่เบอร์โทรล่าสุดอยู่ใน Excel ของแต่ละสาขา (ตัวอย่างสมมติ)

แก่นของภาพคือบันไดแปดขั้น ทุกขั้นทำสามอย่างเหมือนกัน ASK ถามคำถามที่ถูก TRADE ชั่งข้อแลกเปลี่ยน SHIP ส่งของจริงหนึ่งชิ้น ขั้นที่ 3 และ 4 มีด่าน GO/NO-GO ถ้าไม่ผ่านให้กลับไปแก้ ไม่ฝืนขึ้นต่อ เหมือนปีนเขาที่มีจุดพักให้เช็กอากาศ ถ้าอากาศไม่ดีก็ลงมาก่อน

### 3 เรื่องที่ต้องจำ
1. **ตกลงตัววัดก่อนสร้าง** — ขั้นที่ 2 ถามว่าอะไรพิสูจน์คุณค่าได้เร็ว แล้วส่ง KPI dashboard · *ในฉากของเรา:* ตกลงกันว่าวัดสัดส่วนลูกหนี้ที่จ่ายภายใน 7 วันหลังติดต่อ ไม่ใช่จำนวนสายที่โทร
2. **ข้อมูลไม่พร้อม ให้แก้ข้อมูลก่อน** — ขั้นที่ 4 เป็นด่าน ข้อมูล API สิทธิ์ และโครงสร้างพื้นฐานต้องพร้อม · *ในฉากของเรา:* รวมเบอร์โทรจาก Excel ทุกสาขาให้มีที่เดียวก่อนแตะ AI
3. **เลือกทางที่เบาที่สุดที่ใช้ได้** — ขั้นที่ 5 เลือกระหว่าง workflow · copilot · AI app · agent · *ในฉากของเรา:* เริ่มจาก workflow ส่ง SMS เตือนกับ copilot ช่วยเจ้าหน้าที่สรุปประวัติ ยังไม่ต้องให้ agent โทรเอง

**คำช่วยจำ:** วัดก่อนสร้าง · ข้อมูลก่อน AI · เบาก่อนหนัก

### ระวัง
- ภาพเป็นกรอบที่ผู้เขียนเรียบเรียงเอง ไม่มีตัวเลขผลลัพธ์รองรับ ลำดับจริงอาจย้อนกลับไปมาได้

### เล่าต่อใน 1 นาที
> ฝ่ายทวงหนี้อยากได้ AI agent โทรแทนคน แต่พอทีมเข้าไปดูจริง ปัญหาคือคนตามไม่ทัน และเบอร์โทรกระจายอยู่ใน Excel หลายสาขา กรอบ FDE แปดขั้นบอกว่าทุกขั้นต้องถาม ชั่ง แล้วส่งของจริง ตกลงตัววัดก่อนสร้าง ข้อมูลไม่พร้อมก็แก้ข้อมูลก่อน แล้วเลือกทางที่เบาที่สุด บางทีแค่ workflow กับ copilot ก็พอ และขั้นสุดท้ายต้องตอบได้ว่าทีมไปแล้วใครดูแลต่อ

### ทำพรุ่งนี้
หัวหน้าโครงการ AI ที่ค้างอยู่ตอบให้ได้ว่าโครงการติดอยู่ขั้นไหนในแปดขั้น และขั้นนั้นส่งของอะไรไปแล้ว

---

## เจาะลึก
### โครงของต้นฉบับ
1 Business problem → 2 Success criteria → 3 Context + constraints (GO/NO-GO: Feasible?) → 4 Data + systems ready? (GO/NO-GO: Ready?) → 5 Pick the solution path → 6 Architecture → 7 Validation gates → 8 Pilot to production · แต่ละขั้นมี ASK · TRADE · SHIP ดูถ้อยคำจากต้นฉบับ

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| Not every business problem needs an AI agent | ขั้น 5 คือจุดที่ประหยัดงบได้มากที่สุด (ความเห็น) |
| If not, fix data first | ด่านข้อมูลควรมีเจ้าของฝั่งลูกค้าเซ็นรับ (ความเห็น) |
| Who owns it after we leave? | ถ้าไม่มีชื่อคนรับช่วง ยังไม่ควรเรียกว่า production (อนุมาน) |
| Autonomy vs control | ต่อกับการออกแบบสิทธิ์ของ agent ทีละการกระทำ (อนุมาน) |

### มุมวิพากษ์
- ไม่บอกเวลาที่แต่ละขั้นควรใช้ หรือเมื่อไรควรหยุดโครงการ
- ด่าน GO/NO-GO มีแค่ขั้น 3 และ 4 ขั้น 7 ควรเป็นด่านเหมือนกัน
- โลโก้เครื่องมือในภาพเป็นตัวอย่าง ไม่ใช่คำแนะนำให้ใช้ยี่ห้อนั้น

### นำไปใช้
- **ผู้สนับสนุนโครงการฝั่งธุรกิจ** · ตัดสิน KPI และเกณฑ์ไปต่อ/หยุดในขั้น 2 · วัดสัดส่วนลูกหนี้ที่จ่ายใน 7 วัน (ต้องวัดก่อน)
- **เจ้าของข้อมูล** · ตัดสินว่าข้อมูลพร้อมในขั้น 4 · วัดสัดส่วนสัญญาที่มีเบอร์ใช้ได้ (ต้องวัดก่อน)
- **ทีมปฏิบัติการ** · รับช่วงในขั้น 8 · วัดจำนวน incident ที่แก้ได้เองโดยไม่ต้องเรียก FDE

### คนฟังอาจถาม
1. ทำไมต้องมี GO/NO-GO → กันไม่ให้สร้างบนฐานที่ไม่พร้อม ซึ่งแก้ทีหลังแพงกว่า
2. FDE ต่างจากที่ปรึกษาอย่างไร → FDE ส่งของที่ใช้งานได้จริงทุกขั้น ไม่ได้ส่งแค่รายงาน
3. ขั้นไหนข้ามได้ → ไม่ควรข้าม แต่ขั้นที่ง่ายอาจใช้เวลาไม่กี่ชั่วโมง

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| ASK · TRADE · SHIP | สามสิ่งที่ทำในทุกขั้นของ FDE | ถาม ชั่ง ส่ง | ทุกขั้นมีผลงานจับต้องได้ | ขั้น 4 ส่ง data readiness report | ถามแต่ไม่ส่งของ |
| GO/NO-GO gate | ด่านตัดสินว่าไปต่อหรือกลับไปแก้ | ไฟเขียวไฟแดง | หยุดก่อนเสียเงินเพิ่ม | Ready? ถ้าไม่ fix data first | ผ่านด่านเพราะเกรงใจ |
| Validation gates | ด่านตรวจก่อนให้ผู้ใช้จริงใช้ | คุณภาพ ความปลอดภัย ความเร็ว ความมั่นคง compliance | เชื่อใจได้ก่อนเปิดใช้ | eval + red-team report | ตรวจแค่ความแม่น |
| Handover | ส่งมอบให้ทีมลูกค้าดูแลเอง | ใครดูแลหลังเราไป | ไม่ต้องพึ่งทีมภายนอกตลอด | runbook + handover | จบโครงการโดยไม่มีเจ้าของ |
**คำที่มีอยู่แล้ว:** [[glossary#Forward Deployed Engineer (FDE)]] — กรอบแปดขั้นแบบ ASK/TRADE/SHIP

## ทบทวนความจำ
1. สามสิ่งที่ทำทุกขั้น → ASK · TRADE · SHIP
2. ขั้นไหนมี GO/NO-GO → ขั้น 3 Context + constraints (Feasible?) และขั้น 4 Data + systems ready? (Ready?)
3. ขั้น 5 มีทางเลือกอะไร → Workflow · Copilot · AI app · Agent
4. ขั้น 7 ส่งอะไร → Eval + red-team report
5. คำถามขั้น 8 → Who owns it after we leave?

## เชื่อมโยง
- [[2026-11-30-fde-decision-making-framework]] — กรอบ 8 ขั้นของ FDE อีกฉบับ เทียบกันได้ขั้นต่อขั้น
- [[2026-12-08-fde-eight-dimensions]] — ทักษะแปดด้านที่ FDE ต้องมีเพื่อเดินบันไดนี้
- [[2026-12-01-nine-ai-pilot-debts-fde]] — หนี้ที่ทำให้ pilot ตาย ตรงกับด่านขั้น 3–4
- [[2026-12-15-agentic-orchestration-when-not-to]] — ขั้น 5 "ทางที่เบาที่สุด" ตรงกับ "เมื่อไรไม่ควรมี orchestration"

## ภาคผนวก
### โครงสร้างภาพ
พื้นไล่จากส้มอ่อนล่างถึงฟ้าอ่อนบน เส้นประกลางมีวงกลมเลข 1–8 ไต่ขึ้น หัวข้อสลับซ้ายขวา การ์ด ASK/TRADE/SHIP อยู่ฝั่งตรงข้าม ขั้น 1 มีจรวด ขั้น 8 มีป้าย ORBIT · LIVE IN PRODUCTION แถบล่าง "Every stage…"
### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง |
|---|---|---|
| กรอบแปดขั้นเป็นการเรียบเรียงของผู้เขียน ไม่มีตัวเลขให้ตรวจ | ⚠️ ความเห็นของผู้เขียน | ภาพและโพสต์ต้นฉบับ |
### แหล่งอ้างอิง
- โพสต์และภาพของ Selvanayaki Gurusamy ที่ผู้ใช้แนบ (ไม่มีลิงก์)

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว:**
- Header: FORWARD DEPLOYED ENGINEERING · FDE launch sequence: problem to production · A Forward Deployed Engineer works inside the customer's team and ships real AI. Every project climbs 8 stages. At each one: ask, weigh the trade-off, ship.
- 1 Business problem — What is the customer's real pain? · ASK What problem matters most? · TRADE Big vision vs quick win · SHIP Problem brief
- 2 Success criteria — Agree on ROI and metrics before building. · ASK What proves value quickly? · TRADE Accuracy vs cost · SHIP KPI dashboard
- 3 Context + constraints — Budget, timeline, security, compliance. · GO / NO-GO: Feasible? If not, reframe scope · ASK What must not fail? · TRADE Speed vs robustness · SHIP Risk + access list
- 4 Data + systems ready? — Data quality, APIs, permissions, infra. · GO / NO-GO: Ready? If not, fix data first · ASK What data is available? · TRADE Build vs integrate · SHIP Data readiness report
- 5 Pick the solution path — Choose the lightest option that works. · Workflow · Copilot · AI app · Agent · ASK What is the simplest option that works? · TRADE Custom vs reusable · SHIP Solution memo
- 6 Architecture — Model, RAG or fine-tuning, orchestration. · ASK What is the safest solution? · TRADE Autonomy vs control · SHIP Architecture repo
- 7 Validation gates — Quality, safety, speed, security, compliance. · ASK Would we trust it with real users? · TRADE Innovation vs compliance · SHIP Eval + red-team report
- 8 Pilot to production — MVP, rollout, monitoring, handover. · ORBIT · LIVE IN PRODUCTION · ASK Who owns it after we leave? · TRADE Ship fast vs stay stable · SHIP Runbook + handover
- Footer: Every stage: ask the right question, weigh the trade-off, ship something real.

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `bridge the gap between customer challenges, technical capabilities and measurable business outcomes` — แปล: เชื่อมปัญหาลูกค้า เทคโนโลยี และผลที่วัดได้
2. `If the data isn't ready, fix it first.` — แปล: ข้อมูลไม่พร้อม แก้ก่อน
3. `Not every business problem needs an AI agent.` — แปล: ไม่ใช่ทุกปัญหาต้องใช้ agent
4. `Ensure the customer's team can independently operate the solution after handover.` — แปล: ทีมลูกค้าต้องดูแลเองได้

**อ้างตรง:** "Every stage: ask the right question, weigh the trade-off, ship something real."
**อ้างอิง:** Selvanayaki Gurusamy · FDE launch sequence: problem to production · LinkedIn (ไม่มีลิงก์) · ไม่ระบุวันที่
