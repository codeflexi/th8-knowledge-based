---
title: Medallion architecture จากสามภาพ — กติกาของแต่ละชั้น ความผิดพลาดที่พบบ่อย และวิวัฒนาการ warehouse → lakehouse → mesh
source: 'สามภาพ infographic: (1) "Medallion Architecture — The Blueprint for Scalable, Reliable & Trusted Data" (AI & Data Engineering Insights #04 of 20, โลโก้ Databricks, ไม่ระบุผู้เขียน) · (2) "Day 28 – Delta Lake Medallion Architecture Explained" (Ramya B) · (3) "The Evolution of Data Architecture" (ไม่ระบุผู้เขียน, #DataIsTheNewOil) — ผู้ใช้แนบมา ไม่มีลิงก์'
source_date: unknown
captured: 2026-11-17
type: infographic
tags: [#medallion, #data-architecture, #lakehouse, #databricks, #data-quality, #interview]
related: [[2026-11-12-databricks-medallion-architecture-guide]], [[2026-11-11-medallion-gold-layer-use-case]], [[2026-11-12-modern-data-platform-meaning-layers]], [[2026-11-17-self-service-data-platform-ai-agents]], [[2026-11-11-onelake-five-architecture-patterns]], [[2026-11-12-sales-e2e-readiness-example]], [[2026-11-13-target-enterprise-architecture-layers]], [[2026-11-17-gcp-lakehouse-reference-architecture]], [[2026-11-17-data-fabric-mesh-knowledge-graph]], [[2026-12-02-end-to-end-data-mesh-architecture]], [[2026-12-03-etl-elt-dbt-what-changed]], [[2026-12-04-data-stack-one-order-journey]], [[2026-12-08-data-warehouse-vs-lakehouse]], [[2026-12-13-lakehouse-delta-lake-transaction-layer]], [[2026-12-13-medallion-sales-pipeline]], [[2026-12-13-end-to-end-data-engineering-18-lessons]], [[2026-12-16-ot-security-ai-without-replacing-equipment]]
---

# Medallion architecture จากสามภาพ — กติกาแต่ละชั้น ความผิดพลาดที่พบบ่อย และวิวัฒนาการ

**Infographic:** [medallion-rules-infographic.html](../assets/medallion-rules-infographic.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

<!-- ═══ ชั้น 1: สรุปหน้าเดียว ═══ -->
## สรุปหน้าเดียว
**แก่นในประโยคเดียว:** medallion คือการแบ่งข้อมูลเป็นสามชั้นที่แต่ละชั้นมีกติกาของตัวเอง — Bronze ห้ามแก้, Silver เป็นที่เดียวที่ทำความสะอาด, Gold เป็นที่เดียวที่ทำตัวเลขธุรกิจ — และเป็นแค่หนึ่งในหลายรูปแบบของ data platform ที่วิวัฒนาการจาก warehouse → lake → lakehouse → mesh
**ภาพเปรียบ:** ครัวกลางของร้านอาหารหลายสาขา: ของสดที่รับเข้ามาเก็บพร้อมใบส่งของไม่แกะไม่ตัด (Bronze), ห้องเตรียมล้าง หั่น ชั่งตามสูตรเดียวกันทุกครั้ง (Silver), แล้วจัดชุดพร้อมส่งตามเมนูของแต่ละสาขา (Gold) — ถ้าสาขาหยิบของจากห้องรับของไปใช้เอง ก็ไม่มีใครรับประกันรสชาติได้ (อนุมาน)
**จำ 3 ข้อ**
1. **กติกาชั้นละข้อ** — Bronze: เก็บครบ ห้ามแก้ (immutable, schema-on-read) · Silver: ทำความสะอาดทุกอย่างที่นี่ (dedupe, null, มาตรฐาน, schema-on-write) · Gold: ทำ KPI และยอดรวมที่นี่
2. **ความผิดพลาดที่พบบ่อยคือการข้ามชั้น** — แก้ข้อมูลใน Bronze, ข้าม Silver ไป Gold, ทำ dashboard จาก Bronze, ไม่ตรวจคุณภาพ, ไฟล์เล็กเกินไป, ตั้งชื่อไม่เป็นระบบ
3. **medallion ไม่ใช่ทั้งสถาปัตยกรรม** — เป็นวิธีจัดชั้นข้อมูลภายใน lakehouse ส่วนใครเป็นเจ้าของ (mesh) และข้อมูลเดินแบบ event (event-driven) เป็นอีกเรื่อง
**คำช่วยจำ:** "เก็บไม่แก้ · ล้างที่เดียว · นับที่เดียว"
**ภาพรวมเป็นขั้นตอน:** แหล่งข้อมูล → ingest → Bronze (ดิบ) → Silver (สะอาด) → Gold (ธุรกิจ) → BI · ML · AI · แอป
**Think on Your Feet (60–90 วินาที)** — โครง: PREP
> ผมว่า medallion ใช้ได้ดีเพราะมันบังคับให้แต่ละชั้นมีกติกาเดียว… เพราะปัญหาข้อมูลส่วนใหญ่เกิดจากคนแก้ตัวเลขผิดที่ — ล้างข้อมูลใน dashboard บ้าง ใน Excel บ้าง ใน SQL ของแต่ละฝ่ายบ้าง พอตัวเลขไม่ตรงก็ไม่มีใครรู้ว่าผิดตรงไหน… ยกตัวอย่างร้านค้าปลีกที่มีหลายสาขา ยอดขายดิบจาก POS เก็บไว้ไม่แตะใน Bronze, ตัดบิลซ้ำและแก้รหัสสาขาที่ Silver ครั้งเดียว, แล้ว KPI ของผู้บริหารสร้างที่ Gold ครั้งเดียว เวลาตัวเลขแปลกก็ย้อนได้ทีละชั้น… ดังนั้น ก่อนเลือกเครื่องมือ ให้ตกลงก่อนว่าทีมจะล้างข้อมูลที่ไหน และนับตัวเลขที่ไหน — ที่บริษัทคุณ ตอนนี้ข้อมูลถูกล้างกี่ที่?
**ทำพรุ่งนี้ได้เลย:** ดู dashboard ที่ใช้บ่อยที่สุดหนึ่งตัว แล้วตอบว่ามันอ่านจากชั้นไหน ถ้าอ่านจากข้อมูลดิบหรือมีสูตรทำความสะอาดอยู่ใน dashboard คือจุดแรกที่ต้องย้ายลง Silver/Gold
**⚠️ ข้อควรระวัง:** ภาพ 1 อ้างว่าบริษัทที่ใช้ medallion บน Databricks "ความน่าเชื่อถือของข้อมูลดีขึ้น 30–50%" — หาแหล่งไม่เจอ ห้ามยกไปอ้าง · ปีในภาพ 3 เป็นช่วงโดยประมาณ (data mesh ถูกเสนอปี 2019 ไม่ใช่ 2022) · "Delta Live Tables" ในภาพ 1 เปลี่ยนชื่อเป็น Lakeflow Declarative Pipelines แล้ว

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## ต้นฉบับพูดว่า vs ตีความ
**ตอบคำถาม:** medallion คืออะไร แต่ละชั้นทำอะไร ทำผิดตรงไหนบ่อย และอยู่ตรงไหนในประวัติ data architecture · **ทำไมตอนนี้:** AI ต้องการข้อมูลที่เชื่อได้ ทีมจึงกลับมาจัดชั้นข้อมูลให้ชัดก่อนต่อ agent
| ต้นฉบับพูดว่า | เราตีความว่า |
|---|---|
| Bronze เก็บดิบตามต้นทาง immutable, schema-on-read (ภาพ 1, 2) | Bronze คือหลักฐาน ใช้ย้อนตรวจและประมวลผลใหม่ ไม่ใช่ที่ให้คนใช้ |
| ทำ transformation ทั้งหมดใน Silver, business logic และ aggregation ใน Gold (ภาพ 1 best practices) | แยก "ทำให้ถูก" กับ "ทำให้มีความหมายทางธุรกิจ" ออกจากกัน ทำให้รู้ว่าตัวเลขผิดเพราะข้อมูลหรือเพราะสูตร |
| คำถามสัมภาษณ์: Silver อ่านจาก Gold ได้ไหม · ML feature ควรสร้างที่ไหน (ภาพ 1) | ภาพไม่ให้คำตอบ (ดูแนวตอบในหัวข้อเล่าต่อ) — คำตอบมาตรฐานคือข้อมูลไหลทางเดียว และ feature อยู่ Gold หรือ feature store |
| ภาพ 2 ใช้ตัวอย่างร้านค้าปลีกหลายเมือง: ธุรกรรมดิบ → ยอดขายที่ตรวจแล้ว → dashboard KPI ร้าน | ตรงกับโจทย์องค์กรไทยหลายสาขา ใช้เล่าให้ผู้บริหารเข้าใจได้ทันที |
| วิวัฒนาการ: warehouse → lake → lakehouse → mesh → intelligent data ecosystem (ภาพ 3) | แต่ละขั้นแก้จุดอ่อนของขั้นก่อน แต่ไม่ได้แทนกันทั้งหมด — องค์กรจริงมักมีหลายแบบอยู่พร้อมกัน |
## หลักการสำคัญ
1. **ข้อมูลไหลทางเดียว** Bronze → Silver → Gold — ถ้าชั้นล่างอ่านจากชั้นบน จะเกิดวงวนที่หาที่มาไม่ได้
2. **คุณภาพตรวจทุกชั้น ไม่ใช่ตอนท้าย** — ตรวจตอนเข้า Bronze (schema), Silver (กฎธุรกิจ), Gold (ตัวเลขกระทบยอด)
3. **ตั้งชื่อเป็นระบบ** — ชื่อ schema/ตารางบอกชั้นและ domain ได้ (ภาพ 1 ใส่ไว้ในความผิดพลาด)
4. **ไฟล์เล็กเกินไปคือต้นทุน** — โหลดถี่เกินจำเป็นทำให้ query ช้าและแพง (ภาพ 1)
## เฟรมเวิร์ก
```
Sources → Ingestion → Bronze (raw, immutable) → Silver (cleansed, conformed) → Gold (curated, business-ready) → Consumption
```
| ชั้น | กติกา | ห้าม |
|---|---|---|
| Bronze | เก็บครบตามต้นทาง, schema-on-read, เก็บประวัติ | แก้ข้อมูล, ให้ dashboard อ่าน |
| Silver | ล้าง ตัดซ้ำ จัดการ null มาตรฐาน enrich, schema-on-write, ตรวจคุณภาพ | ใส่สูตร KPI |
| Gold | aggregate, KPI, data mart, ML feature, ข้อมูลพร้อม AI | ล้างข้อมูลซ้ำอีกรอบ |

**ห้าขั้นของภาพ 3:** Data Warehouse (1990–2010) → Data Lake (2010–2018) → Lakehouse (2018–2022) → Data Mesh (2022–ปัจจุบัน) → Intelligent Data Ecosystem (อนาคต) — ปีในภาพเป็นช่วงโดยประมาณ ดูตรวจข้อเท็จจริง
## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Schema-on-read / Schema-on-write | on-read: เก็บก่อน ตีความโครงสร้างตอนอ่าน · on-write: ตรวจโครงสร้างก่อนเขียน | on-read เหมือนรับพัสดุเข้าโกดังไม่แกะกล่อง · on-write เหมือนตรวจของตามใบสั่งก่อนขึ้นชั้นวาง | Bronze รับทุกอย่างได้ไม่พัง ส่วน Silver รับประกันรูปแบบให้คนใช้ | Bronze เก็บ JSON ทั้งก้อน Silver แตกเป็นคอลัมน์ที่มีชนิดข้อมูล | ใช้ on-read ไปถึงรายงาน ทำให้ทุกคนตีความเอง |
| Lakehouse | สถาปัตยกรรมที่เก็บข้อมูลบน object storage แบบ data lake แต่มี ACID transaction และการจัดการแบบ warehouse | โกดังใหญ่ราคาถูก ที่มีระบบลงทะเบียนสต็อกแบบร้านค้า | ใช้ที่เดียวทั้ง BI และ ML ไม่ต้องคัดลอกข้อมูลสองที่ | Delta Lake หรือ Iceberg บน S3/ADLS | คิดว่าซื้อ lakehouse แล้วข้อมูลจะสะอาดเอง |
| Immutable (Bronze) | ข้อมูลที่บันทึกแล้วไม่ถูกแก้ มีแต่เพิ่มใหม่ | สมุดรับเอกสารที่เขียนด้วยปากกา แก้ไม่ได้ มีแต่บันทึกบรรทัดใหม่ | ย้อนตรวจและประมวลผลใหม่ได้เมื่อสูตรเปลี่ยน | ลบรายการผิดด้วยการเพิ่มแถวกลับรายการ ไม่ลบของเดิม | เก็บทุกอย่างตลอดไปโดยไม่มีนโยบายอายุข้อมูล |
| Unity Catalog | ระบบ catalog และสิทธิ์กลางของ Databricks (เปิดเป็น open source แล้ว) | ทะเบียนกุญแจกลางของอาคาร ใครเข้าห้องไหนได้ | คุมสิทธิ์ lineage และ audit ทุกชั้นในที่เดียว | ให้ทีมขายอ่านได้เฉพาะ Gold ของขาย | ใช้แต่ไม่กำหนดเจ้าของข้อมูล |
| Lakeflow Declarative Pipelines (เดิม Delta Live Tables) | วิธีเขียน pipeline แบบประกาศว่าตารางควรเป็นอะไร พร้อมกฎคุณภาพ (expectations) | บอกเชฟว่าจานต้องหน้าตาแบบนี้ ไม่ต้องบอกทีละขั้น | ลดโค้ดดูแล pipeline และตรวจคุณภาพในตัว | กฎ "ยอดขายต้องไม่ติดลบ" ผูกกับตาราง Silver | ผูกกับ Databricks ย้ายแพลตฟอร์มยาก |

**คำที่มีอยู่แล้ว:** [[glossary#Medallion architecture]] — ภาพเหล่านี้เพิ่มกติกา "ห้าม" ของแต่ละชั้น · [[glossary#Data mesh]] — ภาพ 3 วางเป็นขั้นที่สี่ของวิวัฒนาการ · [[glossary#Quarantine table]] · [[glossary#Schema drift]] · [[glossary#API-first & event-driven]]
## มุมวิพากษ์
- ภาพ 1 และ 2 เป็นสื่อการตลาด/คอนเทนต์ส่วนตัวที่ผูกกับ Databricks หลักการใช้ได้กับ Fabric, Snowflake, BigQuery และ DuckDB + dbt เช่นกัน
- ตัวเลข "30–50%" ในภาพ 1 ไม่มีแหล่ง Databricks เองอธิบายแบบไม่มีตัวเลข
- ภาพ 3 เล่าเป็นเส้นตรง แต่ในความจริง warehouse ยังอยู่ และ mesh เป็นเรื่องความเป็นเจ้าของ ไม่ใช่เทคโนโลยีที่มาแทน lakehouse
- medallion ไม่จำเป็นต้องเป็นสามชั้นพอดี (คู่มือ Databricks บอกเองว่าเป็นแนวทาง ไม่ใช่ข้อบังคับ) องค์กรเล็กอาจรวม Silver/Gold ไว้ใน dbt project เดียว
- ภาพทั้งสามไม่พูดเรื่อง semantic layer และเจ้าของ metric ซึ่งเป็นจุดที่ตัวเลขยังขัดกันได้แม้จะมี Gold แล้ว (ดู [[2026-11-12-modern-data-platform-meaning-layers]])
## นำไปใช้
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง (รวมการไม่ทำ) | ตัวชี้วัด (baseline) |
|---|---|---|---|
| ตั้งกติกา "ล้างที่ Silver นับที่ Gold" เป็นมาตรฐานทีม | data lead | ไม่ทำ: สูตรกระจายใน dashboard ตัวเลขไม่ตรงกัน | จำนวน dashboard ที่อ่านจาก Gold เท่านั้น (ต้องวัด baseline ก่อน) |
| ห้ามสิทธิ์อ่าน Bronze สำหรับผู้ใช้ธุรกิจ | platform owner | ผู้ใช้บ่นว่าข้อมูลใหม่มาช้า | จำนวนคำขอเข้าถึง Bronze ต่อเดือน |
| ตั้งชื่อ schema ตามชั้นและ domain | data engineer | ชื่อเก่าใช้อยู่ เปลี่ยนแล้วรายงานพัง | % ตารางที่ชื่อตามมาตรฐาน |
| ใส่ test ทุกชั้น (schema, unique, กระทบยอด) | data engineer + เจ้าของข้อมูล | test เยอะจนช้า | % ตาราง Gold ที่มี test ผ่าน |
**ตัวอย่างในบริบทไทย (สมมติ):** ร้านค้าปลีก 40 สาขา — POS ส่งไฟล์รายวันเข้า Bronze ไม่แก้ · Silver ตัดบิลซ้ำจากการส่งไฟล์ซ้ำ แปลงรหัสสาขาเก่าเป็นรหัสใหม่ · Gold มี `fct_daily_sales` ต่อสาขาและ KPI ที่ผู้บริหารดูทุกเช้า · repo ตัวอย่างที่ทำตามกติกานี้ด้วย dlt + DuckDB + dbt อยู่ที่ `examples/client-data-template`
## เล่าต่อ
- **ถาม (เข้าใจ):** ต่างจาก ETL เดิมยังไง → **ตอบ:** ETL เดิมมักแปลงแล้วทิ้งของดิบ medallion เก็บของดิบไว้ใน Bronze ทำให้ประมวลผลใหม่และย้อนตรวจได้
- **ถาม (ท้าทาย):** Silver อ่านจาก Gold ได้ไหม → **ตอบ:** ไม่ควร ข้อมูลควรไหลทางเดียว ถ้า Silver ต้องใช้ค่าที่คำนวณใน Gold แปลว่าสูตรนั้นควรย้ายลงมาเป็น Silver หรือแยกเป็นตาราง Gold อีกตัว
- **ถาม (เริ่มยังไง):** บริษัทเล็กต้องใช้ Databricks ไหม → **ตอบ:** ไม่จำเป็น กติกาสามชั้นทำได้ด้วย DuckDB + dbt หรือ Postgres แล้วค่อยย้ายเมื่อข้อมูลโต
## ทบทวนความจำ
1. กติกาของ Bronze คืออะไร → เก็บครบตามต้นทาง ห้ามแก้ (immutable) schema-on-read ไม่ให้ dashboard อ่าน
2. ทำความสะอาดข้อมูลที่ชั้นไหน และทำ KPI ที่ชั้นไหน → ล้างที่ Silver นับที่ Gold
3. ความผิดพลาดที่พบบ่อยของ medallion → แก้ Bronze · ข้าม Silver · dashboard อ่าน Bronze · ไฟล์เล็กเกิน · ไม่ตรวจคุณภาพ · ตั้งชื่อไม่เป็นระบบ
4. Silver อ่านจาก Gold ได้ไหม และทำไม → ไม่ควร ข้อมูลไหลทางเดียว ไม่งั้นหาที่มาไม่ได้
5. ห้าขั้นวิวัฒนาการในภาพ 3 → warehouse → lake → lakehouse → mesh → intelligent data ecosystem (mesh เสนอปี 2019)
## เชื่อมโยง
- [[2026-11-12-databricks-medallion-architecture-guide]] — คู่มือต้นทางของ Databricks ที่ลงรายละเอียดกว่า (string ใน Bronze, quarantine, ความสดคือต้นทุน)
- [[2026-11-11-medallion-gold-layer-use-case]] — Gold ต้องนิยามด้วย use case ซึ่งภาพทั้งสามพูดแค่ "business-ready"
- [[2026-11-12-modern-data-platform-meaning-layers]] — medallion ตอบแค่ "กลั่นแค่ไหน" ยังต้องมี semantic layer และ context
- [[2026-11-17-self-service-data-platform-ai-agents]] — medallion เป็นชั้น Land & store ภายใน self-service platform
- [[2026-11-11-onelake-five-architecture-patterns]] — pattern "กลั่น" คือ medallion ส่วน "แบ่ง" คือ mesh ในภาพ 3
- [[2026-11-12-sales-e2e-readiness-example]] — ตัวอย่างที่รันได้ของการไล่ข้อมูลผ่านทุกชั้น
- [[2026-11-13-target-enterprise-architecture-layers]] — medallion คือวิธีจัดข้อมูลในชั้น Data & AI ของ Target EA 7 ชั้น
- [[2026-11-17-gcp-lakehouse-reference-architecture]] — หลัก "เก็บไม่แก้ · ล้างที่เดียว · นับที่เดียว" ภาพนี้ใส่เทคโนโลยี GCP และ Data Vault ให้แต่ละชั้น
- [[2026-11-17-data-fabric-mesh-knowledge-graph]] — วิวัฒนาการ warehouse → lake → lakehouse → mesh วางตำแหน่ง mesh ในประวัติศาสตร์
- [[2026-12-02-end-to-end-data-mesh-architecture]] — ภายในแต่ละโดเมน ขั้น Ingest & Transform มักใช้ชั้น medallion
- [[2026-12-03-etl-elt-dbt-what-changed]] — ภาพ medallion สามแบบ
- [[2026-12-04-data-stack-one-order-journey]] — ขยายชั้น Bronze/Silver/Gold ที่ภาพนี้วาดสั้น ๆ พร้อมความผิดพลาดที่พบบ่อย
- [[2026-12-08-data-warehouse-vs-lakehouse]] — รายละเอียด bronze · silver · gold และความผิดพลาดที่พบบ่อย
- [[2026-12-13-lakehouse-delta-lake-transaction-layer]] — medallion และความผิดพลาดที่พบบ่อย
- [[2026-12-13-medallion-sales-pipeline]] — medallion สามภาพ
- [[2026-12-13-end-to-end-data-engineering-18-lessons]] — medallion (บทที่ 13)
- [[2026-12-16-ot-security-ai-without-replacing-equipment]] — medallion architecture

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->
## ภาคผนวก
### ข้อความจากภาพ
**ภาพ 1 — AI & Data Engineering Insights #04 of 20 · โลโก้ databricks · ไม่ระบุผู้เขียน**
**หัวเรื่อง:** Medallion Architecture · The Blueprint for Scalable, Reliable & Trusted Data · อธิบาย: วิธีจัดข้อมูลใน data lake เป็นชั้นด้วย Delta Lake เพื่อคุณภาพ ความน่าเชื่อถือ และคุณค่าทางธุรกิจทุกขั้น (เรียบเรียง) · "Organize once. Trust always. From raw data to real impact."
**Why medallion:** Improved data quality · Organized data lifecycle · Scalable & maintainable · Faster insights & time to value · AI/ML & analytics ready
**Did you know (1):** บริษัทที่ใช้ medallion บน Databricks รายงานว่าความน่าเชื่อถือของข้อมูลดีขึ้น 30–50% เวลาได้ insight สั้นลงและต้นทุนลดลง (เรียบเรียง)
**Data sources:** Databases (SQL, Oracle, SAP) · Applications (Salesforce, ERP) · Files (CSV, JSON, Parquet) · Streaming (Kafka, Kinesis) · APIs & Logs
**The medallion layers:** Bronze (raw): raw ingestion as-is · immutable · store everything · full fidelity · schema-on-read → Silver (cleansed): clean, validate, standardize · data cleaning · deduplication · enrichment · schema-on-write → Gold (curated): business-ready for analytics & AI · aggregations · KPIs & metrics · data marts · ML features
**Consumption:** BI & dashboards (Power BI, Tableau) · Data science & ML (feature store, training) · AI applications (agents, RAG, LLMs) · Databricks Apps · Reporting & ad-hoc analysis
**End-to-end pipeline:** Ingestion → Bronze → Silver → Gold → Consumption
**Best practices:** Keep Bronze immutable · Perform all transformations in Silver · Build business logic & aggregations in Gold · Use Delta Live Tables for orchestration · Maintain data quality checks at each layer · Leverage Unity Catalog for governance
**Common mistakes:** Modifying data in Bronze · Skipping Silver and jumping to Gold · Building dashboards directly from Bronze · Too many small files in Bronze · Not applying data quality checks · Poor naming conventions
**Interview questions:** What is medallion? · Why do we need a Silver layer? · Can Silver read from Gold? · Where should data quality checks happen? · Why should Bronze be immutable? · Where should ML features be created?
**Common use cases:** dashboards & KPI reporting · AI/ML & model training · data exploration & self-service analytics · internal tools & data products · LLM-powered chat / GenAI
**Technologies:** Databricks · Delta Lake · Spark · Unity Catalog · Auto Loader · Workflows
**Pro tips:** Unity Catalog for fine-grained access · serverless compute for cost · monitor quality with built-in metrics & logs · keep apps modular · use Secrets & SCIM for secure integrations
**Did you know (2):** Delta Live Tables ช่วยทำ medallion ให้ขยายได้ เชื่อถือได้ และตรวจคุณภาพต่อเนื่อง (เรียบเรียง)
**ท้ายภาพ:** AI & Data Engineering Insights — Simplifying Modern Data & AI, One Architecture at a Time

**ภาพ 2 — "Day 28 – Delta Lake Medallion Architecture Explained" · Ramya B · โลโก้ Delta Lake, Databricks**
**หัวรอง:** Building Scalable, Reliable & Analytics-Ready Data Platforms in Databricks · ภาพบน: Business data sources → Bronze → Silver → Gold → BI · Analytics · AI · Benefits: better data quality · scalable pipelines · reliable analytics · faster development · AI-ready data platform
**1 What is:** multi-layered architecture ใน Databricks ที่ยกระดับคุณภาพทีละชั้น · Bronze → Raw · Silver → Clean · Gold → Business data
**2 Why it matters (challenges without it):** poor data quality · duplicate data · difficult troubleshooting · slow analytics · complex pipelines · ภาพเทียบ messy platform vs structured medallion
**3 Bronze:** sources: cloud applications · retail store systems · POS · CRM · Kafka streams · mobile apps · purpose: store source data exactly as received · features: raw ingestion · historical retention · batch processing · streaming support
**4 Silver:** activities: cleansing · validation · business rules · standardization · deduplication · features: remove duplicates · handle null values · schema validation · data quality checks
**5 Gold:** consumers: Power BI · KPI dashboards · machine learning · analytics · executive reporting · features: curated data products · aggregated metrics · business KPIs · AI-ready datasets
**6 Data flow:** source systems → Bronze → Silver → Gold → Analytics · benefits: structured development · reusable pipelines · easier maintenance
**7 Retail store example:** daily sales data จาก Hyderabad · Vizag · Warangal · Vijayawada · Karimnagar → Bronze raw store transactions → Silver validated sales data → Gold store KPI dashboard
**8 Technologies:** Delta Lake · Databricks · PySpark · SQL · Unity Catalog · Azure Data Lake Storage
**9 Enterprise use cases:** retail analytics · telecom · banking analytics · healthcare reporting · Customer 360 · ML pipelines
**10 Best practices:** keep layers independent · apply data quality rules in Silver · build KPIs in Gold · use Delta Lake features · automate pipelines
**ล่าง:** traditional platform (mixed quality, difficult maintenance, limited scalability) vs medallion (layered processing, trusted data, enterprise scalability) · Why it works: Bronze preserves raw history · Silver creates trusted datasets · Gold delivers business value · "Follow Ramya B"

**ภาพ 3 — "The Evolution of Data Architecture: From Traditional Systems to Intelligent Data Platforms" · ไม่ระบุผู้เขียน**
**5 ขั้น:** 1 Data Warehouse (1990–2010): centralized structured data for reporting & BI · batch, ETL, structured → 2 Data Lake (2010–2018): raw data in native format, big data variety & scale · schema-on-read, flexible → 3 Lakehouse (2018–2022): flexibility of lake + reliability of warehouse · ACID, data quality, unified analytics → 4 Data Mesh (2022–present): domain-oriented decentralized ownership · data as a product, domain ownership, federated governance → 5 Intelligent Data Ecosystem (future): AI/ML integrated, real-time, automation · AI + ML, real-time analytics, business impact
**What impressed me most:** data is no longer just for reporting · real-time analytics is becoming the standard · AI/ML deeply connected with data platforms · architecture decisions directly impact business growth
**Key architectures:** Data warehouse (trusted data for analytics & BI) · Data lake (raw data at any scale) · Lakehouse · Data mesh · Event-driven architecture (real-time, loosely coupled) · Medallion (Bronze → Silver → Gold)
**Why this evolution:** data volume/variety/velocity · real-time needs · cloud · AI/ML adoption · self-service analytics · cost optimization
**ปิด:** "The future of data is not just storage… it's intelligent data management." · Better architecture. Better insights. Better business. · #DataIsTheNewOil

**โครงสร้างภาพ:** ภาพ 1 = poster แนวตั้ง (เหตุผล → ชั้น → pipeline → รายละเอียด/ทำ/ห้าม/คำถามสัมภาษณ์ → เครื่องมือ) · ภาพ 2 = 10 แผงเรียงเลข มีตัวอย่างร้านค้าปลีก · ภาพ 3 = timeline 5 ขั้นซ้ายไปขวา แล้วสรุปสถาปัตยกรรมที่ควรรู้ · สีทอง/เงิน/ทองแดงใช้แทนชั้นทั้งสองภาพแรก ภาพ 1 และ 2 น่าจะสร้างด้วย AI (อนุมาน: สไตล์ไอคอนและภาพประกอบ)
**สิ่งที่ภาพเพิ่มจากข้อความ:** ภาพ 1 ให้ "ห้ามทำ" และคำถามสัมภาษณ์ที่คู่มือ Databricks ไม่ได้เรียงไว้ · ภาพ 3 วาง medallion ไว้ในบริบทประวัติศาสตร์
### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| medallion บน Databricks ทำให้ความน่าเชื่อถือดีขึ้น 30–50% (ภาพ 1) | ⚠️ หาแหล่งไม่เจอ · เอกสาร Databricks อธิบายแบบไม่มีตัวเลข | [Databricks docs](https://docs.databricks.com/lakehouse/medallion.html) (ต้นทาง) |
| ใช้ Delta Live Tables ทำ orchestration (ภาพ 1) | ❌ ชื่อเก่า — ตอนนี้คือ Lakeflow (Spark) Declarative Pipelines โค้ด DLT เดิมยังทำงาน | [Databricks "Where is DLT"](https://docs.databricks.com/aws/en/ldp/where-is-dlt) (ต้นทาง) |
| Lakehouse 2018–2022 (ภาพ 3) | ✅ พอใช้ได้ — Delta Lake ใช้กับลูกค้าตั้งแต่ 2017 เปิด open source 2019 · บทความ "Lakehouse" ตีพิมพ์ที่ CIDR ม.ค. 2021 | [VLDB Delta Lake paper](https://vldb.org/pvldb/vol13/p3411-armbrust.pdf) · [CIDR 2021 paper](https://www.databricks.com/wp-content/uploads/2020/12/cidr_lakehouse.pdf) (ต้นทาง) |
| Data mesh 2022–ปัจจุบัน (ภาพ 3) | ❌ ปีเริ่มคลาด — Zhamak Dehghani เสนอปี 2019 (หนังสือปี 2022) | [dbt Labs](https://www.getdbt.com/blog/the-four-principles-of-data-mesh) (รอง, ตรวจในโน้ต data platform 2026-11-17) |
| Data lake 2010–2018 (ภาพ 3) | ⚠️ ยังไม่ได้ตรวจ — มักอ้างว่าคำนี้เกิดปี 2010 (James Dixon) | — |
### แหล่งอ้างอิง
- ภาพ infographic สามภาพที่ผู้ใช้แนบ (2026-11-17)
- Databricks documentation: medallion, Lakeflow Declarative Pipelines
- Armbrust et al., Delta Lake (VLDB 2020) และ Lakehouse (CIDR 2021)
