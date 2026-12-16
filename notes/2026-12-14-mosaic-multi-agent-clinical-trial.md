---
title: MOSAIC — multi-agent วิเคราะห์ clinical trial ที่ส่งงานไม่มั่นใจให้คน และเรียนรู้จากการปฏิเสธ
source: LinkedIn post "Building Multi-Agent Systems That Don't Fail in Production" + ภาพ "MOSAIC – Multi-Agent Clinical Trial Intelligence Engine" (ผู้เขียนไม่ระบุในภาพและข้อความที่ได้มา)
source_date: 2026-12
captured: 2026-12-14
type: image + post
tags: [#multi-agent, #HITL, #agent-memory, #confidence-routing, #healthcare]
related: [[2026-12-14-atlas-ai-fde-architecture]], [[2026-11-17-decision-models-plus-llms]], [[2026-12-08-where-agent-memory-lives]], [[2026-11-11-multi-agent-orchestration-vs-swarm]], [[2026-12-09-agent-durability-eleven-concepts]], [[2026-12-14-persistent-agent-loop]]
---

# MOSAIC — multi-agent วิเคราะห์ clinical trial ที่ส่งงานไม่มั่นใจให้คน และเรียนรู้จากการปฏิเสธ

**Replica TH8 theme:** [2026-12-14-mosaic-multi-agent-th8.html](../assets/2026-12-14-mosaic-multi-agent-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-14-mosaic-multi-agent-th8.html)

**Infographic:** [2026-12-14-mosaic-multi-agent-infographic.html](../assets/2026-12-14-mosaic-multi-agent-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-14-mosaic-multi-agent-infographic.html)

## คำถาม
ถ้า agent หลายตัวช่วยกันสรุปข้อมูลที่ผิดไม่ได้ (เช่น ประวัติผู้สนับสนุนการวิจัยยา) จะให้ระบบรู้ได้อย่างไรว่าเมื่อไรต้องส่งให้คนดู และจะทำให้ระบบไม่ผิดซ้ำที่เดิมได้อย่างไร

## เข้าใจใน 2 นาที
**ฉาก (ตัวอย่างสมมติ):** ศูนย์วิจัยทางคลินิกของโรงพยาบาลเอกชนแห่งหนึ่งได้รับข้อเสนอให้เข้าร่วมการทดลองยาจากผู้สนับสนุน (sponsor) ต่างประเทศปีละหลายราย ทีมต้องตอบให้ได้ก่อนรับงาน:
- sponsor รายนี้ทำวิจัยเสร็จแล้วรายงานผลครบไหม
- เปลี่ยนตัวชี้วัดหลักกลางทางบ่อยไหม
- โครงการล่าช้ากว่าแผนแค่ไหน

เดิมทีมงานสองคนใช้เวลาหลายวันค้นจาก ClinicalTrials.gov และ PubMed เอง

**แก่น:** MOSAIC เป็นระบบ multi-agent ที่ทำงานนี้:
- ดึงข้อมูลการทดลองจาก ClinicalTrials.gov และบทความจาก PubMed → ตัดเป็นชิ้น ทำ embedding → เก็บใน PostgreSQL + pgvector บน GCP
- **Supervisor agent** (LangGraph + GPT-4o) แจกงานให้ agent เฉพาะทาง **หกตัว** ทำพร้อมกัน แต่ละตัวส่ง "สัญญาณ" (signal) ของตัวเอง เช่น `broken_promise`, `missing_results`, `low_credibility`, `cross_study`, `safety_gap`, `timeline_delay`
- แต่ละตัวมี **เกณฑ์ความมั่นใจ (HITL threshold)** ของตัวเอง ตั้งแต่ 0.55 ถึง 0.70 ในภาพ ถ้าต่ำกว่าเกณฑ์ งานจะเข้า **คิวให้คนตรวจ**
- เมื่อคนปฏิเสธ เหตุผลจะถูกเขียนลง **procedural memory** (LangMem) เป็นกฎใหม่ที่ agent โหลดทุกครั้งต่อไป โดยไม่ต้อง fine-tune โมเดล

ผู้เขียนสรุปว่า ความจำ การประสานงาน และการกำกับโดยคน ต้องออกแบบเป็นท่อเดียวกัน

### 3 เรื่องที่ต้องจำ
1. **แบ่งงานเป็นผู้เชี่ยวชาญ แต่ละตัวส่งสัญญาณที่มีชื่อชัด**
   - supervisor ไม่ได้ให้ agent ตัวเดียวตอบทุกเรื่อง แต่แยกคำถามเป็นหกมุม และรวมเป็นสรุปเดียวตอนจบ
   - สัญญาณที่มีชื่อ (เช่น `missing_results`) เก็บลงตาราง signals จึงนับ เทียบ และตรวจย้อนได้
   - ในฉาก: agent Missing Results พบว่า sponsor มีการทดลองที่เสร็จแล้วแต่ไม่ได้รายงานผลในทะเบียนสามโครงการ
2. **ความมั่นใจต่ำ = ส่งให้คน และเกณฑ์ต่างกันตามความเสี่ยงของสัญญาณ**
   - เกณฑ์ไม่เท่ากันทุกตัว: Side Effect Checker ตั้งไว้ 0.55 ส่วน Track Record ตั้งไว้ 0.70
   - ในฉาก: สัญญาณ "sponsor ขาดความน่าเชื่อถือ" มีผลต่อชื่อเสียง จึงควรตั้งเกณฑ์สูงเพื่อให้คนเห็นบ่อย
3. **การปฏิเสธของคนกลายเป็นกฎถาวร**
   - ผู้ตรวจปฏิเสธพร้อมเหตุผล → ProceduralStore บันทึกกฎใหม่ → agent ตัวนั้นโหลดกฎทุก session ต่อไป
   - ในฉาก: ผู้ตรวจปฏิเสธสัญญาณ `missing_results` เพราะผลถูกตีพิมพ์ในวารสารแล้ว แม้ทะเบียนยังไม่อัปเดต กฎใหม่คือ "ก่อนส่งสัญญาณนี้ ให้ค้น PubMed หาผลที่ตีพิมพ์ก่อน"
   - **(ความเห็น):** กฎที่เพิ่มเองอัตโนมัติควรมีคนทบทวนและทดสอบกับชุดเฉลยก่อนใช้จริง ไม่อย่างนั้นกฎผิดหนึ่งข้อจะติดไปทุก session

### เล่าต่อใน 1 นาที
มีคนออกแบบระบบ AI ที่ตรวจประวัติผู้สนับสนุนการทดลองยา โดยแบ่งงานให้ agent หกตัว แต่ละตัวดูคนละเรื่อง เช่น รายงานผลครบไหม ล่าช้าไหม มีผลข้างเคียงที่ไม่ตรงกับบทความไหม แต่ละตัวต้องบอกความมั่นใจ ถ้าต่ำกว่าเกณฑ์ งานจะไปรอคนตรวจ และถ้าคนบอกว่าผิดพร้อมเหตุผล ระบบจะจำเหตุผลนั้นเป็นกฎใช้ทุกครั้งต่อไปโดยไม่ต้องเทรนโมเดลใหม่ จุดที่ต้องระวังคือกฎที่ระบบเขียนเองต้องมีคนทบทวนด้วย

### ทำพรุ่งนี้
เลือก agent หนึ่งตัวที่ใช้อยู่ เขียนว่าผลลัพธ์ของมันมีกี่ "ชนิดสัญญาณ" แล้วตั้งเกณฑ์ความมั่นใจแยกต่อชนิด โดยชนิดที่กระทบชื่อเสียงหรือความปลอดภัยให้เกณฑ์สูงกว่า

## เจาะลึก

### ภาพในหนึ่งตาราง
| ชั้น | ส่วนประกอบในภาพ |
|---|---|
| Data Sources | ClinicalTrials.gov API v2 (400K+ studies · FREE · no auth) · PubMed eUtils API (research papers · FREE · no auth) |
| Ingestion Layer | clinical_trials_client.py (requests · asyncio.to_thread · retry · pagination) · pubmed_client.py (esearch + efetch · XML parse · batch · rate limit) · document_parser.py (raw JSON → ParsedStudy · ParsedPaper, Pydantic) |
| GCP Storage Layer | Google Cloud Storage (raw/studies/ · raw/papers/ · processed/…) · Cloud SQL PostgreSQL + pgvector (studies · chunks · signals · hitl_reviews · episodes · procedures · sponsor_knowledge) |
| Processing Layer | chunker.py (500 words/chunk · 50-word overlap · field-labelled TextChunk) · embedder.py (OpenAI text-embedding-3-small · 1536 dims · batch 50) · vector_store.py (asyncpg pool · cosine `<=>` · filter by source · 144 chunks stored) |
| Memory Layer — LangMem | Episodic (past sessions · semantic search · "what did I find before?") · Procedural (how to reason · updated by HITL · rejection → new rule · all future sessions) · Semantic (sponsor knowledge · credibility score · broken promises count · avg delay days) |
| Agent Graph — LangGraph + GPT-4o (parallel) | Supervisor (routes · activates specialists · compiles final brief) → Broken Promises (0.60) · Missing Results (0.65) · Track Record (0.70) · Pattern Finder (0.65) · Side Effect Checker (0.55) · Timeline Analyst (0.60) |
| Human-in-the-Loop Gate | Review Queue (low-confidence signals · approve → signals table · reject → memory update · edit + fix summary) · The Learning Loop (rejection reason → ProceduralStore → rule loaded every future session) |
| FastAPI + Cloud Run | POST /api/v1/analyze · GET signals · GET review/queue · PATCH review/{id} · GET memory/episodes · GET memory/procedures/{agent} · GET sponsors/{name} · GET health · Cloud Run serverless · scales to zero · AMD64 Docker · 2GB RAM · 2vCPU · ~$35–55/month |
| Observability + External | LangSmith (traces · token usage · evals · prompt versions) · OpenAI API (GPT-4o · text-embedding-3-small) · GCP Secret Manager · GCP Cloud Logging |

### ต้นฉบับพูด vs เราตีความ
- **ต้นฉบับ:** ใน clinical trial การ hallucinate คือปัญหา compliance ไม่ใช่แค่ bug
- **ต้นฉบับ:** เกณฑ์ความมั่นใจ "เช่น 0.55–0.78" **แต่ภาพแสดงสูงสุด 0.70** (Track Record) ตัวเลขในโพสต์กับภาพไม่ตรงกัน
- **(อนุมาน):** "144 chunks stored" บอกว่าระบบนี้ยังอยู่ระดับต้นแบบหรือ demo ไม่ใช่ข้อมูลจริงขนาดเต็ม
- **(ความเห็น):** ค่าความมั่นใจที่ LLM ให้คะแนนตัวเองมักไม่ตรงกับความถูกต้องจริง (calibration) ควรวัดเทียบกับชุดเฉลยก่อนตั้งเกณฑ์
- **(ความเห็น):** กฎใน procedural memory คือ "กติกาที่เขียนด้วยภาษา" ควรมีเวอร์ชัน มีเจ้าของ และทดสอบก่อนใช้ เหมือนชั้นกติกาใน [[2026-12-14-atlas-ai-fde-architecture]] ฉบับ TH8

### มุมวิพากษ์
- สัญญาณอย่าง "broken promise" หรือ "low credibility" เป็นข้อกล่าวหาต่อ sponsor ถ้าผิดจะกระทบชื่อเสียงและความสัมพันธ์ ควรแยก "ข้อเท็จจริงจากทะเบียน" ออกจาก "การตีความของ agent"
- การเรียนรู้จากการปฏิเสธอย่างเดียวทำให้ระบบเรียนแค่ด้านลบ ไม่ได้บอกว่าสัญญาณที่ผ่านอนุมัติถูกจริงหรือไม่
- ภาพไม่มี evaluation หรือชุดเฉลยแยก มีแค่ LangSmith evals ที่ไม่ได้บอกว่าวัดอะไร
- ค่าใช้จ่าย Cloud Run ~$35–55/เดือนเป็นตัวเลขของผู้เขียน ไม่รวมค่า GPT-4o และ embedding ซึ่งน่าจะเป็นส่วนใหญ่ของต้นทุน

### นำไปใช้
- **เจ้าของ use case** · ตัดสินเกณฑ์ความมั่นใจต่อชนิดสัญญาณตามความเสี่ยง · วัดสัดส่วนงานที่เข้าคิวและอัตราถูกของงานที่ผ่านเอง (ต้องวัดก่อน)
- **ผู้ตรวจ (reviewer)** · ตัดสินอนุมัติ/ปฏิเสธพร้อมเหตุผลมาตรฐาน · วัดเวลารอในคิว และจำนวนกฎที่เกิดใหม่ต่อเดือน
- **ทีมคุณภาพ / compliance** · ตัดสินว่ากฎใหม่ใน procedural memory ต้องผ่านใครก่อนใช้ · วัดจำนวนกฎที่ถูกถอนเพราะทำให้ผลแย่ลง

### คนฟังอาจถาม
1. ทำไมไม่ fine-tune โมเดล → กฎในความจำเปลี่ยนได้ทันที ถูก และย้อนดูได้ว่ากฎไหนมาจากการปฏิเสธครั้งไหน
2. ความมั่นใจมาจากไหน → ภาพไม่บอก น่าจะเป็นคะแนนที่ LLM ให้ตัวเอง (อนุมาน) จึงต้องปรับเทียบกับข้อมูลจริง
3. ทำไมเกณฑ์ต่างกัน → สัญญาณแต่ละชนิดเสียหายต่างกันเมื่อผิด

## อภิธานศัพท์
| คำ | ความหมาย |
|---|---|
| Outcome switching | การเปลี่ยนตัวชี้วัดหลักของการทดลองหลังเริ่มแล้ว โดยไม่รายงานชัดเจน |
| HITL threshold | เกณฑ์ความมั่นใจต่ำสุดที่ผลของ agent จะผ่านไปเองได้ ต่ำกว่านั้นต้องให้คนตรวจ |
| LangMem | SDK ของ LangChain สำหรับความจำระยะยาวของ agent: semantic (ข้อเท็จจริง) · episodic (ประสบการณ์ที่ผ่านมา) · procedural (วิธีทำงาน ปรับผ่าน prompt) |
| Learning loop (จาก HITL) | วงที่เหตุผลการปฏิเสธของคนถูกแปลงเป็นกฎใน prompt ของ agent สำหรับครั้งต่อไป |
- ดู [[glossary#Supervisor-worker architecture]] · [[glossary#Procedural memory]] · [[glossary#Confidence-based routing]] · [[glossary#Confidence calibration]]

## ทบทวนความจำ
1. supervisor ใน MOSAIC ทำสามอย่างอะไร → แจกงาน · เรียกผู้เชี่ยวชาญ · รวมเป็นสรุปสุดท้าย
2. agent ไหนมีเกณฑ์ความมั่นใจต่ำสุดและสูงสุดในภาพ → Side Effect Checker 0.55 · Track Record 0.70
3. ความจำสามแบบใน LangMem ในภาพคืออะไร → episodic · procedural · semantic
4. เมื่อคนปฏิเสธสัญญาณ เกิดอะไรขึ้น → เหตุผลเข้า ProceduralStore เป็นกฎใหม่ที่ agent โหลดทุก session ต่อไป
5. ตัวเลขไหนในโพสต์ไม่ตรงกับภาพ → เกณฑ์สูงสุด 0.78 ในโพสต์ แต่ภาพสูงสุด 0.70

## เชื่อมโยง
- [[2026-12-14-atlas-ai-fde-architecture]] — HITL แบบตรวจการกระทำ (Atlas) เทียบกับ HITL แบบตามความมั่นใจ (MOSAIC)
- [[2026-11-17-decision-models-plus-llms]] — ผ่านด่านด้วย policy + confidence
- [[2026-12-08-where-agent-memory-lives]] — ความจำของ agent อยู่ที่ไหน
- [[2026-11-11-multi-agent-orchestration-vs-swarm]] — supervisor vs swarm
- [[2026-12-09-agent-durability-eleven-concepts]] — HITL และการรอ
- [[2026-12-14-persistent-agent-loop]] — LangGraph + memory ในระบบหลาย agent

## ภาคผนวก
### ตรวจข้อเท็จจริง
| ข้อความ | สถานะ | แหล่ง |
|---|---|---|
| ClinicalTrials.gov มี 400K+ studies | ✅ ถูกในฐานะขั้นต่ำ แต่ตัวเลขล่าสุดสูงกว่ามาก: แหล่งรองรายงาน ~600,000 การศึกษา (ก.ย. 2026 จาก endpoint /api/v2/stats/size) | [Epoch AI](https://epoch.ai/data/drug-trials-registered) |
| PubMed eUtils ใช้ฟรี ไม่ต้องใช้ key | ✅ ใช้ได้โดยไม่มี key แต่จำกัด 3 คำขอ/วินาที ถ้ามี key ได้ 10 | [NCBI E-utilities](https://www.ncbi.nlm.nih.gov/books/NBK25497/) |
| text-embedding-3-small ให้ 1536 มิติ | ✅ ค่าเริ่มต้น 1536 (ปรับลดได้) | [OpenAI embeddings guide](https://developers.openai.com/api/docs/guides/embeddings.md) |
| LangMem มีความจำ semantic/episodic/procedural และ procedural ปรับผ่าน prompt | ✅ ยืนยัน (episodic ยังไม่มีเครื่องมือเฉพาะตอนเปิดตัว) | [LangChain LangMem launch](https://blog.langchain.com/langmem-sdk-launch) |
| เกณฑ์ 0.55–0.78 | ❌ ขัดกับภาพของผู้เขียนเอง (ภาพสูงสุด 0.70) | ภาพต้นฉบับ |
| Cloud Run ~$35–55/เดือน | ⚠️ ยังไม่ได้ตรวจ · ไม่รวมค่า LLM | — |

## ถ้อยคำจากต้นฉบับ
- ชื่อภาพ: "MOSAIC – Multi-Agent Clinical Trial Intelligence Engine"
- Data Sources: "ClinicalTrials.gov API v2 · 400K+ studies · FREE · no auth" · "PubMed eUtils API · Research papers · FREE · no auth"
- Ingestion Layer: clinical_trials_client.py "requests · asyncio.to_thread · retry · paginati[on]" · pubmed_client.py "[es]earch + efetch · XML parse · batch · rate lim[it]" · document_parser.py "Raw JSON → ParsedStudy · ParsedPaper (Pydantic)" · ลูกศร "save raw" ไป GCP Storage
- GCP Storage Layer: Google Cloud Storage "raw/studies/ · raw/papers/ · processed/studies/ · processed/papers/" · Cloud SQL · PostgreSQL + pgvector "studies · chunks · signals · hitl_reviews · episodes · procedures · sponsor_knowledge"
- Processing Layer: chunker.py "500 words/chunk · 50-word overlap · Field-labelled · TextChunk output" · embedder.py "OpenAI embed · 3-small model · 1536 dims · batch size 50" · vector_store.py "asyncpg pool · Cosine <=> op · Filter by source · 144 chunks stored" · ลูกศร "embeddings" และ "store chunks"
- Memory Layer – LangMem: Episodic Memory "Past sessions saved · Semantic search · What did I find before? Never forgets" · Procedural Memory "How to reason · Updated by HITL · Rejection → new rule · All future sessions" · Semantic Memory "Sponsor knowledge · Credibility score · Broken promises count · Avg delay days"
- Agent Graph – LangGraph + GPT-4o (Parallel Execution): Supervisor Agent "Routes tasks · Activates specialists · Compiles final brief" · Broken Promises "Outcome switching detection · Signal: broken_promise · HITL threshold: 0.60" · Missing Results "Completed trials no results posted · missing_results · 0.65" · Track Record "Sponsor credibility scores over time · low_credibility · 0.70" · Pattern Finder "Cross-study patterns invisible to humans · cross_study · 0.65" · Side Effect Checker "Filing vs papers safety gap check · safety_gap · 0.55" · Timeline Analyst "Study vs own schedule · Silent delay detection · timeline_delay · 0.60" · ป้าย "feed-back loop" ด้านซ้าย
- ลูกศร: "low confidence" → HITL Gate · "signals" → FastAPI
- Human-in-the-Loop Gate: Review Queue "Low-confidence signals wait for human decision · Approve → signals table · Reject → memory update · Edit + fix summary" · The Learning Loop "Rejection reason → ProceduralStore update · New rule added to agent · Agent loads rule EVERY future session permanently"
- FastAPI + Cloud Run: POST /api/v1/analyze · GET /api/v1/signals · GET /api/v1/review/queue · PATCH /api/v1/review/{id} · GET /api/v1/memory/episodes · GET /api/v1/memory/procedures/{agent} · GET /api/v1/sponsors/{name} · GET /api/v1/health · Google Cloud Run "Serverless · Scales to zero · AMD64 Docker · 2GB RAM · 2vCPU · ~$35-55/month"
- Observability + External Intelligence: LangSmith "Agent traces · token usage · evals · prompt versions" · OpenAI API "GPT-4o (reasoning) · text-embedding-3-small" · GCP Secret Manager "OpenAI key · LangSmith key · DB creds" · GCP Cloud Logging "Agent activation logs · latency · pipeline health"
- ภาพเป็นสไตล์วาดมือ (sketch) ฟอนต์ monospace ข้อความบางส่วนถูกตัดขอบกล่อง
- ประโยคที่จำได้ (โพสต์): "For clinical trials, a hallucination isn't just a bug—it's a compliance disaster."
