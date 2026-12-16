---
title: Governed autonomy — ทำได้ ไม่ได้แปลว่าได้รับอนุญาต (Agent Orchestration Manager, Pedro Miguel Pereira)
source: "Beyond Agent Orchestration — The Architecture of Governed Autonomy" (Enterprise Agentic AI · Part II) — Pedro Miguel Pereira, Enterprise AI & Data Executive — LinkedIn post + infographic (แนบโดยผู้ใช้)
captured: 2026-12-13
type: infographic
tags: [#agentic-AI, #AI-governance, #orchestration, #validation]
related: [[2026-12-13-agent-reasoning-vs-privileged-execution]], [[2026-12-13-defense-in-depth-autonomous-agents]], [[2026-11-11-multi-agent-orchestration-vs-swarm]], [[2026-11-23-gartner-boat-orchestration]], [[2026-12-13-should-this-task-be-an-ai-agent]], [[2026-12-15-agentic-orchestration-when-not-to]], [[2026-12-16-agentic-ai-governance-quick-guide]]
---

# Governed autonomy — agent ทำได้ ไม่ได้แปลว่าได้รับอนุญาตให้ทำ

**Replica TH8 theme:** [2026-12-13-governed-autonomy-aom-th8.html](../assets/2026-12-13-governed-autonomy-aom-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-governed-autonomy-aom-th8.html)

**Infographic:** [2026-12-13-governed-autonomy-infographic.html](../assets/2026-12-13-governed-autonomy-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-governed-autonomy-infographic.html)

## คำถาม
ถ้าองค์กรมี agent หลายตัวทำงานต่อกันได้แล้ว อะไรทำให้มั่นใจว่าทุกการกระทำได้รับอนุญาต มีเหตุผล และมีคนอื่นตรวจซ้ำได้

## เข้าใจใน 2 นาที
**ฉาก (ตัวอย่างสมมติ):** บริษัทประกันแห่งหนึ่งใช้ agent สามตัวทำเคลมรถ: ตัวแรกอ่านเอกสาร ตัวที่สองประเมินความเสียหาย ตัวที่สามเตรียมจ่ายเงิน agent ตัวที่สามมี API จ่ายเงินอยู่ในมือ จึง "จ่ายได้" เคลมหนึ่งประเมินไว้ **38,000 บาท** ซึ่งเกินเพดานจ่ายอัตโนมัติ 30,000 บาท ใน AOM สัญญาความรับผิดชอบของ agent จ่ายเงินระบุว่าจ่ายเองได้ไม่เกิน 30,000 บาท policy จึงส่งเรื่องให้เจ้าหน้าที่อนุมัติ เมื่ออนุมัติแล้วระบบออกสิทธิ์ชั่วคราวเฉพาะเคลมนี้ จ่ายเงิน บันทึกหลักฐานทุกขั้น และมีชุดตรวจอิสระเช็กว่ายอดจ่ายตรงกับใบประเมิน

**แก่น:** Pedro Miguel Pereira เสนอว่าอนาคตของ AI องค์กรไม่ใช่การมี agent อิสระจำนวนมาก แต่คือ **สถาปัตยกรรมของอิสระที่ถูกกำกับ (governed autonomy)** เขาวาด Agent Orchestration Manager (AOM) เป็นศูนย์กลางที่รับปัจจัยเชิงกลยุทธ์ห้าอย่าง แล้วกระจายเป็นแปดความสามารถ โดยมีการตรวจอิสระเจ็ดแบบคุมอยู่ใต้ทั้งหมด

### 3 เรื่องที่ต้องจำ
1. **ทำได้ ≠ ได้รับอนุญาต** — การที่ agent มีเครื่องมือทำบางอย่างได้ ไม่ได้แปลว่าได้รับอนุญาตให้ทำ อนุญาตต้องมาจาก policy สัญญาความรับผิดชอบ และสิทธิ์แบบทันเวลา (just-in-time) ในฉาก: มี API จ่ายเงิน แต่ 38,000 บาทเกินสัญญา จึงต้องมีคนอนุมัติ
2. **AOM = รับกลยุทธ์ → กระจายเป็นแปดความสามารถ** — ขาเข้า: เป้าหมายธุรกิจ · ระดับความเสี่ยงที่รับได้ · เจตนาของคน · นโยบายและข้อจำกัด · ข้อมูลและความรู้ที่เชื่อถือได้ ขาออก: ตัวตนและบริบทของ agent · orchestration · บังคับใช้ policy แบบ dynamic · สัญญาความรับผิดชอบ · สิทธิ์แบบ just-in-time · การเรียกเครื่องมือภายใต้กำกับ · หลักฐานและการย้อนรอย · คนเป็นเจ้าของการตัดสินใจ
3. **ผ่านเทสต์ ≠ ไม่มีข้อบกพร่อง** — ทำสำเร็จไม่ได้พิสูจน์ว่าถูก และผ่านเทสต์แค่บอกว่าครอบสถานการณ์ที่กำหนดไว้ จึงต้องตรวจอิสระโดยออกแบบไว้ตั้งแต่ต้น: acceptance criteria · negative testing · referential integrity · bidirectional traceability · deterministic validation · evidence-based verification · human ownership ในฉาก: จ่ายสำเร็จยังต้องตรวจว่ายอดตรงใบประเมินและเลขเคลมอ้างถึงกันถูก

### เล่าต่อใน 1 นาที
"การ orchestrate agent หลายตัวเป็นแค่ครึ่งเดียว อีกครึ่งคือพิสูจน์ได้ว่าทุกการกระทำได้รับอนุญาต มีเหตุผล และตรวจซ้ำได้ ตัวอย่างคือ agent จ่ายเคลมที่มี API จ่ายเงินในมือ เคลม 38,000 บาทเกินเพดาน 30,000 ตามสัญญาความรับผิดชอบของมัน จึงต้องให้คนอนุมัติ แล้วได้สิทธิ์ชั่วคราวเฉพาะเคลมนั้น จ่ายแล้วยังมีชุดตรวจอิสระเช็กว่ายอดตรงใบประเมิน หลักคือ ทำได้ไม่ได้แปลว่าได้รับอนุญาต และผ่านเทสต์ไม่ได้แปลว่าไม่มีข้อบกพร่อง"

### ทำพรุ่งนี้
เลือก agent หนึ่งตัวที่มีเครื่องมือเขียนข้อมูล แล้วเขียน "สัญญาความรับผิดชอบ" สามบรรทัด: ทำอะไรได้ (scope) · ต้องทำอะไรเสมอ (obligation) · ใครรับผิดเมื่อพลาด (accountability)

## เจาะลึก

### โครงของต้นฉบับ
- หัว "Enterprise Agentic AI · Part II" · ชื่อ "Beyond Agent Orchestration" · รอง "The Architecture of Governed Autonomy"
- ซ้าย "Enterprise Strategic Inputs" ห้าข้อ → กลาง "AOM — Agent Orchestration Manager — Orchestrate · Govern · Execute" → ขวาแปดความสามารถ พร้อมคำย่อยสามคำต่อข้อ
- แถบ "Independent Validation by Design" เจ็ดข้อ · แถบหลักการ · ลิงก์ผลงานสามช่อง · ชื่อและตำแหน่งผู้เขียน
- โพสต์บอกว่าตอนต่อไป Part III คือ "The Responsibility Contract"

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| An agent's ability to perform an action does not constitute authorization to execute it | ตรงกับ Intelligence ≠ Authority และ "agent เสนอ กฎตัดสิน" ในโน้ตก่อนหน้า |
| Responsibility Contracts — scope · obligations · accountability | คล้าย job description ที่ระบบบังคับใช้ได้ เป็นจุดที่ใหม่กว่ากรอบอื่น (อนุมาน) |
| Successful execution does not automatically establish correctness | ต้องแยกการตรวจผลออกจากตัวที่ลงมือ (ความเห็น) |
| Passing tests demonstrates coverage of defined scenarios — not the absence of defects | แนวคิดเดียวกับหลักของ Dijkstra ที่ว่าเทสต์แสดงว่ามีบั๊กได้ แต่พิสูจน์ว่าไม่มีบั๊กไม่ได้ (อนุมาน) |

### ไล่แปดความสามารถในฉากเดียว (ตัวอย่างสมมติ)
| ความสามารถ | คำย่อยในภาพ | เคลม 38,000 บาท |
|---|---|---|
| Agent Identity & Context | Roles · Goals · Memory · Knowledge | agent จ่ายเงินมีบทบาทและเป้าหมายชัด |
| Intelligent Orchestration | Planning · Coordination · Multi-agent | ส่งงานต่อ อ่านเอกสาร → ประเมิน → จ่าย |
| Dynamic Policy Enforcement | Guardrails · Allow/Deny · Escalation | เกิน 30,000 → escalate |
| Responsibility Contracts | Scope · Obligations · Accountability | จ่ายเองได้ ≤ 30,000 · ต้องแนบใบประเมิน |
| Just-in-Time Authorization | Contextual · Time-bound · Least privilege | สิทธิ์จ่ายเฉพาะเคลมนี้ 15 นาที |
| Governed Tool Execution | APIs · Services · Controlled actions | API จ่ายเงินรับเฉพาะเลขเคลมที่อนุมัติ |
| Evidence Chain & Traceability | Provenance · Audit trail · Explainability | ใบประเมิน → คำตัดสิน → ผู้อนุมัติ → การจ่าย ต่อกันครบ |
| Human Decision Ownership | Approval · Intervention · Revocation | เจ้าหน้าที่อนุมัติ และถอนสิทธิ์ได้ |

### มุมวิพากษ์
- **AOM เป็นวิสัยทัศน์ของผู้เขียน** — ยังไม่ใช่ผลิตภัณฑ์หรือมาตรฐานที่ตรวจสอบได้ โพสต์ชวนไปดูผลงานส่วนตัวของเขา
- **รวมศูนย์ไว้ที่ AOM ตัวเดียว** — ถ้า AOM ทั้ง orchestrate และ govern เอง จะขัดกับหลักแยกผู้ตัดสินออกจากผู้ทำ (ความเห็น) ควรแยก policy engine และตัวตรวจอิสระออกจาก orchestrator
- **ข้อดี** — ระบุชัดว่าการตรวจต้องอิสระและออกแบบไว้ตั้งแต่ต้น พร้อมเจ็ดวิธีที่จับต้องได้ โดยเฉพาะ negative testing และ referential integrity ที่มักถูกลืม

### นำไปใช้
- **เจ้าของกระบวนการ (เช่น ฝ่ายสินไหม)** · ตัดสินเพดานและ obligation ในสัญญาความรับผิดชอบของ agent · วัดสัดส่วนงานที่ escalate และเหตุผล
- **ทีม QA / validation** · ตัดสินชุด negative test และกฎ referential integrity ที่ต้องผ่านก่อนปล่อย · วัดจำนวนข้อบกพร่องที่หลุดถึง production (ต้องวัดก่อน)
- **สถาปนิก** · ตัดสินให้ orchestrator แยกจาก policy engine และตัวตรวจ · วัดสัดส่วนการกระทำที่มี evidence chain ครบ

### คนฟังอาจถาม
1. Responsibility contract ต่างจาก policy อย่างไร → policy เป็นกฎขององค์กรใช้กับทุกตัว contract ผูกกับ agent ตัวเดียวว่ารับผิดชอบอะไร (อนุมาน · ผู้เขียนจะอธิบายใน Part III)
2. Deterministic validation คืออะไร → ตรวจด้วยกฎที่ให้ผลเหมือนเดิมทุกครั้ง เช่น ยอดจ่าย = ยอดประเมิน ไม่ใช้โมเดลตรวจโมเดล
3. ต้องทำครบแปดข้อไหม → เริ่มจากสัญญาความรับผิดชอบ สิทธิ์แบบ just-in-time และ evidence chain กับ agent ที่แตะเงินก่อน (ความเห็น)

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Governed autonomy | ให้ระบบ AI คิด ตัดสินใจ และลงมือได้ ภายใต้เงื่อนไขที่พิสูจน์ได้ว่าได้รับอนุญาตและตรวจซ้ำได้ | อิสระที่มีกรอบ | ขยาย automation ได้โดยไม่เสียการควบคุม | จ่ายเองได้ ≤ 30,000 บาท | ให้อิสระก่อน ค่อยคิดเรื่องกรอบ |
| Agent Orchestration Manager (AOM) | ศูนย์กลางที่ผู้เขียนเสนอ รับปัจจัยเชิงกลยุทธ์แล้วประสาน กำกับ และสั่งงาน agent | ผู้จัดการทีม agent | จุดเดียวที่ผูกกลยุทธ์กับการทำงานของ agent | ส่งงานเคลมระหว่างสาม agent | ให้ AOM ตัดสินและตรวจตัวเอง |
| Responsibility contract | ข้อกำหนดต่อ agent หนึ่งตัว: ขอบเขต หน้าที่ และผู้รับผิด | job description ที่ระบบบังคับใช้ | รู้ว่า agent ไหนรับผิดอะไร | ต้องแนบใบประเมินทุกครั้งที่จ่าย | เขียนไว้ในเอกสารแต่ระบบไม่บังคับ |
| Evidence chain | หลักฐานที่ต่อกันตั้งแต่ข้อมูลต้นทางถึงการกระทำ | สายโซ่ใบเสร็จ | พิสูจน์ได้ว่าทำไมทำ ใครอนุมัติ | ใบประเมิน → อนุมัติ → จ่าย | เก็บ log แยกกันจนต่อกันไม่ได้ |
| Negative testing | ทดสอบด้วยกรณีที่ควรถูกปฏิเสธ | ลองทำสิ่งที่ห้าม | ยืนยันว่ารั้วทำงานจริง | ลองจ่าย 38,000 โดยไม่มีอนุมัติ ต้องถูกบล็อก | เทสต์แต่ทางที่สำเร็จ |

[[glossary#JIT credentials]] · [[glossary#Policy Engine (PE)]] · [[glossary#Kill switch]] · [[glossary#Orchestrator-workers]]

## ทบทวนความจำ
1. หลักสามประโยคของผู้เขียนคืออะไร → ทำได้ไม่ใช่ได้รับอนุญาต · ทำสำเร็จไม่ได้พิสูจน์ว่าถูก · ผ่านเทสต์ไม่ได้แปลว่าไม่มีข้อบกพร่อง
2. ปัจจัยเชิงกลยุทธ์ห้าอย่างที่เข้า AOM คืออะไร → Business objectives · Risk appetite · Human intent · Policies & constraints · Authoritative data & knowledge
3. Responsibility contract มีสามส่วนอะไร → Scope · Obligations · Accountability
4. Just-in-time authorization มีสามคุณสมบัติอะไร → Contextual · Time-bound · Least privilege
5. การตรวจอิสระเจ็ดแบบมีอะไร → Acceptance criteria · Negative testing · Referential integrity · Bidirectional traceability · Deterministic validation · Evidence-based verification · Human ownership

## เชื่อมโยง
- [[2026-12-13-agent-reasoning-vs-privileged-execution]] — Intelligence ≠ Authority
- [[2026-12-13-defense-in-depth-autonomous-agents]] — แปดชั้นป้องกันรอบ agent
- [[2026-11-11-multi-agent-orchestration-vs-swarm]] — orchestrator กับ swarm
- [[2026-11-23-gartner-boat-orchestration]] — BPMN คุมขั้นตอน DMN คุมกฎ agent คิด คนตัดสิน
- [[2026-12-13-should-this-task-be-an-ai-agent]] — ผ่านเทสต์ไม่ได้แปลว่าไม่มีข้อบกพร่อง
- [[2026-12-15-agentic-orchestration-when-not-to]] — ทำได้ ≠ ได้รับอนุญาต
- [[2026-12-16-agentic-ai-governance-quick-guide]] — ระดับความอิสระของ agent

## ภาคผนวก
### โครงสร้างภาพ
พื้นกรมท่าเข้ม เส้นเรืองแสงฟ้า · ป้ายมุมซ้ายบนสีฟ้า "Enterprise Agentic AI · Part II" · ชื่อเรื่องขาวตัวใหญ่ รองฟ้า · ตัวหมากรุกคิงมุมขวาบน (ไม่ทำซ้ำ) · กล่องซ้ายห้าข้อ → กล่องกลาง AOM พร้อมเฟืองและชั้นเรืองแสง → แปดแถวขวาต่อด้วยเส้นวงเล็บ · แถบเจ็ดช่อง · แถบหลักการพร้อมไอคอน ! · สามช่องลิงก์ · ท้ายชื่อผู้เขียนและสาขา "From Strategy to Execution"

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง |
|---|---|---|
| ผู้เขียน Pedro Miguel Pereira ตำแหน่ง "Enterprise AI & Data Executive" | ตามที่ระบุในภาพ ไม่ได้ตรวจเพิ่ม | ภาพต้นฉบับ |
| AOM เป็นสถาปัตยกรรมเชิงแนวคิดของผู้เขียน | ⚠️ วิสัยทัศน์ส่วนตัว ไม่ใช่มาตรฐาน | — |
| "ผ่านเทสต์ไม่ได้พิสูจน์ว่าไม่มีข้อบกพร่อง" | หลักวิศวกรรมซอฟต์แวร์ทั่วไป (ความเห็นที่ยอมรับกว้าง) | — |

## ถ้อยคำจากต้นฉบับ
- หัว: "ENTERPRISE AGENTIC AI · PART II" · "Beyond Agent Orchestration" · "The Architecture of Governed Autonomy" · "The future of Enterprise AI is not a collection of autonomous agents. It is an architecture of governed autonomy."
- Enterprise Strategic Inputs: Business Objectives · Risk Appetite · Human Intent · Policies & Constraints · Authoritative Data & Knowledge
- กลาง: "AOM — Agent Orchestration Manager — Orchestrate · Govern · Execute"
- ขวา: Agent Identity & Context (Roles · Goals · Memory · Knowledge) · Intelligent Orchestration (Planning · Coordination · Multi-agent) · Dynamic Policy Enforcement (Guardrails · Allow/Deny · Escalation) · Responsibility Contracts (Scope · Obligations · Accountability) · Just-in-Time Authorization (Contextual · Time-bound · Least privilege) · Governed Tool Execution (APIs · Services · Controlled actions) · Evidence Chain & Traceability (Provenance · Audit trail · Explainability) · Human Decision Ownership (Approval · Intervention · Revocation)
- INDEPENDENT VALIDATION BY DESIGN: Acceptance Criteria · Negative Testing · Referential Integrity · Bidirectional Traceability · Deterministic Validation · Evidence-Based Verification · Human Ownership
- หลักการ: "An agent's ability to perform an action does not constitute authorization to execute it." · "And passing tests demonstrates coverage of defined scenarios — not the absence of defects."
- ลิงก์ผู้เขียน: Executive AI Portfolio · Professional Governance OS · Master Deck (24 pages) — pmiguel-ai.github.io
- ท้าย: Pedro Miguel Pereira · Enterprise AI & Data Executive | Deep Technical Leadership · "From Strategy to Execution"
