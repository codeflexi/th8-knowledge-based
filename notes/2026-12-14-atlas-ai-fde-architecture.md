---
title: Atlas AI FDE — สถาปัตยกรรม RAG + agent ที่ลงมือได้ แต่ต้องผ่านด่านและคนอนุมัติ
source: LinkedIn post + infographic "Atlas AI FDE – Complete Architecture Diagram" (ผู้เขียนไม่ระบุในภาพและข้อความที่ได้มา)
source_date: 2026-12
captured: 2026-12-14
type: image + post
tags: [#AI-architecture, #RAG, #guardrails, #HITL, #multi-tenant]
related: [[2026-12-14-ai-pilot-vs-actual-implementation]], [[2026-12-13-fde-vs-frontier-engineer]], [[2026-12-13-anatomy-of-an-ai-agent-ten-parts]], [[2026-12-09-agent-durability-eleven-concepts]], [[2026-12-13-hidden-costs-of-ai-eight-layers]], [[2026-12-14-mosaic-multi-agent-clinical-trial]], [[2026-12-14-ai-security-seven-terms]]
---

# Atlas AI FDE — สถาปัตยกรรม RAG + agent ที่ลงมือได้ แต่ต้องผ่านด่านและคนอนุมัติ

**Replica TH8 theme:** [2026-12-14-atlas-ai-fde-th8.html](../assets/2026-12-14-atlas-ai-fde-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-14-atlas-ai-fde-th8.html)

**Infographic:** [2026-12-14-atlas-ai-fde-infographic.html](../assets/2026-12-14-atlas-ai-fde-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-14-atlas-ai-fde-infographic.html)

**TH8 Pilot Reference Architecture (ฉบับ TH8):** [th8-pilot-reference-architecture.html](../assets/th8-pilot-reference-architecture.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/th8-pilot-reference-architecture.html)

## คำถาม
ถ้าจะสร้างระบบ "คุยกับเอกสาร" ที่ใช้ได้จริงกับลูกค้าหลายราย และให้ agent ทำงานบางอย่างแทนคนได้ด้วย ต้องมีชิ้นส่วนอะไรบ้าง และชิ้นไหนทำให้ระบบน่าไว้ใจ

## เข้าใจใน 2 นาที
**ฉาก (ตัวอย่างสมมติ):** สำนักงานบัญชีแห่งหนึ่งดูแลลูกค้า 40 บริษัท เปิดระบบให้พนักงานและลูกค้าอัปโหลดงบการเงินกับสัญญาเป็น PDF แล้วถามคำถาม เช่น "สัญญาเช่าคลังสินค้าของบริษัท A หมดอายุเมื่อไร"
- ลูกค้าบริษัท A ต้องไม่เห็นเอกสารของบริษัท B (แยกตาม tenant)
- เมื่อมีคนพิมพ์ "ลบเอกสารทั้งหมดของบริษัท A" ระบบต้องหยุด แล้วส่งเรื่องให้ผู้จัดการอนุมัติก่อน

**แก่น:** ภาพเป็นสถาปัตยกรรมที่ใช้ทำงานจริงของระบบหนึ่ง (Atlas AI FDE) แบ่งเป็นสิบส่วน:
- ผู้ใช้เข้าผ่าน web UI ไปที่ backend FastAPI
- แกนกลางคือ workflow ของ agent บน LangGraph ที่วิ่งห้าขั้น: guardrail ขาเข้า → agent (เข้าใจคำถาม · RAG · ใช้เครื่องมือ · ความจำ · ตัดสินใจเรื่อง HITL) → เครื่องมือ → guardrail ขาออก → สร้างคำตอบพร้อมแหล่งอ้างอิง
- ข้างใต้มี S3 เก็บไฟล์ worker ดึงข้อความและทำ embedding, Pinecone เก็บ vector, PostgreSQL เก็บข้อมูลแอป ความจำ การอนุมัติ และ audit, Bedrock ให้ LLM และ embedding, GlassFlow Rius ทำ observability
- แถบล่างสุดคือวง **human-in-the-loop**: ตรวจพบคำขอที่อ่อนไหว → สร้างคำขออนุมัติ (pending) → ผู้ดูแลอนุมัติหรือปฏิเสธ → อัปเดตสถานะและบันทึก audit

ผู้เขียนสรุปว่าอนาคตของ AI ไม่ใช่แค่สร้างคำตอบ แต่คือ **สร้างการกระทำที่ไว้ใจได้**

### 3 เรื่องที่ต้องจำ
1. **guardrail มีสองด่าน และทำคนละงาน**
   - ขาเข้า: จับ prompt injection, บล็อกคำถามอ่อนไหว, ตรวจข้อมูลส่วนบุคคล (PII) และ **ตรวจว่าคำขอนี้เป็นการกระทำที่ต้องให้คนอนุมัติหรือไม่**
   - ขาออก: กรองข้อมูลอ่อนไหว กัน key รั่ว คุม hallucination ตรวจคำตอบ ใส่แหล่งอ้างอิง และ **ใช้กติกาเฉพาะของแต่ละ tenant**
   - ในฉาก: ด่านขาเข้าจับคำว่า "ลบทั้งหมด" ส่วนด่านขาออกตัดชื่อบริษัท B ที่บังเอิญอยู่ในผลค้น
2. **การอนุมัติเป็นข้อมูลที่เก็บไว้ ไม่ใช่แค่ปุ่ม**
   - PostgreSQL มีตาราง approvals, feedback, audit_events และ guardrail_logs แยกจากเอกสารและประวัติแชท
   - ทุกคำขออนุมัติมีสถานะ (pending → approve/reject) และจบที่บันทึก audit
   - ในฉาก: คำขอลบเอกสารบริษัท A ค้างเป็น pending จนผู้จัดการกด reject และเหตุผลถูกเก็บไว้ตรวจย้อนหลัง
3. **งานหนักอยู่นอกเส้นทางคำถาม**
   - การอัปโหลดใช้ presigned URL ให้ browser ส่งไฟล์ตรงเข้า S3 แล้ว worker แยกทำงานเบื้องหลัง ได้แก่ ดึงข้อความ ตัดชิ้น ทำ embedding (Titan) เก็บใน Pinecone และอัปเดตสถานะใน PostgreSQL
   - ทุกขั้นส่ง trace, metric และ log ไปที่ observability
   - ในฉาก: ลูกค้าอัปโหลดงบ 200 หน้าแล้วเห็นสถานะ "กำลังประมวลผล" โดยหน้าแชทไม่ค้าง

### เล่าต่อใน 1 นาที
มีคนโพสต์สถาปัตยกรรมของระบบคุยกับเอกสารที่ให้ agent ทำงานได้ด้วย จุดที่น่าสนใจไม่ใช่ว่าใช้ LLM ตัวไหน แต่คือด่านตรวจสองชั้น ขาเข้าดูว่าคำขอนี้อันตรายหรือต้องให้คนอนุมัติไหม ขาออกดูว่าคำตอบหลุดข้อมูลลูกค้ารายอื่นหรือแต่งเรื่องขึ้นมาไหม และถ้าเป็นคำขอเสี่ยง เช่น ลบเอกสาร ระบบจะสร้างคำขออนุมัติ รอผู้จัดการกด แล้วเก็บบันทึกไว้ทุกครั้ง ผู้เขียนสรุปว่า AI ยุคต่อไปต้องสร้างการกระทำที่ไว้ใจได้ ไม่ใช่แค่ตอบคำถาม

### ทำพรุ่งนี้
เขียนรายการ "การกระทำ" ทุกอย่างที่ระบบ AI ของคุณทำได้นอกจากตอบคำถาม เช่น ลบ ส่ง แก้ แล้วติดป้ายแต่ละอย่างว่า ทำเองได้ · ต้องมีคนอนุมัติ · ห้ามทำ รายการนี้คือสเปกของ guardrail ขาเข้า

## เจาะลึก

### ภาพทั้งสิบส่วน
| # | ส่วน | ทำอะไร |
|---|---|---|
| 1 | ผู้ใช้ (frontend) | พนักงานและลูกค้า แยกตาม tenant · chat UI (React/HTML + JS) · คุยกับเอกสาร อัปโหลด ดูสถานะ ส่ง/อนุมัติ HITL ดู metric |
| 2 | Backend (FastAPI) | /api/chat · /api/upload-url · /api/ingest · /api/documents · /api/approvals · /api/metrics |
| 3 | Application core (LangGraph) | input guardrails → LangGraph agent workflow → tools & integrations → output guardrails → response generation |
| 4 | File storage (S3) | เก็บต้นฉบับ · อัปโหลดตรงจาก browser (presigned URL) · CORS |
| 5 | Ingestion worker | ดาวน์โหลดจาก S3 · ดึงข้อความ · chunk · embedding (Titan) · เก็บใน Pinecone · อัปเดตสถานะใน PostgreSQL · trace |
| 6 | Vector DB (Pinecone) | เก็บ embedding · ค้นตามความหมาย · สร้าง index อัตโนมัติ |
| 7 | Relational DB (PostgreSQL บน Render) | documents · chat_history · approvals · feedback · audit_events · guardrail_logs |
| 8 | Amazon Bedrock | Claude / Nova / Titan สำหรับแชท · Titan embeddings · โมเดลอื่นถ้าจำเป็น |
| 9 | GlassFlow Rius | trace workflow · ดูการเรียก LLM · ติดตาม ingestion · log/metric แบบ real-time · OpenTelemetry · privacy controls · latency และ token |
| 10 | Human-in-the-loop | ตรวจพบคำขออ่อนไหว (เช่น ลบเอกสาร) → สร้างคำขอ (pending) → ผู้ดูแลอนุมัติ/ปฏิเสธ → อัปเดตสถานะและ audit log |

### ต้นฉบับพูด vs เราตีความ
- **ต้นฉบับ:** สถาปัตยกรรมนี้แสดงว่าองค์กรจะย้ายจากการทดลอง AI ไปสู่ระบบ agentic ที่ปลอดภัย ตรวจสอบได้ และขยายได้อย่างไร
- **(อนุมาน):** "FDE" ในชื่อน่าจะหมายถึง Forward Deployed Engineer คือระบบตัวอย่างที่วิศวกรสร้างไปวางที่หน้างานลูกค้า ภาพไม่ได้อธิบายไว้
- **(ความเห็น):** ส่วนที่มีค่าที่สุดสำหรับองค์กรไทยคือตาราง approvals, audit_events และ guardrail_logs เพราะตอบคำถามของผู้ตรวจสอบและข้อกำหนดด้านข้อมูลส่วนบุคคลได้ตรงที่สุด
- **(ความเห็น):** ชื่อผลิตภัณฑ์ในภาพเปลี่ยนได้ (Pinecone → pgvector, Bedrock → ผู้ให้บริการอื่น) แต่โครงห้าขั้นของ application core และวง HITL ควรคงไว้

### มุมวิพากษ์
- ภาพไม่ได้บอกว่าแยก tenant ที่ชั้นไหน (namespace ใน Pinecone, row-level security ใน PostgreSQL หรือแยก bucket) ทั้งที่เป็นความเสี่ยงหลักของระบบหลายลูกค้า
- ไม่มี evaluation หรือชุดทดสอบคำตอบ มีแต่ observability ซึ่งบอกว่าเกิดอะไรขึ้น แต่ไม่ได้บอกว่าคำตอบถูกไหม
- เป็นสถาปัตยกรรมของระบบเดียวที่ผู้เขียนสร้าง ไม่มีตัวเลขผู้ใช้ ปริมาณเอกสาร หรือต้นทุน จึงยังบอกไม่ได้ว่า "production-grade" ในระดับไหน
- GlassFlow Rius SDK ยังเป็นรุ่น alpha ตาม repo ของผู้พัฒนา ควรระวังถ้าจะใช้ในระบบจริง

### นำไปใช้
- **เจ้าของระบบ AI** · ตัดสินรายการการกระทำที่ต้องให้คนอนุมัติ · วัดจำนวนคำขอที่ถูกส่งเข้า HITL ต่อสัปดาห์ และเวลารออนุมัติ (ต้องวัดก่อน)
- **Security / DPO** · ตัดสินกติกา guardrail ขาออกต่อ tenant · วัดจำนวน guardrail_logs ที่บล็อกข้อมูลข้าม tenant
- **ผู้ตรวจสอบ** · ตัดสินว่า audit_events เก็บพอหรือไม่ (ใคร ขออะไร ใครอนุมัติ เมื่อไร เพราะอะไร) · วัดสัดส่วนคำขอที่มีบันทึกครบ

### คนฟังอาจถาม
1. ทำไมต้องใช้ presigned URL → ให้ browser ส่งไฟล์ตรงเข้า S3 ไม่ต้องผ่าน backend จึงไม่หนักเครื่อง และ URL หมดอายุเอง
2. ทำไมแยก ingestion worker → การดึงข้อความและทำ embedding ใช้เวลานาน ถ้าทำในคำขอแชทผู้ใช้จะรอ
3. HITL ทำให้ช้าไหม → ช้าเฉพาะคำขอเสี่ยงที่ถูกจับได้ คำถามปกติวิ่งผ่านตามเดิม

## อภิธานศัพท์
| คำ | ความหมาย |
|---|---|
| Presigned URL | URL ชั่วคราวที่มีลายเซ็น ให้ผู้ใช้อัปโหลดหรือดาวน์โหลดไฟล์ใน S3 ได้โดยตรงตามเวลาที่กำหนด |
| Multi-tenant | ระบบเดียวที่ให้บริการหลายลูกค้า (tenant) โดยแยกข้อมูลและกติกาของแต่ละรายออกจากกัน |
| HITL action detection | การตรวจที่ด่านขาเข้าว่าคำขอนี้เป็นการกระทำที่ต้องให้คนอนุมัติก่อนหรือไม่ |
| Guardrail logs | บันทึกเหตุการณ์ที่ guardrail บล็อกหรือแก้คำขอหรือคำตอบ ใช้ตรวจย้อนหลังและปรับกติกา |
- ดู [[2026-12-09-agent-durability-eleven-concepts]] สำหรับ HITL ในมุมความทนทาน

## ทบทวนความจำ
1. application core มีห้าขั้นอะไร → input guardrails → LangGraph agent → tools → output guardrails → response generation
2. ด่านขาเข้าตรวจอะไรบ้าง → prompt injection · คำถามอ่อนไหว · PII · การกระทำที่ต้อง HITL
3. PostgreSQL เก็บตารางอะไรที่เกี่ยวกับการกำกับ → approvals · feedback · audit_events · guardrail_logs
4. วง HITL มีสี่ขั้นอะไร → ตรวจพบคำขออ่อนไหว → สร้างคำขอ (pending) → ผู้ดูแลอนุมัติ/ปฏิเสธ → อัปเดตสถานะและ audit log
5. ทำไมอัปโหลดผ่าน presigned URL → browser ส่งตรงเข้า S3 ไม่ผ่าน backend

## เชื่อมโยง
- [[2026-12-14-ai-pilot-vs-actual-implementation]] — ภาพรวมกล่องที่ระบบจริงต้องมี (ภาพนี้คือตัวอย่างหนึ่งที่ลงมือสร้าง)
- [[2026-12-13-fde-vs-frontier-engineer]] — บทบาท Forward Deployed Engineer
- [[2026-12-13-anatomy-of-an-ai-agent-ten-parts]] — สิบส่วนของ agent
- [[2026-12-09-agent-durability-eleven-concepts]] — HITL และการรอ
- [[2026-12-13-hidden-costs-of-ai-eight-layers]] — ต้นทุนของ guardrail, human review และ observability
- [[2026-12-14-mosaic-multi-agent-clinical-trial]] — HITL แบบตรวจการกระทำ (Atlas) เทียบกับ HITL แบบตามความมั่นใจ (MOSAIC)
- [[2026-12-14-ai-security-seven-terms]] — สถาปัตยกรรมที่มี guardrails และ gateway

## ภาคผนวก
### ตรวจข้อเท็จจริง
| ข้อความ | สถานะ | แหล่ง |
|---|---|---|
| GlassFlow Rius เป็นเครื่องมือ observability สำหรับ agent และ LLM แบบ OpenTelemetry | ✅ ยืนยัน: SDK Python เป็น OpenTelemetry-native tracing สำหรับ AI agent ส่งไปยัง backend ที่รองรับ OTLP ได้ · สถานะ alpha | [GitHub rius-sdk-python](https://github.com/glassflow/rius-sdk-python) |
| Rius รองรับ LangGraph โดยตรง | ⚠️ ยังไม่ยืนยัน: ไม่พบเอกสารที่ระบุ LangGraph ตรง ๆ | — |
| Bedrock มี Titan embeddings และ Nova | ✅ ยืนยัน: Titan Text Embeddings V2 (amazon.titan-embed-text-v2:0) และ Nova บน Bedrock | [AWS model card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-titan-text-embeddings-v2.html) · [AWS blog Nova embeddings](https://aws.amazon.com/blogs/aws/amazon-nova-multimodal-embeddings-now-available-in-amazon-bedrock) |
| presigned URL ใช้อัปโหลดตรงเข้า S3 | ✅ แนวปฏิบัติทั่วไปของ AWS | [AWS presigned URL best practices](https://docs.aws.amazon.com/prescriptive-guidance/latest/presigned-url-best-practices/presigned-url-best-practices.pdf) |

## ถ้อยคำจากต้นฉบับ
- ชื่อภาพ: "Atlas AI FDE – Complete Architecture Diagram" · ซับ: "RAG + Agentic Workflow + Guardrails + HITL + AWS + Pinecone + PostgreSQL + GlassFlow Rius (Observability)"
- 1 Users (Frontend): Employees / Clients (Per Tenant) · Web Browser (Chat UI – React/HTML + JS) · Chat with Documents (RAG + Agentic AI) · Upload Documents (PDF, TXT, etc.) · View Documents (Processed Status) · Submit / Approve (HITL Requests) · View Metrics & Logs (Admin Dashboard) · HTTPS (REST API)
- 2 Backend (FastAPI): /api/chat · /api/upload-url · /api/ingest · /api/documents · /api/approvals · /api/metrics · "FastAPI REST APIs"
- 3 Application Core (LangGraph Agent Workflow): Input Guardrails (Prompt injection detection · Sensitive query blocking · PII detection · HITL action detection) → LangGraph Agent Workflow (Query understanding · RAG (retrieval) · Tool usage · Memory (PostgreSQL) · HITL decision flow · Structured output) → Tools & Integrations (Document Retrieval · Bedrock LLM · Vector Search (Pinecone) · Database Queries · External Tools (if any)) → Output Guardrails (Sensitive info filtering · Prevent key leakage · Hallucination control · Response validation · Citations & references · Tenant-specific rules) → Response Generation (Grounded answer with citations · Safe and formatted response · User-friendly output)
- เส้นเชื่อม: Upload File (Presigned URL) · Document Ingestion (Background Worker) · Store embeddings (chunked text) · Store/Retrieve (app data, memory) · LLM inference Embeddings · Traces, Metrics, Logs (Real-time Observability)
- 4 File Storage (AWS S3) · 5 Ingestion Worker (worker/ingest.py) · 6 Vector Database (Pinecone) · 7 Relational Database (PostgreSQL on Render): documents (metadata) · chat_history (memory) · approvals (HITL requests) · feedback (user feedback) · audit_events (audit logs) · guardrail_logs (blocked events) · 8 Amazon Bedrock (LLMs & Embeddings): Claude / Nova / Titan (LLMs for chat) · Titan Embeddings (for document embeddings) · Other Bedrock Models (if needed) · 9 GlassFlow Rius (Observability)
- 10 Human-in-the-Loop (HITL): Administrators / Approvers (Approve / Reject sensitive requests) · Sensitive Request Detected (e.g., delete document) → Create Approval Request (status: pending) → Admin Review (Approve / Reject) → Update Status & Audit Log (Record decision)
- โลโก้ FastAPI, Amazon S3, Pinecone, PostgreSQL, AWS และ Rius ในภาพไม่ได้นำมาใช้
- ประโยคที่จำได้ (โพสต์): "The future of AI is not just generating answers; it's generating trusted actions."
