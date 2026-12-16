---
title: Top 6 Kafka Consumption Patterns — อ่าน ขยาย กู้คืน และ commit บน Kafka
source: "Top 6 Kafka Consumption Patterns" (ภาพ + โพสต์ LinkedIn) — Sumit Gupta (@sumonigupta) — ลิงก์ไม่ระบุ
source_date: unknown
captured: 2026-12-03
type: infographic
tags: [#kafka, #event-driven, #data-engineering, #reliability, #streaming]
related: [[2026-11-23-kafka-llm-event-driven-backbone]], [[2026-11-17-event-driven-architecture-tech-lead]], [[2026-11-11-integration-architecture-design-for-failure]], [[2026-12-03-etl-elt-dbt-what-changed]], [[2026-12-04-seven-cloud-native-patterns]], [[2026-12-13-end-to-end-data-engineering-18-lessons]]
---

# Top 6 Kafka Consumption Patterns — อ่าน ขยาย กู้คืน และ commit บน Kafka

**Infographic:** [kafka-consumption-patterns-infographic.html](../assets/kafka-consumption-patterns-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/kafka-consumption-patterns-infographic.html)

**Replica:** [kafka-consumption-patterns-replica.html](../assets/kafka-consumption-patterns-replica.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/kafka-consumption-patterns-replica.html)

> **คำถามที่เรื่องนี้ตอบ:** ระบบอ่าน event จาก Kafka แล้วช้า ลำดับสลับ ข้อความเสียทำทั้งคิวค้าง หรือตัดเงินซ้ำ ต้องเลือกวิธีอ่านแบบไหน

## เข้าใจใน 2 นาที
แอปส่งอาหารแห่งหนึ่งส่ง event การชำระเงินเข้า Kafka (ระบบท่อส่งเหตุการณ์ที่เก็บข้อความเรียงเป็นแถวในแต่ละ partition หรือช่องย่อย) มีสามทีมรออ่าน: ทีมบิลออกใบเสร็จ ทีมวิเคราะห์ทำรายงาน ทีมค้นหาอัปเดตประวัติคำสั่งซื้อ ช่วงเที่ยงคำสั่งซื้อพุ่ง ทีมบิลอ่านไม่ทัน บางคำสั่งซื้อได้ "คืนเงิน" ก่อน "จ่ายเงิน" และข้อความเสียหนึ่งรายการทำให้ใบเสร็จที่เหลือค้างทั้งแถว (ตัวอย่างสมมติ)

แก่นของภาพคือ Kafka ไม่ได้แค่ส่งข้อความ วิธีที่แอปอ่านข้อความเป็นตัวกำหนดว่าระบบขยายได้แค่ไหน ลำดับถูกไหม และพังแล้วฟื้นได้ไหม ภาพเสนอหกวิธีอ่าน เหมือนเคาน์เตอร์รับพัสดุ: จะเปิดกี่ช่อง ของลูกค้าคนเดียวกันต้องไปช่องเดียว ของมีปัญหาแยกไปกองรอ และทุกแผนกได้สำเนาของตัวเอง

### 3 เรื่องที่ต้องจำ
1. **ขยายด้วย partition ส่วนลำดับคุมด้วย key** — consumer group (กลุ่มผู้อ่านที่แบ่ง partition กัน) ให้หนึ่ง partition มีผู้อ่านหนึ่งตัว จำนวน partition จึงเป็นเพดานของคนอ่านพร้อมกัน ส่วนข้อความที่ใช้ key เดียวกันจะลง partition เดียวกันและเรียงลำดับเสมอ ลำดับมีแค่ภายใน partition · ในฉากของเรา: ใช้เลขคำสั่งซื้อเป็น key จ่ายเงินกับคืนเงินของคำสั่งซื้อเดียวกันจึงไม่สลับ และ topic มี 3 partition ทีมบิลเพิ่มผู้อ่านตัวที่ 4 ก็ไม่ช่วย
2. **ข้อความเสียอย่าให้ขวางทั้งแถว** — retry topic ส่งข้อความที่ล้มไปลองใหม่ทีหลังโดยเว้นระยะ (back-off) ถ้าลองจนหมดก็ส่งไป DLT (dead-letter topic หรือกองรอตรวจ) ข้อแลกคือลำดับต่อ key หายไป · ในฉากของเรา: ใบเสร็จที่ระบบภาษีตอบช้าไปรอใน retry ส่วนใบเสร็จอื่นออกต่อได้
3. **หนึ่ง event หลายผู้ใช้ และกู้สถานะได้** — แต่ละทีมตั้ง consumer group ของตัวเอง ได้สำเนาเต็มและนับตำแหน่ง (offset) เอง จะอ่านย้อนก็ไม่กระทบใคร compacted topic เก็บแค่ค่าล่าสุดต่อ key ไว้สร้าง cache หรือ state store ใหม่ตอนเริ่มระบบ และ exactly-once transaction บันทึกผลลัพธ์กับ offset พร้อมกันครั้งเดียว ไม่ให้ผลซ้ำ แต่รับประกันเฉพาะงานที่อ่านจาก Kafka แล้วเขียนกลับ Kafka · ในฉากของเรา: ทีมวิเคราะห์อ่านย้อนเดือนที่แล้วได้โดยทีมบิลไม่สะดุด

**คำช่วยจำ:** partition ขยาย · key เรียง · เสียแยกกอง · ทุกทีมได้สำเนา

### ระวัง
- exactly-once ของ Kafka จบที่ Kafka ถ้าขั้นสุดท้ายยิง API ธนาคารหรือเขียนฐานข้อมูลภายนอก ยังต้องกันซ้ำเองด้วย idempotency key (รหัสกันทำซ้ำ)
- ใช้ retry topic กับงานที่ต้องเรียงลำดับ (เช่น จ่ายแล้วคืน) ต้องคิดก่อน เพราะข้อความที่ไปรอ retry จะมาทีหลังข้อความถัดไปของ key เดียวกัน

### เล่าต่อใน 1 นาที
> Kafka ไม่ได้แค่ส่งข้อความนะครับ วิธีอ่านสำคัญกว่า ลองนึกถึงแอปส่งอาหารที่มีทีมบิล ทีมวิเคราะห์ ทีมค้นหาอ่าน event จ่ายเงินชุดเดียวกัน อยากอ่านเร็วขึ้นต้องเพิ่ม partition ไม่ใช่เพิ่มแค่คนอ่าน อยากให้จ่ายกับคืนเงินไม่สลับ ให้ใช้เลขคำสั่งซื้อเป็น key ข้อความเสียให้แยกไป retry แล้วไปกองรอตรวจ อย่าให้ขวางทั้งแถว แต่ละทีมมีกลุ่มของตัวเอง อ่านย้อนได้ไม่กระทบกัน และถ้าต้องไม่ซ้ำเลย ใช้ transaction ได้ แต่มันจบแค่ใน Kafka ระบบปลายทางต้องกันซ้ำเอง

### ทำพรุ่งนี้
เลือก topic ที่สำคัญที่สุดหนึ่งตัว จดสามอย่าง: มีกี่ partition · ใช้อะไรเป็น key · ข้อความที่ล้มตอนนี้ไปไหน

---

## เจาะลึก
### โครงของต้นฉบับ
หกกล่อง 2×3 แต่ละกล่องมีแผนภาพและ Use Cases สามข้อ

| Pattern | ทำอะไร | ข้อแลก |
|---|---|---|
| Consumer Groups | แบ่ง partition ให้ consumer ขนานกัน | consumer เกินจำนวน partition จะว่าง |
| Key-based Ordering | hash(key) % partitions → key เดียวกัน partition เดียวกัน | ลำดับแค่ภายใน partition |
| Compacted Topics | log cleaner เก็บค่าล่าสุดต่อ key | null value (tombstone) ลบ key |
| Retry Topics + DLQ | retry-1s, retry-2s แล้ว DLT | ลำดับต่อ key หาย |
| Multi-Group Fan-out | หลาย group อ่าน event เดียวกัน แต่ละ group มี offset เอง | ข้อมูลถูกอ่านหลายรอบ |
| Exactly-Once Transactions | output + offsets ใน atomic commit เดียว · read_committed | Kafka → Kafka เท่านั้น |

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| 3 partitions = max 3 active | ตั้งจำนวน partition ตามความต้องการขยายในอนาคต เพราะเพิ่มทีหลังทำให้ key ย้าย partition **(ความเห็น)** |
| Trade-off: per-key ordering is lost | งานที่ต้องเรียงลำดับอาจต้อง retry แบบหยุดรอ (blocking) แทน **(ความเห็น)** |
| Guarantee holds Kafka → Kafka only | ปลายทางนอก Kafka ต้องมี idempotency **(เรียบเรียง)** |

### มุมวิพากษ์
- Kafka 4.x มี share group (Queues for Kafka, KIP-932) ที่ให้ consumer มากกว่าจำนวน partition ได้ แลกกับไม่มีลำดับต่อ partition ภาพยังไม่พูดถึง ดู [[glossary#Share group (Queues for Kafka)]]
- `@RetryableTopic` เป็นของ Spring Kafka ไม่ใช่ของ Kafka เอง ภาษาอื่นต้องทำเองหรือใช้ไลบรารีอื่น
- เพิ่ม partition ภายหลังทำให้ hash(key) % partitions เปลี่ยน ลำดับของ key เดิมอาจสลับช่วงเปลี่ยน **(อนุมาน)**

### นำไปใช้
- **Tech lead ทีม platform** · ตัดสินจำนวน partition และ key ของ topic หลัก · วัด consumer lag ช่วงพีค (ต้องวัดก่อน)
- **ทีมบริการที่อ่าน event** · ตัดสินว่าข้อความแบบไหนไป retry แบบไหนไป DLT ทันที · วัดจำนวนข้อความใน DLT ต่อวันและเวลาที่ค้างก่อนมีคนดู
- **ทีมจ่ายเงิน** · ตัดสินจุดกันซ้ำที่ระบบปลายทาง · วัดจำนวนรายการซ้ำที่จับได้ต่อเดือน (เป้าศูนย์ที่ถึงลูกค้า)

### คนฟังอาจถาม
- **"เพิ่ม consumer แล้วไม่เร็วขึ้น ทำไม"** — consumer ในกลุ่มเดียวกันเกินจำนวน partition จะว่างรอ ต้องเพิ่ม partition
- **"DLQ กับ DLT ต่างกันไหม"** — ความหมายเดียวกัน DLT คือ dead-letter topic ที่ Kafka ใช้เป็นคิวรอตรวจ
- **"exactly-once แปลว่าไม่ซ้ำแน่นอนไหม"** — แน่นอนเฉพาะอ่านจาก Kafka แล้วเขียนกลับ Kafka ระบบภายนอกต้องกันซ้ำเอง

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Consumer group | กลุ่ม consumer ที่แบ่ง partition ของ topic กันอ่าน | ทีมพนักงานที่แบ่งช่องเคาน์เตอร์กัน | ขยายการประมวลผลแนวนอน | 3 partition × 3 consumer | เพิ่ม consumer เกิน partition แล้วคิดว่าเร็วขึ้น |
| Partition key | ค่าที่ใช้เลือก partition ของข้อความ | ป้ายบอกว่าของชิ้นนี้ไปช่องไหน | คุมลำดับต่อลูกค้าหรือต่อบัญชี | เลขคำสั่งซื้อ | key กระจุกไม่กี่ค่าจน partition หนึ่งแน่น |
| Compacted topic | topic ที่เก็บค่าล่าสุดต่อ key (cleanup.policy=compact) | สมุดที่เก็บแค่ที่อยู่ล่าสุดของแต่ละคน | กู้ cache และสถานะได้เร็ว | ตั้งค่าผู้ใช้ล่าสุด | คิดว่าเก็บประวัติครบทุกเวอร์ชัน |
| Dead-letter topic (DLT/DLQ) | topic เก็บข้อความที่ลองใหม่จนหมดแล้วยังล้ม | กองของมีปัญหารอตรวจ | ข้อความเสียไม่ขวางงานอื่น | ใบเสร็จที่ข้อมูลภาษีผิด | ไม่มีใครเฝ้าดูกอง DLT |
| Exactly-once transaction | commit output และ offset พร้อมกันครั้งเดียว | บันทึกงานกับที่คั่นหนังสือพร้อมกัน | ไม่มีผลซ้ำในงาน Kafka → Kafka | Kafka Streams exactly_once_v2 | คิดว่าครอบถึงระบบภายนอก |

**คำที่มีอยู่แล้ว:** [[glossary#Share group (Queues for Kafka)]]

## ทบทวนความจำ
1. topic มี 3 partition consumer ในกลุ่มเดียวกันทำงานพร้อมกันได้สูงสุดกี่ตัว → 3 ตัวที่เหลือว่างรอ
2. จะให้ event ของคำสั่งซื้อเดียวกันเรียงลำดับ ทำอย่างไร → ใช้เลขคำสั่งซื้อเป็น key
3. compacted topic เก็บอะไร และลบ key อย่างไร → ค่าล่าสุดต่อ key · ส่ง null value (tombstone)
4. ข้อแลกของ retry topic คืออะไร → ลำดับต่อ key หาย
5. exactly-once ของ Kafka ครอบถึงไหน → Kafka → Kafka เท่านั้น

## เชื่อมโยง
- [[2026-11-23-kafka-llm-event-driven-backbone]] — Kafka กับงาน AI ใช้ consumer group และ fan-out แบบเดียวกัน
- [[2026-11-17-event-driven-architecture-tech-lead]] — มุม tech lead ของ event-driven
- [[2026-11-11-integration-architecture-design-for-failure]] — retry, DLQ และ idempotency เป็นเรื่องออกแบบให้พังอย่างปลอดภัย
- [[2026-12-03-etl-elt-dbt-what-changed]] — ผู้เขียนคนเดียวกัน มองฝั่ง data pipeline แบบ batch
- [[2026-12-04-seven-cloud-native-patterns]] — subscriber group ในข้อ 3 คือ consumer group ของ Kafka และวิธีอ่านแบบต่าง ๆ
- [[2026-12-13-end-to-end-data-engineering-18-lessons]] — วิธีอ่าน Kafka (บทที่ 9)

## ภาคผนวก
### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| consumer group: consumer ที่ทำงานได้ไม่เกินจำนวน partition · share group (KIP-932) ผ่อนเงื่อนไขนี้แต่ไม่รับประกันลำดับ | ✅ ยืนยัน · สถานะ production ของ share group แหล่งขัดกัน (4.1 ยังไม่แนะนำ production · Thoughtworks บอกพร้อมตั้งแต่ 4.2) | โครงการ — [KIP-932](https://cwiki.apache.org/confluence/spaces/KAFKA/pages/255070434/KIP-932+Queues+for+Kafka) · บทวิเคราะห์ — [Thoughtworks Radar](https://www.thoughtworks.com/es-cl/radar/platforms/kafka-share-groups) |
| null value (tombstone) ลบ key ใน compacted topic | ✅ ยืนยัน · consumer ต้องอ่านทันภายใน delete.retention.ms (ค่าเริ่มต้น 24 ชม.) จึงเห็น tombstone | เอกสารผู้ขาย — [Confluent: Log Compaction](https://docs.confluent.io/kafka/design/log_compaction.html) |
| `@RetryableTopic` ทำ non-blocking retry และส่งต่อ DLT | ✅ ยืนยัน (Spring Kafka ไม่ใช่ Kafka core) · ค่าเริ่มต้น back-off 1000ms สูงสุด 3 ครั้ง | เอกสาร — [Spring Kafka retry topic](https://docs.spring.io/spring-kafka/reference/4.0/retrytopic/features.html) |
| Kafka Streams `exactly_once_v2` และ transaction รับประกัน Kafka → Kafka | ⚠️ ยังไม่ได้ตรวจในรอบนี้ (ผลค้นไม่ตรง) | — |

### แหล่งอ้างอิง
- Sumit Gupta (@sumonigupta) — "Top 6 Kafka Consumption Patterns" (ภาพ + โพสต์ LinkedIn)

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว (ภาพ):**
- หัว: Top 6 Kafka Consumption Patterns · How apps read, scale, recover and commit on Apache Kafka · Sumit Gupta @sumonigupta
- Consumer Groups: orders topic P0 P1 P2 → Consumer Group (Consumer 1–3, Consumer 4 ว่าง) · "3 partitions = max 3 active" · Use Cases: Scale processing horizontally · Each partition → one consumer per group · Extra consumers stay idle as standby
- Key-based Ordering: Producer → keyed msgs → hash(key) % partitions → P0 A1 A2 A3 "all key A, in order" · P1 B1 B2 "all key B, in order" · Use Cases: Per-customer / per-account event order · CDC changes for the same primary key · Order holds only within one partition
- Compacted Topics: Before A:1 B:1 A:2 C:1 B:2 A:3 → Log Cleaner → After C:1 B:2 A:3 · "keeps latest value per key" · State Store "rebuilt on restart" · cleanup.policy=compact · Use Cases: Latest state per key (users, configs) · Restore KTables, caches, state stores · Null value (tombstone) deletes a key
- Retry Topics + DLQ: main → Consumer ×fail → retry-1s, retry-2s "back-off, then re-read" → "retries exhausted" → DLT · @RetryableTopic · Use Cases: Retry transient errors without blocking · Park poison-pill messages for review · Trade-off: per-key ordering is lost
- Multi-Group Fan-out: Producer → payments "every group gets a full copy" → Billing offset 1042 · Analytics offset 877 · Search offset 1039 · Use Cases: One event feeds many services · Each group tracks its own offsets · Teams replay data independently
- Exactly-Once Transactions: input → Transactional App → one atomic commit (output, offsets) · transactional.id · read_committed · Use Cases: Read-process-write with no duplicates · Kafka Streams: exactly_once_v2 · Guarantee holds Kafka → Kafka only

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `Kafka is more than just a message broker` — แปล: Kafka เป็นมากกว่าตัวส่งข้อความ
2. `consume … impact scalability, reliability, message ordering, and fault tolerance` — แปล: วิธีอ่านกระทบการขยาย ความน่าเชื่อถือ ลำดับ และการทนความผิดพลาด
3. `Moves persistent failures to a dead-letter topic for investigation` — แปล: ข้อความที่ล้มซ้ำย้ายไปกองรอตรวจ
4. `Atomically commits output records and consumer offsets` — แปล: commit ผลลัพธ์กับ offset พร้อมกัน

**อ้างตรง:** "Kafka is more than just a message broker."
**อ้างอิง:** Sumit Gupta · Top 6 Kafka Consumption Patterns (ภาพ + โพสต์ LinkedIn) · ลิงก์ไม่ระบุ · บันทึก 2026-12-03
