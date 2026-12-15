---
title: Modern data platform — Medallion, star schema, semantic layer, ontology, context ทำงานด้วยกันยังไง
source: โน้ตสรุปรวมจากคลัง (synthesis) — สร้างจากการถามต่อในบทสนทนา ไม่มีต้นฉบับภายนอกโดยตรง
source_date: 2026-11-12
captured: 2026-11-12
type: synthesis
tags: [#data-architecture, #medallion, #star-schema, #semantic-layer, #ontology, #context-engineering, #AI-ready-data]
related: [[2026-11-11-medallion-gold-layer-use-case]], [[2026-11-11-onelake-five-architecture-patterns]], [[2026-11-12-ai-agent-context-types]], [[2026-11-12-context-ontology-semantic-layer]], [[2026-11-12-sales-e2e-readiness-example]], [[2026-11-12-databricks-medallion-architecture-guide]], [[2026-11-17-self-service-data-platform-ai-agents]], [[2026-11-17-medallion-architecture-three-infographics]], [[2026-11-13-target-enterprise-architecture-layers]], [[2026-11-17-enterprise-context-fabric]], [[2026-11-17-gcp-lakehouse-reference-architecture]], [[2026-11-23-data-modelling-architecture-wheel]], [[2026-12-01-semantic-model-ontology-knowledge-graph]], [[2026-12-08-statistics-number-pipeline-seven-ideas]], [[2026-12-08-future-of-data-analytics]]
---

# Modern data platform — Medallion, star schema, semantic layer, ontology, context ทำงานด้วยกันยังไง

<!-- ═══ ชั้น 1: สรุปหน้าเดียว (~40 บรรทัด) ═══ -->
## สรุปหน้าเดียว

**แก่นในประโยคเดียว:** ห้าแนวคิดนี้ไม่ได้แทนกัน แต่ตอบคนละคำถาม — Medallion บอกว่าข้อมูลกลั่นมาแค่ไหน, star schema บอกว่าวางรูปยังไง, semantic layer บอกว่านับยังไง, ontology บอกว่าเกี่ยวกันยังไง และ context บอกว่าหมายถึงอะไรและเชื่อได้แค่ไหน แพลตฟอร์มที่ AI ใช้ได้จริงต้องมีครบทั้งห้า

**ภาพเปรียบ:** ครัวกลางของเชนร้านอาหาร รับวัตถุดิบเข้าโกดังตามที่ส่งมา (Bronze) ล้างหั่นให้เป็นมาตรฐาน (Silver) จัดเป็นชุดพร้อมปรุงตามเมนู (Gold) โดยจัดวางวัตถุดิบหลักไว้กลางจานและเครื่องปรุงรอบ ๆ (star schema) ใช้สูตรมาตรฐานเดียวกันทุกสาขา (semantic layer) มีผังว่าเมนูไหนใช้วัตถุดิบอะไรจาก supplier ไหน (ontology) และติดป้ายว่าเมนูนี้สำหรับใคร มีส่วนผสมที่แพ้ได้ไหม ผลิตเมื่อไหร่ (context) (ภาพเปรียบ ใช้อธิบายกลไก)

**จำ 3 ข้อ**
1. **แกนตั้ง = คุณภาพและรูปร่าง** — Bronze (ดิบ ย้อนตรวจได้) → Silver (entity สะอาด เชื่อมกัน, mask PII) → Gold (star schema ตาม business process, dimension ใช้ร่วม)
2. **ชั้นบน = สูตร** — semantic layer นิยาม metric ที่เดียว มีเจ้าของ มีสิทธิ์ แล้วให้ BI, notebook และ AI เรียกใช้ชุดเดียวกัน
3. **แกนข้าง = ความหมาย** — ontology กับ context อยู่ใน catalog ที่ทุกชั้นใช้ร่วม และ AI อ่านได้ AI ใช้เฉพาะของที่ certified

**คำช่วยจำ:** "กลั่นแค่ไหน · วางรูปยังไง · นับยังไง · เกี่ยวกันยังไง · หมายถึงอะไร"

**ภาพรวมเป็นขั้นตอน:** แหล่งข้อมูล → Bronze → Silver → Gold (star schema) → Semantic layer → BI / Notebook / AI agent · ชั้นความหมาย (context, ontology, glossary, owner, catalog, lineage) วางขนานตั้งแต่ Silver ถึง semantic layer และ AI agent อ่านจากชั้นนี้โดยตรง

**Think on Your Feet (60–90 วินาที)** — โครง: 3 ด้าน (Triangle)
> เวลาออกแบบ data platform ให้ AI ใช้ได้ ผมแบ่งเป็นสามด้านครับ
> ด้านแรกคือ **คุณภาพและรูปร่าง** ข้อมูลกลั่นจาก Bronze เป็น Silver แล้วเป็น Gold ในรูป star schema ตาม business process หัวใจจริงอยู่ที่ Silver ถ้า entity ไม่ชัด Gold ทุกชุดก็ผิดตาม
> ด้านที่สองคือ **สูตร** semantic layer นิยามตัวเลขที่เดียว เช่น รายได้สุทธิ หรือยอดเฉลี่ยต่อบิล แล้วให้ dashboard กับ AI เรียกใช้ชุดเดียวกัน AI จะได้ไม่คำนวณเองจนตัวเลขไม่ตรงกับรายงาน
> ด้านที่สามคือ **ความหมาย** ontology บอกว่าลูกค้า ออร์เดอร์ สินค้า เกี่ยวกันยังไง ส่วน context บอกว่าคำว่ายอดขายของผู้บริหารหมายถึงอะไร ข้อมูลสดแค่ไหน และใครเป็นเจ้าของ
> สรุปคือ ถ้าขาดด้านใดด้านหนึ่ง AI จะตอบได้เร็ว แต่ตอบไม่ตรงกับสิ่งที่ธุรกิจเชื่อ

**ทำพรุ่งนี้ได้เลย:** เลือก business process เดียว (เช่น การขาย) แล้วตรวจว่ามีครบไหม: entity ใน Silver · sales star ใน Gold · metric 10 ตัวพร้อมเจ้าของ · คำอธิบายใน catalog ที่ AI อ่านได้ ช่องไหนขาดคือจุดที่ต้องทำก่อน

**⚠️ ข้อควรระวัง:** โน้ตนี้เป็นการสังเคราะห์และความเห็นของผู้ช่วยจากโน้ตในคลัง ไม่ใช่มาตรฐานทางการ · ชื่อเครื่องมือเป็นตัวอย่าง และบางตัวยังเป็น preview (เช่น Databricks Metric Views)

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## คำถามที่เรื่องนี้ตอบ และทำไมสำคัญตอนนี้
- **คำถาม:** ห้าแนวคิดนี้อยู่ตรงไหนของแพลตฟอร์ม เกี่ยวกันยังไง และต้องตัดสินใจอะไรตอนออกแบบ
- **ทำไมสำคัญตอนนี้:** หลายองค์กรมี lakehouse และ BI แล้ว แต่เมื่อเริ่มให้ AI ตอบคำถามจากข้อมูล ตัวเลขไม่ตรงกับ dashboard และ AI ไม่รู้ว่าคำแต่ละคำหมายถึงอะไร ปัญหานี้มาจากการมีแค่บางชั้น (ความเห็น)

## ตารางเทียบห้าแนวคิด
| แนวคิด | ตอบคำถาม | อยู่ตรงไหน | ถ้าไม่มี |
|---|---|---|---|
| Medallion | ข้อมูลกลั่นมาแค่ไหน เชื่อได้ระดับไหน | ชั้นเก็บข้อมูล | ไม่รู้ว่าข้อมูลชุดไหนใช้ได้ ย้อนตรวจไม่ได้ |
| Star schema | ข้อมูลวางรูปยังไงให้วิเคราะห์ง่าย | รูปร่างของ Gold | ทุกคน join เอง นับซ้ำ |
| Semantic layer | ตัวเลขนับยังไง | ชั้นสูตรเหนือ Gold | แต่ละรายงานและ AI ได้ตัวเลขไม่ตรงกัน |
| Ontology | สิ่งต่าง ๆ ในธุรกิจเกี่ยวกันยังไง | ชั้นความหมาย ใช้ร่วม | AI เดา join และเส้นทางข้อมูลเอง |
| Context | หมายถึงอะไร ใช้เมื่อไหร่ ใครเป็นเจ้าของ เชื่อได้แค่ไหน | ชั้นความหมาย ใช้ร่วม | AI ใช้ความหมายผิด หรือใช้ข้อมูลที่ไม่ควรใช้ |

## หลักการสำคัญ
1. **แต่ละชั้นตอบคนละคำถาม** — มีชั้นหนึ่งแล้ว ไม่ได้แปลว่าไม่ต้องมีอีกชั้น
2. **Silver คือสินทรัพย์ที่สำคัญที่สุด** — entity ที่ไม่ชัดทำให้ทุกอย่างข้างบนผิดตาม
3. **ออกแบบ Gold ตาม business process** — ไม่ใช่ตามทีละ dashboard และใช้ dimension ร่วม
4. **สูตรอยู่ที่เดียว** — semantic layer หลักมีที่เดียว ทุกเครื่องมือและ AI เรียกใช้
5. **ความหมายต้องอยู่ในที่ที่ AI อ่านได้** — catalog ไม่ใช่ไฟล์ PowerPoint และทุกคำมีเจ้าของ
6. **AI ใช้เฉพาะของที่ certified** — ไม่เขียน SQL ตรงจาก Bronze หรือ Silver

## เฟรมเวิร์ก — รายละเอียดทีละชั้น (ตัวอย่าง: เชนค้าปลีกไทย ข้อมูล POS, เว็บ, marketplace, SAP)

### 1. Medallion — คุณภาพเพิ่มขึ้นทีละชั้น
| ชั้น | ทำอะไร | เหตุผล / ข้อพิจารณา |
|---|---|---|
| Bronze | เก็บใบเสร็จ POS เป็น JSON ตามต้นทาง, SAP extract ตามรูปเดิม + เวลาดึง, ระบบต้นทาง, batch ID | ประมวลผลใหม่ได้เมื่อ logic ผิด, ตอบ audit ได้ |
| Silver | dedupe, timezone, รหัสสาขาเดียว, รวมตัวตนลูกค้าข้ามช่องทาง (master data), ตรวจคุณภาพ, tokenize/mask PII | ผลลัพธ์คือ entity: ลูกค้า, ออร์เดอร์, รายการ, สินค้า, สาขา, การคืน |
| Gold | จัดตามการใช้งาน ส่วนใหญ่เป็น star schema | ใช้ได้ทันทีโดยทีมรายงาน การเงิน และ AI |

ข้อพิจารณา: ชั้นที่แค่ copy ต่อคือต้นทุนเปล่า (บางชั้นทำเป็น view ได้) · ความสดกำหนดรายชั้น (Bronze streaming, Silver 15 นาที, Gold การเงินรายวัน) · เจ้าของรายชั้น (platform ดูแล Bronze, domain ดูแล Silver/Gold ของตัวเอง)

### 2. Star schema — รูปร่างของ Gold
```
                 dim_date
                    |
dim_customer — fact_sales — dim_product
                    |
           dim_store / dim_channel
```
- **Grain** ประกาศก่อนอย่างอื่น: หนึ่งแถว = สินค้าหนึ่งรายการในใบเสร็จ
- **Fact** = ตัวเลขที่บวกกันได้ (จำนวนชิ้น, ราคาก่อนส่วนลด, ส่วนลด, ต้นทุน) · **Dimension** = บริบทที่ใช้กรองและจัดกลุ่ม
- **Conformed dimension:** ทุก fact ใช้ dim_product และ dim_date ตัวเดียวกัน ยอดขายกับสต็อกจึงเทียบกันได้
- **SCD Type 2:** เก็บประวัติระดับสมาชิก เพื่อนับยอดตามระดับ ณ วันที่ซื้อ

| ประเภท fact | ตัวอย่าง | ตอบ |
|---|---|---|
| Transaction | ทุกรายการขาย | ขายอะไรไปเท่าไหร่ |
| Periodic snapshot | สต็อกปลายวันรายสาขา | ณ วันนี้มีเท่าไหร่ |
| Accumulating snapshot | ออร์เดอร์ สั่ง → จ่าย → ส่ง → ถึง | แต่ละขั้นใช้เวลาเท่าไหร่ |

ข้อพิจารณา: ตาม business process ไม่ใช่ตาม dashboard · ตารางกว้างตารางเดียว (one big table) เหมาะกับ ML บางงาน แต่ star schema เหมาะกับ BI และ semantic layer มากกว่า · Gold แยกตามผู้ใช้ได้ (การเงินรายวันกระทบยอด SAP, การตลาดระดับรายการ) แต่ใช้ dimension ร่วม

### 3. Semantic layer — นิยามตัวเลขที่เดียว
```yaml
source: gold.fact_sales
dimensions: สาขา, ช่องทาง, หมวดสินค้า, เดือน (ปฏิทินการเงิน)
measures:
  gross_sales = sum(ราคาก่อนส่วนลด × จำนวน)
  net_revenue = sum(ยอดหลังส่วนลด) − ยอดคืนสินค้า, ไม่รวม VAT
  orders      = count(distinct order_id)
  aov         = net_revenue / orders
```
ต้องมีครบ: measure ที่มีนิยามและเจ้าของ · dimension และลำดับชั้น (ภาค → จังหวัด → สาขา) · row-level security · ปฏิทินการเงิน

| ที่อยู่ของ semantic layer | ตัวอย่าง | เหมาะเมื่อ |
|---|---|---|
| ใน lakehouse | Databricks Metric Views, Snowflake semantic views | หลายเครื่องมือและ AI ใช้ข้อมูลชุดเดียวกัน |
| ในชั้น transform | dbt Semantic Layer | ทีมใช้ dbt เป็นแกน |
| ใน BI | Power BI semantic model | ใช้ Power BI แทบทั้งองค์กร |

ข้อพิจารณา: เลือกที่อยู่หลักที่เดียว ถ้ามีสองที่ต้องมีวิธีทำให้ตรงกัน (OSI ยังใหม่) · ให้ AI เรียก metric ไม่ใช่เขียน SQL คำนวณเอง · ตัวอย่างความเสียหาย: AOV ไม่ตรงใน dashboard ตัวอย่างของโน้ต Gold layer

### 4. Ontology — แผนที่ความสัมพันธ์ของธุรกิจ
```
ลูกค้า —สั่ง→ ออร์เดอร์ —มี→ รายการสินค้า —คือ→ สินค้า —อยู่ใน→ หมวด
  |                  |                                  |
เป็นสมาชิกระดับ    ขายผ่าน→ ช่องทาง / สาขา          มาจาก→ supplier
                     |
            ได้รับ→ โปรโมชัน      ถูกคืน→ การคืนสินค้า
```
ให้สิ่งที่ star schema ไม่มี: ความสัมพันธ์ที่มีชื่อและทิศทาง · คำพ้อง (สมาชิก = member = ลูกค้า) · กฎธุรกิจ (การคืนต้องอ้างถึงออร์เดอร์เดิม) · ความเชื่อมโยงข้าม domain (ขาย ↔ สต็อก ↔ supplier ↔ การเงิน)

ข้อพิจารณา: เริ่ม 5–10 แนวคิดของ domain หลัก · ผูกกับ entity ใน Silver · ช่วงแรกไม่จำเป็นต้องมี graph database

### 5. Context — ความหมาย การใช้งาน และความน่าเชื่อถือ
| ประเภท | ตัวอย่าง |
|---|---|
| ความหมายตามบริบท | "ยอดขาย" ของ CEO = net_revenue, ของการตลาด = gross_sales |
| ความหมายตาม domain | Revenue ของค้าปลีก ≠ SaaS |
| เวลา | ปีการเงินเริ่มเดือนไหน, เดือนล่าสุดปิดยอดหรือยัง |
| ความน่าเชื่อถือ | certified ไหม, สดเมื่อไหร่, ผ่านคุณภาพไหม |
| เจ้าของและสายที่มา | owner, lineage |
| การจัดชั้นและนโยบาย | มี PII ไหม, ใครใช้ได้, ห้ามใช้ทำอะไร (PDPA) |
| ข้อควรรู้ | ข้อมูลสาขาเปิดใหม่ก่อนเดือน X ไม่ครบ |

เก็บใน data catalog (Unity Catalog, Microsoft Purview, OneLake catalog): glossary, คำอธิบาย, ป้าย certified, lineage, owner · ข้อพิจารณา: AI ต้องอ่านได้ · ป้าย certified เป็นตัวกรองของ agent · context ที่ไม่มีเจ้าของจะเก่าเร็ว

### คำถามเดียวผ่านทุกชั้น
"ยอดขายสาขาภาคเหนือเดือนนี้เทียบปีก่อนเป็นยังไง" (ถามโดยผู้บริหาร)
1. **Context:** ยอดขาย = net_revenue, เดือน = ปฏิทินการเงิน, เดือนนี้ยังไม่ปิดยอด ต้องแจ้งผู้ถาม
2. **Ontology:** สาขา → อยู่ใน → ภาค จึงกรองด้วยภาคเหนือ
3. **Semantic layer:** เรียก net_revenue ตาม ภาค × เดือน พร้อมตรวจสิทธิ์ผู้ถาม
4. **Gold:** คำนวณจาก fact_sales + dim_store + dim_date
5. **Silver / Bronze:** lineage ย้อนถึงใบเสร็จต้นทางได้เมื่อมีคนถามว่าตัวเลขมาจากไหน

## วิเคราะห์ 5 มุม
### Business
- ตัวเลขชุดเดียวทั้งองค์กร ทั้งคนและ AI
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: ผู้บริหารเชื่อคำตอบจาก AI เท่ากับ dashboard

### Process
- metric และคำใน glossary ใหม่ต้องผ่านเจ้าของ, Gold ใหม่ต้องตรวจว่า model เดิมรองรับไม่ได้จริง
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: จำนวน Gold และสูตรที่ซ้ำกันลดลง

### People
- platform team ดูแลโครงสร้างและกติกา, domain เป็นเจ้าของข้อมูลและ metric, การเงินเป็นเจ้าของนิยามรายได้
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: เลิกถามว่าตัวเลขของใครถูก

### Technology
- lakehouse + catalog + semantic layer หลักที่เดียว + สิทธิ์ที่ไหลตามข้อมูล
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: เปลี่ยนเครื่องมือ BI หรือเพิ่ม AI ได้โดยไม่ต้องนิยามใหม่

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Conformed dimension | dimension ตัวเดียวที่ fact หลายตารางใช้ร่วมกัน | ไม้บรรทัดอันเดียวที่ทุกแผนกใช้วัด | ทำให้ข้อมูลข้าม process เทียบกันได้ | dim_product ใช้ทั้ง fact_sales และ fact_inventory | แต่ละ mart สร้าง dim_product ของตัวเอง |
| Fact table types | Transaction / Periodic snapshot / Accumulating snapshot | บันทึกทุกครั้ง / ถ่ายรูปทุกวัน / ติดตามทีละขั้น | เลือกให้ตรงกับคำถามธุรกิจ | ขาย / สต็อกปลายวัน / ออร์เดอร์ถึงมือ | ใช้ transaction ตอบคำถามแบบ snapshot จนคำนวณหนัก |
| Data catalog / Lineage | ที่รวมคำอธิบาย เจ้าของ ป้าย และเส้นทางที่มาของข้อมูล | สารบัญ + ประวัติว่าของชิ้นนี้มาจากไหน | หาข้อมูลเจอ เชื่อได้ ตอบ audit ได้ | Unity Catalog, Purview, OneLake catalog | มีเครื่องมือแต่ไม่มีใครกรอกและดูแล |
| Certified dataset | ข้อมูลหรือ metric ที่เจ้าของรับรองว่าใช้ได้ | ตราผ่านการตรวจ | แยกของที่เชื่อได้ออกจากของทดลอง | Gold ที่ AI agent ใช้ได้ | ติดป้ายแล้วไม่มีรอบทบทวน |

คำที่มีแล้ว: [[glossary#Medallion architecture]] · [[glossary#Gold layer]] · [[glossary#Grain]] · [[glossary#Star schema (Fact / Dimension)]] · [[glossary#Slowly Changing Dimension (SCD)]] · [[glossary#Semantic layer]] · [[glossary#Metric view (Databricks)]] · [[glossary#Semantic model]] · [[glossary#Ontology]] · [[glossary#Context engineering]] · [[glossary#Open Semantic Interchange (OSI)]] · [[glossary#Data mesh]]

## ต้องใช้ AI ร่วมด้วยไหม
- **คำตอบสั้น:** โน้ตนี้คือการเตรียมฐานให้ AI ใช้ได้ AI ช่วยงานเอกสารและตรวจความไม่ตรงกันได้ แต่นิยามและการรับรองเป็นของคน (ความเห็น)

| งาน | AI ช่วยได้ไหม | เงื่อนไข |
|---|---|---|
| ร่างคำอธิบายตาราง คอลัมน์ และ glossary | ช่วยได้ | เจ้าของ domain รับรอง |
| หาสูตร metric ที่ซ้ำกันใน SQL และ dashboard | ช่วยได้ | ต้องเข้าถึงโค้ดที่มีอยู่ |
| เสนอ star schema และ ontology จาก Silver | ช่วยร่างได้ | grain, SCD และนิยามตัดสินโดยคน |
| ตอบคำถามธุรกิจ | ได้ผลเมื่อใช้ semantic layer + catalog ที่ certified | ห้ามเขียน SQL ตรงจาก Bronze/Silver |

## มุมวิพากษ์
- **ต้นทุนและความช้าในการเริ่ม:** ทำครบห้าชั้นใช้เวลา องค์กรที่ต้องการผลเร็วอาจเริ่มด้วย Gold + semantic layer ของ process เดียวก่อน แล้วค่อยเติม ontology และ context
- **ความเสี่ยงที่จะกลายเป็นงานเอกสาร:** glossary และ ontology ที่ไม่มีคนดูแลจะล้าสมัยและทำให้ AI ใช้ความหมายเก่า
- **ไม่มีคำตอบเดียวเรื่องที่อยู่ของ semantic layer:** ขึ้นกับเครื่องมือที่องค์กรใช้อยู่ และมาตรฐานกลางยังไม่นิ่ง
- **โน้ตนี้เป็นการสังเคราะห์:** ตัวอย่างและโครงสร้างเป็นความเห็นจากการรวมโน้ตในคลัง ไม่ได้มาจากกรณีศึกษาจริงที่วัดผลแล้ว

## นำไปใช้
### จากหลักการสู่การปฏิบัติ
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง | ตัวชี้วัด (baseline) |
|---|---|---|---|
| เลือก business process แรกและทำครบห้าชั้นสำหรับ process นั้น | หัวหน้า data platform + เจ้าของ process | ขอบเขตบานปลาย · ไม่ทำ = แต่ละชั้นทำไม่ครบทุก process | process ที่มีครบห้าชั้น |
| กำหนดที่อยู่หลักของ semantic layer | Data architect + EA | สองที่ขัดกัน · ไม่ทำ = สูตรกระจาย | จำนวนสูตรต่อ metric (เป้า 1) |
| บังคับ owner + คำอธิบาย + certified ก่อนให้ AI ใช้ | Data governance lead | AI ใช้ข้อมูลได้น้อยลงช่วงแรก · ไม่ทำ = AI ใช้ข้อมูลที่ไม่ควรใช้ | % ตารางและ metric ที่มี owner และคำอธิบาย |
| mask PII ที่ Silver และคุมสิทธิ์ที่ semantic layer | CISO + DPO | ใช้งานยากขึ้น · ไม่ทำ = ข้อมูลส่วนบุคคลรั่วผ่าน AI | จำนวนตาราง Gold ที่มี PII ดิบ |

**ข้อพิจารณาระดับแพลตฟอร์ม**
| เรื่อง | คำแนะนำ |
|---|---|
| จุดเริ่ม | การขาย: Silver entity → sales star → metric 10 ตัว → glossary ของ 10 ตัวนั้น |
| Security / PDPA | mask PII ที่ Silver, RLS ที่ semantic layer, context บอกว่าห้ามใช้กับ AI ตรงไหน |
| ต้นทุน | ลด copy ด้วย view หรือ shortcut, aggregate เท่าที่จำเป็น |
| AI readiness | AI ใช้ semantic layer + catalog ที่ certified เท่านั้น |
| วัดผล | สูตรต่อ metric, % คำตอบ AI ตรงกับ dashboard, % ตารางที่มี owner |

**Anti-pattern ที่เจอบ่อย**
- ครบ 3 ชั้นแต่ไม่มีใครบอกได้ว่าแต่ละชั้นมีหน้าที่อะไร
- Gold ใหม่ทุก dashboard จนสูตรเดียวอยู่สิบที่
- semantic layer อยู่ใน BI แต่ AI คำนวณเองจากตาราง
- ทำ ontology ทั้งองค์กรก่อนมี use case
- glossary อยู่ในไฟล์ Word ที่ AI อ่านไม่ได้และไม่มีใครอัปเดต

**คำถามสำหรับที่ประชุม (รีวิว data platform ของลูกค้า)**
1. Silver มี entity ลูกค้าที่รวมข้ามช่องทางแล้วหรือยัง
2. metric "รายได้" มีกี่สูตรในองค์กร และอยู่ที่ไหนบ้าง
3. ถ้า AI ตอบตัวเลขไม่ตรงกับ dashboard จะไล่หาสาเหตุยังไง
4. ใครรับรองว่าข้อมูลชุดไหน AI ใช้ได้

## เล่าต่อ
**คำถามที่คนฟังอาจถาม + แนวตอบ**
- ถาม (เข้าใจ): star schema กับ ontology ต่างกันยังไง → ตอบ: star schema คือรูปร่างทางกายภาพที่ทำให้วิเคราะห์เร็ว ontology คือแผนที่แนวคิดของธุรกิจทั้งหมดที่ใช้ข้าม domain และให้ AI รู้เส้นทาง
- ถาม (ท้าทาย): มี semantic layer แล้ว ทำไมต้องมี context อีก → ตอบ: semantic layer บอกว่านับยังไง แต่ไม่บอกว่าผู้ถามหมายถึง metric ไหน ข้อมูลสดแค่ไหน หรือใช้กับงานนี้ได้ไหม
- ถาม (ท้าทาย): ทำครบห้าชั้นไม่ช้าไปเหรอ → ตอบ: ช้าถ้าทำทั้งองค์กรพร้อมกัน จึงเริ่มจาก process เดียวให้ครบห้าชั้นก่อน แล้วค่อยขยาย
- ถาม (เริ่มยังไง): ถ้ามีแค่ data warehouse เก่า เริ่มตรงไหน → ตอบ: เริ่มที่ metric หลัก 10 ตัว ตั้งเจ้าของและนิยามที่เดียว เพราะได้ผลกับทั้ง dashboard และ AI ทันที แล้วค่อยปรับชั้นข้อมูลข้างล่าง

## ทบทวนความจำ
ทบทวนวันที่ 1, 3, 7, 30 — ปิดคำตอบแล้วลองตอบเอง (คำถามชุดนี้ถูกคัดลอกไปที่ [[review]] ด้วย)
1. ถาม: ห้าแนวคิดตอบคำถามอะไรตามลำดับ → ตอบ: Medallion = กลั่นแค่ไหน · Star schema = วางรูปยังไง · Semantic layer = นับยังไง · Ontology = เกี่ยวกันยังไง · Context = หมายถึงอะไรและเชื่อได้แค่ไหน
2. ถาม: ทำไม Silver สำคัญที่สุด → ตอบ: เป็นที่สร้าง entity สะอาดและรวมตัวตนลูกค้าข้ามช่องทาง ถ้าผิด Gold ทุกชุดผิดตาม
3. ถาม: conformed dimension คืออะไร → ตอบ: dimension ตัวเดียวที่ fact หลายตารางใช้ร่วม ทำให้ข้อมูลข้าม process เทียบกันได้
4. ถาม: ทำไมให้ AI เรียก metric จาก semantic layer → ตอบ: ให้คำตอบตรงกับ dashboard และไม่คำนวณสูตรเองจนตัวเลขต่างกัน
5. ถาม: context ประเภทไหนที่ semantic layer ไม่มี → ตอบ: ผู้ถามหมายถึง metric ไหน, ความสด, การปิดยอด, เจ้าของ, lineage, PII และนโยบายการใช้

## เชื่อมโยง
- [[2026-11-11-medallion-gold-layer-use-case]] — รายละเอียดว่า Gold ต้องนิยามด้วย use case และกับดักของการทำ Gold ทีละ dashboard
- [[2026-11-11-onelake-five-architecture-patterns]] — medallion เป็น pattern ② และ data mesh ให้ domain เป็นเจ้าของ Silver/Gold/metric
- [[2026-11-12-ai-agent-context-types]] — ชั้นความหมายในโน้ตนี้คือ external context ของ agent และต้องใช้หลักสิทธิ์น้อยที่สุด
- [[2026-11-12-context-ontology-semantic-layer]] — ต้นทางของสามชั้นความหมายและตัวอย่าง Databricks Metric Views
- **[[2026-11-12-sales-e2e-readiness-example]]:** ตัวอย่างที่รันได้ของห้าชั้น สำหรับ process การขาย พร้อมตัวตรวจความพร้อม
- **[[2026-11-12-databricks-medallion-architecture-guide]]:** รายละเอียดแกนตั้ง Bronze/Silver/Gold ตามคู่มือ Databricks
- [[2026-11-17-self-service-data-platform-ai-agents]] — สองภาพ reference ที่วางห้าคำถามนี้ในชั้น platform และเพิ่มชั้น agent
- [[2026-11-17-medallion-architecture-three-infographics]] — medallion ตอบแค่ "กลั่นแค่ไหน" ยังต้องมี semantic layer และ context
- [[2026-11-13-target-enterprise-architecture-layers]] — ชั้น Data & AI ในภาพ ขยายเป็น medallion, semantic layer, ontology, context
- [[2026-11-17-enterprise-context-fabric]] — ห้าคำถามของ data platform เป็นฐานข้อมูลที่ context fabric ต่อยอด
- [[2026-11-17-gcp-lakehouse-reference-architecture]] — หลัก "แต่ละชั้นต้องมีหน้าที่" ตรงกับ key takeaway ของบทความนี้
- [[2026-11-23-data-modelling-architecture-wheel]] — data platform ห้าชั้นเติมสิ่งที่วงล้อขาด คือ semantic layer และความหมายของข้อมูล
- [[2026-12-01-semantic-model-ontology-knowledge-graph]] — ชั้นความหมายในแพลตฟอร์มข้อมูล
- [[2026-12-08-statistics-number-pipeline-seven-ideas]] — ชั้น "นับยังไง" (semantic layer) คือขั้นที่ 2 ของ number pipeline ที่ควรตั้ง median และ n เป็นค่าเริ่มต้น
- [[2026-12-08-future-of-data-analytics]] — ชั้น "นับยังไง" คือ semantic layer ที่ผู้พูดบอกว่าเป็นงานที่มีค่าขึ้น

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->
## ภาคผนวก
### แหล่งที่มาของโน้ตนี้
โน้ตสรุปนี้รวมจากการอธิบายต่อในบทสนทนา (12 พ.ย. 2026) โดยใช้โน้ตสี่เรื่องในส่วนเชื่อมโยงเป็นฐาน ไม่มีภาพหรือข้อความต้นฉบับภายนอกโดยตรง

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| Kimball: ออกแบบ dimensional model เริ่มจาก business process → grain → dimensions → facts | ✅ ยืนยัน (ตรวจในโน้ต Gold layer) | ต้นทาง: [Kimball Group](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/four-4-step-design-process/) |
| Power BI แนะนำ star schema สำหรับ semantic model | ✅ ยืนยัน (ตรวจในโน้ต Gold layer) | ต้นทาง: [Microsoft Learn — star schema](https://learn.microsoft.com/power-bi/guidance/star-schema) |
| Gold ใน Databricks = consumption-ready, project-specific | ✅ ยืนยัน (ตรวจในโน้ต Gold layer) | ต้นทาง: [Databricks glossary](https://www.databricks.com/glossary/medallion-architecture) |
| Databricks Metric Views: YAML ใน Unity Catalog, Public Preview | ✅ ยืนยัน (ตรวจในโน้ต semantic layer) | ต้นทาง: [Databricks docs](https://docs.databricks.com/aws/en/metric-views) |
| OSI: ข้อกำหนดเปิดแลกเปลี่ยนนิยาม semantic (ก.ย. 2025) | ✅ ยืนยันจากสื่อ (ตรวจในโน้ต semantic layer) | สื่อ: [SiliconANGLE](https://siliconangle.com/?p=712261) |
| ประเภท fact table สามแบบ และ conformed dimension | ⚠️ แนวคิด Kimball ที่รู้จักทั่วไป ไม่ได้เปิดแหล่งตรวจในรอบนี้ | — |
| Snowflake semantic views, Microsoft Purview, OneLake catalog เป็นตัวอย่างเครื่องมือ | ⚠️ ยังไม่ได้ตรวจสถานะล่าสุด | — |
