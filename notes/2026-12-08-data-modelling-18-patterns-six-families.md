---
title: Data Modelling Techniques — 18 แบบ ใน 6 ตระกูล เลือกตามคำถามที่ข้อมูลต้องตอบ
source: "Data Modelling Techniques" (ภาพ + โพสต์ LinkedIn) — Abhisek Sahu — ลิงก์ไม่ระบุ
source_date: unknown (เห็น 2026-12-08)
captured: 2026-12-08
type: infographic
tags: [#data-modelling, #data-warehouse, #data-vault, #SCD, #semantic-layer]
related: [[2026-11-23-data-modelling-architecture-wheel]], [[2026-12-07-data-models-to-knowledge-graphs-agentic-ai]], [[2026-11-11-medallion-gold-layer-use-case]], [[2026-11-12-context-ontology-semantic-layer]], [[2026-12-08-data-governance-14-capabilities-connected]], [[2026-12-08-context-graph-what-how-why]], [[2026-12-08-ontology-modeling-anti-patterns]], [[2026-12-08-analytics-engineering-eleven-concepts]], [[2026-12-16-ontology-grows-from-data-model-narrow-waist]]
---

# Data Modelling Techniques — 18 แบบ ใน 6 ตระกูล เลือกตามคำถามที่ข้อมูลต้องตอบ

**Replica TH8 theme:** [2026-12-08-data-modelling-18-patterns-six-families-th8.html](../assets/2026-12-08-data-modelling-18-patterns-six-families-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-08-data-modelling-18-patterns-six-families-th8.html)

> **คำถามที่เรื่องนี้ตอบ:** ทีมข้อมูลเถียงกันว่าจะใช้ star schema, Data Vault หรือตารางกว้างตารางเดียว จะเลือกอย่างไรให้ไม่ผิด

## เข้าใจใน 2 นาที
ร้านค้าปลีกแห่งหนึ่งมีข้อมูลขายชุดเดียว แต่มีคนถามสามแบบ ผู้จัดการสาขาอยากดู dashboard ยอดขายรายวันให้เร็ว ฝ่ายตรวจสอบอยากรู้ว่า "ตอนออกใบกำกับเมื่อเดือนมีนาคม ลูกค้ารายนี้อยู่จังหวัดไหน" ส่วนแอปสะสมแต้มต้องการข้อมูลลูกค้าที่ถูกต้องตอนนี้ ทีมข้อมูลพยายามทำโมเดลเดียวให้ตอบทุกคน จนช้าและซับซ้อน (ตัวอย่างสมมติ)

แก่นคือไม่มีโมเดลที่ดีที่สุด มีแต่โมเดลที่เหมาะกับ "ข้อมูลเปลี่ยนอย่างไร" และ "คนใช้อย่างไร" ภาพจัด 18 แบบเป็น 6 ตระกูล เหมือนห้องในบ้าน: ห้องรับแขกจัดให้ดูง่าย (dimensional, wide) ห้องเก็บเอกสารจัดให้ไม่ซ้ำและไล่ย้อนได้ (normalized, Data Vault) สมุดบันทึกเก็บว่าเคยเปลี่ยนอะไร (temporal) และผังบ้านแบบใหม่บอกว่าของผ่านห้องไหนบ้าง (modern) แต่ละแบบแลกกันระหว่างความเร็ว ประวัติ ความยืดหยุ่น และความซับซ้อน

### 3 เรื่องที่ต้องจำ
1. **ให้คนวิเคราะห์ใช้ง่าย: dimensional และ wide** — star schema (ตาราง fact ตรงกลาง ล้อมด้วยตาราง dimension) ทำให้ query เร็ว และ One Big Table รวมทุกอย่างไว้ล่วงหน้าจนไม่ต้อง join · *ในฉากของเรา:* dashboard ยอดขายสาขาใช้ star หรือ OBT
2. **ให้ข้อมูลถูกและรับต้นทางที่เปลี่ยน: normalized และ Data Vault** — 3NF ลดข้อมูลซ้ำสำหรับระบบที่บันทึกธุรกรรม Data Vault แยก hub (รหัสธุรกิจ) link (ความสัมพันธ์) และ satellite (รายละเอียดและประวัติ) จึงเพิ่มแหล่งใหม่ได้โดยไม่รื้อของเดิม · *ในฉากของเรา:* เมื่อเพิ่มระบบ e-commerce เข้ามา แค่เพิ่ม satellite ไม่ต้องแก้ตารางลูกค้าเดิม
3. **ประวัติและความหมายร่วม: SCD และ semantic layer** — SCD Type 1 เขียนทับ Type 2 เพิ่มแถวพร้อมช่วงวันที่ Type 3 เก็บค่าก่อนหน้าไว้หนึ่งคอลัมน์ ส่วน semantic layer (ชั้นที่นิยามตัวชี้วัดครั้งเดียว) ทำให้ BI, notebook และแอปนับ "ยอดขาย" เหมือนกัน · *ในฉากของเรา:* ฝ่ายตรวจสอบต้องใช้ SCD Type 2 จึงตอบได้ว่าในเดือนมีนาคมลูกค้าอยู่จังหวัดไหน

**คำช่วยจำ:** ดูเร็ว · เก็บถูก · จำอดีตและนับเหมือนกัน

### ระวัง
- ไม่ต้องเลือกตระกูลเดียว ในแพลตฟอร์มจริงใช้ร่วมกันได้ เช่น Data Vault ในชั้น Silver และ star ในชั้น Gold (ดู [[2026-11-23-data-modelling-architecture-wheel]])
- หัวรองในภาพเขียนว่า "18 core patterns in each" แต่จริง ๆ คือตระกูลละ 3 แบบ รวม 18 แบบ

### เล่าต่อใน 1 นาที
> เลือก data model ให้ถามก่อนว่าข้อมูลเปลี่ยนแบบไหน และใครใช้ ลองนึกถึงร้านค้าที่มีข้อมูลขายชุดเดียว ผู้จัดการอยากได้ dashboard เร็ว ฝ่ายตรวจสอบอยากรู้ว่าลูกค้าอยู่ที่ไหนเมื่อเดือนมีนาคม แอปอยากได้ข้อมูลล่าสุด เรื่องแรก ถ้าต้องการดูเร็ว ใช้ star schema หรือตารางกว้าง เรื่องที่สอง ถ้าต้นทางเปลี่ยนบ่อยและต้องไล่ย้อนได้ ใช้ normalized หรือ Data Vault เรื่องสุดท้าย ถ้าต้องรู้อดีต ใช้ SCD Type 2 และนิยามตัวชี้วัดไว้ที่เดียว ทีมคุณใช้แบบไหนบ่อยที่สุด

### ทำพรุ่งนี้
หัวหน้าทีมข้อมูลเขียนคำถามหลักสามข้อที่ผู้ใช้ถามข้อมูลชุดสำคัญ แล้ววงว่าข้อไหนต้องการความเร็ว ข้อไหนต้องการประวัติ

---

## เจาะลึก
### โครงของต้นฉบับ
Dimensional (Star · Snowflake · Galaxy/Constellation) → Normalized (3NF · ER Model · Inmon CIF) → Data Vault (Hubs · Satellites · Links) → Wide / Flat (OBT · Activity Schema · Nested / Struct-Array) → Temporal (SCD 1 · 2 · 3) → Modern (Medallion · Semantic / Metrics Layer · Anchor Modeling) — ป้ายและตารางตัวอย่างดูที่ถ้อยคำจากต้นฉบับ

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| Choose the model based on query needs, source changes, and who will maintain it | "ใครดูแล" สำคัญเท่าเทคนิค Data Vault ต้องมีทีมที่เข้าใจ ไม่อย่างนั้นกลายเป็นตารางเยอะแต่ไม่มีคนใช้ (อนุมาน) |
| OBT ideal for columnar warehouses | ใช้ได้ดีเพราะ warehouse แบบคอลัมน์อ่านเฉพาะคอลัมน์ที่ใช้ ข้อเสียคือข้อมูลซ้ำและอัปเดตยาก |
| Activity Schema: one model answers funnel, retention and attribution | ตารางเหตุการณ์เดียวตอบคำถามพฤติกรรมลูกค้าได้หลายแบบ แต่ต้องตกลงชื่อ activity ให้ตรงกัน |
| Medallion อยู่ในตระกูล Modern | medallion คือการจัดชั้นข้อมูล ไม่ใช่รูปแบบตาราง ใช้คู่กับโมเดลอื่นได้ |

### มุมวิพากษ์
- ภาพไม่ได้บอกเกณฑ์เลือกเป็นตาราง เช่น ความถี่ที่ต้นทางเปลี่ยน หรือ latency ที่ต้องการ ผู้อ่านต้องตัดสินเอง
- ตระกูลปนกันระหว่าง "รูปแบบตาราง" (star, OBT) กับ "การจัดชั้น" (medallion, semantic layer) ซึ่งอยู่คนละระดับ (ความเห็น)
- ไม่พูดถึง knowledge graph หรือ ontology ที่ AI เริ่มต้องใช้ (ดู [[2026-12-07-data-models-to-knowledge-graphs-agentic-ai]])

### นำไปใช้
- หัวหน้าทีมข้อมูล · ตัดสินโมเดลต่อชั้น (Silver/Gold) · วัดเวลา query ของ dashboard หลัก (ต้องวัดก่อน)
- เจ้าของข้อมูลลูกค้า · ตัดสินว่าแอตทริบิวต์ไหนต้องเก็บประวัติ (SCD 2) · วัดจำนวนคำถามย้อนหลังที่ตอบไม่ได้
- ทีม BI · ตัดสินนิยามตัวชี้วัดใน semantic layer · วัดจำนวนรายงานที่นับยอดเดียวกันได้ไม่ตรงกัน

### คนฟังอาจถาม
- **star กับ snowflake ต่างกันยังไง** — snowflake แตกตาราง dimension ออกอีกชั้น ลดข้อมูลซ้ำ แต่ต้อง join มากขึ้น
- **Data Vault ไม่ซับซ้อนเกินไปเหรอ** — ใช่ ถ้ามีต้นทางน้อยและไม่ค่อยเปลี่ยน มันคุ้มเมื่อมีหลายระบบและต้องไล่ย้อนได้
- **เริ่มยังไง** — เริ่มจากคำถามที่ผู้ใช้ถามจริง แล้วค่อยเลือกโมเดลต่อชั้น

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| One Big Table (OBT) | ตารางกว้างตารางเดียวที่ join ข้อมูลไว้ล่วงหน้า | ใบสรุปที่รวมทุกช่องไว้แล้ว | self-serve analytics เร็ว ไม่ต้องรู้เรื่อง join | ตารางออร์เดอร์ที่มีชื่อลูกค้า สินค้า สาขาในแถวเดียว | ใช้เป็นแหล่งความจริงหลัก แล้วอัปเดตไม่ทัน |
| Activity Schema | ตารางเหตุการณ์ของลูกค้าตามเวลา คอลัมน์ชุดเดียวตายตัว | สมุดบันทึกกิจกรรมของลูกค้าทุกคน | ตอบ funnel, retention, attribution จากโมเดลเดียว | visited → signed_up → upgraded | ชื่อ activity ไม่เป็นมาตรฐาน |
| Galaxy / Constellation schema | หลาย fact ใช้ dimension ร่วมกัน (conformed) | สองบัญชีที่ใช้รายชื่อสินค้าชุดเดียวกัน | เทียบยอดขายกับสต็อกได้ตรงกัน | Fact: Sales และ Fact: Inventory ใช้ Date, Product, Store ร่วม | dimension ร่วมแต่นิยามไม่ตรงกัน |
| Inmon CIF | คลังข้อมูลกลางแบบ 3NF ป้อนข้อมูลให้ data mart แต่ละฝ่าย | โกดังกลางที่ส่งของไปร้านสาขา | ข้อมูลรวมศูนย์ถูกต้อง ก่อนแจกให้แต่ละฝ่าย | CRM, ERP, Web → EDW → Sales/Finance/HR mart | ใช้เวลานานกว่าจะได้ mart แรก |
| Anchor Modeling | แยกแต่ละแอตทริบิวต์เป็นตารางของตัวเอง ผูกกับ anchor | กระดาษโน้ตแยกใบต่อข้อมูลหนึ่งเรื่อง | เพิ่มหรือเปลี่ยนแอตทริบิวต์ได้โดยไม่รื้อตาราง | Anchor Customer + name, email, city แยกตาราง | จำนวนตารางเยอะ query ยาก |
**คำที่มีอยู่แล้ว:** [[glossary#Star schema (Fact / Dimension)]] · [[glossary#Data Vault]] · [[glossary#Slowly Changing Dimension (SCD)]] · [[glossary#Medallion architecture]] · [[glossary#Semantic layer]]

## ทบทวนความจำ
1. คำถามสองข้อที่ใช้เลือก data model คืออะไร → ข้อมูลเปลี่ยนอย่างไร · คนใช้อย่างไร (และใครดูแล)
2. ถ้าต้องการ dashboard เร็ว ใช้ตระกูลไหน → dimensional (star) หรือ wide (OBT)
3. Data Vault แยกเป็นอะไรบ้าง → hub = รหัสธุรกิจ · link = ความสัมพันธ์ · satellite = รายละเอียดและประวัติ
4. ถ้าต้องตอบว่า "ตอนนั้นข้อมูลเป็นอย่างไร" ใช้อะไร → SCD Type 2 (valid_from, valid_to, is_current)
5. กับดักของการเลือก model คืออะไร → พยายามใช้โมเดลเดียวตอบทุกคำถาม

## เชื่อมโยง
- [[2026-11-23-data-modelling-architecture-wheel]] — วงล้อเดียวกันแต่แบ่งตามชั้น: หน้าตา ที่เก็บ ขั้นกลั่น เจ้าของ
- [[2026-12-07-data-models-to-knowledge-graphs-agentic-ai]] — ต่อจาก Data Vault ไปถึง ontology และ knowledge graph สำหรับ AI
- [[2026-11-11-medallion-gold-layer-use-case]] — Gold ต้องนิยามด้วย use case ซึ่งเป็นที่ของ star/OBT
- [[2026-11-12-context-ontology-semantic-layer]] — semantic layer ละเอียดกว่า
- [[2026-12-08-data-governance-14-capabilities-connected]] — master data และ lineage คือฐานที่โมเดลพวกนี้พึ่ง
- [[2026-12-08-context-graph-what-how-why]] — temporal modelling ของข้อมูล ใช้แนวเดียวกับการเก็บร่องรอยตามเวลา
- [[2026-12-08-ontology-modeling-anti-patterns]] — rampant classism คล้ายการทำ dimension ทุกค่าเป็นตารางใหม่ เป็นกับดักการแยกชนิดกับค่าเหมือนกัน
- [[2026-12-08-analytics-engineering-eleven-concepts]] — star schema เป็นหนึ่งในหกตระกูล data modelling
- [[2026-12-16-ontology-grows-from-data-model-narrow-waist]] — วิธีทำ data model ที่ต้องประกาศ grain และ key

## ภาคผนวก
### โครงสร้างภาพ
พื้นขาว ลายตารางจาง หัวเรื่องตัวหนาในกรอบดำ หกแถบแนวนอน ชื่อตระกูลแนวตั้งด้านซ้าย แต่ละแถบมีสามการ์ดกรอบสีของตระกูล (ฟ้าเทา · ชมพู · เขียว · ทราย · ฟ้า · ชมพู) ในการ์ดมีหัวข้อ คำอธิบาย และแผนภาพกล่องหรือตารางตัวอย่าง
### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| "18 core patterns in each" | ❌ ขัดกับภาพเอง: 6 ตระกูล × 3 แบบ = 18 ไม่ใช่ 18 ต่อตระกูล | ตรวจจากภาพ |
| ตัวสะกดในภาพ ("huv_key", "analyticstable") | ⚠️ พิมพ์ผิดในต้นฉบับ ฉบับไทยใช้ hub_key | ตรวจจากภาพ |
| ตัวอย่างข้อมูลในตาราง (Ana, Raj, Mila ฯลฯ) | ⚠️ ข้อมูลตัวอย่างของผู้เขียน | ภาพต้นฉบับ |
### แหล่งอ้างอิง
- ภาพและโพสต์ "Data Modelling Techniques" — Abhisek Sahu

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว:**
- หัว: DATA MODELLING TECHNIQUES · Six families, the 18 core patterns in each that you'll actually meet in a warehouse, and what each one looks like.
- Dimensional: Star Schema (Central fact, denormalized dimensions, faster analytics. · Date, Product, Customer, Store → Fact: Sales) · Snowflake Schema (Normalized dimensions, less redundancy, more joins. · Category → Product → Brand; Fact: Sales; Month → Date → Year) · Galaxy / Constellation (Multiple facts share conformed dimensions. · Date, Product, Store → Fact: Sales, Fact: Inventory)
- Normalized: 3NF (Every non-key attribute depends on key. · Customer → Order → Order Line → Product; Address; Category) · ER Model (Entities, attributes, relationships define database structure. · Customer –Places– Order –Line; name, email, date, total) · Inmon CIF (Normalized warehouse feeds departmental data marts. · CRM, ERP, Web → EDW (3NF) → Sales mart, Finance mart, HR mart)
- Data Vault: Hubs (Store unique business keys, never updated. · huv_key, customer_id, load_dt, rec_src · C-1001/1002/1003) · Satellites (Store descriptive attributes and complete history. · Hub: Customer; name, city Boston→Austin; segment SMB→ENT) · Links (Capture relationships between business entities flexibly. · Hub: Customer – Link: Order – Hub: Product; link_key, hub_cust_key, hub_prod_key, load_dt)
- Wide / Flat: One Big Table (OBT) (Everything pre-joined into a single wide, denormalized table. Zero joins at query time; ideal for columnar warehouses and self-serve analytics) · Activity Schema (A single time-series table of customer activities with a fixed set of columns. One model answers most funnel, retention and attribution questions · visited /pricing · signed_up · upgraded pro annual 480) · Nested / Struct-Array (Store one-to-many data inside parent rows · order_id customer order_dt items ARRAY<STRUCT> · DESK_1 qty 1 price 420 · LAMP-3 qty 2 price 60 · PAD-9 qty 1 price 15 · UNNEST (items) at query time)
- Temporal: SCD Type 1 (Overwrite values; no historical data retained. · Boston → Austin; before/after (Boston is gone) · one row per key, always current · history: none, complexity: lowest) · SCD Type 2 (Track history by adding a new row for each change, with valid_from, valid_to and is_current columns. The standard answer to "what was true at the time?" · Boston 2021-01-01→2023-05-31 N · Austin 2023-06-01→2025-02-14 N · Denver 2025-02-15→9999-12-31 Y) · SCD Type 3 (Keep the previous value in a dedicated column next to the current one. · current_city, previous_city, changed_on)
- Modern: Medallion Layers (Raw, cleaned, and business-ready data layers. · Bronze raw, as-ingested · Silver cleaned, conformed · Gold aggregated, business-ready) · Semantic / Metrics Layer (Define consistent metrics centrally for everyone. · order, customer, product → Metrics Layer: revenue = sum(amount), active_users = count_d(uid), defined once → BI tool, Notebook, API /app) · Anchor Modeling (Flexible schema with separately stored attributes. · Anchor Customer: name, email, city, segment, tie: order)

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `The choice depends on how data changes and how people use it` — เลือกตามการเปลี่ยนของข้อมูลและการใช้ของคน
2. `A dashboard, an audit trail, and an operational app ask different questions of the same data` — dashboard, audit และแอปถามข้อมูลชุดเดียวกันต่างกัน
3. `trade-offs in speed, history, flexibility, and complexity` — แลกกันระหว่างความเร็ว ประวัติ ความยืดหยุ่น ความซับซ้อน

**อ้างตรง:** "Choose the model based on query needs, source changes, and who will maintain it."
**อ้างอิง:** Abhisek Sahu · Data Modelling Techniques · ลิงก์ไม่ระบุ · เห็น 2026-12-08
