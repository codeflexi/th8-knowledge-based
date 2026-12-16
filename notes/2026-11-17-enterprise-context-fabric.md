---
title: Enterprise Context Fabric — องค์กรเป็นเจ้าของบริบท โมเดลเปลี่ยนได้ บริบทต้องผ่านด่านก่อนถึง AI
source: 'Infographic "Enterprise Context Fabric — Architecture for Trusted Enterprise AI" (มี QR code และลายเซ็นมุมซ้ายล่าง ไม่ระบุชื่อผู้เขียน) — ผู้ใช้แนบมา ไม่มีลิงก์'
source_date: unknown
captured: 2026-11-17
type: infographic
tags: [#context-engineering, #AI-agent, #AI-governance, #semantic-layer, #knowledge-graph, #enterprise-architecture]
related: [[2026-11-12-context-ontology-semantic-layer]], [[2026-11-12-ai-agent-context-types]], [[2026-11-16-ai-agent-reference-architecture]], [[2026-11-12-modern-data-platform-meaning-layers]], [[2026-11-17-self-service-data-platform-ai-agents]], [[2026-11-13-target-enterprise-architecture-layers]], [[2026-11-17-ea-operating-model-transformation]], [[2026-11-17-decision-models-plus-llms]], [[2026-11-17-integration-to-autonomous-orchestration]], [[2026-11-17-data-fabric-mesh-knowledge-graph]], [[2026-11-17-visualizing-rag-pipeline]], [[2026-11-18-claude-ai-operating-system]], [[2026-11-18-enterprise-ai-platform-before-use-cases]], [[2026-11-20-ai-agent-cost-context-engineering]], [[2026-12-02-agentic-memory-short-long-term]], [[2026-12-02-ai-skills-context-engineering-data-architecture]], [[2026-12-08-context-graph-what-how-why]], [[2026-12-16-twelve-data-architectures-where-context-lives]]
---

# Enterprise Context Fabric — องค์กรเป็นเจ้าของบริบท โมเดลเปลี่ยนได้ บริบทต้องผ่านด่านก่อนถึง AI

**Infographic:** [context-fabric-infographic.html](../assets/context-fabric-infographic.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

**Replica:** [context-fabric-replica.html](../assets/context-fabric-replica.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

<!-- ═══ ชั้น 1: สรุปหน้าเดียว ═══ -->
## สรุปหน้าเดียว
**แก่นในประโยคเดียว:** AI ในองค์กรจะเชื่อถือได้เมื่อองค์กรสร้าง "ชั้นบริบท" ของตัวเอง (ความหมาย ความสัมพันธ์ สิทธิ์ ที่มา) แยกจากโมเดล แล้วให้บริบทผ่านด่านคัดกรองก่อนถึงโมเดล และใช้ AI เฉพาะงานที่ต้องคิด งานที่มีกฎชัดให้ซอฟต์แวร์ทำ
**ภาพเปรียบ:** ห้องสมุดกฎหมายของสำนักงานทนาย: เอกสาร สัญญา และคำพิพากษาจัดหมวด มีดัชนี มีบันทึกว่าฉบับไหนล่าสุดและใครดูได้ (context fabric) ทนายคนใหม่หรือคนเก่าก็ใช้ห้องสมุดเดียวกันได้ (โมเดลเปลี่ยนได้) ก่อนส่งแฟ้มให้ทนาย เสมียนคัดเฉพาะฉบับที่เกี่ยวข้อง เป็นฉบับล่าสุด และทนายคนนั้นมีสิทธิ์อ่าน (context admission) ส่วนงานกรอกแบบฟอร์มศาลใช้แบบฟอร์มมาตรฐาน ไม่ต้องให้ทนายคิดใหม่ (deterministic execution) (อนุมาน)
**จำ 3 ข้อ**
1. **บริบทเป็นของเรา โมเดลเป็นของเช่า** — ข้อมูลบอก AI ว่ามีอะไร บริบทบอกว่าหมายถึงอะไร องค์กรเป็นเจ้าของ semantic layer, knowledge graph, metadata, process ส่วน GPT / Claude / Gemini / Llama เป็นชิ้นที่เปลี่ยนได้
2. **เชื่อมได้ ≠ เชื่อได้** — บริบทต้องผ่านด่านห้าข้อ: เกี่ยวข้อง · สด · มาจากแหล่งที่ถูกต้อง · มีสิทธิ์ · อธิบายได้ และส่งไปเท่าที่จำเป็น (minimum sufficient context)
3. **คิดเมื่อจำเป็น ทำแบบแน่นอนเมื่อทำได้** — ถาม "งานนี้ต้องใช้เหตุผลไหม" ถ้าใช่ใช้ AI ถ้าไม่ใช่ใช้ rules engine, SQL, workflow, API และให้คนอนุมัติ
**คำช่วยจำ:** "เป็นเจ้าของบริบท · กรองก่อนเข้า · คิดเมื่อจำเป็น"
**ภาพรวมเป็นขั้นตอน:** Data → Meaning → Context → Intelligence → Decision → Action
**Think on Your Feet (60–90 วินาที)** — โครง: Problem → Cause → Solution
> หลายองค์กรเปลี่ยนโมเดล AI ทุกไม่กี่เดือน แต่คำตอบยังผิดเหมือนเดิม มีสามเรื่อง… ปัญหา AI ตอบได้คล่อง แต่ใช้ข้อมูลผิดฉบับ ไม่รู้ว่าลูกค้าคนนี้ผูกกับสัญญาไหน และบางครั้งอ่านข้อมูลที่ผู้ถามไม่มีสิทธิ์เห็น… สาเหตุ เราลงทุนที่โมเดล แต่ไม่ได้ลงทุนที่ความหมายและกติกาของข้อมูลองค์กร… ทางแก้ สร้างชั้นบริบทที่องค์กรเป็นเจ้าของ ให้ทุกโมเดลใช้ร่วมกัน คัดบริบทให้ผ่านเกณฑ์ห้าข้อก่อนส่ง และงานที่มีกฎชัดอย่างคำนวณส่วนลด ให้ซอฟต์แวร์ทำแทน AI เช่น ถามว่าลูกค้ารายนี้ได้ส่วนลดเท่าไร AI หาว่าใช้สัญญาไหน แต่ตัวเลขส่วนลดมาจาก rules engine — งานไหนในบริษัทคุณที่ใช้ AI ทั้งที่จริง ๆ แค่ SQL ก็พอ?
**ทำพรุ่งนี้ได้เลย:** เลือก use case AI หนึ่งตัว แล้วแยกขั้นตอนเป็นสองคอลัมน์: ขั้นที่ต้องใช้เหตุผล กับขั้นที่มีกฎชัด จากนั้นเขียนว่าแต่ละขั้นใช้บริบทอะไร มาจากไหน ใครมีสิทธิ์
**⚠️ ข้อควรระวัง:** "Context fabric" ยังไม่ใช่มาตรฐาน แต่ละผู้ขายและนักวิเคราะห์ใช้คำต่างกัน (context layer, knowledge fabric, context engineering) · สูตร "trusted = relevant × fresh × authoritative × authorized × explainable" เป็นกรอบของผู้เขียน ไม่มีตัวชี้วัดรองรับ

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## ต้นฉบับพูดว่า vs ตีความ
**ตอบคำถาม:** ต้องมีอะไรระหว่างข้อมูลองค์กรกับโมเดล AI ถึงจะไว้ใจผลได้ · **ทำไมตอนนี้:** โมเดลออกใหม่ทุกไม่กี่เดือน องค์กรที่ผูกความรู้ไว้กับโมเดลหรือ prompt ต้องเริ่มใหม่ทุกครั้ง
| ต้นฉบับพูดว่า | เราตีความว่า |
|---|---|
| Data tells AI what exists. Context tells AI what it means. | ข้อมูลใน warehouse ยังไม่พอ ต้องมีความหมาย ความสัมพันธ์ เจ้าของ และสิทธิ์ติดไปด้วย |
| บริบทองค์กร 9 ด้าน: business, organization, data, process, technology, semantics, knowledge, reachability, governance | ใช้เป็น checklist ว่า use case หนึ่งต้องการบริบทด้านไหนบ้าง |
| Connected context ≠ trusted context · เฉพาะบริบทที่ผ่านด่านจึงไปถึง intelligence | เชื่อมระบบได้ไม่ได้แปลว่าควรส่งทั้งหมดให้ AI ต้องมีด่านคัดกรองก่อน |
| Model is a replaceable capability · business architecture stays stable as models change | ลงทุนที่ชั้นบริบทได้ประโยชน์ระยะยาวกว่าลงทุนที่โมเดลตัวเดียว |
| AI where reasoning is required, software where reliable execution is sufficient | ลดต้นทุนและความเสี่ยง: ใช้ LLM น้อยลง แต่ใช้ถูกที่ |
| The enterprise owns the context · the model provides intelligence · governance defines the boundary · software executes the outcome | แบ่งหน้าที่สี่ฝ่ายชัด ใช้เป็นหลักออกแบบและหลักตัดสินว่าใครรับผิดชอบเมื่อผิดพลาด |
## หลักการสำคัญ
1. **Context first, model second** — ความหมายและกติกาขององค์กรต้องมีก่อนเลือกโมเดล เพราะเปลี่ยนโมเดลง่ายกว่าเปลี่ยนความหมาย
2. **Minimum sufficient context** — ส่งเท่าที่งานต้องใช้ ลดต้นทุน ลดการรั่วของข้อมูล และลดคำตอบหลงประเด็น
3. **Deterministic where possible** — งานที่มีกฎชัดให้ซอฟต์แวร์ทำ ผลตรวจซ้ำได้และอธิบายได้
4. **Governance และ observability ครอบทุกชั้น** — identity, provenance, explainability, decision traceability, cost, latency, quality, risk
## เฟรมเวิร์ก
```
Enterprise reality (ลูกค้า บัญชี สัญญา ธุรกรรม process เจ้าของ policy)
→ Enterprise context 9 ด้าน → CONTEXT FABRIC (semantic layer · knowledge graph · vector/retrieval · operational data · process context · context memory · metadata/lineage · reachability · orchestration)
→ CONTEXT ADMISSION (relevant · fresh · authoritative · authorized · explainable)
→ งานนี้ต้องใช้เหตุผลไหม? ใช่ → scenario-driven intelligence (LLM, ML, agentic AI, automation บน AI platform ที่เปลี่ยนโมเดลได้) · ไม่ → deterministic execution (rules, SQL, code, workflow, API, transactions, human approval)
→ Decision / Action → business outcomes
```
รายการเต็มในภาคผนวก · ด้านซ้ายคือหลัก 10 ข้อ ด้านขวาคือ trust/governance/observability 14 ข้อ
## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Context fabric | ชั้นกลางที่องค์กรเป็นเจ้าของ รวมความหมาย ความสัมพันธ์ ข้อมูล process สิทธิ์ และที่มา ให้ทุกโมเดลและ agent ใช้ร่วมกัน | ห้องสมุดกลางที่จัดหมวดและมีทะเบียน ใครมาใช้ก็ได้เล่มเดียวกัน | เปลี่ยนโมเดลได้โดยไม่ต้องสร้างความรู้ใหม่ | semantic layer + knowledge graph + catalog ที่ agent ทุกตัวเรียกผ่าน API เดียว | ซื้อเครื่องมือชื่อ "fabric" แล้วคิดว่าได้ความหมายมาเอง |
| Context admission | ด่านคัดบริบทก่อนส่งให้ AI ตามเกณฑ์ เกี่ยวข้อง สด มาจากแหล่งที่ถูกต้อง มีสิทธิ์ และอธิบายได้ | เสมียนคัดแฟ้มก่อนส่งทนาย เอาเฉพาะฉบับล่าสุดที่ทนายคนนั้นมีสิทธิ์ดู | ลดคำตอบผิดฉบับและข้อมูลรั่ว | ราคาสินค้าดึงจากระบบราคาที่อนุมัติแล้ว ไม่ใช่จากอีเมลเก่า | ตรวจแค่สิทธิ์ ไม่ตรวจความสด |
| Minimum sufficient context | ส่งบริบทให้ AI เท่าที่งานนั้นต้องใช้ ไม่ใช่ทั้งหมดที่หาได้ | ให้คนส่งของรู้แค่ที่อยู่และเบอร์โทร ไม่ต้องรู้ประวัติการซื้อทั้งหมด | ลดต้นทุน token และความเสี่ยง PDPA | agent ตอบสถานะคำสั่งซื้อเห็นแค่ order นั้น | ตัดมากเกินจน AI ตอบไม่ได้ |
| Deterministic execution | ให้ซอฟต์แวร์ที่ผลแน่นอน (rules, SQL, workflow, API) ทำงานที่มีกฎชัด แทน AI | เครื่องคิดเลขคิดภาษี ไม่ต้องให้คนประมาณ | ผลตรวจซ้ำได้ ต้นทุนต่ำ audit ง่าย | AI เลือกโปรโมชันที่เข้าเงื่อนไข rules engine คำนวณยอด | ให้ LLM คำนวณตัวเลขเงินเอง |
| Model-agnostic architecture | ออกแบบให้เปลี่ยนผู้ให้บริการโมเดลได้โดยไม่รื้อส่วนอื่น | ปลั๊กมาตรฐานที่เสียบเครื่องใช้ไฟฟ้ายี่ห้อไหนก็ได้ | ไม่ติดผู้ขายรายเดียว ต่อรองราคาได้ | model routing + provider abstraction + eval ชุดเดียว | เขียน prompt ผูกกับโมเดลเดียวจนย้ายไม่ได้ |
**คำที่มีอยู่แล้ว:** [[glossary#Context engineering]] — fabric คือโครงสร้างระดับองค์กรที่ context engineering ใช้ · [[glossary#Semantic layer]] · [[glossary#Knowledge graph]] · [[glossary#Ontology]] · [[glossary#Ingestion metadata / Provenance]] · [[glossary#Least privilege (สำหรับ agent)]] · [[glossary#MCP (Model Context Protocol)]]
## มุมวิพากษ์
- คำว่า "context fabric" ยังไม่มีนิยามมาตรฐาน ผู้ขาย (Atlan, DataHub, Microsoft Fabric) และนักวิเคราะห์ (Forrester, Gartner) ใช้คำคล้ายกันคนละความหมาย ก่อนซื้อต้องถามว่าครอบคลุมชั้นไหนจริง
- ภาพวาดทุกชิ้นเท่ากัน แต่ต้นทุนไม่เท่ากัน: knowledge graph และ semantic layer ใช้คนและเวลามาก องค์กรเล็กเริ่มจาก glossary + catalog + สิทธิ์ก่อนได้
- ด่าน admission ห้าข้อไม่บอกวิธีวัด "fresh" กับ "authoritative" ต้องนิยามต่อ data product เอง (เช่น อายุข้อมูลไม่เกิน 1 วัน, ระบบต้นทางที่ยอมรับ)
- ภาพไม่มีตัวเลขผลลัพธ์ ซึ่งดีกว่าภาพในซีรีส์อื่นที่ใส่ตัวเลขไม่มีแหล่ง
## นำไปใช้
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง (รวมการไม่ทำ) | ตัวชี้วัด (baseline) |
|---|---|---|---|
| ทุก use case AI ต้องแยกขั้นที่ต้องใช้เหตุผลกับขั้น deterministic | AI product owner + architect | ไม่ทำ: ใช้ LLM คำนวณเงิน ผิดแบบตรวจไม่ได้ | % ขั้นตอนที่ใช้ LLM ต่อ use case (ต้องวัด baseline ก่อน) |
| ตั้งเกณฑ์ admission ต่อแหล่งบริบท (ความสด แหล่งที่ยอมรับ สิทธิ์) | data owner ของแต่ละ domain | เกณฑ์เข้มเกินจน AI ไม่มีข้อมูลตอบ | % คำตอบที่อ้างแหล่งที่ผ่านเกณฑ์ |
| ให้ agent เรียกบริบทผ่านชั้นกลาง ไม่ต่อระบบตรง | platform lead | ทีมทำทางลัดต่อ DB ตรง | จำนวน agent ที่ต่อระบบตรง |
| ทำ eval ชุดเดียวใช้ได้กับทุกโมเดล | AI platform team | เปลี่ยนโมเดลแล้วคุณภาพตกโดยไม่รู้ | คะแนน eval ก่อน/หลังเปลี่ยนโมเดล |
**ตัวอย่างในบริบทไทย (สมมติ):** ผู้จัดจำหน่ายสินค้าอุปโภค ทำ AI ตอบเซลส์ว่า "ร้านนี้ได้ส่วนลดเท่าไร" — บริบทที่ต้องใช้: ลูกค้า → สัญญา → เงื่อนไขโปร (semantics + knowledge graph) · ด่าน admission: สัญญาฉบับล่าสุดที่อนุมัติแล้ว และเซลส์คนนี้ดูแลร้านนี้ · AI หาว่าใช้เงื่อนไขไหน · rules engine คำนวณส่วนลด · ยอดเกินวงเงินส่งให้หัวหน้าอนุมัติ · log ทุกขั้นเพื่อย้อนตรวจ
## เล่าต่อ
- **ถาม (เข้าใจ):** ต่างจาก RAG ยังไง → **ตอบ:** RAG เป็นเทคนิคดึงข้อความมาให้โมเดล context fabric คือระบบที่ทำให้สิ่งที่ดึงมาถูกฉบับ มีสิทธิ์ และมีความหมายตรงกันทั้งองค์กร RAG เป็นแค่ชิ้นหนึ่งในนั้น
- **ถาม (ท้าทาย):** ไม่ทำก็ใช้ AI ได้นี่ → **ตอบ:** ใช้ได้กับงานส่วนตัว แต่งานที่มีเงินหรือข้อมูลลูกค้าเกี่ยว ถ้าตอบผิดฉบับหรืออ่านข้อมูลเกินสิทธิ์ ความเสียหายสูงกว่าค่าทำชั้นบริบท
- **ถาม (เริ่มยังไง):** → **ตอบ:** เลือก use case เดียว ทำ glossary + แหล่งข้อมูลที่ยอมรับ + สิทธิ์ ให้ครบสำหรับ use case นั้นก่อน แล้วค่อยขยาย
## ทบทวนความจำ
1. ข้อมูลกับบริบทต่างกันอย่างไรตามภาพนี้ → ข้อมูลบอกว่ามีอะไร บริบทบอกว่าหมายถึงอะไร
2. ด่าน context admission ห้าข้อ → relevant · fresh · authoritative · authorized · explainable
3. เมื่อไรใช้ AI เมื่อไรใช้ deterministic execution → ใช้ AI เมื่องานต้องใช้เหตุผล งานที่มีกฎชัดใช้ rules/SQL/workflow/API
4. สี่ฝ่ายในแถบล่างของภาพทำหน้าที่อะไร → องค์กรเป็นเจ้าของบริบท · โมเดลให้ความฉลาด · governance กำหนดขอบเขต · ซอฟต์แวร์ลงมือ
5. ทำไมต้อง model-agnostic → โมเดลเปลี่ยนเร็ว ถ้าความรู้อยู่ในชั้นบริบทขององค์กร เปลี่ยนโมเดลได้โดยไม่เริ่มใหม่
## เชื่อมโยง
- [[2026-11-12-context-ontology-semantic-layer]] — สามชั้นความหมาย (context · ontology · semantic layer) คือแกนกลางของ context fabric
- [[2026-11-12-ai-agent-context-types]] — ชนิดของบริบทที่ agent ต้องใช้ และหลัก "รู้เท่าที่จำเป็น" ตรงกับ minimum sufficient context
- [[2026-11-16-ai-agent-reference-architecture]] — โมเดลเสนอ policy อนุญาต ลงมือแบบย้อนได้ ตรงกับการแยก intelligence ออกจาก deterministic execution
- [[2026-11-12-modern-data-platform-meaning-layers]] — ห้าคำถามของ data platform เป็นฐานข้อมูลที่ context fabric ต่อยอด
- [[2026-11-17-self-service-data-platform-ai-agents]] — agent บน data platform ต้องได้บริบทผ่านด่านแบบนี้ ไม่ต่อระบบตรง
- [[2026-11-13-target-enterprise-architecture-layers]] — context fabric อยู่ระหว่างชั้น Data & AI กับชั้น Application ของ target EA
- [[2026-11-17-ea-operating-model-transformation]] — ช่อง automation & AI ต้องตัดสินใจคู่กับ "AI คิด หรือซอฟต์แวร์ทำ"
- [[2026-11-17-decision-models-plus-llms]] — ทางแยก "ต้องใช้เหตุผลไหม" ของ context fabric คือ decision layer ในภาพนี้
- [[2026-11-17-integration-to-autonomous-orchestration]] — canonical data contracts และ metadata ในภาพคือ context ที่ agent ต้องใช้ตัดสินใจ
- [[2026-11-17-data-fabric-mesh-knowledge-graph]] — context fabric สำหรับ AI ใช้ทั้งสามอย่าง: ข้อมูลที่ไหลถึง มีเจ้าของ และมีความหมาย
- [[2026-11-17-visualizing-rag-pipeline]] — context fabric คือการทำขั้น 1–6 ระดับองค์กร พร้อมกรองความสดและความน่าเชื่อถือ
- [[2026-11-18-claude-ai-operating-system]] — ระดับองค์กรของความคิดเดียวกัน: บริบทที่ดูแลเป็นระบบ
- [[2026-11-18-enterprise-ai-platform-before-use-cases]] — ชั้น 1–3 ในมุมบริบทกลางขององค์กร
- [[2026-11-20-ai-agent-cost-context-engineering]] — ชั้นบริบทระดับองค์กร (คัดก่อนส่ง) ที่ context router ในภาพนี้ไปดึง
- [[2026-12-02-agentic-memory-short-long-term]] — context admission และ minimum sufficient context
- [[2026-12-02-ai-skills-context-engineering-data-architecture]] — บริบทระดับองค์กร เชื่อมชั้นบริบทกับชั้นข้อมูล
- [[2026-12-08-context-graph-what-how-why]] — context fabric ระดับองค์กร ภาพนี้เพิ่มชั้นการตัดสินใจ
- [[2026-12-16-twelve-data-architectures-where-context-lives]] — context fabric ขององค์กร

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->
## ภาคผนวก
### ข้อความจากภาพ
**แหล่งภาพ:** infographic แนวนอน มี QR code มุมขวาบน ลายเซ็นมุมซ้ายล่าง ไม่มีชื่อผู้เขียนที่อ่านได้
**หัวเรื่อง:** ENTERPRISE CONTEXT FABRIC · Architecture for Trusted Enterprise AI · Enterprise Context → Trusted Intelligence → Decision → Action
**Architectural principles (ซ้าย):** Context first, model second · Hybrid by design · Model-agnostic · Minimum sufficient context · Deterministic where possible · Governance by design · Explainability by design · Scenario-driven intelligence · Reusable enterprise context · Secure and observable · Business outcome first
**Enterprise reality:** Customers · Accounts · Products · Contracts · Finance · Sales · HR · Operations · Supply Chain · Risk · IT · Partners · เส้นความสัมพันธ์: Customer → Account → Contract → Product → Transaction → Process → Owner → Policy → Current State · คำพูด: "Data tells AI what exists. Context tells AI what it means."
**Enterprise context (9 ด้าน):** Business (products, customers, revenue, KPIs, contracts, capabilities) · Organization (teams, roles, ownership, decision rights, responsibilities) · Data (operational, analytical, metadata, lineage, quality) · Process (workflow state, events, decisions, lifecycle, exceptions) · Technology (applications, platforms, services, dependencies, capabilities) · Semantics (ontology, taxonomy, glossary, definitions) · Knowledge (policies, docs, institutional knowledge, domain expertise) · Reachability (APIs, tools, services, people, actions, capabilities) · Governance (identity, AuthZ, provenance, policy, audit, compliance)
**Context fabric:** Semantic layer · Knowledge graph · Vector / retrieval · Operational data · Process context · Context memory · Metadata / lineage · Enterprise reachability · Context orchestration · "One enterprise context foundation: many models · many agents · many workflows · many business scenarios"
**Context admission:** Relevant · Fresh · Authoritative · Authorized · Explainable · "Connected context ≠ trusted context — only admitted context reaches intelligence" · Trusted context = relevant × fresh × authoritative × authorized × explainable → Trusted context
**Minimum sufficient context:** Retrieve → Validate → Authorize → Filter → Rank → Compress → Reason → Explain → Act · "Minimum sufficient context > maximum context" · ใช้เฉพาะบริบทที่ scenario ต้องการ (เรียบเรียง)
**Does this task require reasoning?** YES → Scenario-driven intelligence: LLM/reasoning · ML/prediction · agentic AI/planning · specialized models · automation · AI platform / model abstraction: model routing · model selection · capability registry · provider abstraction · tool orchestration · evaluation · observability · cost/latency optimization · resilience/fallback · prompt/policy management · "Model is a replaceable capability": GPT · Claude · Gemini · Llama · specialized internal models · NO → Deterministic execution: rules engine · SQL · code/services · workflow engine · APIs · transactions · enterprise applications · human approval · "AI where reasoning is required. Software where reliable execution is sufficient."
**Decision / Action**
**Trust · governance · observability (ขวา):** Identity · Access control · Data governance · Security · Policy · Provenance · Explainability · Audit · Model evaluation · Decision traceability · Cost · Latency · Quality · Risk
**Business outcomes:** better decisions · faster time-to-decision · lower operational cost · reduced rework · lower exception rates · better customer experience · explainable decisions · risk control · reusable AI capabilities · enterprise scale
**แถบล่าง:** Data → Meaning → Context → Intelligence → Decision → Action · The enterprise owns the context · The model provides the intelligence · Governance defines the boundary · Software executes the outcome · Business architecture stays stable as models change
**โครงสร้างภาพ:** อ่านบนลงล่างเป็นกรวย: ความจริงขององค์กร → บริบท 9 ด้าน → fabric (แถบกลางสีเขียวอมฟ้า ใหญ่ที่สุด) → ด่าน admission (สีส้ม) → ทางแยก reasoning ใช่/ไม่ → decision · ซ้ายคือหลักการ ขวาคือ trust และ outcomes · ข้อความหลักอยู่ที่ "connected ≠ trusted" และทางแยก AI vs software
**สิ่งที่ภาพเพิ่มจากข้อความ:** ทางแยก "ต้องใช้เหตุผลไหม" และสูตร admission ห้าข้อ ซึ่งโน้ตเรื่อง context เดิมในคลังยังไม่มี
### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| "Enterprise Context Fabric" เป็นสถาปัตยกรรมที่มีนิยามชัด | ⚠️ ยังไม่เป็นมาตรฐาน — ใช้คำนี้ใน Towards Data Science และ SD Times ส่วนผู้ขายและนักวิเคราะห์ใช้ "context layer" | [SD Times](https://sdtimes.com/ai/the-context-advantage/) · [Towards Data Science](https://towardsdatascience.com/the-enterprise-context-layer-a-practitioners-guide-to-6-advanced-architectural-patterns/) · [Forrester](https://www.forrester.com/blogs/the-next-evolution-of-ai-will-rely-on-context-layers/) (สื่อ/นักวิเคราะห์) |
| แนวคิดคัดบริบทก่อนส่งให้โมเดล (admission) | ✅ มีแนวคิดเดียวกันในเอกสารอื่น แต่ไม่มีใครใช้ชื่อ "context admission" — Infosys เรียกขั้น selection ส่วน Lenovo ส่งบริบทแบบ minimized และมีแหล่งรองรับ | [Infosys](https://www.infosys.com/iki/technology-review/deep-tech-perspectives/enterprise-ai-context-engineering.html) · [Lenovo Press](https://lenovopress.lenovo.com/lp2551-enterprise-context-layer-for-ai-agents) (ผู้ขาย) |
| สูตร trusted = relevant × fresh × authoritative × authorized × explainable | ⚠️ กรอบความคิดของผู้เขียน ไม่ใช่สูตรที่วัดได้ | — |
### แหล่งอ้างอิง
- Infographic ที่ผู้ใช้แนบ (2026-11-17)
- SD Times "The Context Advantage" (2026) · Forrester blog เรื่อง context layers · Towards Data Science "The Enterprise Context Layer" · Infosys "Enterprise AI context engineering" · Lenovo Press LP2551
