---
title: Medallion architecture ตามคู่มือ Databricks — แต่ละชั้นทำอะไร ห้ามทำอะไร
source: Medallion lakehouse architecture — Databricks documentation (GCP) — https://docs.databricks.com/gcp/en/lakehouse/medallion
source_date: 2026-10-29 (last updated)
captured: 2026-11-12
type: article
tags: [#data-architecture, #medallion, #databricks, #data-quality, #lakehouse]
related: [[2026-11-11-medallion-gold-layer-use-case]], [[2026-11-12-modern-data-platform-meaning-layers]], [[2026-11-12-sales-e2e-readiness-example]], [[2026-11-11-onelake-five-architecture-patterns]], [[2026-11-16-claude-code-data-engineer]], [[2026-11-17-self-service-data-platform-ai-agents]], [[2026-11-17-medallion-architecture-three-infographics]], [[2026-11-17-gcp-lakehouse-reference-architecture]], [[2026-11-23-data-modelling-architecture-wheel]], [[2026-12-03-etl-elt-dbt-what-changed]], [[2026-12-04-data-stack-one-order-journey]], [[2026-12-08-data-cleaning-eight-steps]], [[2026-12-08-analytics-engineering-six-skills]], [[2026-12-08-data-engineering-architecture-aws-azure-gcp]], [[2026-12-13-lakehouse-delta-lake-transaction-layer]], [[2026-12-13-medallion-sales-pipeline]]
---

# Medallion architecture ตามคู่มือ Databricks — แต่ละชั้นทำอะไร ห้ามทำอะไร

<!-- ═══ ชั้น 1: สรุปหน้าเดียว ═══ -->
## สรุปหน้าเดียว

**แก่นในประโยคเดียว:** Medallion คือการแบ่งข้อมูลเป็นสามชั้นที่คุณภาพสูงขึ้นทีละขั้น — Bronze เก็บดิบเพื่อย้อนตรวจ, Silver ทำให้ถูกต้องและครบ, Gold จัดให้ธุรกิจใช้ — Databricks แนะนำให้ใช้ แต่บอกเองว่าไม่ใช่ข้อบังคับ

**ภาพเปรียบ:** งานสารบรรณของหน่วยงานราชการ หนังสือที่เข้ามาถูกลงทะเบียนรับ ประทับเลขรับ วันเวลา และผู้ส่ง โดยไม่แก้เนื้อหา (Bronze) จากนั้นเจ้าหน้าที่ตรวจว่าครบถ้วนถูกต้อง เรื่องที่ไม่ครบถูกแยกไปกองรอแก้ ไม่ได้ทิ้ง (Silver และ quarantine) สุดท้ายสรุปเสนอผู้บริหารแยกตามฝ่าย (Gold) ถ้าวันหนึ่งสงสัยตัวเลขในบันทึกเสนอ ก็ย้อนไปหาหนังสือต้นฉบับจากเลขรับได้ (ภาพเปรียบ ใช้อธิบายกลไก)

**จำ 3 ข้อ**
1. **Bronze — เก็บให้ครบ ไม่ทำความสะอาด:** เก็บฟิลด์ส่วนใหญ่เป็น string / VARIANT / binary กันโครงสร้างต้นทางเปลี่ยน, ใส่ metadata ว่ามาจากไหน (เช่น ชื่อไฟล์), เป็นแหล่งความจริงสำหรับประมวลผลใหม่และ audit, นักวิเคราะห์ไม่ควร query ตรง
2. **Silver — ทำให้ถูกต้อง แต่ยังไม่รวมค่า:** อ่านจาก Bronze เท่านั้น ห้ามดึงจากต้นทางเข้า Silver ตรง ๆ, ตัดซ้ำ, จัดการค่าว่าง ข้อมูลมาช้าและมาผิดลำดับ, แยกระเบียนที่ไม่ผ่านไปกักไว้ (quarantine), เก็บอย่างน้อยหนึ่งชุดที่ยังไม่ aggregate
3. **Gold — จัดตามธุรกิจ:** dimensional model ที่มีความสัมพันธ์และ measure ชัด, แยก Gold ตาม domain ได้, ใช้ materialized view เก็บค่า aggregate ที่ถูกถามบ่อย, ข้อมูลประวัติปริมาณมากให้อยู่ที่ Silver

**คำช่วยจำ:** "Bronze เก็บครบ · Silver ทำให้ถูก · Gold ทำให้ใช้ — และความสดคือต้นทุน"

**ภาพรวมเป็นขั้นตอน:** แหล่งข้อมูล (cloud storage, Kafka, Salesforce, federation) → Bronze (ดิบ + metadata ที่มา) → Silver (validate, dedupe, cast, join, quarantine) → Gold (dimensional model + materialized view ตาม domain) → BI / ML / แอป

**Think on Your Feet (60–90 วินาที)** — โครง: 3 ด้าน (Triangle)
> คู่มือของ Databricks แบ่ง medallion เป็นสามชั้นตามคำถามว่า "ชั้นนี้มีไว้ให้ใคร" ครับ
> **Bronze** มีไว้ให้วิศวกรและ audit เก็บข้อมูลดิบให้ครบ เก็บเป็นข้อความเพื่อไม่ให้พังเมื่อต้นทางเปลี่ยนโครงสร้าง และบันทึกว่ามาจากไหน นักวิเคราะห์ไม่ควรมาใช้ตรงนี้
> **Silver** มีไว้ให้วิศวกรและนักวิเคราะห์ที่ต้องการข้อมูลละเอียด ทำให้ถูกต้อง ตัดซ้ำ จัดการข้อมูลที่มาช้า และแยกระเบียนเสียไปกักไว้แทนการทิ้งเงียบ ๆ
> **Gold** มีไว้ให้ธุรกิจ จัดเป็น dimensional model ตาม domain และเก็บยอดรวมที่ถูกถามบ่อยไว้ล่วงหน้า
> สุดท้ายคู่มือเตือนว่า ความสดของข้อมูลมีราคา ต่อเนื่องแพงสุด batch ถูกสุด จึงต้องเลือกตามความจำเป็นของแต่ละแหล่ง

**ทำพรุ่งนี้ได้เลย:** เปิด pipeline ที่มีอยู่หนึ่งเส้น แล้วถามสามข้อ: Bronze เก็บชื่อไฟล์และเวลาที่ดึงไหม · Silver ทิ้งระเบียนที่ join ไม่เจอเงียบ ๆ หรือเก็บไว้ให้ตรวจ · ข้อมูลที่ไม่ต้องสดถูกตั้งให้รันแบบต่อเนื่องอยู่หรือเปล่า

**⚠️ ข้อควรระวัง:** เป็นคู่มือของผู้ขาย ตัวอย่างและเครื่องมือผูกกับ Databricks (streaming table, materialized view, Lakehouse Federation) แต่หลักการใช้ได้กับ Fabric และแพลตฟอร์มอื่น · ชื่อ trigger ที่สรุปมา (`Trigger.Available`) อาจเป็น `Trigger.AvailableNow` ต้องดูหน้าเอกสารจริง

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## คำถามที่เรื่องนี้ตอบ และทำไมสำคัญตอนนี้
- **คำถาม:** แต่ละชั้นของ medallion ควรทำอะไร ห้ามทำอะไร ใครใช้ และเลือกความถี่ในการดึงข้อมูลยังไง
- **ทำไมสำคัญตอนนี้:** โน้ตก่อนหน้าในคลังเน้นว่า Gold ต้องนิยามด้วย use case แต่ยังไม่ได้ลงรายละเอียดว่า Bronze และ Silver ทำอะไร คู่มือนี้เติมส่วนนั้น และชี้ช่องว่างที่ตัวอย่าง dbt ในคลังยังไม่ได้ทำ (ความเห็น)

## ต้นฉบับพูดว่า vs ตีความ
| ต้นฉบับพูดว่า (เรียบเรียง) | เราตีความว่า |
|---|---|
| medallion เป็น best practice ที่แนะนำ ไม่ใช่ข้อบังคับ | ผู้ขายเองก็ไม่ได้บอกให้ทำตามแบบเป๊ะ ตรงกับข้อเตือน "อย่าทำ medallion แบบไม่คิด" ในโน้ต Gold layer |
| Bronze เก็บเป็น string / VARIANT / binary และเพิ่ม metadata ที่มา | ความทนทานต่อการเปลี่ยนของต้นทางสำคัญกว่าความสวยงาม และที่มาของข้อมูลคือสิ่งที่ audit ถาม |
| นักวิเคราะห์ไม่ควร query Bronze | Bronze ไม่ใช่ที่ให้บริการ ต้องคุมสิทธิ์ด้วย |
| ห้ามเขียนจากการ ingest เข้า Silver ตรง ๆ | ถ้าต้นทางเปลี่ยนโครงสร้างหรือมีระเบียนเสีย Silver จะพังทั้งชั้น Bronze จึงเป็นกันชน |
| Silver เก็บอย่างน้อยหนึ่งชุดที่ยังไม่ aggregate | รายละเอียดระดับระเบียนต้องอยู่ที่ไหนสักแห่งให้ย้อนกลับมาคำนวณใหม่ได้ |
| ตัวอย่าง Silver: ตัดค่าว่างและ quarantine ระเบียนที่ไม่ผ่าน | ระเบียนเสียต้องถูกเก็บไว้ให้คนตรวจ ไม่ใช่หายไปเงียบ ๆ |
| Gold ใช้ dimensional model, แยกตาม domain ได้, ใช้ materialized view เก็บ aggregate | สอดคล้องกับ star schema ตาม business process ในโน้ตก่อน แต่ต้องคุมไม่ให้ aggregate ใน Gold กลายเป็นสูตร metric ที่สอง (ความเห็น) |
| ข้อมูลประวัติปริมาณมากมักเข้าถึงที่ Silver ไม่ materialize ใน Gold | Gold ไม่ต้องเก็บทุกอย่าง เก็บเฉพาะที่ธุรกิจถามบ่อย |

## หลักการสำคัญ
1. **คุณภาพเพิ่มทีละชั้น** — แต่ละชั้นมีหน้าที่และผู้ใช้ของตัวเอง
2. **Bronze เป็นกันชน** — เก็บตามต้นทาง ไม่ล้ม เมื่อต้นทางเปลี่ยน และย้อนตรวจได้
3. **ไม่ทิ้งระเบียนเงียบ ๆ** — สิ่งที่ไม่ผ่านต้องถูกกักไว้และมีคนดู
4. **รายละเอียดอยู่ที่ Silver** — Gold เก็บเฉพาะที่ธุรกิจใช้บ่อย
5. **Gold ตามธุรกิจ** — dimensional model, measure ชัด, แยกตาม domain ได้
6. **ความสดคือต้นทุน** — เลือกความถี่ตามความต้องการจริงของแต่ละแหล่ง

## เฟรมเวิร์ก
**ตารางสามชั้น (จากคู่มือ)**
| | Bronze | Silver | Gold |
|---|---|---|---|
| หน้าที่ | รับข้อมูลดิบ | ทำความสะอาดและตรวจสอบ | dimensional model และ aggregate |
| ผู้ใช้ | data engineer, data operations, compliance และ audit | data engineer, data analyst, data scientist | business analyst, BI developer, data scientist, ML engineer, ผู้บริหาร, ทีมปฏิบัติการ |
| ทำ | เก็บดิบแบบ append, เก็บเป็น string / VARIANT / binary, เพิ่ม metadata ที่มา | schema enforcement และ evolution, จัดการค่าว่าง, ตัดซ้ำ, จัดการข้อมูลมาช้าและมาผิดลำดับ, ตรวจคุณภาพ, type casting, join | dimensional model + measure, aggregate ตามช่วงเวลาหรือพื้นที่, optimize สำหรับ query และ dashboard |
| ไม่ทำ | ทำความสะอาดหรือ validate มาก | รับข้อมูลจากต้นทางตรง | เก็บประวัติปริมาณมากทั้งหมด |

**ข้อมูลซ้อนหรือกึ่งโครงสร้างใน Silver — 4 ทางเลือก:** VARIANT · JSON string · struct / map / array · แตกเป็นหลายตาราง

**ความถี่ในการดึงข้อมูล vs ต้นทุน**
| แบบ | ต้นทุน | ความหน่วง | วิธีใน Databricks |
|---|---|---|---|
| ต่อเนื่องแบบ incremental | สูงสุด | ต่ำสุด | streaming table หรือ Structured Streaming แบบ continuous |
| incremental ตามรอบหรือตามไฟล์ที่มา | ต่ำลง | สูงขึ้น | trigger ตามเวลา / ตามไฟล์มาถึง / `Trigger.AvailableNow` (อนุมาน) |
| batch + incremental ที่ทำเอง | ต่ำสุด | สูงสุด | `spark.read` + overwrite partition ต้องออกแบบต้นทางให้แบ่ง partition ตามวันเวลา |

**ตัวอย่างในคู่มือ:** catalog `ops` มีสาม schema — `ops.bronze` (ดึงจาก cloud storage, Kafka, Salesforce), `ops.silver` (customer_transactions, account_opportunities, leads_cleaned), `ops.gold` (customer_spending, account_performance, sales_pipeline_summary, business_summary)

## วิเคราะห์ 5 มุม
### Business
- เลือกความสดตามความจำเป็นช่วยคุมค่าใช้จ่าย เช่น SAP รายวัน POS ทุก 15 นาที
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: ค่า compute ลดลงโดยผู้ใช้ไม่รู้สึกว่าช้าลง

### Process
- ต้องมีคนดูแลตาราง quarantine ทุกวัน และมีขั้นตอนส่งระเบียนที่แก้แล้วกลับเข้า Silver
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: ตัวเลขที่ "หายไป" ถูกอธิบายได้

### People
- คุมสิทธิ์ตามผู้ใช้ของแต่ละชั้น นักวิเคราะห์ไม่เข้า Bronze, audit เข้าได้
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: ลดการใช้ข้อมูลดิบผิด ๆ ในรายงาน

### Technology
- Bronze เก็บเป็นข้อความพร้อม metadata, Silver อ่านแบบ streaming สำหรับข้อมูล append-only, Gold ใช้ materialized view
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: pipeline ไม่ล้มทั้งเส้นเมื่อต้นทางเพิ่มคอลัมน์

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Ingestion metadata / Provenance | คอลัมน์ที่บันทึกว่าข้อมูลแถวนี้มาจากไหน เมื่อไหร่ | ตราประทับเลขรับและวันที่ของงานสารบรรณ | ตอบ audit ได้ว่าตัวเลขมาจากไฟล์ไหน | `_source_file`, `_ingested_at`, `_batch_id` | ไม่ใส่ตั้งแต่ Bronze แล้วย้อนตามไม่ได้ |
| Quarantine table | ตารางกักระเบียนที่ไม่ผ่านการตรวจ แทนการทิ้ง | กองหนังสือรอแก้ | ตัวเลขที่หายไปมีคำอธิบาย และแก้แล้วนำกลับได้ | การคืนสินค้าที่หาออร์เดอร์เดิมไม่เจอ | มีตารางแต่ไม่มีใครเปิดดู |
| Late-arriving / out-of-order data | ข้อมูลที่มาถึงช้ากว่าหรือผิดลำดับจากเหตุการณ์จริง | หนังสือลงวันที่เมื่อวานแต่มาถึงวันนี้ | รายงานเดือนที่ปิดไปแล้วอาจต้องปรับ | marketplace ส่งออร์เดอร์ย้อนหลัง 2 วัน | ตัดยอดตามวันที่ดึงเข้า แทนวันที่เกิดจริง |
| Schema evolution | การรองรับเมื่อต้นทางเพิ่มหรือเปลี่ยนคอลัมน์ | แบบฟอร์มเพิ่มช่องใหม่ | pipeline ไม่ล้มเมื่อระบบต้นทางอัปเดต | POS เพิ่มฟิลด์ช่องทางชำระเงิน | ปล่อยให้ Silver รับโครงสร้างใหม่โดยไม่มีคนรู้ |
| VARIANT | ชนิดข้อมูลที่เก็บข้อมูลกึ่งโครงสร้าง (เช่น JSON) โดยไม่ต้องกำหนดโครงสร้างล่วงหน้า | กล่องที่ใส่เอกสารรูปแบบไหนก็ได้ | เก็บข้อมูลต้นทางที่เปลี่ยนบ่อยได้โดยไม่พัง | ใบเสร็จ POS แบบ JSON ใน Bronze | ใช้ VARIANT ต่อถึง Gold จนนักวิเคราะห์ใช้ยาก |
| Materialized view | view ที่เก็บผลลัพธ์ที่คำนวณไว้แล้วและอัปเดตเป็นรอบ | สรุปรายสัปดาห์ที่ทำไว้ล่วงหน้า | dashboard เร็ว ไม่ต้องคำนวณใหม่ทุกครั้ง | ยอดขายรายสัปดาห์ตามสาขา | สูตรใน view ต่างจากสูตรใน semantic layer |
| Lakehouse Federation | การ query ข้อมูลในระบบอื่นโดยไม่ copy เข้ามา | ยืมแฟ้มของหน่วยงานอื่นมาอ่านที่โต๊ะ | เริ่มใช้ข้อมูลได้เร็ว | อ่านตารางจากฐานข้อมูลเดิมขององค์กร | ใช้แทน Bronze ถาวรจนย้อนตรวจไม่ได้ |

คำที่มีแล้ว: [[glossary#Medallion architecture]] · [[glossary#Gold layer]] · [[glossary#Star schema (Fact / Dimension)]] · [[glossary#Mirroring]] · [[glossary#Shortcut / Data virtualization]] — federation ใน Databricks ใกล้กับ shortcut ใน OneLake · [[glossary#Dead-letter queue (DLQ)]] — quarantine table คือแนวคิดเดียวกับ DLQ ในโลกข้อมูล

## ต้องใช้ AI ร่วมด้วยไหม
- **คำตอบสั้น:** ไม่จำเป็น เป็นเรื่องโครงสร้างข้อมูล แต่ AI ช่วยงานรอบ ๆ ได้ และ AI ควรใช้เฉพาะ Gold (ความเห็น)

| งาน | AI ช่วยได้ไหม | เงื่อนไข |
|---|---|---|
| อ่าน JSON ใน Bronze แล้วเสนอโครงสร้าง Silver | ช่วยร่างได้ | คนตัดสินเรื่อง type และการแตกตาราง |
| จัดกลุ่มระเบียนใน quarantine ว่าเสียเพราะอะไร | ช่วยได้ | คนตัดสินว่าจะแก้หรือทิ้ง |
| ตอบคำถามธุรกิจ | ใช้ Gold + semantic layer เท่านั้น | ห้ามให้ agent query Bronze (ตรงกับคู่มือที่บอกว่านักวิเคราะห์ไม่ควรใช้ Bronze) |

## มุมวิพากษ์
- **เงียบเรื่อง semantic layer และความเป็นเจ้าของ:** หน้า Gold พูดถึง measure และ materialized view แต่ไม่บอกว่าสูตรควรอยู่ที่เดียว และไม่พูดถึงเจ้าของข้อมูลหรือ governance (หน้านี้ไม่ได้ลงรายละเอียด Unity Catalog)
- **Gold แยกตาม domain อาจทำให้ dimension แยกกัน:** ต้องมี conformed dimension ไม่อย่างนั้นข้อมูลข้าม domain เทียบกันไม่ได้
- **การเลือกความถี่เป็นเรื่อง trade-off ที่ดี** แต่ไม่มีตัวเลขต้นทุนจริง ต้องวัดเอง
- **ข้อดี:** แยก "ใครใช้แต่ละชั้น" และ "ห้ามทำอะไร" ได้ชัด ซึ่งคู่มือหลายที่ไม่พูด โดยเฉพาะห้ามดึงเข้า Silver ตรงและให้ quarantine แทนทิ้ง

## นำไปใช้
### ตรวจตัวอย่าง dbt ในคลังกับคู่มือนี้
| คำแนะนำในคู่มือ | ตัวอย่าง [dbt_sales](../examples/sales-e2e/dbt_sales/README.md) ตอนนี้ | ช่องว่าง |
|---|---|---|
| Bronze เก็บเป็นข้อความ | บังคับเฉพาะคอลัมน์เวลาและเบอร์เป็น varchar | เกือบครบ (seed เป็นตัวอย่างเท่านั้น) |
| Bronze มี metadata ที่มา | ไม่มี `_source_file` / `_ingested_at` | ❌ ขาด |
| ไม่ดึงเข้า Silver ตรง | Silver อ่านจาก Bronze ทั้งหมด | ✅ |
| ตัดซ้ำ, cast, join, ตรวจคุณภาพ | มีครบ + dbt test | ✅ |
| quarantine แทนทิ้ง | `return_line` ใช้ inner join การคืนที่หาออร์เดอร์ไม่เจอจะหายเงียบ | ❌ ขาด |
| ข้อมูลมาช้า / ผิดลำดับ | ยังไม่ได้ออกแบบ (เช่น การคืนที่มาก่อนออร์เดอร์ถูกโหลด) | ❌ ขาด |
| Gold เป็น dimensional model | sales star + conformed dimension | ✅ |
| aggregate ด้วย materialized view | ไม่มี (ตั้งใจให้ metric อยู่ที่ semantic layer) | ตั้งใจไม่ทำ — ถ้าเพิ่ม ต้องอ่านสูตรจาก semantic layer |

### จากหลักการสู่การปฏิบัติ
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง | ตัวชี้วัด (baseline) |
|---|---|---|---|
| ใส่ `_source_file`, `_ingested_at`, `_batch_id` ทุกตาราง Bronze | Data engineer | ต้องแก้ pipeline เดิม · ไม่ทำ = ตอบ audit ไม่ได้ | % ตาราง Bronze ที่มี metadata ครบ |
| สร้าง quarantine ใน Silver + เจ้าของที่ดูทุกวัน | Data engineer + เจ้าของ domain | กองค้าง · ไม่ทำ = ตัวเลขหายเงียบ | จำนวนระเบียนใน quarantine และอายุเฉลี่ย |
| กำหนดความถี่ต่อแหล่ง (ต่อเนื่อง / ตามรอบ / batch) | Data platform lead + เจ้าของธุรกิจ | สดน้อยกว่าที่ผู้ใช้คาด · ไม่ทำ = จ่ายค่า streaming โดยไม่จำเป็น | ค่า compute ต่อแหล่งต่อเดือน |
| ปิดสิทธิ์นักวิเคราะห์และ AI ไม่ให้เข้า Bronze | Data governance lead | บางทีมไม่พอใจ · ไม่ทำ = รายงานใช้ข้อมูลดิบ | จำนวนผู้ใช้ที่ query Bronze |

**คำถามสำหรับที่ประชุม (รีวิว lakehouse ของลูกค้า)**
1. ถ้าต้นทางเพิ่มคอลัมน์พรุ่งนี้ pipeline ชั้นไหนจะล้ม
2. ระเบียนที่ไม่ผ่านการตรวจไปอยู่ไหน และใครดู
3. ข้อมูลที่มาช้ากระทบรายงานเดือนที่ปิดแล้วยังไง
4. แหล่งไหนรันแบบต่อเนื่องทั้งที่ธุรกิจดูแค่วันละครั้ง

## เล่าต่อ
**คำถามที่คนฟังอาจถาม + แนวตอบ**
- ถาม (เข้าใจ): ทำไม Bronze ต้องเก็บเป็นข้อความ → ตอบ: ถ้าต้นทางเปลี่ยนชนิดข้อมูลหรือเพิ่มคอลัมน์ การเก็บเป็นข้อความทำให้ไม่ล้มตั้งแต่ชั้นแรก แล้วค่อย cast ใน Silver ที่มีการตรวจ
- ถาม (ท้าทาย): ต้องมีครบสามชั้นทุกครั้งไหม → ตอบ: ไม่ คู่มือเองบอกว่าแนะนำแต่ไม่บังคับ สิ่งที่ต้องมีคือหน้าที่ของแต่ละชั้นที่ชัด
- ถาม (ท้าทาย): ใส่ aggregate ใน Gold แล้วจะซ้ำกับ semantic layer ไหม → ตอบ: ซ้ำได้ถ้าสูตรเขียนแยกกัน ทางแก้คือให้ materialized view ใช้สูตรจากที่เดียวกับ semantic layer หรือใช้เพื่อความเร็วเท่านั้น
- ถาม (เริ่มยังไง): ถ้ามี pipeline อยู่แล้ว เริ่มปรับตรงไหน → ตอบ: ใส่ metadata ที่มาใน Bronze และเปลี่ยน inner join ที่ทิ้งระเบียนเงียบ ๆ ให้ส่งไป quarantine เพราะสองอย่างนี้แก้ง่ายและช่วยตอบ audit ทันที

## ทบทวนความจำ
ทบทวนวันที่ 1, 3, 7, 30 — ปิดคำตอบแล้วลองตอบเอง (คำถามชุดนี้ถูกคัดลอกไปที่ [[review]] ด้วย)
1. ถาม: Bronze ต้องทำอะไร และห้ามทำอะไร → ตอบ: เก็บดิบแบบ append เป็น string/VARIANT/binary พร้อม metadata ที่มา ห้ามทำความสะอาดหรือ validate มาก
2. ถาม: ทำไมห้ามดึงข้อมูลจากต้นทางเข้า Silver ตรง ๆ → ตอบ: schema ที่เปลี่ยนหรือระเบียนเสียจะทำให้ Silver ล้ม Bronze เป็นกันชน
3. ถาม: Silver ทำอะไรบ้าง → ตอบ: schema enforcement, จัดการค่าว่าง, ตัดซ้ำ, ข้อมูลมาช้า/ผิดลำดับ, ตรวจคุณภาพ, cast, join และ quarantine ระเบียนที่ไม่ผ่าน
4. ถาม: Gold ควรเก็บประวัติทั้งหมดไหม → ตอบ: ไม่ ประวัติปริมาณมากเข้าถึงที่ Silver Gold เก็บ dimensional model และ aggregate ที่ใช้บ่อย
5. ถาม: สามแบบของความถี่ในการดึงข้อมูลคืออะไร → ตอบ: ต่อเนื่อง (แพงสุด สดสุด) · incremental ตามรอบ · batch (ถูกสุด ช้าสุด)

## เชื่อมโยง
- [[2026-11-11-medallion-gold-layer-use-case]] — คู่มือยืนยันว่า medallion ไม่ใช่ข้อบังคับ และ Gold ใช้ dimensional model ตามที่โน้ตนั้นเสนอ
- [[2026-11-12-modern-data-platform-meaning-layers]] — โน้ตนี้เติมรายละเอียดของแกนตั้ง (Bronze/Silver/Gold) ส่วนโน้ตสรุปมีชั้นความหมายที่คู่มือนี้ไม่พูด
- [[2026-11-12-sales-e2e-readiness-example]] — ตรวจตัวอย่าง dbt กับคู่มือแล้วเจอ 3 ช่องว่าง: metadata ที่มา, quarantine, ข้อมูลมาช้า
- [[2026-11-11-onelake-five-architecture-patterns]] — Lakehouse Federation ของ Databricks ทำหน้าที่ใกล้กับ shortcut ของ OneLake
- [[2026-11-16-claude-code-data-engineer]] — incident จาก schema drift ที่ silver และทางแก้ด้วย gate ให้แถวผิดค้างใน bronze
- [[2026-11-17-self-service-data-platform-ai-agents]] — medallion ในภาพ self-service platform และภาพ data architecture กับ AI agents
- [[2026-11-17-medallion-architecture-three-infographics]] — คู่มือต้นทางของ Databricks ที่ลงรายละเอียดกว่า (string ใน Bronze, quarantine, ความสดคือต้นทุน)
- [[2026-11-17-gcp-lakehouse-reference-architecture]] — medallion ฝั่ง Databricks เทียบกับฝั่ง Google Cloud: Delta vs Iceberg, Unity Catalog vs Dataplex
- [[2026-11-23-data-modelling-architecture-wheel]] — ลงลึกซี่ Medallion: แต่ละชั้นทำอะไร ห้ามทำอะไร
- [[2026-12-03-etl-elt-dbt-what-changed]] — ชั้น Bronze/Silver/Gold คือ ELT ที่จัดเป็นชั้น
- [[2026-12-04-data-stack-one-order-journey]] — กติกาแต่ละชั้นแบบละเอียด เช่นห้ามดึงจาก Bronze ตรง
- [[2026-12-08-data-cleaning-eight-steps]] — Raw → Clean ในภาพคือ bronze → silver ใน medallion
- [[2026-12-08-analytics-engineering-six-skills]] — bronze / silver / gold แบบเต็ม ที่ทักษะ 2 ใช้แบบย่อ
- [[2026-12-08-data-engineering-architecture-aws-azure-gcp]] — bronze/silver/gold อยู่ในชั้น lake และ processing ของภาพนี้
- [[2026-12-13-lakehouse-delta-lake-transaction-layer]] — คู่มือ medallion ของ Databricks
- [[2026-12-13-medallion-sales-pipeline]] — คู่มือ medallion

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->
## ภาคผนวก
### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง |
|---|---|---|
| เนื้อหาทั้งหมดในโน้ตนี้ (หน้าที่ ผู้ใช้ สิ่งที่ทำ/ไม่ทำของแต่ละชั้น, ความถี่ 3 แบบ, ตัวอย่าง `ops` catalog) | ✅ อ่านจากหน้าเอกสารต้นฉบับ (อัปเดต 29 ต.ค. 2026) ผ่านการสรุปของเครื่องมือดึงหน้าเว็บ | ต้นทาง: [Databricks — Medallion lakehouse architecture](https://docs.databricks.com/gcp/en/lakehouse/medallion) |
| ชื่อ trigger `Trigger.Available` | ⚠️ อาจเป็น `Trigger.AvailableNow` ยังไม่ได้ยืนยันกับหน้าเอกสาร | — |
| ช่องว่างของตัวอย่าง dbt (ไม่มี metadata ที่มา, inner join ใน return_line, ไม่จัดการข้อมูลมาช้า) | ✅ ตรวจจากไฟล์ในคลัง | `examples/sales-e2e/dbt_sales/` |

### แหล่งอ้างอิง
- Databricks documentation, Medallion lakehouse architecture (GCP) — https://docs.databricks.com/gcp/en/lakehouse/medallion
