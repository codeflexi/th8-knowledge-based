---
title: The right answer path for every question — ชั้นความรู้ ontology + knowledge base ที่สร้างครั้งเดียวแล้วมีเจ้าของ
source: "The right answer path for every question" (ภาพ + โพสต์ LinkedIn) — ผู้เขียนไม่ระบุ — ลิงก์ไม่ระบุ
source_date: unknown
captured: 2026-12-03
type: infographic
tags: [#ontology, #knowledge-graph, #RAG, #query-router, #human-in-the-loop]
related: [[2026-12-03-shared-enterprise-ontology-agents]], [[2026-12-03-ontology-connective-tissue-agentic-ai]], [[2026-12-03-ai-native-enterprise-h2l-ontology]], [[2026-11-30-ontology-driven-ai-reference-architecture]], [[2026-11-12-context-ontology-semantic-layer]], [[2026-12-04-agent-wrong-answers-three-context-gaps]], [[2026-12-08-ontology-modeling-anti-patterns]], [[2026-12-13-nvidia-auto-ontology-hands-on]], [[2026-12-16-ontology-agentic-rag-vs-agentic-rag]]
---

# The right answer path for every question — ชั้นความรู้ ontology + knowledge base ที่สร้างครั้งเดียวแล้วมีเจ้าของ

**Infographic:** [ontology-knowledge-layer-infographic.html](../assets/ontology-knowledge-layer-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/ontology-knowledge-layer-infographic.html)

**Replica:** [ontology-knowledge-layer-replica.html](../assets/ontology-knowledge-layer-replica.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/ontology-knowledge-layer-replica.html)

> **คำถามที่เรื่องนี้ตอบ:** ทำไมงาน ontology ถูกเลื่อนไป "เฟสสอง" ทุกโครงการ และจะทำให้ถูกลงจนอยู่ในเฟสแรกได้อย่างไร

## เข้าใจใน 2 นาที
บริษัทประกันแห่งหนึ่งทำแชตบอตให้พนักงานเคลม เจ้าหน้าที่ถามสองแบบ แบบแรกคือ "ลูกค้ารายนี้มีกรมธรรม์ที่ยังมีผลกี่ฉบับ ยอดเคลมรวมปีนี้เท่าไร" แบบที่สองคือ "เงื่อนไขกรมธรรม์ข้อไหนพูดเรื่องน้ำท่วม" ระบบค้นเอกสาร (RAG) ตอบแบบที่สองได้ดี แต่ตอบแบบแรกผิด เพราะต้องรู้ว่าลูกค้า กรมธรรม์ และเคลมเชื่อมกันอย่างไร แล้วรวมยอดให้ถูก ทีมเคยประเมินงานสร้าง ontology ไว้ ตัวเลขสูงจนถูกเลื่อนไปเฟสสอง (ตัวอย่างสมมติ)

แก่นของภาพคือ คำถามแต่ละแบบมีเส้นทางคำตอบของตัวเอง ontology knowledge graph (กราฟความรู้ที่เก็บตัวตน ความสัมพันธ์ ยอดรวม และกฎ) ตอบเรื่องการเชื่อมโยงและตัวเลข content knowledge base (คลังเอกสารที่ตัดเป็นท่อนและฝังเป็นเวกเตอร์) ตอบเรื่องข้อความในเอกสาร และ router เป็นตัวส่งคำถามไปทางที่ตอบได้ดีที่สุด ผู้เขียนเสนอให้สร้างชั้นนี้ถูกลง โดยให้ agent ทำงานปริมาณ ส่วนคนถือความหมายและการตัดสินใจทุกชั้น เหมือนห้องสมุดที่มีทั้งแค็ตตาล็อกบอกว่าอะไรอยู่กับอะไร และชั้นหนังสือให้อ่านเนื้อหา โดยมีบรรณารักษ์ชี้ทางว่าคำถามนี้ไปดูที่ไหน

### 3 เรื่องที่ต้องจำ
1. **แยกทางตอบตามชนิดคำถาม** — ตัวตน ความสัมพันธ์ ยอดรวม กฎ ไปที่ ontology KG · ข้อเท็จจริงเดี่ยว เอกสาร ข้อความ ไปที่ content KB · คำถามที่ต้องใช้ทั้งสอง เชื่อมกันด้วย entity tag (ป้ายบอกว่าเอกสารนี้พูดถึงสิ่งใดใน ontology) · ในฉากของเรา: "ยอดเคลมรวม" ไปที่กราฟ "เงื่อนไขน้ำท่วม" ไปที่เอกสาร "ลูกค้ารายนี้เคลมน้ำท่วมได้ไหม" ใช้ทั้งสอง
2. **ทำให้ถูกลงด้วยการเริ่มจากของที่มีอยู่** — เริ่มจาก ontology template ที่เข้ากับองค์กร ใส่คำและความสัมพันธ์จาก business glossary ดึงความสัมพันธ์เชิงเทคนิคจาก schema metadata และ lineage ที่มีอยู่ แล้วให้ Ontology Agent ตรวจและสร้างกราฟ · ในฉากของเรา: ตั้งต้นจาก template ประกัน แล้วดึงคำจาก glossary ของฝ่ายเคลม
3. **ทุกชั้นมีคนคู่กับ agent** — คนถือความหมายและทุกการตัดสินใจ agent ทำงานปริมาณ เกณฑ์ผ่านหรือไม่ผ่านมาจากกฎของโดเมน ไม่ใช่จากโมเดล · ในฉากของเรา: ผู้เชี่ยวชาญฝ่ายเคลมแก้ ontology ใน Excel agent ร่าง และทุกครั้งที่โหลดเข้ากราฟต้องมีผู้ตรวจอนุมัติ

**คำช่วยจำ:** คำถามต่างแบบ ทางต่างกัน · เริ่มจากของที่มี · คนถือความหมาย agent ทำปริมาณ

### ระวัง
- router ที่ส่งผิดทางจะทำให้ได้คำตอบผิดแบบเนียน (เช่น รวมยอดจากเอกสาร) ต้องทดสอบ router ด้วยชุดคำถามจริงแยกตามชนิด

### เล่าต่อใน 1 นาที
> ทุกโครงการ AI ที่ผมเห็นชนกำแพงเดียวกัน พอถึงงาน ontology ตัวเลขประเมินสูงจนถูกเลื่อนไปเฟสสอง แล้วเฟสสองก็ไม่มา ลองนึกถึงแชตบอตฝ่ายเคลม ถามเงื่อนไขน้ำท่วมตอบได้ เพราะค้นเอกสาร แต่ถามยอดเคลมรวมของลูกค้ากลับตอบผิด เพราะมันต้องรู้ว่าอะไรเชื่อมกับอะไร ทางออกคือมีสองทาง กราฟสำหรับความสัมพันธ์และตัวเลข คลังเอกสารสำหรับเนื้อความ และมีตัวส่งคำถามไปถูกทาง แล้วทำให้ถูกลงด้วยการเริ่มจาก glossary กับ schema ที่มีอยู่ ให้ agent ร่าง ให้คนอนุมัติ สร้างครั้งเดียว มีเจ้าของ โครงการถัดไปใช้ต่อได้

### ทำพรุ่งนี้
เก็บคำถามจริง 20 ข้อจากผู้ใช้แชตบอตที่มีอยู่ แล้วแยกเป็นสามกอง: ต้องการกราฟ · ต้องการเอกสาร · ต้องการทั้งสอง ดูว่ากองไหนที่ระบบตอบผิดบ่อย

---

## เจาะลึก
### โครงของต้นฉบับ
ห้าชั้นซ้อนกัน ล่างขึ้นบน แต่ละชั้นมีคน + agent และประตูควบคุม

| ชั้น | ทำอะไร | คน · agent · ประตู |
|---|---|---|
| Ingestion pipeline | ท่อเดียวทุกแหล่ง: โหลดข้อมูลมีโครงสร้างเข้า ontology · แยก ตัด ฝัง และแท็กเอกสารเข้า KB | Data owners · Ingestion agents · Source sign-off |
| Knowledge sources | ontology (entities, relationships, rules, semantic mappings) ที่ SME นิยาม · เอกสารและนโยบายแท็กด้วย entity | Business SMEs (Excel) · Authoring agent (Claude) · SME edits the draft |
| Ontology KG + Content KB | กราฟสร้างโดย Ontology Agent · KB สำหรับข้อเท็จจริงเดี่ยวและเอกสาร | SME reviewers · Ontology Agent · Review → approve |
| Context layer: query router | ส่งคำถามไปที่ที่ตอบได้ดีที่สุด | Data stewards · Router agent · Access policy |
| Execution layer | agent ทำงานข้ามระบบภายใต้กฎ ontology และนโยบายสิทธิ์ มีการอนุมัติและ audit | Policy owners · Consuming agents · Approval gate |

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| phase 2 rarely comes | งาน ontology ควรนับเป็นทรัพย์สินข้ามโครงการ ไม่ใช่ต้นทุนของโครงการเดียว **(ความเห็น)** |
| Pass/fail comes from domain rules, never the model | ใช้ LLM ร่างได้ แต่ห้ามให้ LLM ตัดสินว่าถูก **(เรียบเรียง)** |
| build the knowledge layer once, someone owns it | ต้องมีงบดูแลรายปีและเจ้าของชื่อจริง **(ความเห็น)** |

### มุมวิพากษ์
- โพสต์ไม่ได้ให้ตัวเลขว่าถูกลงเท่าไร ยังเป็นข้อเสนอจากประสบการณ์ของผู้เขียน
- การให้ SME แก้ ontology ใน Excel ง่ายต่อการเริ่ม แต่ต้องมีการควบคุมเวอร์ชันเมื่อหลายคนแก้พร้อมกัน **(ความเห็น)**
- ภาพระบุ Claude เป็น authoring agent เป็นทางเลือกของผู้เขียน ใช้โมเดลอื่นได้

### นำไปใช้
- **เจ้าของโครงการ AI** · ตัดสินให้ ontology อยู่ในเฟสแรกแบบขอบเขตเล็ก · วัดสัดส่วนคำถามแบบ "ความสัมพันธ์/ยอดรวม" ที่ตอบถูก ก่อนและหลัง (ต้องวัดก่อน)
- **Data steward** · ตัดสินนโยบายสิทธิ์ของ router · วัดจำนวนคำตอบที่ดึงข้อมูลเกินสิทธิ์ในชุดทดสอบ (เป้าศูนย์)
- **SME ฝ่ายธุรกิจ** · ตัดสินอนุมัติแต่ละรอบการโหลดกราฟ · วัดเวลาจากร่างถึงอนุมัติ

### คนฟังอาจถาม
- **"RAG อย่างเดียวไม่พอหรือ"** — พอสำหรับข้อความในเอกสาร ไม่พอสำหรับยอดรวมและความสัมพันธ์หลายทอด
- **"ต้องสร้าง ontology ใหม่ทั้งหมดไหม"** — ไม่ ผู้เขียนให้เริ่มจาก template + glossary + schema ที่มีอยู่

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Query router | ตัวเลือกว่าคำถามแต่ละข้อควรตอบจากแหล่งไหน | บรรณารักษ์ชี้ทาง | คำตอบถูกตามชนิดคำถาม | ยอดรวมไปกราฟ เงื่อนไขไปเอกสาร | ไม่ทดสอบ router แยกจากตัวตอบ |
| Content knowledge base | คลังเอกสารที่ตัดเป็นท่อน ฝังเวกเตอร์ และแท็ก | ชั้นหนังสือ | ตอบเรื่องข้อความในเอกสาร | เงื่อนไขกรมธรรม์ | ใช้ตอบยอดรวม |
| Entity tagging | การติดป้ายเอกสารด้วยสิ่งใน ontology | ป้ายบอกว่าเอกสารพูดถึงใคร | เชื่อมกราฟกับเอกสาร | แท็กเอกสารด้วยรหัสผลิตภัณฑ์ | แท็กไม่ครบจนเชื่อมไม่ได้ |
| Ontology Agent | agent ที่ตรวจ สร้าง และทำเวอร์ชันกราฟจาก ontology ที่คนนิยาม | ผู้ช่วยสร้างแค็ตตาล็อก | ลดงานมือ | ตรวจความสัมพันธ์ขัดกัน | ให้ agent ตัดสินถูกผิดเอง |
| Ontology template | โครง ontology สำเร็จรูปของอุตสาหกรรม | แบบฟอร์มตั้งต้น | เริ่มเร็ว ไม่เริ่มจากศูนย์ | template ประกัน | ใช้ตามตัวโดยไม่ปรับคำขององค์กร |

**คำที่มีอยู่แล้ว:** [[glossary#Ontology]] · [[glossary#Knowledge graph]] · [[glossary#LLM knowledge base]] · [[glossary#Shared enterprise ontology]]

## ทบทวนความจำ
1. คำถามแบบไหนไปที่ ontology KG → ตัวตน ความสัมพันธ์ ยอดรวม กฎ
2. คำถามที่ต้องใช้ทั้งสองแหล่งเชื่อมกันด้วยอะไร → entity tags
3. สี่ขั้นที่ทำให้สร้าง ontology ถูกลง → template · glossary · schema/metadata/lineage · Ontology Agent + SME sign-off
4. เกณฑ์ผ่าน/ไม่ผ่านมาจากไหน → กฎของโดเมน ไม่ใช่โมเดล
5. ห้าชั้นของภาพ → Ingestion · Knowledge sources · Ontology KG + Content KB · Context/router · Execution

## เชื่อมโยง
- [[2026-12-03-shared-enterprise-ontology-agents]] — ontology ร่วมให้ agent เข้าใจตรงกัน ภาพนี้คือวิธีสร้างและใช้
- [[2026-12-03-ontology-connective-tissue-agentic-ai]] — ontology เป็นตัวเชื่อมของ agentic AI
- [[2026-12-03-ai-native-enterprise-h2l-ontology]] — vector หาหลักฐาน GraphRAG หาความสัมพันธ์ ตรงกับการแยกสองทาง
- [[2026-11-30-ontology-driven-ai-reference-architecture]] — ตำแหน่งของชั้นความหมายในสถาปัตยกรรม
- [[2026-11-12-context-ontology-semantic-layer]] — สามชั้นความหมายของ AI ที่เชื่อได้
- [[2026-12-04-agent-wrong-answers-three-context-gaps]] — แยกทางตอบตามชนิดคำถาม ชั้น meaning ในภาพนี้คือทางของคำถามตัวเลข
- [[2026-12-08-ontology-modeling-anti-patterns]] — ชั้นความรู้ที่ agent ใช้ตอบ จะตอบผิดถ้า ontology ปนหมวดหรือคำมีหลายความหมาย
- [[2026-12-13-nvidia-auto-ontology-hands-on]] — ชั้นความรู้ ontology + KB
- [[2026-12-16-ontology-agentic-rag-vs-agentic-rag]] — router แยกทางตอบระหว่างกราฟกับเอกสาร คล้ายแหล่งสี่แบบในภาพ

## ภาคผนวก
### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| ontology layer มักถูกเลื่อนไปเฟสสอง | ⚠️ ประสบการณ์ของผู้เขียน ไม่มีข้อมูลสำรวจ | โพสต์ต้นฉบับ |
| วิธีสี่ขั้นทำให้สร้างถูกลง | ⚠️ ข้อเสนอของผู้เขียน ไม่มีตัวเลข | โพสต์ต้นฉบับ |

### แหล่งอ้างอิง
- ผู้เขียนไม่ระบุ — "The right answer path for every question" (ภาพ + โพสต์ LinkedIn)

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว (ภาพ):**
- หัว: The right answer path for every question · Ontology for relationships and rules, knowledge base for documents, combined for enterprise AI value
- Execution layer: Where agents act across enterprise systems, bounded by ontology rules and access policies, with approvals and audit · People: Policy owners (Set access policies, approve risky actions) · Agents: Consuming agents (Carry out tasks across systems) · Approval gate
- Context layer: query router · Each query goes where it is answered best · Identity, relations, totals, rules → Ontology KG · Single facts, documents, passages → Content KB · Questions that need both → Both, via entity tags · Data stewards (Decide who may see what) · Router agent (Routes each query, assembles context) · Access policy
- Ontology KG + Content KB: Ontology KG: identity, relationships, totals and rules, built by the Ontology Agent. Content KB: single facts and documents · SME reviewers (Review findings, approve each load) · Ontology Agent (Validates, builds and versions the graph) · Review → approve
- Knowledge sources: The ontology: entities, relationships, rules and semantic mappings to source data, defined by SMEs. Documents and policies: tagged with ontology entities · Business SMEs (Define the ontology in Excel, curate policies) · Authoring agent (Claude) (Drafts and fixes ontology workbooks) · SME edits the draft
- Ingestion pipeline: One pipeline for every source: loads structured records for the ontology, and parses, chunks, embeds and tags documents for the Content KB · Data owners (Approve sources and access) · Ingestion agents (Parse, chunk, embed and tag) · Source sign-off
- ท้าย: Every layer pairs a person with an agent. People hold the meaning and every decision; agents do the volume work. Pass/fail comes from domain rules, never the model. · legend: Documents tagged with ontology entities (เส้นประ)

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `We get to the ontology and knowledge layer … it gets moved to "phase 2"` — แปล: ถึงชั้น ontology ก็ถูกเลื่อนไปเฟสสอง
2. `Start from an ontology template · Seed it with … your business glossary · Pull technical relationships from schemas, metadata and lineage · Let an Ontology Agent validate it … with SMEs signing off` — แปล: สี่ขั้นที่ทำให้ถูกลง
3. `a router sends each question to the path that answers it best` — แปล: router ส่งคำถามไปทางที่ตอบได้ดีที่สุด
4. `build the knowledge layer once, someone owns it` — แปล: สร้างครั้งเดียว มีเจ้าของ

**อ้างตรง:** "Pass/fail comes from domain rules, never the model."
**อ้างอิง:** ผู้เขียนไม่ระบุ · The right answer path for every question (ภาพ + โพสต์ LinkedIn) · ลิงก์ไม่ระบุ · บันทึก 2026-12-03
