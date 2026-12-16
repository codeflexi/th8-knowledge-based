---
title: The Total Cost of AI Ownership — ต้นทุนที่ business case ไม่แสดง
source: LinkedIn post + infographic (ภูเขาน้ำแข็ง) "The Total Cost of AI Ownership" โดย Clare Kitching
source_date: 2026-12
captured: 2026-12-14
type: image + post
tags: [#AI-cost, #TCO, #business-case, #AI-adoption]
related: [[2026-12-13-hidden-costs-of-ai-eight-layers]], [[2026-12-14-ai-pilot-vs-actual-implementation]], [[2026-11-20-ai-agent-cost-context-engineering]]
---

# The Total Cost of AI Ownership — ต้นทุนที่ business case ไม่แสดง

**Replica TH8 theme:** [2026-12-14-total-cost-of-ai-ownership-th8.html](../assets/2026-12-14-total-cost-of-ai-ownership-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-14-total-cost-of-ai-ownership-th8.html)

**Infographic:** [2026-12-14-total-cost-of-ai-ownership-infographic.html](../assets/2026-12-14-total-cost-of-ai-ownership-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-14-total-cost-of-ai-ownership-infographic.html)

## คำถาม
business case ของโครงการ AI ส่วนใหญ่ขออนุมัติแค่ค่าสร้างและค่า license แล้วหลังขึ้นระบบจริง เงินไปหมดกับอะไรบ้าง

## เข้าใจใน 2 นาที
**ฉาก (ตัวอย่างสมมติ):** บริษัทประกันแห่งหนึ่งขออนุมัติงบ 3 ล้านบาทสำหรับ AI อ่านเอกสารเคลม: ค่าสร้าง license ค่าผู้ขาย และค่า compute ช่วง pilot ผ่านบอร์ดง่าย หนึ่งปีต่อมา ฝ่ายการเงินพบค่าใช้จ่ายอื่นที่ไม่มีใครขอไว้: ค่า API ตามปริมาณเคลมจริง ทีมตรวจเคลมที่ AI ไม่มั่นใจ ค่าเตรียมข้อมูลจากระบบเก่า การอบรมพนักงาน และงาน audit

**แก่น:** ผู้เขียนวาดเป็นภูเขาน้ำแข็ง ส่วนเหนือน้ำ "ต้นทุนที่ได้รับอนุมัติ" มีสี่อย่าง: ค่าสร้าง · license · ค่าผู้ขายและ integration แรก · compute ช่วง pilot ส่วนใต้น้ำ "ต้นทุนที่แท้จริงของการเป็นเจ้าของ AI" มีแปดอย่าง: เตรียมและเชื่อมข้อมูล · ค่า API ใน production · retraining, evals และ drift monitoring · คนตรวจ (human-in-the-loop) · compliance และ audit trail · change management และการอบรม · vendor lock-in และแผนออก · เก็บกวาด shadow AI ผู้เขียนให้ผู้นำเปลี่ยนคำถามจาก "มันทำงานไหม" เป็น "ถ้ามันทำงาน ยังคุ้มที่จะเป็นเจ้าของไหม"

### 3 เรื่องที่ต้องจำ
1. **ส่วนที่บอร์ดเห็นคือต้นทุนครั้งเดียว ส่วนที่จมคือต้นทุนต่อเนื่อง** — ในฉาก: ค่า API และคนตรวจเคลมจ่ายทุกเดือนตราบที่ระบบยังใช้
2. **ต้นทุนบางอย่างโตตามความสำเร็จ** — ยิ่งใช้มาก ค่า API และงานตรวจก็มากตาม ในฉาก: เคลมเพิ่มขึ้นสองเท่า ค่า API ก็เพิ่มสองเท่า
3. **ต้นทุนออกต้องคิดตั้งแต่วันแรก** — vendor lock-in และแผนเปลี่ยนผู้ขาย รวมถึงเก็บกวาด shadow AI ที่พนักงานใช้กันเอง ไม่อยู่ในงบใดเลยจนเกิดปัญหา

### เล่าต่อใน 1 นาที
business case ของ AI มักขอแค่ค่าสร้าง license ค่าผู้ขาย และ compute ช่วงทดลอง แต่พอใช้จริง มีต้นทุนอีกแปดอย่างโผล่มา ทั้งค่า API ตามการใช้ คนคอยตรวจ การดูแลโมเดลไม่ให้เสื่อม งาน compliance การอบรม และแผนถ้าต้องเปลี่ยนผู้ขาย หลายอย่างจ่ายทุกเดือนและโตตามการใช้ คำถามที่ควรถามก่อนอนุมัติคือ ถ้ามันได้ผล เรายังอยากจ่ายเพื่อเป็นเจ้าของมันไหม

### ทำพรุ่งนี้
เปิด business case AI ที่กำลังจะเสนอ เพิ่มตารางสามปีที่มีแปดบรรทัดใต้น้ำ ใส่ตัวเลข หรือเขียน "ต้องวัดก่อน" พร้อมชื่อคนรับผิดชอบ

## เจาะลึก
### ภาพในหนึ่งตาราง
| ระดับ | รายการ |
|---|---|
| เหนือน้ำ (ได้รับอนุมัติ) | Build cost · Software licenses · Vendor fees & initial integrations · Pilot compute |
| ใต้น้ำ (ต้นทุนเป็นเจ้าของจริง) | Data prep & integration · Production API costs · Retraining, evals & drift monitoring · Human-in-the-loop oversight · Compliance & audit trail · Change management & training · Vendor lock-in & exit planning · Shadow AI cleanup |

### ต้นฉบับพูด vs เราตีความ
- **ต้นฉบับ:** คำถามเปลี่ยนจาก "does it work" เป็น "if this works, is it still worth owning"
- **(ความเห็น):** ในองค์กรไทย งบมักแยกเป็น capex โครงการกับ opex ของฝ่าย IT ต้นทุนใต้น้ำจึงหลุดจากสายตาคนอนุมัติ เพราะไปอยู่ในงบของฝ่ายอื่น

### มุมวิพากษ์
- ภาพไม่มีสัดส่วนว่าใต้น้ำใหญ่กว่าเหนือน้ำเท่าไร ขนาดในภาพเป็นการสื่อความ ไม่ใช่ข้อมูล
- บางรายการ (shadow AI cleanup) เกิดแม้ไม่ทำโครงการ จึงไม่ควรนับเป็นต้นทุนของโครงการเดียวทั้งหมด

### นำไปใช้
- **CFO / ฝ่ายการเงิน** · ตัดสินว่า business case ต้องมี TCO สามปี · วัดส่วนต่างระหว่างงบที่อนุมัติกับค่าใช้จ่ายจริงปีแรก
- **เจ้าของโครงการ** · ตัดสินว่าจะยอมรับต้นทุนต่อเคสเท่าไร · วัดค่า API และเวลาคนตรวจต่อเคส (ต้องวัดก่อน)

### คนฟังอาจถาม
1. ประมาณต้นทุนใต้น้ำอย่างไรตอนยังไม่มีข้อมูล → ใช้ pilot วัดต่อเคสแล้วคูณปริมาณจริง
2. ถ้าคิดครบแล้วไม่คุ้ม → นั่นคือคำตอบที่มีค่า ดีกว่ารู้หลังลงทุน

## อภิธานศัพท์
| คำ | ความหมาย |
|---|---|
| TCO (Total Cost of Ownership) | ต้นทุนทั้งหมดตลอดอายุการใช้งาน ไม่ใช่แค่ค่าซื้อหรือค่าสร้าง |
| Shadow AI | เครื่องมือ AI ที่พนักงานใช้เองโดยไม่ผ่านการอนุมัติขององค์กร |
| Drift monitoring | การเฝ้าดูว่าผลของโมเดลเสื่อมลงเมื่อข้อมูลจริงเปลี่ยน |

## ทบทวนความจำ
1. เหนือน้ำมีกี่รายการ อะไรบ้าง → สี่: ค่าสร้าง · license · ค่าผู้ขายและ integration แรก · compute ช่วง pilot
2. ใต้น้ำมีกี่รายการ → แปด
3. ต้นทุนใดโตตามการใช้ → ค่า API ใน production และงานคนตรวจ
4. คำถามใหม่ของผู้เขียน → ถ้ามันได้ผล ยังคุ้มที่จะเป็นเจ้าของไหม
5. ต้นทุนออกคืออะไร → vendor lock-in และแผนเปลี่ยนผู้ขาย

## เชื่อมโยง
- [[2026-12-13-hidden-costs-of-ai-eight-layers]] — ต้นทุนแฝงของ AI แปดชั้น
- [[2026-12-14-ai-pilot-vs-actual-implementation]] — demo ง่าย production ยาก
- [[2026-11-20-ai-agent-cost-context-engineering]] — ต้นทุน agent กับ context engineering

## ภาคผนวก
### ตรวจข้อเท็จจริง
| ข้อความ | สถานะ | แหล่ง |
|---|---|---|
| ภาพเป็นกรอบคิด ไม่มีตัวเลขหรือสถิติให้ตรวจ | ⚠️ ความเห็นของผู้เขียน | ภาพต้นฉบับ |

## ถ้อยคำจากต้นฉบับ
- ชื่อ: "The Total Cost of AI Ownership" · ซับ: "The costs your business case doesn't show"
- เหนือน้ำ "What costs get approved": Build cost · Software licenses · Vendor fees & initial integrations · Pilot compute
- ใต้น้ำ "What AI ownership actually costs": Data prep and integration · Production API costs · Retraining, evals and drift monitoring · Human-in-the-loop oversight · Compliance and audit trail · Change management and training · Vendor lock-in and exit planning · Shadow AI cleanup
- โพสต์: "If this works, is it still worth owning?"
