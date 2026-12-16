---
title: AI Pilot vs Actual AI Implementation — demo หกกล่อง กับระบบจริงอีกหลายสิบกล่อง
source: LinkedIn post + infographic "AI Pilot / Actual AI Implementation" (ผู้เขียนไม่ระบุในภาพและข้อความที่ได้มา)
source_date: 2026-12
captured: 2026-12-14
type: image + post
tags: [#AI-architecture, #LLMOps, #RAG, #pilot-to-production, #governance]
related: [[2026-11-24-ai-build-order-pilot-production-scale]], [[2026-11-17-enterprise-ai-orchestration-engine]], [[2026-12-08-agent-devops-eight-stages]], [[2026-12-01-data-engineering-vs-ai-engineering]], [[2026-12-14-enterprise-agent-workspaces]], [[2026-12-14-atlas-ai-fde-architecture]], [[2026-12-14-total-cost-of-ai-ownership]]
---

# AI Pilot vs Actual AI Implementation — demo หกกล่อง กับระบบจริงอีกหลายสิบกล่อง

**Replica TH8 theme:** [2026-12-14-ai-pilot-vs-implementation-th8.html](../assets/2026-12-14-ai-pilot-vs-implementation-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-14-ai-pilot-vs-implementation-th8.html)

**Infographic:** [2026-12-14-ai-pilot-vs-implementation-infographic.html](../assets/2026-12-14-ai-pilot-vs-implementation-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-14-ai-pilot-vs-implementation-infographic.html)

## คำถาม
ทำไม AI pilot ที่ทำเสร็จในไม่กี่วันและ demo ได้สวย ถึงใช้เวลานานมากกว่าจะเปิดให้ทั้งองค์กรใช้ และสิ่งที่เพิ่มเข้ามาระหว่างทางคืออะไร

## เข้าใจใน 2 นาที
**ฉาก (ตัวอย่างสมมติ):** กลุ่มบริษัทผลิตชิ้นส่วนแห่งหนึ่งทำ chatbot ตอบคำถามนโยบาย HR ภายในหนึ่งสัปดาห์ โหลด PDF คู่มือพนักงาน ต่อ LLM แล้ว demo ให้ผู้บริหาร 20 คนดู ทุกคนชอบ พอจะเปิดให้พนักงาน 8,000 คนใช้ผ่าน LINE และ Teams คำถามใหม่ก็ตามมา:
- พนักงานฝ่ายผลิตถามเรื่องเงินเดือนผู้จัดการได้ไหม (สิทธิ์)
- ค่า LLM ต่อเดือนจะเป็นเท่าไรถ้าทุกคนถามวันละสามครั้ง (ต้นทุน)
- ถ้าบอกจำนวนวันลาผิด ใครรู้ และแก้อย่างไร (ความถูกต้อง)
- ถ้าระบบ HR ล่ม bot ตอบอะไร (ความทนทาน)

**แก่น:** ภาพเทียบ **demo flow หกกล่อง** (ผู้ใช้ → แอป → prompt → ค้นความรู้ → LLM → คำตอบ) กับ **สถาปัตยกรรมจริง** ที่มีช่องทาง ตัวตน guardrail ตัวจัดการ agent การเลือกโมเดล RAG pipeline ข้อมูล การต่อระบบธุรกิจ และชั้นปฏิบัติการกับการกำกับ ผู้เขียนบอกว่าความผิดพลาดใหญ่ที่สุดคือมองการใช้ AI เป็น **โครงการต่อโมเดล** แทนที่จะมองเป็น **การสร้างผลิตภัณฑ์และเปลี่ยนวิธีทำงานด้านวิศวกรรม**

### 3 เรื่องที่ต้องจำ
1. **ระหว่างผู้ใช้กับ LLM มีด่านที่ demo ไม่มี**
   - ช่องทาง (web, mobile, Slack, Teams, email, API) → API gateway → rate limit → guardrail ทั้งขาเข้าและขาออก และมี SSO/OAuth กับ RBAC/ABAC กำกับสิทธิ์
   - ในฉาก: ด่านเหล่านี้คือสิ่งที่ตอบคำถามเรื่องเงินเดือนผู้จัดการ ว่าใครเห็นอะไรได้
2. **แกนกลางคือ orchestrator ที่วางแผน ใช้เหตุผล ลงมือ และทบทวน ไม่ใช่แค่ส่ง prompt**
   - รอบตัวมี prompt management, memory, tool calling, workflow engine, คนอนุมัติ, model router, semantic cache และ RAG (query embedding → vector DB → reranker → context)
   - ข้อมูลเข้าผ่าน ingestion pipeline (ดึง → chunk → index → embed) จาก SQL/NoSQL และคลังเอกสาร
   - ในฉาก: model router ส่งคำถามง่ายไปโมเดลเล็ก และ semantic cache ตอบคำถามซ้ำ เช่น "ลาพักร้อนได้กี่วัน" โดยไม่เรียก LLM ใหม่ ตรงนี้คือคำตอบเรื่องต้นทุน
3. **ชั้นล่างสุดคือสิ่งที่ทำให้ระบบอยู่รอด: ปฏิบัติการ การสังเกต และการกำกับ**
   - observability, monitoring, evaluation, security review, CI/CD, cost control, audit, data privacy, policy, SLA และ capacity planning
   - ในฉาก: evaluation ชุดคำถาม HR 50 ข้อที่รันทุกครั้งก่อนอัปเดต คือสิ่งที่จับคำตอบวันลาผิดก่อนพนักงานเจอ

### เล่าต่อใน 1 นาที
demo AI ใช้แค่หกกล่อง ผู้ใช้ถาม ระบบค้นเอกสาร ส่งให้ LLM แล้วตอบ ทำได้ในไม่กี่วัน แต่พอจะเปิดให้คนทั้งบริษัทใช้ ต้องเพิ่มด่านตรวจสิทธิ์ ด่านกรองคำถามและคำตอบ ตัวเลือกโมเดลเพื่อคุมค่าใช้จ่าย ระบบดึงและอัปเดตเอกสาร การต่อระบบธุรกิจ และชั้นล่างสุดที่คอยวัดผล ตรวจความปลอดภัย และเก็บหลักฐาน ผู้เขียนสรุปว่า pilot แสดงว่าทำได้ แต่ production ทำให้มีคุณค่า และงานวิศวกรรมกับงาน product คือสิ่งที่ทำให้ไปถึง

### ทำพรุ่งนี้
เอา pilot AI ที่มีอยู่หนึ่งตัว วางคู่กับภาพนี้ แล้วติ๊กว่ากล่องไหนมีแล้ว กล่องไหนยังไม่มี เลือกสามกล่องที่ขาดและเสี่ยงที่สุดกับข้อมูลขององค์กรเป็นงานถัดไป

## เจาะลึก

### ภาพในหนึ่งตาราง
| ส่วน | กล่องในภาพ |
|---|---|
| AI Pilot (demo) | User → App/UI → Prompt → Knowledge Retrieval → LLM → Answer |
| Channels / Interfaces | Web App · Mobile App · Slack · Teams · Email · API Clients |
| Authentication / SSO | SSO · OIDC/OAuth · RBAC/ABAC |
| ทางเข้า | API Gateway → Rate Limits → Input/Output Guardrails (handles both) |
| Orchestrator / Agent Runtime | Plan · Reason · Act · Reflect · รอบตัว: Prompt Management · Memory/Session State · Tools/Function Calling · Workflow Engine · Human-in-the-Loop Approval |
| โมเดล | Model Router → Semantic Cache → LLMs |
| RAG Retrieval | Query Embedding · Vector Database · Reranker · Retrieved Context |
| Ingestion Pipeline | Data Ingestion · Chunking · Indexing · Embedding ← SQL/NoSQL Data · Document Store |
| ธุรกิจ | Business Systems/APIs · Feedback Loop |
| Operations, Observability & Governance | Observability · Monitoring/Alerts · Evaluation/Testing · Security Review · CI/CD · Cost Controls · Audit/Compliance · Data Privacy · Policies/Governance · SLA Management · Capacity Planning |

### ต้นฉบับพูด vs เราตีความ
- **ต้นฉบับ (โพสต์):** ระบบจริงต้องมีเก้าชั้น: experience & integration · identity & security · agent orchestration · model management · enterprise RAG · data engineering · business integration · LLMOps & observability · AI governance
- **ต้นฉบับ (โพสต์):** ต้องทำงานร่วมกันหลายฝ่าย: product, AI engineering, data engineering, enterprise architecture, cybersecurity, compliance และหน่วยธุรกิจ
- **(ความเห็น):** ไม่จำเป็นต้องสร้างทุกกล่องก่อนเปิดใช้ ควรเลือกตามความเสี่ยงของ use case เช่น bot ตอบนโยบาย HR ต้องมีสิทธิ์ guardrail และ evaluation ก่อน แต่ model router และ semantic cache รอได้จนกว่าค่าใช้จ่ายจะเป็นปัญหา
- **(ความเห็น):** ในองค์กรไทย ช่องทางที่ภาพไม่ได้วาดแต่ใช้มากคือ LINE ควรใส่ไว้ในชั้นช่องทาง

### มุมวิพากษ์
- ภาพไม่ได้บอกลำดับการสร้าง หรือว่ากล่องไหนจำเป็นสำหรับ use case แบบไหน ผู้อ่านอาจคิดว่าต้องมีครบทุกกล่องก่อนเริ่ม
- ไม่มีตัวเลขต้นทุนหรือเวลา คำว่า "สร้างได้ในไม่กี่วัน" เทียบกับ production เป็นการเล่าเชิงคุณภาพ
- ภาพไม่มี data quality และ ownership ของเอกสารต้นทาง ทั้งที่โพสต์พูดถึง data quality management และเป็นสาเหตุหลักของคำตอบผิดใน RAG
- ผู้เขียนไม่ระบุ จึงอ้างอิงเป็น "ผู้เขียนไม่ระบุ"

### นำไปใช้
- **เจ้าของผลิตภัณฑ์ AI** · ตัดสินว่า use case นี้ต้องมีกล่องไหนก่อนเปิดใช้ · วัดอัตราตอบถูกจากชุด evaluation (ต้องวัดก่อน)
- **Security / IAM** · ตัดสินโมเดลสิทธิ์ (RBAC หรือ ABAC) และ guardrail ขาออก · วัดจำนวนคำตอบที่หลุดข้อมูลข้ามสิทธิ์ในการทดสอบ
- **FinOps / IT** · ตัดสินเพดานค่า LLM ต่อเดือนและเมื่อไรต้องเพิ่ม router/cache · วัดต้นทุนต่อคำถาม

### คนฟังอาจถาม
1. ต้องมีทุกกล่องไหม → ไม่ ภาพแสดงภาพเต็ม ลำดับการสร้างขึ้นกับความเสี่ยงของ use case
2. ทำไมต้องมี guardrail ทั้งขาเข้าและขาออก → ขาเข้ากันคำสั่งแทรก (prompt injection) และคำถามต้องห้าม ขาออกกันข้อมูลรั่วและคำตอบที่ผิดนโยบาย
3. semantic cache คืออะไร → เก็บคำตอบของคำถามที่ความหมายคล้ายกัน ตอบซ้ำได้โดยไม่เรียก LLM ใหม่ ประหยัดเวลาและเงิน

## อภิธานศัพท์
| คำ | ความหมาย |
|---|---|
| Input/output guardrails | ด่านตรวจทั้งคำถามที่เข้าและคำตอบที่ออก เพื่อกันคำสั่งแทรก ข้อมูลรั่ว และเนื้อหาผิดนโยบาย |
| RBAC / ABAC | การกำหนดสิทธิ์ตามบทบาท (role-based) หรือตามคุณสมบัติ เช่น ฝ่าย สาขา ระดับข้อมูล (attribute-based) |
| Reranker | ขั้นที่จัดลำดับเอกสารที่ค้นได้ใหม่ ให้ชิ้นที่ตรงคำถามที่สุดขึ้นก่อนส่งให้ LLM |
| Ingestion pipeline (RAG) | ท่อที่ดึงเอกสารและข้อมูล ตัดเป็นชิ้น (chunk) ทำ embedding และสร้าง index ให้ระบบค้นได้ |
- ดู [[glossary#Semantic cache]] · [[glossary#Model router]] · [[glossary#LLMOps]]

## ทบทวนความจำ
1. demo flow ในภาพมีกี่กล่อง อะไรบ้าง → หก: User → App/UI → Prompt → Knowledge Retrieval → LLM → Answer
2. orchestrator ในภาพทำสี่อย่างอะไร → Plan · Reason · Act · Reflect
3. RAG retrieval มีสี่ขั้นอะไร → query embedding · vector database · reranker · retrieved context
4. ความผิดพลาดใหญ่ที่สุดตามผู้เขียนคืออะไร → มอง AI เป็นโครงการต่อโมเดล แทนที่จะเป็นการสร้างผลิตภัณฑ์และเปลี่ยนวิธีทำงานด้านวิศวกรรม
5. ในฉาก กล่องไหนตอบเรื่องต้นทุน → model router และ semantic cache

## เชื่อมโยง
- [[2026-11-24-ai-build-order-pilot-production-scale]] — ลำดับการสร้างจาก pilot สู่ production และ scale (ตอบช่องว่างเรื่องลำดับของภาพนี้)
- [[2026-11-17-enterprise-ai-orchestration-engine]] — orchestration engine, router และ validation
- [[2026-12-08-agent-devops-eight-stages]] — LLMOps: version, CI gate, eval, canary
- [[2026-12-01-data-engineering-vs-ai-engineering]] — ฐานข้อมูลที่เชื่อได้ใต้ AI
- [[2026-12-14-enterprise-agent-workspaces]] — เมื่อมี agent หลายตัวข้ามทีม
- [[2026-12-14-atlas-ai-fde-architecture]] — ภาพรวมกล่องที่ระบบจริงต้องมี (ภาพนี้คือตัวอย่างหนึ่งที่ลงมือสร้าง)
- [[2026-12-14-total-cost-of-ai-ownership]] — demo ง่าย production ยาก

## ภาคผนวก
### ตรวจข้อเท็จจริง
| ข้อความ | สถานะ | แหล่ง |
|---|---|---|
| pilot สร้างได้ในไม่กี่วัน production ยากกว่ามาก | ⚠️ ความเห็นของผู้เขียน ไม่มีตัวเลขรองรับ | — |
| สถาปัตยกรรมเก้าชั้นสำหรับ production | ⚠️ กรอบของผู้เขียน ไม่ใช่มาตรฐาน | — |
| ภาพและโพสต์ไม่มีสถิติหรือชื่อการศึกษาที่ตรวจได้ จึงไม่ได้ค้นเพิ่ม | — | — |

## ถ้อยคำจากต้นฉบับ
- หัวบน: "AI Pilot" · User → App / UI → Prompt → Knowledge Retrieval → LLM → Answer · ป้าย "Simple demo flow"
- หัวล่าง: "Actual AI Implementation" · ซับ: "What real production architecture looks like"
- กรอบ: Channels / Interfaces (Web App · Mobile App · Slack · Teams · Email · API Clients) · Authentication / SSO (SSO · OIDC / OAuth · RBAC / ABAC) · API Gateway · Rate Limits · Input / Output Guardrails (Handles Both) · Prompt Management · Memory / Session State · Orchestrator / Agent Runtime (Plan · Reason · Act · Reflect) · Tools / Function Calling · Workflow Engine · Human-in-the-Loop Approval · Model Router · Semantic Cache · LLMs · RAG Retrieval (Query Embedding · Vector Database · Reranker · Retrieved Context) · Ingestion Pipeline (Data Ingestion · Chunking · Indexing · Embedding) · SQL / NoSQL Data · Document Store · Business Systems / APIs · Feedback Loop
- แถบล่าง "Operations, Observability & Governance": Observability Logs / Traces · Monitoring / Alerts · Evaluation / Testing · Security Review · CI/CD · Cost Controls · Audit / Compliance · Data Privacy · Policies / Governance · SLA Management · Capacity Planning
- โลโก้ Slack และ Teams ในภาพไม่ได้นำมาใช้
- คำสำคัญในโพสต์: "Building AI Demos Is Easy. Engineering Enterprise AI Is Hard." · "model integration project" · "enterprise product and engineering transformation"
- ประโยคที่จำได้: "An AI pilot demonstrates what is possible. Production AI delivers what is valuable."
