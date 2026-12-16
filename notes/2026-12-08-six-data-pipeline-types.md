---
title: Data pipeline หกแบบ — เลือกตามว่าข้อมูลต้องสดแค่ไหน
source: Types of Data Pipelines — ภาพและโพสต์ (ผู้เขียนไม่ระบุในข้อความที่ได้รับ)
source_date: unknown
captured: 2026-12-08
type: infographic
tags: [#data-engineering, #data-pipeline, #CDC, #streaming, #reverse-ETL]
related: [[2026-12-04-data-stack-one-order-journey]], [[2026-11-17-event-driven-architecture-tech-lead]], [[2026-11-23-kafka-llm-event-driven-backbone]], [[2026-12-03-core-banking-to-ai-first-banking]], [[2026-12-08-ingestion-full-incremental-cdc-streaming]], [[2026-12-08-data-engineering-architecture-aws-azure-gcp]], [[2026-12-16-testing-data-pipelines-seven-layers]]
---

# Data pipeline หกแบบ — เลือกตามว่าข้อมูลต้องสดแค่ไหน

**Infographic:** [2026-12-08-six-data-pipeline-types-infographic.html](../assets/2026-12-08-six-data-pipeline-types-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-08-six-data-pipeline-types-infographic.html)

**Replica:** [2026-12-08-six-data-pipeline-types-replica.html](../assets/2026-12-08-six-data-pipeline-types-replica.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-08-six-data-pipeline-types-replica.html)

> **คำถามที่เรื่องนี้ตอบ:** จะย้ายข้อมูลแบบไหนดี ทุกคืน ทุกห้านาที หรือทันทีที่เกิด แล้วต้องเลือกแบบเดียวไหม

## เข้าใจใน 2 นาที
ลองนึกถึงร้านค้าปลีกที่ขายทั้งหน้าร้านและออนไลน์ คำสั่งซื้อหนึ่งรายการต้องไปหลายที่ด้วยความเร็วต่างกัน ฝ่ายบัญชีรอยอดสิ้นวันได้ ทีมขายอยากเห็น dashboard ทุกห้านาที ทีมกันโกงต้องรู้ภายในวินาทีว่าบัตรนี้ผิดปกติ และทีมการตลาดอยากส่งกลุ่มลูกค้ากลับเข้า CRM เพื่อยิงโปรโมชั่น ถ้าใช้วิธีเดียวกับทุกงาน จะช้าเกินหรือแพงเกินเสมอ (ตัวอย่างสมมติ)

แก่นคือ ออกแบบ pipeline (ท่อส่งข้อมูลจากต้นทางไปปลายทาง) จากวิธีที่ธุรกิจใช้ข้อมูล ข้อมูลเปลี่ยนบ่อยแค่ไหน และต้องพร้อมใช้เร็วแค่ไหน เหมือนการส่งของ ใบแจ้งหนี้ส่งไปรษณีย์รายเดือนได้ ของสดต้องส่งด่วน ไม่มีบริษัทไหนส่งทุกอย่างด้วยมอเตอร์ไซค์ด่วน

### 3 เรื่องที่ต้องจำ
1. **หกแบบเรียงตามความสดและวิธีเริ่มทำงาน** — batch (ตามตารางเวลา) · micro-batch (ทีละก้อนเล็กทุกไม่กี่นาที) · streaming (ไหลต่อเนื่อง) · event-driven (เริ่มเมื่อมีเหตุการณ์) · CDC (จับเฉพาะแถวที่เปลี่ยน) · reverse ETL (ส่งข้อมูลที่วิเคราะห์แล้วกลับไประบบงาน) · *ในฉากของเรา:* ยอดบัญชีใช้ batch, dashboard ใช้ micro-batch, กันโกงใช้ streaming
2. **ไม่ต้องเลือกแบบเดียว** — แต่ละแบบใช้ร่วมกันได้ในแพลตฟอร์มเดียว · *ในฉากของเรา:* CDC ดึงคำสั่งซื้อที่เปลี่ยนจากฐานข้อมูลร้าน เข้า lakehouse แล้ว reverse ETL ส่งกลุ่มลูกค้ากลับเข้า CRM
3. **ตัดสินด้วยห้าคำถาม** — ต้องสดแค่ไหน ข้อมูลมากและเปลี่ยนบ่อยแค่ไหน ค่าประมวลผลเท่าไร ถ้าพังกู้คืนและข้อมูลตรงกันได้ไหม และปลายทางใช้อย่างไร · *ในฉากของเรา:* streaming กันโกงคุ้มเพราะช้าไปห้านาทีคือเงินหาย แต่ยอดบัญชีไม่คุ้ม

**คำช่วยจำ:** หกแบบตามความสด · ผสมกันได้ · ห้าคำถามก่อนเลือก

### ระวัง
- ตัวเลขความหน่วงในภาพ (ชั่วโมง นาที วินาที) เป็นค่าโดยประมาณ ขึ้นกับเครื่องมือและการตั้งค่า
- หกแบบไม่ได้อยู่ระนาบเดียวกัน event-driven คือ "วิธีเริ่ม" ส่วน batch/streaming คือ "จังหวะ" และ CDC มักวิ่งบน streaming

### เล่าต่อใน 1 นาที
> ไม่มี pipeline แบบไหนดีที่สุดครับ มีแต่แบบที่เหมาะกับงาน ลองนึกถึงคำสั่งซื้อเดียวที่ฝ่ายบัญชีรอได้ถึงสิ้นวัน แต่ทีมกันโกงต้องรู้ในไม่กี่วินาที เรื่องแรก มีหกแบบเรียงตามความสด ตั้งแต่ batch รายวันถึง streaming เรื่องที่สอง ใช้หลายแบบร่วมกันได้ เช่น CDC ดึงเข้า แล้ว reverse ETL ส่งกลับ CRM เรื่องสุดท้าย ก่อนเลือกให้ถามห้าข้อ เริ่มจากต้องสดแค่ไหนและแพงแค่ไหน แพลตฟอร์มเราใช้แบบไหนมากที่สุดครับ

### ทำพรุ่งนี้
หัวหน้าทีม data engineering ทำตารางหนึ่งหน้า: pipeline ที่มีอยู่ทุกตัว แบบที่ใช้ ความสดที่ผู้ใช้ต้องการจริง และค่าใช้จ่ายต่อเดือน

---

## เจาะลึก
### โครงของต้นฉบับ
หกกล่องสองคอลัมน์ แต่ละกล่องมี: ชื่อ + ป้ายจังหวะ (Scheduled / Near Real-Time / Real-Time / Event Triggered / Incremental / Insights to Action) → ประโยคเดียว → ภาพต้นทาง → ตัวประมวลผล → ปลายทาง → Use cases + Latency (ป้ายตรงตัวใน "ถ้อยคำจากต้นฉบับ")

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| ออกแบบตามการใช้ ความถี่การเปลี่ยน และความเร็วที่ต้องการ | เริ่มจากคนใช้ปลายทาง ไม่ใช่จากเครื่องมือที่ทีมถนัด |
| These patterns are not mutually exclusive | สถาปัตยกรรมจริงคือการผสม เช่น CDC → streaming → lakehouse → reverse ETL (อนุมาน) |
| CDC ซิงก์แบบเพิ่มเฉพาะส่วนโดยไม่ดึงทั้งตาราง | ลดภาระฐานข้อมูลต้นทาง แต่ต้องจัดการลำดับและ schema ที่เปลี่ยน (ความเห็น) |
| Reverse ETL ทำให้ insight นำไปใช้ได้ | ปิดวงจากวิเคราะห์กลับไปที่งานจริง ต้องมีเจ้าของข้อมูลปลายทาง |

### มุมวิพากษ์
- ไม่พูดถึง idempotency (รันซ้ำแล้วผลไม่ซ้ำ) ลำดับเหตุการณ์ และ exactly-once ซึ่งเป็นปัญหาหลักของ streaming และ CDC
- micro-batch เป็นทั้ง "แบบ" และ "วิธีที่เครื่องมือ streaming บางตัวทำงาน" เส้นแบ่งไม่ชัด
- ภาพมีโลโก้ Salesforce, HubSpot, Dynamics เป็นปลายทาง reverse ETL ตรงกับที่ผู้ขายเครื่องมืออธิบาย แต่ไม่ใช่ข้อบังคับ
- ไม่มีเรื่องคุณภาพข้อมูลและการเฝ้าดู pipeline (observability) ซึ่งกินเวลาทีมมากกว่าการสร้าง

### นำไปใช้
- **หัวหน้า data engineering** · ตัดสินว่า pipeline ไหนลดจาก streaming เป็น micro-batch ได้ · วัดค่าประมวลผลต่อเดือนก่อนและหลัง (ต้องวัดก่อน)
- **เจ้าของ dashboard ฝ่ายขาย** · ตัดสินความสดที่ต้องการจริง · วัดว่าคนเปิดดูถี่แค่ไหน (ต้องวัดก่อน)
- **ทีม CRM** · ตัดสินว่าข้อมูลไหนควร reverse ETL กลับ · วัดอัตราตอบรับแคมเปญจากกลุ่มที่ส่งกลับ

### คนฟังอาจถาม
- **"streaming กับ event-driven ต่างกันยังไง"** — streaming ไหลตลอดเวลา event-driven เริ่มทำงานเมื่อมีเหตุการณ์ เช่น ไฟล์มาถึง แล้วหยุด
- **"ทำทุกอย่างเป็น real-time ไปเลยไม่ดีกว่าเหรอ"** — แพงกว่าและซับซ้อนกว่า ถ้าคนใช้เปิดดูวันละครั้ง ความสดระดับวินาทีไม่มีค่า
- **"เริ่มยังไง"** — ทำตารางรายการ pipeline ที่มีอยู่ ใส่ความสดที่ต้องการจริงกับค่าใช้จ่าย แล้วหาตัวที่เร็วเกินจำเป็น

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Micro-batch | ประมวลผลข้อมูลก้อนเล็กทุกช่วงสั้น ๆ | รถรับส่งที่ออกทุกห้านาที ไม่รอเต็มคัน | สดพอสำหรับ dashboard โดยไม่แพงเท่า streaming | อัปเดต KPI ทุก 1–5 นาที | ตั้งช่วงสั้นเกินจนค่าใช้จ่ายเท่า streaming |
| Reverse ETL | ส่งข้อมูลที่จัดรูปแล้วจาก warehouse กลับไประบบงาน | ส่งผลวิเคราะห์กลับไปให้คนหน้างานใช้ | ทำให้ insight ไปถึง CRM, ระบบขาย, ระบบ risk | กลุ่มลูกค้าเสี่ยงเลิกใช้ ส่งเข้า CRM | ไม่มีเจ้าของข้อมูลฝั่งปลายทาง |
| Event-driven pipeline | pipeline ที่เริ่มเมื่อมีเหตุการณ์ | กริ่งดังแล้วค่อยเปิดประตู | ลดการรันตามตารางที่ไม่จำเป็น | ไฟล์จากซัพพลายเออร์มาถึงแล้วเริ่มโหลด | สับสนกับ streaming |

**คำที่มีอยู่แล้ว:** [[glossary#Change Data Capture (CDC)]] · [[glossary#Batch ingestion]] · [[glossary#Streaming ingestion]] · [[glossary#Transactional outbox]] — ภาพนี้รวมทุกแบบเป็นหกช่องเทียบกัน

## ทบทวนความจำ
1. ทำไมไม่ควรใช้ pipeline แบบเดียวกับทุกงาน → เพราะแต่ละงานต้องการความสดต่างกัน จะช้าเกินหรือแพงเกิน
2. CDC ต่างจาก batch อย่างไร → CDC จับเฉพาะแถวที่เพิ่ม แก้ ลบ ไม่ต้องดึงทั้งตาราง
3. reverse ETL ทำอะไร → ส่งข้อมูลที่วิเคราะห์แล้วจาก warehouse กลับเข้าระบบงาน เช่น CRM
4. ห้าคำถามก่อนเลือก pipeline คืออะไร → ความสด ปริมาณและความถี่การเปลี่ยน ค่าใช้จ่าย การกู้คืนและความถูกต้อง การใช้ปลายทาง
5. กับดักของภาพนี้ → หกแบบไม่ได้อยู่ระนาบเดียวกัน และไม่พูดถึง idempotency กับลำดับเหตุการณ์

## เชื่อมโยง
- [[2026-12-04-data-stack-one-order-journey]] — ตามคำสั่งซื้อเดียวผ่านทั้ง data stack ภาพนี้ขยายช่วง "ท่อ" ว่ามีหกแบบ
- [[2026-11-17-event-driven-architecture-tech-lead]] — รายละเอียดของ event-driven ฝั่งระบบงาน
- [[2026-11-23-kafka-llm-event-driven-backbone]] — Kafka เป็นแกนของ streaming และ CDC
- [[2026-12-03-core-banking-to-ai-first-banking]] — outbox และ idempotent ซึ่งภาพนี้ขาด
- [[2026-12-08-ingestion-full-incremental-cdc-streaming]] — ภาพหกแบบตอบ "มีแบบไหนบ้าง" ภาพนี้ตอบ "เลือกแบบไหน" สำหรับขาดึงข้อมูล
- [[2026-12-08-data-engineering-architecture-aws-azure-gcp]] — batch กับ streaming ในภาพ คือสองในหกแบบของ pipeline
- [[2026-12-16-testing-data-pipelines-seven-layers]] — batch, streaming, CDC ทดสอบต่างกันตรง reconciliation

## ภาคผนวก
### โครงสร้างภาพ
จัตุรัส หัวเรื่องดำ คำว่า "Data" สีแดง หกกล่องสองคอลัมน์ สีละกล่อง (ฟ้า ส้ม เขียว ม่วง แดง ฟ้าอมเขียว) แต่ละกล่องมีเลขวงกลม ชื่อตัวใหญ่ ป้ายจังหวะมุมขวา ภาพไหลซ้ายไปขวา และแถบล่าง Use cases | Latency

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| Reverse ETL ส่งข้อมูลจาก warehouse กลับไปเครื่องมือระบบงาน เช่น Salesforce, HubSpot, Dynamics | ✅ ยืนยัน (คำอธิบายของผู้ขาย) | ผู้ขาย: [Hightouch](https://hightouch.com/platform/reverse-etl) · [Census](https://getcensus.com/reverse-etl) |
| Reverse ETL ความหน่วงระดับนาทีถึงรายชั่วโมงตามรอบซิงก์ | ✅ สอดคล้อง (ราว 1–5 นาทีตามเครื่องมือ บางตัวโฆษณาต่ำกว่าวินาที) | บทความ: [DEV Community](https://dev.to/gowthampotureddi/reverse-etl-with-hightouch-census-rudderstack-operational-analytics-in-practice-2bip) |
| CDC จับ insert/update/delete จากต้นทาง | ⚠️ นิยามทั่วไป ไม่ได้ค้นแหล่งรอบนี้ (ผลค้นไม่ครอบคลุม) | — |
| ความหน่วงของแต่ละแบบในภาพ | ⚠️ ค่าประมาณทั่วไป ขึ้นกับเครื่องมือ | — |

### แหล่งอ้างอิง
- ภาพและโพสต์ "Types of Data Pipelines" — ผู้ใช้แนบ 2026-12-08 ผู้เขียนไม่ระบุ

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว:**
- Title: Types of Data Pipelines · Six common pipeline types, how they work, where they fit, and how they connect in a modern data platform.
- 1 BATCH · Scheduled (Hours / Daily) · Batch ETL (Transform) → Data Lake / Warehouse · Daily reports, billing, historical analysis · Latency: Hours to days
- 2 MICRO-BATCH · Near Real-Time (Minutes) · Micro-Batch (e.g., 1–5 min) → Warehouse / Lakehouse · Frequent KPI updates, near-real-time dashboards · Latency: Minutes
- 3 STREAMING · Real-Time (Seconds) · Streaming (Continuous Processing) → Real-Time Store · Analytics / Monitoring · IoT telemetry, fraud detection, live operational monitoring · Latency: Seconds (sub-second possible)
- 4 EVENT-DRIVEN · Event Triggered (On Demand) · File arrival · Order placed · API event → Process (ETL / ELT) → Target (Lake/Warehouse) · File processing, order workflows, external system events · Latency: Typically seconds to minutes
- 5 CHANGE DATA CAPTURE (CDC) · Incremental (As Changes Happen) · Source (OLTP / DB) → CDC: INSERT · UPDATE · DELETE → Data Lake / Warehouse · Database replication, operational to analytical sync · Latency: Seconds to minutes (near real-time)
- 6 REVERSE ETL · Insights to Action (Minutes / Scheduled) · Warehouse / Lakehouse (Modelled Data) → Reverse ETL (Sync / Activate) → Salesforce · HubSpot · Dynamics (logos) · CRM enrichment, lead scoring, customer segmentation · Latency: Minutes to hourly (based on sync)

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `designed around how the business consumes data` — แปล: ออกแบบจากวิธีที่ธุรกิจใช้ข้อมูล
2. `balancing data freshness, compute efficiency and operational complexity` — แปล: micro-batch คือการชั่งความสด ต้นทุน ความซับซ้อน
3. `reducing unnecessary scheduled executions` — แปล: event-driven ลดการรันตามตารางที่ไม่จำเป็น
4. `without repeatedly extracting entire datasets` — แปล: CDC ไม่ต้องดึงทั้งชุดซ้ำ
5. เกณฑ์ห้าข้อ: freshness · volume and change frequency · cost · recovery and consistency · downstream consumption

**อ้างตรง:** "These patterns are not mutually exclusive."

**อ้างอิง:** ผู้เขียนไม่ระบุ · Types of Data Pipelines · ไม่มีลิงก์ · วันที่ไม่ระบุ
