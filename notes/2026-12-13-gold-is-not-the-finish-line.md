---
title: Gold ไม่ใช่เส้นชัย — หกรูปแบบการใช้ข้อมูลหลังชั้น Gold
source: Infographic "Gold is not the finish line — Enterprise data consumption | 2027 & beyond" + LinkedIn post — Palash Bharadwaj (แนบโดยผู้ใช้)
source_date: unknown
captured: 2026-12-13
type: infographic
tags: [#medallion, #data-architecture, #semantic-layer, #agentic-AI]
related: [[2026-12-13-medallion-sales-pipeline]], [[2026-11-11-medallion-gold-layer-use-case]], [[2026-11-12-context-ontology-semantic-layer]], [[2026-12-13-data-governance-whole-framework-rings]]
---

# Gold ไม่ใช่เส้นชัย — หกรูปแบบการใช้ข้อมูลหลังชั้น Gold

**Replica TH8 theme:** [2026-12-13-gold-consumption-th8.html](../assets/2026-12-13-gold-consumption-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-gold-consumption-th8.html)

**Infographic:** [2026-12-13-gold-consumption-infographic.html](../assets/2026-12-13-gold-consumption-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-gold-consumption-infographic.html)

## คำถาม
ข้อมูลผ่าน Bronze → Silver → Gold แล้ว ถือว่าพร้อมใช้หรือยัง ถ้าผู้ใช้ไม่ใช่แค่ dashboard แต่มี ML model แอป real time และ AI agent

## เข้าใจใน 2 นาที
**ฉาก (ตัวอย่างสมมติ):** บริษัทประกันแห่งหนึ่งมีตาราง Gold "เคลมรายวัน" ที่เชื่อถือได้ แต่ผู้ใช้สี่กลุ่มอยากใช้ต่างกัน: ผู้บริหารดู dashboard ยอดเคลม · ทีมการเงินอยากให้คำว่า "อัตราความเสียหาย" ความหมายตรงกันทุกรายงานและทุก AI · ทีม data science อยากได้ feature ประวัติเคลมของลูกค้าทั้งตอน train และตอนให้คะแนน · ศูนย์รับแจ้งอยากเห็นเคลมที่เข้ามาภายในนาที · ผู้ช่วย AI ต้องค้นเงื่อนไขกรมธรรม์ และ agent ต้องรู้ว่าอนุมัติเองได้ถึงวงเงินไหน ตาราง Gold เดียวตอบไม่ครบ ต้องมีรูปแบบการใช้ข้อมูลหกแบบต่อจาก Gold

**แก่น:** คำถามเปลี่ยนจาก "ข้อมูลพร้อมใช้ทางธุรกิจหรือยัง" เป็น "คน แอป และ AI agent ใช้ เข้าใจ และลงมือบนข้อมูลนั้นได้อย่างเชื่อถือได้ไหม" หกรูปแบบไม่ใช่หกชั้นข้อมูลใหม่ แต่เป็นรูปแบบเชิงตรรกะตามวิธีใช้ ทั้งหมดต้องมี data product และ governance ครอบทุกชั้น

### 3 เรื่องที่ต้องจำ
1. **หกรูปแบบการใช้** — 01 Analytical serving (fact, dimension, aggregate → BI) · 02 Semantic layer (metric, measure, business rule → BI และ AI ตรงกัน) · 03 ML feature serving (feature มีเวอร์ชัน offline และ online → train และ inference) · 04 Knowledge & retrieval (hybrid search, vector, knowledge graph → RAG ที่มีหลักฐาน) · 05 Real-time serving (stream, materialized view, API → ข้อมูลปฏิบัติการ) · 06 Agent-ready context (ontology, policy, governed tool → copilot และ agent)
2. **ครอบด้วยสองชั้นทุกที่** — Data products ข้ามทุกชั้น (เจ้าของ domain · data contract · ค้นหาได้ · SLA) · Governance & operations ตั้งแต่ต้นจนจบ (สิทธิ์ · lineage · คุณภาพ · ความเป็นส่วนตัว · observability · FinOps)
3. **ลำดับความสำคัญปี 2027+** — open table format (Iceberg / Delta) · catalog ที่ทำงานข้ามกันได้ · การเข้าถึงผ่าน MCP ที่มีการกำกับ · คนอนุมัติก่อนการกระทำที่มีผลสำคัญ สรุปเป็นสามคำ: ข้อมูลเชื่อถือได้ ความหมายร่วมกัน การกระทำที่กำกับได้

### เล่าต่อใน 1 นาที
"Gold ไม่ใช่เส้นชัย ตาราง Gold ที่ดีตอบ dashboard ได้ แต่ไม่พอสำหรับผู้ใช้ยุคนี้ dashboard ต้องการ fact กับ dimension AI ต้องการความหมายของ metric ที่ตรงกัน ML ต้องการ feature ที่มีเวอร์ชัน แชตบอตต้องการค้นเอกสารพร้อมหลักฐาน แอปปฏิบัติการต้องการข้อมูลภายในนาที และ agent ต้องรู้ policy กับ tool ที่ใช้ได้ หกแบบนี้ไม่ใช่ชั้นใหม่ แต่เป็นวิธีเสิร์ฟข้อมูลตามผู้ใช้ และทั้งหมดต้องมีเจ้าของ สัญญาข้อมูล และ governance ครอบ"

### ทำพรุ่งนี้
ไล่ดูว่าองค์กรมีหกรูปแบบไหนแล้ว แบบไหนยังไม่มี แล้วถามว่า AI ที่กำลังทำต้องใช้แบบไหน

## เจาะลึก

### หกรูปแบบ
| # | รูปแบบ | ประกอบด้วย | ใช้เพื่อ | ในฉาก |
|---|---|---|---|---|
| 01 | Analytical serving | Facts, dimensions, aggregates | BI & reporting | dashboard ยอดเคลม |
| 02 | Semantic layer | Metrics, measures, business rules | Consistent BI & AI | "อัตราความเสียหาย" ความหมายเดียว |
| 03 | ML feature serving | Versioned features, offline & online | Training & inference | ประวัติเคลมของลูกค้า |
| 04 | Knowledge & retrieval | Hybrid search, vectors, knowledge graphs | Grounded RAG | ค้นเงื่อนไขกรมธรรม์ |
| 05 | Real-time serving | Streams, materialized views, APIs | Operational intelligence | เคลมใหม่ภายในนาที |
| 06 | Agent-ready context | Ontologies, policies, governed tools | Copilots & agents | วงเงินที่ agent อนุมัติเองได้ |

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| Logical patterns, not mandatory physical Gold tables | เริ่มจากรูปแบบที่ use case ต้องใช้ ไม่ต้องสร้างครบหกแบบพร้อมกัน (ความเห็น) |
| Data availability → Business understanding → Intelligence → Governed action | ไล่จาก 01 ไป 06 ยิ่งใกล้การกระทำ ยิ่งต้องกำกับเข้ม (อนุมาน) |
| Human approval for consequential actions | ตรงกับหลัก "agent เสนอ กติกาตัดสิน" ในโน้ตเรื่อง control (อนุมาน) |

### มุมวิพากษ์
- ภาพสะกด "physicad" ควรเป็น "physical"
- ไม่มีตัวอย่างว่ารูปแบบไหนควรทำก่อน หรือใช้ต้นทุนเท่าไร
- ปิดท้ายด้วยการชวนติดต่อผู้เขียน (Let's connect)
- ข้อดี: แยกชัดว่าเป็นรูปแบบเชิงตรรกะ ไม่ใช่การเพิ่มชั้น

### นำไปใช้
- **Data architect** · ตัดสินว่า use case ไหนใช้รูปแบบไหน · วัดจำนวน use case AI ที่ระบุรูปแบบข้อมูลชัดก่อนเริ่ม
- **เจ้าของ metric (ฝ่ายการเงิน)** · ตัดสินนิยามใน semantic layer · วัดจำนวน metric ที่มีนิยามเดียวใช้ทั้ง BI และ AI (ต้องวัดก่อน)
- **AI platform lead** · ตัดสิน tool และ policy ที่ agent ใช้ได้ · วัดสัดส่วนการกระทำของ agent ที่ผ่านการเข้าถึงที่กำกับ

### คนฟังอาจถาม
1. ต้องสร้างหกชั้นเพิ่มไหม → ไม่ ผู้เขียนบอกเองว่าเป็นรูปแบบเชิงตรรกะ ไม่ใช่ตาราง Gold บังคับ
2. semantic layer ต่างจาก Gold อย่างไร → Gold เก็บข้อมูลที่ล้างแล้ว semantic layer นิยามว่า metric คำนวณอย่างไรให้ทุกเครื่องมือใช้ตรงกัน
3. agent-ready context คืออะไร → ความหมาย (ontology) กติกา (policy) และ tool ที่กำกับ ให้ agent ลงมือได้อย่างปลอดภัย

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Consumption pattern | รูปแบบการเสิร์ฟข้อมูลตามวิธีใช้ของผู้ใช้แต่ละแบบ | ข้อมูลเดียว เสิร์ฟหลายแบบ | ข้อมูลถูกใช้จริงโดยคน แอป และ AI | dashboard vs agent | คิดว่าทุกแบบต้องเป็นตารางใหม่ |
| Feature serving (offline & online) | เสิร์ฟ feature ชุดเดียวกันทั้งตอน train และตอนใช้งานจริง | ข้อมูลฝึกกับข้อมูลใช้ตรงกัน | โมเดลไม่เพี้ยนเมื่อขึ้นระบบ | ประวัติเคลมของลูกค้า | คำนวณสองที่แล้วไม่ตรงกัน |
| Agent-ready context | ontology, policy และ tool ที่กำกับ ให้ agent เข้าใจและลงมือได้ | คู่มือ กติกา และเครื่องมือของ agent | agent ทำงานในขอบเขตที่ตกลง | วงเงินอนุมัติเอง | ให้ tool โดยไม่มี policy |
| Data contract | ข้อตกลงเรื่องโครงสร้าง ความหมาย คุณภาพ และ SLA ของชุดข้อมูล | สัญญาระหว่างผู้ส่งกับผู้ใช้ข้อมูล | ระบบปลายทางไม่พังเมื่อต้นทางเปลี่ยน | schema เคลมห้ามลบคอลัมน์ | เขียนแต่ไม่บังคับใช้ |

[[glossary#Medallion architecture]] · [[glossary#Semantic layer]] · [[glossary#Open table format (Apache Iceberg)]]

## ทบทวนความจำ
1. หกรูปแบบคืออะไร → Analytical serving · Semantic layer · ML feature serving · Knowledge & retrieval · Real-time serving · Agent-ready context
2. สองชั้นที่ครอบทุกรูปแบบ → Data products ข้ามทุกชั้น · Governance & operations ต้นจนจบ
3. ลำดับความสำคัญ 2027+ → open table format · catalog ข้ามกันได้ · MCP ที่กำกับ · คนอนุมัติการกระทำสำคัญ
4. หกรูปแบบเป็นชั้นข้อมูลใหม่ไหม → ไม่ เป็นรูปแบบเชิงตรรกะ
5. สามคำปิดท้าย → Trusted data · Shared meaning · Governed action

## เชื่อมโยง
- [[2026-12-13-medallion-sales-pipeline]] — Bronze/Silver/Gold ในข้อมูลขาย
- [[2026-11-11-medallion-gold-layer-use-case]] — Gold ต้องนิยามด้วย use case
- [[2026-11-12-context-ontology-semantic-layer]] — สามชั้นความหมายของ AI
- [[2026-12-13-data-governance-whole-framework-rings]] — governance ครอบทุกรูปแบบการใช้ข้อมูล

## ภาคผนวก
### โครงสร้างภาพ
พื้นครีม หัวเรื่องกรมท่าตัวใหญ่ เส้นทองสองข้าง · แถวบน: Bronze (ส้มอ่อน) → Silver (ฟ้าอ่อน) → Gold (เหลือง) ลูกศรจาก Gold ลงหัวข้อ "Six consumption patterns" ในแถบกรมท่า · ตาราง 2×3 การ์ด หมายเลข 01–06 ไอคอนเส้น ชื่อ คำอธิบาย และป้ายเขียวอ่อน · บรรทัดตัวเอียง "Logical patterns…" · แถบฟ้า Data products · แถบเขียว Governance & operations · แถบเหลือง "2027+ design priorities" · ปิดท้ายสามคำและชื่อผู้เขียน

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง |
|---|---|---|
| หกรูปแบบและลำดับความสำคัญ | ⚠️ ความเห็นของผู้เขียน ไม่มีข้ออ้างเชิงตัวเลข | — |

## ถ้อยคำจากต้นฉบับ
- หัว: "GOLD IS NOT THE FINISH LINE" · "Enterprise data consumption | 2027 & beyond"
- BRONZE Raw & replayable → SILVER Validated & conformed → GOLD Business-ready data
- SIX CONSUMPTION PATTERNS: 01 Analytical serving: Facts, dimensions, aggregates · BI & reporting · 02 Semantic layer: Metrics, measures, business rules · Consistent BI & AI · 03 ML feature serving: Versioned features, offline & online · Training & inference · 04 Knowledge & retrieval: Hybrid search, vectors, knowledge graphs · Grounded RAG · 05 Real-time serving: Streams, materialized views, APIs · Operational intelligence · 06 Agent-ready context: Ontologies, policies, governed tools · Copilots & agents
- "Logical patterns, not mandatory physicad Gold tables." (สะกดผิดในต้นฉบับ)
- DATA PRODUCTS — ACROSS ALL LAYERS: Domain ownership · Data contracts · Discovery · SLAs
- GOVERNANCE & OPERATIONS — END TO END: Access control · Lineage · Quality · Privacy · Observability · FinOps
- 2027+ DESIGN PRIORITIES: Open table formats (Iceberg / Delta) · Interoperable catalogs · Governed MCP access · Human approval for consequential actions
- "Trusted data. Shared meaning. Governed action." · "Building the next generation of data & AI platforms? Let's connect." · PALASH BHARADWAJ · Technology Leadership | Data · AI · Architecture
- คำพูดเด่น (โพสต์): "Data availability → Business understanding → Intelligence → Governed action."
