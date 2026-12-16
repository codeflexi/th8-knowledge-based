---
title: Ontology เนื้อเยื่อที่เชื่อมชิ้นส่วนของ Agentic AI
source: Ontology: The Connective Tissue of Agentic AI — LinkedIn post + image, ผู้เขียนไม่ระบุในข้อความที่ได้รับ
source_date: unknown
captured: 2026-12-03
type: infographic
tags: [#ontology, #agentic-ai, #knowledge-graph, #mcp, #enterprise-ai]
related: [[2026-12-03-ai-native-enterprise-h2l-ontology]], [[2026-11-24-ontology-taxonomy-knowledge-graph-semantic-layer]], [[2026-11-30-ontology-driven-ai-reference-architecture]], [[2026-12-01-semantic-model-ontology-knowledge-graph]], [[2026-12-02-agent-evolution-mcp-api-identity]], [[2026-12-03-ea-value-realization-governance]], [[2026-12-03-shared-enterprise-ontology-agents]], [[2026-12-03-ontology-knowledge-layer-answer-path]], [[2026-12-04-agent-wrong-answers-three-context-gaps]], [[2026-12-08-ontology-guardrails-agent-loop]], [[2026-12-13-life-sciences-reference-architecture-climb]]
---

# Ontology เนื้อเยื่อที่เชื่อมชิ้นส่วนของ Agentic AI

**Infographic:** [ontology-connective-tissue-infographic.html](../assets/ontology-connective-tissue-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/ontology-connective-tissue-infographic.html)

**Replica:** [ontology-connective-tissue-replica.html](../assets/ontology-connective-tissue-replica.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/ontology-connective-tissue-replica.html)

> **คำถามที่เรื่องนี้ตอบ:** ให้ AI ต่อข้อมูลและเครื่องมือได้ครบแล้ว ทำไมมันยังตัดสินใจในงานของบริษัทผิดอยู่

## เข้าใจใน 2 นาที
ลองนึกถึง agent ที่ช่วยฝ่ายเคลมของบริษัทประกันรถ มันค้นเอกสารได้ เรียก API ได้ เข้าฐานข้อมูลได้ แต่ระบบ CRM เรียก "ลูกค้า" ว่าผู้ถือกรมธรรม์ ส่วนระบบเคลมเรียกคู่กรณีว่าลูกค้าด้วย คู่มือใช้คำว่า "เคลมสด" ที่ไม่มีในฐานข้อมูล และไม่มีที่ไหนบอกว่าเคลมเกินห้าหมื่นต้องให้ใครอนุมัติ agent จึงต่อของได้ครบ แต่เข้าใจงานผิด (ตัวอย่างสมมติ)

แก่นของภาพนี้คือ ontology (แบบจำลองร่วมของโลกองค์กร) เป็นตัวเชื่อมที่ทำให้ชิ้นส่วนทั้งหมดพูดภาษาเดียวกัน เทียบได้กับพนักงานใหม่ที่ได้ทั้งพจนานุกรมคำในบริษัท ผังว่าอะไรต่อกับอะไร และคู่มือว่าใครทำอะไรได้ ไม่ใช่แค่กุญแจห้องเก็บเอกสาร

### 3 เรื่องที่ต้องจำ
1. **ชิ้นส่วนมีครบ แต่พูดคนละภาษา** — RAG (ค้นข้อความมาตอบ), MCP (ช่องให้ AI ต่อเครื่องมือ), API, ฐานข้อมูล, เอกสาร, สิทธิ์ ต่างแก้ปัญหาของตัวเอง แต่อยู่คนละชั้น คนละทีม และนิยามองค์กรคนละแบบ · *ในฉากของเรา:* "ลูกค้า" มีสองความหมาย agent จึงดึงประวัติผิดคน
2. **Ontology ตอบสี่คำถามตามลำดับ** — มีอะไรอยู่ → หมายถึงอะไร → ต่อกันอย่างไร → ทำอะไรได้ ข้อสุดท้ายมีเฉพาะแบบที่ใช้งานจริง ซึ่งผูกการกระทำและสิทธิ์ไว้ด้วย · *ในฉากของเรา:* เคลม ผูกกับ กรมธรรม์ รถ และอู่ ส่วน "อนุมัติเคลม" เป็นการกระทำที่ทำได้เมื่อวงเงินไม่เกินสิทธิ์ของผู้สั่ง
3. **มาเสริม ไม่ได้มาแทน** — RAG ได้บริบทธุรกิจ, knowledge graph (กราฟความสัมพันธ์) ได้ความหมายที่ตรงกัน, MCP เปิดข้อมูลและการกระทำที่ผูกกับ ontology, skills ใช้คำธุรกิจชุดเดียวกัน ยิ่ง AI ขยับจากตอบคำถามไปลงมือ ความหมายร่วมยิ่งสำคัญ · *ในฉากของเรา:* agent เสนออนุมัติเคลมได้ เพราะรู้ว่าเคลมนี้คืออะไร ผูกกับใคร และใครกดอนุมัติได้

**คำช่วยจำ:** ต่างภาษา · สี่คำถาม · เสริมของเดิม

### ระวัง
- ประโยค "ข้อได้เปรียบถัดไปไม่ใช่ว่าใช้ LLM ตัวไหน แต่คือ AI เข้าใจองค์กรแค่ไหน" เป็นความเห็นของผู้เขียน ยังไม่มีหลักฐานเชิงตัวเลขรองรับ
- Ontology สร้างครั้งเดียวไม่จบ ต้องมีเจ้าของคอยดูแลเมื่อธุรกิจเปลี่ยน (ความเห็น)

### เล่าต่อใน 1 นาที
> "ให้ AI ต่อข้อมูลกับเครื่องมือได้ครบ ยังไม่พอให้มันทำงานบริษัทถูก ลองนึกถึง agent ฝ่ายเคลมที่ค้นเอกสารและเรียก API ได้หมด แต่ระบบหนึ่งเรียกผู้ถือกรมธรรม์ว่าลูกค้า อีกระบบเรียกคู่กรณีว่าลูกค้า เรื่องแรก ชิ้นส่วนเรามีครบแต่พูดคนละภาษา เรื่องที่สอง ontology ตอบสี่คำถาม มีอะไร หมายถึงอะไร ต่อกันยังไง และทำอะไรได้ใครทำได้ เรื่องสุดท้าย มันไม่ได้มาแทน RAG หรือ MCP แต่ทำให้ของเดิมเข้าใจบริษัทเดียวกัน ยิ่ง AI เริ่มลงมือทำงานเอง เรื่องนี้ยิ่งสำคัญ"

### ทำพรุ่งนี้
หัวหน้าทีมข้อมูลเลือกคำธุรกิจสำคัญหนึ่งคำ (เช่น ลูกค้า) แล้วนับว่าแต่ละระบบนิยามคำนี้ต่างกันกี่แบบ

---

## เจาะลึก
### โครงของต้นฉบับ
สี่ช่วง: 1 Today's AI stack (เก้าชิ้น) → 2 What ontology adds (ontology กลางวง ต่อเส้นไปเก้าชิ้น + ลูกศร What exists → What it means → How it connects → What can happen) → 3 How ontology strengthens AI (สี่ข้อ) → 4 Why it matters for Agentic AI · แถบท้าย Industry direction: Palantir · Databricks ป้ายครบอยู่ใน "ถ้อยคำจากต้นฉบับ"

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับพูด | เราตีความ |
|---|---|
| ontology คือ connective tissue | เป็นชั้นความหมายที่ทุกชิ้นอ้างถึง ไม่ใช่ระบบใหม่อีกตัวที่วางข้างกัน (อนุมาน) |
| ในแบบ operational มี "what actions can be performed" | ontology ที่ agent ใช้ลงมือได้ต้องมีการกระทำและสิทธิ์ ไม่ใช่แค่พจนานุกรม (อนุมาน) |
| MCP เปิด resource และ action ที่ผูกกับ ontology | MCP เป็นช่องทาง ontology เป็นตัวบอกว่าช่องนั้นส่งอะไรและหมายถึงอะไร (อนุมาน) |
| ข้อได้เปรียบอยู่ที่ AI เข้าใจองค์กร | ความเห็นของผู้เขียน ตรงกับทิศของผู้ขายหลายราย แต่ยังไม่มีผลวัด (ความเห็น) |

### มุมวิพากษ์
- โพสต์ไม่พูดถึงต้นทุน: การตกลงนิยามข้ามฝ่ายเป็นงานการเมืองในองค์กร มักช้ากว่างานเทคนิค (ความเห็น)
- ตัวอย่างในอุตสาหกรรมเป็นแพลตฟอร์มของผู้ขาย ถ้าผูก ontology ไว้กับแพลตฟอร์มเดียว ย้ายออกยาก ควรถามเรื่องส่งออกนิยามเป็นมาตรฐานเปิด (เช่น OWL) (ความเห็น)
- ไม่จำเป็นต้องทำทั้งองค์กรก่อน เริ่มจากโดเมนเดียวที่ agent จะลงมือได้ผลกว่า ดู [[2026-11-30-ontology-driven-ai-reference-architecture]]
- ภาพทำให้ดูเหมือนทั้งเก้าชิ้นต้องต่อกับ ontology แต่งานบางอย่าง เช่น ค้นเอกสารทั่วไป ใช้ RAG ธรรมดาก็พอ (อนุมาน)

### นำไปใช้
- **หัวหน้าทีมข้อมูล · ตัดสินว่าคำธุรกิจคำไหนต้องมีนิยามกลางก่อน · วัดจำนวนนิยามที่ต่างกันต่อคำ** (ต้องวัดก่อน)
- **เจ้าของกระบวนการ + ฝ่ายความเสี่ยง · ตัดสินว่าการกระทำไหนให้ agent เสนอหรือทำเอง · วัดสัดส่วนข้อเสนอของ agent ที่คนต้องแก้** (ต้องวัดก่อน)
- **สถาปนิกระบบ · ตัดสินว่า MCP server ตัวไหนต้องส่งข้อมูลตามนิยามกลาง · วัดคำตอบผิดเพราะความหมายไม่ตรงในชุดทดสอบ** (ต้องวัดก่อน)

### คนฟังอาจถาม
- **"ontology ต่างจาก knowledge graph ยังไง"** — ontology คือกติกาว่ามีของชนิดไหน ต่อกันแบบไหน knowledge graph คือข้อมูลจริงที่เติมตามกติกานั้น ดู [[2026-11-24-ontology-taxonomy-knowledge-graph-semantic-layer]]
- **"ต้องซื้อ Palantir หรือ Databricks ไหม"** — ไม่จำเป็น สองเจ้านี้เป็นตัวอย่างทิศทาง เริ่มจากนิยามคำและความสัมพันธ์ในโดเมนเดียวก่อนได้
- **"เริ่มยังไง"** — เลือกคำเดียวที่ทำให้งานพังบ่อย นับนิยามที่ต่างกัน แล้วให้เจ้าของธุรกิจตัดสินนิยามกลาง

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Operational ontology | ontology ที่ผูกการกระทำ ฟังก์ชัน และสิทธิ์ไว้กับวัตถุธุรกิจ | แผนที่ที่บอกด้วยว่าทำอะไรได้ ใครทำได้ | ให้ agent ลงมือในระบบได้อย่างมีกติกา | Palantir Ontology: objects, links, actions, functions, security | ทำแค่พจนานุกรมแล้วคิดว่า agent ลงมือได้ |
| Action type | นิยามการกระทำที่แก้ข้อมูลในองค์กรได้ พร้อมเงื่อนไขและสิทธิ์ | ปุ่มที่ทำงานจริง มีกติกากำกับ | แยก "รู้" ออกจาก "ทำ" ให้คุมได้ | "อนุมัติเคลม" ทำได้เมื่อวงเงินไม่เกินสิทธิ์ (ตัวอย่างสมมติ) | ให้ agent เรียก API ตรงโดยไม่ผ่าน action ที่มีกติกา |
| Genie Ontology | ชั้นบริบทธุรกิจของ Databricks สำหรับ AI agent รวมนิยามที่ทีมกำกับเองกับความรู้ที่เรียนจากการใช้งาน | สมุดความหมายข้อมูลที่ AI ของ Databricks อ่าน | ให้คำตอบจากข้อมูลตรงกับคำธุรกิจ | ใช้กับ Genie One และ Genie Code | สถานะ GA หรือ preview ยังไม่ตรงกันในแหล่ง ต้องเช็กก่อนอ้าง |
| Shared meaning | ความหมายของคำธุรกิจที่ทุกระบบและทุกทีมใช้ตรงกัน | ทุกคนพูดว่า "ลูกค้า" แล้วหมายถึงคนเดียวกัน | ลดคำตอบผิดเพราะเข้าใจคำไม่ตรง | นิยามกลางของ "ลูกค้า" | ตกลงนิยามแล้วไม่มีเจ้าของดูแล |

**คำที่มีอยู่แล้ว:** [[glossary#Ontology]] — ภาพนี้เน้นบทบาทตัวเชื่อม · [[glossary#Knowledge graph]] — ได้ความหมายที่ตรงกันจาก ontology · [[glossary#MCP (Model Context Protocol)]] — เปิด resource และ action ที่ผูกกับ ontology · [[glossary#RAG (retrieval-augmented generation)]] — ได้บริบทธุรกิจ · [[glossary#Grounding check]] — ตรงกับชิ้น Grounding · [[glossary#Semantic layer]] — ชั้นใกล้เคียงฝั่งตัวเลข

## ทบทวนความจำ
1. ทำไม agent ที่ต่อข้อมูลและเครื่องมือได้ครบยังทำงานผิด → เพราะแต่ละชิ้นนิยามองค์กรคนละแบบ ไม่มีความหมายร่วม
2. ontology ตอบสี่คำถามอะไร ตามลำดับ → มีอะไร · หมายถึงอะไร · ต่อกันอย่างไร · ทำอะไรได้
3. ontology แบบใช้งานจริงต่างจากพจนานุกรมตรงไหน → ผูกการกระทำและสิทธิ์ไว้ด้วย
4. ontology ช่วย MCP อย่างไร → ให้ MCP เปิดข้อมูลและการกระทำที่มีความหมายและกติกาชัด
5. กับดักเมื่อเริ่มทำ ontology คืออะไร → ทำทั้งองค์กรทีเดียว หรือตกลงนิยามแล้วไม่มีเจ้าของดูแล

## เชื่อมโยง
- [[2026-12-03-ea-value-realization-governance]] — EA ตัดสินว่าลงเงินตรงไหนและวัดอะไร KPI อย่าง application ownership, capability coverage, benefits realization นับได้ก็ต่อเมื่อมีความสัมพันธ์ที่นิยามไว้ (ระบบ → เจ้าของ, โครงการ → capability → KPI) ซึ่งก็คือ ontology ฝั่ง EA (ความเห็น)
- TH8 Engine Map (ดู [[hub-my-positioning]]) — ontology คือเนื้อของชั้น Context: มีอะไร/หมายถึงอะไร/ต่อกันอย่างไร ส่วน "ทำอะไรได้ ใครทำได้" อยู่ที่ Rules + Control · MCP/API อยู่ที่ Integration · เพิ่มลงแผนที่แล้ว 2026-12-03 (ความเห็น)
- [[2026-12-03-ai-native-enterprise-h2l-ontology]] — เรื่องเดียวกันวันเดียวกัน: โน้ตนั้นบอกว่า AI อ่านได้แต่ไม่รู้ทำไม โน้ตนี้วาง ontology เป็นตัวเชื่อมชิ้นส่วนที่มีอยู่
- [[2026-11-24-ontology-taxonomy-knowledge-graph-semantic-layer]] — แยกนิยาม ontology, taxonomy, knowledge graph, semantic layer ใช้ตอบคำถามคนฟัง
- [[2026-11-30-ontology-driven-ai-reference-architecture]] — ภาพสถาปัตยกรรมเต็มที่มีชั้นความหมายคั่นกลาง
- [[2026-12-01-semantic-model-ontology-knowledge-graph]] — สามชั้นความหมาย: ตัวเลข ความหมาย ความสัมพันธ์
- [[2026-12-02-agent-evolution-mcp-api-identity]] — MCP บน API และตัวตนของ agent ตรงกับ "what can happen / who is authorised"
- [[2026-12-03-shared-enterprise-ontology-agents]] — ontology เป็นตัวเชื่อมของ agentic AI มองเรื่องเดียวกันจากชิ้นส่วนเก้าอย่าง
- [[2026-12-03-ontology-knowledge-layer-answer-path]] — ontology เป็นตัวเชื่อมของ agentic AI
- [[2026-12-04-agent-wrong-answers-three-context-gaps]] — ontology ตอบสี่คำถาม มีอะไร หมายถึงอะไร ต่อกันอย่างไร ทำอะไรได้ ภาพนี้ใช้สามข้อหลังเป็นสามชั้น
- [[2026-12-08-ontology-guardrails-agent-loop]] — โน้ตนั้นใช้ ontology ให้ agent เข้าใจตรงกัน โน้ตนี้ใช้ ontology เป็นกฎห้าม
- [[2026-12-13-life-sciences-reference-architecture-climb]] — Genie Ontology ในชั้น knowledge

## ภาคผนวก
### โครงสร้างภาพ
พื้นขาวฟ้าอ่อน หัวเรื่องน้ำเงินเข้ม สี่กล่องเลขเขียว (1–4) ช่วง 2 มีวงกลม Ontology สีน้ำเงินเรืองแสงตรงกลาง เส้นจุดเชื่อมไปการ์ดซ้ายสี่ ขวาห้า แถบลูกศรสี่ขั้นด้านล่าง ช่วง 4 มีไอคอนหุ่นยนต์ แถบท้ายสีเขียวเข้ม "Industry direction"

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| Palantir Ontology ผูก objects, links กับ actions, functions และ security | ✅ ยืนยัน: เอกสารแบ่งเป็นส่วนความหมาย (objects, properties, links) และส่วนลงมือ (actions, functions, dynamic security) | เอกสารผู้ผลิต: [Ontology overview](https://palantir.com/docs/foundry/ontology/overview/) · [Core concepts](https://palantir.com/docs/foundry/ontology/core-concepts/) · [Object permissioning](https://palantir.com/docs/foundry/object-permissioning/overview/) |
| Databricks มี Genie Ontology ช่วยให้ AI เข้าใจข้อมูลและบริบทธุรกิจ | ✅ ยืนยันว่ามีจริง เป็นชั้นบริบทธุรกิจสำหรับ agent ใช้กับ Genie One และ Genie Code เปิดตัวที่ Data + AI Summit มิ.ย. 2026 | เอกสารผู้ผลิต: [docs.databricks.com](https://docs.databricks.com/aws/en/genie/genie-ontology/index.md) · ข่าว: [CIO.com](https://www.cio.com/article/4186154/from-rag-to-ontology-databricks-bets-on-context-as-the-key-to-trusted-ai-agents-2.html) |
| สถานะ Genie Ontology | ⚠️ แหล่งไม่ตรงกัน: เอกสารผู้ผลิตบางหน้าเขียน Public Preview ข่าวรายงาน GA 11 พ.ย. 2026 | [letsdatascience.com](https://letsdatascience.com/news/databricks-makes-genie-ontology-generally-available-with-new-97e18246) · [kanerika.com](https://kanerika.com/blogs/databricks-genie-ontology/) |
| "ข้อได้เปรียบถัดไปคือ AI เข้าใจองค์กร" | ⚠️ ความเห็นของผู้เขียน | — |

### แหล่งอ้างอิง
- โพสต์ LinkedIn และภาพ "Ontology: The Connective Tissue of Agentic AI" (ผู้ใช้วางข้อความและภาพมา ไม่มีชื่อผู้เขียนหรือลิงก์)

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว:**
- Title: `Ontology: The Connective Tissue of Agentic AI` · `Why AI needs to understand your organization's world`
- 1 Today's AI stack: RAG (Retrieved information) · Grounding (Trusted sources) · Knowledge Graphs (Relationships) · MCP (AI to tools & resources) · Skills (Task execution) · Databases (Structured data) · Documents (Unstructured data) · APIs (Actions) · Permissions (Access control) · footer: "Each solves an important problem — but often in different layers, systems and representations."
- 2 What ontology adds: left RAG · MCP · Documents · Permissions ; centre Ontology "A shared model of what exists, what it means, how it connects, and what can happen." ; right Grounding · Knowledge Graphs · Skills · Databases · APIs ; flow What exists → What it means → How it connects → What can happen
- 3 How ontology strengthens AI: Makes RAG more meaningful with business context · Gives knowledge graphs shared meaning · Enables MCP to access ontology-backed resources and actions · Guides skills using shared business concepts and processes
- 4 Why it matters for Agentic AI: "As AI moves from answering questions to making decisions and taking actions, shared meaning becomes critical." · "The advantage won't just be the model you use — it will be how well your AI understands your organization."
- Industry direction: Palantir: machine-readable model of business operations · Databricks: Genie Ontology maps company data and business context

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `giving AI access to data and tools is only part of the problem` — แปล: ให้ AI เข้าถึงข้อมูลและเครื่องมือเป็นแค่ส่วนหนึ่งของปัญหา
2. `exist across different layers, systems, teams and representations of the same organization` — แปล: ชิ้นส่วนอยู่คนละชั้น คนละระบบ คนละทีม และมององค์กรเดียวกันคนละแบบ
3. `Rather than simply storing information about a business, an ontology defines its world` — แปล: ontology ไม่ได้แค่เก็บข้อมูล แต่นิยามโลกของธุรกิจ
4. `Which information can be trusted? What rules apply? ... Who is authorised to perform them?` — แปล: ข้อมูลไหนเชื่อได้ กฎไหนใช้ ใครมีสิทธิ์ทำ
5. `not just the world in general, but your organization's world` — แปล: ไม่ใช่แค่โลกทั่วไป แต่โลกขององค์กรคุณ

**อ้างตรง:** "Ontology becomes the connective tissue between these capabilities."

**อ้างอิง:** ผู้เขียนไม่ระบุ · Ontology: The Connective Tissue of Agentic AI · LinkedIn (ไม่มีลิงก์) · วันที่ไม่ระบุ
