---
title: Lakehouse + Delta Lake — ชั้น transaction ทำให้ lake เชื่อถือได้ แต่ไม่ได้ทำให้ข้อมูลถูก
source: Infographic "Data Lakehouse Architecture — Medallion Architecture (Bronze → Silver → Gold) powered by Delta Lake Transaction Layer" + LinkedIn post — ผู้เขียนไม่ระบุในภาพ (แนบโดยผู้ใช้)
source_date: unknown
captured: 2026-12-13
type: infographic
tags: [#lakehouse, #medallion, #delta-lake, #data-quality]
related: [[2026-12-08-data-warehouse-vs-lakehouse]], [[2026-11-17-medallion-architecture-three-infographics]], [[2026-11-12-databricks-medallion-architecture-guide]], [[2026-12-13-ai-driven-adaptive-backfill]], [[2026-12-13-active-metadata-control-plane]], [[2026-12-13-medallion-sales-pipeline]], [[2026-12-13-azure-aws-open-source-de-toolkit]], [[2026-12-13-end-to-end-data-engineering-18-lessons]]
---

# Lakehouse + Delta Lake — ชั้น transaction ทำให้ lake เชื่อถือได้ แต่ไม่ได้ทำให้ข้อมูลถูก

**Replica TH8 theme:** [2026-12-13-lakehouse-delta-th8.html](../assets/2026-12-13-lakehouse-delta-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-lakehouse-delta-th8.html)

**Infographic:** [2026-12-13-lakehouse-delta-infographic.html](../assets/2026-12-13-lakehouse-delta-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-lakehouse-delta-infographic.html)

## คำถาม
data lake เก็บได้มหาศาลอยู่แล้ว ทำไมต้องมี lakehouse และ Delta Lake ช่วยอะไร ช่วยไม่ได้อะไร

## เข้าใจใน 2 นาที
**ฉาก (ตัวอย่างสมมติ):** เชนร้านค้าปลีกแห่งหนึ่งเก็บยอดขายจาก POS ทุกสาขาลง data lake เป็นไฟล์ Parquet คืนหนึ่งงานโหลดล้มกลางทาง ไฟล์ถูกเขียนไปครึ่งเดียว รายงานเช้าวันรุ่งขึ้นยอดขายภาคเหนือหายไปบางส่วน และไม่มีใครรู้ว่าตารางเมื่อวานหน้าตาเป็นอย่างไร ถ้าตารางเป็น Delta Lake การเขียนครั้งนั้นจะสำเร็จทั้งหมดหรือไม่เกิดเลย (ACID) ผู้อ่านจะไม่เห็นไฟล์ครึ่งเดียว และย้อนดูตารางเมื่อวานได้ (time travel) แต่ถ้า POS สาขาหนึ่งส่งราคาผิดมาตั้งแต่ต้น Delta Lake จะบันทึกราคาผิดนั้นอย่างครบถ้วนและสม่ำเสมอ เพราะ ACID รับรองความสอดคล้องของการเขียน ไม่ได้รับรองว่าข้อมูลถูกตามธุรกิจ

**แก่น:** lakehouse รวมความยืดหยุ่นของ data lake (เก็บได้ทุกแบบ ราคาถูก) กับการจัดการข้อมูลแบบ warehouse ตัวที่ทำให้เป็นไปได้คือชั้น transaction เช่น Delta Lake บน object storage แล้วจัดข้อมูลเป็น medallion: Bronze ดิบ → Silver ล้างและตรวจ → Gold พร้อมใช้ทางธุรกิจ โดยมี catalog คุมสิทธิ์ lineage และ audit ทั้งหมด แต่คุณภาพข้อมูลยังต้องมีการตรวจ เฝ้าดู และ governance แยกต่างหาก

### 3 เรื่องที่ต้องจำ
1. **lake เก็บเก่ง แต่จัดการไม่เก่ง** — lake แบบไฟล์ล้วนไม่มี ACID ไม่บังคับ schema · warehouse จัดระเบียบดีแต่ต้องแยกระบบสำหรับ streaming และ ML · lakehouse ใช้ข้อมูลชุดเดียวให้ทั้ง BI, data science, SQL และแอป ลดการย้ายข้อมูลไปมา ในฉาก: ทีม BI และทีมพยากรณ์ยอดขายอ่านตารางยอดขายชุดเดียวกัน
2. **Delta Lake คือชั้นที่ทำให้ไฟล์ทำตัวเหมือนตาราง** — transaction log (JSON commit) เป็นแหล่งความจริงว่าไฟล์ไหนใช้งานอยู่ · ACID · บังคับและปรับ schema · time travel และ versioning · MERGE/UPDATE/DELETE · batch และ streaming ใช้ API เดียว · data skipping และ Z-ordering ช่วยอ่านน้อยลง ในฉาก: งานโหลดที่ล้มไม่ทิ้งไฟล์ครึ่งเดียวให้รายงานเห็น
3. **ACID ไม่เท่ากับข้อมูลถูก** — ACID รับรองความสอดคล้องของ transaction ส่วนความถูกต้องทางธุรกิจต้องมาจากการตรวจใน Silver การเฝ้าดู pipeline และ governance ในฉาก: ราคาผิดจาก POS ต้องถูกจับด้วยกฎตรวจใน Silver ไม่ใช่ Delta Lake

### เล่าต่อใน 1 นาที
"data lake เก็บข้อมูลได้เป็น petabyte แต่เป็นแค่ไฟล์ ถ้างานโหลดล้มกลางทาง รายงานอาจเห็นข้อมูลครึ่งเดียว lakehouse แก้ด้วยชั้น transaction เช่น Delta Lake ซึ่งมี log บอกว่าไฟล์ไหนใช้งานอยู่ ทำให้การเขียนสำเร็จทั้งหมดหรือไม่เกิดเลย ย้อนดูตารางเมื่อวานได้ และบังคับ schema ได้ แล้วจัดข้อมูลเป็น Bronze, Silver, Gold แต่ต้องจำไว้ว่า ACID รับรองแค่ว่าการเขียนสอดคล้อง ไม่ได้รับรองว่าตัวเลขถูก ความถูกต้องยังต้องตรวจเอง"

### ทำพรุ่งนี้
ถามทีมข้อมูลว่า "ถ้างานโหลดคืนนี้ล้มกลางทาง รายงานพรุ่งนี้จะเห็นอะไร และเราย้อนกลับไปตารางเมื่อวานได้ไหม"

## เจาะลึก

### ชั้นในภาพ
| ชั้น | ในภาพ |
|---|---|
| Data sources | Structured (DB, ERP, CRM) · Semi-structured (JSON, logs, IoT) · Unstructured (ไฟล์ ภาพ สื่อ) · Streaming (Kafka, Kinesis, Event Hubs) |
| Ingestion | batch / streaming · CDC, Spark, Kafka, Airflow |
| Bronze | append-only เก็บประวัติครบ · event ดิบไม่แก้ · Delta table · คง schema ต้นทาง |
| Silver | ตัดซ้ำและตรวจแล้ว · เติมและ join · schema มาตรฐาน · ปิดบัง/ซ่อน PII |
| Gold | KPI และ metric · dimensional model (star schema) · query เร็ว · data product พร้อมใช้ |
| Delta Lake transaction layer | ACID · transaction log (JSON commits) · time travel & versioning · schema enforcement & evolution · unified batch & streaming API · data skipping & Z-ordering |
| Catalog & governance | Unity Catalog / Metastore: security & ACLs · lineage · auditing · schema registry |
| Storage | cloud object storage (S3 / ADLS / GCS) · Parquet, CSV, JSON |
| Consumers | BI (Power BI, Tableau, Looker) · data science & ML (notebooks, MLflow, feature store) · ad-hoc SQL (Databricks SQL, Trino, Presto) · data apps & APIs |

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| ACID transactions ensure transactional consistency, not business data correctness | ประโยคที่สำคัญที่สุดในโพสต์ หลายองค์กรซื้อแพลตฟอร์มแล้วคาดว่าคุณภาพข้อมูลจะดีขึ้นเอง (ความเห็น) |
| Reduces unnecessary data movement | ลดสำเนาข้อมูล แต่ยังต้องออกแบบสิทธิ์ให้แต่ละทีมเห็นเฉพาะที่ควรเห็น (อนุมาน) |
| Would you choose a Lakehouse over Data Lake + Data Warehouse? | ไม่มีคำตอบเดียว ขึ้นกับงาน ทีม และระบบเดิม ดู [[2026-12-08-data-warehouse-vs-lakehouse]] |

### มุมวิพากษ์
- ภาพผูกกับ Delta Lake และ Unity Catalog ซึ่งเป็นสาย Databricks ทางเลือกอื่นคือ Apache Iceberg และ Apache Hudi (ความเห็น เชื่อมกับ [[2026-11-17-gcp-lakehouse-reference-architecture]])
- Databricks แนะนำ liquid clustering สำหรับตารางใหม่แทน Z-ordering และใช้ร่วมกันไม่ได้ ภาพยังแสดง Z-ordering
- PII ปิดบังใน Silver เป็นแนวทางหนึ่ง บางองค์กรต้องปิดบังตั้งแต่ Bronze ตามข้อกำหนดของตัวเอง (ความเห็น)
- ข้อดี: แยกชั้น transaction ออกมาให้เห็นชัด และพูดตรงว่ามันไม่ใช่ data quality

### นำไปใช้
- **Data platform lead** · ตัดสินรูปแบบตาราง (Delta / Iceberg) และ catalog · วัดจำนวนสำเนาข้อมูลชุดเดียวกันในองค์กร (ต้องวัดก่อน)
- **Data engineer** · ตัดสินกฎตรวจใน Silver · วัดจำนวนแถวที่ไม่ผ่านกฎต่อวัน
- **Data owner ฝั่งธุรกิจ** · ตัดสินนิยาม KPI ใน Gold · วัดจำนวนครั้งที่ตัวเลขในประชุมไม่ตรงกัน

### คนฟังอาจถาม
1. Time travel ใช้ทำอะไร → ย้อนดูหรือ query ตารางตามเวอร์ชันหรือเวลา ใช้ตรวจย้อนหลัง กู้ข้อผิดพลาด หรือสร้างรายงานเดิมซ้ำ
2. Schema enforcement ต่างจาก schema evolution อย่างไร → อย่างแรกปฏิเสธการเขียนที่ schema ไม่ตรง อย่างหลังอนุญาตให้เปลี่ยน schema อย่างตั้งใจ เช่น เพิ่มคอลัมน์
3. ใช้ lakehouse แล้วไม่ต้องมี warehouse เลยไหม → หลายองค์กรใช้ Gold ใน lakehouse แทน บางองค์กรยังคง warehouse ไว้สำหรับ BI ขึ้นกับงาน

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Delta Lake | ชั้น transaction แบบเปิดบน object storage ที่เพิ่ม ACID, log และ versioning ให้ไฟล์ Parquet | สมุดบัญชีที่บอกว่าไฟล์ไหนนับ | lake เชื่อถือได้พอให้ BI และ ML ใช้ร่วม | ตารางยอดขาย POS | คิดว่าช่วยเรื่องคุณภาพข้อมูล |
| Transaction log (Delta) | ไฟล์ JSON commit ที่บันทึกการเพิ่ม/ลบไฟล์และ schema ทุกครั้ง | บันทึกการเปลี่ยนแปลงทีละครั้ง | ตรวจย้อนหลังได้ว่าตารางเปลี่ยนเมื่อไร | commit 000123.json | ลบ log ทิ้งเพื่อประหยัดที่ |
| Schema enforcement | ปฏิเสธการเขียนที่ schema ไม่ตรงตาราง | ประตูตรวจรูปแบบ | กันข้อมูลรูปแบบผิดเข้าตาราง | คอลัมน์ราคาเป็นข้อความ → ปฏิเสธ | เปิด evolution ทุกตารางจน schema ปั่นป่วน |
| Z-ordering | จัดข้อมูลที่เกี่ยวข้องไว้ในไฟล์ชุดเดียวกัน ให้ data skipping อ่านน้อยลง | จัดของที่ใช้คู่กันไว้ลิ้นชักเดียว | query เร็วขึ้น ค่า compute ลดลง | ZORDER BY สาขา, วันที่ | ใช้กับตารางใหม่แทน liquid clustering |

[[glossary#ACID transaction]] · [[glossary#Time travel]] · [[glossary#Unity Catalog]] · [[glossary#Medallion architecture]] · [[glossary#Lakehouse]]

## ทบทวนความจำ
1. ทำไม data lake แบบไฟล์ล้วนถึงไม่พอ → ไม่มี ACID ไม่บังคับ schema จัดการข้อมูลให้เชื่อถือได้ยาก
2. Delta Lake เพิ่มความสามารถอะไรบ้าง → ACID · transaction log · time travel · schema enforcement/evolution · MERGE/UPDATE/DELETE · batch + streaming · data skipping/Z-ordering
3. Bronze, Silver, Gold ทำอะไร → ดิบเก็บครบ · ล้าง ตรวจ ตัดซ้ำ มาตรฐาน · พร้อมใช้ทางธุรกิจ KPI และ star schema
4. ACID รับรองอะไร และไม่รับรองอะไร → รับรองความสอดคล้องของ transaction ไม่รับรองความถูกต้องทางธุรกิจ
5. Catalog ในภาพคุมอะไร → สิทธิ์และ ACL · lineage · audit · schema registry

## เชื่อมโยง
- [[2026-12-08-data-warehouse-vs-lakehouse]] — warehouse vs lakehouse
- [[2026-11-17-medallion-architecture-three-infographics]] — medallion และความผิดพลาดที่พบบ่อย
- [[2026-11-12-databricks-medallion-architecture-guide]] — คู่มือ medallion ของ Databricks
- [[2026-12-13-ai-driven-adaptive-backfill]] — เมื่อข้อมูลหาย กู้อย่างไร
- [[2026-12-13-active-metadata-control-plane]] — ชั้น transaction ไม่ได้ทำให้ข้อมูลถูก
- [[2026-12-13-medallion-sales-pipeline]] — ชั้น transaction ของ Delta
- [[2026-12-13-azure-aws-open-source-de-toolkit]] — Delta Lake ชั้น transaction
- [[2026-12-13-end-to-end-data-engineering-18-lessons]] — ชั้น transaction ของ lakehouse (บทที่ 6)

## ภาคผนวก
### โครงสร้างภาพ
พื้นเทาอ่อนลายตาราง หัวดำ "DATA LAKEHOUSE ARCHITECTURE" · รอง "Medallion Architecture (Bronze → Silver → Gold) powered by Delta Lake Transaction Layer" · ป้าย "Unified Storage & Transactional Governance" · ซ้าย Data sources สี่กล่อง → Ingestion → กลางกรอบ "LAKEHOUSE (Delta Lake Format)" มีสามการ์ด Bronze (ส้มทองแดง) · Silver (เทา) · Gold (ทอง) ลูกศรระหว่างพร้อมคำอธิบาย · ใต้สามการ์ดเป็นกรอบฟ้า Delta Lake Transaction Layer หกป้าย · บนสุด Catalog & governance layer สี่ป้าย · ล่างสุด Cloud object storage · ขวา Data consumers สี่กล่อง

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง |
|---|---|---|
| Delta transaction log เป็นไฟล์ JSON commit ที่เป็นแหล่งความจริงของไฟล์และ schema | ✅ ยืนยัน | [VLDB 2020 (Armbrust et al.)](https://vldb.org/pvldb/vol13/p3411-armbrust.pdf) · [Capital One Tech](https://www.capitalone.com/tech/cloud/delta-lake-transaction-logs/) |
| ACID, time travel, schema enforcement | ✅ ยืนยัน | [Microsoft Learn](https://learn.microsoft.com/azure/synapse-analytics/spark/apache-spark-what-is-delta-lake) · [IBM](https://www.ibm.com/think/topics/delta-lake) |
| Data skipping และ Z-ordering (เก็บสถิติ 32 คอลัมน์แรกโดยค่าเริ่มต้น; Databricks แนะนำ liquid clustering สำหรับตารางใหม่) | ✅ ยืนยัน | [Databricks docs](https://docs.databricks.com/aws/en/tables/data-skipping.md) |

## ถ้อยคำจากต้นฉบับ
- หัว: "DATA LAKEHOUSE ARCHITECTURE" · "Medallion Architecture (Bronze → Silver → Gold) powered by Delta Lake Transaction Layer" · ป้าย "Unified Storage & Transactional Governance"
- DATA GOVERNANCE & CATALOG: "CATALOG & GOVERNANCE LAYER (Unity Catalog / Metastore)" — Security & ACLs · Data Lineage · Auditing · Schema Registry
- DATA SOURCES: Structured (Relational DBs, ERP, CRM) · Semi-Structured (JSON, Logs, IoT Events) · Unstructured (Files, Images, Media) · Streaming (Kafka, Kinesis, Event Hubs) → Ingestion (Batch / Streaming) · CDC, Spark, Kafka, Airflow
- MEDALLION LAKEHOUSE PIPELINE · LAKEHOUSE (Delta Lake Format): BRONZE Raw Data — Raw Ingestion / Landing (Append-only, full history · Immutable raw events · Delta table format · Retains source schema) → "Cleanse, Deduplicate, Validate & Conform" → SILVER Cleansed & Enriched — Cleaned, Filtered & Standardized (De-duplicated & validated · Enriched & joined · Conformed schemas · Anonymized / masked PII) → "Aggregate, Model & Business Logic" → GOLD Curated & Aggregated — Business-Level / Analytical Ready (Aggregated KPIs & metrics · Dimensional models (Star Schema) · Fast, optimized query performance · Production-ready data products)
- DELTA LAKE TRANSACTION LAYER: ACID Transactions · Delta Transaction Log (JSON commits) · Time Travel & Versioning · Schema Enforcement & Evolution · Unified Batch & Streaming API · Data Skipping & Z-Ordering
- CLOUD OBJECT STORAGE (Data Lake: S3 / ADLS / GCS) · Parquet · CSV · JSON · "STORAGE FOUNDATION & DELTA LAKE TRANSACTION LAYER"
- DATA CONSUMERS / SERVING LAYER: BI & Dashboards (Power BI, Tableau, Looker) · Data Science & ML (Notebooks, MLflow, Feature Store) · Ad-hoc SQL & Analytics (Databricks SQL, Trino, Presto) · Data Applications & APIs
- คำพูดเด่นจากโพสต์: "ACID transactions ensure transactional consistency, not business data correctness."
