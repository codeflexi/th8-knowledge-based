---
title: Integration architecture — ออกแบบทางพัง ไม่ใช่แค่ต่อ API
source: Integration Architecture Is More Than Connecting APIs (post + infographic "Integration Architecture — Design for Reliable, Secure and Scalable Business Flows") — ผู้โพสต์ไม่ระบุ — LinkedIn
source_date: unknown
captured: 2026-11-11
type: infographic
tags: [#integration-architecture, #event-driven, #reliability, #enterprise-architecture, #API]
related: [[2026-11-11-eea-part20-capability-maturity-coherence]], [[2026-11-11-retail-business-capability-architecture-pl]], [[2026-11-11-how-a-bank-works-interview]], [[2026-11-11-onelake-five-architecture-patterns]], [[2026-11-11-ea-stop-enforcing-start-influencing]], [[2026-11-11-redis-ten-use-cases]], [[2026-11-11-multi-agent-orchestration-vs-swarm]], [[2026-11-12-architecture-lifecycle-management]], [[2026-11-12-ai-agent-context-types]], [[2026-11-13-target-enterprise-architecture-layers]], [[2026-11-17-event-driven-architecture-tech-lead]], [[2026-11-17-integration-to-autonomous-orchestration]], [[2026-11-18-supply-chain-platform-integration]], [[2026-11-23-kafka-llm-event-driven-backbone]], [[2026-12-03-kafka-consumption-patterns]]
---

# Integration architecture — ออกแบบทางพัง ไม่ใช่แค่ต่อ API

<!-- ═══ ชั้น 1: สรุปหน้าเดียว (~40 บรรทัด) ═══ -->
## สรุปหน้าเดียว

**แก่นในประโยคเดียว:** การเชื่อมระบบที่ดีไม่ได้วัดจากว่าส่งข้อมูลถึงกันเร็วแค่ไหน แต่วัดจากว่ากระบวนการธุรกิจทั้งเส้นยังถูกต้องไหม ตอนที่ระบบใดระบบหนึ่งพัง

**ภาพเปรียบ:** สั่งอาหารผ่านแอปเดลิเวอรี่ ถ้าแค่ส่งออร์เดอร์ถึงร้านได้ก็เหมือนต่อ API เสร็จ แต่แอปจริงต้องคิดต่อว่า ถ้าร้านไม่กดรับจะส่งซ้ำไหม (retry) ส่งซ้ำแล้วร้านทำสองจานไหม (idempotency) ถ้าตัดเงินแล้วร้านปิดจะคืนเงินยังไง (compensation) และเราดูได้ไหมว่าออร์เดอร์ค้างอยู่ตรงไหน (tracking = observability) (ภาพเปรียบ ใช้อธิบายกลไก)

**จำ 3 ข้อ**
1. **เลือกทางเชื่อมตามธุรกิจ** — API (ต้องได้คำตอบทันที), event/messaging (ไม่ต้องรอกัน), batch (ปริมาณมาก ไม่เร่ง) และวาง security กับมาตรฐานไว้เป็นฐาน
2. **ออกแบบทางพังตั้งแต่ต้น** — timeout + retry ต้องคู่กับ idempotency, ข้อความที่ประมวลผลไม่ได้ไปลง DLQ, และงานที่ทำไปแล้วครึ่งทางต้องมี compensation (saga)
3. **ตามรอยได้ทุกธุรกรรม** — correlation ID, log, metric, tracing, alert, audit พอพังต้องรู้ว่าพังที่ไหนและทำไม

**คำช่วยจำ:** "เลือกทาง · ออกแบบทางพัง · ตามรอยได้"
**ประโยคปิดของต้นฉบับ:** สร้างให้ทางปกติทำงาน แต่ออกแบบให้ทางพังรับมือได้ (เรียบเรียง)

**ภาพรวมเป็นขั้นตอน:** Channels → API Gateway (security, rate limit, routing) → Integration Layer (orchestration, transform, error handling) → Event Bus → Order / Inventory / Payment / Notification → (ถ้าพัง) Retry หรือ Compensation Event → ทุกจุดส่งข้อมูลเข้า Observability

**Think on Your Feet (60–90 วินาที)** — โครง: Problem → Cause → Solution
> โปรเจกต์เชื่อมระบบส่วนใหญ่เริ่มจากโจทย์ว่า ระบบ A ส่งข้อมูลไประบบ B ทดสอบผ่าน ก็ถือว่าเสร็จ ผมว่ามีสามเรื่องที่ต้องคิดต่อครับ
> **ปัญหา** คือวันจริงระบบปลายทางล่มได้ ข้อความมาซ้ำได้ ข้อมูลมาไม่ครบได้ และบางระบบทำสำเร็จขณะที่อีกระบบล้มเหลว
> **สาเหตุ** คือเราออกแบบแค่ทางปกติ แล้วถือว่าเรื่องพังเป็นรายละเอียดตอน implement
> **ทางแก้** คือตัดสินเรื่องทางพังตั้งแต่ระดับ architecture ยกตัวอย่างออร์เดอร์ออนไลน์ ถ้าจองสต็อกแล้วแต่ตัดเงินไม่ผ่าน ต้องกำหนดไว้ก่อนว่าจะคืนสต็อก หรือจะลองตัดเงินใหม่ และทำยังไงไม่ให้ออร์เดอร์ถูกประมวลผลซ้ำ แล้วติด correlation ID ให้ทุกธุรกรรมตามรอยได้
> สรุปคือ integration ที่ดีวัดจากว่าทั้งกระบวนการยังถูกต้องตอนที่บางระบบพัง ไม่ใช่ว่าต่อกันได้เร็วแค่ไหน

**ทำพรุ่งนี้ได้เลย:** เลือก integration ที่สำคัญที่สุดหนึ่งเส้น แล้วถามสี่ข้อ: ถ้าปลายทางล่มจะเกิดอะไร · ถ้าข้อความมาซ้ำจะเกิดอะไร · ถ้าพังครึ่งทางใครแก้ยังไง · ถ้าลูกค้าโทรมาถาม เราหาธุรกรรมนั้นเจอภายในกี่นาที

**⚠️ ข้อควรระวัง:** 5 ด้านในโพสต์กับในภาพไม่ตรงกัน โพสต์มี Observability ส่วนภาพมี Scalability (และวาง observability เป็นแถบแยก) รวมจริงเป็น 6 เรื่อง · duplicate detection ของ broker ไม่ได้ทำให้ฝั่งรับ idempotent เอง ยังต้องเขียนกันซ้ำในระบบปลายทาง

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## คำถามที่เรื่องนี้ตอบ และทำไมสำคัญตอนนี้
- **คำถาม:** อะไรแยก "การต่อ API" ออกจาก "integration architecture" และต้องตัดสินใจเรื่องอะไรบ้าง
- **ทำไมสำคัญตอนนี้:** องค์กรไทยต่อ SAP, POS, e-commerce, payment gateway และ marketplace เพิ่มขึ้นเรื่อย ๆ จุดที่พังบ่อยไม่ใช่ตอนต่อ แต่คือออร์เดอร์ซ้ำ สต็อกไม่ตรง และไม่มีใครรู้ว่าธุรกรรมค้างตรงไหน ยิ่ง AI agent เริ่มเรียก API เอง ความเสี่ยงเรื่องเรียกซ้ำและพังครึ่งทางก็ยิ่งเพิ่ม (ความเห็น)

## ต้นฉบับพูดว่า vs ตีความ
| ต้นฉบับพูดว่า | เราตีความว่า |
|---|---|
| โปรเจกต์เริ่มจาก "A ส่งข้อมูลให้ B" แล้วถือว่าเสร็จเมื่อต่อได้ | requirement แบบนี้ขาด "เงื่อนไขตอนพัง" ซึ่งต้องถามธุรกิจ ไม่ใช่ให้ dev เดา |
| เลือก API, messaging, event, batch ตามความต้องการธุรกิจ | ไม่มีวิธีไหนดีที่สุด batch ยังเหมาะกับหลายงานในองค์กร |
| ออกแบบโดยถือว่าความล้มเหลวจะเกิดแน่นอน | retry โดยไม่มี idempotency คือการสร้างข้อมูลซ้ำ |
| ต้องกำหนดวิธีรับมือ partial failure และ reconciliation | นี่คือ saga และการกระทบยอด ต้องมีเจ้าของฝั่งธุรกิจตัดสินว่า "ย้อนกลับ" แปลว่าอะไร |
| ติดตามทุกธุรกรรมด้วย correlation ID, log, metric, alert | observability คือสิ่งที่ทำให้ตอบลูกค้าและ auditor ได้ |
| ถ้าตัดเงินไม่ผ่านหลังจองสต็อก ต้องตัดสินว่าจะคืนสต็อกหรือ retry | นี่คือการตัดสินใจเชิงนโยบายธุรกิจ (ถือสต็อกไว้นานแค่ไหน) ไม่ใช่แค่เทคนิค |

## หลักการสำคัญ
1. **เลือกวิธีเชื่อมจากธุรกิจ** — ต้องได้คำตอบทันทีใช้ sync ไม่ต้องรอใช้ async ปริมาณมากไม่เร่งใช้ batch
2. **ถือว่าความล้มเหลวจะเกิดแน่** — เครือข่ายและระบบปลายทางพังได้เสมอ
3. **retry ต้องคู่กับ idempotency** — ส่งซ้ำได้ แต่ผลลัพธ์ต้องเกิดครั้งเดียว
4. **งานข้ามระบบไม่มี rollback อัตโนมัติ** — ต้องออกแบบ compensation และ reconciliation เอง
5. **security อยู่ทุกจุดเชื่อม** — ยืนยันตัวตน สิทธิ์ เข้ารหัส และ audit ทั้งระหว่างทางและตอนเก็บ
6. **ตามรอยได้คือส่วนหนึ่งของ architecture** — ถ้าหาไม่เจอว่าพังที่ไหน ก็ยังไม่เสร็จ

## เฟรมเวิร์ก
**ชั้นในภาพ**
```
Clients/Channels → API Gateway → Integration Layer → Event Bus / Message Broker → Services + DB
(Web, Mobile,      (AuthN/AuthZ,   (Orchestration,    (Kafka, Azure Service    Order · Inventory ·
 Partners,          Rate limit,     Transform,          Bus, AWS EventBridge)    Payment · Notification
 Internal)          Routing,        Protocol conv.,
                    Monitoring)     Retry, DLQ)
                         ↕ ทุกชั้น ↕
          Observability: Logs · Metrics · Tracing · Alerts · Audit
```

**6 เรื่องที่ต้องตัดสิน (รวมโพสต์ + ภาพ)**
| เรื่อง | คำถามหลัก | เครื่องมือ/แนวทาง |
|---|---|---|
| Connectivity | sync, async หรือ batch | API, event, file/batch, ใช้มาตรฐานซ้ำ |
| Reliability | ถ้าพังหรือมาซ้ำจะเป็นยังไง | timeout, retry, idempotency, DLQ |
| Data consistency | ถ้าสำเร็จครึ่งทางจะทำยังไง | validation, saga/compensation, reconciliation, outbox (เพิ่มเติม) |
| Security | ใครเรียกอะไรได้ | IAM/OAuth, encryption, controlled access, audit |
| Observability | พังที่ไหน ทำไม | correlation ID, logs, metrics, tracing, alerts |
| Scalability (ในภาพ) | รับปริมาณสูงได้ไหม | scale แยกส่วน, messaging เพื่อ decouple, cloud-native |

**ตัวอย่าง saga ในภาพ:** Order → Inventory จองสต็อก → Payment ล้มเหลว → ส่ง Compensation Event → Inventory คืนสต็อก / Order ยกเลิก (อนุมาน จากเส้นประสีแดงในภาพ)

## วิเคราะห์ 5 มุม
### Business
- ออร์เดอร์ซ้ำ สต็อกค้าง และเงินที่ตัดแล้วแต่ไม่มีสินค้า คือความเสียหายและความเชื่อใจที่หายไป
- นโยบายตอนพังเป็นเรื่องธุรกิจ เช่น จองสต็อกไว้กี่นาที ตัดเงินซ้ำได้กี่ครั้ง
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: เคสคืนเงินและร้องเรียนจากออร์เดอร์ผิดลดลง

### Process
- requirement ของทุก integration ต้องมี "เมื่อพังให้ทำอะไร" และ "ใครกระทบยอด"
- มีขั้นตอนจัดการ DLQ ประจำวัน ไม่ใช่ปล่อยค้าง
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: ปัญหาถูกจับได้จาก alert ก่อนลูกค้าโทรมา

### People
- integration ข้ามหลายทีม ต้องมีเจ้าของเส้นทางธุรกิจทั้งเส้น ไม่ใช่เจ้าของแค่ระบบของตัวเอง
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: เลิกโยนกันว่า "ฝั่งเราส่งไปแล้ว"

### Technology
- broker, gateway และ integration layer ต้องใช้มาตรฐานร่วม ไม่ใช่แต่ละโปรเจกต์ต่อเอง
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: integration ใหม่ใช้ pattern เดิมซ้ำ ไม่ต้องคิดใหม่ทุกครั้ง

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| API Gateway | ประตูหน้าที่ทุก request ต้องผ่าน คุม security, rate limit, routing | ป้อมยามหน้าหมู่บ้าน ตรวจบัตรและบอกทาง | คุมว่าใครเข้าถึงระบบได้แค่ไหน | partner เรียก API สต็อกผ่าน gateway | ใส่ business logic ไว้ใน gateway |
| Event bus / Message broker | ตัวกลางรับส่งข้อความระหว่างระบบโดยไม่ต้องรอกัน | ไปรษณีย์ที่ฝากของไว้ได้แม้ผู้รับไม่อยู่บ้าน | ระบบหนึ่งล่ม อีกระบบยังทำงานต่อได้ | Kafka, Azure Service Bus, AWS EventBridge | ไม่มีใครดูแลข้อความที่ค้าง |
| Idempotency | เรียกซ้ำกี่ครั้ง ผลลัพธ์ต้องเหมือนเรียกครั้งเดียว | กดลิฟต์ซ้ำสิบครั้ง ลิฟต์ก็มาครั้งเดียว | กันออร์เดอร์ซ้ำ ตัดเงินซ้ำ | ใช้ order ID เป็นกุญแจกันประมวลผลซ้ำ | คิดว่า broker กันซ้ำให้แล้ว |
| Dead-letter queue (DLQ) | คิวเก็บข้อความที่ประมวลผลไม่ได้หรือหมดเวลา พร้อมเหตุผล | กล่องจดหมายตีกลับ | ไม่ให้ข้อความเสียทำให้ทั้งระบบติด | ข้อความที่ format ผิดถูกย้ายไป DLQ | มี DLQ แต่ไม่มีคนเปิดดู |
| Saga / Compensating transaction | ชุดงานย่อยข้ามระบบ ถ้าขั้นหนึ่งพัง ให้ทำงานย้อนกลับขั้นที่ทำไปแล้ว | ตัดเงินแล้วร้านปิด แอปคืนเงินให้ | รักษาความถูกต้องข้ามระบบโดยไม่ต้องล็อกทุกระบบพร้อมกัน | จองสต็อก → ตัดเงินไม่ผ่าน → คืนสต็อก | compensation ไม่ใช่ undo จริง เช่น อีเมลที่ส่งไปแล้วเรียกคืนไม่ได้ |
| Choreography vs Orchestration | saga แบบให้แต่ละระบบฟัง event กันเอง vs มีตัวกลางสั่งลำดับ | วงดนตรีที่ฟังกันเอง vs มีวาทยกร | choreography ยืดหยุ่น แต่ตามรอยยาก | 2–3 ระบบใช้ choreography ได้ หลายระบบใช้ orchestrator | ใช้ choreography กับ flow ยาวจนไม่มีใครเห็นภาพรวม |
| Correlation ID | รหัสเดียวที่ติดไปกับธุรกรรมทุกระบบ | เลขพัสดุที่ใช้ตามของได้ทุกจุด | ตอบลูกค้าและ auditor ได้ว่าธุรกรรมอยู่ไหน | ใส่ใน header ทุก request และ log | แต่ละระบบสร้างรหัสใหม่เอง ตามต่อไม่ได้ |
| Transactional outbox | บันทึก event ลงตารางในฐานข้อมูลเดียวกับข้อมูลธุรกิจใน transaction เดียว แล้วค่อยส่งออก | จดลงสมุดก่อน แล้วค่อยมีคนเอาไปส่ง | กันกรณีบันทึกออร์เดอร์แล้วแต่ส่ง event ไม่ออก | order DB + outbox table → broker | ยังได้ at-least-once ฝั่งรับต้อง idempotent |

คำที่มีแล้ว: [[glossary#Observability]] — ในภาพเป็นแถบแยกที่ทุกชั้นต้องส่งข้อมูลเข้า · [[glossary#Shared enterprise foundations]] — gateway, broker และ integration layer คือฐานกลาง · [[glossary#DRI]] — ต้องมีเจ้าของเส้นทางธุรกิจทั้งเส้น · [[glossary#Technical debt]] — integration แบบต่อจุดต่อจุดที่ไม่มีทางพังคือหนี้ที่ดอกเบี้ยแพง

## ต้องใช้ AI ร่วมด้วยไหม
- **คำตอบสั้น:** ตัว integration ไม่ต้องใช้ AI แต่ AI ช่วยงานรอบ ๆ ได้ และ AI agent ที่เรียก API เองต้องการ reliability แบบนี้มากกว่าคน (ความเห็น)

| งาน | AI ช่วยได้ไหม | เงื่อนไข |
|---|---|---|
| mapping field ระหว่างระบบ | ช่วยร่างได้ | คนตรวจกับข้อมูลจริง |
| อ่าน log หาสาเหตุเวลาพัง | ช่วยได้ | ต้องมี correlation ID ให้ AI ต่อเรื่องได้ |
| คัด DLQ ว่าข้อความไหนส่งใหม่ได้ | ช่วยจัดกลุ่มได้ | การส่งใหม่ต้องผ่าน idempotency |
| AI agent เรียก API ทำธุรกรรม | ระวัง | ต้องมี idempotency key, สิทธิ์จำกัด และ audit ทุกครั้ง |

- **สัญญาณว่าใช้ผิดทาง:** ให้ agent retry เองโดยไม่มีกุญแจกันซ้ำ, ให้ AI แก้ข้อมูลใน DLQ แล้วส่งใหม่โดยไม่มีคนอนุมัติ

## มุมวิพากษ์
- **event-driven ไม่ได้เหมาะกับทุกงาน:** เพิ่มความซับซ้อนทั้งการตามรอยและการทดสอบ หลายงานในองค์กรไทย เช่น ส่งยอดขายเข้า SAP ตอนสิ้นวัน ใช้ batch ก็พอ (ความเห็น)
- **ภาพกับโพสต์ไม่ตรงกัน:** โพสต์บอกว่า order service เป็นคนส่ง event แต่ภาพวาด Order Service เป็นผู้รับจาก event bus เหมือนระบบอื่น (อนุมาน)
- **ไม่พูดถึงเรื่องที่พังบ่อย:** dual-write (บันทึกแล้วส่ง event ไม่ออก), ลำดับข้อความ, การเปลี่ยน schema/contract ระหว่างระบบ และใครเป็นเจ้าของ integration
- **ข้อดี:** การบอกว่าทางพังคือ "การตัดสินใจระดับ architecture" ไม่ใช่รายละเอียด implement เป็นมุมที่ถูกและมักถูกมองข้าม

## นำไปใช้
### จากหลักการสู่การปฏิบัติ
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง | ตัวชี้วัด (baseline) |
|---|---|---|---|
| ใส่ "เงื่อนไขตอนพัง" ใน requirement ของทุก integration | เจ้าของ process ฝั่งธุรกิจ + integration architect | requirement ยาวขึ้น · ไม่ทำ = dev เดาเอง | % integration ที่มีเงื่อนไขตอนพังเป็นลายลักษณ์อักษร |
| บังคับ idempotency key ใน API ที่สร้างธุรกรรม | หัวหน้าทีม platform | ระบบเก่าแก้ยาก · ไม่ทำ = ออร์เดอร์/ตัดเงินซ้ำ | จำนวนเคสธุรกรรมซ้ำต่อเดือน (ต้องวัด baseline ก่อน) |
| ตั้ง correlation ID มาตรฐานทุกระบบ | integration architect | ระบบ legacy ส่งต่อไม่ได้ · ไม่ทำ = หาสาเหตุไม่ได้ | เวลาหาสาเหตุเมื่อธุรกรรมพัง |
| ตั้งเจ้าของและรอบเคลียร์ DLQ | ทีม operations | ค้างจนลืม · ไม่ทำ = ข้อมูลหายเงียบ | จำนวนข้อความค้างใน DLQ และอายุเฉลี่ย |

- **ตัวอย่างในบริบทของเรา (ตัวอย่างประกอบ):** ค้าปลีกไทยขายผ่านหน้าร้าน (POS), เว็บของตัวเอง และ marketplace ข้อมูลสต็อกอยู่ใน SAP และใช้ payment gateway ภายนอก ลูกค้ากดจ่ายแล้ว gateway ตอบช้าจนหมดเวลา ระบบส่งคำขอตัดเงินซ้ำ ถ้าไม่มี idempotency key ลูกค้าโดนตัดเงินสองครั้ง ถ้าไม่มี compensation สต็อกที่จองไว้ก็ค้าง และถ้าไม่มี correlation ID call center ก็ตอบลูกค้าไม่ได้ว่าเงินอยู่ตรงไหน ทั้งสามเรื่องต้องตัดสินตั้งแต่ตอนออกแบบ

**คำถามสำหรับที่ประชุม (รีวิว integration ของลูกค้า)**
1. integration ที่สำคัญที่สุดสามเส้นคืออะไร และแต่ละเส้นมีใครเป็นเจ้าของทั้งเส้น
2. ถ้าปลายทางล่มหนึ่งชั่วโมง ข้อมูลระหว่างนั้นไปอยู่ไหน และกลับมาครบไหม
3. เคยมีธุรกรรมซ้ำหรือสต็อกไม่ตรงไหม แก้ด้วยคนหรือด้วยระบบ
4. ใช้เวลานานแค่ไหนกว่าจะหาเจอว่าธุรกรรมหนึ่งค้างที่ระบบไหน

## เล่าต่อ
**คำถามที่คนฟังอาจถาม + แนวตอบ**
- ถาม (เข้าใจ): retry กับ idempotency เกี่ยวกันยังไง → ตอบ: retry ทำให้ข้อความถูกส่งซ้ำได้ idempotency ทำให้การรับซ้ำไม่เกิดผลซ้ำ ต้องมีคู่กันเสมอ
- ถาม (ท้าทาย): ทำไมไม่ใช้ transaction เดียวคุมทุกระบบ → ตอบ: ระบบต่างกันมักใช้ distributed transaction ไม่ได้หรือช้าเกินไป saga จึงใช้งานย่อยในแต่ละระบบแล้วชดเชยเมื่อพัง แลกกับการที่ข้อมูลไม่ตรงกันชั่วคราว
- ถาม (ท้าทาย): ต้องเปลี่ยนเป็น event-driven ทั้งหมดไหม → ตอบ: ไม่จำเป็น เลือกตามธุรกิจ งานที่ต้องตอบทันทีใช้ API งานปริมาณมากไม่เร่งใช้ batch ได้ event เหมาะกับงานที่หลายระบบต้องรู้เรื่องเดียวกันโดยไม่ต้องรอกัน
- ถาม (เริ่มยังไง): ถ้ามี integration เก่าเยอะ เริ่มตรงไหน → ตอบ: เริ่มจากเส้นที่เกี่ยวกับเงินและสต็อก ใส่ correlation ID กับ idempotency ก่อน เพราะได้ผลเร็วและไม่ต้องเปลี่ยน architecture ทั้งหมด

## ทบทวนความจำ
ทบทวนวันที่ 1, 3, 7, 30 — ปิดคำตอบแล้วลองตอบเอง (คำถามชุดนี้ถูกคัดลอกไปที่ [[review]] ด้วย)
1. ถาม: integration ที่ดีวัดจากอะไร → ตอบ: กระบวนการธุรกิจทั้งเส้นยังถูกต้องเมื่อบางระบบพัง ไม่ใช่ความเร็วในการส่งข้อมูล
2. ถาม: ทำไม retry ต้องคู่กับ idempotency → ตอบ: retry ทำให้ข้อความซ้ำ idempotency ทำให้ผลเกิดครั้งเดียว ไม่อย่างนั้นออร์เดอร์หรือการตัดเงินซ้ำ
3. ถาม: ถ้าจองสต็อกแล้วตัดเงินไม่ผ่าน ใช้ pattern อะไร → ตอบ: saga — ส่ง compensation event ให้คืนสต็อกและยกเลิกออร์เดอร์
4. ถาม: DLQ คืออะไร และกับดักคืออะไร → ตอบ: คิวเก็บข้อความที่ประมวลผลไม่ได้ กับดักคือมีแต่ไม่มีเจ้าของคอยเคลียร์
5. ถาม: 6 เรื่องของ integration (โพสต์ + ภาพ) → ตอบ: Connectivity · Reliability · Data consistency · Security · Observability · Scalability

## เชื่อมโยง
- [[2026-11-11-eea-part20-capability-maturity-coherence]] — gateway, broker และมาตรฐาน integration คือฐานกลางที่ทุก capability ต่อเข้า ไม่ใช่ให้แต่ละโปรเจกต์ต่อเอง
- [[2026-11-11-retail-business-capability-architecture-pl]] — ปัญหาสต็อกไม่ตรงและ cost-to-serve ในค้าปลีกหลายช่องทาง ส่วนหนึ่งมาจาก integration ที่ไม่ได้ออกแบบทางพัง
- [[2026-11-11-how-a-bank-works-interview]] — payments และ core banking ในธนาคารคือ integration ที่ห้ามซ้ำและห้ามหาย ตัวอย่างที่ชัดที่สุดของ idempotency และ reconciliation
- [[2026-11-11-onelake-five-architecture-patterns]] — OneLake เป็นการรวมข้อมูลเพื่อวิเคราะห์ ส่วนโน้ตนี้เป็นการเชื่อมระบบเพื่อทำธุรกรรม สองเรื่องนี้แก้ปัญหาต่างกัน
- [[2026-11-11-ea-stop-enforcing-start-influencing]] — มาตรฐาน integration ควรเป็น pattern สำเร็จรูปที่ทีมอยากใช้ (Governance as a Service) ไม่ใช่ checklist ตอน gate review
- **[[2026-11-11-redis-ten-use-cases]]:** Redis pub/sub, queue และ lock ต้องออกแบบทางพังแบบเดียวกัน: หาย ซ้ำ พังครึ่งทาง
- **[[2026-11-11-multi-agent-orchestration-vs-swarm]]:** MAS vs swarm คือ orchestration vs choreography ในโลก agent
- **[[2026-11-12-architecture-lifecycle-management]]:** observability ของ integration เป็นสัญญาณให้ขั้น Monitored ของ architecture lifecycle
- **[[2026-11-12-ai-agent-context-types]]:** tool และ external context ของ agent พังได้เหมือน integration
- [[2026-11-13-target-enterprise-architecture-layers]] — แถบ API-first & event-driven ต้องออกแบบทางพังด้วย
- [[2026-11-17-event-driven-architecture-tech-lead]] — ออกแบบทางพัง (DLQ, idempotency, outbox) ในบริบท integration ที่ละเอียดกว่า
- [[2026-11-17-integration-to-autonomous-orchestration]] — ภาพนี้ต่อจาก design for failure ไปสู่การให้ระบบแก้ข้อยกเว้นเอง
- [[2026-11-18-supply-chain-platform-integration]] — วิธีออกแบบ integration ชั้นกลางให้ทนเมื่อระบบใดระบบหนึ่งล่ม
- [[2026-11-23-kafka-llm-event-driven-backbone]] — DLQ, retry และ idempotency คือการออกแบบทางพัง
- [[2026-12-03-kafka-consumption-patterns]] — retry, DLQ และ idempotency เป็นเรื่องออกแบบให้พังอย่างปลอดภัย

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->
## ภาคผนวก
### ข้อความจากภาพ
**แหล่งภาพ:** ไม่มีชื่อหรือลายน้ำผู้สร้าง

**ชื่อเรื่อง:** Integration Architecture
**คำโปรย:** Design for Reliable, Secure and Scalable Business Flows

#### แถวบน: เส้นทางธุรกรรม (ซ้าย → ขวา)
- **Clients / Channels:** Web App · Mobile App · Partners · Internal Systems
- **API Gateway:** Security (AuthN/AuthZ) · Rate Limiting · Routing · Monitoring
- **Integration Layer:** API Orchestration · Data Transformation (Mapping, Validation) · Protocol Conversion · Error Handling (Retry, DLQ)
- **Event Bus / Message Broker:** (e.g., Kafka, Azure Service Bus, AWS EventBridge, etc.)
- **Services → DB:** Order Service "Creates order" → Order DB · Inventory Service "Reserves stock" → Inventory DB · Payment Service "Processes payment" → Payment DB · Notification Service "Sends confirmation"
- **เส้นประสีเขียว:** Retry / Reprocess (จาก Integration Layer/Event Bus กลับไปที่ Order Service)
- **เส้นประสีแดง:** ❌ Payment Failed → Compensation Event (วนกลับเข้า Event Bus)

#### แถบกลาง: Observability & Monitoring
- Logs · Metrics · Tracing · Alerts · Audit (ลูกศรเส้นประเชื่อมกับทุกชั้นด้านบน)

#### แถวล่าง: 5 ด้าน
1. **Connectivity** — Choose the right pattern (API, Event, Batch, etc.) · Use standards and reuse when possible · Support sync and async based on business needs
2. **Reliability** — Handle timeouts and retries · Idempotency to avoid duplicate processing · Dead-letter queue (DLQ) · Failure recovery and compensation logic
3. **Data Consistency** — Data validation and transformation · Handle partial failures · Reconciliation and compensating actions · Maintain data integrity across systems
4. **Security** — Authentication & authorization (IAM, OAuth) · Encrypt data in transit and at rest · Controlled access to systems · Audit and compliance
5. **Scalability** — Scale components independently · Use messaging for decoupling · Design for high throughput · Use cloud-native services for elasticity

**การจัดกลุ่มในภาพ:**
| สี/ตำแหน่ง | กลุ่ม | ความหมาย |
|---|---|---|
| ม่วง (Gateway) / เขียว (Integration) / เหลือง (Event Bus) | ชั้นเชื่อมต่อ | สิ่งที่ integration architect ออกแบบ |
| ฟ้า เขียว ม่วง (Services) + ชมพู (DB) | ระบบปลายทาง | แต่ละระบบมีฐานข้อมูลของตัวเอง |
| เส้นประเขียว vs แดง | ทางปกติที่ลองใหม่ vs ทางพัง | แยก retry ออกจาก compensation |
| แถบม่วงอ่อนแนวนอน | Observability | ข้ามทุกชั้น |

### โครงสร้างภาพ
- **ประเภทโครง:** flow ซ้ายไปขวา + แถบตัดขวาง (observability) + การ์ดหลักการ 5 ใบด้านล่าง
- **ความสัมพันธ์:** ชั้นบนคือ "ทำอะไร" ชั้นล่างคือ "ต้องรับประกันอะไร"
- **ลำดับการอ่าน:** Channels → Gateway → Integration → Event Bus → Services → เส้นประ retry/compensation → แถบ observability → การ์ด 1–5
- **ข้อความสำคัญ:** เส้นประสีแดง "Payment Failed → Compensation Event" คือจุดที่ภาพตั้งใจให้เห็นว่าทางพังถูกออกแบบไว้

**สิ่งที่ภาพเพิ่มจากข้อความ:** ภาพแยก API Gateway กับ Integration Layer ออกจากกัน ระบุชื่อ broker จริง และเพิ่ม Scalability เป็นด้านที่ 5 แทน Observability ซึ่งถูกยกไปเป็นแถบแยก

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| saga ใช้ compensating transaction ย้อนงานที่ทำไปแล้วเมื่อขั้นหนึ่งพัง และมีแบบ choreography / orchestration | ✅ ยืนยัน | ต้นทาง: [Azure Architecture Center — Saga](https://learn.microsoft.com/azure/architecture/patterns/saga), [Compensating Transaction](https://learn.microsoft.com/azure/architecture/patterns/compensating-transaction); [AWS Prescriptive Guidance — Saga](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/saga-patterns.md) |
| DLQ เก็บข้อความที่ส่งหรือประมวลผลไม่ได้ พร้อมเหตุผล | ✅ ยืนยัน | ต้นทาง: [Azure Service Bus — advanced features](https://docs.azure.cn/en-us/service-bus-messaging/advanced-features-overview) |
| broker กันข้อความซ้ำได้ (duplicate detection) | ✅ ยืนยัน แต่เฉพาะฝั่งส่งในช่วงเวลาที่กำหนด ฝั่งรับยังต้อง idempotent เอง | ต้นทาง: [Microsoft Learn — duplicate detection](https://learn.microsoft.com/en-gb/azure/service-bus-messaging/enable-duplicate-detection) |
| Kafka, Azure Service Bus, AWS EventBridge เป็น message broker / event bus | ✅ ยืนยัน (ข้อเท็จจริงทั่วไปของผลิตภัณฑ์) | — |
| transactional outbox แก้ปัญหา dual-write (ไม่ได้อยู่ในต้นฉบับ เพิ่มเติม) | ✅ ยืนยันจากแหล่งรอง | แหล่งรอง: [Conduktor glossary](https://www.conduktor.io/glossary/outbox-pattern-for-reliable-event-publishing); ต้นฉบับแนวคิด microservices.io ยังไม่ได้เปิดดู |
| 5 ด้านในโพสต์ตรงกับในภาพ | ❌ ไม่ตรงกัน — โพสต์มี Observability ภาพมี Scalability | เทียบจากต้นฉบับ |

### แหล่งอ้างอิง
- โพสต์ LinkedIn "Integration Architecture Is More Than Connecting APIs" (ผู้โพสต์ไม่ระบุในข้อความที่วาง)
- Microsoft Azure Architecture Center — Saga, Compensating Transaction patterns
- Microsoft Learn — Azure Service Bus duplicate detection, dead-letter queues
- AWS Prescriptive Guidance — Saga patterns
