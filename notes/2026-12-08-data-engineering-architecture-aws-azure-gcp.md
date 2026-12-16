---
title: สถาปัตยกรรม data engineering บน AWS, Azure และ GCP — ชื่อบริการเปลี่ยน แต่ชั้นเหมือนเดิม
source: Data Engineering Architecture Across AWS, Azure, and GCP — Abhisek Sahu — LinkedIn post + infographic
source_date: unknown
captured: 2026-12-08
type: infographic
tags: [#data-engineering, #cloud, #lakehouse, #data-platform]
related: [[2026-12-08-how-data-lineage-works-net-revenue]], [[2026-12-08-analytics-engineering-six-skills]], [[2026-11-12-databricks-medallion-architecture-guide]], [[2026-11-17-gcp-lakehouse-reference-architecture]], [[2026-12-08-six-data-pipeline-types]], [[2026-12-08-data-warehouse-vs-lakehouse]], [[2026-12-09-python-ecosystem-ai-engineers]], [[2026-12-13-data-engineering-on-aws-core-services]], [[2026-12-13-azure-aws-open-source-de-toolkit]]
---

# สถาปัตยกรรม data engineering บน AWS, Azure และ GCP — ชื่อบริการเปลี่ยน แต่ชั้นเหมือนเดิม

**Replica TH8 theme:** [2026-12-08-data-engineering-architecture-aws-azure-gcp-th8.html](../assets/2026-12-08-data-engineering-architecture-aws-azure-gcp-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-08-data-engineering-architecture-aws-azure-gcp-th8.html)

> **คำถามที่เรื่องนี้ตอบ:** ถ้าองค์กรใช้คลาวด์มากกว่าหนึ่งเจ้า หรือกำลังจะย้าย ทีมข้อมูลต้องเรียนใหม่หมดไหม และจะเทียบบริการของแต่ละเจ้าอย่างไร

## เข้าใจใน 2 นาที
กลุ่มค้าปลีกแห่งหนึ่งใช้ AWS อยู่แล้ว แล้วซื้อบริษัทลูกที่ใช้ Azure ผู้บริหารถามว่าต้องจ้างทีมข้อมูลใหม่สำหรับ Azure หรือไม่ ทีมข้อมูลเปิดภาพนี้แล้วตอบว่า งานแต่ละชั้นเหมือนกันทุกอย่าง ต่างกันแค่ชื่อบริการ (ตัวอย่างสมมติ)

แก่นคือ ทุกคลาวด์มีห้าชั้นเรียงกันเหมือนกัน: รับข้อมูลเข้า (ingestion) → เก็บเป็น data lake → ประมวลผลและจัดลำดับงาน → คลังวิเคราะห์ (warehouse / lakehouse) → ให้บริการและ BI ผู้เขียนสรุปว่า ให้เรียนชั้นก่อน แล้วค่อยเรียนว่าแต่ละคลาวด์ทำแต่ละชั้นด้วยบริการอะไร

### 3 เรื่องที่ต้องจำ
1. **ห้าชั้นเหมือนกันทุกคลาวด์** — ingestion · data lake · processing & orchestration · warehouse / lakehouse · serving & BI ถ้ารู้ว่าข้อมูลอยู่ชั้นไหน ก็หาบริการที่เทียบกันได้ · *ในฉากของเรา:* Amazon S3 ของบริษัทแม่ เทียบได้กับ Data Lake Storage Gen2 ของบริษัทลูก
2. **ทุกชั้นมีสองจังหวะ: batch กับ streaming** — ภาพใช้เส้นทึบสำหรับ batch และเส้นประสำหรับ streaming ทุกคลาวด์มีบริการสตรีมแยกไว้: Kinesis + Flink · Event Hubs + Stream Analytics · Pub/Sub + Dataflow · *ในฉากของเรา:* ยอดขายหน้าร้านทุกนาทีไหลผ่านเส้นสตรีม ส่วนงบรายเดือนไหลผ่านเส้น batch
3. **ทิศใหม่คือ lakehouse และ zero-copy** — ตารางรูปแบบเปิดบน object storage (S3 Tables ที่เป็น Iceberg, OneLake ของ Fabric, BigLake) ให้หลายเครื่องมืออ่านข้อมูลชุดเดียวกันได้โดยไม่ต้องคัดลอก (zero-copy) · *ในฉากของเรา:* บริษัทลูกเปิด shortcut จาก OneLake ไปที่ข้อมูลเดิม แทนที่จะคัดลอกทั้งก้อน

**คำช่วยจำ:** รับ · เก็บ · แปลง · วิเคราะห์ · ส่ง — สองจังหวะ batch / stream

### ระวัง
- ในแถว GCP ภาพเขียน "OpenSearch + DynamoDB" ไว้ที่ชั้นให้บริการ ทั้งสองเป็นบริการของ AWS ซึ่งภาพเองวางไว้ในแถว AWS ด้วย บริการฝั่ง GCP ที่ถูกคือ Bigtable, Spanner และ Cloud SQL ที่อยู่บรรทัดล่าง
- ภาพเลือกบริการมาเพียงบางตัว แต่ละคลาวด์มีทางเลือกอื่นอีกมาก และชื่อบริการเปลี่ยนบ่อย

### เล่าต่อใน 1 นาที
> คลาวด์สามเจ้าดูต่างกันเพราะชื่อบริการ แต่โครงข้างในเหมือนกันห้าชั้น รับข้อมูลเข้า เก็บเป็น data lake แปลงและจัดลำดับงาน เก็บในคลังวิเคราะห์ แล้วส่งให้ dashboard หรือแอป ทุกชั้นมีทั้งเส้น batch และเส้นสตรีม และทิศใหม่คือเก็บตารางรูปแบบเปิดไว้ที่เดียว ให้หลายเครื่องมืออ่านได้โดยไม่ต้องคัดลอก ถ้าบริษัทคุณใช้ AWS แล้วต้องดูแลระบบบน Azure เพิ่ม เริ่มจากถามว่าข้อมูลแต่ละตัวอยู่ชั้นไหน แล้วค่อยหาชื่อบริการ

### ทำพรุ่งนี้
ทีมข้อมูลวาดห้าชั้นของแพลตฟอร์มที่ใช้อยู่หนึ่งหน้า ใส่ชื่อบริการจริงลงแต่ละชั้น และทำเครื่องหมายว่าเส้นไหนเป็น batch เส้นไหนเป็นสตรีม

---

## เจาะลึก
### โครงของต้นฉบับ
หัว + ชื่อผู้เขียน → แถบห้าชั้น (Ingestion stream & batch · Data Lake stream & batch · Processing & Orchestration transform & schedule · Warehouse / Lakehouse analytical store · Serving & BI BI + operational DBs) → สามแถบคลาวด์ (AWS · Azure · GCP) แต่ละแถบมีกล่องบริการและเส้นเชื่อม → คำอธิบายเส้น (batch / streaming / zero-copy)

### ตารางเทียบห้าชั้น (ตามภาพ)
| ชั้น | AWS | Azure | GCP |
|---|---|---|---|
| Ingestion | Kinesis Data Streams · Amazon Data Firehose · Amazon MSK (Kafka) · AWS DMS (CDC) | Event Hubs · IoT Hub · Data Factory (ingest + CDC) | Pub/Sub · Datastream (CDC) · Cloud Run functions |
| Data lake | Amazon S3 · Glue Data Catalog (metadata) | Data Lake Storage Gen2 · OneLake (Fabric, zero-copy shortcut) | Cloud Storage · BigLake (table layer) |
| Processing | Managed Service for Apache Flink · AWS Glue (ETL) · Amazon EMR (Spark) | Stream Analytics · Azure Databricks (Spark) | Dataflow (Apache Beam) · Dataproc (Spark) |
| Warehouse / lakehouse | Redshift · S3 Tables (Iceberg) · Athena | Microsoft Fabric (Eventhouse, Lakehouse WH) · Synapse Analytics | BigQuery (serverless WH) |
| Serving & BI | QuickSight · OpenSearch + DynamoDB | Power BI · Azure SQL + Cosmos DB | Looker / Data Studio · Bigtable + Spanner + Cloud SQL |

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| The service names change. The architectural thinking does not. | ชั้นเหมือนกัน แต่ต้นทุน สิทธิ์ และการดูแลต่างกันมาก ย้ายคลาวด์จึงไม่ใช่แค่เปลี่ยนชื่อในแผนภาพ (ความเห็น) |
| ชั้น processing รวม orchestration ไว้ด้วย | ภาพไม่มีบริการจัดตารางงานโดยตรง (เช่น Step Functions / MWAA, Data Factory pipelines, Cloud Composer) ทั้งที่หัวคอลัมน์เขียนว่า schedule (อนุมาน) |
| zero-copy เป็นเส้นแบบหนึ่ง | zero-copy ลดสำเนา แต่ทำให้การดูแลสิทธิ์และ lineage ข้ามเครื่องมือสำคัญขึ้น (ความเห็น) |

### มุมวิพากษ์
- ไม่มีชั้นกำกับดูแล (catalog กลาง สิทธิ์ คุณภาพข้อมูล lineage) ยกเว้น Glue Data Catalog ในฝั่ง AWS
- ไม่บอกเกณฑ์เลือกบริการ เช่น ทำไม Azure ใช้ Databricks แทน Fabric Spark
- เส้นเชื่อมบางเส้นเป็นตัวอย่าง ไม่ใช่สถาปัตยกรรมแนะนำ ห้ามลอกไปใช้ทั้งชุด

### นำไปใช้
- **หัวหน้าสถาปัตยกรรมข้อมูล** · ตัดสินว่าจะใช้มาตรฐานตารางเปิด (เช่น Iceberg / Delta) ร่วมกันข้ามคลาวด์หรือไม่ · วัดจำนวนสำเนาข้อมูลชุดเดียวกันที่มีอยู่ (ต้องวัดก่อน)
- **หัวหน้าทีม data engineering** · ตัดสินว่าทักษะไหนใช้ข้ามคลาวด์ได้ (Spark, SQL, Kafka) และไหนเฉพาะเจ้า · วัดเวลาที่คนใหม่เริ่มส่งงานได้ (ต้องวัดก่อน)

### คนฟังอาจถาม
- **"เลือกคลาวด์ไหนดี"** — ภาพไม่ได้ตอบ ภาพบอกแค่ว่าทุกเจ้าทำห้าชั้นได้ ให้เลือกจากระบบที่มีอยู่ ทักษะทีม และต้นทุน
- **"ต้องมีทั้ง batch และ streaming ไหม"** — ไม่จำเป็น เริ่มจาก batch แล้วเพิ่มสตรีมเมื่อมีการตัดสินใจที่ต้องใช้ข้อมูลภายในไม่กี่นาที

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Data engineering layers | ห้าชั้นของแพลตฟอร์มข้อมูล: ingestion · lake · processing · warehouse/lakehouse · serving | ห้าช่วงที่ข้อมูลเดินผ่าน | เทียบบริการข้ามคลาวด์ได้ | S3 ↔ ADLS Gen2 ↔ Cloud Storage | จำชื่อบริการโดยไม่รู้ว่าอยู่ชั้นไหน |
| Zero-copy (data sharing) | ให้หลายเครื่องมืออ่านข้อมูลชุดเดียวกันโดยไม่คัดลอก | อ่านที่เดิม ไม่ย้าย | ลดค่าเก็บและตัวเลขไม่ตรงกัน | OneLake shortcut | สิทธิ์และ lineage ข้ามเครื่องมือหลุด |
| Operational serving DB | ฐานข้อมูลที่ส่งข้อมูลให้แอปตอบเร็ว คู่กับ BI | ส่งข้อมูลให้แอป ไม่ใช่ให้คนดู | ใช้ข้อมูลวิเคราะห์ในแอปได้ | DynamoDB, Cosmos DB, Bigtable | ใช้คลังวิเคราะห์ตอบแอปโดยตรง ช้าและแพง |

**คำที่มีอยู่แล้ว:** [[glossary#Lakehouse]] · [[glossary#Change Data Capture (CDC)]] · [[glossary#Open table format (Apache Iceberg)]] · [[glossary#Shortcut / Data virtualization]] · [[glossary#BigLake (ปัจจุบันชื่อ Lakehouse)]] · [[glossary#Streaming ingestion]]

## ทบทวนความจำ
1. ห้าชั้นในภาพคืออะไร → ingestion · data lake · processing & orchestration · warehouse/lakehouse · serving & BI
2. บริการสตรีมของแต่ละคลาวด์ → AWS: Kinesis + Flink · Azure: Event Hubs + Stream Analytics · GCP: Pub/Sub + Dataflow
3. ชั้น data lake ของ Azure คืออะไร → Data Lake Storage Gen2 และ OneLake
4. จุดผิดในแถว GCP คืออะไร → OpenSearch + DynamoDB เป็นบริการของ AWS
5. zero-copy ช่วยอะไร → ให้หลายเครื่องมืออ่านข้อมูลชุดเดียวกันโดยไม่คัดลอก

## เชื่อมโยง
- [[2026-11-17-gcp-lakehouse-reference-architecture]] — แถว GCP แบบละเอียด
- [[2026-11-12-databricks-medallion-architecture-guide]] — bronze/silver/gold อยู่ในชั้น lake และ processing ของภาพนี้
- [[2026-12-08-six-data-pipeline-types]] — batch กับ streaming ในภาพ คือสองในหกแบบของ pipeline
- [[2026-12-08-how-data-lineage-works-net-revenue]] — lineage วิ่งผ่านห้าชั้นเดียวกันนี้
- [[2026-12-08-analytics-engineering-six-skills]] — งาน analytics engineering อยู่ช่วง processing ถึง warehouse
- [[2026-12-08-data-warehouse-vs-lakehouse]] — warehouse/lakehouse ในห้าชั้นของสามคลาวด์
- [[2026-12-09-python-ecosystem-ai-engineers]] — หมวด 2 บนคลาวด์
- [[2026-12-13-data-engineering-on-aws-core-services]] — ห้าชั้นเดียวกันบนสามคลาวด์
- [[2026-12-13-azure-aws-open-source-de-toolkit]] — ห้าชั้นเหมือนกันบนสามค่าย

## ภาคผนวก
### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| S3 Tables คือตาราง Iceberg ที่ AWS ดูแลให้ | ✅ ยืนยัน (ประกาศ 3 ธ.ค. 2024) | ผู้ขาย — [AWS What's New](https://aws.amazon.com/about-aws/whats-new/2024/12/amazon-s3-tables-apache-iceberg-tables-analytics-workloads) |
| Managed Service for Apache Flink | ✅ ยืนยัน (เปลี่ยนชื่อจาก Kinesis Data Analytics ส.ค. 2023) | ผู้ขาย — [AWS News Blog](https://aws.amazon.com/blogs/aws/announcing-amazon-managed-service-for-apache-flink-renamed-from-amazon-kinesis-data-analytics) |
| "Looker / Data Studio" | ✅ ชื่อ Data Studio ใช้ได้ (Google เปลี่ยนเป็น Looker Studio ในปี 2022 แล้วกลับมาใช้ Data Studio ในปี 2026) | ผู้ขาย — [Google Cloud blog](https://cloud.google.com/blog/products/data-analytics/looker-studio-is-data-studio) |
| OpenSearch + DynamoDB อยู่ในแถว GCP | ❌ ทั้งสองเป็นบริการของ AWS (ภาพเองวางไว้ในแถว AWS) | ภาพต้นฉบับ |
| Cloud Run functions (ชื่อใหม่ของ Cloud Functions) | ⚠️ ยังไม่ได้ตรวจในรอบนี้ | — |

### แหล่งอ้างอิง
- AWS S3 Tables: https://aws.amazon.com/about-aws/whats-new/2024/12/amazon-s3-tables-apache-iceberg-tables-analytics-workloads
- AWS Flink rename: https://aws.amazon.com/blogs/aws/announcing-amazon-managed-service-for-apache-flink-renamed-from-amazon-kinesis-data-analytics

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว:**
- หัว: DATA ENGINEERING ARCHITECTURE ACROSS AWS, AZURE, AND GCP · Abhisek Sahu
- แถบชั้น: Ingestion (stream & batch) · Data Lake (stream & batch) · Processing & Orchestration (transform & schedule) · Warehouse / Lakehouse (analytical store) · Serving & BI (BI + operational DBs)
- AWS: Kinesis Data Streams · Amazon Data Firehose · Amazon MSK (managed Kafka) · AWS DMS (CDC) · Amazon S3 (data lake) · Glue Data Catalog (metadata) · Managed Service for Apache Flink · AWS Glue (ETL) · Amazon EMR (Spark) · Amazon Redshift · S3 Tables (Iceberg) · Amazon Athena · Amazon QuickSight (BI) · OpenSearch + DynamoDB (serving)
- Azure: Azure Event Hubs · Azure IoT Hub · Azure Data Factory (ingest + CDC) · Data Lake Storage Gen2 (zero-copy shortcut) · OneLake (Fabric) · Stream Analytics · Azure Databricks (Spark) · Microsoft Fabric (Eventhouse, Lakehouse WH) · Azure Synapse Analytics · Microsoft Power BI (BI) · Azure SQL + Cosmos DB (serving)
- GCP: Cloud Run functions · Pub/Sub · Datastream (CDC) · Cloud Storage · BigLake (table layer) · Dataflow (Apache Beam) · Dataproc (Spark) · BigQuery (serverless WH) · Looker / Data Studio (BI) · OpenSearch + DynamoDB · Bigtable + Spanner + Cloud SQL
- คำอธิบายเส้น: batch / standard flow · streaming / real-time · zero-copy / optional

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `The cloud changes.` — แปล: คลาวด์เปลี่ยนได้
2. `the same core layers appear again and again` — แปล: ชั้นหลักชุดเดิมปรากฏซ้ำแล้วซ้ำอีก
3. `Learn the layers first.` — แปล: เรียนชั้นก่อน
4. `Then learn how each cloud implements them.` — แปล: แล้วค่อยเรียนว่าแต่ละคลาวด์ทำแต่ละชั้นอย่างไร
5. `BI + operational DBs` — แปล: BI และฐานข้อมูลสำหรับแอป

**อ้างตรง:** "The service names change. The architectural thinking does not."
**อ้างอิง:** Abhisek Sahu · Data Engineering Architecture Across AWS, Azure, and GCP · LinkedIn post (ภาพและข้อความที่ผู้ใช้แนบ) · บันทึก 2026-12-08
