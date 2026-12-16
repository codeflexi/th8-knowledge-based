---
title: Data Warehouse vs Lakehouse — ล้างก่อนเก็บ หรือเก็บก่อนแล้วค่อยล้าง
source: Data Warehouse vs Lakehouse — Sangram Birje (Technology & AI Transformation Leader) — LinkedIn post + infographic (แนบโดยผู้ใช้)
source_date: unknown
captured: 2026-12-08
type: infographic
tags: [#lakehouse, #data-warehouse, #medallion, #data-architecture]
related: [[2026-11-17-medallion-architecture-three-infographics]], [[2026-11-23-data-modelling-architecture-wheel]], [[2026-12-08-data-engineering-architecture-aws-azure-gcp]], [[2026-11-17-gcp-lakehouse-reference-architecture]], [[2026-12-13-lakehouse-delta-lake-transaction-layer]], [[2026-12-13-azure-aws-open-source-de-toolkit]], [[2026-12-13-end-to-end-data-engineering-18-lessons]]
---

# Data Warehouse vs Lakehouse — ล้างก่อนเก็บ หรือเก็บก่อนแล้วค่อยล้าง

**Replica TH8 theme:** [2026-12-08-data-warehouse-vs-lakehouse-th8.html](../assets/2026-12-08-data-warehouse-vs-lakehouse-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-08-data-warehouse-vs-lakehouse-th8.html)

> **คำถามที่เรื่องนี้ตอบ:** องค์กรเราควรใช้ data warehouse หรือ lakehouse และความต่างข้อเดียวที่ควรจำคืออะไร

## เข้าใจใน 2 นาที
ร้านค้าปลีกแห่งหนึ่งมีสองคำถามในประชุมเดียวกัน ผู้บริหารการเงินถาม "ยอดขายรายภาคเดือนนี้เท่าไร" ส่วนทีมแอปถาม "ทำไมลูกค้าเลิกใช้แอป" คำถามแรกตอบได้เร็วจากข้อมูลขายที่ล้างแล้วใน ERP และ POS คำถามที่สองต้องดู log การกดในแอปที่ไม่เคยมีใครล้าง และถ้าตอนนำเข้าข้อมูลทิ้ง log ไป ก็ตอบไม่ได้เลย (ตัวอย่างสมมติ)

แก่นคือความต่างข้อเดียว: **warehouse ล้างข้อมูลก่อนเก็บ** (ETL ตามรอบ เก็บแต่ข้อมูลมีโครงสร้าง) จึงตอบ SQL ได้เร็วและน่าเชื่อถือ **lakehouse เก็บทุกอย่างก่อน แล้วค่อยล้างเป็นชั้น** (bronze → silver → gold บนตารางแบบเปิดอย่าง Delta หรือ Iceberg) จึงตอบคำถามที่ต้องใช้ข้อมูลดิบได้ และ BI, ML, AI อ่านสำเนาเดียวกัน วันนี้เส้นแบ่งเริ่มจาง จึงควรเลือกตามงาน ไม่ใช่ตามชื่อ

### 3 เรื่องที่ต้องจำ
1. **Warehouse: ล้างก่อน แล้วเสิร์ฟ** — ดึงจาก ERP · CRM · ระบบขาย ผ่าน Extract → Transform → Load ตามรอบ ได้ SQL ที่เร็วและเชื่อได้ สำหรับ dashboard รายงาน และ KPI การเงิน · *ในฉากของเรา:* ยอดขายรายภาคตอบได้ในไม่กี่วินาที แต่ log แอปไม่เคยถูกเก็บ
2. **Lakehouse: เก็บดิบก่อน แล้วกลั่นเป็นชั้น** — log, รูป, CSV/JSON, event ลงที่ bronze แล้วล้างเป็น silver และ gold ถ้ายังไม่ถึง gold ก็กลั่นอีกรอบ · *ในฉากของเรา:* log แอปยังอยู่ ทีมจึงย้อนกลับไปหาสาเหตุลูกค้าเลิกใช้ได้
3. **เลือกตามงาน ไม่ใช่ตามชื่อ** — warehouse ปัจจุบันอ่านตารางแบบเปิดได้ และ lakehouse เสิร์ฟ SQL เร็วสำหรับ BI ได้แล้ว · *ในฉากของเรา:* ถ้างานเกือบทั้งหมดเป็นรายงานการเงิน warehouse ง่ายกว่า ถ้าจะทำ AI กับ log และเอกสาร lakehouse เหมาะกว่า หลายองค์กรใช้ทั้งสองแบบซ้อนกัน

**คำช่วยจำ:** ล้างก่อน · เก็บก่อน · เลือกตามงาน

### ระวัง
- "เก็บทุกอย่าง" ไม่ได้แปลว่าข้อมูลพร้อมใช้ ถ้าไม่มีขั้นกลั่นและเจ้าของข้อมูล lakehouse จะกลายเป็นกองข้อมูลที่ไม่มีใครเชื่อ
- ภาพขีดฆ่า "ML on raw data" ที่ฝั่ง warehouse หมายถึงข้อมูลดิบไม่ได้ถูกเก็บไว้ ไม่ได้แปลว่า warehouse ทำ ML ไม่ได้เลย

### เล่าต่อใน 1 นาที
> warehouse กับ lakehouse ต่างกันข้อเดียวครับ warehouse ล้างข้อมูลก่อนเก็บ ส่วน lakehouse เก็บทุกอย่างก่อนแล้วค่อยล้าง ถามยอดขายรายภาค warehouse ตอบได้เร็วและเชื่อได้ ถามว่าทำไมลูกค้าเลิกใช้แอป ต้องมี log ดิบ ซึ่ง lakehouse เก็บไว้ แล้วกลั่นเป็นชั้น bronze silver gold ให้ BI ML AI อ่านสำเนาเดียวกัน วันนี้สองแบบเริ่มทำงานเหมือนกันมากขึ้น เลยควรถามว่างานเราคืออะไร แล้วค่อยเลือก

### ทำพรุ่งนี้
ทีมข้อมูลแยกคำถามธุรกิจ 10 ข้อที่จะใช้ AI ตอบ ว่าข้อไหนต้องใช้ข้อมูลดิบ (log, เอกสาร, รูป) และตอนนี้ข้อมูลนั้นเก็บไว้หรือถูกทิ้ง

---

## เจาะลึก
### โครงของต้นฉบับ
สองแถวแบบรางรถไฟ: บนคือ **Data Warehouse** (คำถาม query: revenue by region → แล็ปท็อป → ราง ERP/CRM/Sales → วง Extract · Transform · Load รอบหุ่น warehouse → กล่อง Serves: BI dashboards · SQL reports · Finance KPIs · ~~ML on raw data~~) · ล่างคือ **Data Lakehouse** (คำถาม Q: churn from app logs? → แล็ปท็อป → หุ่นชั้นซ้อน "Reads open tables" · catalog · Delta / Iceberg tables ← กล่อง Raw data in: App logs · Images · CSV & JSON · Events → ราง Bronze → Silver → วงเช็ก "Refined to gold?" No: refine again / Yes: BI, ML and AI read one copy) · ปิดด้วย "So a lakehouse adds warehouse features to a data lake."

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| If the data wasn't cleaned and modelled on the way in, it usually isn't there at all | ความเสี่ยงของ warehouse คือคำถามใหม่ที่ไม่ได้วางแผนไว้ตอบไม่ได้ (อนุมาน) |
| BI, ML and AI all read the same single copy | ลดการคัดลอกข้อมูลไปหลายระบบ และลดตัวเลขไม่ตรงกัน แต่ต้องมี governance ที่ชั้น gold (ความเห็น) |
| Many enterprises run a lakehouse with warehouse-style serving on top | สอดคล้องกับ medallion: silver เก็บแบบ vault, gold เสิร์ฟแบบ star (ดู [[2026-11-23-data-modelling-architecture-wheel]]) |
| Pick by workload, not by label | ถามจากคำถามธุรกิจและชนิดข้อมูล แล้วค่อยเลือกผลิตภัณฑ์ (ความเห็น) |

### มุมวิพากษ์
- ภาพทำให้ warehouse ดูเหมือนเก็บแต่ข้อมูลมีโครงสร้าง แต่ warehouse บนคลาวด์หลายตัวรองรับ JSON และอ่าน Iceberg ได้แล้ว ซึ่งผู้เขียนก็ยอมรับในโพสต์
- ไม่ได้พูดถึงต้นทุน ทักษะทีม และการกำกับข้อมูลส่วนบุคคลใน log ดิบ ซึ่งองค์กรไทยต้องคิด
- ภาพวน "Refined to gold? No: refine again" ทำให้ดูเหมือนข้อมูลทุกชิ้นต้องไปถึง gold ในความจริงหลายงาน (เช่น data science) ใช้ silver โดยตรง (ความเห็น)

### นำไปใช้
- **CDO / หัวหน้าทีมข้อมูล** · ตัดสินแพลตฟอร์มตามสัดส่วนงาน BI vs AI · วัดสัดส่วนคำถามที่ต้องใช้ข้อมูลดิบ (ต้องวัดก่อน)
- **ทีม data engineering** · ตัดสินว่าแหล่งไหนเก็บดิบที่ bronze · วัดเวลาจาก bronze ถึง gold ต่อแหล่ง
- **CFO** · ตัดสินว่าตัวเลขการเงินอ่านจากชั้นไหน · วัดว่ารายงานทุกฉบับอ่านจาก gold ชุดเดียวกันไหม

### คนฟังอาจถาม
- *มี warehouse อยู่แล้วต้องย้ายไหม* — ไม่จำเป็น ถ้างานส่วนใหญ่เป็นรายงาน ถ้าจะทำ AI กับข้อมูลดิบ ค่อยเพิ่มชั้น lake ที่ warehouse อ่านได้
- *Delta กับ Iceberg ต่างกันไหม* — เป็นรูปแบบตารางแบบเปิดทั้งคู่ เลือกตามเครื่องมือที่ใช้
- *gold คืออะไร* — ข้อมูลที่พร้อมใช้ทางธุรกิจ นิยามตรงกัน มีเจ้าของ

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Data warehouse | คลังข้อมูลที่ล้างและจัดโครงสร้างก่อนเก็บ | ล้างก่อนเก็บ | ตัวเลขเชื่อได้ ตอบรายงานเร็ว | ยอดขายรายภาค | คำถามใหม่ที่ต้องใช้ข้อมูลดิบตอบไม่ได้ |
| Open table format | รูปแบบตารางเปิดบนไฟล์ที่หลายเครื่องมืออ่านเขียนได้ เช่น Delta, Iceberg | ตารางที่ทุกค่ายเปิดได้ | ลดการติดค่าย ใช้สำเนาเดียว | Iceberg ที่ทั้ง Snowflake และ BigQuery อ่านได้ | คิดว่าเปิดแล้วทุกเครื่องมือรองรับครบทุกฟีเจอร์ |
| Catalog | ทะเบียนว่ามีตารางอะไร อยู่ที่ไหน ใครเข้าถึงได้ | สารบัญของข้อมูล | หาเจอและคุมสิทธิ์ได้ | Unity Catalog, Iceberg REST catalog | มีตารางแต่ไม่มีใครลงทะเบียน |

**คำที่มีอยู่แล้ว:** [[glossary#Lakehouse]] — ใช้คำเดิม

## ทบทวนความจำ
1. ความต่างข้อเดียวระหว่าง warehouse กับ lakehouse → warehouse ล้างก่อนเก็บ lakehouse เก็บก่อนแล้วค่อยล้าง
2. warehouse เสิร์ฟอะไร → BI dashboards · SQL reports · Finance KPIs
3. lakehouse รับข้อมูลดิบอะไร → app logs · images · CSV & JSON · events
4. ถ้ายังไม่ถึง gold ทำอย่างไร → กลั่นอีกรอบ bronze → silver → gold
5. ควรเลือกอย่างไร → ตามงาน ไม่ใช่ตามชื่อ

## เชื่อมโยง
- [[2026-11-17-medallion-architecture-three-infographics]] — รายละเอียด bronze · silver · gold และความผิดพลาดที่พบบ่อย
- [[2026-11-23-data-modelling-architecture-wheel]] — lakehouse + medallion + vault + star ใช้ร่วมกัน
- [[2026-12-08-data-engineering-architecture-aws-azure-gcp]] — warehouse/lakehouse ในห้าชั้นของสามคลาวด์
- [[2026-11-17-gcp-lakehouse-reference-architecture]] — lakehouse บน Google Cloud ด้วย Iceberg
- [[2026-12-13-lakehouse-delta-lake-transaction-layer]] — warehouse vs lakehouse
- [[2026-12-13-azure-aws-open-source-de-toolkit]] — warehouse vs lakehouse
- [[2026-12-13-end-to-end-data-engineering-18-lessons]] — warehouse vs lakehouse (บทที่ 4–6)

## ภาคผนวก
### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| warehouse ปัจจุบันอ่านตารางแบบเปิดได้ (Snowflake, BigQuery อ่านเขียน Iceberg) | ✅ ยืนยัน | Snowflake docs (ทางการ) https://docs.snowflake.com/en/user-guide/tables-iceberg · Google Cloud docs https://docs.cloud.google.com/bigquery/docs/iceberg-external-tables |
| เครื่องมือที่รองรับ Iceberg หลายตัวทำงานบนสำเนาเดียวกันได้ | ✅ ยืนยัน (ตามที่ Google ระบุ) | Google Cloud blog (ผู้ขาย) https://cloud.google.com/blog/products/data-analytics/committing-to-apache-iceberg-with-our-ecosystem-partners |
| warehouse ไม่เหมาะ ML บนข้อมูลดิบ | ⚠️ ความเห็นของผู้เขียน ขึ้นกับว่าเก็บข้อมูลดิบไว้หรือไม่ | — |

### แหล่งอ้างอิง
- Sangram Birje — Data Warehouse vs Lakehouse (โพสต์ LinkedIn + ภาพ)

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว:**
- Title: Data Warehouse vs Lakehouse — One cleans data before storing it. The other stores everything, then cleans it.
- Warehouse: query: revenue by region · ERP · CRM · Sales · Extract · Transform · Load · Serves: BI dashboards · SQL reports · Finance KPIs · ~~ML on raw data~~ · "Cleans and loads data on a schedule, then serves fast, trusted SQL for BI."
- Lakehouse: Q: churn from app logs? · Reads open tables · catalog · Delta / Iceberg tables · Raw data in: App logs · Images · CSV & JSON · Events · Bronze · Silver · Refined to gold? · No: refine again bronze → silver → gold · Yes: BI, ML and AI read one copy
- So a lakehouse adds warehouse features to a data lake. · Today the line is blurring. Pick by workload, not by label.
- Footer: Sangram Birje · Technology & AI Transformation Leader · Data to AI to Growth.

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `A data warehouse cleans data before storing it.`
2. `A lakehouse stores everything first, then cleans it.`
3. `the lakehouse can answer, because the raw data was never thrown away`
4. `Warehouses now read open table formats, and lakehouses now serve fast SQL for BI.`

**อ้างตรง:** "Pick by workload, not by label."
**อ้างอิง:** Sangram Birje · Data Warehouse vs Lakehouse · LinkedIn · ไม่ระบุวันที่
