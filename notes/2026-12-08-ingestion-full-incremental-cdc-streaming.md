---
title: Full load, Incremental, CDC หรือ Streaming — เลือกจากพฤติกรรมของข้อมูลต้นทาง
source: "Full Load, Incremental, CDC or Streaming? Decision Tree on Change Pattern, Deletes, Latency, Source Capability" — ผู้เขียนไม่ระบุ (ภาพ + โพสต์ LinkedIn ที่ผู้ใช้วาง)
source_date: unknown (เห็น 2026-12-08)
captured: 2026-12-08
type: infographic
tags: [#data-engineering, #data-pipeline, #CDC, #ingestion]
related: [[2026-12-08-six-data-pipeline-types]], [[2026-12-07-data-models-to-knowledge-graphs-agentic-ai]]
---

# Full load, Incremental, CDC หรือ Streaming — เลือกจากพฤติกรรมของข้อมูลต้นทาง

**Infographic:** [2026-12-08-ingestion-full-incremental-cdc-streaming-infographic.html](../assets/2026-12-08-ingestion-full-incremental-cdc-streaming-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-08-ingestion-full-incremental-cdc-streaming-infographic.html)

**Infographic:** [2026-12-08-ingestion-full-incremental-cdc-streaming-replica.html](../assets/2026-12-08-ingestion-full-incremental-cdc-streaming-replica.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-08-ingestion-full-incremental-cdc-streaming-replica.html)

**Replica TH8 theme:** [2026-12-08-ingestion-full-incremental-cdc-streaming-th8.html](../assets/2026-12-08-ingestion-full-incremental-cdc-streaming-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-08-ingestion-full-incremental-cdc-streaming-th8.html)

> **คำถามที่เรื่องนี้ตอบ:** ทำไม pipeline ที่ดึงข้อมูลล้านแถวทุกคืน ทั้งที่เปลี่ยนจริงแค่ไม่กี่พันแถว และจะเลือกวิธีดึงอย่างไร

## เข้าใจใน 2 นาที
ห้างค้าปลีกแห่งหนึ่งดึงตารางคำสั่งซื้อจาก ERP เข้า data platform ทุกคืนแบบทั้งตาราง 20 ล้านแถว ทั้งที่วันหนึ่งมีแถวใหม่หรือแก้ไขแค่ราว 5,000 แถว ERP ช้าช่วงตีหนึ่ง ทีมเลยเปลี่ยนไปดึงเฉพาะแถวที่ `updated_at` ใหม่กว่ารอบก่อน เร็วขึ้นมาก แต่เดือนต่อมาฝ่ายบัญชีเจอคำสั่งซื้อที่ถูกลบใน ERP ไปแล้วยังโผล่ในรายงาน (ตัวอย่างสมมติ)

แก่นคือวิธีดึงข้อมูลต้องเลือกจากพฤติกรรมของต้นทาง ไม่ใช่จากความชอบ ภาพนี้ให้ตอบสองชั้น: ชั้นแรกดูรูปแบบการเปลี่ยน (เล็กพอดึงทั้งหมดไหม ต้องรู้การลบหรือประวัติไหม มีคอลัมน์ watermark ที่เชื่อได้ไหม) ชั้นที่สองดูว่าต้องสดแค่ไหน เหมือนการนับสต็อกร้าน ร้านเล็กนับทั้งร้านได้ทุกคืน ร้านใหญ่ต้องจดเฉพาะของเข้าออก และถ้าของถูกทิ้งไปโดยไม่มีใบเบิก การนับเฉพาะของเข้าออกจะไม่เห็น

### 3 เรื่องที่ต้องจำ
1. **ถามเรื่องการลบก่อนเรื่องความเร็ว** — incremental load (ดึงแถวที่เปลี่ยนตาม watermark คือคอลัมน์เวลาหรือเลขลำดับที่บอกว่าแก้ล่าสุดเมื่อไร) มองไม่เห็นแถวที่ถูกลบจริง ถ้าต้องการการลบหรือประวัติ ใช้ CDC (อ่านการเปลี่ยนแปลงจาก log ของฐานข้อมูล) · *ในฉากของเรา:* คำสั่งซื้อที่ถูกลบหายไปจาก ERP แต่ไม่มี `updated_at` ใหม่ให้ดึง
2. **ความสดเป็นอีกคำถามหนึ่ง** — full, incremental, CDC ส่งแบบรอบเวลาได้ทั้งหมด ถ้าต้องการต่อเนื่องและหน่วงต่ำจึงใช้ streaming และ CDC ป้อนเข้า streaming ได้ · *ในฉากของเรา:* รายงานบัญชีรอบเช้าพอ ส่วนตรวจทุจริตบัตรต้องเป็น stream
3. **ทุกแบบมีจุดที่ต้องเฝ้า** — full: อ่านต้นทางซ้ำและห้ามเผยข้อมูลครึ่งรอบ · incremental: เวลาซ้ำกันและแก้ย้อนหลัง · CDC: snapshot แรก ลำดับ และอายุของ log · streaming: lag event มาช้า checkpoint และรายการซ้ำ · *ในฉากของเรา:* ถ้าเปลี่ยนเป็น CDC ต้องโหลดตั้งต้นหนึ่งครั้ง และ log ต้องเก็บนานพอให้ตามทันหลังระบบล่ม

**คำช่วยจำ:** ลบไหมก่อน · สดแค่ไหนทีหลัง · ทุกแบบมีจุดเฝ้า

### ระวัง
- แพลตฟอร์มเดียวใช้ได้ทั้งสี่แบบ คนละตาราง ไม่ต้องเลือกแบบเดียวทั้งองค์กร
- CDC ต้องให้ต้นทางรองรับ (เปิด log และสิทธิ์อ่าน) ระบบ SaaS หลายตัวไม่เปิดให้ ต้องตรวจก่อน

### เล่าต่อใน 1 นาที
> ห้างหนึ่งดึงคำสั่งซื้อทั้งตารางทุกคืน ERP ช้า เลยเปลี่ยนเป็นดึงเฉพาะแถวที่แก้ไข เร็วขึ้นจริง แต่คำสั่งซื้อที่ถูกลบยังค้างในรายงาน เรื่องแรก ถามก่อนว่าต้องรู้การลบไหม ถ้าต้องรู้ใช้ CDC เรื่องที่สอง ความสดเป็นคำถามแยก รอบเช้าพอก็ใช้ batch ต้องรู้ทันทีค่อยใช้ streaming เรื่องสุดท้าย ทุกแบบมีจุดที่ต้องเฝ้า เลือกแล้วต้องรู้ว่าจะพังตรงไหน

### ทำพรุ่งนี้
data engineer ลิสต์ตาราง 10 ตัวที่ใหญ่ที่สุด แล้วเขียนข้างแต่ละตัวว่า ลบจริงไหม · มี watermark เชื่อได้ไหม · ผู้ใช้ต้องสดแค่ไหน

---

## เจาะลึก
### โครงของต้นฉบับ
Stage 1 Change pattern: Source Data → "Small dataset and affordable full refresh?" Yes → Full Load · No → "Need deletes or change history? Or no reliable watermark?" No → Incremental · Yes → CDC
Stage 2 Delivery latency: "Continuous low latency needed?" No → Scheduled Batch · Yes → Streaming
ขวา: การ์ด 01–04 แต่ละใบมี flow สามกล่อง + Use case + Watch for (ดูถ้อยคำจากต้นฉบับ)

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| Full load: small reference tables | รวมถึงตารางที่ต้นทางลบแบบไม่มีร่องรอยและไม่มี CDC: ดึงทั้งหมดเป็นทางเดียวที่ถูก (อนุมาน) |
| Incremental: hard deletes can be missed | แก้ได้บางส่วนด้วย soft delete ที่ต้นทาง หรือเทียบคีย์เป็นรอบ ๆ (ความเห็น) |
| CDC: change retention and ordering | ถ้าระบบล่มนานกว่าอายุ log ต้อง snapshot ใหม่ทั้งตาราง |
| Streaming: lag, state and late events | ต้องออกแบบให้รับรายการซ้ำได้ (idempotent) ตั้งแต่แรก |

### มุมวิพากษ์
- ต้นไม้ตัดสินใจมองแค่ต้นทาง ไม่ได้ถามความสามารถของทีมดูแล CDC และ streaming ต้องมีคนเฝ้า 24 ชั่วโมงมากกว่า (ความเห็น)
- ไม่ได้พูดถึงต้นทางที่เป็น API ของ SaaS ซึ่งมักมีแค่ "updated since" ทำให้ต้องยอมรับปัญหาการลบ
- ชื่อ Delta Tables ในการ์ด Streaming ผูกกับ Databricks/Delta Lake ปลายทางอื่นใช้ได้เหมือนกัน

### นำไปใช้
- หัวหน้า data platform · ตัดสินวิธีดึงต่อตาราง · วัดเวลาที่ ERP ช้าช่วงดึงข้อมูล (baseline จาก monitoring เดิม)
- เจ้าของรายงานบัญชี · ตัดสินว่าความถูกต้องของการลบสำคัญแค่ไหน · วัดจำนวนรายการที่ไม่ตรงกับต้นทางต่อเดือน (ต้องวัดก่อน)
- DBA · ตัดสินอายุ log ที่เก็บ · วัดเวลาที่ระบบปลายทางล่มนานสุดในปีที่ผ่านมา

### คนฟังอาจถาม
- **CDC ดีที่สุด ใช้ทุกตารางเลยได้ไหม** — ได้ถ้าต้นทางรองรับ แต่มีต้นทุนดูแลสูงกว่า ตารางเล็กดึงทั้งหมดง่ายกว่า
- **incremental พลาดการลบบ่อยแค่ไหน** — ขึ้นกับว่าระบบต้นทางลบจริงหรือแค่ติดธง ไม่มีตัวเลขกลาง ต้องดูระบบของเรา
- **เริ่มยังไง** — ลิสต์ตารางใหญ่สิบตัว ตอบสามคำถามต่อตาราง แล้วเปลี่ยนตัวที่ผิดแบบที่สุดก่อน

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Full load | ดึงทั้งตารางแล้วแทนที่ปลายทาง | นับของทั้งร้าน | ง่ายและถูกต้อง แต่แพงเมื่อข้อมูลโต | ตารางสินค้า 3,000 รายการ | รอบพังกลางทางแล้วผู้ใช้เห็นข้อมูลครึ่งเดียว |
| Incremental load | ดึงเฉพาะแถวใหม่หรือแก้ไขตาม watermark | จดเฉพาะของเข้าออก | ลดภาระต้นทางมาก | `updated_at > เวลารอบก่อน` | มองไม่เห็นการลบจริง และเวลาที่ซ้ำกัน |
| Watermark | คอลัมน์ที่บอกว่าแถวถูกแก้ล่าสุดเมื่อไร | ตราประทับเวลา | เป็นจุดอ้างอิงของการดึงรอบถัดไป | `updated_at`, เลข sequence | ต้นทางแก้ข้อมูลโดยไม่อัปเดตคอลัมน์นี้ |
| Hard delete | ลบแถวออกจากฐานข้อมูลจริง | ทิ้งของไม่มีใบเบิก | ปลายทางไม่รู้ว่าต้องลบตาม | ยกเลิกคำสั่งซื้อแล้วลบทิ้ง | คิดว่าทุกระบบใช้ soft delete |
| Late event | เหตุการณ์ที่มาถึงช้ากว่าเวลาเกิดจริง | จดหมายมาช้า | ยอดรวมช่วงเวลานั้นต้องคำนวณใหม่ | สัญญาณจากมือถือที่ออฟไลน์ | ตัดรอบแล้วไม่รับของมาช้า |

**คำที่มีอยู่แล้ว:** [[glossary#Change Data Capture (CDC)]] — ภาพนี้เพิ่มว่าเลือกเมื่อไร · [[glossary#Streaming ingestion]] · [[glossary#Idempotency]] — จำเป็นกับ streaming

## ทบทวนความจำ
1. คำถามแรกของต้นไม้ตัดสินใจคืออะไร → ข้อมูลเล็กพอและดึงทั้งหมดได้คุ้มไหม
2. ทำไม incremental พลาดการลบ → แถวที่ถูกลบไม่มี watermark ใหม่ให้ดึง
3. CDC ต้องเฝ้าอะไร → snapshot แรก ลำดับการเปลี่ยน และอายุของ log
4. streaming กับ CDC ใช้ร่วมกันได้ไหม → ได้ CDC ป้อนเข้า stream ได้
5. กับดักคืออะไร → เลือกตามความชอบหรือความเร็ว โดยไม่ถามเรื่องการลบและความสดที่ใช้จริง

## เชื่อมโยง
- [[2026-12-08-six-data-pipeline-types]] — ภาพหกแบบตอบ "มีแบบไหนบ้าง" ภาพนี้ตอบ "เลือกแบบไหน" สำหรับขาดึงข้อมูล
- [[2026-12-07-data-models-to-knowledge-graphs-agentic-ai]] — CDC เป็นทางเข้าข้อมูลของชั้น Data Vault และ lakehouse

## ภาคผนวก
### โครงสร้างภาพ
ซ้าย: กรอบใหญ่ Stage 1 (flowchart สองคำถาม สามผลลัพธ์ สีส้ม น้ำเงิน ม่วง) และ Stage 2 (คำถามความหน่วง สองผลลัพธ์) · ขวา: การ์ดสี่ใบ 01 ส้ม 02 น้ำเงิน 03 ม่วง 04 เขียว · หัวเรื่องมี "Streaming?" ไฮไลต์เหลือง

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| watermark load มองไม่เห็นการลบจริง CDC เห็นเพราะ DELETE เป็น event ใน log | ✅ ยืนยัน | บทเรียน data warehouse (บทความ) https://datavidhya.com/learn/data-warehouse/loading-the-warehouse/change-data-capture/ · Sling docs https://docs.slingdata.io/examples/database-to-database/capture_deletes |
| CDC ต้องเริ่มด้วย snapshot ตั้งต้นหนึ่งครั้ง | ✅ ยืนยัน | แหล่งเดียวกับข้างบน + Debezium User Guide https://docs.redhat.com/en/documentation/red_hat_build_of_debezium/2.7.3/html-single/debezium_user_guide/index |
| ระบบล่มนานกว่าอายุ log ต้อง snapshot ใหม่ | ⚠️ ยังไม่ได้ตรวจกับเอกสารเฉพาะ (หลักการทั่วไป) | — |

### แหล่งอ้างอิง
- ภาพ "Full Load, Incremental, CDC or Streaming?" และโพสต์ LinkedIn (ผู้เขียนไม่ระบุในภาพ ผู้ใช้วางข้อความ 2026-12-08)

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว:**
- Title: Full Load, Incremental, CDC or Streaming? · Decision Tree on Change Pattern, Deletes, Latency, Source Capability
- Stage 1: Change Pattern · Source Data (Database / API / Files / Events) · Small dataset and affordable full refresh? (No change history required) · Need deletes or change history? Or no reliable watermark? (Check source capabilities) · Full Load (Read all rows, Replace snapshot) · Incremental (Read changed rows, Watermark required) · CDC (Capture changes (I / U / D), Supported feed needed)
- Stage 2: Delivery Latency · Continuous low latency needed? · Scheduled Batch (Full Load / Incremental / CDC) · Streaming (Event stream / CDC stream)
- 01 Full Load: Product Master → Full Extract → Replace Target · Use case: Small reference tables · Watch for: Repeated source reads
- 02 Incremental Load: Orders DB → Watermark Filter → Append / Merge · Use case: Hourly order updates · Watch for: Hard deletes can be missed
- 03 CDC: Transactional DB → Change Feed → Apply I / U / D · Use case: Customer replication · Watch for: Change retention and ordering
- 04 Streaming: Kafka / Events → Stream Processing → Delta Tables · Use case: Live transaction events · Watch for: Lag, state and late events

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `may only need to capture a few thousand changes` — แปล: ประมวลผลล้านแถวทุกคืน ทั้งที่เปลี่ยนจริงไม่กี่พัน
2. `understanding how the source data behaves` — แปล: เริ่มจากเข้าใจพฤติกรรมของข้อมูลต้นทาง
3. `Late updates, identical timestamps and physical deletes` — แปล: สามสิ่งที่ทำให้ incremental มีช่องโหว่
4. `CDC can also feed a streaming pipeline` — แปล: CDC ป้อน streaming ได้ ใช้ร่วมกัน
5. `A single enterprise data platform can use all four patterns` — แปล: แพลตฟอร์มเดียวใช้ได้ทั้งสี่แบบ

**อ้างตรง:** "Each pipeline should reflect its source behavior and business requirements."
**อ้างอิง:** ผู้เขียนไม่ระบุ · Full Load, Incremental, CDC or Streaming? · LinkedIn (ลิงก์ไม่ได้ให้มา) · เห็น 2026-12-08
