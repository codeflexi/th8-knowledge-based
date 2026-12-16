---
title: End-to-End Data Engineering — 18 บทเรียนบนวงจรชีวิตข้อมูลเดียว
source: YouTube "Give Me 25 Minutes, I'll Give You 1000+ Hours of Data Engineering Knowledge" — Darshil Parmar (https://www.youtube.com/watch?v=5ubG_ui8cfM) + ภาพปก "End-to-End Data Engineering · Lesson 1-18"
source_date: 2026-12-12
captured: 2026-12-13
type: video
tags: [#data-engineering, #data-lifecycle, #lakehouse, #data-quality]
related: [[2026-12-13-azure-aws-open-source-de-toolkit]], [[2026-12-13-lakehouse-delta-lake-transaction-layer]], [[2026-12-08-data-warehouse-vs-lakehouse]], [[2026-12-03-kafka-consumption-patterns]], [[2026-11-17-medallion-architecture-three-infographics]]
---

# End-to-End Data Engineering — 18 บทเรียนบนวงจรชีวิตข้อมูลเดียว

**Replica TH8 theme:** [2026-12-13-e2e-data-engineering-th8.html](../assets/2026-12-13-e2e-data-engineering-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-e2e-data-engineering-th8.html)

**Infographic:** [2026-12-13-e2e-data-engineering-infographic.html](../assets/2026-12-13-e2e-data-engineering-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-e2e-data-engineering-infographic.html)

## คำถาม
ถ้า ChatGPT หรือ Claude เขียน SQL, PySpark, dbt และ Airflow ให้ได้แล้ว คนทำ data engineering ยังต้องรู้อะไร

## เข้าใจใน 2 นาที
**ฉาก (ตัวอย่างจากวิดีโอ):** แอปสั่งอาหารชื่อ FoodCo เริ่มจากฐานข้อมูล Postgres ของแอปอย่างเดียว ทุกครั้งที่มีอะไรพัง ทีมเพิ่มกล่องใหม่หนึ่งกล่อง:
- รายงานหนักทำให้แอปช้าตอนคนสั่งข้าวเย็นวันศุกร์ จึงแยกที่เก็บสำหรับวิเคราะห์
- dashboard แสดงยอดแค่ครึ่งวัน เพราะงาน transform รันก่อนงานดึงข้อมูลเสร็จ จึงต้องมี orchestrator
- ทีมแอปเปลี่ยนชื่อคอลัมน์ `amount` เป็น `order_amount` โดยไม่บอกใคร เช้าวันจันทร์ CEO เห็นรายได้เป็นศูนย์ จึงต้องมี test, data contract และ observability

**แก่น:** Darshil สรุปหนังสือ *Fundamentals of Data Engineering* (Joe Reis และ Matt Housley) เป็น 18 บทเรียน ทุกบทวางอยู่บนแผนที่เดียว คือวงจรชีวิตข้อมูลห้าขั้น:
- Generation · Storage · Ingestion · Transformation · Serving

ข้างใต้ทุกขั้นมี **undercurrents** คือ security, data management, DataOps, architecture, orchestration และ software engineering

AI เขียนโค้ดแทนได้ แต่การตัดสินใจเชิงออกแบบ (batch หรือ streaming, warehouse หรือ lakehouse, Parquet หรือ CSV, full load หรือ incremental) ยังเป็นของคน และเป็นตัวกำหนดว่าข้อมูลเชื่อถือได้ไหม เครื่องมือเปลี่ยนทุกไม่กี่ปี แต่วงจรชีวิตไม่เปลี่ยน

### 3 เรื่องที่ต้องจำ
1. **ความผิดพลาดใหญ่ของข้อมูลมักเป็นเรื่องการออกแบบ ไม่ใช่ SQL ผิด**
   - วิดีโอยกสามเหตุการณ์:
     - อังกฤษ ต.ค. 2020: ผลตรวจโควิดบวก 15,841 รายหายจากยอดรายวัน เพราะไฟล์ Excel แบบเก่ารับได้ราว 65,000 แถว
     - Unity ปี 2022: ข้อมูลเสียจากลูกค้ารายใหญ่ ทำให้โมเดลโฆษณาเรียนผิด กระทบรายได้ราว 110 ล้านดอลลาร์
     - NASA ปี 1999: สูญยาน 125 ล้านดอลลาร์ เพราะทีมหนึ่งส่งหน่วยอิมพีเรียล อีกทีมอ่านเป็นเมตริก
   - ไม่มีใครเขียน query ผิด และส่วนใหญ่พังแบบเงียบ ไม่มี error แจ้ง
2. **ทุกการตัดสินใจถามได้ด้วยคำถามธุรกิจข้อเดียว**
   - batch หรือ streaming → "คำตอบเก่าได้แค่ไหน" ถ้ารับได้เป็นชั่วโมงใช้ batch ถ้าต้องเป็นวินาทีใช้ streaming
   - full load หรือ CDC → "ต้องเห็นการลบไหม" incremental ด้วย timestamp มองไม่เห็นแถวที่ถูกลบ แต่ CDC อ่านจาก write-ahead log เห็นทุก insert, update, delete
   - ETL หรือ ELT → "ข้อมูลดิบเก็บได้ไหม" ถ้าเก็บได้ให้โหลดดิบแล้ว transform ในคลัง ถ้าต้องปิดข้อมูลส่วนบุคคลก่อนเก็บ ให้ transform ก่อน
3. **Undercurrents คือสิ่งที่กันไม่ให้ระบบพังเงียบ**
   - orchestration: รันตามลำดับ และทุกงานต้อง idempotent คือรันซ้ำแล้วได้ผลเหมือนเดิม จึงย้อนแก้ข้อมูลย้อนหลัง (backfill) ได้ปลอดภัย
   - DataOps: เฝ้าดูสี่อย่างในทุกตาราง คือ freshness · volume · schema · distribution
   - governance: catalog (มีข้อมูลอะไร) · lineage (มาจากไหน ไปไหน) · access control (ใครเห็นอะไร) และสำคัญขึ้นเมื่อ agent เข้ามา query เพราะ agent อ่านทุกอย่างที่ได้สิทธิ์

### เล่าต่อใน 1 นาที
AI เขียน SQL กับ pipeline ให้ได้แล้ว แต่จะถามเราว่า batch หรือ streaming, warehouse หรือ lakehouse และบางครั้งก็เลือกเองโดยไม่ถาม ข้อมูลพังครั้งใหญ่อย่างอังกฤษที่ผลโควิดหายไป 15,841 ราย หรือ Unity ที่เสียรายได้ราว 110 ล้านดอลลาร์ ไม่ได้มาจาก query ผิด แต่มาจากการออกแบบ วิดีโอนี้เอาทุกเรื่องมาวางบนวงจรห้าขั้น คือเกิด เก็บ ดึง แปลง และส่งให้คนใช้ ข้างใต้มีกติกาที่กันไม่ให้พังเงียบ เครื่องมือจะเปลี่ยนไปเรื่อย ๆ แต่ห้าขั้นนี้ยังอยู่

### ทำพรุ่งนี้
เลือกตารางสำคัญหนึ่งตาราง (เช่น ยอดขายรายวัน) แล้วตอบสี่ข้อ: ถ้าข้อมูลมาช้า ใครรู้ ถ้าจำนวนแถวลดครึ่ง ใครรู้ ถ้ามีคอลัมน์เปลี่ยนชื่อ ใครรู้ และถ้าค่าแปลกไป ใครรู้ ข้อที่ตอบว่า "CEO รู้ก่อน" คือจุดที่ต้องเพิ่มการเฝ้าดู

## เจาะลึก

### 18 บทเรียน
| # | ขั้น | บทเรียน | ประโยคจำ |
|---|---|---|---|
| 1 | แผนที่ | ทุกแพลตฟอร์มข้อมูลใช้วงจรเดียวกัน | เครื่องมือเปลี่ยน วงจรไม่เปลี่ยน |
| 2 | Generation | อย่ารันงานวิเคราะห์บนฐานข้อมูลของแอป (OLTP vs OLAP, row vs columnar) | เก็บฐานข้อมูลแอปไว้ให้แอป |
| 3 | Storage | รูปแบบไฟล์กำหนดค่าใช้จ่าย (CSV/JSON vs Parquet vs Avro + partition) | Parquet + partition คือค่าเริ่มต้น |
| 4 | Storage | warehouse แยก storage กับ compute (MPP) | เก็บครั้งเดียว จ่าย compute เมื่อใช้ |
| 5 | Storage | lake เก็บทุกอย่าง (schema on read) แต่กลายเป็น swamp ได้ | เก็บถูก หายง่าย |
| 6 | Storage | lakehouse วางตารางบนไฟล์ (Iceberg/Delta/Hudi: ACID, time travel, schema evolution) | lake ที่ทำตัวเหมือนตาราง |
| 7 | Ingestion | batch หรือ streaming | ถามว่าคำตอบเก่าได้แค่ไหน |
| 8 | Ingestion | full load → incremental → CDC (Debezium) + connector (Fivetran, Airbyte) | จับการเปลี่ยนแปลง ไม่ใช่สำเนา |
| 9 | Ingestion | Kafka คือ log ที่ทุกทีมอ่าน (topic · partition · key · consumer group · replay) | เขียนครั้งเดียว อ่านหลายครั้ง |
| 10 | Transformation | ETL vs ELT | โหลดดิบ แปลงในคลัง ยกเว้นข้อมูลที่ห้ามเก็บดิบ |
| 11 | Transformation | star schema (fact · dimension · grain · SCD type 2) | fact คือเหตุการณ์ dimension อธิบายเหตุการณ์ |
| 12 | Transformation | ขยายด้วย Spark (driver · executor · partition · shuffle · skew) | แบ่งงาน แล้วระวัง shuffle |
| 13 | Transformation | ทำเป็นชั้นและเป็นโค้ด (medallion + dbt + test + Git) | ดิบ สะอาด พร้อมใช้ ทั้งหมดเป็นโค้ด |
| 14 | Serving | ข้อมูลมีค่าเมื่อมีคนใช้ (BI + semantic layer · ML features · reverse ETL · agents) | ส่งให้คน โมเดล และเครื่องมือ |
| 15 | Undercurrent | orchestration (DAG · retry · idempotent · backfill) | input เดิม ได้ผลเดิมทุกครั้ง |
| 16 | Undercurrent | DataOps: pipeline พังเงียบ (test · data contract · observability สี่ด้าน) | จับให้ได้ก่อน CEO |
| 17 | Undercurrent | data management และ security (catalog · lineage · access control + mask PII) | หาเจอ ไว้ใจได้ ปกป้องได้ |
| 18 | รวม | วงจรเต็มด้วยเครื่องมือจริง | วงจรเดิม เครื่องมือจริง |

### Spark ในภาพ
- driver วางแผนงาน ส่วน executor 1–4 เป็นคนทำงาน
- ข้อมูลแบ่งเป็น partition (ชิ้นเล็ก) เครื่อง 100 เครื่องทำ 100 ชิ้นพร้อมกัน
- การ filter ทำในแต่ละ partition ได้ แต่การรวมยอดตามเมืองต้องย้ายข้อมูลข้ามเครือข่าย (shuffle) ซึ่งแพงที่สุด
- ถ้าเมืองหนึ่งมีข้อมูลมากกว่าเมืองอื่นมาก (skew) ทั้งงานจะต้องรอ executor ตัวเดียว

### ต้นฉบับพูด vs เราตีความ
- **ต้นฉบับ:** agent เป็นแค่ผู้ใช้อีกรายหนึ่งในขั้น serving แต่ต้องการข้อมูลที่สะอาด ผ่านการทดสอบ และมีการกำกับ มากกว่าใคร
- **ต้นฉบับ (จากหนังสือ):** ให้ตัดสินใจแบบที่ย้อนกลับได้ เพราะเครื่องมือเปลี่ยนตลอด
- **(ความเห็น):** สำหรับองค์กรไทย บทที่ 16 (พังเงียบ) กับ 17 (ใครเห็นอะไร) มักถูกทำทีหลังสุด แต่เป็นสองบทที่ทำให้ CEO ไว้ใจหรือเลิกเชื่อตัวเลข ควรเริ่มพร้อม pipeline แรก

### มุมวิพากษ์
- 25 นาทีครอบคลุมกว้างแต่ตื้น บทอย่าง streaming (late events, watermark) หรือ data contract ต้องเรียนต่อจริงจัง
- ภาพปกใส่ Kinesis และ BigQuery ไว้ แต่วิดีโอยกตัวอย่าง S3 + Iceberg + Snowflake เป็นหลัก ภาพจึงเป็นตัวอย่างเครื่องมือ ไม่ใช่สถาปัตยกรรมที่แนะนำ
- ผลประโยชน์: ผู้สอนมีคอร์ส data engineering ของตัวเอง (อนุมาน จากช่องที่ขายคอร์ส) แต่วิดีโอนี้อ้างหนังสือของคนอื่นเป็นหลัก

### นำไปใช้
- **หัวหน้าทีม data** · ตัดสินว่าตารางไหนต้องมีการเฝ้าดูสี่ด้าน · วัดจำนวนครั้งที่ผู้ใช้เจอปัญหาข้อมูลก่อนทีม (ต้องวัดก่อน)
- **เจ้าของระบบแอป** · ตัดสิน data contract กับทีม data ก่อนเปลี่ยน schema · วัดจำนวนครั้งที่ pipeline พังเพราะ schema เปลี่ยน
- **ผู้บริหารที่จะใช้ agent ถามข้อมูล** · ตัดสินว่า agent อ่านได้แค่ชั้น gold และคอลัมน์ PII ถูกปิด · วัดสัดส่วนคำตอบของ agent ที่ตรงกับ dashboard

### คนฟังอาจถาม
1. ทีมเล็กต้องมีครบห้าขั้นไหม → มีครบทุกองค์กร ต่างกันแค่ขนาด แม้ Excel + cron ก็คือห้าขั้นนี้
2. ควรเริ่มจาก streaming ไหม → ไม่ ถ้าคำตอบช้าได้เป็นชั่วโมง batch ถูกกว่าและดูแลง่ายกว่า
3. lakehouse แทน warehouse ได้ไหม → หลายงานได้ แต่หลายองค์กรใช้ทั้งสองแบบ ดู [[2026-12-08-data-warehouse-vs-lakehouse]]

## อภิธานศัพท์
| คำ | ความหมาย |
|---|---|
| Data engineering lifecycle | วงจรห้าขั้นของข้อมูล: generation · storage · ingestion · transformation · serving พร้อม undercurrents ข้างใต้ |
| Undercurrents | งานที่อยู่ใต้ทุกขั้น: security · data management · DataOps · data architecture · orchestration · software engineering |
| CDC (Change Data Capture) | อ่านการเปลี่ยนแปลงจาก log ของฐานข้อมูล (write-ahead log) เห็นทุก insert/update/delete ตามลำดับ |
| Idempotent | รันซ้ำกี่ครั้งด้วย input เดิมก็ได้ผลเดิม ทำให้ retry และ backfill ปลอดภัย |
| Data contract | ข้อตกลงระหว่างทีมที่ผลิตข้อมูลกับทีมที่ใช้ ว่ามีคอลัมน์ใด ชนิดใด ความหมายอะไร |
| Shuffle (Spark) | การย้ายข้อมูลข้ามเครือข่ายระหว่าง executor เพื่อรวมกลุ่ม เป็นส่วนที่แพงที่สุดของงาน Spark |
| SCD type 2 | เก็บประวัติ dimension โดยปิดแถวเก่าด้วยวันสิ้นสุด แล้วเพิ่มแถวใหม่ แทนการเขียนทับ |

## ทบทวนความจำ
1. วงจรชีวิตข้อมูลห้าขั้นคืออะไร → generation · storage · ingestion · transformation · serving
2. ทำไมไม่ควรรันรายงานหนักบนฐานข้อมูลแอป → แอปเป็น OLTP เก็บแบบแถว รายงานต้องการ OLAP แบบคอลัมน์ และจะทำให้ลูกค้าจริงช้า
3. incremental load ด้วย timestamp พลาดอะไร → แถวที่ถูกลบ และแถวที่ลืมอัปเดต timestamp
4. การเฝ้าดูสี่ด้านในทุกตารางมีอะไร → freshness · volume · schema · distribution
5. ทำไมงานต้อง idempotent → รันซ้ำหลัง fail ได้โดยไม่ซ้ำข้อมูล และ backfill ย้อนหลังได้ปลอดภัย

## เชื่อมโยง
- [[2026-12-13-azure-aws-open-source-de-toolkit]] — เครื่องมือแปดงานบนสามค่าย
- [[2026-12-13-lakehouse-delta-lake-transaction-layer]] — ชั้น transaction ของ lakehouse (บทที่ 6)
- [[2026-12-08-data-warehouse-vs-lakehouse]] — warehouse vs lakehouse (บทที่ 4–6)
- [[2026-12-03-kafka-consumption-patterns]] — วิธีอ่าน Kafka (บทที่ 9)
- [[2026-11-17-medallion-architecture-three-infographics]] — medallion (บทที่ 13)

## ภาคผนวก
### โครงสร้างภาพ (ปกวิดีโอ)
- มุมซ้ายบน "LESSON 1-18" · มุมขวาบน "YOU CAN BUILD ANYTHING," · หัว "End-to-End Data Engineering" · รอง "10+ Years of Knowledge in 25 Minutes"
- ห้ากล่องต่อด้วยลูกศร: Generation (MongoDB · app events · rider GPS) → Storage (S3 data lake · Iceberg tables · BigQuery) → Ingestion (Debezium CDC · Kinesis · Fivetran · Airbyte) → Transformation (Flink · dbt · Apache Spark · bronze•silver•gold) → Serving (dashboards · ML features · reverse ETL · agents)
- แถบ undercurrents: Airflow · tests · observability · catalog · access control · code in Git
- ล่างซ้าย: Apache Spark — driver (plans the work) → executor 1–4 (the workers) · "partitions = small chunks" · "100 machines · 100 chunks · same time"
- ล่างขวา: Architecture, Pipelines & Scale · Generation, Storage, Ingestion, Serving · Spark, Kafka, dbt, Airflow, S3
- ภาพผู้สอนกับไมโครโฟนมุมซ้ายล่าง

### ตรวจข้อเท็จจริง
| ข้อความ | สถานะ | แหล่ง |
|---|---|---|
| อังกฤษ ต.ค. 2020: 15,841 รายหายจากยอด เพราะข้อจำกัดของไฟล์ Excel | ✅ ยืนยัน (ข่าว) · สาเหตุแถว vs คอลัมน์รายงานต่างกัน และทางการเรียกว่า "file size" · ผู้สัมผัสราว 50,000 รายเป็นการประมาณของสื่อ | [The Register](https://www.theregister.com/2020/10/05/excel_england_coronavirus_contact_error/) · [Computer Weekly](https://www.computerweekly.com/news/252490083/Technical-glitch-causes-nearly-16000-Covid-19-cases-to-go-unreported) |
| Unity 2022 ข้อมูลเสียจากลูกค้ารายใหญ่ กระทบรายได้ราว 110 ล้านดอลลาร์ | ✅ ยืนยัน (earnings call Q1 2022 ของบริษัท) | [Motley Fool transcript](https://www.fool.com/earnings/call-transcripts/2022/05/11/unity-software-inc-u-q1-2022-earnings-call-transcr/) |
| NASA 1999 สูญยาน 125 ล้านดอลลาร์ เพราะหน่วยอิมพีเรียล/เมตริก | ⚠️ ยังไม่ได้ตรวจรอบนี้ (Mars Climate Orbiter เป็นกรณีที่รู้จักกันกว้าง) | — |

## ถ้อยคำจากต้นฉบับ
- ชื่อวิดีโอ: "Give Me 25 Minutes, I'll Give You 1000+ Hours of Data Engineering Knowledge" · ภาพปก: "End-to-End Data Engineering — 10+ Years of Knowledge in 25 Minutes"
- ประโยคจำ (ต่อบท): "Capture changes, not copies." · "Write once, read many times." · "Split the work, watch the shuffle." · "Catch it before the CEO does." · "Find it, trust it, protect it."
- ประโยคที่จำได้: "None of these were SQL problems. Nobody wrote a bad query."
- อ้างอิง: Darshil Parmar, YouTube, 12 ธ.ค. 2026 · อิงหนังสือ *Fundamentals of Data Engineering* (Joe Reis, Matt Housley) และ *Designing Data-Intensive Applications*
