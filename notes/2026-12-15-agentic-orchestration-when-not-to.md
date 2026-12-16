---
title: Agentic AI orchestration — ต้องประสาน agent แค่ไหน และเมื่อไรไม่ควรมี
source: Agentic AI Orchestration — What, Why, When, How… and When Not To (An Enterprise Architecture Decision Framework) — ผู้เขียนไม่ระบุ — โพสต์ + ภาพที่ผู้ใช้แนบ
source_date: 2026
captured: 2026-12-15
type: infographic
tags: [#agentic-AI, #orchestration, #enterprise-architecture, #transaction-integrity]
related: [[2026-12-13-should-this-task-be-an-ai-agent]], [[2026-12-09-agent-durability-eleven-concepts]], [[2026-12-13-agent-reasoning-vs-privileged-execution]], [[2026-12-13-governed-autonomy-agent-orchestration-manager]], [[2026-12-13-right-ai-for-the-right-problem]], [[2026-12-15-gartner-application-centric-agentic-crm]], [[2026-12-15-grc-standards-and-controls]], [[2026-12-15-ontology-evolution-meaning-to-action]], [[2026-12-15-fde-launch-sequence]], [[2026-12-15-erp-to-erx]], [[2026-12-16-seven-layers-of-agentic-ai]]
---

# Agentic AI orchestration — ต้องประสาน agent แค่ไหน และเมื่อไรไม่ควรมี

**Infographic:** [2026-12-15-agentic-orchestration-when-not-to-infographic.html](../assets/2026-12-15-agentic-orchestration-when-not-to-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-15-agentic-orchestration-when-not-to-infographic.html)

**Replica TH8 theme:** [2026-12-15-agentic-orchestration-when-not-to-th8.html](../assets/2026-12-15-agentic-orchestration-when-not-to-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-15-agentic-orchestration-when-not-to-th8.html)

> **คำถามที่เรื่องนี้ตอบ:** งานที่ให้ AI agent ทำ ต้องมีตัวประสานงาน (orchestrator) หรือหลาย agent ทุกครั้งไหม

## เข้าใจใน 2 นาที
ผู้ช่วย AI ตัวเดียวของร้านเครื่องใช้ไฟฟ้าออนไลน์ได้รับสองคำขอ คำขอแรก "พัดลมออร์เดอร์ A1024 อยู่ไหน" คำขอที่สอง "พัดลม 1,290 บาทที่ได้รับแตก ขอเปลี่ยนตัวใหม่ ไม่จ่ายเพิ่ม" เรื่องแรกเรียก API ขนส่งครั้งเดียวก็ตอบได้ เรื่องที่สองต้องเช็กเงื่อนไข จองสต็อก ออกใบส่งใหม่ รับของเสียคืน และปรับบัญชี ถ้าล่มกลางทางต้องทำต่อได้ไม่ซ้ำ (ตัวอย่างสมมติ)

แก่นคือ orchestration (การประสานว่าใครทำอะไร ลำดับไหน) เป็น "ความสามารถ" ที่เลือกใส่ตามงาน ไม่จำเป็นต้องเป็นแพลตฟอร์มแยก เหมือนงานในครัว ทอดไข่ใบเดียวไม่ต้องมีหัวหน้าครัว แต่จัดเลี้ยงร้อยคนต้องมีคนคุมจังหวะ และต้องมีคนตรวจจานก่อนออก

### 3 เรื่องที่ต้องจำ
1. **ไล่ถามจากง่ายไปยาก** — ไม่ใช่ทุกปัญหาต้องใช้ AI ไม่ใช่ทุกงาน AI ต้องเป็น agent ไม่ใช่ทุก agent ต้องมีหลายตัว และไม่ใช่ทุกระบบต้องมี orchestrator แยก · *ในฉากของเรา:* "ของอยู่ไหน" ใช้ API ตรง ไม่ต้องมี agent
2. **สี่คำถามกำหนดขนาด** — Complexity ต้องประสานแค่ไหน · Risk ต้องคุมและรับประกันแค่ไหน · Durability (ความทนทาน: ต้องเก็บสถานะและกู้คืนได้แค่ไหน) · Ownership ใครถือความรับผิดชอบการทำงาน จำนวน agent ไม่ใช่ตัวตัดสิน · *ในฉากของเรา:* การเปลี่ยนพัดลมเสี่ยงเรื่องเงินและสต็อก ต้องใช้กระบวนการที่คุมได้และกู้คืนได้ แม้มี agent ตัวเดียว
3. **ทำเสร็จในสายตา agent ยังไม่ใช่เสร็จจริง** — ประสานได้ไม่ได้แปลว่ามีสิทธิ์ ทำงานต่อได้หลังล่มไม่ได้แปลว่าธุรกรรมถูกต้อง agent บอกว่าสำเร็จไม่ได้แปลว่าธุรกิจสำเร็จ ต้องตรวจสิทธิ์และสถานะจริงที่จุดทำธุรกรรม (transaction boundary) แล้วยืนยันผลกับระบบหลัก · *ในฉากของเรา:* ก่อนตัดสต็อก ตรวจอีกครั้งว่าออร์เดอร์ยังเข้าเงื่อนไข สต็อกยังมี แล้วยืนยันใน ERP ว่าใบส่งออกจริงหนึ่งใบ

**คำช่วยจำ:** ไล่จากง่าย · สี่คำถามวัดขนาด · ตรวจที่ประตูธุรกรรม

### ระวัง
- อย่าเลือก framework ก่อนตอบสี่คำถาม ชื่อเครื่องมือในภาพเป็นตัวอย่าง ความสามารถทับซ้อนกัน
- ความซับซ้อนของสถาปัตยกรรมต้องจ่ายคืนด้วยข้อกำหนดหรือคุณค่า ไม่งั้นเป็นต้นทุนเปล่า

### เล่าต่อใน 1 นาที
> ผู้ช่วย AI ตัวเดียวได้สองคำขอ "ของอยู่ไหน" กับ "ขอเปลี่ยนพัดลมแตก" เรื่องแรกเรียก API ก็จบ เรื่องที่สองต้องจองสต็อก ออกใบส่ง รับของคืน ถ้าล่มกลางทางต้องทำต่อได้ ก่อนเลือกเครื่องมือ ให้ถามสี่ข้อ ซับซ้อนแค่ไหน เสี่ยงแค่ไหน ต้องทนทานแค่ไหน และใครรับผิดชอบ แล้วอย่าเชื่อว่า agent บอกว่าเสร็จคือเสร็จ ต้องตรวจสิทธิ์และสถานะจริงตอนจะทำธุรกรรม แล้วเช็กกับระบบหลัก เป้าหมายคือผลธุรกิจที่เชื่อถือได้ ด้วยความซับซ้อนน้อยที่สุด

### ทำพรุ่งนี้
สถาปนิกเอา use case agent ที่วางแผนไว้ มาให้คะแนนสี่ตัวขับ (ต่ำ/กลาง/สูง) ก่อนคุยเรื่องเครื่องมือ

---

## เจาะลึก
### โครงของต้นฉบับ
01 Establish necessity → 02 When not to → (กลาง) Architectural decision flow: Business objective → Four drivers → Architectural choices → Verified business outcomes → 03 Orchestration scope · Execution ownership · Deployment & operation → 04 Select technology by capability → 05 Govern, execute & verify → 06 Practical enterprise scenario → 07 Measure what matters → Key architectural insights · ป้ายทั้งหมดอยู่ใน "ถ้อยคำจากต้นฉบับ"

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| Orchestration is a capability, not necessarily a dedicated platform | ใช้ workflow engine หรือ BPM ที่มีอยู่ก่อนซื้อ orchestrator ใหม่ (อนุมาน) |
| Agent-led / Process-led / Hybrid | งานที่แตะเงินหรือสัญญาให้กระบวนการนำ agent เป็นผู้ช่วยในขั้น (ความเห็น) |
| Revalidate at the transaction boundary | คล้ายหลัก "agent เสนอ กฎตัดสิน" ในโน้ตเก่า (อนุมาน) |
| Measure: cost per verified outcome | วัดต้นทุนต่องานที่ยืนยันแล้ว ไม่ใช่ต่อ token หรือต่อการเรียก (เรียบเรียง) |

### มุมวิพากษ์
- ภาพแน่นมาก ผู้บริหารอ่านไม่จบ เหมาะกับสถาปนิกมากกว่า
- ไม่มีเกณฑ์ตัวเลขว่า "ต่ำ/สูง" ของแต่ละตัวขับคืออะไร ต้องตั้งเอง
- รายชื่อเครื่องมือจะล้าสมัยเร็ว ควรเช็กความเป็นปัจจุบันแยก
- ผู้เขียนไม่ระบุชื่อ จึงประเมินประสบการณ์ไม่ได้

### นำไปใช้
- **สถาปนิกองค์กร** · ตัดสินระดับ orchestration ต่อ use case ด้วยสี่ตัวขับ · วัดจำนวน use case ที่ใช้ของเดิมได้โดยไม่ซื้อใหม่
- **เจ้าของกระบวนการ** · ตัดสินว่าขั้นไหน agent นำ ขั้นไหนกระบวนการนำ · วัดอัตรางานที่ยืนยันผลในระบบหลักได้ (ต้องวัดก่อน)
- **การเงิน / ควบคุมภายใน** · ตัดสินจุดตรวจที่ transaction boundary · วัดจำนวนธุรกรรมซ้ำหรือผิดที่ถูกจับก่อนลงบัญชี

### คนฟังอาจถาม
- *หลาย agent ดีกว่า agent เดียวไหม* — ไม่เสมอ agent เดียวอาจต้องคุมการทำงานเข้มกว่าหลาย agent ที่ประสานเบา ๆ
- *durable execution พอสำหรับเรื่องเงินไหม* — ไม่พอ ทำต่อได้หลังล่มไม่รับประกันว่าไม่ทำซ้ำหรือถูกต้อง ต้องมีกลไกธุรกรรม เช่น idempotency
- *ใครควรเป็นเจ้าของการทำงาน* — ตามความเสี่ยง งานเสี่ยงสูงให้กระบวนการและคนที่รับผิดชอบเป็นเจ้าของ

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Agentic orchestration | การประสาน agent งาน เครื่องมือ และสถานะให้ทำงานตามลำดับ | หัวหน้าครัวคุมจังหวะ | กำหนดว่าใครทำอะไรเมื่อไร | เปลี่ยนสินค้าหลายขั้น | ซื้อแพลตฟอร์มก่อนรู้ว่าต้องใช้ |
| Transaction boundary | จุดที่การกระทำเปลี่ยนสถานะธุรกิจจริง | ประตูก่อนเงินหรือของขยับ | จุดตรวจสิทธิ์และสถานะล่าสุด | ก่อนตัดสต็อก | ตรวจตอนเริ่มอย่างเดียว |
| Durable execution | การทำงานที่เก็บสถานะ กู้คืนและทำต่อได้หลังล่ม | เกมที่เซฟไว้ | งานยาวไม่ต้องเริ่มใหม่ | รอของคืนสามวัน | คิดว่ากันธุรกรรมซ้ำได้ |
| Agent-led / Process-led execution | ใครนำการทำงาน: agent วางแผนเอง หรือ workflow กำหนด | คนขับเอง vs วิ่งตามราง | จับคู่ความเสี่ยงกับความยืดหยุ่น | สืบหาสาเหตุส่งช้า vs เปลี่ยนสินค้า | ให้ agent นำงานเงิน |
| Cost per verified outcome | ต้นทุนต่อผลลัพธ์ที่ยืนยันแล้ว | จ่ายเท่าไรต่องานที่เสร็จจริง | วัดความคุ้มของ agent | ต่อเคสเปลี่ยนสินค้าที่ปิดจริง | นับต่อการเรียกโมเดล |

**คำที่มีอยู่แล้ว:** [[glossary#Idempotency]] · [[glossary#Human in the loop]]

## ทบทวนความจำ
1. orchestration เป็นแพลตฟอร์มหรือความสามารถ → ความสามารถ ไม่จำเป็นต้องเป็นแพลตฟอร์มแยก
2. สี่ตัวขับการตัดสินใจ → Complexity · Risk · Durability · Ownership
3. ตัวเลขอะไรที่ไม่ใช่ตัวกำหนด → จำนวน agent
4. สามข้อแยกเมื่อ agent ทำธุรกรรม → ประสาน ≠ สิทธิ์ · ทนทาน ≠ ธุรกรรมถูกต้อง · agent สำเร็จ ≠ ธุรกิจสำเร็จ
5. ตรวจที่ไหนก่อนลงมือ → transaction boundary แล้วยืนยันกับระบบหลัก

## เชื่อมโยง
- [[2026-12-13-should-this-task-be-an-ai-agent]] — ด่านแรก "งานนี้ควรเป็น agent ไหม"
- [[2026-12-09-agent-durability-eleven-concepts]] — รายละเอียด durable execution
- [[2026-12-13-agent-reasoning-vs-privileged-execution]] — agent คิด ระบบอื่นถือสิทธิ์ลงมือ
- [[2026-12-13-governed-autonomy-agent-orchestration-manager]] — ทำได้ ≠ ได้รับอนุญาต
- [[2026-12-13-right-ai-for-the-right-problem]] — AI ห้าประเภท ตรงกับข้อ 01
- [[2026-12-15-gartner-application-centric-agentic-crm]] — task orchestration ใน CRM framework
- [[2026-12-15-grc-standards-and-controls]] — control activities ที่ transaction boundary ต้องสอดคล้อง
- [[2026-12-15-ontology-evolution-meaning-to-action]] — ขั้น Action ต้องตรวจสิทธิ์ที่จุดทำธุรกรรม
- [[2026-12-15-fde-launch-sequence]] — ขั้น 5 "ทางที่เบาที่สุด" ตรงกับ "เมื่อไรไม่ควรมี orchestration"
- [[2026-12-15-erp-to-erx]] — ลงมือข้ามระบบต้องตรวจสิทธิ์ที่จุดทำธุรกรรม
- [[2026-12-16-seven-layers-of-agentic-ai]] — เมื่อไม่ควรใช้ orchestration

## ภาคผนวก
### โครงสร้างภาพ
พื้นขาว หัวน้ำเงินเข้ม แผงมีเลข 01–07 สีประจำแผง (น้ำเงิน แดง ม่วง เขียว) กลางภาพเป็น decision flow แนวตั้ง ล่างสุดแถบน้ำเงินคำปิด

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| กรอบสี่ตัวขับและสามข้อแยก | ⚠️ ความเห็นของผู้เขียน ไม่ต้องตรวจ | โพสต์ที่ผู้ใช้แนบ |
| รายชื่อเครื่องมือ (OpenAI Agents SDK, LangGraph, Temporal, Camunda, MCP, A2A ฯลฯ) ยังเป็นปัจจุบัน | ⚠️ ยังไม่ได้ตรวจ ใช้ freshness-check แยก | ภาพที่ผู้ใช้แนบ |

### แหล่งอ้างอิง
- Agentic AI Orchestration — What, Why, When, How… and When Not To (โพสต์และภาพ ผู้เขียนไม่ระบุ)

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว:**
- Title: Agentic AI Orchestration — What, Why, When, How — and When Not To · An Enterprise Architecture Decision Framework · Orchestration is a capability, not necessarily a dedicated platform.
- 01 Establish necessity (Why): Traditional Software — Rules and processing · Machine Learning — Prediction and classification · Generative AI — Generation and interpretation · Agentic AI — Adaptive decisions and actions · If agents are justified: single or multiple agents?
- 02 When not to: Not every business problem requires AI · Not every AI solution requires agents · Avoid additional orchestration when existing capabilities are sufficient · Do not add architectural complexity unless it satisfies requirements or delivers value
- Decision flow: Business objective (Requirements · Constraints · Expected value) → Four architectural decision drivers: Complexity (How much coordination? Tasks · Dependencies · Context) · Risk (How much assurance? Impact · Authority · Controls) · Durability (How much persistence? State · Interruption · Recovery) · Ownership (Where should control reside? Domains · Processes · Accountability) → Architectural choices: Agent topology · Placement · Execution patterns · Behavior · Ownership · Topology · Choreography → Verified business outcomes (Reliable execution · Controlled risk · Measurable business value)
- 03 Orchestration scope: Agents · Tasks · Models · Knowledge & Memory · Context · State · Tools · Processes · Execution ownership: Agent-led · Process-led · Hybrid · Deployment & operation: Centralized · Hierarchical · Distributed · Federated · Adaptive execution
- 04 Select technology by capability: Agent SDKs & harnesses · Agent orchestration · Durable workflows · Managed platforms · Enterprise-native · Interoperability (MCP · A2A · APIs) · Integration & events · Reuse existing capabilities
- 05 Govern, execute & verify: Intelligence · Orchestration · Authority · Transaction integrity · Verification · Key distinctions: Coordination ≠ Authority · Durability ≠ Transaction Integrity · Agent Success ≠ Business Success · Revalidate current authority and relevant business state at the transaction boundary · Cross-cutting: Identity · Policies · Bounded Autonomy · Approvals · Durable State · Idempotency · Recovery · Observability · Evaluation
- 06 Practical enterprise scenario: Where is my order? → Direct API or embedded agent · Why is my delivery delayed? → Adaptive investigation · Replace my damaged product without extra cost → Authorized execution (eligibility, consent, inventory and authorized commit) · Resolve cross-platform fulfillment exceptions → Durable or federated coordination where justified
- 07 Measure what matters: Quality · Reliability · Performance · Scalability · Economics (Cost per verified outcome) · Risk & ROI
- Closing: The right intelligence. The right orchestration. The right level of control. · Minimum necessary complexity. Maximum sustainable business value.

**ข้อความสำคัญ (โพสต์):**
1. `Agent count alone does not determine orchestration requirements` — แปล: จำนวน agent ไม่ได้กำหนดขนาดการประสาน
2. `Agent harnesses, agent orchestration and business process orchestration address different architectural responsibilities` — แปล: สามชั้นมีหน้าที่ต่างกัน
3. `outcomes verified against authoritative systems` — แปล: ยืนยันผลกับระบบหลัก
4. `Knowing whether, when, where and how much to orchestrate is architectural judgment` — แปล: การตัดสินว่าควรประสานแค่ไหนคือวิจารณญาณของสถาปนิก

**อ้างตรง:** "Orchestration is an architectural capability, not necessarily a separate platform."
**อ้างอิง:** ผู้เขียนไม่ระบุ · Agentic AI Orchestration — What, Why, When, How… and When Not To · โพสต์ + ภาพ (ไม่มีลิงก์) · 2026
