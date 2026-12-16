---
title: สถาปัตยกรรม agent ที่พร้อมขึ้นระบบจริง — คำขอเดียวผ่านสิบด่าน
source: "Designing Production-Ready Agentic AI Architecture" — ผู้เขียนไม่ระบุ (ภาพ + โพสต์ LinkedIn ที่ผู้ใช้วาง)
source_date: unknown (เห็น 2026-12-08)
captured: 2026-12-08
type: infographic
tags: [#agentic-AI, #AI-security, #guardrails, #LangGraph, #AI-architecture]
related: [[2026-11-16-ai-agent-reference-architecture]], [[2026-12-01-ai-guardrails-working-layers]], [[2026-12-04-six-agent-design-patterns]], [[2026-12-08-agentic-loop-architecture-nine-parts]], [[2026-12-08-agent-devops-eight-stages]], [[2026-12-08-agenticrag-multi-tenant-support-platform]], [[2026-12-08-ai-agent-eight-layer-stack]], [[2026-12-16-agentic-ai-workflow-verified-result]]
---

# สถาปัตยกรรม agent ที่พร้อมขึ้นระบบจริง — คำขอเดียวผ่านสิบด่าน

**Infographic:** [2026-12-08-production-agentic-reference-architecture-infographic.html](../assets/2026-12-08-production-agentic-reference-architecture-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-08-production-agentic-reference-architecture-infographic.html)

**Infographic:** [2026-12-08-production-agentic-reference-architecture-replica.html](../assets/2026-12-08-production-agentic-reference-architecture-replica.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-08-production-agentic-reference-architecture-replica.html)

**Replica TH8 theme:** [2026-12-08-production-agentic-reference-architecture-th8.html](../assets/2026-12-08-production-agentic-reference-architecture-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-08-production-agentic-reference-architecture-th8.html)

> **คำถามที่เรื่องนี้ตอบ:** ถ้าจะเปิดให้ลูกค้าคุยกับ AI agent ผ่านเว็บจริง ต้องมีด่านอะไรบ้างระหว่างผู้ใช้กับโมเดล

## เข้าใจใน 2 นาที
ลูกค้าประกันพิมพ์ในเว็บว่า "เคลมรถผมถึงไหนแล้ว ขอเงินคืนค่าลากรถ 3,500 บาทด้วย" แล้วแนบเลขบัตรประชาชนมาในข้อความ คำขอนี้ต้องผ่านด่านกันโจมตี ยืนยันว่าเป็นเจ้าของกรมธรรม์จริง ปิดเลขบัตรก่อนถึงโมเดล ให้ agent วางแผน ค้นสถานะ และตรวจคำตอบ ส่วนการคืนเงินต้องรอเจ้าหน้าที่อนุมัติ แล้วตรวจคำตอบอีกรอบก่อนส่งกลับ (ตัวอย่างสมมติ)

แก่นคือการสร้าง agent เป็นเรื่องหนึ่ง การทำให้ปลอดภัย ขยายได้ เชื่อได้ และคุมต้นทุนได้เป็นอีกเรื่อง ภาพนี้วางคำขอหนึ่งรายการให้ไหลจากบนลงล่างผ่านด่านตามลำดับ มี monitoring คลุมทั้งเส้น เหมือนการขึ้นเครื่องบิน ตรวจบัตร ตรวจกระเป๋า ตรวจตั๋ว ก่อนถึงเครื่อง และมีกล้องดูตลอดทาง

### 3 เรื่องที่ต้องจำ
1. **ด่านก่อนถึง agent มีสี่ชั้น** — WAF + API Gateway (กรองคำขอและจำกัดอัตรา) → ยืนยันตัวตนและสิทธิ์ (OAuth2, JWT, RBAC) → input guardrails (ปิดข้อมูลส่วนบุคคล กัน prompt injection ตรวจรูปแบบ) → ตัวคุมสถานะและเส้นทาง (FastAPI + LangGraph) · *ในฉากของเรา:* เลขบัตรประชาชนถูกปิดก่อนเข้าโมเดล
2. **agent หลายตัวอยู่ใต้กรอบเดียว** — Planner, Research, Validator ทำงานภายใต้แถบเดียวกันคือ สิทธิ์ใช้เครื่องมือ · คนอนุมัติ · งบ แล้วจึงเรียก model gateway, RAG/tools (มีสิทธิ์เข้าถึง) และ Redis/DB (cache และสถานะ) · *ในฉากของเรา:* Research ค้นสถานะเคลมได้ แต่การคืนเงิน 3,500 บาทหยุดรอคน
3. **ด่านขาออกและการเฝ้าดูคลุมทั้งเส้น** — output guardrails ตรวจความถูกต้อง ปิดข้อมูล และตรวจว่าคำตอบมีหลักฐาน (grounding) ก่อนส่ง ส่วน LangSmith, Datadog, OpenTelemetry เก็บ trace ประเมิน และ audit ทุกขั้น · *ในฉากของเรา:* คำตอบที่อ้างวันที่ไม่มีในระบบถูกตีกลับ

**คำช่วยจำ:** สี่ด่านก่อนคิด · หลายมือในกรอบเดียว · ตรวจขาออก ดูทั้งเส้น

### ระวัง
- ต้นฉบับเองบอกว่าไม่ใช่ทุกปัญหาต้องใช้หลาย agent ให้เลือกระหว่าง workflow ธรรมดา agent เดียว หรือหลาย agent ตามความซับซ้อน ความปลอดภัย และต้นทุน
- ชื่อเครื่องมือ (FastAPI, LangGraph, Redis, LangSmith, Datadog) เป็นตัวเลือกหนึ่ง ไม่ใช่ข้อบังคับ หน้าที่ของแต่ละชั้นสำคัญกว่า

### เล่าต่อใน 1 นาที
> เปิด agent ให้ลูกค้าคุยจริง ไม่ใช่แค่ต่อโมเดลเข้าหน้าเว็บ ลองนึกถึงลูกค้าประกันที่ถามสถานะเคลมและขอเงินคืน แล้วพิมพ์เลขบัตรมาด้วย เรื่องแรก ก่อนถึงโมเดลต้องผ่านด่านกันโจมตี ยืนยันตัวตน และปิดข้อมูลส่วนตัว เรื่องที่สอง agent หลายตัวทำงานใต้สิทธิ์ งบ และการอนุมัติเดียวกัน การคืนเงินจึงรอคน เรื่องสุดท้าย คำตอบถูกตรวจอีกรอบก่อนส่ง และทุกขั้นมีร่องรอยให้ย้อนดู

### ทำพรุ่งนี้
สถาปนิกโซลูชันเอาแผนภาพ agent ที่มีอยู่มาวางเทียบสิบกล่องในภาพนี้ แล้ววงกล่องที่ยังไม่มีเจ้าของ

---

## เจาะลึก
### โครงของต้นฉบับ
User / Frontend → WAF + API Gateway → Authentication & Authorization → Input Guardrails → FastAPI + LangGraph → [Agent orchestration: Planner · Research · Validator / Tool authorization • Human approval • Budget] → Model gateway · RAG / Tools · Redis / DB → Output Guardrails → Final response · คลุมทั้งเส้น: LangSmith / Datadog / OpenTelemetry

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| how much autonomy an AI agent should have | เป็นการตัดสินต่อการกระทำ ไม่ใช่ต่อ agent ทั้งตัว (ความเห็น) |
| RAG / Tools: Access control | ค้นเจอแล้วต้องตรวจว่าผู้ใช้คนนี้มีสิทธิ์เห็นด้วย ไม่ใช่สิทธิ์ของ agent |
| Cost optimization through … execution budgets | งบต้องหยุดงานได้จริง ไม่ใช่แค่แจ้งเตือน |
| Not every business problem requires multiple agents | ตรงกับหลัก "เลือกแบบง่ายที่สุดที่ทำงานได้" |

### มุมวิพากษ์
- เส้นเป็นทางเดียวบนลงล่าง ไม่เห็นวนกลับเมื่อ Validator หรือ output guardrail ไม่ผ่าน (อนุมาน)
- ไม่มีตัวตนของ agent แยกจากผู้ใช้ เมื่อ agent เรียกระบบหลังบ้าน ใครเป็นคนทำ (ความเห็น)
- ไม่ได้บอกว่าคนอนุมัติที่ไหน อย่างไร และนานเท่าไร ซึ่งกระทบประสบการณ์ลูกค้ามาก

### นำไปใช้
- สถาปนิกโซลูชัน · ตัดสินว่ากล่องไหนใช้ของที่องค์กรมีอยู่ (WAF, IAM) · วัดจำนวนกล่องที่ไม่มีเจ้าของ
- เจ้าของบริการลูกค้า · ตัดสินเพดานที่ agent ทำได้เองกับที่ต้องอนุมัติ · วัดเวลารอการอนุมัติ (ต้องวัดก่อน)
- ทีม security · ตัดสินชุดทดสอบ prompt injection · วัดอัตราที่ด่านขาเข้าจับได้

### คนฟังอาจถาม
- **ทำไมต้องมีทั้ง input และ output guardrails** — ขาเข้ากันของอันตรายเข้าโมเดล ขาออกกันโมเดลพูดผิดหรือเผยข้อมูล คนละความเสี่ยง
- **ต้องใช้ LangGraph ไหม** — ไม่จำเป็น ต้องมีตัวคุมสถานะ เส้นทาง และขีดจำกัดการทำงาน จะใช้อะไรก็ได้
- **เริ่มยังไง** — วางแผนภาพของเราเทียบกับภาพนี้ แล้วเติมกล่องที่ไม่มีเจ้าของก่อนเปิดให้ลูกค้าใช้

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| WAF (Web Application Firewall) | ด่านกรองคำขอเว็บที่เป็นอันตราย | ยามหน้าประตู | กันโจมตีพื้นฐานก่อนถึงระบบ | บล็อกคำขอถี่ผิดปกติ | คิดว่า WAF กัน prompt injection ได้ |
| Input guardrail | ด่านตรวจข้อความก่อนเข้าโมเดล | ตรวจกระเป๋าก่อนขึ้นเครื่อง | ลดข้อมูลรั่วและการสั่งให้ agent ทำผิด | ปิดเลขบัตรประชาชน | ใช้คำต้องห้ามอย่างเดียว |
| Grounding (output) | ตรวจว่าคำตอบมีหลักฐานจากแหล่งที่ค้นมา | พูดอะไรต้องมีที่มา | ลดคำตอบที่แต่งขึ้น | วันที่ในคำตอบต้องอยู่ในระบบเคลม | ตรวจแค่รูปแบบ ไม่ตรวจเนื้อหา |
| Execution budget | เพดานจำนวนรอบ เวลา หรือ token ต่องาน | วงเงินต่องาน | คุมต้นทุนและกัน agent วนไม่จบ | ไม่เกิน 8 รอบหรือ 30 วินาที | ตั้งไว้แต่ไม่หยุดงานจริง |

**คำที่มีอยู่แล้ว:** [[glossary#API Gateway]] · [[glossary#SSO และ RBAC]] · [[glossary#Prompt injection]] · [[glossary#Guardrail]] · [[glossary#Action-bound approval]] · [[glossary#Permission-aware retrieval]] · [[glossary#Token budget]]

## ทบทวนความจำ
1. ด่านก่อนถึง agent มีอะไรบ้างตามลำดับ → WAF/API gateway → ยืนยันตัวตนและสิทธิ์ → input guardrails → ตัวคุมสถานะ (LangGraph)
2. แถบใต้ agent สามตัวคุมอะไร → สิทธิ์ใช้เครื่องมือ · คนอนุมัติ · งบ
3. output guardrails ตรวจอะไร → ความถูกต้อง ปิดข้อมูล และ grounding
4. อะไรคลุมทั้งเส้น → monitoring ประเมิน และ audit (LangSmith, Datadog, OpenTelemetry)
5. กับดักที่ต้นฉบับเตือนเองคืออะไร → ใช้หลาย agent ทั้งที่ workflow หรือ agent เดียวพอ

## เชื่อมโยง
- [[2026-11-16-ai-agent-reference-architecture]] — หกส่วนของ agent ระดับองค์กร: โมเดลเสนอ policy อนุญาต ตรงกับแถบ tool authorization ในภาพนี้
- [[2026-12-01-ai-guardrails-working-layers]] — ขยายด่าน input/output เป็นหกด่าน
- [[2026-12-04-six-agent-design-patterns]] — ช่วยตอบว่าเมื่อไรใช้ workflow agent เดียว หรือหลาย agent
- [[2026-12-08-agentic-loop-architecture-nine-parts]] — ภาพคู่: ภาพนั้นเน้นวงและ harness ภาพนี้เน้นเส้นทางคำขอจากผู้ใช้
- [[2026-12-08-agent-devops-eight-stages]] — ขั้น 6 runtime ตรงกับสถาปัตยกรรมอ้างอิง
- [[2026-12-08-agenticrag-multi-tenant-support-platform]] — สถาปัตยกรรม agent ระดับ production ที่ครอบระบบแบบนี้
- [[2026-12-08-ai-agent-eight-layer-stack]] — สถาปัตยกรรม agent ระดับ production แบบไล่คำขอ
- [[2026-12-16-agentic-ai-workflow-verified-result]] — Planner/Research/Validator ใต้ guardrails แบบเดียวกับทีม specialist

## ภาคผนวก
### โครงสร้างภาพ
พื้นขาว กล่องเทามุมมนเรียงบนลงล่างห้ากล่อง ลูกศรเล็กระหว่างกล่อง · กรอบม่วง Agent orchestration มีกล่องย่อยสามกล่องและแถบล่าง · กล่องเขียวสามกล่องแตกออก · Output Guardrails เทา · Final response เขียว · กล่องฟ้าล่างสุด

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| ไม่ใช่ทุกปัญหาต้องใช้หลาย agent | ⚠️ ความเห็นของผู้เขียน (สอดคล้องกับโน้ต six agent design patterns) | [[2026-12-04-six-agent-design-patterns]] |
| ชุดเครื่องมือในภาพยังใช้ได้ | ⚠️ ยังไม่ได้ตรวจสถานะรายตัว (ทำ freshness-check ถ้าจะเลือกใช้) | — |

### แหล่งอ้างอิง
- ภาพ "Designing Production-Ready Agentic AI Architecture" และโพสต์ LinkedIn (ผู้เขียนไม่ระบุ ผู้ใช้วาง 2026-12-08)

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว:**
- User / Frontend: Web application → WAF + API Gateway: Rate limiting, request filtering → Authentication & Authorization: OAuth2, JWT, RBAC → Input Guardrails: PII, prompt injection, validation → FastAPI + LangGraph: State, routing, execution limits
- Agent orchestration: Planner · Research · Validator · Tool authorization • Human approval • Budget
- Model gateway: Model routing · RAG / Tools: Access control · Redis / DB: Cache & state
- Output Guardrails: Validation, masking, grounding → Final response
- LangSmith / Datadog / OpenTelemetry: Cross-cutting monitoring, evaluation and auditing

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `secure, scalable, reliable and cost-effective` — แปล: สี่สิ่งที่แยก agent จริงจากเดโม
2. `not just about selecting the right LLM or framework` — แปล: ไม่ใช่แค่เลือกโมเดลหรือ framework
3. `how much autonomy an AI agent should have and where human intervention is necessary` — แปล: การตัดสินใจสำคัญที่สุดคือระดับอิสระและจุดที่คนต้องเข้ามา
4. `Not every business problem requires multiple agents` — แปล: ไม่ใช่ทุกปัญหาต้องมีหลาย agent

**อ้างตรง:** "Building an AI agent is one thing, but making it … ready … is a different challenge."
**อ้างอิง:** ผู้เขียนไม่ระบุ · Designing Production-Ready Agentic AI Architecture · LinkedIn (ลิงก์ไม่ได้ให้มา) · เห็น 2026-12-08
