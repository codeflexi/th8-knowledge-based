---
title: RAG 8 ขั้น — คำตอบผิดส่วนใหญ่มาจากสิ่งที่ค้นได้ ไม่ใช่จากโมเดล
source: infographic "Visualizing RAG — From raw knowledge to grounded AI answers" — Sameer Paradkar (Oolooroo.io ตามที่ระบุในภาพ) + โพสต์ประกอบที่ผู้ใช้แปะมา
source_date: unknown
captured: 2026-11-17
type: infographic
tags: [#RAG, #AI-architecture, #context-engineering, #LLMOps]
related: [[2026-11-17-enterprise-ai-data-leak-points]], [[2026-11-17-enterprise-context-fabric]], [[2026-11-12-ai-agent-context-types]], [[2026-11-17-enterprise-ai-orchestration-engine]], [[2026-11-17-ai-replayability]], [[2026-11-18-claude-ai-operating-system]], [[2026-12-01-controlling-hallucinations-agentic-ai]], [[2026-12-02-ai-skills-context-engineering-data-architecture]], [[2026-12-02-as-is-to-be-ai-harness-secure-rag]], [[2026-12-09-nine-concepts-ai-ready-data]]
---

# RAG 8 ขั้น — คำตอบผิดส่วนใหญ่มาจากสิ่งที่ค้นได้ ไม่ใช่จากโมเดล

**Infographic:** [rag-pipeline-infographic.html](../assets/rag-pipeline-infographic.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

**Replica:** [rag-pipeline-replica.html](../assets/rag-pipeline-replica.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

<!-- ═══ ชั้น 1: สรุปหน้าเดียว ═══ -->
## สรุปหน้าเดียว
**แก่นในประโยคเดียว:** RAG คือการหยิบหน้าเอกสารที่ถูกให้โมเดลอ่านก่อนตอบ ผ่าน 8 ขั้น (แหล่งความรู้ → ingest → embed → query → retrieve → ประกอบ context → generate → ตอบพร้อมแหล่งและ feedback) และทุกขั้นพังได้ในแบบของตัวเอง เมื่อคำตอบผิด ให้ดูก่อนว่าค้นอะไรมาได้ ไม่ใช่เปลี่ยนโมเดล
**ภาพเปรียบ:** พนักงาน call center ที่เก่งมากแต่เพิ่งเข้างาน ตอบลูกค้าได้ดีถ้ามีคนหยิบหน้าคู่มือที่ถูกฉบับมาวางให้ ถ้าตู้เอกสารมีคู่มือเก่าปนใหม่ หน้าถูกฉีกครึ่ง หรือคนหยิบเลือกหน้าผิด พนักงานก็ตอบผิดอย่างมั่นใจ ทั้งที่ไม่ใช่ความผิดของพนักงาน
**จำ 3 ข้อ**
1. **ขยะเข้า ขยะออก** — แหล่งเก่าหรือซ้ำ chunk ที่ตัดผิด metadata ที่หาย ทำให้ค้นผิดตั้งแต่ต้น
2. **ค้นให้ครบแล้วค่อยคัด** — top-k → hybrid (keyword + vector) → filter metadata → rerank แล้วจัด context พร้อมเลขอ้างอิง
3. **ตอบพร้อมแหล่ง และวัดผลกลับ** — ทุกคำตอบอ้างแหล่ง เก็บ feedback และวัดเพื่อกลับไปแก้แหล่งความรู้
**คำช่วยจำ:** "Ingest once · retrieve fresh · cite everything" (ตามภาพ)
**ภาพรวมเป็นขั้นตอน:** Ingest → Chunk → Embed → Index → Query → Retrieve → Rerank → Generate → Answer
**Think on Your Feet (60–90 วินาที)** — โครง: Problem → Cause → Solution
> หลายทีมเจอ "AI ตอบมั่ว" แล้วรีบเปลี่ยนโมเดล… ปัญหา คำตอบผิดทั้งที่โมเดลตอบตามที่อ่าน… สาเหตุ มันได้หน้าคู่มือผิดมา เหมือนพนักงานใหม่ที่เก่งแต่มีคนหยิบคู่มือฉบับเก่าให้ ผู้เขียนภาพบอกว่าตั๋ว "hallucination" ส่วนใหญ่ที่เขาเห็นจริง ๆ พังที่ขั้น 2 ถึง 6 คือการตัดเอกสาร การค้น และการจัด context… ทางแก้ เวลาคำตอบผิด เปิดดูก่อนว่าค้นอะไรมาได้ ถ้าหน้าที่ถูกไม่อยู่ในนั้น ปัญหาอยู่ที่การค้น ไม่ใช่โมเดล… ระบบของคุณเก็บไว้ไหมว่าแต่ละคำตอบใช้ chunk ไหน
**ทำพรุ่งนี้ได้เลย:** เลือกคำตอบที่ผู้ใช้กด 👎 มา 10 ข้อ แล้วดูว่า chunk ที่มีคำตอบที่ถูกอยู่ใน top-k หรือไม่ นับว่ากี่ข้อพังที่การค้น กี่ข้อพังที่การตอบ
**⚠️ ข้อควรระวัง:** "ตั๋ว hallucination ส่วนใหญ่พังที่ขั้น 2–6" เป็นประสบการณ์ของผู้เขียน ไม่มีตัวเลข · ภาพไม่พูดถึงการกรองตามสิทธิ์ผู้ใช้ ซึ่งเป็นจุดรั่วสำคัญของ RAG

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## ต้นฉบับพูดว่า vs ตีความ
**ตอบคำถาม:** RAG ทำงานอย่างไรตั้งแต่เอกสารดิบจนได้คำตอบที่อ้างแหล่ง และแต่ละขั้นพังอย่างไร · **ทำไมตอนนี้:** องค์กรส่วนใหญ่ใช้ RAG เป็นวิธีแรกให้ AI รู้เรื่องในบริษัท และเจอปัญหาคำตอบผิดที่โทษโมเดล
| ต้นฉบับพูดว่า | เราตีความว่า |
|---|---|
| LLM รู้จักอินเทอร์เน็ตถึงวันตัดข้อมูล แต่ไม่รู้จักบริษัทคุณ | RAG ไม่ได้ทำให้โมเดลฉลาดขึ้น แต่ให้ข้อมูลที่มันไม่มี ณ ตอนตอบ |
| ทุกขั้นมี "what to watch" ของตัวเอง | ต้องวัดแยกขั้น ไม่งั้นแก้ผิดจุด |
| Retrieval: top-k → hybrid → filters → rerank | ค้นกว้างก่อน (recall) แล้วคัดให้แม่น (precision) |
| Context assembly: dedupe, rank, pack, cite | การจัดลำดับและตัดซ้ำสำคัญเท่าการค้น เพราะ context มีขนาดจำกัดและโมเดลใช้ข้อมูลตรงกลางได้แย่กว่า |
| เมื่อคำตอบผิด อย่าเริ่มที่การเปลี่ยนโมเดล ให้ดูสิ่งที่ค้นได้ | ต้องเก็บ chunk ที่ใช้ในแต่ละคำตอบไว้ ถึงจะวินิจฉัยได้ |

## หลักการสำคัญ
1. **แหล่งความรู้มีเจ้าของ** — เอกสารเก่าหรือซ้ำต้องมีคนลบ ระบบไม่รู้เองว่าฉบับไหนถูก
2. **chunk ตามความหมาย ไม่ใช่ตามจำนวนตัวอักษรอย่างเดียว** — ตัดกลางตารางหรือกลางเงื่อนไข ทำให้คำตอบขาดครึ่ง
3. **วัดการค้นแยกจากการตอบ** — recall@k บอกว่าค้นเจอไหม groundedness บอกว่าตอบตามที่ค้นไหม
4. **อ้างแหล่งทุกคำตอบ** — ผู้ใช้ตรวจเองได้ และทีมรู้ว่า chunk ไหนพา

## เฟรมเวิร์ก
| ขั้น | ทำอะไร | ส่วนประกอบในภาพ | What to watch |
|---|---|---|---|
| 1 Knowledge sources | เนื้อหาดิบเข้าสู่ pipeline | docs, PDFs, websites, wikis, databases, app data | stale sources · duplicate content |
| 2 Ingest + preprocess | แปลงเป็น chunk สะอาดพร้อม metadata | parse → clean → normalize → tag → split (OCR, dedupe, chunks with overlap) | poor chunking · missing metadata |
| 3 Embed + index | chunk กลายเป็น vector เก็บใน index | embed model → dense vector → vector index (cosine, dot product, euclidean) | wrong model · weak indexing |
| 4 User query | ผู้ใช้ถามเป็นภาษาธรรมชาติ | question → embed ในพื้นที่ vector เดียวกัน → query rewrite (optional) | ambiguous query · poor formulation |
| 5 Retrieval | หาเนื้อหาที่เกี่ยวข้องที่สุด | top-k nearest → hybrid (keyword + vector) → metadata filters → rerank | low recall · noisy matches |
| 6 Context assembly | สร้าง prompt จากหลักฐานที่ดีที่สุด | retrieved → dedupe → rank → context pack → with citations | token limits · lost context |
| 7 Generation | ตอบโดยอิงหลักฐาน | evidence + question → LLM → grounded answer พร้อม [1][2] | ungrounded output · prompt overflow |
| 8 Answer + feedback | ส่งคำตอบพร้อมแหล่ง และเรียนรู้จาก feedback | answer → sources → 👍👎 → monitor → improve | missing citations · bad feedback data |
**วง feedback:** ขั้น 8 วนกลับไปปรับแหล่งความรู้ที่ขั้น 1 ("feedback loop · improve the sources")

## วิเคราะห์ 5 มุม
- **Business:** คุณภาพคำตอบขึ้นกับคุณภาพเอกสารภายใน งบที่ควรเพิ่มมักเป็นการดูแลเนื้อหา ไม่ใช่โมเดลที่แพงกว่า
- **Process:** ต้องมีวงทบทวน: คำตอบที่ถูก 👎 → หา chunk → แก้เอกสาร → index ใหม่
- **Technology:** ส่วนที่ปรับแล้วได้ผลมากมักเป็น chunking, hybrid search และ rerank มากกว่าการเปลี่ยน LLM
**ถ้าทำได้ จะเห็นอะไรเปลี่ยน:** แยกได้ทันทีว่าคำตอบผิดเพราะค้นไม่เจอ ค้นเจอแต่จัดลำดับผิด หรือโมเดลตอบเกินหลักฐาน

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| RAG (retrieval-augmented generation) | ค้นเอกสารที่เกี่ยวข้องก่อน แล้วให้โมเดลตอบโดยอิงเอกสารนั้น | หยิบหน้าคู่มือที่ถูกวางให้พนักงานก่อนตอบลูกค้า | AI ตอบเรื่องในบริษัทได้โดยไม่ต้องฝึกโมเดลใหม่ | ถามนโยบาย WFH แล้วได้คำตอบพร้อมอ้างคู่มือ HR | คิดว่าใส่เอกสารเข้าไปแล้วจบ ไม่ดูแลเนื้อหา |
| Chunking | ตัดเอกสารเป็นชิ้นขนาดพอดีให้ค้นและใส่ context ได้ มักมีส่วนซ้อนกันระหว่างชิ้น | ตัดหนังสือเป็นบัตรคำ แต่ละใบต้องอ่านแล้วเข้าใจได้เอง | ตัดดีค้นแม่น ตัดผิดคำตอบขาดครึ่ง | ตัดตามหัวข้อนโยบาย ไม่ตัดกลางตาราง | ตัดตามจำนวนตัวอักษรอย่างเดียวจนเงื่อนไขขาด |
| Embedding | การแปลงข้อความเป็นชุดตัวเลข (vector) ที่ข้อความความหมายใกล้กันจะได้ตัวเลขใกล้กัน | พิกัดบนแผนที่ความหมาย คำคล้ายกันอยู่ใกล้กัน | ค้นด้วยความหมายได้ ไม่ต้องตรงคำ | "ทำงานจากบ้าน" ใกล้กับ "remote work" | ใช้โมเดลที่ไม่รองรับภาษาไทยดี ค้นภาษาไทยพลาด |
| Hybrid search | ค้นสองทางรวมกัน: keyword (เช่น BM25) และ vector แล้วรวมผล | ถามบรรณารักษ์ที่ทั้งดูชื่อหนังสือและเข้าใจเรื่องที่ถาม | จับได้ทั้งคำเฉพาะ (รหัส ชื่อสินค้า) และความหมาย | ค้น "ฟอร์ม HR-07" ได้ตรง แม้ vector ไม่เข้าใจรหัส | ตั้งน้ำหนักสองทางไม่เหมาะกับข้อมูล |
| Reranking | ใช้โมเดลอีกตัวจัดลำดับผลค้นใหม่ให้แม่นขึ้น ก่อนส่งเข้า context | หัวหน้าคัดเอกสารจากกองที่ลูกน้องหามาให้เหลือที่ใช่ที่สุด | ใส่ context น้อยลงแต่ตรงขึ้น | ค้นมา 50 ชิ้น rerank เหลือ 5 | เพิ่มเวลาตอบและค่าใช้จ่าย |
| Lost in the middle | โมเดลใช้ข้อมูลที่อยู่ต้นหรือท้าย context ได้ดี แต่ใช้ข้อมูลตรงกลางได้แย่ลง | อ่านรายงานยาวแล้วจำได้แต่บทนำกับบทสรุป | ใส่ context เยอะไม่ได้แปลว่าตอบดีขึ้น | หลักฐานสำคัญอยู่ชิ้นที่ 12 จาก 20 แล้วถูกมองข้าม | ยัด top-k มากเกินไปแทนการจัดลำดับ |
**คำที่มีอยู่แล้ว:** [[glossary#Vector index / KNN]] — ขั้น 3 · [[glossary#Permission-aware retrieval]] — สิ่งที่ภาพไม่ได้พูดถึงในขั้น 5 · [[glossary#Groundedness check]] — ขั้น 7 · [[glossary#Context window]] · [[glossary#Context rot]] · [[glossary#Context compression]] — ขั้น 6

## มุมวิพากษ์
- ไม่พูดถึงสิทธิ์การเข้าถึง: retrieval ที่ไม่กรองตามสิทธิ์ผู้ใช้คือจุดรั่วข้อ 4 ในโน้ต data leak ([[2026-11-17-enterprise-ai-data-leak-points]]) ควรอยู่ในขั้น 5 คู่กับ metadata filters
- "ตั๋ว hallucination ส่วนใหญ่พังที่ขั้น 2–6" เป็นประสบการณ์ ไม่มีตัวเลขรองรับ แต่สอดคล้องกับผลของ Anthropic ที่ปรับแค่วิธีค้น (contextual + hybrid + rerank) ก็ลดการค้นพลาดได้ 67%
- เป็นภาพ RAG แบบทางเดียว ไม่ครอบคลุม agentic RAG ที่ agent ค้นหลายรอบเอง หรือการค้นจากฐานข้อมูลแบบ SQL ซึ่งเหมาะกับคำถามตัวเลขมากกว่า
- ไม่พูดถึงการประเมินผลแบบมีชุดทดสอบ (เช่น recall@k, groundedness) นอกจาก 👍👎 ซึ่งผู้ใช้ส่วนใหญ่ไม่กด
- ภาษาไทยมีปัญหาเฉพาะ: การตัดคำและ embedding ที่รองรับภาษาไทย ภาพไม่ครอบคลุม (ความเห็น)

## นำไปใช้
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง (รวมการไม่ทำ) | ตัวชี้วัด (baseline) |
|---|---|---|---|
| ตั้งเจ้าของแหล่งความรู้และรอบทบทวนเอกสาร | เจ้าของเนื้อหาแต่ละฝ่าย | ไม่มีใครอยากเป็นเจ้าของ · ไม่ทำ = ตอบจากคู่มือเก่า | % เอกสารใน index ที่มีเจ้าของและวันทบทวน |
| สร้างชุดคำถามทดสอบ 100 ข้อพร้อมเอกสารคำตอบ | AI platform lead + ฝ่ายธุรกิจ | ชุดทดสอบง่ายเกิน | recall@k และ groundedness (ต้องวัด baseline ก่อน) |
| เพิ่ม hybrid search และ rerank | Engineering | เวลาตอบเพิ่ม | recall@k ก่อน–หลัง, latency |
| เก็บ chunk ที่ใช้ทุกคำตอบ และกรองตามสิทธิ์ผู้ใช้ | Platform + Security | log มีข้อมูลลับ | % คำตอบที่ย้อนดู chunk ได้ |
**ตัวอย่างในบริบทไทย (สมมติ):** บริษัทค้าปลีกทำ AI ตอบคำถามพนักงานเรื่องสวัสดิการ ผู้ใช้บ่นว่าตอบวันลาผิด ทีมเปิดดู chunk พบว่าระบบดึงคู่มือปี 2023 ที่ยังไม่ถูกลบ และคู่มือปี 2026 ถูกตัดกลางตารางวันลา ทีมลบฉบับเก่า ตัด chunk ตามหัวข้อ เพิ่ม metadata "ปีที่มีผล" เพื่อกรอง แล้ววัดด้วยชุดคำถาม 100 ข้อ โดยไม่ได้เปลี่ยนโมเดลเลย

## เล่าต่อ
- **ถาม (เข้าใจ):** RAG ต่างจาก fine-tune ยังไง → **ตอบ:** fine-tune ปรับตัวโมเดลให้มีพฤติกรรมหรือความรู้ใหม่ RAG ไม่แตะโมเดล แต่หยิบเอกสารที่เกี่ยวข้องมาให้อ่านตอนถาม จึงอัปเดตความรู้ได้แค่เปลี่ยนเอกสาร และอ้างแหล่งได้
- **ถาม (ท้าทาย):** ถ้าโมเดลรับ context ได้เป็นล้าน token ยังต้อง RAG ไหม → **ตอบ:** ยังต้อง เพราะค่าใช้จ่ายต่อคำถาม เวลาตอบ และโมเดลใช้ข้อมูลกลาง context ได้แย่ลง การคัดให้แม่นยังได้ผลดีกว่า
- **ถาม (เริ่มยังไง):** ระบบตอบผิดบ่อย เริ่มแก้ตรงไหน → **ตอบ:** เปิดดู chunk ที่ใช้ในคำตอบผิด 10 ข้อ ถ้าหน้าที่ถูกไม่อยู่ในนั้น แก้การค้นหรือเอกสาร ถ้าอยู่แต่ตอบผิด ค่อยดู prompt หรือโมเดล

## ทบทวนความจำ
1. RAG 8 ขั้นในภาพคืออะไร → knowledge sources · ingest + preprocess · embed + index · user query · retrieval · context assembly · generation · answer + feedback
2. ขั้น retrieval ประกอบด้วยอะไรตามลำดับ → top-k nearest → hybrid (keyword + vector) → metadata filters → rerank
3. คำตอบผิดควรเริ่มตรวจที่ไหน → ดู chunk ที่ค้นได้ก่อน ว่าหลักฐานที่ถูกอยู่ในนั้นไหม
4. Lost in the middle คืออะไร → โมเดลใช้ข้อมูลกลาง context ได้แย่กว่าต้นและท้าย (Liu et al., 2023)
5. Anthropic รายงานว่า contextual + hybrid + rerank ลดการค้นพลาดได้เท่าไร → 67% (จาก 5.7% เหลือ 1.9%, วัดที่ top-20)

## เชื่อมโยง
- [[2026-11-17-enterprise-ai-data-leak-points]] — RAG retrieval และ vector DB คือจุดรั่วข้อ 4–5 ภาพนี้ไม่พูดถึงสิทธิ์
- [[2026-11-17-enterprise-context-fabric]] — context fabric คือการทำขั้น 1–6 ระดับองค์กร พร้อมกรองความสดและความน่าเชื่อถือ
- [[2026-11-12-ai-agent-context-types]] — retrieved docs คือ context แบบ "รู้" ที่มีราคาเป็น token
- [[2026-11-17-enterprise-ai-orchestration-engine]] — enterprise RAG และ context compression คือขั้น context orchestration ของภาพนั้น
- [[2026-11-17-ai-replayability]] — การเก็บ chunk ที่ใช้ตอบคือส่วนหนึ่งของ runtime snapshot
- [[2026-11-18-claude-ai-operating-system]] — Project ที่ไฟล์เยอะสลับเป็น RAG จึงมีจุดพังแบบเดียวกัน
- [[2026-12-01-controlling-hallucinations-agentic-ai]] — grounding คือ RAG ที่มี rerank และอ้างอิง
- [[2026-12-02-ai-skills-context-engineering-data-architecture]] — ช่อง Retrieved docs และท่า Select แบบละเอียด
- [[2026-12-02-as-is-to-be-ai-harness-secure-rag]] — จุดรั่วของข้อมูลและ RAG pipeline
- [[2026-12-09-nine-concepts-ai-ready-data]] — RAG แปดขั้นอีกมุม: คำตอบผิดมาจากสิ่งที่ค้นได้

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->
## ภาคผนวก
### ข้อความจากภาพ
**แหล่งภาพ:** infographic แนวตั้ง พื้นครีม ท้ายภาพ "Oolooroo.io" และ "Sameer Paradkar"
**หัวเรื่อง:** Retrieval-Augmented Generation · Visualizing RAG · จากความรู้ดิบสู่คำตอบ AI ที่อิงหลักฐาน: การค้นให้ context จริงกับ LLM (เรียบเรียง) · ฟองคำพูดมุมขวา: "Give the model the right context." กับรูปถังความรู้ (knowledge)
**1 Knowledge sources:** เนื้อหาดิบเข้าสู่ pipeline (เรียบเรียง) · Docs · PDFs · Websites · Wikis · Databases · App data → Knowledge pipeline · What to watch: stale sources · duplicate content
**2 Ingest + preprocess:** แปลงเป็น chunk ที่สะอาดและมีโครงสร้างพร้อม metadata (เรียบเรียง) · parse → clean → normalize → tag → split · OCR · dedupe · normalize text · metadata · chunks with overlap · What to watch: poor chunking · missing metadata
**3 Embed + index:** แต่ละ chunk กลายเป็น vector เก็บใน index พร้อม metadata (เรียบเรียง) · chunks → embed model → dense vector (−0.31 0.72 … 0.47) → vector index · similarity: cosine · dot product · euclidean · What to watch: wrong model · weak indexing
**4 User query:** ผู้ใช้ถามเป็นภาษาธรรมชาติ (เรียบเรียง) · user → "What's our remote work policy?" → embed → (0.22 −0.11 …) → query rewrite (optional) · embedded into the same vector space · What to watch: ambiguous query · poor formulation
**5 Retrieval:** หาเนื้อหาที่เกี่ยวข้องที่สุดใน vector store (และที่อื่น) (เรียบเรียง) · index → top-k nearest → hybrid keyword + vector → filters metadata → rerank · What to watch: low recall · noisy matches
**6 Context assembly:** สร้าง prompt ที่อิงหลักฐานที่ดีที่สุด (เรียบเรียง) · retrieved → dedupe → rank (1 2 3) → context pack → with citations: [1] HR policy · [2] Benefits · [3] Intranet · What to watch: token limits · lost context
**7 Generation:** retrieve + augment + generate คำตอบที่อิงหลักฐาน (เรียบเรียง) · evidence + "What's our remote work policy?" → LLM → grounded answer: ทำงานจากที่อื่นได้ไม่เกิน 3 วันต่อสัปดาห์ เมื่อหัวหน้าอนุมัติ [1][2] (เรียบเรียง) · What to watch: ungrounded output · prompt overflow
**8 Answer + feedback:** ส่งคำตอบพร้อมแหล่ง และเรียนรู้จาก feedback (เรียบเรียง) · answer [1][2][3] → sources → feedback 👍👎 → monitor → improve · What to watch: missing citations · bad feedback data
**ด้านขวา:** เส้นประ "Feedback loop · improve the sources" จากขั้น 8 กลับขั้น 1
**Core flow:** Ingest → Chunk → Embed → Index → Query → Retrieve → Rerank → Generate → Answer
**ท้ายภาพ:** Ingest once · retrieve fresh · cite everything
**โครงสร้างภาพ:** 8 แถวเรียงลง มีวงกลมเลขด้านซ้ายต่อกันด้วยเส้นประ แต่ละแถว: ชื่อขั้นสีเขียวและคำอธิบาย · แผนภาพไอคอนพร้อมลูกศร · กล่องแดง "What to watch" ด้านขวา · แถบ core flow ด้านล่าง · ตัวอย่างคำถามเดียว (remote work policy) ร้อยตั้งแต่ขั้น 4 ถึง 8
**สิ่งที่ภาพเพิ่มจากข้อความ:** วางจุดพังของแต่ละขั้นไว้ข้างขั้นนั้น ทำให้ใช้เป็นแผนที่วินิจฉัยได้

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| RAG = ค้นเอกสารจาก index แล้วให้โมเดลตอบโดยอิงเอกสาร | ✅ ยืนยัน — Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (arXiv, 22 พ.ค. 2020) | งานวิจัย: [arXiv 2005.11401](https://arxiv.org/abs/2005.11401) |
| Hybrid (keyword + vector) และ rerank ช่วยให้ค้นแม่นขึ้น | ✅ Anthropic (19 ก.ย. 2024): contextual embeddings ลดการค้นพลาด 35%, + contextual BM25 ลด 49%, + rerank ลด 67% (5.7% → 1.9%, วัดที่ top-20) — ชุดข้อมูลของ Anthropic เอง | ต้นทาง: [Anthropic — Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval) |
| "Lost context" เมื่อ context ยาว | ✅ Liu et al., Lost in the Middle (arXiv ก.ค. 2023, TACL): โมเดลใช้ข้อมูลต้นและท้าย context ได้ดีกว่าตรงกลาง | งานวิจัย: [arXiv 2307.03172](https://arxiv.org/abs/2307.03172) |
| ตั๋ว hallucination ส่วนใหญ่พังที่ขั้น 2–6 | ⚠️ ประสบการณ์ของผู้เขียน ไม่มีตัวเลข | — |

### แหล่งอ้างอิง
- infographic ต้นฉบับ (Sameer Paradkar, Oolooroo.io) และโพสต์ประกอบที่ผู้ใช้แนบมา
- [Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401)
- [Anthropic, Introducing Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval)
- [Liu et al., Lost in the Middle](https://arxiv.org/abs/2307.03172)
