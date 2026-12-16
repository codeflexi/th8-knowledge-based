---
title: AI-Native Enterprise — H2L: แปลงความรู้คนเป็นบริบทที่ AI ใช้ได้ ด้วย enterprise ontology
source: โพสต์ LinkedIn เรื่อง H2L (human to LLM) พร้อมภาพ "The AI-Native Enterprise" — ผู้ใช้วางข้อความและภาพมา ผู้เขียนไม่ระบุชื่อในข้อความ
source_date: unknown
captured: 2026-12-03
type: post+image
tags: [#ontology, #knowledge-graph, #GraphRAG, #MCP, #agent-skills, #legacy-modernization, #enterprise-architecture]
related: [[2026-12-01-semantic-model-ontology-knowledge-graph]], [[2026-11-30-ontology-driven-ai-reference-architecture]], [[2026-11-13-enterprise-app-modernization-blueprint]], [[2026-12-02-agentic-banking-8-layers-skills-vs-mcp]], [[2026-12-03-second-brain-para-code-ai-era]], [[2026-12-03-ontology-connective-tissue-agentic-ai]], [[2026-12-03-shared-enterprise-ontology-agents]], [[2026-12-03-ontology-knowledge-layer-answer-path]]
---

# AI-Native Enterprise — H2L: แปลงความรู้คนเป็นบริบทที่ AI ใช้ได้ ด้วย enterprise ontology

**Infographic:** [ai-native-enterprise-h2l-infographic.html](../assets/ai-native-enterprise-h2l-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/ai-native-enterprise-h2l-infographic.html)

**Replica:** [ai-native-enterprise-h2l-replica.html](../assets/ai-native-enterprise-h2l-replica.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/ai-native-enterprise-h2l-replica.html)

> **คำถามที่เรื่องนี้ตอบ:** ทำไม AI ที่อ่านโค้ดและเอกสารได้ทั้งองค์กร ยังช่วยตัดสินใจเรื่องปรับระบบเก่าได้ไม่ดี และต้องเติมอะไรให้มัน

## เข้าใจใน 2 นาที
บริษัทประกันแห่งหนึ่งจะปรับระบบเคลมที่ใช้มายี่สิบปี ทีมถาม AI ว่า "ถ้าเปลี่ยนรูปแบบเลขกรมธรรม์ จะกระทบอะไรบ้าง" AI ค้นเจอเอกสารและโค้ดที่มีคำว่าเลขกรมธรรม์เป็นร้อยชิ้น แต่ไม่รู้ว่า API ต่ออายุที่ช่องทางตัวแทนใช้พึ่งเลขนี้อยู่ และไม่รู้ว่าเมื่อสามปีก่อนทีมสถาปัตยกรรมตัดสินไว้ว่าห้ามเปลี่ยน เพราะรายงานส่งหน่วยงานกำกับใช้เลขนี้เป็นกุญแจ (ตัวอย่างสมมติ)

แก่นของเรื่องคือ โจทย์ยากของยุคนี้ไม่ใช่การสร้างของด้วย AI แต่คือการแปลงสิ่งที่คนรู้ เช่น ทำไมตัดสินแบบนี้ เรื่องนี้ผูกกับเป้าหมายธุรกิจข้อไหน เปลี่ยนตรงนี้แล้วกระทบอะไร ให้เป็นบริบทที่เครื่องใช้ได้ ผู้เขียนเรียกว่า **H2L (human to LLM)** และสะพานที่ใช้คือ **enterprise ontology** (แผนที่ความหมายร่วมขององค์กร: มีของชนิดไหนบ้าง และแต่ละชนิดเกี่ยวกันอย่างไร) เหมือนพนักงานใหม่ที่อ่านแฟ้มได้ทุกแฟ้ม แต่ยังต้องมีรุ่นพี่บอกว่าแฟ้มไหนผูกกับเรื่องไหน และเรื่องไหนห้ามแตะเพราะอะไร

### 3 เรื่องที่ต้องจำ
1. **AI อ่านได้ แต่ไม่รู้ "ทำไม"** — โมเดลประมวลข้อมูลได้มาก แต่เดาเหตุผลของการตัดสินใจ เจตนาของผลิตภัณฑ์ และผลกระทบข้ามระบบได้ไม่แม่น ความรู้นี้อยู่ในหัวคน ต้องจดออกมาเป็นของที่เครื่องอ่านได้ · *ในฉากของเรา:* มติ "ห้ามเปลี่ยนเลขกรมธรรม์" ต้องอยู่ในระบบ ไม่ใช่อยู่ในความจำของสถาปนิกคนเดียว
2. **สามเครื่องมือ สามหน้าที่** — vector search หาหลักฐานที่ข้อความคล้ายคำถาม · GraphRAG (RAG ที่เดินตามเส้นเชื่อมในกราฟ) หาความสัมพันธ์ข้ามระบบ · ontology ให้ทุกคนและ AI ใช้ความหมายเดียวกัน ผู้เขียนเริ่มจาก vector แล้วต้องขยับไป GraphRAG เมื่อคำถามข้ามขอบเขตระบบ · *ในฉากของเรา:* vector เจอเอกสาร กราฟพาไปเจอ API ต่ออายุ ontology บอกว่า API นี้เป็นของ capability "ต่ออายุกรมธรรม์" ที่ช่องทางตัวแทนใช้
3. **ทุกทีมต้องเติม และต้องมีวงตรวจ** — สถาปัตยกรรมกำหนด capability และหลักการ · product ผูกความต้องการลูกค้ากับ capability · engineering ผูกโค้ดและงานที่ส่ง จากนั้นวนเป็นวง: ดึงบริบทจากกราฟ → agent เสนอการเปลี่ยน → คนยืนยัน → ผลที่ยืนยันแล้วกลับเข้ากราฟ ส่วน MCP และ Skills เป็นท่อส่งบริบทนี้เข้างานจริง ตอนทีมตัดสินว่าจะเลิกใช้ ย้าย ปรับ หรือสร้างใหม่ · *ในฉากของเรา:* agent เสนอแผนแยกระบบเคลม สถาปนิกยืนยัน แผนที่ผ่านแล้วกลายเป็นเส้นเชื่อมใหม่ในกราฟ

**คำช่วยจำ:** AI ไม่รู้ทำไม · หา–โยง–ให้ความหมาย · ทุกทีมเติม คนยืนยัน

### ระวัง
- ทั้งหมดเป็นประสบการณ์และความเห็นของผู้เขียน ไม่มีตัวเลขผลลัพธ์ "H2L" เป็นคำที่ผู้เขียนตั้งเอง ไม่ใช่มาตรฐาน
- ontology ทั้งองค์กรสร้างนานและดูแลแพง ถ้าเริ่มกว้างเกินจะไม่เสร็จ ควรเริ่มจากคำถามของระบบเดียวที่กำลังจะปรับ

### เล่าต่อใน 1 นาที
> AI อ่านโค้ดกับเอกสารได้ทั้งบริษัท แต่ไม่รู้ว่าทำไมเมื่อสามปีก่อนเราตัดสินแบบนั้น บริษัทประกันที่จะปรับระบบเคลมถาม AI ว่าเปลี่ยนเลขกรมธรรม์แล้วกระทบอะไร AI เจอเอกสารเป็นร้อย แต่พลาด API ที่ตัวแทนใช้ และพลาดมติที่ห้ามเปลี่ยนเพราะรายงานหน่วยงานกำกับ ทางแก้คือทำแผนที่ความหมายร่วม หรือ ontology ที่โยงกลยุทธ์ capability ระบบ API โค้ด และมติเข้าด้วยกัน ใช้ vector หาหลักฐาน ใช้กราฟหาความสัมพันธ์ ใช้ ontology ให้ทุกคนเรียกของสิ่งเดียวกันด้วยชื่อเดียวกัน แล้วให้ทุกทีมช่วยเติม โดย agent เสนอ คนยืนยัน ผลที่ยืนยันกลับเข้าแผนที่

### ทำพรุ่งนี้
เลือกระบบเก่าหนึ่งระบบที่กำลังจะปรับ เขียนคำถามผลกระทบสามข้อที่ทีมถามบ่อย แล้วจดว่าคำตอบแต่ละข้อต้องโยงของชนิดไหนบ้าง (capability · ระบบ · API · มติ · ทีม) นั่นคือโครงแรกของ ontology

---

## เจาะลึก
### โครงของต้นฉบับ
**โพสต์:** โจทย์ปี 2027+ = แปลงความรู้คนเป็นบริบทที่เครื่องใช้ได้ แล้วกำกับสิ่งที่ตามมา → H2L → ต้องมีสะพานความหมาย = enterprise ontology → ประสบการณ์ปรับระบบเก่า: vector → GraphRAG → "เชื่อมความรู้ก่อน แล้วค่อยปรับระบบ" → ทุกบทบาทต้องช่วยสร้าง → MCP + Skills ส่งบริบทเข้า workflow ตอนเลือกทางปรับระบบ

**ภาพ:** สามบทบาท (Architecture · Product · Engineering) ล้อม ONTOLOGY ตรงกลาง (knowledge graph ส่วนตัวขององค์กร) · ด้านบน Enterprise orchestration ผ่าน MCP servers และ reusable skills · ซ้าย Human intent → กลาง → ขวา Enterprise ontology → LLMs & agents · ล่าง วง Validate & contribute สี่ขั้น — ป้ายตรงตัวอยู่ใน "ถ้อยคำจากต้นฉบับ"

### สามเครื่องมือเทียบกัน
| เครื่องมือ | ตอบคำถามแบบไหน | ในฉากเคลม |
|---|---|---|
| Vector search | "มีเอกสารไหนพูดถึงเรื่องนี้" | หาเอกสารและโค้ดที่มีเลขกรมธรรม์ |
| GraphRAG | "เรื่องนี้เชื่อมกับอะไรบ้าง" | เดินจากเลขกรมธรรม์ไป API ต่ออายุ ไปช่องทางตัวแทน |
| Ontology | "สิ่งนี้คืออะไร เกี่ยวกันแบบไหน" | API ต่ออายุ *เป็นของ* capability ต่ออายุ · มติ ADR-12 *ห้าม* เปลี่ยนเลข |

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| โมเดลอนุมานไม่ได้ว่าทำไมการตัดสินใจทางสถาปัตยกรรมสำคัญ | มติสถาปัตยกรรม (ADR) ต้องเป็นโหนดในกราฟ มีเหตุผลแนบ — แบบเดียวกับ DECISIONS ใน [[2026-12-03-second-brain-para-code-ai-era]] |
| เชื่อมความรู้ก่อน แล้วค่อยปรับระบบ | ก่อนเลือกทางปรับ ให้ทำแผนผังผลกระทบของระบบนั้นก่อน (อนุมาน) |
| ภาพวาง ontology และ knowledge graph ซ้อนกันตรงกลาง | ontology คือกติกา (ชนิด · เส้นเชื่อม) ส่วน knowledge graph คือข้อเท็จจริงที่เติมตามกติกา — ดู [[2026-11-24-ontology-taxonomy-knowledge-graph-semantic-layer]] |
| คนยืนยันก่อนผลกลับเข้ากราฟ | ต้องมีเจ้าของความหมาย (data/ontology steward) ไม่งั้นกราฟรก (ความเห็น) |

### มุมวิพากษ์
- ไม่มีหลักฐานเชิงตัวเลขว่า ontology ทำให้การตัดสินใจปรับระบบดีขึ้นเท่าไร เป็นเรื่องเล่าจากประสบการณ์ ควรวัดเองใน pilot
- ทีม EA หลายองค์กรมี repository ที่โยง capability–application–technology อยู่แล้ว (เช่นเครื่องมือ EA) ควรต่อยอดของเดิมก่อนสร้างกราฟใหม่ (ความเห็น)
- MCP เป็นท่อเชื่อม ไม่ใช่ระบบกำกับ สิทธิ์ว่าใครเห็นอะไร และ agent แก้กราฟได้แค่ไหน ต้องออกแบบแยก
- ป้ายในภาพเขียน "Government enterprise intelligence" น่าจะหมายถึง "Govern" (อนุมาน) ส่วนท้ายภาพเขียนว่า "Architecture governs intelligence"

### นำไปใช้
- หัวหน้าสถาปัตยกรรม · ตัดสินว่า ontology รอบแรกมีของกี่ชนิด (แนะนำ ≤ 8: capability · product · ระบบ · API · โค้ด · มติ · มาตรฐาน · ทีม) · วัดสัดส่วนคำถามผลกระทบที่ตอบได้จากกราฟ (ต้องวัดก่อน)
- เจ้าของโครงการปรับระบบ · ตัดสินทางปรับแต่ละระบบ (เลิกใช้ · ย้าย · ปรับโค้ด · ออกแบบใหม่ · สร้างใหม่ · แทนที่) จากผลกระทบในกราฟ · วัดจำนวนปัญหาที่เจอหลังเปลี่ยนแต่ไม่เห็นตอนวิเคราะห์ (ต้องวัดก่อน)
- หัวหน้าวิศวกร · ตัดสินว่าการเปลี่ยนแบบไหน agent เสนอเข้ากราฟได้เอง แบบไหนต้องคนยืนยัน · วัดเวลาจากเสนอถึงยืนยัน (ต้องวัดก่อน)

### คนฟังอาจถาม
- **ต่างจาก RAG ธรรมดาอย่างไร** — RAG หาเอกสารที่ข้อความคล้าย ontology บอกว่าของแต่ละชิ้นคืออะไรและเกี่ยวกันแบบไหน จึงตอบคำถามผลกระทบข้ามระบบได้
- **ต้องซื้อ graph database ก่อนไหม** — ไม่จำเป็น เริ่มจากตารางของชนิดและเส้นเชื่อมสำหรับระบบเดียว ให้คำถามจริงบอกว่าต้องขยายไหม
- **ใครเป็นเจ้าของ** — สถาปัตยกรรมเป็นเจ้าของกติกา (ชนิด · เส้นเชื่อม) แต่ละทีมเป็นเจ้าของข้อเท็จจริงของตัวเอง

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| H2L (human to LLM) | การแปลงความรู้ เจตนา และเหตุผลของคนให้เป็นบริบทที่โมเดลใช้ได้ | ถ่ายความรู้รุ่นพี่ให้พนักงานใหม่ที่เป็น AI | ลดการตัดสินใจพลาดเพราะ AI ไม่รู้ที่มา | มติ ADR ที่มีเหตุผลแนบอยู่ในกราฟ | เป็นคำที่ผู้เขียนตั้ง ไม่ใช่มาตรฐาน |
| Enterprise ontology | แผนที่ความหมายร่วมขององค์กร: ชนิดของสิ่ง (capability, ระบบ, API, ทีม) และความสัมพันธ์ระหว่างกัน | พจนานุกรม + แผนผังที่ทุกฝ่ายใช้ร่วมกัน | วิเคราะห์ผลกระทบข้ามระบบได้ก่อนลงมือ | API ต่ออายุ *เป็นของ* capability ต่ออายุ | เริ่มทั้งองค์กรพร้อมกันจนไม่เสร็จ |
| Validate-and-contribute loop | วงที่ agent เสนอการเปลี่ยน คนยืนยัน แล้วผลที่ยืนยันกลับเข้ากราฟ | ส่งงานให้หัวหน้าเซ็นก่อนเข้าแฟ้มกลาง | กราฟถูกต้องขึ้นเรื่อย ๆ จากงานจริง | แผนแยกระบบเคลมที่ผ่านแล้วกลายเป็นเส้นเชื่อมใหม่ | ไม่มีคนยืนยันจริง กราฟรก |
| Modernization options (Rs) | ทางเลือกปรับระบบเก่า: retire · rehost · refactor · re-architect · rebuild · replace (และอื่น ๆ ตามกรอบ) | เลิกใช้ ย้ายบ้าน ซ่อม รีโนเวต สร้างใหม่ หรือซื้อใหม่ | เลือกทางที่เสี่ยงและแพงน้อยสุดที่ยังได้ผล | ระบบเคลม: re-architect บางส่วน | แต่ละกรอบนับไม่เท่ากัน ต้องบอกว่าใช้กรอบไหน |

**คำที่มีอยู่แล้ว:** [[glossary#Ontology]] — กติกาชนิดและความสัมพันธ์ · [[glossary#Knowledge graph]] — ข้อเท็จจริงที่เติมตามกติกา · [[glossary#GraphRAG]] — ขั้นที่ผู้เขียนขยับไปเมื่อคำถามข้ามระบบ · [[glossary#MCP (Model Context Protocol)]] — ท่อส่งบริบทเข้า AI · [[glossary#Agent skills]] — วิธีทำงานที่ใช้ซ้ำได้

## ทบทวนความจำ
1. H2L คืออะไร → การแปลงความรู้และเหตุผลของคนให้เป็นบริบทที่ LLM ใช้ได้
2. อะไรที่โมเดลอนุมานเองได้ไม่แม่น → เหตุผลของการตัดสินใจ เจตนาของผลิตภัณฑ์ และผลกระทบข้ามระบบ
3. vector · GraphRAG · ontology ทำหน้าที่ต่างกันอย่างไร → หาหลักฐาน · หาความสัมพันธ์ · ให้ความหมายร่วม
4. วง validate & contribute มีกี่ขั้น อะไรบ้าง → สี่ขั้น: ดึงบริบท · agent เสนอ · คนยืนยัน · ผลที่ยืนยันกลับเข้ากราฟ
5. MCP และ Skills อยู่ตรงไหนของภาพ → ชั้น enterprise orchestration ส่งบริบทที่กำกับแล้วเข้า workflow ของ AI

## เชื่อมโยง
- [[2026-12-01-semantic-model-ontology-knowledge-graph]] — ภาพเดียวกันมุมข้อมูล: ตัวเลขที่เชื่อได้ ความหมายร่วม บริบทที่เชื่อมกัน
- [[2026-11-30-ontology-driven-ai-reference-architecture]] — ชั้นความหมายคั่นระหว่างข้อมูลกับ AI โน้ตนี้ใช้ชั้นเดียวกันกับงานปรับระบบ
- [[2026-11-13-enterprise-app-modernization-blueprint]] — ทางเลือกปรับระบบเก่า โน้ตนี้เติมว่า "เชื่อมความรู้ก่อน"
- [[2026-12-02-agentic-banking-8-layers-skills-vs-mcp]] — Skills สอนวิธีทำ MCP เชื่อมระบบ ตรงกับชั้น orchestration ในภาพ
- [[2026-12-03-second-brain-para-code-ai-era]] — DECISIONS และ write back ระดับคนเดียว คือ validate & contribute ระดับองค์กร
- [[2026-12-03-ontology-connective-tissue-agentic-ai]] — เรื่องเดียวกันวันเดียวกัน: โน้ตนั้นบอกว่า AI อ่านได้แต่ไม่รู้ทำไม โน้ตนี้วาง ontology เป็นตัวเชื่อมชิ้นส่วนที่มีอยู่
- [[2026-12-03-shared-enterprise-ontology-agents]] — ทำไม AI ต้องมีชั้นความหมายนอกเหนือ vector search
- [[2026-12-03-ontology-knowledge-layer-answer-path]] — vector หาหลักฐาน GraphRAG หาความสัมพันธ์ ตรงกับการแยกสองทาง

## ภาคผนวก
### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| GraphRAG เป็นแนวทางจาก Microsoft Research (2024) สร้าง knowledge graph ด้วย LLM แล้วสรุปตามกลุ่ม ช่วยคำถามระดับทั้งชุดข้อมูลที่ vector RAG ทำได้ไม่ดี | ✅ ยืนยัน | งานวิจัย: [arXiv 2404.16130](https://arxiv.org/abs/2404.16130) · ผู้พัฒนา: [Microsoft Research](https://www.microsoft.com/en-us/research/?p=1029069) |
| Agent Skills ("reusable skills") เป็นมาตรฐานเปิดของ Anthropic (ธ.ค. 2025) และบริจาคให้ Agentic AI Foundation | ✅ ยืนยัน | ผู้พัฒนา: [Anthropic](https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation) · ข่าว: [SiliconANGLE](https://siliconangle.com/2025/12/18/anthropic-makes-agent-skills-open-standard/) |
| MCP เป็นมาตรฐานเปิดเชื่อม AI กับ tool และข้อมูล ปัจจุบันอยู่ใต้ Agentic AI Foundation (Linux Foundation) | ✅ ยืนยัน | ข่าว: [The New Stack](https://thenewstack.io/?p=22810509) · ผู้พัฒนา: [Anthropic](https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation) |
| ทางเลือกปรับระบบ retire · rehost · refactor · re-architect · rebuild · replace | ⚠️ ผสมหลายกรอบ | Gartner มี 7 ทาง (encapsulate · rehost · replatform · refactor · rearchitect · rebuild · replace) ตามแหล่งรอง [Devoteam](https://www.devoteam.com/?p=14137) · [ITmedia](https://atmarkit.itmedia.co.jp/ait/articles/2103/19/news009.html) ส่วน "retire" มาจากกรอบย้ายขึ้นคลาวด์ (อนุมาน) · [Oracle](https://docs.oracle.com/en/cloud/foundation/cloud_strategy/modernizationpatterns/index.html) ระบุว่าจำนวน R ต่างกันตามผู้เขียน |
| "โจทย์หลักขององค์กรปี 2027+" และคำว่า H2L | ⚠️ ความเห็น | มุมมองของผู้เขียน ไม่ได้ค้น |

### แหล่งอ้างอิง
- โพสต์และภาพต้นฉบับ (ผู้ใช้วางมา ไม่มีลิงก์ ไม่ระบุผู้เขียน)
- ลิงก์ในตารางตรวจข้อเท็จจริง (ค้นเมื่อ 2026-12-03)

## ถ้อยคำจากต้นฉบับ
**ป้ายในภาพตรงตัว:** THE AI-NATIVE ENTERPRISE · ENTERPRISE ORCHESTRATION (ไอคอนแชต · โค้ด · MCP SERVERS · ตั้งค่า · ฐานข้อมูล) · REUSABLE SKILLS · ONTOLOGY — Shared meaning · relationships · context · PRIVATE ENTERPRISE KNOWLEDGE GRAPH (ไอคอนกุญแจ) · โหนดรอบกราฟ: PRODUCTS · CAPABILITIES · ARCHITECTURE · SECURITY · SYSTEMS & APIS · TEAMS · CODE & REPOSITORIES · STANDARDS · DELIVERY · ARCHITECTURE — Government enterprise intelligence — Define reusable capability and principles · ENGINEERING — Turn knowledge into execution — Review implementation artifact · PRODUCT — Connect business intent — Customer need → Product capability · HUMAN INTENT — Expertise & source facts → · ENTERPRISE ONTOLOGY — Connected, typed organizational concepts → LLMs & AGENTS — Context for understanding and action · VALIDATE & CONTRIBUTE: Context from graph → Agent proposes change → Human validates → Verified result back to graph · ท้ายภาพ: From siloed teams to a continuously learning, AI-native enterprise. / Architecture governs intelligence. Product connects intent. Engineering turns knowledge into execution. · ภาพบุคคลสามคน (ไม่ทำซ้ำ)

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `translating human knowledge into machine-usable enterprise context — then governing what happens next` — โจทย์หลัก
2. `Call it H2L: human to LLM` — ชื่อเรียก
3. `a shared semantic bridge: an enterprise ontology` — สะพาน
4. `started with vector retrieval … moved toward GraphRAG when the real questions crossed system boundaries` — ประสบการณ์ปรับระบบเก่า
5. `vector search retrieves evidence, GraphRAG surfaces relationships, and ontology gives them shared meaning` — สามหน้าที่
6. `retire, rehost, refactor, re-architect, rebuild or replace` — ทางเลือกปรับระบบ

**อ้างตรง:** "first connect the knowledge, then modernize the system"

**อ้างอิง:** ผู้เขียนไม่ระบุ · โพสต์ LinkedIn เรื่อง H2L + ภาพ "The AI-Native Enterprise" · ไม่มีลิงก์ · วันที่ไม่ระบุ
