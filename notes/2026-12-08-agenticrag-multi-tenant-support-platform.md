---
title: AgenticRAG — แพลตฟอร์มตอบลูกค้าด้วย AI หลายองค์กรในระบบเดียว ตั้งแต่อัปโหลดเอกสารถึงคำตอบมีอ้างอิง
source: AgenticRAG: Multi-Tenant AI Customer Support Platform — ผู้เขียนไม่ระบุในภาพ (โปรเจกต์เพื่อเรียนรู้) — LinkedIn post + infographic (แนบโดยผู้ใช้)
source_date: unknown
captured: 2026-12-08
type: infographic
tags: [#RAG, #agentic-RAG, #multi-tenant, #document-intelligence, #LLMOps]
related: [[2026-12-08-production-agentic-reference-architecture]], [[2026-12-04-context-engineering-one-page]], [[2026-12-08-ai-security-eight-checkpoints]], [[2026-12-08-debug-ai-agent-ten-logs]], [[2026-12-09-nine-concepts-ai-ready-data]]
---

# AgenticRAG — แพลตฟอร์มตอบลูกค้าด้วย AI หลายองค์กรในระบบเดียว ตั้งแต่อัปโหลดเอกสารถึงคำตอบมีอ้างอิง

**Replica TH8 theme:** [2026-12-08-agenticrag-multi-tenant-support-platform-th8.html](../assets/2026-12-08-agenticrag-multi-tenant-support-platform-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-08-agenticrag-multi-tenant-support-platform-th8.html)

**Replica รวม 4 ภาพ:** [2026-12-08-ai-agent-demo-to-production-th8.html](../assets/2026-12-08-ai-agent-demo-to-production-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-08-ai-agent-demo-to-production-th8.html)

> **คำถามที่เรื่องนี้ตอบ:** ถ้าจะทำแชตบอตตอบลูกค้าจากเอกสารของบริษัท ให้ใช้งานจริงได้ ต้องมีชิ้นส่วนอะไรบ้าง นอกจากโมเดลกับ prompt

## เข้าใจใน 2 นาที
บริษัทประกันแห่งหนึ่งให้เจ้าหน้าที่อัปโหลดเงื่อนไขกรมธรรม์ 300 ไฟล์ PDF แล้วเปิดแชตบอตให้ลูกค้าถาม ลูกค้าถาม "ผ่าตัดไส้ติ่งเบิกได้เท่าไร" บอตต้องตอบจากเอกสารของบริษัทนี้เท่านั้น ห้ามหยิบเอกสารของบริษัทอื่นที่อยู่บนแพลตฟอร์มเดียวกัน ต้องบอกว่าอ้างจากหน้าไหน และถ้าไม่เจอข้อมูลต้องตอบว่าไม่ทราบ (ตัวอย่างสมมติ)

แก่นคือระบบนี้มีสองเส้นทางแยกกัน **เส้นทางเจ้าหน้าที่อัปโหลด** (ตรวจไฟล์ → ต่อคิวงาน → Docling อ่าน OCR ผัง ตาราง → ตัดเป็นชิ้นตามโครงเอกสาร → ทำ embedding → ทำดัชนี) และ **เส้นทางลูกค้าถาม** (LangGraph จำบทสนทนา → ค้นแบบผสม vector + full-text + กรอง metadata → รวมอันดับด้วย RRF ได้ 5 ชิ้นหลักฐาน → LLM ตัดสินใจครั้งเดียวว่าจะตอบ ถามกลับ หรือไม่ตอบ → ตรวจอ้างอิงแล้วบันทึก) ทั้งสองเส้นทางผ่านประตูเดียวที่ตรวจสิทธิ์และแยกข้อมูลตามองค์กร

### 3 เรื่องที่ต้องจำ
1. **คุณภาพการค้นมาจากโครงเอกสาร การตัดชิ้น และการจัดอันดับ มากกว่า prompt** — ผู้เขียนสรุปเองจากการทดลอง · *ในฉากของเรา:* ถ้าตารางวงเงินในกรมธรรม์ถูกตัดกลางแถว คำตอบจะผิด ไม่ว่าจะเขียน prompt ดีแค่ไหน
2. **บอตต้องเลือกได้สามทาง: ตอบ · ถามกลับ · ไม่ตอบ** — ทุกคำตอบมีอ้างอิง และตรวจว่าอ้างอิงมีจริงก่อนบันทึก · *ในฉากของเรา:* ลูกค้าถามกว้างเกิน บอตถามกลับว่าแผนไหน ถ้าไม่มีข้อมูล บอตตอบว่าไม่ทราบ
3. **หลายองค์กรในระบบเดียว ต้องแยกตั้งแต่ประตู** — JWT ยืนยันตัวตน RBAC กำหนดสิทธิ์ และค้นเฉพาะข้อมูลขององค์กรนั้น (tenant-scoped retrieval) · *ในฉากของเรา:* ลูกค้าบริษัทประกัน A ไม่มีทางเห็นเอกสารของบริษัท B แม้จะถามตรงชื่อ

**คำช่วยจำ:** โครงเอกสาร · ตอบ-ถาม-ไม่ตอบ · แยกองค์กรตั้งแต่ประตู

### ระวัง
- นี่เป็นโปรเจกต์เพื่อเรียนรู้ ผู้เขียนรันบน Docker Compose ในเครื่อง ยังไม่ได้ขยายขึ้น cloud หรือรับโหลดจริง
- ต้องวัดการค้น (Recall@K, MRR, nDCG) แยกจากการตอบ เพราะคำตอบผิดอาจมาจากค้นไม่เจอ หรือค้นเจอแต่ตอบผิด

### เล่าต่อใน 1 นาที
> แชตบอตตอบลูกค้าจากเอกสารบริษัท ไม่ได้มีแค่โมเดลกับ prompt ครับ มีสองเส้นทาง เส้นแรกคือเจ้าหน้าที่อัปโหลด PDF ระบบอ่านทั้งตัวหนังสือ ผัง และตาราง ตัดเป็นชิ้นตามโครงเอกสาร แล้วทำดัชนี เส้นที่สองคือลูกค้าถาม ระบบค้นแบบผสมทั้งความหมายและคำตรงตัว เลือกหลักฐาน 5 ชิ้น แล้วให้ LLM ตัดสินว่าจะตอบ ถามกลับ หรือบอกว่าไม่ทราบ ทุกคำตอบต้องมีอ้างอิง และถ้าหลายบริษัทใช้ระบบเดียวกัน ต้องแยกข้อมูลกันตั้งแต่ประตูทางเข้า

### ทำพรุ่งนี้
ทีม AI ทำชุดคำถามทดสอบ 30 ข้อพร้อมคำตอบและหน้าที่ถูกต้อง แล้ววัด Recall@5 ของการค้นแยกจากความถูกของคำตอบ

---

## เจาะลึก
### โครงของต้นฉบับ
ห้าคอลัมน์ซ้ายไปขวา: (1) Users & Frontend — Staff (Upload & Manage Documents), Customers (Chatbot) → Next.js Web App · (2) API & Core Services — FastAPI: Authentication & Access Control, JWT · RBAC, Tenant Isolation · (3) Document Ingestion Pipeline (staff upload path) — Upload & Validate PDF → Persistent Job Queue (Leases · Heartbeats · Retries) → Docling (OCR · Layout · Tables, ONNX Runtime) → Structure-aware Chunking → Embeddings → Vector Indexing · (4) Retrieval & Generation (customer question path) — LangGraph Orchestration: Conversational Context (Multi-turn) → Hybrid Search (Vector + Full-text, Metadata Filtering) → RRF (Top 5 Evidence Chunks) → Unified LLM Decision → Answer / Clarify / Abstain → Validate Citations & Save · (5) Data & Platform Services — PostgreSQL + pgvector (Documents · Chunks · Embeddings · Metadata), Local File Storage (PDFs · Extraction Artifacts), OpenAI (Embeddings & Language Models) · ลูกศร "Read evidence · Save chat history" ระหว่าง (4)–(5) · ลูกศรล่าง "Ingestion writes PDFs, chunks and vectors · Calls embedding model" · แถบล่าง: AI Safety, Security & Guardrails · Evaluation & LLMOps · Docker Compose

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| Persistent job queues with leases, heartbeats, retries and idempotency | ไฟล์ใหญ่หรืองานค้างไม่ทำให้ระบบพัง และทำซ้ำแล้วไม่เกิดข้อมูลซ้อน (เรียบเรียง) |
| Unified LLM Decision → Answer / Clarify / Abstain | รวมการตัดสินใจไว้ใน LLM call เดียว ลดจำนวนครั้งที่เรียกโมเดล ตรงกับข้อ "fewer LLM calls" (อนุมาน) |
| Prompt-injection handling, credential screening and citation validation | เอกสารที่อัปโหลดอาจมีคำสั่งแฝง ต้องคัดก่อนส่งเข้าโมเดล (อนุมาน) |
| Separate retrieval and generation evaluation | ตั้งตัวชี้วัดสองชุด: ค้นเจอไหม กับ ตอบถูกไหม (เรียบเรียง) |

### มุมวิพากษ์
- ภาพเป็นงานเรียนรู้ ไม่มีตัวเลขผลลัพธ์ (Recall, latency, ต้นทุน) ให้เทียบ
- ใช้ OpenAI เป็นทั้ง embedding และโมเดลภาษา องค์กรไทยที่มีข้อมูลลูกค้าต้องดูว่าส่งข้อมูลออกนอกองค์กรได้แค่ไหน
- เก็บไฟล์ใน local storage เหมาะกับเครื่องเดียว ถ้าขยายต้องย้ายไป object storage

### นำไปใช้
- **หัวหน้าทีม AI** · ตัดสินตัวชี้วัดการค้นและการตอบแยกกัน · วัด Recall@5 และอัตราไม่ตอบที่ถูกต้อง (ต้องวัดก่อน)
- **ทีมความปลอดภัย** · ตัดสินวิธีแยกข้อมูลตามองค์กร · วัดจำนวนครั้งที่ค้นข้ามองค์กรในชุดทดสอบ (ต้องเป็น 0)
- **เจ้าของเอกสาร** · ตัดสินเอกสารที่ขึ้นระบบและเวอร์ชัน · วัดสัดส่วนคำถามที่ตอบว่าไม่ทราบเพราะเอกสารไม่มี

### คนฟังอาจถาม
- *RRF คืออะไร* — วิธีรวมผลค้นหลายแบบ โดยให้คะแนนตามอันดับของแต่ละแบบ ไม่ต้องปรับคะแนนให้อยู่สเกลเดียวกัน
- *ทำไมต้องค้นแบบผสม* — vector เก่งเรื่องความหมาย full-text เก่งเรื่องคำตรงตัว เช่น เลขกรมธรรม์ ชื่อโรค
- *ทำไมต้องให้บอตไม่ตอบได้* — คำตอบมั่นใจแต่ผิด เสียหายกว่าคำว่าไม่ทราบ

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Multi-tenant | ระบบเดียวให้หลายองค์กรใช้ โดยข้อมูลแยกกัน | หอพักห้องใครห้องมัน | ต้นทุนต่อลูกค้าต่ำ แต่ความเสี่ยงข้อมูลรั่วข้ามองค์กรสูง | แพลตฟอร์มแชตบอตให้บริษัทประกันหลายแห่ง | แยกแค่หน้าจอ แต่ค้นข้อมูลรวมกัน |
| Hybrid search | ค้นทั้งแบบความหมาย (vector) และคำตรงตัว (full-text) แล้วรวมผล | ค้นสองวิธีแล้วรวม | เจอทั้งคำถามกว้างและคำเฉพาะ | ชื่อโรค + คำถามเชิงความหมาย | รวมคะแนนผิดวิธี |
| Reciprocal Rank Fusion (RRF) | สูตรรวมอันดับจากหลายรายการผลค้น | รวมอันดับ ไม่รวมคะแนน | ผลค้นนิ่ง ไม่ต้องจูนสเกล | เลือก 5 ชิ้นหลักฐานบนสุด | คิดว่าแก้ปัญหาตัดชิ้นไม่ดีได้ |
| Structure-aware chunking | ตัดเอกสารตามหัวข้อ ย่อหน้า ตาราง แทนการตัดตามจำนวนตัวอักษร | ตัดตามโครงเอกสาร | คำตอบไม่ขาดกลางตาราง | ตารางวงเงินอยู่ในชิ้นเดียว | เอกสารสแกนที่ไม่มีโครง |
| Abstain | ระบบเลือกไม่ตอบเมื่อหลักฐานไม่พอ | ตอบว่าไม่ทราบ | ลดคำตอบมั่วต่อลูกค้า | "ไม่พบข้อมูลในเอกสาร" | ตั้งเกณฑ์จนไม่ตอบอะไรเลย |

**คำที่มีอยู่แล้ว:** —

## ทบทวนความจำ
1. ระบบนี้มีสองเส้นทางอะไร → เจ้าหน้าที่อัปโหลดเอกสาร · ลูกค้าถามคำถาม
2. Docling ทำอะไรในระบบนี้ → อ่าน PDF: OCR ผังหน้า และตาราง
3. LLM ตัดสินใจได้สามทางอะไร → ตอบ · ถามกลับ · ไม่ตอบ
4. วัดการค้นด้วยอะไร → Recall@K, MRR, nDCG
5. ผู้เขียนสรุปว่าคุณภาพการค้นขึ้นกับอะไร → โครงเอกสาร การตัดชิ้น และการจัดอันดับ ไม่ใช่แค่ prompt

## เชื่อมโยง
- [[2026-12-08-production-agentic-reference-architecture]] — สถาปัตยกรรม agent ระดับ production ที่ครอบระบบแบบนี้
- [[2026-12-04-context-engineering-one-page]] — RAG เป็นหนึ่งในหกช่องของ context
- [[2026-12-08-ai-security-eight-checkpoints]] — จุดตรวจความปลอดภัยรอบโมเดล รวม retrieval
- [[2026-12-08-debug-ai-agent-ten-logs]] — log ที่ต้องเก็บเพื่อแยกว่าพลาดที่ค้นหรือที่ตอบ
- [[2026-12-09-nine-concepts-ai-ready-data]] — แยกองค์กรตั้งแต่ประตู คือข้อ 9 ระดับลูกค้า

## ภาคผนวก
### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| Docling อ่าน PDF ทำ layout, ตาราง (TableFormer) และ OCR และใช้ onnxruntime | ✅ ยืนยัน | Docling Technical Report (arXiv) https://arxiv.org/html/2408.09869v5 |
| ผลการทดลอง (SQL, index, cache ลดการเรียก LLM) | ⚠️ ผู้เขียนเล่า ไม่มีตัวเลข | — |

### แหล่งอ้างอิง
- AgenticRAG: Multi-Tenant AI Customer Support Platform (โพสต์ LinkedIn + ภาพ ผู้เขียนไม่ระบุในภาพ)

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว:** ดูโครงของต้นฉบับด้านบน (ป้ายตรงตัวครบทุกกล่อง)

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `evidence-grounded answers with source citations`
2. `clarification and abstention ("I don't know" handling)`
3. `Retrieval quality depends on document structure, chunking and ranking — not just prompts`
4. `Separate retrieval and generation evaluation helps diagnose incorrect answers`

**อ้างตรง:** "Retrieval quality depends on document structure, chunking and ranking — not just prompts"
**อ้างอิง:** ผู้เขียนไม่ระบุในภาพ · AgenticRAG · LinkedIn · ไม่ระบุวันที่
