---
title: Probabilistic AI in a Deterministic World — AI คิด กติกาคุม ระบบเดิมทำ
source: Infographic + post "Probabilistic AI in a Deterministic World — A practical architecture to use AI for intelligence and insights, with governed and precise execution" (ผู้เขียนไม่ระบุ)
source_date: 2026-12
captured: 2026-12-14
type: image + post
tags: [#AI-architecture, #banking, #governance, #deterministic]
related: [[2026-12-06-th8-sme-core-reference-architecture]], [[2026-11-17-decision-models-plus-llms]], [[2026-12-13-openai-azure-agentic-architecture]], [[2026-11-17-ai-replayability]], [[2026-12-15-erp-to-erx]], [[2026-12-15-core-banking-ea-strategy]], [[2026-12-16-agentic-ai-governance-quick-guide]], [[2026-12-16-shadow-agents-to-governed-agents]], [[2026-12-16-erp-to-erx-five-questions-ladder]], [[2026-12-16-great-compression-mechanical-work]]
---

# Probabilistic AI in a Deterministic World — AI คิด กติกาคุม ระบบเดิมทำ

**Replica TH8 theme:** [2026-12-14-probabilistic-ai-deterministic-th8.html](../assets/2026-12-14-probabilistic-ai-deterministic-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-14-probabilistic-ai-deterministic-th8.html)

**Infographic:** [2026-12-14-probabilistic-ai-deterministic-infographic.html](../assets/2026-12-14-probabilistic-ai-deterministic-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-14-probabilistic-ai-deterministic-infographic.html)

**Infographic ฉบับผู้บริหาร:** [2026-12-15-llm-vs-code-infographic.html](../assets/2026-12-15-llm-vs-code-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-15-llm-vs-code-infographic.html)

**Infographic ฉบับผู้บริหาร (แบบ replica):** [2026-12-15-llm-vs-code-poster-th8.html](../assets/2026-12-15-llm-vs-code-poster-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-15-llm-vs-code-poster-th8.html)

## คำถาม
AI ตอบไม่เหมือนเดิมทุกครั้ง แต่การโอนเงินและบัญชีแยกประเภทต้องถูกต้องทุกครั้ง จะใช้ AI ในระบบแบบนี้อย่างไรโดยไม่เสี่ยง

## เข้าใจใน 2 นาที
**ฉาก (ตัวอย่างสมมติ):** ธนาคารแห่งหนึ่งได้รับแจ้งว่าลูกค้าถูกหักเงินซ้ำสองครั้ง 25,000 บาท AI อ่านคำร้อง ไล่ดูรายการและ log ของระบบ แล้วเสนอว่า "รายการที่สองเป็นการส่งซ้ำ ควรคืนเงิน" แต่ AI ไม่ได้กดคืนเงินเอง กติกาตรวจว่าเป็นรายการซ้ำจริงตามเกณฑ์ ยอดเกินวงเงินที่ต้องให้คนอนุมัติ พนักงานอนุมัติ แล้วระบบ core banking เดิมทำการคืนเงินและบันทึกบัญชีแบบเดิมทุกประการ

**แก่น:** ภาพแบ่งสถาปัตยกรรมเป็นสามชั้น ระหว่าง input ขององค์กร (เอกสาร/คำขอ · ข้อมูลธุรกรรม · event จากระบบและ API · การแจ้งเตือนการปฏิบัติงาน) กับผลลัพธ์ทางธุรกิจ:
1. **AI Intelligence Layer (probabilistic):** ตีความ · สืบหาสาเหตุ · ทำนายและแนะนำ · วางแผนและประสานงาน
2. **Governance & Control Layer:** นโยบายและกฎธุรกิจ · การอนุมัติ/human-in-the-loop · ความเสี่ยงและ guardrails · audit และการตรวจย้อน
3. **Deterministic Execution Layer:** ประมวลผลการชำระเงิน · core banking และ ledger · การเชื่อมระบบ · งานโครงสร้างพื้นฐาน

ผลที่ได้: แก้ปัญหาเร็วขึ้น แม่นขึ้น ลดแรงงาน และควบคุมได้ดีขึ้น สรุปของภาพ: AI สำหรับการให้เหตุผล · governance สำหรับการควบคุม · ระบบ deterministic สำหรับการทำงานที่ต้องแม่นยำ

### 3 เรื่องที่ต้องจำ
1. **AI เสนอ ไม่ได้ลงมือในระบบที่ต้องถูกต้อง** — ในฉาก: AI สรุปว่าเป็นรายการซ้ำ แต่การคืนเงินทำโดย core banking
2. **ชั้นกลางคือที่ตัดสิน** — กฎ การอนุมัติ ความเสี่ยง และ audit อยู่นอก AI ตรงกับหลัก "AI เสนอ กติกาตัดสิน" — ในฉาก: ยอด 25,000 บาทเกินวงเงินอัตโนมัติ จึงต้องมีคนอนุมัติ
3. **เลือกที่ใช้ AI ตามความต้องการความถูกต้อง** — ที่ต้องใช้เหตุผล (อ่านคำร้อง หาสาเหตุ) ใช้ AI · ที่ห้ามผิด (เงินต้องเข้าครั้งเดียว บัญชีต้องลงตัว) ใช้ระบบเดิม

### เล่าต่อใน 1 นาที
AI คิดแบบความน่าจะเป็น ตอบต่างกันได้ แต่ระบบการเงินต้องถูกทุกครั้ง ภาพนี้เสนอให้แยกเป็นสามชั้น AI ทำหน้าที่อ่าน วิเคราะห์ และเสนอ ชั้นกลางมีกฎ การอนุมัติ และ audit ตัดสินว่าข้อเสนอผ่านไหม แล้วระบบเดิมอย่าง core banking เป็นคนลงมือ ผลคือได้ความเร็วของ AI โดยไม่เสียความแม่นยำของระบบเดิม

### ทำพรุ่งนี้
เลือก use case AI หนึ่งตัว เขียนว่าขั้นไหน AI ทำ ขั้นไหนกฎตัดสิน และระบบไหนเป็นคนลงมือ ถ้ามีขั้นที่ AI สั่งระบบเงินได้ตรง ให้ย้ายขั้นนั้นไปผ่านชั้นกลาง

## เจาะลึก
### ภาพในหนึ่งตาราง
| ส่วน | รายการ |
|---|---|
| Enterprise Inputs | Documents / Requests · Transaction Data · System & API Events · Operational Alerts |
| AI Intelligence Layer (Probabilistic) | Interpret & Understand · Investigate & Diagnose · Predict & Recommend · Plan & Orchestrate |
| Governance & Control Layer | Policy & Business Rules · Approval / Human-in-the-Loop · Risk & Guardrails · Audit & Traceability |
| Deterministic Execution Layer | Payment Processing · Core Banking & Ledger · System Integration · Infrastructure Operations |
| Business Outcomes | Faster Resolution · Higher Accuracy · Lower Operational Effort · Improved Reliability & Control |
| The Right Balance | AI for reasoning · Governance for control · Deterministic systems for precise execution |

### ต้นฉบับพูด vs เราตีความ
- **ต้นฉบับ (โพสต์):** การชำระเงินต้อง settle ถูกต้อง ledger ต้องลงตัว ห้ามประมวลผลซ้ำ ใช้ AI ที่ต้องใช้เหตุผล ใช้ระบบ deterministic ที่ความถูกต้องต่อรองไม่ได้
- **(ความเห็น):** ตรงกับ [[2026-12-06-th8-sme-core-reference-architecture]] "AI เสนอ กติกาตัดสิน บัญชีไม่แก้ทับ" ที่ต้องเพิ่มคือ idempotency key ที่ชั้นการลงมือ เพื่อกันการคืนเงินซ้ำเมื่อมีการ retry

### มุมวิพากษ์
- "Higher Accuracy" และ "Faster Resolution" ไม่มีตัวเลขในภาพ
- ภาพไม่บอกว่า AI ผิดแล้วจะรู้ได้อย่างไร (eval, การสุ่มตรวจ) ซึ่งชั้น governance ต้องมี

### นำไปใช้
- **ฝ่ายปฏิบัติการ** · ตัดสินวงเงินที่ต้องมีคนอนุมัติ · วัดเวลาปิดเรื่องร้องเรียน (ต้องวัดก่อน)
- **ฝ่ายความเสี่ยง / compliance** · ตัดสินกฎในชั้นกลาง · วัดสัดส่วนข้อเสนอ AI ที่ถูกปฏิเสธ
- **ทีม core banking** · ตัดสินว่า AI เรียก API ไหนได้ (อ่านอย่างเดียว) · วัดจำนวนรายการซ้ำที่เกิดจากการ retry

### คนฟังอาจถาม
1. ถ้าทุกอย่างต้องผ่านคน จะเร็วขึ้นได้อย่างไร → ให้กฎอนุมัติอัตโนมัติเฉพาะเคสความเสี่ยงต่ำ คนดูเฉพาะเคสที่เกินเกณฑ์
2. AI ใช้กับ ledger ได้ไหม → อ่านเพื่อวิเคราะห์ได้ แต่การเขียนผ่านระบบเดิมเท่านั้น

## อภิธานศัพท์
| คำ | ความหมาย |
|---|---|
| Probabilistic | ผลลัพธ์อิงความน่าจะเป็น ข้อมูลเดียวกันอาจได้คำตอบต่างกัน |
| Deterministic | ข้อมูลเดียวกันได้ผลเดียวกันทุกครั้ง ตรวจซ้ำได้ |
| Idempotency | การทำซ้ำคำสั่งเดิมไม่ทำให้ผลเกิดซ้ำ เช่นโอนเงินครั้งเดียวแม้ส่งคำสั่งสองรอบ |

## ทบทวนความจำ
1. สามชั้นในภาพ → AI intelligence (probabilistic) · governance & control · deterministic execution
2. ชั้น governance มีสี่อะไร → กฎ · การอนุมัติ/HITL · ความเสี่ยงและ guardrails · audit และการตรวจย้อน
3. ชั้นลงมือมีอะไร → payment · core banking & ledger · system integration · infrastructure operations
4. The Right Balance → AI ให้เหตุผล · governance ควบคุม · deterministic ลงมือแม่นยำ
5. ตัวอย่างที่ความถูกต้องต่อรองไม่ได้ตามโพสต์ → settle ถูก · ledger ลงตัว · ไม่ประมวลผลซ้ำ

## เชื่อมโยง
- [[2026-12-06-th8-sme-core-reference-architecture]] — AI เสนอ กติกาตัดสิน บัญชีไม่แก้ทับ
- [[2026-11-17-decision-models-plus-llms]] — decision model คู่กับ LLM
- [[2026-12-13-openai-azure-agentic-architecture]] — สถาปัตยกรรม agent ระดับองค์กร
- [[2026-11-17-ai-replayability]] — replay เพื่อตรวจย้อน
- [[2026-12-15-erp-to-erx]] — ERX ต้องแยก AI คิด กติกาตัดสิน ระบบเดิมลงมือ
- [[2026-12-15-core-banking-ea-strategy]] — AI ช่วยคิด core ลงมือ
- [[2026-12-16-agentic-ai-governance-quick-guide]] — ให้ LLM เสนอ ให้กติกาตัดสิน
- [[2026-12-16-shadow-agents-to-governed-agents]] — กติกาอยู่ในโค้ด ให้ LLM เสนอ ให้ระบบตัดสิน
- [[2026-12-16-erp-to-erx-five-questions-ladder]] — ให้ AI เสนอ ให้กติกาตัดสิน
- [[2026-12-16-great-compression-mechanical-work]] — ให้ AI เสนอ ให้กติกาตัดสิน

## ภาคผนวก
### ตรวจข้อเท็จจริง
| ข้อความ | สถานะ | แหล่ง |
|---|---|---|
| ภาพเป็นกรอบสถาปัตยกรรม ไม่มีตัวเลขหรือสถิติให้ตรวจ | ⚠️ ความเห็นของผู้เขียน · ผู้เขียนไม่ระบุ | ภาพต้นฉบับ |

## ถ้อยคำจากต้นฉบับ
- ชื่อ: "Probabilistic AI in a Deterministic World" · ซับ: "A practical architecture to use AI for intelligence and insights, with governed and precise execution"
- Enterprise Inputs: Documents / Requests · Transaction Data · System & API Events · Operational Alerts
- AI Intelligence Layer | Probabilistic: Interpret & Understand · Investigate & Diagnose · Predict & Recommend · Plan & Orchestrate
- Governance & Control Layer: Policy & Business Rules · Approval / Human-in-the-Loop · Risk & Guardrails · Audit & Traceability
- Deterministic Execution Layer: Payment Processing · Core Banking & Ledger · System Integration · Infrastructure Operations
- Business Outcomes: Faster Resolution · Higher Accuracy · Lower Operational Effort · Improved Reliability & Control
- THE RIGHT BALANCE: AI for reasoning | Governance for control | Deterministic systems for precise execution
