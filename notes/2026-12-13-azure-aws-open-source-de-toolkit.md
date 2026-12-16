---
title: Azure vs AWS vs Open Source — ชุดเครื่องมือ data engineering แปดงาน
source: Infographic + LinkedIn post "Azure vs AWS vs Open Source: A Data Engineering Toolkit" — ผู้เขียนไม่ระบุ (แนบโดยผู้ใช้; ภาพระบุว่าตรวจกับเอกสาร Microsoft Learn และ AWS เดือน ธ.ค. 2026)
source_date: 2026-12
captured: 2026-12-13
type: infographic
tags: [#data-engineering, #azure, #aws, #open-source, #data-platform]
related: [[2026-12-08-data-engineering-architecture-aws-azure-gcp]], [[2026-12-08-data-warehouse-vs-lakehouse]], [[2026-12-13-lakehouse-delta-lake-transaction-layer]], [[2026-11-23-data-modelling-architecture-wheel]], [[2026-12-13-end-to-end-data-engineering-18-lessons]]
---

# Azure vs AWS vs Open Source — ชุดเครื่องมือ data engineering แปดงาน

**Replica TH8 theme:** [2026-12-13-azure-aws-oss-th8.html](../assets/2026-12-13-azure-aws-oss-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-azure-aws-oss-th8.html)

**Infographic:** [2026-12-13-azure-aws-oss-infographic.html](../assets/2026-12-13-azure-aws-oss-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-azure-aws-oss-infographic.html)

## คำถาม
ทีม data ควรเรียน Azure, AWS หรือเครื่องมือ open source และถ้าวันหนึ่งต้องย้ายค่าย จะต้องเริ่มใหม่หมดไหม

## เข้าใจใน 2 นาที
**ฉาก (ตัวอย่างสมมติ):** เครือร้านค้าปลีกไทยแห่งหนึ่งมีทีม data ห้าคน ต้องทำสองงาน:
- ดึงยอดขายจาก POS 800 สาขาทุกคืน
- รับ event คลิกจากแอปแบบเรียลไทม์ เพื่อดูว่าโปรโมชันไหนคนกดมาก

บริษัทแม่ใช้ Azure ส่วนบริษัทลูกที่เพิ่งซื้อมาใช้ AWS หัวหน้าทีมถามว่าต้องทำ pipeline สองชุดที่ไม่เหมือนกันเลยหรือเปล่า

**แก่น:** ภาพเทียบสามค่ายในแปดงานของ data engineering ทุกค่ายมีเครื่องมือครบทุกงาน แค่ชื่อต่างกัน ผู้เขียนบอกว่าไม่มีค่ายไหนดีกว่าในทุกกรณี:
- Azure และ AWS ให้บริการแบบ managed ช่วยลดงานดูแลโครงสร้าง
- open source ให้ความยืดหยุ่น ย้ายค่ายได้ง่าย และควบคุมได้มากกว่า แต่ทีมต้องดูแลเอง

การเลือกขึ้นกับปริมาณข้อมูล ความหน่วงที่รับได้ ต้นทุนโครงสร้าง สถาปัตยกรรมที่มีอยู่ และความชำนาญของทีม ข้อสำคัญที่สุดคือ การเข้าใจแนวคิดสำคัญกว่าการจำชื่อบริการ

### 3 เรื่องที่ต้องจำ
1. **แปดงานเหมือนกันทุกค่าย มีแค่ชื่อที่ต่างกัน**
   - ดึงข้อมูลเป็นชุด · รับ event · ประมวลผล stream · ตั้งเวลา workflow · ประมวลผลข้อมูล · เก็บใน lake · SQL และ warehouse · เฝ้าดูและแจ้งเตือน
   - ในฉาก งานดึงยอดขายจาก POS ทุกคืนคือ batch ingestion ฝั่ง Azure ใช้ Data Factory ฝั่ง AWS ใช้ Glue และฝั่ง open source ใช้ Airbyte
   - สำคัญเพราะเมื่อรู้ว่าต้องทำงานอะไร การย้ายค่ายจะเหลือแค่การหาเครื่องมือที่ทำงานเดียวกัน
2. **ความต่างจริงอยู่ที่ใครเป็นคนดูแล**
   - แถวสุดท้ายของภาพ: Azure ดูแลโดย Microsoft, AWS ดูแลโดย AWS, open source ใช้ฟรีแต่ทีมต้องดูแลเอง
   - ในฉาก ทีมห้าคนที่ต้องดูแล Kafka cluster เอง ต้องมีคนรับสายตอนตีสอง ถ้าใช้ Event Hubs หรือ Kinesis ผู้ให้บริการจะดูแลส่วนนั้นแทน
   - สำคัญเพราะ license ฟรีไม่ได้แปลว่าต้นทุนรวมต่ำ
3. **open source คือภาษากลางของทั้งสองค่าย**
   - หลายบริการของ cloud คือ open source ที่ผู้ให้บริการดูแลให้ เช่น Amazon MSK คือ Kafka, Managed Apache Flink คือ Flink, MWAA คือ Airflow และ Databricks หรือ Fabric Spark คือ Spark
   - ในฉาก ถ้าทีมเก็บข้อมูลใน lake เป็น Delta Lake หรือ Iceberg ทั้งสองบริษัทจะอ่านรูปแบบเดียวกันได้
   - (ความเห็น) เรียนแนวคิดผ่านเครื่องมือ open source ก่อน แล้วค่อยเรียนชื่อบริการของค่ายที่บริษัทใช้

### เล่าต่อใน 1 นาที
มีทีม data ห้าคน บริษัทแม่ใช้ Azure บริษัทลูกใช้ AWS งานที่ต้องทำมีแปดอย่างเหมือนกันทุกค่าย ตั้งแต่ดึงข้อมูล รับ event ประมวลผล ตั้งเวลา เก็บใน lake ไปจนถึง query และเฝ้าดู ที่ต่างกันจริงคือใครเป็นคนดูแล cloud ดูแลให้ ส่วน open source ใช้ฟรีแต่ต้องดูแลเอง และหลายบริการของ cloud ก็คือ open source ที่ผู้ให้บริการดูแลให้ ดังนั้นเรียนแนวคิดก่อนชื่อบริการ ย้ายค่ายเมื่อไรก็ไม่ต้องเริ่มใหม่

### ทำพรุ่งนี้
เขียน pipeline หลักของทีมเป็นแปดแถวตามภาพ ใส่เครื่องมือที่ใช้อยู่ในแต่ละแถว แล้วดูว่าแถวไหนยังว่าง หรือแถวไหนทีมต้องดูแลเองโดยไม่ได้ตั้งใจ

## เจาะลึก

### ตารางเทียบ (ตามภาพ)
| งาน | Azure | AWS | Open source |
|---|---|---|---|
| Batch ingestion | Data Factory | Glue, AppFlow | Airbyte |
| Event streaming | Event Hubs | Kinesis, MSK | Apache Kafka |
| Stream processing | Stream Analytics | Managed Apache Flink | Apache Flink |
| Workflow scheduling | Pipelines | MWAA, Step Functions | Apache Airflow |
| Data processing | Databricks, Fabric Spark | Glue, EMR | Apache Spark |
| Lake storage | Data Lake (ADLS Gen2), OneLake | Amazon S3 | Delta Lake, Iceberg (table format) |
| SQL และ warehouse | Fabric Warehouse | Redshift, Athena | ClickHouse, DuckDB |
| Monitoring | Azure Monitor | CloudWatch | Prometheus, Grafana |
| ใครดูแล | Microsoft | AWS | ทีมเราเอง (license ฟรี) |

### ต้นฉบับพูด vs เราตีความ
- **ต้นฉบับ:** ไม่มีค่ายไหนดีกว่าทุกกรณี เลือกตามปริมาณข้อมูล latency ต้นทุน สถาปัตยกรรมเดิม และความชำนาญทีม และให้เรียนแนวคิดมากกว่าจำชื่อ
- **(อนุมาน):** แถว lake storage ของ open source เทียบคนละชั้นกับอีกสองค่าย Delta Lake และ Iceberg เป็นรูปแบบตาราง (table format) ที่วางบน storage ส่วน ADLS และ S3 คือตัว storage เอง
- **(ความเห็น):** สำหรับองค์กรไทยที่ทีมเล็ก ค่าดูแลระบบเองมักแพงกว่าค่า license ที่ประหยัดได้ ทางกลางคือใช้บริการ managed ของ open source (MSK, MWAA, Databricks) แล้วเก็บข้อมูลในรูปแบบเปิด

### มุมวิพากษ์
- ภาพเป็นตารางชื่อ ไม่ได้บอกความต่างด้านความสามารถ ราคา หรือข้อจำกัด เช่น Athena กับ Redshift ใช้กับงานต่างกันมาก
- โพสต์ไม่ได้ใส่แถว workflow ของ Azure และ AWS แต่ภาพใส่ (Pipelines, MWAA/Step Functions)
- ไม่มี GCP ดูการเทียบสามค่ายใหญ่ได้ที่ [[2026-12-08-data-engineering-architecture-aws-azure-gcp]]
- ไม่ระบุผู้เขียน และไม่มีผลประโยชน์ทับซ้อนที่เห็นได้

### นำไปใช้
- **หัวหน้าทีม data** · ตัดสินว่าแถวไหนใช้ managed แถวไหนดูแลเอง · วัดชั่วโมงดูแลระบบต่อเดือน (ต้องวัดก่อน)
- **สถาปนิกข้อมูล** · ตัดสินรูปแบบตารางกลาง (Delta หรือ Iceberg) ที่ทุกค่ายอ่านได้ · วัดจำนวน pipeline ที่ต้องเขียนใหม่ถ้าย้ายค่าย
- **CIO / การเงิน** · ตัดสินต้นทุนรวม ไม่ใช่แค่ค่า license · วัดค่า cloud รวมค่าแรงดูแลต่อ pipeline

### คนฟังอาจถาม
1. มือใหม่ควรเรียนค่ายไหน → ค่ายที่บริษัทหรือตลาดงานใกล้ตัวใช้ แต่เรียนแนวคิดผ่าน Spark, Kafka, Airflow ไปพร้อมกัน
2. open source ฟรีจริงไหม → license ฟรี แต่ค่าคน ค่าเครื่อง และความเสี่ยงตอนระบบล่มเป็นของเรา
3. Delta กับ Iceberg ต่างกันอย่างไร → ทั้งคู่เป็น table format แบบเปิดที่ให้ ACID บน lake ดู [[2026-12-13-lakehouse-delta-lake-transaction-layer]]

## อภิธานศัพท์
| คำ | ความหมาย |
|---|---|
| Managed service | บริการที่ผู้ให้บริการ cloud ดูแลเครื่อง อัปเดต และสำรองให้ ทีมใช้อย่างเดียว |
| Table format (Delta Lake, Iceberg) | รูปแบบตารางแบบเปิดที่วางบนไฟล์ใน lake ให้มี transaction และ schema เครื่องมือหลายค่ายอ่านได้ |

## ทบทวนความจำ
1. แปดงานของ data engineering ในภาพมีอะไรบ้าง → batch ingestion · event streaming · stream processing · workflow scheduling · data processing · lake storage · SQL/warehouse · monitoring
2. ความต่างสำคัญระหว่าง cloud กับ open source ในภาพคืออะไร → ใครดูแลบริการ
3. Amazon MSK เป็น open source ตัวไหนที่ AWS ดูแลให้ → Apache Kafka
4. ปัจจัยห้าข้อที่ผู้เขียนให้ใช้เลือก → ปริมาณข้อมูล · latency · ต้นทุน · สถาปัตยกรรมเดิม · ความชำนาญทีม
5. Delta Lake/Iceberg ต่างจาก S3/ADLS อย่างไร → เป็น table format บน storage ไม่ใช่ตัว storage

## เชื่อมโยง
- [[2026-12-08-data-engineering-architecture-aws-azure-gcp]] — ห้าชั้นเหมือนกันบนสามค่าย
- [[2026-12-08-data-warehouse-vs-lakehouse]] — warehouse vs lakehouse
- [[2026-12-13-lakehouse-delta-lake-transaction-layer]] — Delta Lake ชั้น transaction
- [[2026-11-23-data-modelling-architecture-wheel]] — วิธีจัดข้อมูลอยู่คนละชั้น
- [[2026-12-13-end-to-end-data-engineering-18-lessons]] — เครื่องมือแปดงานบนสามค่าย

## ภาคผนวก
### โครงสร้างภาพ
- หัว: โลโก้ Azure | AWS | Kafka · "DATA ENGINEERING TOOLKIT" · "Azure vs AWS vs Open Source" · บรรทัดรอง
- ตาราง: คอลัมน์ป้ายเกณฑ์สีกรมท่า + สามคอลัมน์ (Azure ฟ้า · AWS ส้ม · Open source เขียว) หัวตารางกรอบเหลือง
- เก้าแถว: Batch ingestion · Event streaming · Stream processing · Workflow scheduling · Data processing · Lake storage · SQL and warehouse · Monitoring and alerts · Who runs the service
- ท้าย: แหล่งอ้างอิง Microsoft Learn และ AWS docs ตรวจ ธ.ค. 2026

### ตรวจข้อเท็จจริง
| ข้อความ | สถานะ | แหล่ง |
|---|---|---|
| Amazon Managed Service for Apache Flink เป็นบริการปัจจุบัน และ Kinesis Data Analytics for SQL ยุติ 27 ม.ค. 2026 | ✅ ยืนยัน (บล็อก AWS) | [AWS Big Data Blog](https://aws.amazon.com/blogs/big-data/migrate-from-amazon-kinesis-data-analytics-for-sql-to-amazon-managed-service-for-apache-flink-and-amazon-managed-service-for-apache-flink-studio) |
| Azure Stream Analytics ยังให้บริการ | ⚠️ ไม่พบประกาศยุติทั้งบริการ มีแค่ยุติบางส่วน เช่น Power BI output connector (31 ต.ค. 2027) | [Microsoft end of support 2026](https://learn.microsoft.com/en-us/lifecycle/end-of-support/end-of-support-2026) · [AZ466774](https://mc.merill.net/message/AZ466774) |
| ชื่อบริการอื่นในภาพ | ⚠️ ภาพระบุว่าตรวจกับเอกสารทางการ ธ.ค. 2026 ไม่ได้ตรวจซ้ำทีละตัว | — |

## ถ้อยคำจากต้นฉบับ
- หัวเรื่อง: "Azure vs AWS vs Open Source" · "DATA ENGINEERING TOOLKIT"
- บรรทัดรอง: "Cloud services for data engineers, and the free open-source tools that do the same job"
- แถวท้าย: "Managed by Microsoft" · "Managed by AWS" · "Free license, you operate it"
- ประโยคที่จำได้: "learning the underlying concepts matters more than memorizing service names."
- อ้างอิง: LinkedIn post + infographic ไม่ระบุผู้เขียน · "Sources: official Microsoft Learn and AWS docs, checked Dec 2026"
