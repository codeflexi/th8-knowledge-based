---
title: 7 รูปแบบสถาปัตยกรรม cloud native
source: 7 Cloud Native Architecture Patterns — Sathish Kumar Subramani — โพสต์ LinkedIn (ภาพ + ข้อความ)
source_date: unknown
captured: 2026-12-04
type: infographic
tags: [#cloud-native, #microservices, #system-design, #legacy-modernization]
related: [[2026-11-17-event-driven-architecture-tech-lead]], [[2026-12-03-core-banking-to-ai-first-banking]], [[2026-12-03-kafka-consumption-patterns]]
---

# 7 รูปแบบสถาปัตยกรรม cloud native

**Infographic:** [2026-12-04-cloud-native-patterns-infographic.html](../assets/2026-12-04-cloud-native-patterns-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-04-cloud-native-patterns-infographic.html)

**Replica:** [2026-12-04-cloud-native-patterns-replica.html](../assets/2026-12-04-cloud-native-patterns-replica.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-04-cloud-native-patterns-replica.html)

> **คำถามที่เรื่องนี้ตอบ:** ย้ายระบบขึ้น cloud แล้ว ทำไมยังล่ม ยังขยายไม่ได้ และยังออกของใหม่ช้าเหมือนเดิม

## เข้าใจใน 2 นาที
ร้านค้าออนไลน์ย้ายระบบขายทั้งก้อนจากห้องเซิร์ฟเวอร์ขึ้น cloud ช่วงโปร 11.11 ลูกค้าแห่เข้าหน้าโปรฯ ระบบตะกร้าช้าจนทั้งเว็บล่ม เพราะทุกส่วนอยู่ในโปรแกรมเดียวและใช้ฐานข้อมูลเดียวกัน จะเพิ่มเครื่องให้แค่ส่วนตะกร้าก็ทำไม่ได้ (ตัวอย่างสมมติ)

แก่นของภาพนี้คือ **ย้ายขึ้น cloud ไม่ได้ทำให้แอปเป็น cloud native สถาปัตยกรรมต่างหากที่ทำ** lift-and-shift (ยกระบบเดิมไปวางบนเครื่องของคนอื่น) เหมือนย้ายร้านอาหารทั้งร้านไปห้างใหม่ แต่ยังมีครัวเดียว พ่อครัวคนเดียว cloud native คือแยกเป็นหลายครัว แต่ละครัวมีของสดของตัวเอง เปิดเพิ่มได้เฉพาะครัวที่คิวยาว

### 3 เรื่องที่ต้องจำ
1. **แยกบริการ และแยกข้อมูลของแต่ละบริการ** — microservices (แยกระบบเป็นบริการเล็กที่ deploy เองได้) ให้แต่ละบริการมีฐานข้อมูลของตัวเอง และมี API gateway เป็นประตูเดียวที่รับทุกคำขอ · *ในฉากของเรา:* ตะกร้า ส่วนลด และคำสั่งซื้อแยกกัน ช่วงโปรฯ เพิ่มเครื่องให้ตะกร้าอย่างเดียว
2. **ให้บริการคุยกันผ่าน event และให้ cloud รับงานเป็นช่วง ๆ** — event-driven (บริการประกาศสิ่งที่เกิดขึ้น แล้วบริการอื่นมารับเอง) ลดการรอกัน serverless (ฟังก์ชันที่ cloud เปิดเมื่อมีงานและคิดเงินตามที่รัน) เหมาะกับงานที่มาเป็นพัก · *ในฉากของเรา:* "สั่งซื้อแล้ว" เป็น event ให้ระบบคลังและระบบแต้มรับไปทำ ส่งอีเมลยืนยันเป็นฟังก์ชัน serverless
3. **ทยอยเปลี่ยน ไม่รื้อทีเดียว** — strangler fig (มีด่านหน้าส่งคำขอบางส่วนไประบบใหม่ ที่เหลือยังไประบบเดิม) และ sidecar (คอนเทนเนอร์ช่วยที่วิ่งคู่แอป เช่นเก็บ log) เพิ่มความสามารถโดยไม่แก้โค้ดเดิม · *ในฉากของเรา:* ย้ายตะกร้าออกมาก่อน ที่เหลือยังอยู่ในระบบเดิมจนพร้อม

**คำช่วยจำ:** แยกครัว · ส่งออร์เดอร์ผ่านกระดาน · ย้ายทีละครัว

### ระวัง
- ทุกรูปแบบเพิ่มชิ้นส่วนที่ต้องดูแล ผู้เขียนเองแนะนำให้เริ่มจากรูปแบบเดียวที่แก้ปัญหาใหญ่สุดตอนนี้ ไม่ใช่ทั้งเจ็ด
- ข้อ 2 ในภาพเขียนว่า Database per Service แต่ในโพสต์เขียนว่า Database sharding สองอย่างนี้ไม่เหมือนกัน (ดูเจาะลึก)

### เล่าต่อใน 1 นาที
> ย้ายขึ้น cloud ไม่ได้ทำให้ระบบเป็น cloud native ลองนึกถึงร้านออนไลน์ที่ย้ายระบบทั้งก้อนขึ้น cloud แล้วยังล่มช่วง 11.11 เพราะตะกร้าช้าแล้วลากทั้งเว็บล่ม เรื่องแรก แยกระบบเป็นบริการเล็กที่มีข้อมูลของตัวเอง จะได้ขยายเฉพาะส่วนที่ต้องใช้ เรื่องที่สอง ให้บริการบอกกันผ่าน event แทนการรอกัน งานเป็นช่วง ๆ ให้ serverless รับ เรื่องสุดท้าย ย้ายทีละส่วน มีด่านหน้าคอยส่งคำขอไประบบใหม่หรือเก่า ไม่ต้องใช้ครบเจ็ดแบบ เริ่มจากแบบที่แก้ปัญหาใหญ่สุดของคุณ

### ทำพรุ่งนี้
Tech lead เขียนปัญหาใหญ่สุดของระบบตอนนี้หนึ่งข้อ แล้วจับคู่กับรูปแบบเดียวจากเจ็ดแบบ

---

## เจาะลึก
### โครงของต้นฉบับ
| # | รูปแบบ | ประโยคใต้หัวข้อ (ย่อ) | ใช้แก้อะไร **(เรียบเรียง)** |
|---|---|---|---|
| 1 | Microservices | แยกแอปเป็นบริการอิสระ | ขยายและ deploy แยกส่วน |
| 2 | Database per Service (โพสต์: sharding) | ให้แต่ละบริการมีฐานข้อมูลเอง | ข้อมูลไม่ผูกกัน |
| 3 | Event-driven | ระบบผูกกันหลวม ขยายได้มาก | ลดการรอกัน |
| 4 | Serverless | เขียนโค้ด ที่เหลือ cloud จัดการ | งานเป็นช่วง จ่ายตามใช้ |
| 5 | Sidecar | เสริมบริการโดยไม่แก้โค้ด | log, proxy, security |
| 6 | API Gateway | ประตูเดียวของทุกคำขอ | routing, auth, rate limit |
| 7 | Strangler Fig | ปรับระบบเก่าทีละขั้น | ย้ายจาก monolith ลดความเสี่ยง |
ประโยชน์ 5 ข้อและป้ายในภาพดูที่ถ้อยคำจากต้นฉบับ

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| Moving to the cloud doesn't make an app cloud native | เงินที่ใช้ย้ายขึ้น cloud ไม่ได้ซื้อความยืดหยุ่นมาด้วย ต้องเปลี่ยนวิธีสร้าง |
| ข้อ 2 ในภาพ = Database per Service; ในโพสต์ = sharding | Database per service คือแยกตามบริการ (ความเป็นเจ้าของ) · sharding คือแยกข้อมูลชุดเดียวตามช่วง เช่นตามลูกค้า (ปริมาณ) ใช้คนละโจทย์ **(ความเห็น)** |
| Every pattern adds moving parts | ระบบเล็กหรือทีมเล็ก monolith ที่แบ่งโมดูลดีอาจคุ้มกว่า **(ความเห็น)** |
| Key benefits: scalability, resilience, speed, independent deploys, cost | ได้ประโยชน์เมื่อทีมและการดูแลระบบพร้อมด้วย ไม่ใช่ได้จากแผนภาพ **(อนุมาน)** |

### มุมวิพากษ์
- ข้อ "optimized cost" ไม่จริงเสมอ microservices มีค่าเครื่อง ค่าเครือข่าย และค่าคนดูแลเพิ่ม serverless ถูกเมื่องานเป็นช่วง แต่แพงได้เมื่องานวิ่งตลอด ⚠️
- ภาพไม่พูดถึงความยากของข้อมูลข้ามบริการ เช่น การทำธุรกรรมข้ามหลายฐานข้อมูล (saga) และรายงานรวม
- API gateway เป็นจุดเดียวที่ทุกคำขอผ่าน ถ้าออกแบบไม่ดีจะเป็นคอขวดหรือจุดล่มจุดเดียว
- ภาพเป็นภาพรวมระดับเริ่มต้น ไม่ได้บอกว่าเลือกรูปแบบไหนเมื่อไร นอกจากคำเตือนในโพสต์

### นำไปใช้
- Enterprise architect · ตัดสินว่าระบบไหนควรเป็น strangler fig ก่อน · วัดสัดส่วนคำขอที่วิ่งไประบบใหม่ (ต้องวัดก่อน)
- Tech lead · เลือกบริการแรกที่จะแยกพร้อมฐานข้อมูล · วัดความถี่ deploy และเวลากู้ระบบของบริการนั้น (ต้องวัดก่อน)
- FinOps / IT finance · เทียบค่า cloud ก่อนและหลังแยก · วัดค่าใช้จ่ายต่อคำสั่งซื้อ (ต้องวัดก่อน)

### คนฟังอาจถาม
- **"microservices กับ API gateway ต่างกันยังไง"** — microservices คือหลายครัวหลังร้าน API gateway คือพนักงานหน้าร้านคนเดียวที่รับออร์เดอร์แล้วส่งเข้าครัวที่ถูก
- **"ทุกระบบต้องเป็น microservices ไหม"** — ไม่ ผู้เขียนเตือนเองว่าทุกแบบเพิ่มชิ้นส่วน ระบบเล็กอาจไม่คุ้ม ส่วนตัวเลขค่าใช้จ่ายที่เพิ่มยังไม่มีข้อมูลยืนยันในภาพนี้
- **"เริ่มยังไงกับระบบเก่า"** — ตั้งด่านหน้าแบบ strangler fig แล้วย้ายส่วนที่เจ็บที่สุดออกมาก่อนหนึ่งส่วน

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Cloud native | ระบบที่ออกแบบให้ใช้ความสามารถของ cloud เช่นขยายเองและแยกส่วน | สร้างมาเพื่อ cloud ไม่ใช่แค่ย้ายไป | ขยายและออกของใหม่เร็วขึ้น | ตะกร้าเพิ่มเครื่องเองช่วงโปรฯ | คิดว่าย้ายขึ้น cloud แล้วคือ cloud native |
| Lift-and-shift | ยกระบบเดิมไปวางบน cloud โดยไม่เปลี่ยนโครง | ย้ายบ้านทั้งหลัง | เร็วแต่ไม่ได้ความยืดหยุ่น | ย้าย VM ขึ้น cloud | หวังว่าค่าใช้จ่ายจะลดเอง |
| Database per service | แต่ละบริการมีฐานข้อมูลของตัวเอง เข้าถึงผ่าน API ของบริการเท่านั้น | แต่ละครัวมีตู้เย็นเอง | ทีมเปลี่ยนโครงข้อมูลได้เองไม่กระทบคนอื่น | ฐานข้อมูลตะกร้าแยกจากคำสั่งซื้อ | รายงานรวมและธุรกรรมข้ามบริการยากขึ้น |
| Serverless | ฟังก์ชันที่ cloud เปิดเมื่อมีงานและคิดเงินตามที่รัน | จ้างคนเป็นรายชิ้นงาน | จ่ายตามใช้ ไม่ต้องดูแลเครื่อง | ฟังก์ชันส่งอีเมลยืนยัน | งานที่วิ่งตลอดอาจแพงกว่า |
| Sidecar | คอนเทนเนอร์ช่วยที่วิ่งคู่แอปใน pod เดียวกัน | รถพ่วงข้างมอเตอร์ไซค์ | เพิ่ม log, proxy, security โดยไม่แก้โค้ด | ตัวเก็บ log วิ่งคู่แอป | sidecar เยอะจนกินทรัพยากร |
| Strangler fig | ด่านหน้าส่งคำขอบางส่วนไประบบใหม่ ที่เหลือไประบบเดิม จนเลิกระบบเดิมได้ | ต้นไทรที่ค่อย ๆ ห่อต้นเดิม | ย้ายระบบเก่าแบบลดความเสี่ยง | ย้ายตะกร้าก่อน ส่วนอื่นยังอยู่ระบบเดิม | ด่านหน้ากลายเป็นระบบถาวรที่ไม่มีใครย้ายต่อ |
**คำที่มีอยู่แล้ว:** [[glossary#API Gateway]] — ในภาพนี้เป็นรูปแบบหนึ่งในเจ็ด · [[glossary#Strangler migration]] — ชื่อเดียวกับ Strangler Fig ในภาพ

## ทบทวนความจำ
1. ทำไมย้ายขึ้น cloud แล้วยังไม่ใช่ cloud native → เพราะโครงสร้างระบบยังเหมือนเดิม สถาปัตยกรรมต่างหากที่ทำให้เป็น cloud native
2. ประโยชน์ของการแยกฐานข้อมูลตามบริการคืออะไร → แต่ละทีมเปลี่ยนและขยายได้เองไม่ผูกกับบริการอื่น
3. Event-driven ช่วยอะไรเมื่อเทียบกับการเรียกกันตรง ๆ → บริการไม่ต้องรอกัน รับ event ไปทำตามจังหวะของตัวเอง
4. Strangler fig ย้ายระบบเก่าอย่างไร → ด่านหน้าส่งคำขอบางส่วนไประบบใหม่ ที่เหลือไประบบเดิม จนเลิกระบบเดิมได้
5. กับดัก: ควรใช้ทั้งเจ็ดรูปแบบพร้อมกันไหม → ไม่ เริ่มจากแบบที่แก้ปัญหาใหญ่สุดตอนนี้ เพราะทุกแบบเพิ่มชิ้นส่วน

## เชื่อมโยง
- [[2026-11-17-event-driven-architecture-tech-lead]] — ข้อ 3 ของภาพนี้ในเชิงลึก: ออกแบบทางพัง retry DLQ และวินัยของ event
- [[2026-12-03-core-banking-to-ai-first-banking]] — ห่อด้วย API แล้วแยกทีละส่วนคือ API gateway + strangler fig ในบริบทธนาคาร
- [[2026-12-03-kafka-consumption-patterns]] — subscriber group ในข้อ 3 คือ consumer group ของ Kafka และวิธีอ่านแบบต่าง ๆ

## ภาคผนวก
### โครงสร้างภาพ
พื้นขาว หัวเรื่องดำ-ส้ม กล่องชื่อผู้เขียนมุมขวาบน กรอบ 2 คอลัมน์ 4 แถว รวม 7 รูปแบบ + Key Benefits แต่ละกรอบมีเลขในวงกลม หัวเรื่องสี ประโยคตัวเอียง และแผนภาพย่อ สีพื้นวนส้มอ่อน ฟ้าอ่อน เขียวอ่อน

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| Strangler fig: ย้ายทีละส่วน ลดความเสี่ยงเทียบกับรื้อทำใหม่ทีเดียว (Fowler 2004) | ✅ ยืนยัน | บล็อกผู้คิดคำ [Martin Fowler](https://martinfowler.com/bliki/StranglerFigApplication.html) · เอกสารผู้ขาย [Azure](https://learn.microsoft.com/azure/architecture/patterns/strangler-fig) |
| Sidecar: วิ่งคู่แอป มีวงจรชีวิตเดียวกัน ให้ความสามารถเสริม | ✅ ยืนยัน | เอกสารผู้ขาย [Azure Architecture Center](https://learn.microsoft.com/azure/architecture/patterns/sidecar) |
| Database per service: ข้อมูลเป็นของบริการ เข้าถึงผ่าน API เท่านั้น | ✅ ยืนยัน | [microservices.io](https://microservices.io/patterns/data/database-per-service) · [AWS](https://docs.aws.amazon.com/prescriptive-guidance/latest/modernization-data-persistence/database-per-service.html) |
| cloud native ทำให้ค่าใช้จ่ายลดลง (Optimized cost) | ⚠️ ขึ้นกับรูปแบบงาน ไม่ได้ตรวจ | ภาพต้นฉบับ |

### แหล่งอ้างอิง
- Sathish Kumar Subramani, "7 Cloud Native Architecture Patterns" — ภาพและโพสต์ LinkedIn ที่ผู้ใช้ส่งมา (ไม่มีลิงก์)

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว:**
- Title: 7 CLOUD NATIVE ARCHITECTURE PATTERNS · Sathish Kumar Subramani
- 1 MICROSERVICES ARCHITECTURE · Break application into independent services. · Clients (Web · Mobile · Desktop) → CDN · API Gateway · Identity Provider · Service Registry & Discovery · Management · Microservices: Service A/Domain A → DB A · Service B/Domain B → DB B · Service C/Domain C → DB C
- 2 Database per Service · Give each service its own database. · Client Apps (Web · Mobile) → API Gateway → Catalog · Shopping Cart · Discount · Ordering (each DB) → Message Broker · Stateless Services
- 3 EVENT-DRIVEN ARCHITECTURE · Build loosely coupled, highly scalable systems. · Event Producer → Events → Event Broker (Topic 1 · Topic 2 · … · Topic N) → Events → Event Consumers (Subscriber Group 1 · Subscriber Group 2 … Subscriber Group N)
- 4 SERVERLESS ARCHITECTURE · Focus on code. The cloud handles the rest. · Client Apps (Web · Mobile) → API ↔ Data Storage · Queue · Serverless Functions
- 5 SIDE-CAR PATTERN · Extend or enhance services without changing code. · Ingress → Pod (App Container · Sidecar Container · Shared Volume) → Egress → Log Aggregator
- 6 API GATEWAY PATTERN · Single entry point for all client requests. · Client Apps (Web · Mobile) → API Gateway → Catalog · Cart · Discount · Ordering (each DB)
- 7 STRANGLER FIG PATTERN · Modernize legacy systems step by step. · Client → Strangler Facade → New Services / Legacy Monolith → Databases
- KEY BENEFITS: Scalability on demand · High availability & resilience · Faster time to market · Independent deployments · Optimized cost

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `Lift-and-shift puts the same monolith on someone else's servers` — แปล: lift-and-shift แค่ย้าย monolith เดิมไปเครื่องคนอื่น
2. `small services, events instead of tight calls` — แปล: บริการเล็ก ใช้ event แทนการเรียกที่ผูกกันแน่น
3. `infrastructure that scales on its own` — แปล: โครงสร้างพื้นฐานที่ขยายเอง
4. `until the old system can be retired` — แปล: จนเลิกใช้ระบบเก่าได้
5. `Every pattern adds moving parts` — แปล: ทุกรูปแบบเพิ่มชิ้นส่วนที่ต้องดูแล

**อ้างตรง:** "Moving to the cloud doesn't make an app cloud native. The architecture does."
**อ้างอิง:** Sathish Kumar Subramani · 7 Cloud Native Architecture Patterns · โพสต์ LinkedIn (ไม่มีลิงก์) · วันที่ไม่ระบุ
