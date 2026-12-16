---
title: 12 สถาปัตยกรรมข้อมูลสำหรับ AI — context อยู่ที่ไหน แต่ละแบบทำให้บาง context หยิบง่าย บางอย่างหยิบยาก
source: Infographic "12 Enterprise Data Architectures for AI" + โพสต์ — Vaibhav Aggarwal — แนบโดยผู้ใช้
source_date: unknown
captured: 2026-12-16
type: infographic
tags: [#data-architecture, #context-engineering, #vector-store, #knowledge-graph, #semantic-layer, #agent-memory]
related: [[2026-11-17-data-fabric-mesh-knowledge-graph]], [[2026-11-24-ontology-taxonomy-knowledge-graph-semantic-layer]], [[2026-12-08-where-agent-memory-lives]], [[2026-11-17-enterprise-context-fabric]], [[2026-11-12-context-ontology-semantic-layer]], [[2026-11-17-gcp-lakehouse-reference-architecture]], [[2026-12-16-enterprise-context-architecture-buy-vs-own]]
---

# 12 สถาปัตยกรรมข้อมูลสำหรับ AI — context อยู่ที่ไหน แต่ละแบบทำให้บาง context หยิบง่าย บางอย่างหยิบยาก

**Infographic:** [2026-12-16-twelve-data-architectures-infographic.html](../assets/2026-12-16-twelve-data-architectures-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-16-twelve-data-architectures-infographic.html)

**Replica TH8 theme:** [2026-12-16-twelve-data-architectures-th8.html](../assets/2026-12-16-twelve-data-architectures-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-16-twelve-data-architectures-th8.html)

> **คำถามที่เรื่องนี้ตอบ:** agent ต้องตอบคำถามธุรกิจหนึ่งข้อ ต้องดึง context จากระบบข้อมูลแบบไหนบ้าง และแต่ละแบบเก่งเรื่องอะไร

## เข้าใจใน 2 นาที
ลูกค้าบริษัทประกันโทรมาถามว่า "เคลมรถของผมทำไมยังไม่อนุมัติ" agent ฝ่ายบริการต้องรู้ว่าลูกค้าคนนี้มีกรมธรรม์อะไร (ตาราง) เคลมนี้อยู่กับเจ้าหน้าที่คนไหนในภาคไหน (ความสัมพันธ์) เงื่อนไขกรมธรรม์ข้อไหนเกี่ยว (เอกสาร) สถานะล่าสุดเพิ่งเปลี่ยนเมื่อชั่วโมงก่อนหรือไม่ (event) และลูกค้าเคยโทรมาเรื่องนี้เมื่อวานแล้วหรือยัง (ความจำ) แต่ละอย่างอยู่ในระบบข้อมูลคนละแบบ (ตัวอย่างสมมติ ใช้ Customer–Policy–Claim–Adjuster จากภาพ)

แก่นคือ **AI ดีได้เท่ากับ context ที่มันเข้าถึงได้ และสถาปัตยกรรมข้อมูลแต่ละแบบทำให้ context บางชนิดหยิบง่าย บางชนิดหยิบยาก** Vaibhav Aggarwal วาด 12 แบบล้อมคำถาม "Where does context live?" แต่ละแบบมีป้าย Enables (ทำให้ทำได้) และ Limits (ข้อจำกัด) องค์กรจริงต้องผสมหลายแบบ

### 3 เรื่องที่ต้องจำ
1. **ที่เก็บข้อมูลหลัก แต่ละแบบเก่งคนละเรื่อง** — warehouse ให้ตัวเลข BI ที่เชื่อถือได้แต่ไม่รับข้อมูลไม่มีโครงสร้าง · lake เก็บดิบราคาถูกแต่กลายเป็นหนองได้ · lakehouse ให้ BI กับ ML ใช้สำเนาเดียว · vector store ค้นตามความหมายแต่ join และนับไม่แม่น · *ในฉากของเรา:* "ยอดเคลมเดือนนี้" ถาม warehouse · "เงื่อนไขกรมธรรม์ข้อไหนเกี่ยว" ค้น vector store
2. **ชั้นที่ให้ความหมายและความสัมพันธ์** — knowledge graph ให้ agent คิดข้ามหลายต่อ (ลูกค้า → กรมธรรม์ → เคลม → เจ้าหน้าที่) · semantic layer ให้นิยามตัวชี้วัดชุดเดียว · catalogue บอกเจ้าของ lineage และนิยาม · feature store ให้ฝึกและใช้งานโมเดลด้วยนิยามเดียว · *ในฉากของเรา:* "เคลมนี้อยู่กับใคร" ไล่ใน graph
3. **ชั้นที่ทำให้ทันเวลาและจำได้ และวิธีจัดองค์กรข้อมูล** — event stream ให้ agent ตอบสนองทันที · agent memory จำสิ่งที่เรียนรู้ข้ามรอบสนทนา · data mesh ให้แต่ละโดเมนเป็นเจ้าของข้อมูล · data fabric เชื่อมข้อมูลกระจายด้วย metadata · *ในฉากของเรา:* event "สถานะเคลมเปลี่ยน" และความจำว่าลูกค้าโทรมาเมื่อวาน

**คำช่วยจำ:** เก็บ · ความหมาย · ทันเวลาและจำได้

### ระวัง
- ทั้ง 12 อย่างไม่ได้อยู่ระดับเดียวกัน บางอย่างเป็นที่เก็บข้อมูล บางอย่างเป็นแนวทางจัดองค์กร (mesh) และบางอย่างเป็นชั้นเชื่อม (fabric) ไม่ควรเลือกเหมือนเลือกสินค้าจากรายการ (ความเห็น)
- agent memory มีความเสี่ยงเรื่องข้อมูลส่วนบุคคลและการถูกวางยา (poisoning) ตามที่ภาพเตือน

### เล่าต่อใน 1 นาที
> ลูกค้าถามว่าเคลมทำไมยังไม่อนุมัติ agent ต้องหยิบ context จากห้าที่: ตารางกรมธรรม์ ความสัมพันธ์ลูกค้า เคลม เจ้าหน้าที่ เอกสารเงื่อนไข event สถานะล่าสุด และความจำว่าเคยโทรมาแล้ว Vaibhav Aggarwal รวบรวม 12 สถาปัตยกรรมข้อมูล ตั้งแต่ warehouse, lake, lakehouse, vector store ไปจนถึง knowledge graph, semantic layer, event stream และ agent memory แต่ละแบบทำให้ context บางชนิดหยิบง่าย บางชนิดหยิบยาก องค์กรจึงต้องผสมหลายแบบ ให้ context ที่ถูกต้องไปถึง agent ในเวลาที่ใช่

### ทำพรุ่งนี้
หัวหน้าทีมข้อมูลเลือกคำถามลูกค้าที่ถามบ่อยที่สุดหนึ่งข้อ แล้วไล่ว่าคำตอบต้องใช้ข้อมูลอะไรบ้าง และแต่ละชิ้นอยู่ในระบบแบบไหนในตอนนี้

---

## เจาะลึก
### โครงของต้นฉบับ
| # | สถาปัตยกรรม | สาระในภาพ | Enables | Limits |
|---|---|---|---|---|
| 1 | Data Warehouse | ข้อมูลสะอาดมีโครงสร้าง (fact + dimension) สำหรับ SQL และรายงาน | ตัวเลข BI ที่เชื่อถือได้ | ข้อมูลไม่มีโครงสร้าง |
| 2 | Data Lake | ข้อมูลดิบทุกรูปแบบ เก็บถูก กำหนดโครงสร้างตอนอ่าน | เก็บดิบราคาถูก | กลายเป็นหนอง (swamp) |
| 3 | Lakehouse | open table format เพิ่ม transaction แบบ warehouse บน lake | BI + ML บนสำเนาเดียว | ภาระ governance |
| 4 | Vector Store | embedding ให้ agent ค้นตามความหมาย | semantic search, RAG | join และการนับที่แม่น |
| 5 | Knowledge Graph | entity และความสัมพันธ์ ให้คิดข้ามหลายต่อ | multi-hop reasoning | สร้างโมเดลแพง |
| 6 | Feature Store | นิยาม feature เดียวใช้ทั้งฝึกและใช้งาน | ไม่มี train/serve skew | ส่วนใหญ่ใช้กับ ML ข้อมูลตาราง |
| 7 | Data Mesh | โดเมนเป็นเจ้าของและเผยแพร่ข้อมูลเป็น data product | ความเป็นเจ้าของของโดเมน | ต้องการองค์กรที่โตแล้ว |
| 8 | Data Fabric | ชั้นที่ใช้ metadata เชื่อมข้อมูลกระจาย | เข้าถึงแบบรวม | ซับซ้อนในการทำ |
| 9 | Event Stream | log เหตุการณ์ธุรกิจเรียงลำดับ ให้ agent ตอบสนองสด | trigger แบบ real-time | ถามย้อนหลังแบบ ad-hoc |
| 10 | Semantic Layer | นิยามตัวชี้วัดชุดเดียว ถามได้จากทุกที่ | ตัวชี้วัดตรงกัน | ต้องดูแลนิยาม |
| 11 | Data Catalogue | ทะเบียนชุดข้อมูล เจ้าของ lineage นิยาม ค้นได้ | ค้นพบข้อมูล | ล้าสมัยถ้าไม่มีเจ้าของ |
| 12 | Agent Memory | สิ่งที่ agent เรียนรู้ข้ามรอบและ session | ความต่อเนื่อง | ความเป็นส่วนตัว + poisoning |

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับพูด | เราตีความ |
|---|---|
| ทุกสถาปัตยกรรมทำให้บาง context หยิบง่าย บางอย่างหยิบยาก | เลือกจากคำถามที่ agent ต้องตอบ ไม่ใช่จากเทคโนโลยีที่กำลังนิยม (ความเห็น) |
| vector store ไม่เก่ง exact joins and counts | คำถามตัวเลขควรวิ่งไป warehouse หรือ semantic layer ไม่ใช่ RAG (อนุมาน) |
| semantic layer ให้นิยามเดียว | ตรงกับ [[2026-11-12-context-ontology-semantic-layer]] |
| agent memory: privacy + poisoning | ต้องมีกติกาว่าจำอะไร เก็บนานแค่ไหน ใครลบได้ ดู [[2026-12-08-where-agent-memory-lives]] |

### มุมวิพากษ์
- ไม่บอกว่าองค์กรเล็กควรเริ่มจากอะไร องค์กรส่วนใหญ่ไม่ต้องมีครบ 12
- ป้าย Limits สั้นเกินไปสำหรับการตัดสินใจจริง เช่น ต้นทุนและทักษะทีม
- mesh กับ fabric มักถูกเสนอเป็นทางเลือกแทนกัน ทั้งที่ใช้ร่วมกันได้

### นำไปใช้
- **หัวหน้าทีมข้อมูล** · ตัดสินว่าคำถามแต่ละแบบของ agent วิ่งไปที่ไหน · วัดสัดส่วนคำตอบตัวเลขที่ตรงกับรายงานทางการ (ต้องวัดก่อน)
- **เจ้าของโดเมน (เช่น ฝ่ายเคลม)** · ตัดสินนิยามตัวชี้วัดใน semantic layer · วัดจำนวนนิยามที่ขัดกัน (ต้องวัดก่อน)
- **ทีม privacy** · ตัดสินกติกาความจำของ agent · วัดจำนวนข้อมูลส่วนบุคคลที่ agent เก็บเกินระยะที่กำหนด (ต้องวัดก่อน)

### คนฟังอาจถาม
- **มี vector store แล้ว ยังต้องมี warehouse ไหม** → ต้อง vector store ค้นความหมาย แต่นับยอดและ join ไม่แม่น
- **knowledge graph ต่างจาก semantic layer อย่างไร** → graph เก็บความสัมพันธ์ระหว่างสิ่งต่าง ๆ semantic layer เก็บนิยามตัวชี้วัด
- **ต้องเลือก mesh หรือ fabric** → ไม่จำเป็นต้องเลือก mesh คือใครเป็นเจ้าของ fabric คือเชื่อมด้วย metadata

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Train/serve skew | feature ตอนฝึกโมเดลคำนวณต่างจากตอนใช้งานจริง | สอนด้วยสูตรหนึ่ง ใช้จริงอีกสูตร | โมเดลแม่นในห้องทดลอง พลาดในงานจริง | "ยอดซื้อ 30 วัน" นับคนละแบบ | สองทีมเขียนสูตรเอง |
| Multi-hop reasoning | การไล่ความสัมพันธ์หลายต่อเพื่อหาคำตอบ | ตามสายจากหนึ่งไปสองไปสาม | ตอบคำถามที่ต้องเชื่อมหลายข้อมูล | ลูกค้า → กรมธรรม์ → เคลม → เจ้าหน้าที่ | ใช้ vector search แทน |
| Memory poisoning | การทำให้ agent จำข้อมูลผิดหรือข้อมูลอันตราย | ป้อนความจำปลอม | agent ทำผิดซ้ำ ๆ ในรอบต่อไป | ข้อความแฝงคำสั่งถูกจำไว้ | จำทุกอย่างโดยไม่กรอง |

**คำที่มีอยู่แล้ว:** [[glossary#Semantic layer]] · [[glossary#Knowledge graph]] · [[glossary#Data mesh]] · [[glossary#Data fabric]]

## ทบทวนความจำ
1. แก่นของภาพนี้ → ทุกสถาปัตยกรรมทำให้ context บางชนิดหยิบง่าย บางชนิดหยิบยาก
2. vector store ไม่เก่งอะไร → join และการนับที่แม่นยำ
3. knowledge graph เก่งอะไร และแลกกับอะไร → คิดข้ามหลายต่อ แลกกับต้นทุนสร้างโมเดลสูง
4. feature store แก้ปัญหาอะไร → train/serve skew ด้วยนิยาม feature เดียว
5. ข้อจำกัดของ agent memory → ความเป็นส่วนตัว และการถูกวางยา

## เชื่อมโยง
- [[2026-11-17-data-fabric-mesh-knowledge-graph]] — fabric, mesh และ knowledge graph
- [[2026-11-24-ontology-taxonomy-knowledge-graph-semantic-layer]] — ontology, graph และ semantic layer
- [[2026-12-08-where-agent-memory-lives]] — agent memory อยู่ที่ไหน
- [[2026-11-17-enterprise-context-fabric]] — context fabric ขององค์กร
- [[2026-11-12-context-ontology-semantic-layer]] — context และ semantic layer
- [[2026-11-17-gcp-lakehouse-reference-architecture]] — ตัวอย่าง lakehouse
- [[2026-12-16-enterprise-context-architecture-buy-vs-own]] — context อยู่ที่ไหนในสถาปัตยกรรมข้อมูล

## ภาคผนวก
### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| นิยามและข้อจำกัดของ 12 แบบ | ⚠️ ยังไม่ได้ตรวจรายข้อ (เป็นนิยามทั่วไปของวงการ ไม่มีตัวเลขให้ตรวจ) | — |
| lakehouse ใช้ open table format เพิ่ม ACID บน lake | ⚠️ ยังไม่ได้ตรวจในรอบนี้ | — |

### แหล่งอ้างอิง
- Vaibhav Aggarwal — "12 Enterprise Data Architectures for AI" (ภาพ) และโพสต์ที่แนบ

## คำแปลโพสต์ (อังกฤษคู่ไทย)
> แปลจากโพสต์ของ Vaibhav Aggarwal · แต่ละบรรทัดอังกฤษตามด้วยคำแปลไทย

Your AI is only as good as the context it can access!
AI ของคุณดีได้เท่ากับ context ที่มันเข้าถึงได้เท่านั้น

Enterprise AI isn't just about selecting the right model. It's about building a data architecture that delivers relevant, reliable and governed context.
AI ในองค์กรไม่ได้อยู่ที่การเลือกโมเดลที่ใช่อย่างเดียว แต่อยู่ที่การสร้างสถาปัตยกรรมข้อมูลที่ส่ง context ที่เกี่ยวข้อง เชื่อถือได้ และมีการกำกับดูแล

Here are 12 enterprise data architectures and components powering AI:
นี่คือ 12 สถาปัตยกรรมและองค์ประกอบข้อมูลขององค์กรที่ขับเคลื่อน AI:

1. Data Warehouse → Structured data for trusted analytics and reporting.
1. Data Warehouse → ข้อมูลมีโครงสร้าง สำหรับการวิเคราะห์และรายงานที่เชื่อถือได้

2. Data Lake → Scalable storage for raw and diverse data.
2. Data Lake → ที่เก็บขยายได้ สำหรับข้อมูลดิบหลากหลายรูปแบบ

3. Lakehouse → Combines data lake flexibility with warehouse capabilities.
3. Lakehouse → รวมความยืดหยุ่นของ data lake เข้ากับความสามารถของ warehouse

4. Vector Store → Enables semantic search and RAG applications.
4. Vector Store → ทำให้ค้นตามความหมายและสร้างแอป RAG ได้

5. Knowledge Graph → Connects entities for relationship-based reasoning.
5. Knowledge Graph → เชื่อม entity ต่าง ๆ เพื่อให้เหตุผลจากความสัมพันธ์

6. Feature Store → Maintains consistent features across ML training and inference.
6. Feature Store → รักษา feature ให้ตรงกัน ทั้งตอนฝึกโมเดล ML และตอนใช้งานจริง

7. Data Mesh → Enables decentralized ownership of governed data products.
7. Data Mesh → ให้ความเป็นเจ้าของแบบกระจาย ในรูป data product ที่มีการกำกับดูแล

8. Data Fabric → Connects distributed data through metadata-driven integration.
8. Data Fabric → เชื่อมข้อมูลที่กระจายอยู่ ด้วยการเชื่อมต่อที่ขับเคลื่อนด้วย metadata

9. Event Stream → Powers real-time insights and agent triggers.
9. Event Stream → ขับเคลื่อน insight แบบ real-time และการสั่งให้ agent เริ่มทำงาน

10. Semantic Layer → Establishes consistent business definitions and metrics.
10. Semantic Layer → วางนิยามธุรกิจและตัวชี้วัดให้ตรงกัน

11. Data Catalogue → Enables data discovery, lineage and documentation.
11. Data Catalogue → ทำให้ค้นพบข้อมูล ติดตาม lineage และมีเอกสารกำกับ

12. Agent Memory → Preserves context across interactions and sessions.
12. Agent Memory → เก็บ context ไว้ข้ามการโต้ตอบและข้าม session

Enterprise AI often needs a combination of these components to make the right context available at the right time.
AI ในองค์กรมักต้องใช้องค์ประกอบเหล่านี้หลายอย่างร่วมกัน เพื่อให้ context ที่ถูกต้องพร้อมใช้ในเวลาที่ถูกต้อง

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว:**
- หัว: 12 ENTERPRISE DATA ARCHITECTURES FOR AI · Every architecture makes some context easy to reach and other context hard.
- กลาง: Where Does Context Live? ล้อมด้วยไอคอน 12 อัน เส้นเชื่อมไปแต่ละกล่อง
- 1 Data Warehouse: Data · Customer · Fact · Product · Region · Cleaned, structured data modelled for SQL analytics and reporting. · Enables: Trusted BI metrics · Limits: Unstructured data
- 2 Data Lake: raw zone · Raw data in any format, stored cheaply, structured on read. · Enables: Cheap raw storage · Limits: Can become a swamp
- 3 Lakehouse: BI · ML · open table format + ACID · Open table formats add warehouse-style transactions to lake storage. · Enables: BI + ML on one copy · Limits: Governance overhead
- 4 Vector Store: nearest by meaning · Embeddings indexed so agents retrieve content by meaning, not keywords. · Enables: Semantic search, RAG · Limits: Exact joins and counts
- 5 Knowledge Graph: Customer –holds→ Policy –covers→ Claim · handled by Adjuster · work in Region · Entities and relationships linked so agents can reason across hops. · Enables: Multi-hop reasoning · Limits: Costly to model
- 6 Feature Store: one definition · train · serve · One feature definition serves both model training and live inference. · Enables: No train/serve skew · Limits: Mostly tabular ML
- 7 Data Mesh: Sales · Ops · Finance · HR · Business domains own and publish their data as governed products. · Enables: Domain ownership · Limits: High org maturity
- 8 Data Fabric: active metadata · Metadata-driven layer that connects data across scattered systems. · Enables: Unified access · Limits: Complex to implement
- 9 Event Stream: events in order · Ordered log of business events that agents can react to live. · Enables: Real-time triggers · Limits: Ad-hoc history queries
- 10 Semantic Layer: BI · agent · Revenue / Net Sales / Returns · One shared definition of each business metric, queryable anywhere. · Enables: Consistent metrics · Limits: Definition upkeep
- 11 Data Catalogue: owner · lineage · schema · tags · Searchable inventory of datasets, owners, lineage and definitions. · Enables: Data discovery · Limits: Stale without owners
- 12 Agent Memory: short-term · write · long-term · Stores what an agent learned across turns and past sessions. · Enables: Continuity · Limits: Privacy + poisoning
- ท้าย: linkedin.com/in/digitalprocessarchitect/ · Vaibhav Aggarwal

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `Where Does Context Live?` — แปล: context อยู่ที่ไหน
2. `Your AI is only as good as the context it can access` — แปล: AI ดีได้เท่ากับ context ที่เข้าถึงได้
3. `the right context available at the right time` — แปล: context ที่ถูก ในเวลาที่ถูก

**อ้างตรง:** "Every architecture makes some context easy to reach and other context hard."

**อ้างอิง:** Vaibhav Aggarwal · 12 Enterprise Data Architectures for AI · โพสต์ (ไม่มีลิงก์ในที่แนบ) · ไม่ระบุวันที่
