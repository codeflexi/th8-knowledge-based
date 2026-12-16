---
title: Medallion ใน pipeline ข้อมูลขาย — ทำไมต้องมีทั้ง Bronze, Silver และ Gold
source: Diagram medallion sales pipeline (Databricks-style, catalog=ops) + LinkedIn post "Most Data Engineers know Bronze, Silver and Gold…" — ผู้เขียนไม่ระบุ (แนบโดยผู้ใช้)
source_date: unknown
captured: 2026-12-13
type: infographic
tags: [#medallion, #databricks, #data-engineering, #sales]
related: [[2026-11-12-databricks-medallion-architecture-guide]], [[2026-11-17-medallion-architecture-three-infographics]], [[2026-12-13-lakehouse-delta-lake-transaction-layer]], [[2026-12-13-data-engineering-on-aws-core-services]], [[2026-12-13-gold-is-not-the-finish-line]], [[2026-12-16-testing-data-pipelines-seven-layers]]
---

# Medallion ใน pipeline ข้อมูลขาย — ทำไมต้องมีทั้ง Bronze, Silver และ Gold

**Replica TH8 theme:** [2026-12-13-medallion-sales-th8.html](../assets/2026-12-13-medallion-sales-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-medallion-sales-th8.html)

**Infographic:** [2026-12-13-medallion-sales-infographic.html](../assets/2026-12-13-medallion-sales-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-medallion-sales-infographic.html)

## คำถาม
data engineer ส่วนใหญ่รู้ชื่อ Bronze, Silver, Gold แต่ทำไมต้องมีครบสามชั้น ทำ dashboard จากข้อมูลดิบเลยไม่ได้หรือ

## เข้าใจใน 2 นาที
**ฉาก (ตัวอย่างสมมติ):** บริษัทจัดจำหน่ายแห่งหนึ่งดึงข้อมูลขายจากสามแหล่ง: ไฟล์ลูกค้าบน cloud storage, รายการขายแบบ streaming ผ่าน Kafka และข้อมูล account, opportunity, lead จาก Salesforce เช้าวันหนึ่งรายการขายชุดหนึ่งเข้ามาซ้ำด้วย order ID เดิม และบางแถวไม่มีรหัสลูกค้า ถ้าทำ dashboard จากข้อมูลดิบ ยอดขายเดือนนี้จะเกินจริง ใน medallion: **Bronze** เก็บรายการตามที่เข้ามาทั้งหมด (ย้อนประมวลผลได้) · **Silver** ตัดรายการซ้ำ จัดการค่าว่าง ปรับรูปแบบวันที่ ตรวจคุณภาพ แล้ว join ลูกค้ากับรายการขาย · **Gold** สรุปยอดขายรายเดือนตามภูมิภาคและหมวดสินค้า ทีมขายจึงใช้ตัวเลขที่เชื่อถือได้

**แก่น:** medallion คือการยกระดับคุณภาพข้อมูลทีละชั้น ไม่ใช่แค่สร้างสาม schema Bronze = ข้อมูลดิบ · Silver = ข้อมูลที่เชื่อถือได้ · Gold = ข้อมูลพร้อมใช้ทางธุรกิจ แผนภาพแสดงตัวอย่างจริงใน catalog เดียว (ops) แยก schema bronze / silver / gold

### 3 เรื่องที่ต้องจำ
1. **Bronze: เก็บของจริงไว้ก่อน** — รับข้อมูลจากแหล่ง เก็บต้นฉบับ แปลงให้น้อยที่สุด เป็นจุดเริ่มที่เชื่อถือได้เมื่อต้องประมวลผลใหม่ ในแผนภาพ: customers_raw (cloud storage) · transactions_raw (Kafka) · accounts_raw, opportunities_raw, leads_raw (Salesforce) ในฉาก: รายการซ้ำยังอยู่ครบใน transactions_raw
2. **Silver: ทำให้เชื่อได้ แล้วค่อยรวม** — ตัดซ้ำ จัดการ NULL ปรับวันที่ ตรวจคุณภาพ join เมื่อจำเป็น ในแผนภาพ: ห้าตาราง _cleaned แล้วรวมเป็น customer_transactions (ลูกค้า + รายการขาย) และ account_opportunities (account + opportunity) ในฉาก: order ID ซ้ำถูกตัดที่ transactions_cleaned
3. **Gold: ตอบคำถามธุรกิจ** — สรุป สร้าง metric เตรียมสำหรับรายงานและ analytics ปรับให้อ่านเร็ว ในแผนภาพ: customer_spending · account_performance · sales_pipeline_summary (ใช้ leads_cleaned ด้วย) แล้ว customer_spending กับ account_performance รวมเป็น business_summary ในฉาก: ยอดขายรายเดือนตามภูมิภาคไม่เกินจริงอีก

### เล่าต่อใน 1 นาที
"medallion มีสามชั้น Bronze เก็บข้อมูลตามที่เข้ามา Silver ทำความสะอาดและรวม Gold สรุปให้ธุรกิจใช้ ตัวอย่างคือข้อมูลขายจาก cloud storage, Kafka และ Salesforce วันหนึ่งรายการขายซ้ำด้วย order ID เดิม Bronze เก็บไว้ครบ เผื่อต้องย้อนดู Silver ตัดซ้ำและเติมข้อมูลลูกค้า แล้ว join เป็น customer_transactions Gold สรุปเป็นยอดใช้จ่ายของลูกค้า ผลงาน account และ pipeline การขาย สุดท้ายเป็น business summary ถ้าข้ามไปทำ dashboard จากข้อมูลดิบ ยอดขายจะเกินจริง medallion จึงไม่ใช่แค่สาม schema แต่คือการทำให้ข้อมูลเชื่อถือได้ทีละขั้น"

### ทำพรุ่งนี้
เลือก dashboard หนึ่งตัว แล้วไล่ว่ามันอ่านจากชั้นไหน ถ้าอ่านจากข้อมูลดิบ ถามว่ามีการตัดรายการซ้ำที่ไหน

## เจาะลึก

### เส้นทางในแผนภาพ
| แหล่ง | Bronze | Silver | Silver (รวม) | Gold |
|---|---|---|---|---|
| Cloud storage | customers_raw | customers_cleaned | customer_transactions | customer_spending · account_performance · sales_pipeline_summary |
| Kafka | transactions_raw | transactions_cleaned | customer_transactions | 〃 |
| Salesforce | accounts_raw | accounts_cleaned | account_opportunities | 〃 |
| Salesforce | opportunities_raw | opportunities_cleaned | account_opportunities | 〃 |
| Salesforce | leads_raw | leads_cleaned | — | sales_pipeline_summary |
| — | — | — | — | business_summary ← customer_spending + account_performance |

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| Medallion is not just about creating three schemas | ชั้นจะมีความหมายเมื่อมีกติกาคุณภาพและเจ้าของชัดในแต่ละชั้น (ความเห็น) |
| catalog = ops, schema = bronze / silver / gold | เป็นการจัดแบบ Unity Catalog สามชั้นของ Databricks (catalog.schema.table) (อนุมาน) |

### มุมวิพากษ์
- แผนภาพลากเส้นจาก customer_transactions และ account_opportunities ไปรวมก่อนแยกเข้าสาม gold ทำให้ไม่ชัดว่าตาราง gold ไหนใช้อะไรบ้าง
- ตัวอย่างในโพสต์ (ยอดขายตามภูมิภาค) ไม่มีในแผนภาพ
- ข้อดี: ชื่อตารางจริงทำให้เห็นภาพการตั้งชื่อแต่ละชั้น (_raw, _cleaned, ชื่อธุรกิจ)

### นำไปใช้
- **Data engineer** · ตัดสินกติกาคุณภาพที่ Silver · วัดจำนวนแถวที่ถูกตัด (ซ้ำ/ไม่ผ่าน) ต่อวัน
- **Data owner ฝ่ายขาย** · ตัดสินนิยาม metric ใน Gold · วัดจำนวนรายงานที่ใช้ตัวเลขต่างกันสำหรับยอดเดียวกัน (ต้องวัดก่อน)
- **Analytics lead** · ตัดสินว่า dashboard อ่านได้เฉพาะ Gold · วัดสัดส่วน dashboard ที่อ่านจาก Gold

### คนฟังอาจถาม
1. ทำไมไม่ทำความสะอาดตั้งแต่ Bronze → เก็บต้นฉบับไว้เพื่อย้อนประมวลผลเมื่อกติกาเปลี่ยน
2. Silver join ได้ไหม → ได้ เมื่อจำเป็น เช่น customer_transactions
3. ต้องสามชั้นเสมอไหม → แนวคิดคือยกระดับทีละชั้น จำนวนชั้นปรับได้ (ความเห็น)

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Deduplication | ตัดรายการที่ซ้ำกันตามคีย์ | ลบแถวซ้ำ | ยอดไม่เกินจริง | order ID ซ้ำ | ตัดโดยไม่บันทึกว่าตัดอะไร |
| Reprocessing | ประมวลผลข้อมูลชุดเดิมใหม่ด้วยกติกาใหม่ | ทำใหม่จากต้นฉบับ | แก้ย้อนหลังได้ | กติกาภูมิภาคเปลี่ยน | ไม่มีต้นฉบับให้ทำใหม่ |
| Unity Catalog namespace | การอ้างตารางแบบ catalog.schema.table | ที่อยู่สามชั้น | แยกสิทธิ์และชั้นข้อมูลชัด | ops.gold.business_summary | ตั้งชื่อไม่สม่ำเสมอ |

[[glossary#Medallion architecture]] · [[glossary#Data quality dimensions]]

## ทบทวนความจำ
1. สามชั้นคืออะไร → Bronze ข้อมูลดิบ · Silver ข้อมูลเชื่อถือได้ · Gold ข้อมูลพร้อมใช้ทางธุรกิจ
2. Silver ทำอะไรบ้าง → ตัดซ้ำ จัดการ NULL ปรับวันที่ ตรวจคุณภาพ join
3. แหล่งข้อมูลในแผนภาพ → cloud storage · Kafka · Salesforce
4. business_summary มาจากอะไร → customer_spending + account_performance
5. ทำไม Bronze เก็บต้นฉบับ → เป็นจุดเริ่มสำหรับประมวลผลใหม่

## เชื่อมโยง
- [[2026-11-12-databricks-medallion-architecture-guide]] — คู่มือ medallion
- [[2026-11-17-medallion-architecture-three-infographics]] — medallion สามภาพ
- [[2026-12-13-lakehouse-delta-lake-transaction-layer]] — ชั้น transaction ของ Delta
- [[2026-12-13-data-engineering-on-aws-core-services]] — bronze/silver/gold ที่เป็น raw/clean/gold ในภาพนี้
- [[2026-12-13-gold-is-not-the-finish-line]] — Bronze/Silver/Gold ในข้อมูลขาย
- [[2026-12-16-testing-data-pipelines-seven-layers]] — pipeline ยอดขายแบบ medallion ที่ชั้นทดสอบเหล่านี้ไปวางได้

## ภาคผนวก
### โครงสร้างภาพ
พื้นขาว สามกรอบเส้นประมุมมน: Bronze (ทองเข้ม) "catalog = ops, schema = bronze" · Silver (เทา) "schema = silver" · Gold (เหลือง) "schema = gold" · ซ้ายสุดแหล่งสีฟ้า Cloud storage, Kafka, Salesforce (Salesforce แตกสามเส้น) · กล่องชื่อตารางเป็นฟอนต์ monospace · ลูกศรเทา

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง |
|---|---|---|
| หน้าที่ของสามชั้น | ⚠️ แนวคิดมาตรฐาน ไม่ได้ค้นในรอบนี้ ดูโน้ตเดิม | [[2026-11-12-databricks-medallion-architecture-guide]] |

## ถ้อยคำจากต้นฉบับ
- แผนภาพ: Bronze (catalog = ops, schema = bronze): customers_raw · transactions_raw · accounts_raw · opportunities_raw · leads_raw · Silver (catalog = ops, schema = silver): customers_cleaned · transactions_cleaned · accounts_cleaned · opportunities_cleaned · leads_cleaned · customer_transactions · account_opportunities · Gold (catalog = ops, schema = gold): customer_spending · account_performance · sales_pipeline_summary · business_summary · แหล่ง: Cloud storage → customers_raw · Kafka → transactions_raw · Salesforce → accounts_raw, opportunities_raw, leads_raw
- โพสต์: "Would you directly build dashboards using this raw data? Absolutely not!" · Bronze Layer – Raw Data (Ingest data from source systems · Preserve the original data · Apply minimal transformations · Maintain a reliable starting point for reprocessing) · Silver Layer – Cleaned and Validated Data (Remove duplicate records · Handle NULL values · Standardize date formats · Apply data quality checks · Join and integrate datasets where required) · Gold Layer – Business-Ready Data (Create aggregated datasets · Build business-level metrics · Prepare data for reporting and analytics · Optimize datasets for consumption)
- ตัวอย่างในโพสต์: duplicate order IDs and missing customer information → Bronze preserves · Silver cleans and validates · Gold produces monthly sales by region and product category
- คำพูดเด่น: "Bronze = Raw data · Silver = Trusted data · Gold = Business-ready data"
