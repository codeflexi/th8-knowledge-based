---
title: Turn Data Governance Into AI Governance — ห้าการอัปเกรดจากสิ่งที่มีอยู่แล้ว
source: "Turn Data Governance Into AI Governance" (ภาพ + โพสต์ LinkedIn) — Habib Shaikh (AI Expert) — ลิงก์ไม่ระบุ
source_date: unknown (เห็น 2026-12-08)
captured: 2026-12-08
type: infographic
tags: [#AI-governance, #data-governance, #EU-AI-Act, #AI-literacy, #vendor-risk]
related: [[2026-12-03-data-governance-to-ai-governance]], [[2026-11-23-ai-data-lineage-provenance-trust]], [[2026-11-12-ai-governance-raci-who-owns-ai]], [[2026-12-08-data-governance-14-capabilities-connected]], [[2026-12-08-ai-security-eight-checkpoints]], [[2026-12-13-data-governance-evolves-into-ai-governance-lumay]]
---

# Turn Data Governance Into AI Governance — ห้าการอัปเกรดจากสิ่งที่มีอยู่แล้ว

**Replica TH8 theme:** [2026-12-08-data-to-ai-governance-five-upgrades-th8.html](../assets/2026-12-08-data-to-ai-governance-five-upgrades-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-08-data-to-ai-governance-five-upgrades-th8.html)

> **คำถามที่เรื่องนี้ตอบ:** บอร์ดสั่งให้มี AI governance ต้องตั้งหน่วยงานใหม่และเขียนนโยบายใหม่ทั้งชุดไหม

## เข้าใจใน 2 นาที
บริษัทประกันแห่งหนึ่งมีนโยบายข้อมูล ระบบ lineage ขั้นตอนตรวจ vendor แผนรับมือข้อมูลรั่ว และหลักสูตร PDPA ประจำปีครบแล้ว วันหนึ่งพนักงานขายวางสัญญาลูกค้าลงแชตบอตสาธารณะ และเครื่องมือ CRM ที่ใช้อยู่เปิดฟีเจอร์ AI เองโดยไม่มีใครรู้ ทีมกฎหมายเสนอให้ร่าง "AI policy" ยาว 40 หน้า (ตัวอย่างสมมติ)

แก่นคือไม่ต้องเริ่มจากศูนย์ ให้ยืดห้าสิ่งที่ทำอยู่แล้วให้ครอบคลุม AI เหมือนต่อเติมบ้าน ไม่ใช่สร้างบ้านหลังใหม่ ทุกการอัปเกรดใช้คน ขั้นตอน และนิสัยที่องค์กรไว้ใจอยู่แล้ว จึงอนุมัติง่ายกว่า

### 3 เรื่องที่ต้องจำ
1. **นโยบายและ lineage: บอกว่า AI ทำอะไรกับข้อมูลได้ และข้อมูลเข้าโมเดลมาจากไหน** — AI Use Rules (กติกาการใช้ AI หนึ่งหน้า) และ AI data provenance (ที่มาของข้อมูลที่ใช้ฝึก ใส่ใน prompt หรือใน RAG พร้อมความยินยอม) · *ในฉากของเรา:* กติกาหนึ่งหน้าตอบได้ทันทีว่าวางสัญญาลูกค้าในแชตบอตสาธารณะได้ไหม
2. **ตรวจ vendor ทุกเจ้าเรื่อง AI** — ถามว่าเอาข้อมูลเราไปฝึกโมเดลไหม เก็บที่ไหน เก็บนานเท่าไร · *ในฉากของเรา:* ฟีเจอร์ AI ใหม่ของ CRM ต้องผ่านการตรวจเดียวกับตอนรับคู่ค้าข้อมูล
3. **แผนเหตุการณ์และการฝึกคน: เพิ่มเรื่อง AI เข้าไป** — แผนรับมือต้องครอบคลุมคำตอบที่สร้างความเสียหายและ agent ที่ทำเองโดยไม่ได้รับอนุมัติ พร้อม kill switch (ปุ่มปิดโมเดลหรือ agent) และหลักสูตรประจำปีกลายเป็นบทเรียนการใช้ prompt อย่างปลอดภัย · *ในฉากของเรา:* ตกลงไว้ล่วงหน้าว่าใครสั่งปิดฟีเจอร์ AI ได้ และพนักงานขายได้เรียนว่าข้อมูลแบบไหนห้ามวาง

**คำช่วยจำ:** กติกาหนึ่งหน้า + ที่มาข้อมูล · ถาม vendor สามข้อ · ปุ่มปิด + ฝึกคน

### ระวัง
- มาตรา 4 ของ EU AI Act ใช้กับองค์กรที่ให้บริการหรือใช้ AI ในตลาด EU ไทยยังไม่มีกฎหมายเทียบเท่าที่บังคับใช้ อย่าอ้างว่าเป็นข้อบังคับในไทย

### เล่าต่อใน 1 นาที
> AI governance ไม่ต้องเป็นหน่วยงานใหม่ ลองนึกถึงบริษัทที่มีนโยบายข้อมูลครบ แต่พนักงานวางสัญญาลูกค้าในแชตบอตสาธารณะ และ CRM เปิด AI เองโดยไม่มีใครรู้ เรื่องแรก ยืดนโยบายเป็นกติกา AI หนึ่งหน้า และให้ lineage ครอบคลุมข้อมูลที่เข้าโมเดล เรื่องที่สอง ถาม vendor ทุกเจ้าว่าเอาข้อมูลไปฝึกไหม เก็บที่ไหน นานแค่ไหน เรื่องสุดท้าย ตกลงว่าใครกดปิด AI ได้ และสอนคนใช้ prompt อย่างปลอดภัย

### ทำพรุ่งนี้
หัวหน้า data governance ร่างกติกาการใช้ AI หนึ่งหน้า โดยต่อจากนโยบายข้อมูลฉบับปัจจุบัน

---

## เจาะลึก
### โครงของต้นฉบับ
WHAT YOU HAVE → UPGRADE → WHAT YOU ADD: Data Policy → 01 AI Use Rules · Data Lineage → 02 AI Data Provenance · Third-Party Review → 03 AI Vendor Checks · Breach Playbook → 04 AI Incident Plan · Privacy Training → 05 AI Literacy

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| keep it to one page | กติกายาวไม่มีใครอ่าน ใช้รายการ "ทำได้ / ห้าม / ถามก่อน" (อนุมาน) |
| Include your RAG stores | ไฟล์ที่โยนเข้า knowledge base มักมีข้อมูลส่วนบุคคลติดมาโดยไม่ได้ตั้งใจ |
| Decide now who can switch off a model or an agent | kill switch ต้องมีชื่อคน ไม่ใช่แค่ปุ่ม |
| not a new department | ยังต้องมีเจ้าของรายการ AI เพิ่ม แต่ใช้โครงเดิม |

### มุมวิพากษ์
- ห้าข้อนี้ไม่มี AI inventory (รายการ AI ทั้งหมดที่ใช้) ซึ่งโน้ตอื่นในคลังจัดเป็นขั้นแรก ถ้าไม่รู้ว่ามี AI อะไร ก็ตรวจ vendor ไม่ครบ (ความเห็น)
- ไม่ได้พูดถึงการประเมินความเสี่ยงตามระดับ (risk tier) ที่ทั้ง EU AI Act และ ISO 42001 ใช้
- ต่อยอดได้เร็ว แต่บางเรื่องเป็นของใหม่จริง เช่น eval และ monitoring พฤติกรรมโมเดล

### นำไปใช้
- หัวหน้า data governance · ตัดสินกติกา AI หนึ่งหน้า · วัดสัดส่วนพนักงานที่รับทราบ
- procurement / vendor risk · ตัดสินคำถาม AI สามข้อในแบบตรวจ vendor · วัดจำนวน vendor ที่ตอบแล้ว (ต้องวัดก่อน)
- CISO + เจ้าของระบบ · ตัดสินผู้มีสิทธิ์ kill switch · วัดเวลาตั้งแต่พบเหตุจนปิดได้ (ซ้อมก่อนจึงจะมี baseline)

### คนฟังอาจถาม
- **ต่างจากโน้ต "หกตัวควบคุม" ที่เคยอ่านยังไง** — ฉบับนั้นต่อยอด owner, catalog, labels, lineage, access, audit ฉบับนี้ต่อยอดนโยบาย vendor แผนเหตุการณ์ และการฝึก ใช้เสริมกันได้
- **ไทยต้องทำ AI literacy ตามกฎหมายไหม** — ยังไม่มีข้อบังคับเทียบเท่ามาตรา 4 แต่ถ้าทำธุรกิจกับ EU ต้องดู
- **เริ่มยังไง** — เพิ่มสามคำถาม AI ในแบบตรวจ vendor เดิม ใช้ได้ทันที

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| AI Use Rules | กติกาว่า AI ทำอะไรกับข้อมูลได้และห้ามทำอะไร | ป้ายกฎในห้องแล็บ | ลดการใช้ AI แบบเสี่ยงโดยไม่ตั้งใจ | ห้ามวางสัญญาลูกค้าในแชตบอตสาธารณะ | ยาวจนไม่มีใครอ่าน |
| AI Data Provenance | ประวัติที่มาของข้อมูลที่ใช้ฝึก ใส่ prompt หรือ RAG พร้อมความยินยอม | ใบรับรองแหล่งที่มาของวัตถุดิบ | ตอบได้เมื่อถูกถามว่าโมเดลใช้ข้อมูลใคร | ไฟล์ใน knowledge base มาจากระบบไหน | ลืม RAG store |
| AI Incident Plan | แผนรับมือเมื่อ AI ตอบผิดร้ายแรง ข้อมูลรั่ว หรือ agent ทำเอง | แผนหนีไฟของ AI | จำกัดความเสียหายและชื่อเสียง | มี kill switch และผู้สั่งปิด | มีปุ่มแต่ไม่มีใครมีสิทธิ์กด |
| AI Literacy | ความรู้พอจะใช้ AI อย่างปลอดภัยตามบทบาท | รู้ว่าเครื่องมือนี้พลาดได้ตรงไหน | ลดความผิดพลาดจากคนใช้ | สอน safe prompting กับข้อจำกัดของโมเดล | หลักสูตรเดียวทุกบทบาท |
**คำที่มีอยู่แล้ว:** data lineage, AI governance — ดู [[2026-12-03-data-governance-to-ai-governance]]

## ทบทวนความจำ
1. แก่นของภาพคืออะไร → ยืดห้าสิ่งที่มีอยู่แล้วให้ครอบ AI แทนเริ่มใหม่
2. ห้าคู่ต่อยอดคืออะไร → Policy→Use Rules · Lineage→Provenance · Third-party→Vendor checks · Breach→Incident plan · Training→Literacy
3. สามคำถามถาม vendor AI → ฝึกโมเดลด้วยข้อมูลเราไหม · เก็บที่ไหน · เก็บนานเท่าไร
4. แผนเหตุการณ์ AI ต้องเพิ่มอะไรนอกจากข้อมูลรั่ว → คำตอบที่สร้างความเสียหาย agent ทำเองไม่ได้รับอนุมัติ และคนที่สั่งปิดได้
5. กับดักเรื่องกฎหมายคืออะไร → อ้างมาตรา 4 EU AI Act เป็นข้อบังคับในไทย

## เชื่อมโยง
- [[2026-12-03-data-governance-to-ai-governance]] — ชื่อเรื่องเดียวกัน คนละผู้เขียน ต่อยอดหกตัวควบคุมอีกชุด
- [[2026-11-23-ai-data-lineage-provenance-trust]] — provenance ละเอียดกว่า
- [[2026-11-12-ai-governance-raci-who-owns-ai]] — ใครเป็นเจ้าของ kill switch และกติกา
- [[2026-12-08-data-governance-14-capabilities-connected]] — ฐาน data governance ที่ถูกต่อยอด
- [[2026-12-08-ai-security-eight-checkpoints]] — แผนเหตุการณ์ใช้ log จากด่าน monitoring
- [[2026-12-13-data-governance-evolves-into-ai-governance-lumay]] — ห้าอัปเกรดจาก data สู่ AI governance

## ภาคผนวก
### โครงสร้างภาพ
พื้นขาว หัวเรื่องดำ + "AI Governance" สีม่วง สามคอลัมน์ WHAT YOU HAVE (การ์ดขาวกรอบเทา ภาพเส้น) · UPGRADE (วงเลข 01–05 คนละสี + ลูกศรเส้นประ) · WHAT YOU ADD (การ์ดพาสเทล ม่วง ฟ้า เขียว ส้ม ชมพู แถบซ้ายสีเข้ม)
### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| มาตรา 4 EU AI Act กำหนดให้บริษัทที่ใช้ AI ดูแลให้พนักงานมี AI literacy | ✅ ยืนยัน ใช้บังคับตั้งแต่ 2 ก.พ. 2025 กับ providers และ deployers · ไม่บังคับให้วัดผลความรู้ · เรื่องบทลงโทษยังตีความต่างกัน | [EC AI literacy Q&A](https://digital-strategy.ec.europa.eu/en/faqs/ai-literacy-questions-answers), [CMS](https://cms.law/en/cze/legal-updates/compulsory-or-optional-ai-literacy-a-central-component-of-compliance-with-ai-act) |
### แหล่งอ้างอิง
- ภาพและโพสต์ "Turn Data Governance Into AI Governance" — Habib Shaikh

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว:**
- หัวรอง: You don't need to start over. Stretch what you already run. · คอลัมน์ WHAT YOU HAVE · UPGRADE · WHAT YOU ADD
- Data Policy (Sets how data is collected, kept and shared, signed off by legal · Collect → Keep → Share) → 01 EXTENDS POLICY · AI Use Rules (Clear rules for what AI may and may not do.)
- Data Lineage (Tracks data from source to dashboard and flags unverified sources.) → 02 EXTENDS LINEAGE · AI Data Provenance (Traces training, prompt and RAG data, plus consent.)
- Third-Party Review (Contracts and security reviews before any data partner is onboarded.) → 03 EXTENDS REVIEWS · AI Vendor Checks (Do they train on your data? Where is it hosted?)
- Breach Playbook (Escalate, notify regulators and customers, then fix the root cause.) → 04 EXTENDS PLAYBOOK · AI Incident Plan (Covers harmful outputs and leaks, with a kill switch. · KILL)
- Privacy Training (Role-based courses on handling data safely, with completion tracked.) → 05 EXTENDS TRAINING · AI Literacy (Safe prompting and model limits, per EU AI Act Art. 4.)

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `you extend what already works instead of starting from zero` — ต่อยอดสิ่งที่ใช้ได้แทนเริ่มจากศูนย์
2. `a long policy nobody reads, so keep it to one page` — นโยบายยาวไม่มีใครอ่าน เหลือหนึ่งหน้า
3. `Decide now who can switch off a model or an agent` — ตัดสินตอนนี้ว่าใครปิดโมเดลหรือ agent ได้
4. `reuses people and habits you already trust` — ใช้คนและนิสัยที่ไว้ใจอยู่แล้ว

**อ้างตรง:** "treat AI governance as an extension of data governance, not a new department."
**อ้างอิง:** Habib Shaikh · Turn Data Governance Into AI Governance · ลิงก์ไม่ระบุ · เห็น 2026-12-08
