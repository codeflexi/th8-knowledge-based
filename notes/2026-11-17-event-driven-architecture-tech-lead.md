---
title: Event-driven architecture สำหรับ tech lead — เป้าหมายคือลดการพึ่งพากัน ไม่ใช่แค่ส่งข้อความแบบ async
source: 'Infographic "Things Every Technical Lead Should Know: Event-Driven Architecture" (พื้นสีเข้ม ไม่ระบุผู้เขียน) — ผู้ใช้แนบมา ไม่มีลิงก์'
source_date: unknown
captured: 2026-11-17
type: infographic
tags: [#event-driven, #integration-architecture, #kafka, #reliability, #system-design]
related: [[2026-11-11-integration-architecture-design-for-failure]], [[2026-11-13-target-enterprise-architecture-layers]], [[2026-11-17-self-service-data-platform-ai-agents]], [[2026-11-11-redis-ten-use-cases]], [[2026-11-17-integration-to-autonomous-orchestration]], [[2026-11-17-ai-replayability]], [[2026-11-23-kafka-llm-event-driven-backbone]], [[2026-12-03-core-banking-to-ai-first-banking]], [[2026-12-03-kafka-consumption-patterns]], [[2026-12-04-seven-cloud-native-patterns]], [[2026-12-08-six-data-pipeline-types]]
---

# Event-driven architecture สำหรับ tech lead — เป้าหมายคือลดการพึ่งพากัน

**Infographic:** [eda-infographic.html](../assets/eda-infographic.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

**Replica:** [eda-replica.html](../assets/eda-replica.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

<!-- ═══ ชั้น 1: สรุปหน้าเดียว ═══ -->
## สรุปหน้าเดียว
**แก่นในประโยคเดียว:** EDA ให้ระบบต้นทางประกาศว่า "มีเหตุการณ์เกิดขึ้น" ครั้งเดียว แล้วระบบอื่นมารับเองผ่าน broker จึงเพิ่มหรือเปลี่ยนผู้รับได้โดยไม่ต้องแก้ต้นทาง — แต่ได้ผลจริงเมื่อออกแบบทางพัง (retry, DLQ, replay, monitoring) และมีวินัยเรื่อง event (ชื่อ schema version idempotent ordering)
**ภาพเปรียบ:** ประกาศเสียงตามสายในหมู่บ้าน: ผู้ใหญ่บ้านประกาศครั้งเดียวว่า "รถขยะมาพรุ่งนี้" ใครเกี่ยวข้องก็ฟังแล้วทำเอง ไม่ต้องเดินเคาะประตูทีละบ้าน และบ้านใหม่ที่ย้ายมาก็ฟังได้โดยผู้ใหญ่บ้านไม่ต้องเปลี่ยนวิธีประกาศ (อนุมาน)
**จำ 3 ข้อ**
1. **ลดการพึ่งพา ไม่ใช่แค่ async** — แบบเรียกตรงต่อกันเป็นโซ่: เชื่อมเพิ่ม → พึ่งพาเพิ่ม → กระทบกว้าง → เปลี่ยนช้า · แบบ event: ต้นทางไม่รู้จักผู้รับ เพิ่มผู้รับได้เอง
2. **ออกแบบทางพังตั้งแต่แรก** — retry แบบ exponential backoff · dead letter queue · monitoring (metrics, logs, tracing, alerts) · event replay
3. **วินัยของ event** — ชื่อและ schema ชัด · versioning ไม่ทำผู้รับเดิมพัง · consumer รับซ้ำได้ (idempotent) · ลำดับต่อ aggregate · schema รองรับย้อนหลังและไปข้างหน้า · วัดได้
**คำช่วยจำ:** "ลดการพึ่งพา · ออกแบบทางพัง · วินัยของ event"
**ภาพรวมเป็นขั้นตอน:** Business event (OrderPlaced) → publisher (Order service) → broker (Kafka / RabbitMQ / Service Bus / Event Hubs) → consumers (stock, payment, notification, analytics, ERP/MES/CRM)
**Think on Your Feet (60–90 วินาที)** — โครง: Problem → Cause → Solution
> หลายทีมบอกว่าระบบเพิ่มฟีเจอร์ยากขึ้นทุกปี มีสามเรื่อง… ปัญหา คำสั่งซื้อหนึ่งรายการต้องเรียกระบบสต็อก ชำระเงิน แจ้งเตือน วิเคราะห์ และ ERP ต่อกันเป็นโซ่ ระบบไหนช้าหรือล่มก็ลากทั้งเส้น… สาเหตุ ทุกการเชื่อมใหม่คือการพึ่งพาใหม่ ระบบสั่งซื้อต้องรู้จักทุกระบบปลายทาง… ทางแก้ ให้ระบบสั่งซื้อประกาศเหตุการณ์ "สั่งซื้อแล้ว" ครั้งเดียวผ่าน broker ใครเกี่ยวข้องมารับเอง เพิ่มระบบใหม่ไม่ต้องแก้ระบบสั่งซื้อ แต่ต้องมี retry, คิวเก็บ event ที่พัง และการเล่นซ้ำไว้ด้วย — ระบบของคุณตอนนี้ คำสั่งซื้อหนึ่งรายการต้องเรียกตรงกี่ระบบ?
**ทำพรุ่งนี้ได้เลย:** วาดเส้นทางของธุรกรรมหลักหนึ่งตัว (เช่น สั่งซื้อ) นับว่าเรียกตรงกี่ระบบ ระบบไหนต้องตอบทันที ระบบไหนรอได้ ระบบที่รอได้คือผู้สมัครแรกของ event
**⚠️ ข้อควรระวัง:** สถิติในภาพ (67% Gartner, 45% Forrester, 66% Confluent) หาต้นทางไม่เจอ ห้ามยกไปอ้าง · ดาวเปรียบเทียบ broker เป็นความเห็นของผู้ทำภาพ · EDA เพิ่มความซับซ้อน (eventual consistency, ไล่หาปัญหายากขึ้น) ไม่ใช่ทุกการเชื่อมต่อควรเป็น event

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## ต้นฉบับพูดว่า vs ตีความ
**ตอบคำถาม:** EDA แก้ปัญหาอะไร และ tech lead ต้องตัดสินใจเรื่องอะไรบ้าง · **ทำไมตอนนี้:** ระบบหลักต้องเชื่อมกับ data platform, AI agent และระบบโรงงานมากขึ้น การเรียกตรงทุกคู่โตไม่ทัน
| ต้นฉบับพูดว่า | เราตีความว่า |
|---|---|
| ไม่ใช่เรื่อง asynchronous messaging แต่เป็นเรื่องลดการพึ่งพา (เรียบเรียง) | วัดความสำเร็จจากจำนวนระบบที่ต้องแก้เมื่อเพิ่มผู้รับใหม่ ไม่ใช่จากความเร็ว |
| ทุกการเชื่อมใหม่เพิ่มผลกระทบและความซับซ้อน | ต้นทุนของการเรียกตรงโตตามจำนวนคู่ระบบ ไม่ใช่ตามจำนวนระบบ |
| reliability & operability: retry, DLQ, monitoring, replay | ส่วนที่ทีมมักข้ามแต่เป็นตัวตัดสินว่าใช้จริงได้ไหม |
| ตัวอย่างโรงงาน: PLC → broker → MES, ERP, แจ้งซ่อม, dashboard, analytics | เหมาะกับโรงงานไทยที่มีระบบหลายรุ่น เพิ่มผู้รับข้อมูลเครื่องจักรได้โดยไม่แตะ PLC |
| เทคโนโลยีทำให้เป็นไปได้ สถาปัตยกรรมเป็นตัวกำหนดคุณค่า (เรียบเรียง) | เลือก Kafka ไม่ได้ทำให้ระบบหลวมตัวลงเอง ถ้า event ยังผูกกับรายละเอียดภายในของผู้ส่ง |
## หลักการสำคัญ
1. **ประกาศข้อเท็จจริงทางธุรกิจ ไม่ใช่สั่งงาน** — "OrderPlaced" ดีกว่า "UpdateInventory" เพราะผู้ส่งไม่ต้องรู้ว่าใครทำอะไรต่อ
2. **รับซ้ำได้เสมอ** — broker ส่วนใหญ่รับประกัน at-least-once ผู้รับต้อง idempotent
3. **ลำดับเท่าที่ธุรกิจต้องการ** — รับประกันลำดับต่อ aggregate (เช่น ต่อคำสั่งซื้อ) ไม่ใช่ทั้งระบบ
4. **ทุก event ต้องตามรอยได้** — correlation id, tracing, DLQ ที่มีคนดูแล
## เฟรมเวิร์ก
```
แบบเดิม: Order → Inventory → Payment → Notification → Analytics → ERP/MES/CRM (เรียกตรงต่อกัน)
แบบ EDA: Business event → Publisher → Broker → Consumers (หลายตัว ต่างคนต่างรับ)
       + Reliability: Retry (backoff) · Dead letter queue · Monitoring · Event replay
       + Considerations: event design · versioning · idempotent consumers · ordering · schema evolution · observability
```
## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Loose coupling / Tight coupling | tight: ระบบรู้จักและเรียกกันตรง พังพร้อมกัน · loose: ระบบคุยผ่านสัญญากลาง เปลี่ยนแยกกันได้ | ต่อสายไฟตรงทุกเครื่อง vs เสียบปลั๊กมาตรฐาน | เปลี่ยนหรือเพิ่มระบบโดยไม่ลามไปทั้งองค์กร | ระบบแจ้งเตือนล่ม แต่สั่งซื้อยังรับได้ | ใช้ broker แต่ event พกรายละเอียดภายในจนผู้รับผูกกับผู้ส่งเหมือนเดิม |
| Event replay | อ่าน event ที่เก็บไว้ซ้ำเพื่อสร้างข้อมูลใหม่หรือกู้สถานะ | ย้อนเทปกล้องวงจรปิดดูเหตุการณ์ | กู้ระบบปลายทางหรือสร้างรายงานใหม่โดยไม่ขอต้นทางส่งซ้ำ | ระบบ analytics ใหม่อ่าน event ย้อนหลัง 30 วัน | replay แล้วผู้รับที่ไม่ idempotent ทำงานซ้ำ เช่น ส่งอีเมลซ้ำ |
| Delivery semantics | การรับประกันการส่ง: at-most-once (อาจหาย) · at-least-once (อาจซ้ำ) · exactly-once (ไม่หายไม่ซ้ำ ภายใต้เงื่อนไข) | ไปรษณีย์ธรรมดา vs ลงทะเบียนที่อาจได้แจ้งซ้ำ | กำหนดว่าผู้รับต้องจัดการซ้ำหรือหายอย่างไร | Kafka exactly-once ภายใน Kafka ด้วย idempotent producer + transaction | คิดว่า exactly-once ครอบคลุมการเขียนฐานข้อมูลหรือเรียก API ภายนอกด้วย |
**คำที่มีอยู่แล้ว:** [[glossary#Event bus / Message broker]] · [[glossary#Idempotency]] · [[glossary#Dead-letter queue (DLQ)]] · [[glossary#Schema evolution]] · [[glossary#Transactional outbox]] — ภาพไม่พูดถึง แต่จำเป็นเพื่อให้บันทึกฐานข้อมูลกับประกาศ event ไปด้วยกัน · [[glossary#API-first & event-driven]]
## มุมวิพากษ์
- **สถิติไม่มีแหล่ง:** ค้นแล้วไม่พบตัวเลข 67% (Gartner) และ 45% ภายในปี 2027 (Forrester) รายงาน Confluent ปี 2026 ใช้ตัวเลขอื่น (เช่น 89% ระบุว่าเร็วขึ้นในการออกสู่ตลาด) ไม่ใช่ 66%
- **ไม่ใช่ทุกอย่างควรเป็น event:** คำถามที่ต้องได้คำตอบทันที (เช่น ตรวจวงเงินก่อนยืนยันคำสั่งซื้อ) ยังควรเป็น API call
- **ราคาที่ต้องจ่าย:** eventual consistency, ไล่ปัญหาข้ามหลายระบบยาก, ต้องมีคนดูแล broker และ DLQ
- **ตารางดาว** เป็นการให้คะแนนแบบความเห็น · "exactly-once" ของ Kafka มีผลภายใน Kafka ไม่ครอบคลุมผลข้างเคียงภายนอก
- **ขาด outbox pattern** ซึ่งเป็นปัญหาที่เจอบ่อยที่สุดในการเริ่มใช้ event กับฐานข้อมูลเดิม
## นำไปใช้
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง (รวมการไม่ทำ) | ตัวชี้วัด (baseline) |
|---|---|---|---|
| เลือก business event แรก 1–2 ตัวจากธุรกรรมหลัก | tech lead + เจ้าของ process | ไม่ทำ: การเชื่อมตรงเพิ่มทุกโครงการ | จำนวนระบบที่ต้องแก้เมื่อเพิ่มผู้รับใหม่ (ต้องวัด baseline ก่อน) |
| ตั้งมาตรฐานชื่อ schema และ versioning ใน schema registry | integration lead | event ปล่อยตามใจทีม | % event ที่มี schema ลงทะเบียน |
| บังคับ idempotent consumer + DLQ ที่มีเจ้าของ | ทีมผู้รับแต่ละทีม | ข้อมูลซ้ำ หรือ event ค้างใน DLQ ไม่มีใครดู | อายุของข้อความใน DLQ · อัตราซ้ำ |
| เลือก broker ตามงาน ไม่ตามกระแส | architect | Kafka กับงานเล็กที่ RabbitMQ/Service Bus พอ = ดูแลหนัก | ต้นทุนดูแลต่อเดือน · latency |
**ตัวอย่างในบริบทไทย (สมมติ):** โรงงานชิ้นส่วนยานยนต์ — PLC แจ้ง "เครื่องจักร 7 อุณหภูมิเกิน" ไปที่ broker · MES บันทึกเหตุการณ์ · ทีมซ่อมบำรุงได้แจ้งเตือน · dashboard อัปเดต · analytics เก็บไว้ทำนายการเสีย · ปีหน้าเพิ่ม AI agent ที่อ่าน event เดียวกันโดยไม่ต้องแก้ PLC หรือ MES
## เล่าต่อ
- **ถาม (เข้าใจ):** ต่างจาก API ยังไง → **ตอบ:** API คือ "ขอให้ทำ" และรอคำตอบ event คือ "บอกว่าเกิดอะไรขึ้น" แล้วใครเกี่ยวข้องไปทำเอง ใช้คู่กันได้
- **ถาม (ท้าทาย):** มันซับซ้อนกว่าเรียกตรงไม่ใช่เหรอ → **ตอบ:** ใช่ ในวันแรก แต่เมื่อมีผู้รับ 5 ระบบขึ้นไป การเพิ่มระบบที่ 6 แบบเรียกตรงต้องแก้ต้นทางทุกครั้ง แบบ event ไม่ต้อง
- **ถาม (เริ่มยังไง):** → **ตอบ:** เลือกธุรกรรมเดียวที่มีผู้รับหลายระบบ ใช้ outbox pattern ประกาศ event พร้อม DLQ และ monitoring แล้วย้ายผู้รับทีละระบบ
## ทบทวนความจำ
1. ภาพบอกว่า EDA เป็นเรื่องอะไรถ้าไม่ใช่ async → ลดการพึ่งพากันระหว่างระบบ
2. กลไก reliability สี่ข้อ → retry แบบ backoff · dead letter queue · monitoring · event replay
3. ทำไม consumer ต้อง idempotent → broker ส่วนใหญ่ส่งแบบ at-least-once และการ replay ทำให้รับซ้ำได้
4. ควรรับประกันลำดับระดับไหน → ต่อ aggregate เช่นต่อคำสั่งซื้อ ไม่ใช่ทั้งระบบ
5. เมื่อไรไม่ควรใช้ event → เมื่อผู้เรียกต้องได้คำตอบทันทีก่อนทำขั้นต่อไป
## เชื่อมโยง
- [[2026-11-11-integration-architecture-design-for-failure]] — ออกแบบทางพัง (DLQ, idempotency, outbox) ในบริบท integration ที่ละเอียดกว่า
- [[2026-11-13-target-enterprise-architecture-layers]] — แถบ API-first & event-driven ในชั้น application ของ Target EA
- [[2026-11-17-self-service-data-platform-ai-agents]] — streaming และ CDC ป้อน data platform ด้วย event ชุดเดียวกัน
- [[2026-11-11-redis-ten-use-cases]] — Redis Streams / pub-sub เป็นทางเลือก broker ขนาดเล็ก
- [[2026-11-17-integration-to-autonomous-orchestration]] — event streaming ที่เป็นรางหนึ่งในหกของ orchestration fabric รวมวินัยของ event
- [[2026-11-17-ai-replayability]] — event replay ใน EDA ใช้ประมวลผลซ้ำ ส่วน replay ของ AI ใช้อธิบายและตรวจ
- [[2026-11-23-kafka-llm-event-driven-backbone]] — หลัก event-driven ทั่วไป โน้ตนี้คือการใช้กับ AI
- [[2026-12-03-core-banking-to-ai-first-banking]] — วินัยของ event (idempotent, schema, replay) ที่ขั้น 04 ต้องใช้
- [[2026-12-03-kafka-consumption-patterns]] — มุม tech lead ของ event-driven
- [[2026-12-04-seven-cloud-native-patterns]] — ข้อ 3 ของภาพนี้ในเชิงลึก: ออกแบบทางพัง retry DLQ และวินัยของ event
- [[2026-12-08-six-data-pipeline-types]] — รายละเอียดของ event-driven ฝั่งระบบงาน

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->
## ภาคผนวก
### ข้อความจากภาพ
**แหล่งภาพ:** infographic พื้นน้ำเงินเข้ม ไม่มีชื่อผู้เขียน
**หัวเรื่อง:** Things every technical lead should know · Event-Driven Architecture · ไม่ใช่เรื่อง asynchronous messaging แต่เป็นเรื่องลดการพึ่งพา (เรียบเรียง)
**The problem: tight coupling:** ธุรกรรมเดียวทำให้เกิดการเรียกตรงต่อกันเป็นโซ่ ทุกการเชื่อมใหม่เพิ่มผลกระทบและความซับซ้อน (เรียบเรียง) · Order service → Inventory → Payment → Notification → Analytics → ERP/MES/CRM · More integrations = more dependencies · more dependencies = more impact · more impact = slower change
**The solution:** Business event (Order placed) → Event publisher (Order service) → Event broker (Kafka · RabbitMQ · Azure Service Bus · Azure Event Hubs) → Event consumers (Inventory · Payment · Notification · Analytics · ERP/MES/CRM)
**Why it matters:** loose coupling · independent · scalability · resilience · fault isolation · event replay · faster evolution
**Reliability & operability:** Retries (handle transient failures with exponential backoff) · Dead letter queue (capture failed events for later analysis) · Monitoring & observability (metrics, logs, tracing, alerts) · Event replay (reprocess events for recovery or reconciliation)
**EDA adoption is growing:** 67% of organizations plan to increase investment in event-driven architectures over the next 2 years (Gartner) · 45% of enterprise applications will be event-driven by 2027 (Forrester) · 66% of enterprises using EDA report improved agility and faster time to market (Confluent)
**Popular event brokers compared:** Kafka — high-throughput streaming, real-time data pipelines · ★★★★★ · at-least-once / exactly-once · strong (big data, streaming, cloud) · RabbitMQ — reliable messaging, complex routing · ★★★ · at-least-once · mature, flexible · Azure Service Bus — enterprise integration, reliable messaging · ★★★ · at-least-once · Azure native integration · Azure Event Hubs — high-volume event ingestion, telemetry · ★★★★ · at-least-once · Azure native, big data ready
**Industrial use case:** Machine/PLC event occurs → event published to broker → MES updated → ERP synchronized → maintenance alerted → dashboards refreshed → analytics triggered
**Architectural considerations:** Event design (clear, meaningful names and schemas) · Event versioning (evolve without breaking consumers) · Idempotent consumers (process duplicates safely) · Ordering (requirements per aggregate) · Schema evolution (backward and forward compatibility) · Observability (you can't improve what you can't see)
**แถบล่าง:** EDA ลดการพึ่งพาให้ระบบพัฒนาได้อิสระ · เทคโนโลยีทำให้เป็นไปได้ สถาปัตยกรรมกำหนดคุณค่า (เรียบเรียง)
**โครงสร้างภาพ:** บนซ้ายปัญหา (โซ่สีแดง) → กลางทางแก้ (ลูกศรไปขวา broker กรอบเขียว) → ขวาประโยชน์ · แถว reliability ใต้ทางแก้ · แถวกลางเป็นสถิติ ตาราง broker และตัวอย่างโรงงาน · ล่างเป็นข้อพิจารณา 6 ข้อ · ข้อความหลักอยู่ใต้หัวเรื่อง
### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| 67% วางแผนเพิ่มการลงทุน EDA ใน 2 ปี (Gartner) · 45% ของแอปองค์กรเป็น event-driven ภายใน 2027 (Forrester) | ⚠️ หาต้นทางไม่พบ เอกสารของ Gartner/Forrester ที่ค้นเจอไม่มีตัวเลขนี้ | [Gartner abstracts](https://www.gartner.com/en/documents/8342117) · [Forrester report](https://www.forrester.com/report/the-future-of-event-driven-architecture-for-digital-transformation/RES176630) (ต้นทาง แต่ปิดเนื้อหา) |
| 66% รายงาน agility ดีขึ้น (Confluent) | ⚠️ ไม่พบตัวเลขนี้ — Confluent 2026 Data Streaming Report ระบุ 89% ว่าออกสู่ตลาดเร็วขึ้น | [Confluent 2026 report](https://www.confluent.io/resources/report/2026-data-streaming-report) (ผู้ขาย) |
| Kafka รองรับ exactly-once | ✅ ผ่าน idempotent producer + transaction (`read_committed`) แต่ไม่ครอบคลุมผลข้างเคียงภายนอก เช่น เขียนฐานข้อมูลหรือเรียก API | [Conduktor](https://conduktor.io/glossary/exactly-once-semantics-in-kafka) (รอง) |
### แหล่งอ้างอิง
- Infographic ที่ผู้ใช้แนบ (2026-11-17)
- Confluent 2026 Data Streaming Report · Conduktor glossary — exactly-once semantics in Kafka
