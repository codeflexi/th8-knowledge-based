---
title: Modern data stack ผ่านออร์เดอร์เดียว — เกิด · ย้าย · เก็บ · แปลง · ใช้ และมีคนคุมจังหวะ
source: Modern data engineering stack, one order's journey — AI Coach John (ProITBridge) — โพสต์ LinkedIn (ภาพ + ข้อความ)
source_date: unknown
captured: 2026-12-04
type: infographic
tags: [#data-engineering, #medallion, #data-pipeline, #orchestration]
related: [[2026-11-17-medallion-architecture-three-infographics]], [[2026-11-12-databricks-medallion-architecture-guide]], [[2026-11-23-data-modelling-architecture-wheel]], [[2026-12-08-six-data-pipeline-types]], [[2026-12-08-analytics-engineering-eleven-concepts]], [[2026-12-13-ai-driven-adaptive-backfill]], [[2026-12-13-data-engineering-on-aws-core-services]]
---

# Modern data stack ผ่านออร์เดอร์เดียว — เกิด · ย้าย · เก็บ · แปลง · ใช้ และมีคนคุมจังหวะ

**Infographic:** [2026-12-04-data-stack-order-infographic.html](../assets/2026-12-04-data-stack-order-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-04-data-stack-order-infographic.html)

**Infographic:** [2026-12-04-data-stack-order-replica.html](../assets/2026-12-04-data-stack-order-replica.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-04-data-stack-order-replica.html)

> **คำถามที่เรื่องนี้ตอบ:** ออร์เดอร์หนึ่งรายการในแอป เดินทางยังไงจนกลายเป็นตัวเลขบน dashboard และข้อมูลป้อนโมเดล AI

## เข้าใจใน 2 นาที
ลูกค้าสั่งของ 890 บาทผ่านแอปร้านค้าออนไลน์ ออร์เดอร์อยู่ในฐานข้อมูลของแอป ข้อมูลการจ่ายเงินอยู่ในระบบ payment ส่วนการคลิกดูสินค้าอยู่ใน event log เช้าวันรุ่งขึ้นผู้จัดการถามว่า "เมื่อวานขายได้เท่าไร" ตัวเลขนั้นต้องผ่านหลายระบบกว่าจะขึ้นจอ (ตัวอย่างสมมติ ภาพต้นฉบับใช้ออร์เดอร์ $89 ที่มุมไบ)

แก่นของภาพคือ **ข้อมูลเดินห้าขั้น เกิด → ย้าย → เก็บ → แปลง → ใช้ และมีขั้นที่หกคอยคุมจังหวะทั้งสาย** เหมือนครัวร้านอาหาร วัตถุดิบมาจากหลายซัพพลายเออร์ (sources) ส่งเข้าครัวเป็นรอบหรือส่งด่วน (ingest) เก็บในห้องเย็นแยกชั้นดิบ/ล้างแล้ว/พร้อมปรุง (store) เชฟปรุงตามสูตร (transform) แล้วเสิร์ฟ (serve) โดยมีหัวหน้าครัวคุมลำดับและเวลา (orchestrate) เครื่องมือเปลี่ยนได้ แต่หน้าที่แต่ละขั้นไม่เปลี่ยน

### 3 เรื่องที่ต้องจำ
1. **ย้ายเป็นรอบหรือทันที ขึ้นกับว่าต้องรู้เร็วแค่ไหน** — batch (ย้ายตามรอบเวลา เช่นทุกชั่วโมง) ถูกและง่าย streaming (ส่งต่อทันทีที่เกิด event) เร็วแต่ดูแลยากกว่า · *ในฉากของเรา:* ยอดขายรายวันใช้ batch ได้ แต่การจับบัตรโกงตอนจ่ายต้องใช้ streaming
2. **เก็บสามชั้น ดิบ → ล้าง → พร้อมใช้** — Bronze เก็บแบบที่มา Silver ล้างและตรวจแล้ว Gold เป็นตารางธุรกิจ แล้ว transform ด้วย SQL ที่มีเทสต์ทุกขั้น · *ในฉากของเรา:* `raw_orders` → `stg_orders` (มีเทสต์) → `fct_daily_revenue` ตัวเลขยอดขายเมื่อวานมาจากตารางสุดท้ายนี้
3. **ปลายทางมีสองกลุ่ม คนกับ AI และต้องมีคนคุมเวลา** — Gold ป้อนทั้ง BI dashboard และ feature table / vector index ของ ML โดยมี orchestrator (ตัวจัดลำดับงาน) รันตามเวลาและลองใหม่เมื่อพัง · *ในฉากของเรา:* ตีสองดึงข้อมูล ตีสองยี่สิบสร้างตาราง ถ้าพังให้ลองใหม่ ตีสองสี่สิบรีเฟรช dashboard ก่อนผู้จัดการตื่น

**คำช่วยจำ:** รอบหรือทันที · ดิบ-ล้าง-พร้อม · คนกับ AI มีนาฬิกาคุม

### ระวัง
- ชื่อเครื่องมือในภาพ (Fivetran, Kafka, Snowflake, dbt, Airflow ฯลฯ) เป็นตัวอย่าง ผู้เขียนเองบอกว่าไม่ใช่ทางเลือกเดียว ตัวเลขและลำดับเวลาก็เป็นตัวอย่าง
- ภาพวาด orchestrate เป็นขั้นที่ 5 แต่จริง ๆ มันครอบทุกขั้น ไม่ได้อยู่ต่อจาก transform

### เล่าต่อใน 1 นาที
> dashboard ไม่ได้เริ่มที่กราฟ ลองนึกถึงออร์เดอร์ 890 บาทในแอป มันเกิดในฐานข้อมูลแอป แล้วถูกย้ายเข้าที่กลาง จะย้ายเป็นรอบหรือทันทีขึ้นกับว่าต้องรู้เร็วแค่ไหน พอเข้ามาแล้วเก็บสามชั้น ดิบ ล้างแล้ว และพร้อมใช้ SQL ที่มีเทสต์แปลงมันจนเป็นยอดขายรายวัน สุดท้ายตารางนั้นป้อนทั้ง dashboard ของผู้จัดการและโมเดล AI ทั้งหมดนี้มีตัวจัดลำดับงานคอยรันตามเวลาและลองใหม่ถ้าพัง เครื่องมือเปลี่ยนได้ แต่ห้าหน้าที่นี้ต้องมีครบ

### ทำพรุ่งนี้
Data lead เลือกตัวเลขหนึ่งตัวบน dashboard แล้วไล่ย้อนว่ามันผ่านหกขั้นด้วยเครื่องมืออะไร ขั้นไหนไม่มีเจ้าของ

---

## เจาะลึก
### โครงของต้นฉบับ
ออร์เดอร์ #2048 → 1 Sources (event logs · app DB · SaaS) → 2 Ingest (Batch ELT ทุกชั่วโมง / Streaming real time) → Data lake (JSON · CSV · parquet) → 3 Store (Bronze · Silver · Gold ใน lakehouse/warehouse) → 4 Transform (dbt) → 6 Serve (BI · ML/AI) · 5 Orchestrate อยู่บนสุด คุมทั้งสาย · ป้ายเต็มดูถ้อยคำจากต้นฉบับ

| ขั้น | หน้าที่ | เครื่องมือในภาพ |
|---|---|---|
| Sources | ที่ข้อมูลเกิด | event logs · app DB · Stripe · Salesforce |
| Ingest | ย้ายเข้าที่เดียว | Fivetran · Airbyte (batch) · Kafka (stream) |
| Store | lake เก็บไฟล์ warehouse เก็บตาราง | Snowflake · Databricks · BigQuery |
| Transform | ล้าง ทดสอบ รวม | dbt |
| Serve | ตอบคนและ AI | Looker · Power BI · Tableau · feature table · Redis vector index |
| Orchestrate | รันตามเวลา ลองใหม่ | Airflow · Dagster |

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| choice depends on how quickly data is needed | ตัดสินที่ความสดที่ธุรกิจต้องการ ไม่ใช่ที่ความเท่ของ streaming **(ความเห็น)** |
| SQL models clean, test and add up | เทสต์คือสิ่งที่ทำให้ Gold เชื่อได้ ไม่ใช่แค่การแปลง |
| Serve: answers for people and AI | Gold ชั้นเดียวป้อนได้ทั้ง BI และ ML ลดการคำนวณซ้ำคนละที่ **(อนุมาน)** |
| Orchestrate all of it | pipeline ที่ไม่มีใครคุมเวลา คือ dashboard ที่ตัวเลขเก่าโดยไม่มีใครรู้ |

### มุมวิพากษ์
- ภาพไม่พูดถึง data quality monitoring, lineage และ governance ซึ่งองค์กรต้องมีเมื่อหลายทีมใช้ตารางเดียวกัน
- streaming ไปลง lake แล้วค่อยเข้า Bronze ตามภาพ ทำให้ "real time" จริง ๆ หายไปที่ปลายทาง BI ถ้าต้องการเร็วจริงต้องมีทางลัด
- องค์กรไทยหลายแห่งยังมี ETL เดิมบน on-premise การย้ายมา ELT ต้องคิดต้นทุนและทักษะทีม **(ความเห็น)**

### นำไปใช้
- Data lead · ตัดสินว่าตารางไหนต้อง streaming ตารางไหน batch พอ · วัดความสดที่ผู้ใช้ต้องการจริง (ต้องวัดก่อน)
- Analytics engineer · เขียนเทสต์ให้ทุกโมเดล Silver/Gold · วัดสัดส่วนโมเดลที่มีเทสต์ (baseline = ตอนนี้)
- Platform owner · ตั้ง orchestrator ให้แจ้งเตือนเมื่อพัง · วัดจำนวนครั้งที่ dashboard ตัวเลขเก่า (ต้องวัดก่อน)

### คนฟังอาจถาม
- **"ELT ต่างจาก ETL ยังไง"** — ELT โหลดเข้าก่อนแล้วค่อยแปลงในคลัง ETL แปลงก่อนโหลด ภาพนี้ใช้ ELT
- **"lake กับ warehouse ต้องมีทั้งสองไหม"** — lakehouse รวมสองอย่างไว้ที่เดียว ภาพวาดให้ lake เก็บไฟล์แล้วส่งต่อเข้า Bronze
- **"เริ่มจากตรงไหน"** — ไล่ย้อนตัวเลขสำคัญหนึ่งตัวก่อน แล้วดูว่าขั้นไหนไม่มีเทสต์หรือไม่มีคนคุมเวลา

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Batch ingestion | ย้ายข้อมูลเป็นรอบตามเวลา | ส่งของเป็นเที่ยว | ถูก ง่าย แต่ไม่สด | ดึงออร์เดอร์ทุกชั่วโมง | ใช้กับงานที่ต้องตัดสินทันที |
| Streaming ingestion | ส่งต่อทุก event ทันทีที่เกิด | ส่งด่วนทีละชิ้น | เห็นเหตุการณ์แทบทันที | Kafka ส่งการจ่ายเงิน | ทำทุกตารางเป็น stream จนดูแลไม่ไหว |
| Data orchestration | จัดลำดับ ตั้งเวลา ลองใหม่ และติดตามงานใน pipeline | หัวหน้าครัวคุมคิว | ตัวเลขมาทันเวลาและรู้เมื่อพัง | Airflow รันตีสอง | คิดว่าเป็นขั้นสุดท้าย ทั้งที่ครอบทุกขั้น |
| Fact table | ตารางเก็บเหตุการณ์ที่นับได้ | สมุดบัญชียอด | แหล่งตัวเลข KPI | fct_daily_revenue | รวมหลายระดับรายละเอียดในตารางเดียว |
| Data test (dbt) | กฎตรวจข้อมูลที่รันทุกครั้งที่สร้างตาราง | ตรวจรับของก่อนเข้าครัว | กันตัวเลขผิดก่อนถึงผู้บริหาร | ห้าม order_id ซ้ำ | มีเทสต์แต่ไม่มีใครดูผล |
**คำที่มีอยู่แล้ว:** [[glossary#Medallion architecture]] — Bronze/Silver/Gold ในขั้น store · [[glossary#ELT]] — แบบที่ภาพใช้ · [[glossary#dbt]] — เครื่องมือ transform · [[glossary#Feature store]] — ปลายทาง ML · [[glossary#Lakehouse]] — ที่เก็บกลาง

## ทบทวนความจำ
1. ห้าขั้นที่ข้อมูลเดินคืออะไร และขั้นที่หกทำอะไร → sources · ingest · store · transform · serve และ orchestrate คุมเวลาทั้งสาย
2. เลือก batch หรือ streaming ด้วยเกณฑ์อะไร → ข้อมูลต้องพร้อมใช้เร็วแค่ไหน
3. สามชั้นใน store คืออะไร → Bronze ดิบ · Silver ล้างและตรวจ · Gold พร้อมใช้
4. Serve ป้อนใครบ้าง → คน (BI dashboard) และ AI (feature table, vector index)
5. กับดัก: เครื่องมือในภาพคือคำตอบเดียวไหม → ไม่ใช่ เป็นตัวอย่าง หน้าที่สำคัญกว่าชื่อเครื่องมือ

## เชื่อมโยง
- [[2026-11-17-medallion-architecture-three-infographics]] — ขยายชั้น Bronze/Silver/Gold ที่ภาพนี้วาดสั้น ๆ พร้อมความผิดพลาดที่พบบ่อย
- [[2026-11-12-databricks-medallion-architecture-guide]] — กติกาแต่ละชั้นแบบละเอียด เช่นห้ามดึงจาก Bronze ตรง
- [[2026-11-23-data-modelling-architecture-wheel]] — fct_daily_revenue ใน Gold คือ star schema ในวงล้อนั้น
- [[2026-12-08-six-data-pipeline-types]] — ตามคำสั่งซื้อเดียวผ่านทั้ง data stack ภาพนี้ขยายช่วง "ท่อ" ว่ามีหกแบบ
- [[2026-12-08-analytics-engineering-eleven-concepts]] — data stack ทั้งสายผ่านหนึ่งออร์เดอร์ รวม orchestration
- [[2026-12-13-ai-driven-adaptive-backfill]] — orchestration และ data stack
- [[2026-12-13-data-engineering-on-aws-core-services]] — data stack ผ่านออร์เดอร์เดียว

## ภาคผนวก
### โครงสร้างภาพ
พื้นขาว หัวดำ-น้ำเงิน การ์ดออร์เดอร์มุมขวาบน ขั้น 5 Orchestrate อยู่บนสุดพร้อมไทม์ไลน์ 02:00/02:20/02:40 · แถว Sources + Ingest มีเส้นฟ้าลงสู่ Data lake (ถัง) · อาคาร lakehouse สามชั้นสีน้ำเงินไล่เข้ม · ล่างซ้าย Transform เป็นลำดับโมเดล ล่างขวา Serve เป็นจอ BI กับ ML/AI · ข้อสรุปและหมายเหตุตัวอย่าง

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| ชั้น Bronze/Silver/Gold เป็นโครงเก็บข้อมูลที่ใช้กันทั่วไป | ✅ ยืนยัน (ตรวจไว้ในโน้ตก่อน) | [[2026-11-12-databricks-medallion-architecture-guide]] |
| เครื่องมือ ลำดับเวลา และตัวเลขในภาพเป็นตัวอย่าง | ✅ ผู้เขียนระบุเองในภาพ | ภาพต้นฉบับ |
| "เลือก batch/stream ตามความเร็วที่ต้องการ" | ⚠️ หลักปฏิบัติทั่วไป ไม่ได้ค้นเพิ่ม | — |

### แหล่งอ้างอิง
- AI Coach John (ProITBridge), "Modern data engineering stack: one order's journey" — ภาพและโพสต์ LinkedIn ที่ผู้ใช้ส่งมา (ไม่มีลิงก์)

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว:**
- Title: Modern data engineering stack · one order's journey · From the app database to a dashboard and an ML model · ORDER #2048 · $89 · Mumbai · placed in the shop app
- 5 Orchestrate (Airflow · Dagster): Runs every stage on time, retries failures · ingest 02:00 → build models 02:20 · retry → refresh 02:40
- 1 Sources: Where the data is born · event logs (view · cart · pay) · app DB · SaaS apps (Stripe · Salesforce)
- 2 Ingest: Copy data into one place · Batch ELT every hour (Fivetran · Airbyte) → files · Streaming real time (Kafka) → events
- 3 Store (Snowflake · Databricks · BigQuery): Lake keeps files, warehouse keeps tables · Data lake: files in object storage (JSON · CSV · parquet) · lakehouse / warehouse: Bronze raw, as it came `raw_orders` · Silver cleaned + checked `stg_orders` · Gold business-ready `fct_daily_revenue`
- 4 Transform (dbt): SQL models clean, test and add up · raw_orders {"amt":"89.00","city":"mumbai"} → stg_orders 2048 | 89.00 | Mumbai ✓ tests → fct_daily_revenue Nov 29 | $12,400
- 6 Serve: Answers for people and AI · BI dashboard Revenue today $12,311 (Looker · Power BI · Tableau) · ML / AI: feature table Mumbai · 7d: 412 · vector index · Redis
- Footer: Ingest → store → transform → serve. Orchestrate all of it. · Tools are examples, not the only choices. Order and numbers illustrative.
- หมายเหตุ: ยอดบน dashboard ($12,311) กับใน fct ($12,400) ไม่ตรงกัน ภาพบอกเองว่าตัวเลขเป็นตัวอย่าง

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `A dashboard doesn't start with a chart` — แปล: dashboard ไม่ได้เริ่มที่กราฟ
2. `depends on how quickly the data needs to be available` — แปล: ขึ้นกับว่าต้องใช้ข้อมูลเร็วแค่ไหน
3. `One order can become part of a daily revenue table` — แปล: ออร์เดอร์เดียวกลายเป็นส่วนหนึ่งของตารางยอดขายรายวัน
4. `deliver reliable data where it's needed` — แปล: ส่งข้อมูลที่เชื่อได้ไปยังที่ที่ต้องใช้

**อ้างตรง:** "Ingest → store → transform → serve. Orchestrate all of it."
**อ้างอิง:** AI Coach John · Modern data engineering stack, one order's journey · โพสต์ LinkedIn (ไม่มีลิงก์) · วันที่ไม่ระบุ
