---
title: Data lineage ทำงานอย่างไร — ตาม KPI หนึ่งตัวจากช่องข้อมูลต้นทางไปถึงรายงานปลายทาง
source: How Data Lineage Works — infographic + post text (ผู้เขียนไม่ระบุในภาพ) — แนบโดยผู้ใช้
source_date: unknown (ตัวอย่างในภาพคือเดือนตุลาคม 2026)
captured: 2026-12-08
type: infographic
tags: [#data-lineage, #data-governance, #analytics-engineering, #semantic-layer]
related: [[2026-11-23-ai-data-lineage-provenance-trust]], [[2026-12-08-analytics-engineering-six-skills]], [[2026-12-08-data-cleaning-eight-steps]], [[2026-11-12-context-ontology-semantic-layer]], [[2026-12-03-etl-elt-dbt-what-changed]], [[2026-12-08-data-engineering-architecture-aws-azure-gcp]], [[2026-12-08-four-types-of-data-analytics]], [[2026-12-08-analytics-engineering-eleven-concepts]], [[2026-12-09-nine-concepts-ai-ready-data]], [[2026-12-13-active-metadata-control-plane]], [[2026-12-16-enterprise-plm-8-building-blocks]], [[2026-12-16-ontology-grows-from-data-model-narrow-waist]], [[2026-12-16-testing-data-pipelines-seven-layers]]
---

# Data lineage ทำงานอย่างไร — ตาม KPI หนึ่งตัวจากช่องข้อมูลต้นทางไปถึงรายงานปลายทาง

**Replica TH8 theme:** [2026-12-08-how-data-lineage-works-net-revenue-th8.html](../assets/2026-12-08-how-data-lineage-works-net-revenue-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-08-how-data-lineage-works-net-revenue-th8.html)

**Replica + Cleaning + Medallion:** [2026-12-08-lineage-cleaning-medallion-th8.html](../assets/2026-12-08-lineage-cleaning-medallion-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-08-lineage-cleaning-medallion-th8.html)

> **คำถามที่เรื่องนี้ตอบ:** เมื่อผู้บริหารถามว่า "รายได้สุทธิ 950 มาจากไหน" หรือ "ถ้าแก้สูตรส่วนลด รายงานไหนจะเปลี่ยนบ้าง" เราตอบได้ภายในไม่กี่นาทีไหม

## เข้าใจใน 2 นาที
บริษัทจัดจำหน่ายสินค้าแห่งหนึ่งปิดงบเดือนตุลาคม CFO เห็นรายได้สุทธิของลูกค้ารายใหญ่ใน dashboard การเงินต่ำกว่าที่ฝ่ายขายรายงาน จึงถามว่าตัวเลขนี้มาจากไหน ทีมข้อมูลต้องเปิดโค้ดไล่ทีละตาราง ใช้เวลาสองวัน ทั้งที่คำตอบคือส่วนลดที่อนุมัติในระบบเรียกเก็บเงินถูกหักออกไปแล้ว (ตัวอย่างสมมติ)

แก่นคือ KPI ทุกตัวผ่านการเดินทางหลายช่วงกว่าจะถึงรายงาน data lineage (เส้นทางของข้อมูล) ทำให้การเดินทางนั้นมองเห็นและย้อนรอยได้ ภาพต้นฉบับใช้ "รายได้สุทธิ" เดือนตุลาคม 2026 เป็นตัวอย่าง: ยอดขาย 1,200 EUR จาก ERP หักเครดิต 200 และส่วนลด 50 จากระบบเรียกเก็บเงิน ได้ 950 EUR ใน dashboard การเงิน

### 3 เรื่องที่ต้องจำ
1. **Lineage มองได้สองทิศ** — upstream (ย้อนขึ้นต้นน้ำ) ตอบว่า KPI มาจากไหน ใช้หาสาเหตุเมื่อตัวเลขผิด ส่วน downstream (ตามลงปลายน้ำ) ตอบว่า KPI ถูกใช้ที่ไหน ใช้ประเมินผลกระทบก่อนแก้อะไร · *ในฉากของเรา:* CFO ถามแบบ upstream ส่วนทีมที่จะแก้สูตรส่วนลดต้องถามแบบ downstream
2. **ตัวเลขเดินทางผ่านห้าชั้น** — ระบบต้นทาง (ERP, Billing) → การแปลง (staging: กรอง รวม ปรับสกุลเงิน) → คลังข้อมูล (ตาราง fact ที่ใส่สูตร) → ชั้น BI (semantic layer ที่ประกาศ metric ให้รายงานใช้) → การใช้งาน (dashboard รายงาน โมเดลพยากรณ์) · *ในฉากของเรา:* สูตร "ยอดขาย − เครดิต − ส่วนลด" อยู่ในชั้นคลังข้อมูลที่เดียว รายงานทุกฉบับอ่านจาก metric เดียวกัน
3. **ย้อนรอยได้ถึงระดับคอลัมน์** — การตามช่อง `discount_amount` ทีละช่วงจาก Billing → `stg_billing` → `fct_revenue` → `revenue_metrics` → dashboard การเงิน คือ column-level lineage (เส้นทางระดับคอลัมน์) ซึ่งละเอียดกว่าการรู้แค่ว่าตารางไหนต่อกับตารางไหน · *ในฉากของเรา:* เห็นทันทีว่าส่วนลด 50 ไปลดรายได้สุทธิใน dashboard การเงิน ซึ่งรายงานของฝ่ายขายไม่ได้หัก

**คำช่วยจำ:** ขึ้นไปหาสาเหตุ · ลงไปหาผลกระทบ · ห้าชั้น · ตามทีละคอลัมน์

### ระวัง
- lineage บอกเส้นทาง ไม่ได้บอกว่าสูตรถูก ถ้าเครดิตโน้ตรวมส่วนลดไว้แล้ว การหักทั้งสองตัวจะนับซ้ำ (อนุมาน) ต้องมีนิยามที่ตกลงกันคู่ด้วย
- ภาพเป็นเส้นทางเดียวที่สะอาด ของจริงหนึ่ง KPI มักมีต้นทางหลายสิบคอลัมน์ จึงต้องให้เครื่องมือสร้าง lineage อัตโนมัติ ไม่ใช่วาดมือ

### เล่าต่อใน 1 นาที
> ตัวเลขทุกตัวใน dashboard เดินทางมาไกล รายได้สุทธิ 950 ยูโรในภาพนี้เริ่มจากยอดขาย 1,200 ใน ERP หักเครดิต 200 และส่วนลด 50 จากระบบเรียกเก็บเงิน ผ่านการแปลง คลังข้อมูล และชั้น metric ก่อนถึงรายงาน data lineage ทำให้เส้นทางนี้มองเห็นได้สองทิศ ย้อนขึ้นไปเพื่อหาว่าตัวเลขผิดเพราะอะไร และตามลงมาเพื่อดูว่าถ้าแก้สูตรจะกระทบรายงานไหน ยิ่งตามได้ถึงระดับคอลัมน์ ยิ่งตอบ CFO ได้ในไม่กี่นาทีแทนที่จะเป็นสองวัน KPI สำคัญที่สุดขององค์กรคุณ ตอนนี้ย้อนรอยได้ถึงต้นทางหรือยัง

### ทำพรุ่งนี้
ทีมข้อมูลเลือก KPI หนึ่งตัวที่ผู้บริหารดูบ่อยที่สุด แล้ววาดเส้นทางห้าชั้นของมันด้วยมือหนึ่งหน้า: คอลัมน์ต้นทาง ตารางที่ผ่าน สูตร และรายงานที่ใช้ ช่วงไหนที่ตอบไม่ได้คือช่องว่างของ lineage

---

## เจาะลึก
### โครงของต้นฉบับ
หัวเรื่อง How Data Lineage Works · Trace a KPI from source fields to downstream reports → กล่องตัวอย่าง (Net Revenue · October 2026 · Customer monthly) → แถบทิศทาง upstream ← → downstream → ห้าคอลัมน์ (Source systems · Transformations · Data warehouse · BI layer · Consumption) → แถบ Trace a dependency (ตาม discount_amount ห้าช่วง) → ข้อสรุป "Data Lineage makes data traceable"

### ห้าชั้นในภาพ
| ชั้น | ในภาพ | ทำอะไร | คำถามที่ lineage ช่วยตอบ |
|---|---|---|---|
| 1 ระบบต้นทาง | ERP `sales_order.sales_amount` 1,200 EUR · Billing `invoice.credit_amount` 200 EUR และ `discount_amount` 50 EUR | เก็บรายการจริง | ตัวเลขเริ่มจากช่องไหนของระบบไหน |
| 2 การแปลง | `stg_sales`: กรองคำสั่งซื้อที่เสร็จแล้ว รวมตามลูกค้า ปรับสกุลเงิน · `stg_billing`: รวมเครดิต ใช้ส่วนลดที่อนุมัติ ปรับรูปแบบ | ทำความสะอาดและจัดรูป | ถูกกรองหรือรวมอย่างไรระหว่างทาง |
| 3 คลังข้อมูล | `fct_revenue.net_revenue = sales_amount − credit_amount − discount_amount` = 950 EUR | ใส่สูตรธุรกิจ | สูตรอยู่ที่ไหน ใช้คอลัมน์อะไร |
| 4 ชั้น BI | `revenue_metrics.net_revenue` เปิดให้รายงานใช้ (semantic layer) | ประกาศ metric กลาง | รายงานอ่าน metric เดียวกันหรือไม่ |
| 5 การใช้งาน | Finance dashboard (Net Revenue KPI 950 EUR) · Sales report · Forecast model | ใช้ตัดสินใจ | ถ้าเปลี่ยนสูตร ใครได้รับผลกระทบ |

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| Upstream: KPI มาจากไหน · Downstream: KPI ถูกใช้ที่ไหน | upstream ใช้หาสาเหตุ (root cause) downstream ใช้ประเมินผลกระทบ (impact analysis) ก่อนเปลี่ยนสูตรหรือเลิกใช้คอลัมน์ (อนุมาน) |
| ตาม discount_amount ห้าช่วงจนถึง dashboard การเงิน | ภาพแสดงแค่ทางเดียว ส่วนลดตัวเดียวกันอาจไหลไปที่ Sales report และ Forecast model ด้วย การตามแบบ downstream ต้องได้ทุกปลายทาง (อนุมาน) |
| ชั้น BI = semantic layer | ถ้ารายงานอ่านจาก `revenue_metrics` ทั้งหมด การแก้สูตรครั้งเดียวจะไปถึงทุกรายงาน ถ้ามีรายงานที่อ่านตรงจาก `fct_revenue` หรือไฟล์ส่งออก lineage จะเห็นทางลัดนั้น (อนุมาน) |
| Lineage makes data traceable | ย้อนรอยได้ยังไม่พอ ต้องรู้ว่าแต่ละช่วงมีเจ้าของ และนิยามได้รับการรับรอง (ความเห็น) |

### มุมวิพากษ์
- ภาพไม่ระบุผู้เขียน และเลขลำดับชั้นมีแค่ 1, 2 และ 5 ชั้นคลังข้อมูลกับชั้น BI ใช้ไอคอนแทนเลข
- ทุกช่วงในภาพเป็นเส้นตรงหนึ่งต่อหนึ่ง ของจริงมี join, filter และ group by ที่ทำให้คอลัมน์หนึ่งได้รับผลจากคอลัมน์อื่นโดยอ้อม มาตรฐาน OpenLineage จึงแยกการแปลงเป็นแบบตรง (DIRECT) และแบบอ้อม (INDIRECT)
- ไม่ได้บอกว่า lineage ได้มาอย่างไร ถ้าวาดมือจะล้าสมัยทันทีที่มีคนแก้โค้ด ควรดึงจากเครื่องมือที่อ่านโค้ดหรือบันทึกการรันจริง
- ไม่มีเรื่องสิทธิ์และข้อมูลอ่อนไหว ทั้งที่การรู้ว่าคอลัมน์ส่วนบุคคลไหลไปรายงานไหน เป็นการใช้ lineage ที่สำคัญมาก (ความเห็น)

### นำไปใช้
- **หัวหน้าทีมข้อมูล** · ตัดสินว่า KPI สิบตัวไหนต้องย้อนรอยได้ถึงระดับคอลัมน์ก่อน · วัดเวลาตอบคำถาม "ตัวเลขนี้มาจากไหน" (ต้องวัดก่อน)
- **analytics engineer** · ตัดสินว่าการแก้โมเดลทุกครั้งต้องดู downstream ก่อน merge · วัดจำนวนรายงานที่พังหลังการแก้ (ต้องวัดก่อน)
- **CFO หรือเจ้าของ KPI** · ตัดสินนิยามรายได้สุทธิ (เครดิตรวมส่วนลดหรือไม่) · วัดจำนวนครั้งที่รายงานการเงินกับฝ่ายขายไม่ตรงกันต่อเดือน (ต้องวัดก่อน)

### คนฟังอาจถาม
- **"มี data catalog แล้ว ต้องมี lineage อีกไหม"** — catalog บอกว่ามีข้อมูลอะไร lineage บอกว่าข้อมูลไหลไปทางไหน หลายเครื่องมือรวมสองอย่างไว้ด้วยกัน
- **"ต้องระดับคอลัมน์จริงไหม ระดับตารางไม่พอหรือ"** — ระดับตารางบอกว่า `fct_revenue` ใช้ `stg_billing` แต่ไม่บอกว่า `discount_amount` ไปลดตัวเลขไหน คำถามของ CFO ต้องตอบที่ระดับคอลัมน์
- **"เริ่มจากตรงไหน"** — KPI เดียวที่ผู้บริหารใช้บ่อยที่สุด วาดห้าชั้นด้วยมือก่อน แล้วค่อยหาเครื่องมือมาทำให้อัตโนมัติ

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Upstream lineage | เส้นทางย้อนจาก KPI ขึ้นไปหาช่องข้อมูลต้นทาง | ตัวเลขนี้มาจากไหน | หาสาเหตุเมื่อตัวเลขผิดได้เร็ว | รายได้สุทธิ 950 ← ส่วนลด 50 ใน Billing | หยุดที่ตารางแรกที่เจอ ไม่ถึงระบบต้นทาง |
| Downstream lineage | เส้นทางจากข้อมูลหนึ่งไปยังทุกที่ที่ใช้มัน | ตัวเลขนี้ถูกใช้ที่ไหน | ประเมินผลกระทบก่อนแก้สูตรหรือเลิกใช้คอลัมน์ | `discount_amount` → dashboard การเงิน รายงานขาย โมเดลพยากรณ์ | ดูแค่ dashboard ลืมโมเดลและไฟล์ส่งออก |
| Column-level lineage | lineage ที่บอกว่าแต่ละคอลัมน์มาจากคอลัมน์ไหนและแปลงอย่างไร | ตามทีละช่อง ไม่ใช่ทีละตาราง | ตอบได้ว่าช่องไหนทำให้ KPI เปลี่ยน | `net_revenue` ← sales_amount, credit_amount, discount_amount | เครื่องมืออ่าน query ซับซ้อนไม่ออก ได้ lineage ไม่ครบ |
| Staging model | ตารางชั้นแปลงที่ทำความสะอาดและจัดรูปข้อมูลต้นทาง ก่อนใส่สูตรธุรกิจ (มักขึ้นต้นด้วย `stg_`) | ชั้นล้างและจัดรูป | แยกงานทำความสะอาดออกจากสูตรธุรกิจ | `stg_sales`, `stg_billing` | ใส่สูตรธุรกิจปนไว้ใน staging จนหาไม่เจอ |

**คำที่มีอยู่แล้ว:** [[glossary#Data lineage]] — แนวคิดหลักของภาพ · [[glossary#Dependency / impact analysis]] — การใช้ downstream lineage · [[glossary#Fact table]] — `fct_revenue` · [[glossary#Semantic layer]] — ชั้น BI ในภาพ · [[glossary#Root cause analysis (5 Whys · Fishbone)]] · [[glossary#Data catalog / Lineage]]

## ทบทวนความจำ
1. upstream กับ downstream lineage ตอบคำถามอะไรต่างกัน → upstream: KPI มาจากไหน (หาสาเหตุ) · downstream: KPI ถูกใช้ที่ไหน (ดูผลกระทบ)
2. ห้าชั้นในภาพคืออะไร → ระบบต้นทาง · การแปลง · คลังข้อมูล · ชั้น BI · การใช้งาน
3. รายได้สุทธิในภาพคำนวณอย่างไร → 1,200 − 200 − 50 = 950 EUR
4. ทำไมต้องระดับคอลัมน์ → ระดับตารางไม่บอกว่าช่องไหนทำให้ KPI เปลี่ยน
5. lineage บอกอะไรไม่ได้ → ไม่บอกว่าสูตรถูก เช่น เครดิตรวมส่วนลดไว้แล้วหรือไม่ ต้องมีนิยามที่ตกลงกันคู่ด้วย

## เชื่อมโยง
- [[2026-11-23-ai-data-lineage-provenance-trust]] — ภาพนี้คือ lineage พื้นฐานของ KPI โน้ตนั้นขยายไปถึงหลักฐานความน่าเชื่อถือสำหรับ AI
- [[2026-12-08-analytics-engineering-six-skills]] — paper trail ในทักษะที่ 4 ใช้ lineage ของ dbt ตอบว่า "ตัวเลขมาจากไหน"
- [[2026-12-08-data-cleaning-eight-steps]] — บันทึกการล้างข้อมูลคือวัตถุดิบของ lineage ช่วง staging
- [[2026-11-12-context-ontology-semantic-layer]] — ชั้น BI ในภาพคือ semantic layer ที่ประกาศ metric กลาง
- [[2026-12-03-etl-elt-dbt-what-changed]] — dbt สร้าง lineage จากโค้ดให้อัตโนมัติ
- [[2026-12-08-data-engineering-architecture-aws-azure-gcp]] — lineage วิ่งผ่านห้าชั้นเดียวกันนี้
- [[2026-12-08-four-types-of-data-analytics]] — diagnostic ของตัวเลขผิดใช้ upstream lineage
- [[2026-12-08-analytics-engineering-eleven-concepts]] — ขยายคำที่ 8 lineage ด้วยตัวอย่าง Net Revenue
- [[2026-12-09-nine-concepts-ai-ready-data]] — lineage ของตัวเลข ต่อกับข้อ 7 lineage ของคำตอบ
- [[2026-12-13-active-metadata-control-plane]] — lineage ทำงานอย่างไร
- [[2026-12-16-enterprise-plm-8-building-blocks]] — ตามรอยข้อมูลย้อนกลับ แบบเดียวกับ traceability ของชิ้นส่วน
- [[2026-12-16-ontology-grows-from-data-model-narrow-waist]] — lineage ระดับคอลัมน์
- [[2026-12-16-testing-data-pipelines-seven-layers]] — lineage ช่วยอธิบายแถวที่ขาดหรือเกิน

## ภาคผนวก
### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| รายได้สุทธิ = 1,200 − 200 − 50 = 950 EUR | ✅ เลขในภาพสอดคล้องกัน (คำนวณซ้ำเอง) | ภาพต้นฉบับ |
| column-level lineage บันทึกว่าแต่ละคอลัมน์มาจากคอลัมน์ไหน และแยกการแปลงตรง/อ้อม | ✅ ยืนยัน | มาตรฐานเปิด — [OpenLineage: column lineage](https://openlineage.io/blog/column-lineage/) |
| column lineage ใช้ดูว่ารายงานไหนใช้คอลัมน์หนึ่ง หรืออะไรจะพังถ้าเปลี่ยนชื่อคอลัมน์ | ✅ ยืนยัน | เอกสารผู้ขาย — [AWS Glue: column-level lineage](https://docs.aws.amazon.com/glue/latest/dg/catalog-lineage-column.html) |
| ผู้เขียนภาพ | ⚠️ ไม่ระบุในภาพ | — |

### แหล่งอ้างอิง
- OpenLineage column lineage: https://openlineage.io/blog/column-lineage/
- AWS Glue column-level lineage: https://docs.aws.amazon.com/glue/latest/dg/catalog-lineage-column.html

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว:**
- หัว: How Data Lineage Works · Trace a KPI from source fields to downstream reports.
- กล่องตัวอย่าง: Example: Net Revenue · Period: October 2026 · Granularity: Customer (monthly)
- แถบทิศทาง: ← UPSTREAM LINEAGE · Where does the KPI come from? | DOWNSTREAM LINEAGE → · Where is the KPI used?
- คอลัมน์ 1 Source systems: ERP (Sales data) · sales_order · sales_amount · 1,200 EUR | Billing (Invoicing & credits) · invoice · credit_amount · 200 EUR · discount_amount · 50 EUR
- คอลัมน์ 2 Transformations: stg_sales (Filter completed orders · Aggregate by customer · Standardize currency · sales_amount) | stg_billing (Aggregate credits · Apply approved discounts · Standardize format · credit_amount · discount_amount)
- คอลัมน์ Data warehouse: fct_revenue · net_revenue · net_revenue = sales_amount − credit_amount − discount_amount · 950 EUR
- คอลัมน์ BI layer: revenue_metrics · net_revenue · Exposed for reporting (semantic layer)
- คอลัมน์ 5 Consumption: Finance dashboard · Net Revenue (KPI) · 950 EUR | Sales report · Net Revenue | Forecast model · Revenue input
- แถบล่าง: Trace a dependency · Example: follow discount_amount to see where it is used. · Billing discount_amount (50 EUR) → stg_billing discount_amount → fct_revenue net_revenue (950 EUR) → revenue_metrics net_revenue → Finance dashboard Net Revenue
- ท้าย: Data Lineage makes data traceable. · From source fields, through transformations, to downstream consumption.

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `Trace a KPI from source fields to downstream reports` — แปล: ตาม KPI จากช่องข้อมูลต้นทางไปถึงรายงานปลายทาง
2. `Where does the KPI come from?` — แปล: KPI มาจากไหน
3. `Where is the KPI used?` — แปล: KPI ถูกใช้ที่ไหน
4. `follow discount_amount to see where it is used` — แปล: ตาม discount_amount เพื่อดูว่าถูกใช้ที่ไหน
5. `Exposed for reporting (semantic layer)` — แปล: เปิดให้รายงานใช้ (semantic layer)

**อ้างตรง (ข้อความโพสต์):** "Every KPI hides a journey of data transformations and dependencies"
**อ้างอิง:** How Data Lineage Works · ผู้เขียนไม่ระบุ · ภาพและข้อความโพสต์ที่ผู้ใช้แนบ · บันทึก 2026-12-08
