---
title: Data Engineering บน AWS — 8 บริการหลักทำงานต่อกันอย่างไร
source: Infographic "Data Engineering on AWS" + LinkedIn post "Data Engineering on AWS, Simplified!" — Ashish Joshi (@ashish--joshi) (แนบโดยผู้ใช้)
source_date: unknown
captured: 2026-12-13
type: infographic
tags: [#aws, #data-engineering, #data-lake, #cloud]
related: [[2026-12-08-data-engineering-architecture-aws-azure-gcp]], [[2026-12-13-medallion-sales-pipeline]], [[2026-12-04-data-stack-one-order-journey]]
---

# Data Engineering บน AWS — 8 บริการหลักทำงานต่อกันอย่างไร

**Replica TH8 theme:** [2026-12-13-aws-de-th8.html](../assets/2026-12-13-aws-de-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-aws-de-th8.html)

**Infographic:** [2026-12-13-aws-de-infographic.html](../assets/2026-12-13-aws-de-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-aws-de-infographic.html)

## คำถาม
AWS มีบริการเป็นร้อย ถ้าจะสร้าง data pipeline ต้องรู้ตัวไหนบ้าง และแต่ละตัวต่อกันอย่างไร

## เข้าใจใน 2 นาที
**ฉาก (ตัวอย่างสมมติ):** เครือร้านค้าปลีก 300 สาขาอยากเห็นยอดขายรายชั่วโมง และให้ทีมการตลาดดูพฤติกรรมลูกค้าโดยไม่เห็นเบอร์โทร ทุกบิลจากเครื่อง POS ส่งเข้า **Kinesis** ภายในไม่กี่วินาที Firehose เขียนลง **S3** โฟลเดอร์ raw/ ทุกคืน **Glue** crawler อ่าน schema ลง Data Catalog แล้ว ETL job ล้างข้อมูลเป็น clean/ (Parquet) ส่วนงานหนักอย่างรวมบิลทั้งปีให้ **EMR** รัน Spark ผลสรุปเข้า **Redshift** ให้ dashboard ผู้บริหาร นักวิเคราะห์ที่อยากถามเร็ว ๆ ใช้ **Athena** เขียน SQL ตรงบนไฟล์ S3 **Lake Formation** ซ่อนคอลัมน์เบอร์โทรจากทีมการตลาด และ **MWAA** (Airflow) คุมลำดับทั้งหมดให้รันตามเวลา ลองใหม่เมื่อพัง และแจ้งเตือน

**แก่น:** pipeline บนคลาวด์มีห้างาน ได้แก่ รับเข้า · เก็บ · ประมวลผล · กำกับสิทธิ์ · จัดลำดับ และแต่ละงานมีบริการหลักหนึ่งหรือสองตัว ผู้เขียนแนะนำให้เข้าใจปัญหาที่แต่ละตัวแก้ แทนการจำชื่อบริการ เพราะแนวคิดเดียวกันใช้ได้บน Azure และ Google Cloud

### 3 เรื่องที่ต้องจำ
1. **S3 คือฐานของทุกอย่าง** — เก็บครั้งเดียว แบ่งเป็น raw/ (JSON, CSV, log) · clean/ (Parquet) · gold/ (Iceberg tables) คือ medallion ในรูปโฟลเดอร์ และมี S3 Tables ที่ดูแลตาราง Iceberg ให้ ในฉาก: บิลทุกใบลง raw/ ก่อนเสมอ
2. **เลือกเครื่องประมวลผลตามงาน** — Glue = ETL แบบไม่ต้องดูแลเครื่อง + Data Catalog · EMR = cluster Spark/Hive/Trino สำหรับงานใหญ่ (หรือ EMR Serverless) · Redshift = warehouse แบบ columnar MPP สำหรับ SQL เร็วบนข้อมูลมีโครงสร้าง · Athena = SQL บนไฟล์ใน S3 จ่ายตามข้อมูลที่ scan ในฉาก: รายงานประจำใช้ Redshift คำถามครั้งเดียวใช้ Athena
3. **กำกับสิทธิ์และจัดลำดับเป็นงานของตัวเอง** — Lake Formation ให้สิทธิ์ระดับ database, table, column, row · MWAA = Apache Airflow แบบ managed สำหรับตั้งเวลา ลองใหม่ เฝ้าดู ในฉาก: ทีมการตลาดเห็นตารางลูกค้าแต่คอลัมน์เบอร์โทรถูกปิด

### เล่าต่อใน 1 นาที
"ข้อมูลบน AWS เดินห้าขั้น บิลจากสาขาเข้ามาทาง Kinesis ภายในวินาที ลงที่ S3 ซึ่งเป็นที่เก็บกลาง แบ่ง raw clean gold Glue อ่าน schema และล้างข้อมูล งานใหญ่ส่งให้ EMR รัน Spark ผลสรุปเข้า Redshift ให้ dashboard ส่วนคำถามเฉพาะกิจใช้ Athena ถามไฟล์ใน S3 ตรง ๆ Lake Formation กำหนดว่าใครเห็นคอลัมน์ไหน และ MWAA คุมให้ทุกขั้นรันตามลำดับ ถ้าเข้าใจห้างานนี้ ย้ายไป Azure หรือ GCP ก็แค่เปลี่ยนชื่อบริการ"

### ทำพรุ่งนี้
วาด pipeline ข้อมูลหนึ่งสายของทีมเป็นห้าช่อง (รับเข้า · เก็บ · ประมวลผล · สิทธิ์ · จัดลำดับ) แล้วเขียนว่าแต่ละช่องใช้อะไรอยู่ ช่องไหนว่างคือจุดเสี่ยง

## เจาะลึก

### แปดบริการในภาพ
| # | บริการ | แก้ปัญหาอะไร | รายละเอียดในภาพ | สรุปท้ายการ์ด |
|---|---|---|---|---|
| 1 | Amazon S3 | เก็บข้อมูลทุกแบบในราคาถูก ทนทาน | s3://data-lake: raw/ · clean/ · gold/ + S3 Tables (managed Iceberg, auto-compaction) | store everything once |
| 2 | AWS Glue | รู้ว่ามีข้อมูลอะไร และแปลงโดยไม่ดูแลเครื่อง | Crawlers · Data Catalog · ETL jobs (Spark, Python) · Data Quality | discover, catalog, transform |
| 3 | Amazon Kinesis | รับข้อมูลต่อเนื่องแบบ real time | Apps/IoT/Logs → Data Streams (shard เรียงลำดับ) → Firehose (S3, Redshift) · Flink, Lambda | events in, seconds later |
| 4 | Amazon EMR | ประมวลผลกระจายขนาดใหญ่ | Primary node · Core nodes (compute + HDFS) · Task nodes (compute only) · EMR Serverless | Spark at scale, on demand |
| 5 | Amazon Redshift | SQL เร็วบนข้อมูลมีโครงสร้าง | SQL/BI → Leader node → Compute 1–3 · Serverless · Zero-ETL from Aurora | warehouse SQL at MPP speed |
| 6 | Amazon Athena | ถามไฟล์ใน S3 ด้วย SQL ไม่มี server | SQL → engine (Trino-based) ↔ Glue Catalog + S3 files (Parquet, Iceberg) | query files, no servers |
| 7 | AWS Lake Formation | ใครเห็นอะไร | Analyst (no PII) เห็นคอลัมน์ email ถูกปิดและแถวถูกกรอง · Engineer เห็นทั้งหมด | who sees what |
| 8 | Amazon MWAA | ลำดับ เวลา และการลองใหม่ | @daily · S3 sensor → Glue job → EMR step → Redshift · retries: 3 · alerts · backfills | schedule, retry, monitor |

### ตัวเทียบข้ามคลาวด์ (การ์ด 9 ของภาพ)
| AWS | Azure | GCP | หมายเหตุ |
|---|---|---|---|
| S3 | ADLS Gen2 | Cloud Storage | |
| Kinesis | Event Hubs | Pub/Sub | |
| Glue | Data Factory | Dataflow | Glue รวม catalog + ETL; ตัวเทียบอีกฝั่งเน้น ETL (อนุมาน) |
| EMR | Databricks | Managed Spark | GCP ชื่อเดิมคือ Dataproc (อนุมาน) |
| Redshift | Fabric Warehouse | BigQuery | |
| Lake Formation | Purview | Dataplex | |
| MWAA | Data Factory | Composer | ⚠️ managed Airflow ใน ADF (Workflow Orchestration Manager) หยุดสร้างใหม่ตั้งแต่ 1 ม.ค. 2026 Microsoft แนะนำย้ายไป Apache Airflow job ใน Fabric |

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| Don't just memorize cloud services | จับคู่ "งาน → บริการ" ก่อน แล้วค่อยลงรายละเอียดราคาและข้อจำกัด (ความเห็น) |
| raw/ · clean/ · gold/ | คือ medallion (bronze/silver/gold) บน S3 (อนุมาน) |
| 8 core services | ภาพไม่รวมบริการรอบข้างที่มักต้องใช้ เช่น IAM, CloudWatch, DMS สำหรับดึงจากฐานข้อมูล (ความเห็น) |

### มุมวิพากษ์
- ภาพเขียน "shared 1" ใน Kinesis ควรเป็น "shard 1"
- ตารางเทียบข้ามคลาวด์เป็นแบบคร่าว ๆ บริการแต่ละคู่ทำงานไม่เท่ากันทุกด้าน
- ไม่มีเรื่องต้นทุน: Athena คิดตามข้อมูลที่ scan, Kinesis คิดตาม shard/throughput การเลือกผิดทำให้บิลพุ่ง (ความเห็น)
- ข้อดี: แต่ละการ์ดมีภาพกลไกจริง (node, shard, folder) ไม่ใช่แค่โลโก้

### นำไปใช้
- **Data engineer** · ตัดสินว่างานไหนใช้ Glue / EMR / Redshift / Athena · วัดต้นทุนต่อ pipeline ต่อเดือน (ต้องวัดก่อน)
- **Data owner** · ตัดสินกติกาสิทธิ์คอลัมน์และแถวใน Lake Formation · วัดจำนวนตารางที่มี PII แต่ยังไม่มี column mask
- **Platform lead** · ตัดสินว่าทุก pipeline ต้องอยู่ใน MWAA และมี retry + alert · วัดสัดส่วน job ที่ล้มแล้วแจ้งเตือนอัตโนมัติ

### คนฟังอาจถาม
1. Athena กับ Redshift ต่างกันอย่างไร → Athena ถามไฟล์ใน S3 จ่ายตามที่ scan เหมาะคำถามเฉพาะกิจ · Redshift โหลดเข้า warehouse เหมาะรายงานประจำที่ต้องเร็ว
2. Glue กับ EMR ใช้อะไรดี → Glue ไม่ต้องดูแลเครื่อง เหมาะ ETL ทั่วไป · EMR คุม cluster ได้ละเอียด เหมาะงานใหญ่หรือ engine เฉพาะ
3. ต้องใช้ครบแปดตัวไหม → ไม่จำเป็น pipeline เล็กอาจมีแค่ S3 + Glue + Athena (ความเห็น)

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Shard (Kinesis) | หน่วยความจุของ data stream ที่เก็บ record ตามลำดับ | ช่องทางเข้าของข้อมูลหนึ่งเลน | จำนวน shard กำหนดความเร็วรับและค่าใช้จ่าย | บิลจาก 300 สาขา | shard น้อยไปข้อมูลค้าง มากไปเสียเงินเปล่า |
| Data Catalog (Glue) | ที่เก็บ metadata ของตาราง: schema ที่อยู่ไฟล์ partition | สารบัญของ data lake | ทุกเครื่องมืออ่านตารางเดียวกันได้ | Athena ใช้ catalog ของ Glue | crawler เดา schema ผิดถ้าไฟล์ไม่สม่ำเสมอ |
| MPP (Massively Parallel Processing) | แบ่ง query ให้หลาย node ประมวลผลพร้อมกัน | ช่วยกันคิดหลายเครื่อง | รายงานใหญ่เสร็จเร็ว | Redshift leader + compute nodes | กระจายข้อมูลไม่ดี node เดียวทำงานหนัก |
| Column masking / row filtering | ซ่อนค่าคอลัมน์หรือกรองแถวตามสิทธิ์ผู้ใช้ | เห็นตารางเดียวกันแต่เห็นไม่เท่ากัน | ใช้ข้อมูลได้โดยไม่เปิด PII | email เป็น ////// สำหรับ analyst | ตั้งกติกาที่ตารางหนึ่งแต่ลืมสำเนาอื่น |
| DAG (Airflow) | ลำดับงานที่มีทิศทางและไม่วนกลับ | แผนผังว่าอะไรต้องรันก่อนหลัง | pipeline รันครบตามลำดับ ลองใหม่ได้ | S3 sensor → Glue → EMR → Redshift | ใส่ logic ธุรกิจหนักใน DAG เอง |

[[glossary#Medallion architecture]] · [[glossary#Open table format (Apache Iceberg)]] · [[glossary#Lakehouse]]

## ทบทวนความจำ
1. ห้างานของ pipeline คืออะไร → รับเข้า · เก็บ · ประมวลผล · กำกับสิทธิ์ · จัดลำดับ
2. S3 data lake ในภาพแบ่งกี่โฟลเดอร์ → raw/ (JSON, CSV, logs) · clean/ (Parquet) · gold/ (Iceberg)
3. Athena คิดเงินอย่างไร → ตามข้อมูลที่แต่ละ query scan
4. EMR มี node แบบไหน → Primary · Core (compute + HDFS) · Task (compute only)
5. MWAA คืออะไร → Apache Airflow แบบ managed (รองรับ Airflow 3)

## เชื่อมโยง
- [[2026-12-08-data-engineering-architecture-aws-azure-gcp]] — ห้าชั้นเดียวกันบนสามคลาวด์
- [[2026-12-13-medallion-sales-pipeline]] — bronze/silver/gold ที่เป็น raw/clean/gold ในภาพนี้
- [[2026-12-04-data-stack-one-order-journey]] — data stack ผ่านออร์เดอร์เดียว

## ภาคผนวก
### โครงสร้างภาพ
พื้นครีม หัวเรื่อง "Data Engineering on AWS" (ม่วงเข้ม + ดำ) ในกรอบมนพร้อมโลโก้ AWS · คำโปรยหนึ่งบรรทัด · ป้ายชื่อผู้เขียนพร้อมรูป · ตาราง 3×3 การ์ดมีหมายเลขวงกลมดำ: แถวบน S3 (ส้มอ่อน) · Glue (ฟ้า) · Kinesis (เขียว) · แถวกลาง EMR (ส้ม) · Redshift (ฟ้า) · Athena (เขียว) · แถวล่าง Lake Formation (ส้ม) · MWAA (ฟ้า) · Same Stack Elsewhere (เขียว) · แต่ละการ์ด: ชื่อ + โลโก้มุมขวา · คำอธิบายตัวเอียง · แผนภาพกลไก · เส้นประ · สรุปตัวเอียงท้ายการ์ด

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง |
|---|---|---|
| MWAA รองรับ Airflow 3 | ✅ ประกาศ ต.ค. 2025 และรองรับ 3.3.1 เมื่อ ก.ย. 2026 | [AWS What's New: Airflow 3.0 on MWAA](https://aws.amazon.com/about-aws/whats-new/2025/10/apache-airflow-3-amazon-mwaa) · [MWAA 3.3.1](https://aws.amazon.com/about-aws/whats-new/2026/09/amazon-mwaa-apache-airflow-3-3-1/) (ประกาศผู้ให้บริการ) |
| "Data Firehose" ส่งไป S3, Redshift | ✅ ชื่อปัจจุบันคือ Amazon Data Firehose (เดิม Kinesis Data Firehose เปลี่ยนชื่อ ก.พ. 2024) | [AWS What's New: Amazon Data Firehose](https://aws.amazon.com/about-aws/whats-new/2024/02/amazon-data-firehose-formerly-kinesis-data-firehose) (ประกาศผู้ให้บริการ) |
| S3 Tables: managed Iceberg + auto-compaction | ⚠️ ยังไม่ได้ตรวจในรอบนี้ (ผลค้นพบแต่ compaction ของ Kinesis streaming tables และ Glue) | — |
| ตัวเทียบ MWAA ↔ Azure Data Factory | ⚠️ ล้าสมัยบางส่วน: managed Airflow ใน ADF หยุดสร้างใหม่ 1 ม.ค. 2026 ให้ย้ายไป Fabric | [Microsoft Learn: Workflow Orchestration Manager](https://learn.microsoft.com/azure/data-factory/concept-managed-airflow) (เอกสารผู้ให้บริการ) |
| หน้าที่ของบริการอื่น ๆ (Glue, EMR, Redshift, Athena, Lake Formation) | ⚠️ ยังไม่ได้ตรวจ เป็นคำอธิบายมาตรฐานของผู้เขียน | — |

## ถ้อยคำจากต้นฉบับ
- หัว: "Data Engineering on AWS" · "The core AWS services to ingest, store, process, govern and orchestrate data." · Ashish Joshi @ashish--joshi
- 1 Amazon S3: "Durable object storage at near-unlimited scale: the foundation of every AWS data lake." · s3://data-lake · raw/ JSON · CSV · logs · clean/ Parquet · gold/ Iceberg tables · S3 Tables managed Iceberg auto-compaction · "store everything once"
- 2 AWS Glue: "Serverless data integration: crawlers, a central Data Catalog and Spark-based ETL jobs." · Crawlers infer schemas · Data Catalog metadata store · ETL jobs Spark, Python · Data Quality rules + alerts · "discover, catalog, transform"
- 3 Amazon Kinesis: "Capture streaming data in real time; Data Firehose delivers it to S3, Redshift and more." · Apps · IoT · Logs · Data Streams · shared 1 (×3) · ordered records · Firehose to S3 · Redshift · Flink · Lambda real-time apps · "events in, seconds later"
- 4 Amazon EMR: "Managed clusters for Spark, Hive and Trino, or EMR Serverless with no cluster at all." · Primary node coordinates · Core nodes compute + HDFS · Task nodes compute only · or EMR Serverless: no cluster to run · "Spark at scale, on demand"
- 5 Amazon Redshift: "Columnar, massively parallel data warehouse for fast SQL over structured data." · SQL · BI clients · Leader node plans queries · Compute 1/2/3 · Serverless option · Zero-ETL from Aurora · "warehouse SQL at MPP speed"
- 6 Amazon Athena: "Serverless SQL over files in S3; you pay only for the data each query scans." · SELECT region, SUM(sales) FROM orders GROUP BY 1; · Trino-based engine · Glue Catalog table schemas · S3 files Parquet · Iceberg · "query files, no servers"
- 7 AWS Lake Formation: "Central permissions for the lake: grant access by database, table, column or row." · Analyst no PII · Engineer full access · column masked rows filtered · Asha ////// EU · Ben ////// US · Chen ////// EU · "who sees what"
- 8 Amazon MWAA: "Managed Apache Airflow (now on Airflow 3) to schedule, retry and monitor pipelines." · @ daily · S3 sensor new files · Glue job clean · EMR step aggregate · Redshift load · alerts · retries: 3 · backfills · "schedule, retry, monitor"
- 9 Same Stack Elsewhere: "Every service on this page has a close equivalent on Azure and Google Cloud." · ตาราง AWS/Azure/GCP (ดูเจาะลึก) · "skills transfer across clouds"
- โพสต์: "Don't just memorize cloud services. Understand the problems they solve and how they fit into a complete data architecture."
- คำพูดเด่น: "The best part? These fundamental concepts are transferable across AWS, Azure, and Google Cloud."
