---
title: Enterprise lakehouse บน Google Cloud — Bronze เก็บความจริง Silver รวมองค์กร Gold ส่งให้ธุรกิจ
source: infographic "Recommended Enterprise Design Patterns Using Google Cloud Technologies" (หัวภาพถูกตัด ไม่ระบุผู้เขียน) + บทความ "Building an Enterprise Data Platform" ที่ผู้ใช้แปะมาพร้อมภาพ
source_date: unknown
captured: 2026-11-17
type: infographic
tags: [#lakehouse, #medallion, #data-architecture, #google-cloud]
related: [[2026-11-17-medallion-architecture-three-infographics]], [[2026-11-12-databricks-medallion-architecture-guide]], [[2026-11-11-medallion-gold-layer-use-case]], [[2026-11-17-self-service-data-platform-ai-agents]], [[2026-11-12-modern-data-platform-meaning-layers]], [[2026-11-17-data-fabric-mesh-knowledge-graph]], [[2026-11-23-data-modelling-architecture-wheel]], [[2026-12-02-ai-skills-context-engineering-data-architecture]], [[2026-12-04-genai-databases-nine-types]], [[2026-12-08-data-engineering-architecture-aws-azure-gcp]], [[2026-12-08-data-warehouse-vs-lakehouse]], [[2026-12-16-twelve-data-architectures-where-context-lives]]
---

# Enterprise lakehouse บน Google Cloud — Bronze เก็บความจริง Silver รวมองค์กร Gold ส่งให้ธุรกิจ

**Infographic:** [gcp-lakehouse-infographic.html](../assets/gcp-lakehouse-infographic.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

**Replica:** [gcp-lakehouse-replica.html](../assets/gcp-lakehouse-replica.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

<!-- ═══ ชั้น 1: สรุปหน้าเดียว ═══ -->
## สรุปหน้าเดียว
**แก่นในประโยคเดียว:** lakehouse ที่ดีไม่ได้วัดจากจำนวน service ที่ใช้ แต่วัดจากว่าแต่ละชั้นมีหน้าที่ชัดหนึ่งอย่าง: Bronze เก็บของจริงไม่แก้, Silver รวมข้อมูลทั้งองค์กรพร้อมประวัติบน open format, Gold จัดรูปให้ธุรกิจใช้เร็วใน BigQuery
**ภาพเปรียบ:** ตลาดไท: รถผักเข้ามาเทลงลานรับของตามสภาพจริง (Bronze) จากนั้นคัดเกรด ติดป้ายแหล่งปลูกและวันเข้า เก็บในห้องเย็นที่ผู้ค้าทุกเจ้าหยิบได้ (Silver) แล้วแพ็กเป็นถุงพร้อมขายตามที่ร้านอาหารแต่ละร้านสั่ง (Gold) ไม่มีใครขายผักจากลานรับของตรง ๆ และไม่มีใครทิ้งบันทึกการรับของ
**จำ 3 ข้อ**
1. **Bronze เก็บความจริง** — raw, immutable, Parquet บน Cloud Storage เพื่อ replay ได้เมื่อกฎธุรกิจเปลี่ยน
2. **Silver รวมองค์กร บน open format** — Iceberg + Data Vault เก็บประวัติและรวมหลายระบบ engine ไหนก็อ่านได้
3. **Gold สร้างตามคนใช้** — star schema หรือ ER ใน BigQuery สำหรับ BI, regulatory, AI โดย platform services (security, governance, quality, cost) ครอบทุกชั้น
**คำช่วยจำ:** "เก็บจริง · รวมเปิด · จัดให้ใช้"
**ภาพรวมเป็นขั้นตอน:** Ingest → Bronze → Silver → Gold → Consumption
**Think on Your Feet (60–90 วินาที)** — โครง: 3 ด้าน
> คำถามที่เจอบ่อยที่สุดตอนออกแบบ lakehouse บน Google Cloud คือ ทำไมไม่โหลดทุกอย่างเข้า BigQuery เลย… คำตอบอยู่ที่สามชั้น… ชั้นแรก Bronze เก็บข้อมูลจากต้นทางแบบไม่แก้ เหมือนบันทึกการรับของที่ตลาดไท ถ้ากฎเปลี่ยนก็ย้อนประมวลใหม่ได้… ชั้นสอง Silver รวมข้อมูลทั้งองค์กรพร้อมประวัติ บน Iceberg ที่ Spark หรือ Trino อ่านได้ด้วย ไม่ผูกกับ engine เดียว… ชั้นสาม Gold จัดเป็น star schema ใน BigQuery ให้ dashboard เร็ว… แต่ละชั้นทำหน้าที่เดียว ถ้าองค์กรคุณมีแค่ BigQuery และไม่มีแผนใช้ engine อื่น ชั้น Silver บน Iceberg อาจเกินจำเป็น… ทีมคุณตอนนี้ ถ้ากฎคำนวณรายได้เปลี่ยน ย้อนประมวลข้อมูลปีที่แล้วได้ไหม
**ทำพรุ่งนี้ได้เลย:** ถามทีมว่า ถ้ากฎธุรกิจข้อหนึ่งเปลี่ยน เราประมวลข้อมูลย้อนหลังจากต้นทางดิบได้ไหม ถ้าไม่ได้ แปลว่ายังไม่มี Bronze ที่แท้จริง
**⚠️ ข้อควรระวัง:** ชื่อผลิตภัณฑ์ในภาพเปลี่ยนแล้ว: Data Catalog ปิดบริการ 1 มิ.ย. 2026 (ย้ายไป Knowledge Catalog) และ BigLake เปลี่ยนชื่อเป็น Lakehouse ตั้งแต่ 20 เม.ย. 2026 · Data Vault เพิ่มตารางและงานออกแบบมาก ไม่คุ้มสำหรับองค์กรที่มีต้นทางไม่กี่ระบบ

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## ต้นฉบับพูดว่า vs ตีความ
**ตอบคำถาม:** จะวาง medallion บน Google Cloud อย่างไร ให้แต่ละชั้นใช้เทคโนโลยีที่เหมาะกับหน้าที่ · **ทำไมตอนนี้:** BigQuery ทำได้เกือบทุกอย่าง จึงมีแรงดึงให้ใส่ทุกอย่างไว้ที่เดียว แล้วผูกกับ engine เดียวและเสียประวัติ
| ต้นฉบับพูดว่า | เราตีความว่า |
|---|---|
| Bronze: Parquet, immutable, partition ตามวันรับเข้าและต้นทาง, schema-on-read | ชั้นนี้คือประกันภัย ไม่ใช่ที่ทำงาน ถ้าไม่มีใครย้อนประมวลได้จริง ชั้นนี้ก็เป็นแค่ที่เก็บของ |
| Silver: Cloud Storage + Iceberg + BigLake + Data Vault + Dataplex | แยก storage, table format, การเข้าถึง, model และ governance ออกจากกัน เปลี่ยนชิ้นหนึ่งได้โดยไม่รื้อทั้งหมด |
| Gold: BigQuery native tables, ER หรือ star schema, row-level security | ส่วนที่ผู้ใช้เห็นเป็นงานออกแบบตามการใช้ ไม่ใช่สำเนาของ Silver |
| ทำไมไม่โหลดทุกอย่างเข้า BigQuery: open format, หลาย engine, ถูกกว่า, แยก storage กับ compute | ข้อโต้แย้งแข็งแรงเมื่อองค์กรใช้หลาย engine จริง แต่ BigQuery เองรองรับ Iceberg managed tables แล้ว ช่องว่างนี้แคบลง |
| Platform services 6 ด้านครอบทุกชั้น | ความปลอดภัยและค่าใช้จ่ายต้องออกแบบตั้งแต่ Bronze ไม่ใช่เพิ่มที่ Gold |

## หลักการสำคัญ
1. **หนึ่งชั้น หนึ่งหน้าที่** — ถ้าชั้นไหนอธิบายหน้าที่ไม่ได้ในประโยคเดียว จะกลายเป็นที่ทิ้งงาน
2. **ประวัติอยู่ที่ Silver** — Gold เปลี่ยนรูปได้บ่อยตามคนใช้ ถ้าประวัติอยู่แค่ใน Gold จะหายเมื่อสร้างใหม่
3. **เปิด format ตรงที่ข้อมูลอยู่นาน** — Bronze และ Silver อยู่เป็นสิบปี ควรอ่านได้โดยไม่ต้องพึ่ง vendor เดียว
4. **ธุรกิจเห็นแค่ data product** — Finance, Risk, Customer 360 ไม่ควรต้องรู้ว่าข้างหลังเป็น Data Vault

## เฟรมเวิร์ก
| ชั้น | เก็บที่ / ใช้อะไร | Model | ออกแบบเพื่อ |
|---|---|---|---|
| Ingest | Datastream (CDC), Storage Transfer, Pub/Sub, Dataflow | — | รับข้อมูลให้ครบ ไม่แปลงเชิงธุรกิจเร็วเกินไป |
| Bronze | Cloud Storage, Parquet | ตามต้นทาง | ต้นทุนต่ำ, immutable, replay |
| Silver | Cloud Storage + Iceberg + BigLake, governance ด้วย Dataplex | Data Vault (hub → link → satellite) | ประวัติครบ, รวมหลายระบบ, schema เปลี่ยนได้ไม่หยุดระบบ |
| Gold | BigQuery native tables | ER (normalized) → star schema → optimized analytics | SQL เร็ว, BI, row-level security |
| Consumption | Looker, Vertex AI, notebooks, APIs | Data products | Finance & FP&A, risk, regulatory, Customer 360, marketing |
**Platform services:** Security (IAM, VPC-SC, CMEK, DLP) · Governance (Dataplex, policy tags, catalog, lineage) · Data quality (rules, profiling, scorecards) · Observability (monitoring, logging, audit logs, alerts) · Cost (lifecycle, reservations, slot management, right-sizing) · Automation (CI/CD, Terraform, Composer, workflows)

## วิเคราะห์ 5 มุม
- **Business:** ข้อมูลกำกับดูแล (IFRS, Basel, SOX) ต้องย้อนดูได้ว่าตัวเลขมาจากไหน ณ วันไหน Silver ที่มีประวัติตอบโจทย์นี้
- **Technology:** ต้องดูแลสาม format (Parquet, Iceberg, BigQuery native) และสอง model (Data Vault, star) ทีมเล็กอาจรับไม่ไหว
- **People:** Data Vault ต้องการคนที่เข้าใจ business key ของทั้งองค์กร หาคนยากกว่าคนทำ star schema
**ถ้าทำได้ จะเห็นอะไรเปลี่ยน:** เปลี่ยนกฎคำนวณแล้วสร้างตัวเลขย้อนหลังได้ในวัน ไม่ใช่เป็นเดือน และย้าย engine ได้โดยไม่ย้ายข้อมูล

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Data Vault | วิธี model ข้อมูลระดับองค์กรด้วย hub (business key), link (ความสัมพันธ์), satellite (รายละเอียดพร้อมเวลา) เพิ่มต้นทางใหม่ได้โดยไม่แก้ของเดิม | ทะเบียนราษฎร์: บัตรประชาชน (hub), ทะเบียนสมรส (link), ประวัติย้ายที่อยู่ (satellite) | ตรวจย้อนหลังได้ว่าข้อมูลเปลี่ยนเมื่อไรและมาจากระบบไหน | ลูกค้าจาก core banking และ CRM ผูกกับ hub ลูกค้าเดียว | ตารางเยอะมาก query ตรงยาก ต้องมี Gold ทับเสมอ |
| Open table format (Apache Iceberg) | ชั้น metadata บนไฟล์ Parquet ที่ให้ ACID, schema evolution, time travel และหลาย engine อ่านเขียนตารางเดียวกันได้ | สมุดบัญชีที่มีหน้าสารบัญ ใครก็เปิดอ่านได้ และรู้ว่าหน้าไหนแก้เมื่อไร | ไม่ผูกกับ vendor เดียว เปลี่ยน engine ได้ | Spark เขียน BigQuery และ Trino อ่านตารางเดียวกัน | หลาย engine เขียนพร้อมกันโดยไม่มี catalog กลาง ตารางเสียได้ |
| BigLake (ปัจจุบันชื่อ Lakehouse) | บริการของ Google Cloud ที่ให้ BigQuery และ engine อื่นเข้าถึงตารางบน Cloud Storage พร้อมสิทธิ์ละเอียด | ประตูเดียวเข้าห้องเย็น มีบัตรผ่านแยกตามชั้นวาง | ใช้ข้อมูลชุดเดียวได้หลายเครื่องมือ โดยคุมสิทธิ์ที่เดียว | ฝ่าย risk ใช้ Spark ฝ่ายขายใช้ BigQuery บนตารางเดียวกัน | เอกสารและ API ยังใช้ชื่อ BigLake ทำให้สับสนเวลาค้น |
| Time travel | query ตารางย้อนไปสถานะ ณ เวลาหรือ snapshot ก่อนหน้า | ดูรูปห้องเย็นเมื่อวานจากกล้องวงจรปิด | ตรวจสอบตัวเลขที่รายงานไปแล้ว และกู้ข้อมูลที่ลบผิด | เปิดยอดสินเชื่อ ณ วันปิดงบไตรมาสก่อน | เก็บ snapshot นานเกินไป ค่า storage บาน |
| Data product | ชุดข้อมูลที่มีเจ้าของ นิยาม คุณภาพ และวิธีใช้ชัด ส่งให้ทีมธุรกิจใช้ได้เลย | ถุงผักแพ็กพร้อมขาย มีป้ายน้ำหนัก วันหมดอายุ ผู้ผลิต | ทีมธุรกิจไม่ต้องรอ data team ทุกครั้ง | "Customer 360" ที่ฝ่ายการตลาดและ call center ใช้ร่วมกัน | ตั้งชื่อ product แต่ไม่มีเจ้าของและ SLA |
**คำที่มีอยู่แล้ว:** [[glossary#Medallion architecture]] — ภาพนี้ระบุเทคโนโลยี GCP ต่อชั้น · [[glossary#Lakehouse]] · [[glossary#Immutable (Bronze)]] · [[glossary#Star schema (Fact / Dimension)]] — Gold ใช้ ER → star → optimized · [[glossary#Schema-on-read / Schema-on-write]] — Bronze ใช้ schema-on-read · [[glossary#Conformed dimension]] — Gold ระบุ conformed & aggregate data

## มุมวิพากษ์
- เป็น "reference ไม่ใช่ blueprint" ตามที่บทความบอกเอง: ห้าชั้นสองโมเดลหลาย format เหมาะกับธนาคารหรือองค์กรที่มีต้นทางมาก องค์กรขนาดกลางอาจใช้ BigQuery อย่างเดียวพร้อม dataset แยกชั้นก็พอ (ความเห็น)
- "ทำไมไม่โหลดเข้า BigQuery" อ่อนลงแล้ว: BigQuery มี Apache Iceberg managed tables ที่เก็บในบัคเก็ตของลูกค้าและ engine อื่นอ่านได้ (ตามเอกสาร Google จากผลค้นหา)
- "Much lower storage cost" ของ Silver เทียบ BigQuery ไม่มีตัวเลข BigQuery มี long-term storage ราคาลดลงเองอยู่แล้ว ต้องคำนวณจริง
- ภาพไม่พูดถึงเวลาแฝง Silver → Gold และค่า compute ของการแปลงซ้ำสองรอบ
- ภาพสะกดหัวกล่องผิด ("CONSUNANCE & CARLLOG" น่าจะเป็น Governance & Catalog) และหัวภาพถูกตัด อาจเป็นภาพที่สร้างด้วย AI ควรใช้บทความประกอบเป็นหลัก

## นำไปใช้
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง (รวมการไม่ทำ) | ตัวชี้วัด (baseline) |
|---|---|---|---|
| ต้องมี Silver บน open format หรือใช้ BigQuery อย่างเดียว | Data platform lead | ทำเกินจำเป็น หรือผูก engine เดียวโดยไม่ตั้งใจ | จำนวน engine ที่ใช้จริงใน 2 ปีข้างหน้า |
| ใช้ Data Vault หรือ model ที่เบากว่า (3NF, star โดยตรง) | Data architect | ทีมดูแลไม่ไหว · ไม่ทำ = ประวัติหายเมื่อสร้าง Gold ใหม่ | จำนวนระบบต้นทาง, % ตารางที่ต้อง audit ย้อนหลัง |
| ทดสอบ replay จาก Bronze | Data engineering lead | ไม่เคยทดสอบ วันที่ต้องใช้จริงทำไม่ได้ | เวลาในการสร้างตัวเลขย้อนหลัง 12 เดือน (ต้องวัด baseline ก่อน) |
| ตั้งงบและ reservation ต่อชั้น | FinOps / platform owner | ค่า compute การแปลงซ้ำสูงกว่าที่คิด | ค่าใช้จ่ายต่อชั้นต่อเดือน |
**ตัวอย่างในบริบทไทย (สมมติ):** ธนาคารขนาดกลางต้องส่งรายงาน IFRS 9 และตอบคำถามผู้ตรวจว่ายอดสำรองไตรมาสก่อนคำนวณจากข้อมูลชุดไหน ทีมเก็บไฟล์ดิบจาก core banking ใน Bronze รวมลูกค้าและสัญญาเป็น Data Vault บน Iceberg ใน Silver แล้วสร้าง star schema ใน BigQuery ให้ฝ่ายความเสี่ยง เมื่อสูตร ECL เปลี่ยน ทีมสร้างตัวเลขย้อนหลังจาก Silver ได้โดยไม่ต้องขอไฟล์จากต้นทางใหม่ ตัวชี้วัดคือเวลาตอบคำถามผู้ตรวจ

## เล่าต่อ
- **ถาม (เข้าใจ):** Silver กับ Gold ต่างกันยังไง ในเมื่อสะอาดทั้งคู่ → **ตอบ:** Silver ออกแบบให้ถูกและครบทั้งองค์กรพร้อมประวัติ Gold ออกแบบให้คนกลุ่มหนึ่งใช้ง่ายและเร็ว Gold สร้างใหม่ได้จาก Silver เสมอ
- **ถาม (ท้าทาย):** แบบนี้ข้อมูลซ้ำสามรอบ แพงขึ้นไหม → **ตอบ:** storage แพงขึ้นบ้าง แต่ object storage ถูก ค่าที่ต้องจับตาคือ compute ของการแปลง และควรตั้ง lifecycle policy ให้ Bronze เก่าย้ายไป class ราคาถูก
- **ถาม (เริ่มยังไง):** มี BigQuery อยู่แล้ว ต้องรื้อไหม → **ตอบ:** ไม่ต้อง เริ่มจากเก็บไฟล์ดิบใน Cloud Storage ให้ replay ได้ และแยก dataset ชั้น Silver/Gold ใน BigQuery ก่อน ค่อยย้าย Silver ไป Iceberg เมื่อมี engine ที่สองจริง

## ทบทวนความจำ
1. ห้าชั้นในภาพคืออะไร → Ingest → Bronze → Silver → Gold → Consumption
2. Silver ใช้เทคโนโลยีและ model อะไร → Cloud Storage + Iceberg + BigLake (governance ด้วย Dataplex) และ Data Vault
3. เหตุผลหลักที่ไม่โหลดทุกอย่างเข้า BigQuery → open format, หลาย engine, ประวัติและการรวมองค์กร, แยก storage กับ compute
4. Data Vault มีสามส่วนอะไร → hub (business key), link (ความสัมพันธ์), satellite (รายละเอียดพร้อมเวลา)
5. ชื่อผลิตภัณฑ์ใดในภาพที่เปลี่ยนแล้ว → Data Catalog ปิด 1 มิ.ย. 2026 ย้ายไป Knowledge Catalog · BigLake เปลี่ยนชื่อเป็น Lakehouse 20 เม.ย. 2026

## เชื่อมโยง
- [[2026-11-17-medallion-architecture-three-infographics]] — หลัก "เก็บไม่แก้ · ล้างที่เดียว · นับที่เดียว" ภาพนี้ใส่เทคโนโลยี GCP และ Data Vault ให้แต่ละชั้น
- [[2026-11-12-databricks-medallion-architecture-guide]] — medallion ฝั่ง Databricks เทียบกับฝั่ง Google Cloud: Delta vs Iceberg, Unity Catalog vs Dataplex
- [[2026-11-11-medallion-gold-layer-use-case]] — Gold ในภาพนี้ก็นิยามด้วย data product ตาม use case
- [[2026-11-17-self-service-data-platform-ai-agents]] — consumption ชั้นสุดท้ายคือจุดที่ data product และ agent มาใช้ข้อมูล
- [[2026-11-12-modern-data-platform-meaning-layers]] — หลัก "แต่ละชั้นต้องมีหน้าที่" ตรงกับ key takeaway ของบทความนี้
- [[2026-11-17-data-fabric-mesh-knowledge-graph]] — platform services ใน lakehouse นั้นทำหน้าที่แบบ fabric (governance, lineage, access)
- [[2026-11-23-data-modelling-architecture-wheel]] — ตัวอย่างจริงของการใช้ร่วมกัน: lakehouse + Data Vault ใน silver + BigQuery ใน gold
- [[2026-12-02-ai-skills-context-engineering-data-architecture]] — ภูเขา mesh และ lakehouse แบบลงรายละเอียด
- [[2026-12-04-genai-databases-nine-types]] — lakehouse อ้างอิง
- [[2026-12-08-data-engineering-architecture-aws-azure-gcp]] — แถว GCP แบบละเอียด
- [[2026-12-08-data-warehouse-vs-lakehouse]] — lakehouse บน Google Cloud ด้วย Iceberg
- [[2026-12-16-twelve-data-architectures-where-context-lives]] — ตัวอย่าง lakehouse

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->
## ภาคผนวก
### ข้อความจากภาพ
**แหล่งภาพ:** ภาพถูกตัดด้านบน เห็นหัวเรื่องบางส่วน "…Recommended Enterprise Design Patterns Using Google Cloud Technologies" และกล่องมุมขวาบนที่อ่านได้แค่ "lock-in · you use · Compliance · you need" [อ่านไม่ออก] · ผู้ใช้แนบบทความ "Building an Enterprise Data Platform" มาด้วย
**แถบขั้นตอน:** 1 Ingest — bring data from any source → 2 Bronze — store raw data (immutable) → 3 Silver — integrate & model enterprise data → 4 Gold — business-ready analytics → 5 Consumption — deliver data products to departments & users
**Source systems:** Core banking systems · Databases · Applications (SaaS) · Files / logs · APIs · IoT / devices · Third party & external data · …and more
**Ingestion services:** Datastream (change data capture) · Cloud Storage Transfer (managed file transfer) · Pub/Sub (streaming ingestion) · Dataflow (stream / batch ingestion)
**Bronze:** Cloud Storage (data lake) · Format: Parquet · Pattern: Immutable · Partitioned by ingestion date / source · Schema-on-read · Retain original data (full fidelity) · Design rationale: lowest storage cost · preserve source data as-is · immutable source of truth · easy replay & reprocessing · supports all downstream use cases · open format accessible by any engine · Best practice: store everything once, keep it raw and immutable
**Silver:** Cloud Storage (storage) · Apache Iceberg (table format) · BigLake (table access) · Data model: Data Vault — Hubs → Links → Satellites · full history & auditability · schema evolution without downtime · handles source system changes · enterprise integration & conformed data · supports multiple downstream use cases · designed for data quality & traceability · กล่องข้าง "CONSUNANCE & CARLLOG" (สะกดเพี้ยน น่าจะเป็น Governance & Catalog — อนุมาน): Dataplex (vendor-neutral) · Catalog · Lineage · Data quality · Policies & access control
**Silver design rationale:** Why Iceberg — open table format · ACID transactions · schema evolution · time travel · works with multiple engines · vendor-neutral · Why BigLake — unified access to data in Cloud Storage · fine-grained security · use with BigQuery, Spark, Trino & more · cost-efficient · Why Data Vault — enterprise-wide integration · historical tracking · handles change · easy to extend · conformed data for many use cases · Best practice: ใช้ Iceberg + Data Vault สร้างมุมมององค์กรเดียวที่เชื่อถือได้และรวมกันแล้ว (เรียบเรียง)
**Gold:** BigQuery (analytics tables) · Data model: ER model / star schema · Normalized (ER model) → Dimensional (star schema) → Optimized analytics · business entities & relationships · star schemas for performance · conformed & aggregate data · optimized for SQL analytics · row-level security & governance · Why BigQuery — serverless fully managed · optimized for SQL analytics · high performance · automatic scaling · cost-efficient · Why ER / star — business-friendly · optimized joins & aggregations · better semantic layer · ideal for BI & dashboards · Best practice: model for the business, use ER/star in BigQuery for fast trusted analytics
**Consumption — data products:** Finance & FP&A (budgeting, forecasting, profitability) · Risk & compliance (credit, market, operational risk) · Regulatory reporting (SOX, IFRS, Basel, statutory reports) · Customer 360 (unified view, segmentation, loyalty) · Marketing analytics (campaign insights, customer acquisition) · Access tools: Looker / Looker Studio · Vertex AI / AI Platform · Notebooks (BigQuery / Vertex AI / Colab) · APIs & applications
**Why not load everything directly to BigQuery? — Silver (Iceberg on Cloud Storage) vs Gold (BigQuery native):** Silver: open format (vendor neutral) · works with multiple engines · much lower storage cost · handles large historical data efficiently · ideal for integration & transformation · not data vault modeling [ข้อความในภาพอาจตั้งใจเป็น "Native Data Vault modeling" — อนุมาน] · decouples storage from compute · Gold: optimized for SQL analytics & BI · high-performance serverless engine · automatic scaling & concurrency · advanced features (partitioning, pruning, clustering, materialized views) · best for dashboards, reporting & ad hoc queries · designed for business consumption
**Platform services (apply to all layers):** Security — IAM, VPC Service Controls, CMEK, DLP · Governance — Dataplex, policy tags, data catalog, lineage · Data quality — Dataplex data quality, quality rules, data profiling, quality scorecards · Observability — Cloud Monitoring, Cloud Logging, audit logs, alert policies · Cost optimization — lifecycle policies, reservations, slot management, right-sizing · Automation — CI/CD, Terraform (IaC), Cloud Composer, workflows
**โครงสร้างภาพ:** แถบ 5 ขั้นตัวเลขวงกลมด้านบน ลูกศรซ้ายไปขวา · ใต้แต่ละขั้นเป็นคอลัมน์: เทคโนโลยี → กล่องชั้น (สีส้ม Bronze, เขียว Silver, ม่วง Gold) → design rationale → best practice · Silver กว้างที่สุดเพราะเป็นแกนของข้อเสนอ · แถวล่าง: กล่องน้ำเงิน "why not BigQuery" เทียบ Silver vs Gold และแถบ platform services 6 ด้าน
**สิ่งที่ภาพเพิ่มจากข้อความ:** วางเหตุผลเลือกเทคโนโลยีไว้ใต้แต่ละชั้น และเทียบ Silver กับ Gold ตรง ๆ ให้เห็นว่าคนละหน้าที่

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| Data Catalog เป็นส่วน governance ของแพลตฟอร์ม | ❌ ขัดกับแหล่ง — Data Catalog deprecated 3 ก.พ. 2025 ปิดบริการ 1 มิ.ย. 2026 ให้ย้ายไป Knowledge Catalog (policy tags ไม่ได้ deprecated) | ต้นทาง: [Data Catalog deprecations](https://docs.cloud.google.com/data-catalog/docs/deprecations) |
| BigLake ให้การเข้าถึงตารางแบบรวม | ✅ ยืนยัน แต่ชื่อเปลี่ยน — ตั้งแต่ 20 เม.ย. 2026 BigLake เรียกว่า Lakehouse, BigLake metastore เรียก Lakehouse runtime catalog (API และ IAM ยังใช้ชื่อ BigLake) | ต้นทาง: [Lakehouse release notes](https://docs.cloud.google.com/lakehouse/docs/release-notes) |
| ต้องใช้ Silver บน Iceberg เพราะ BigQuery ไม่เปิด format | ⚠️ อ่อนลง — BigQuery มี Apache Iceberg managed tables เก็บในบัคเก็ตลูกค้า engine อื่นอ่านได้ (เห็นจากผลค้นหาเอกสาร Google ยังไม่ได้เปิดหน้าเต็ม) | ต้นทาง: [Apache Iceberg managed tables](https://docs.cloud.google.com/bigquery/docs/iceberg-tables) |
| Silver "much lower storage cost" เทียบ BigQuery | ⚠️ ยังไม่ได้ตรวจ — ไม่มีตัวเลขในภาพ | — |

### แหล่งอ้างอิง
- infographic ต้นฉบับ และบทความ "Building an Enterprise Data Platform" ที่ผู้ใช้แนบมา (ไม่ระบุผู้เขียน)
- [Data Catalog deprecations — Google Cloud](https://docs.cloud.google.com/data-catalog/docs/deprecations)
- [Lakehouse (formerly BigLake) release notes — Google Cloud](https://docs.cloud.google.com/lakehouse/docs/release-notes)
- [Apache Iceberg managed tables — BigQuery docs](https://docs.cloud.google.com/bigquery/docs/iceberg-tables)
