---
title: 7 รูปแบบสถาปัตยกรรมคลาวด์ — เลือกตัวที่ปัญหาต้องการ ไม่ต้องใช้ครบทั้งเจ็ด
source: Infographic "7 Cloud Architecture Patterns to Climb" + LinkedIn post — Sathish Kumar Subramani (แนบโดยผู้ใช้)
source_date: unknown
captured: 2026-12-13
type: infographic
tags: [#system-design, #cloud-architecture, #microservices]
related: [[2026-12-13-openai-azure-agentic-architecture]], [[2026-11-17-integration-to-autonomous-orchestration]]
---

# 7 รูปแบบสถาปัตยกรรมคลาวด์ — เลือกตัวที่ปัญหาต้องการ ไม่ต้องใช้ครบทั้งเจ็ด

**Replica TH8 theme:** [2026-12-13-cloud-patterns-th8.html](../assets/2026-12-13-cloud-patterns-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-cloud-patterns-th8.html)

**Infographic:** [2026-12-13-cloud-patterns-infographic.html](../assets/2026-12-13-cloud-patterns-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-cloud-patterns-infographic.html)

## คำถาม
microservices, event-driven, serverless, service mesh, CQRS, saga, strangler fig แต่ละอันแก้ปัญหาอะไร และเมื่อไรที่ใช้แล้วกลายเป็นความซับซ้อนเกินจำเป็น

## เข้าใจใน 2 นาที
**ฉาก (ตัวอย่างสมมติ):** ร้านค้าปลีกออนไลน์แห่งหนึ่งมีระบบเดียวก้อนใหญ่ (monolith) ที่ทำทุกอย่าง ตั้งแต่หน้าร้าน คำสั่งซื้อ จ่ายเงิน ไปจนถึงรายงาน ช่วงแคมเปญ 11.11 ระบบช้าทั้งก้อนเพราะหน้าค้นหาสินค้าโหลดหนัก ทีมอยาก "ย้ายไป microservices" ทั้งหมด แต่ถ้าดูทีละปัญหา: งานย่อรูปสินค้าที่ร้านอัปโหลดเป็นช่วง ๆ ใช้ serverless ก็พอ · การสั่งซื้อที่ต้องตัดสต็อก ตัดเงิน และจองขนส่งข้ามระบบ ต้องใช้ saga ให้ยกเลิกย้อนได้เมื่อขั้นไหนล้ม · dashboard ยอดขายที่อ่านหนักแยกฝั่งอ่านด้วย CQRS · และการย้ายทั้งหมดทำทีละส่วนแบบ strangler fig ส่วน service mesh ยังไม่จำเป็นเพราะมีบริการไม่กี่ตัว

**แก่น:** Sathish Kumar Subramani บอกว่าระบบส่วนใหญ่ไม่ต้องใช้ครบเจ็ดรูปแบบ ให้เลือกตัวที่ตรงกับปัญหาตรงหน้า เริ่มจากตัวที่ง่ายที่สุดที่แก้ได้ แล้วเพิ่มเมื่อจำเป็น รูปแบบเหล่านี้มักใช้ร่วมกัน: microservices คุยกันผ่าน event · saga รักษาความสอดคล้องของธุรกรรม · service mesh คุ้มครองทราฟฟิก · strangler fig พาออกจาก monolith

### 3 เรื่องที่ต้องจำ
1. **รูปแบบที่แบ่งระบบและรันโค้ด** — microservices (บริการเล็กอิสระ เป็นเจ้าของข้อมูลตัวเอง deploy และ scale แยก เหมาะกับทีมขนานจำนวนมาก) · serverless (ไม่ต้องดูแล server รันเมื่อมีงาน scale เป็นศูนย์ จ่ายต่อครั้ง เหมาะกับทราฟฟิกเป็นช่วง งานตั้งเวลา webhook ประมวลผลไฟล์) ในฉาก: ย่อรูปสินค้าด้วย serverless ไม่ต้องสร้าง microservice
2. **รูปแบบที่จัดการการสื่อสารและความสอดคล้อง** — event-driven (ตอบสนองต่อ event ผ่าน message broker ผู้ส่งผู้รับไม่ผูกกัน) · saga (ธุรกรรมข้ามบริการเป็นขั้นย่อย ล้มแล้ว compensate ย้อน ใช้ choreography หรือ orchestration) · CQRS (แยกเขียนกับอ่าน ฝั่งอ่าน scale เอง มักคู่กับ event sourcing) ในฉาก: สั่งซื้อ → ตัดสต็อก → ตัดเงิน → จองขนส่ง ถ้าจองขนส่งล้ม ต้องคืนเงินและคืนสต็อก
3. **รูปแบบที่ช่วยดูแลและย้ายระบบ** — service mesh (sidecar คุมทราฟฟิก mTLS retry circuit breaking แบ่งทราฟฟิก เหมาะกับ Kubernetes ขนาดใหญ่และ zero-trust) · strangler fig (ย้าย legacy ทีละส่วน facade ส่งทราฟฟิกระหว่างเก่ากับใหม่ ปลด monolith ทีหลังสุด) ในฉาก: เริ่มย้ายหน้าค้นหาออกมาก่อน ระบบเก่ายังรันส่วนที่เหลือ

### เล่าต่อใน 1 นาที
"มีรูปแบบสถาปัตยกรรมคลาวด์เจ็ดแบบที่ได้ยินบ่อย แต่ระบบส่วนใหญ่ไม่ต้องใช้ครบ ให้ถามว่าปัญหาคืออะไร ทราฟฟิกเป็นช่วง ๆ ใช้ serverless ทีมเยอะต้องปล่อยแยกกัน ใช้ microservices ธุรกรรมข้ามหลายระบบ ใช้ saga ให้ยกเลิกย้อนได้ dashboard อ่านหนัก ใช้ CQRS บริการเยอะจนคุมทราฟฟิกยาก ใช้ service mesh และถ้าจะย้ายจากระบบเก่า ใช้ strangler fig ย้ายทีละส่วน ตัวอย่างคือร้านออนไลน์ที่ช้าช่วง 11.11 ไม่จำเป็นต้องรื้อทั้งหมด เริ่มจากแยกหน้าค้นหาออกมาก่อน หลักคือเริ่มจากตัวที่ง่ายที่สุด แล้วเพิ่มเมื่อจำเป็นจริง"

### ทำพรุ่งนี้
ดูระบบที่ทีมกำลังจะออกแบบใหม่ แล้วเขียนปัญหาจริงหนึ่งบรรทัดต่อรูปแบบที่จะใช้ ถ้าเขียนไม่ได้ ตัดรูปแบบนั้นออก

## เจาะลึก

### เจ็ดรูปแบบ
| รูปแบบ | คุณสมบัติ | ใช้เมื่อ |
|---|---|---|
| 01 Microservices | บริการเล็กอิสระ · เป็นเจ้าของข้อมูล · deploy/scale แยก · คุยผ่าน API หรือ event | ทีมขนานจำนวนมาก · scale ฟีเจอร์ที่โหลดหนัก · ปล่อยบ่อย |
| 02 Event-driven | ตอบสนอง event ไม่ใช่การเรียก · ผู้ส่งผู้รับแยกกัน · async ผ่าน broker · scale ตามปริมาณ event | แจ้งเตือนเวลาจริง · flow สั่งซื้อและจ่ายเงิน · IoT |
| 03 Serverless | ไม่มี server ให้ดูแล · รันเมื่อมีงาน · scale เป็นศูนย์ · จ่ายต่อครั้ง | ทราฟฟิกเป็นช่วง · งานตั้งเวลาและ webhook · ประมวลผลไฟล์ · API เบา |
| 04 Service mesh | sidecar คุมทราฟฟิก · mTLS · retry และ circuit breaking · แบ่งทราฟฟิก | Kubernetes ขนาดใหญ่ · zero-trust · canary · ติดตาม latency |
| 05 CQRS | แยกเขียนกับอ่าน · model แยกฝั่ง · คู่กับ event sourcing · ฝั่งอ่าน scale เอง | dashboard อ่านหนัก · โดเมนซับซ้อน · ประวัติ audit ครบ |
| 06 Saga | ธุรกรรมข้ามบริการ · ขั้นย่อยต่อบริการ · compensate เมื่อล้ม · choreography หรือ orchestration | สั่ง-จ่าย-ส่ง · จองการเดินทาง · โอนเงิน |
| 07 Strangler fig | ย้าย legacy ทีละส่วน · facade ส่งทราฟฟิก · บริการใหม่แทนเก่า · ปลด monolith ทีหลังสุด | monolith → microservices · ปรับปรุง mainframe · ย้ายคลาวด์ความเสี่ยงต่ำ |

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| A scheduled job doesn't need a service mesh, and a dashboard doesn't need a saga | ค่าความซับซ้อนจ่ายทุกวันในรูปค่าดูแลและการ debug ไม่ใช่จ่ายครั้งเดียวตอนสร้าง (ความเห็น) |
| Start with the simplest one that solves your problem | สำหรับองค์กรไทยที่ทีมเล็ก "modular monolith" อาจเป็นจุดเริ่มที่ดีกว่า microservices (ความเห็น) |

### มุมวิพากษ์
- ภาพวางเป็น "ภูเขาให้ปีน" อาจทำให้เข้าใจว่าต้องไต่ไปถึงยอดทุกแบบ ขณะที่ผู้เขียนเองบอกให้เลือกเท่าที่จำเป็น
- ไม่ได้พูดถึงต้นทุนด้านคนและการดูแล (on-call, observability) ซึ่งมักเป็นตัวตัดสินจริง (ความเห็น)
- ข้อดี: ทุกรูปแบบมีทั้งคุณสมบัติและกรณีใช้ อ่านแล้วเลือกได้

### นำไปใช้
- **Solution architect** · ตัดสินว่ารูปแบบไหนตอบปัญหาไหน · วัดจำนวนบริการต่อจำนวนคนในทีม (ต้องวัดก่อน)
- **Engineering manager** · ตัดสินว่าทีมพร้อมดูแลความซับซ้อนเพิ่มไหม · วัดเวลาหาสาเหตุเหตุขัดข้อง
- **เจ้าของระบบ legacy** · ตัดสินลำดับการย้ายแบบ strangler fig · วัดสัดส่วนทราฟฟิกที่ย้ายไประบบใหม่แล้ว

### คนฟังอาจถาม
1. Saga ต่างจาก transaction ปกติอย่างไร → ไม่ล็อกทุกระบบพร้อมกัน แต่ทำทีละขั้น ถ้าล้มจึงย้อนด้วยการกระทำชดเชย
2. CQRS ต้องใช้ event sourcing ไหม → ไม่จำเป็น แต่มักใช้คู่กัน
3. เมื่อไรควรมี service mesh → เมื่อบริการมากจนคุม retry, mTLS และการแบ่งทราฟฟิกในโค้ดแต่ละตัวไม่ไหว

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Microservices | แบ่งระบบเป็นบริการเล็กที่ deploy และเป็นเจ้าของข้อมูลแยกกัน | ร้านย่อยหลายร้านแทนห้างเดียว | ทีมปล่อยงานได้อิสระ | บริการค้นหาแยกจากคำสั่งซื้อ | แบ่งเล็กเกินจนทีมดูแลไม่ไหว |
| CQRS | แยก model สำหรับเขียนและอ่าน | แยกเคาน์เตอร์รับของกับเคาน์เตอร์ดูของ | dashboard เร็วโดยไม่กวนการขาย | ตารางอ่านยอดขายแยก | ข้อมูลฝั่งอ่านช้ากว่าฝั่งเขียนเล็กน้อย |
| Service mesh | ชั้นโครงสร้างที่ใช้ sidecar คุมการสื่อสารระหว่างบริการ | ตำรวจจราจรประจำทุกแยก | ความปลอดภัยและความทนทานแบบรวมศูนย์ | mTLS ทุกบริการ | ใช้กับระบบที่มีไม่กี่บริการ |

[[glossary#Saga / Compensating transaction]] · [[glossary#Serverless]] · [[glossary#Strangler fig]] · [[glossary#API-first & event-driven]]

## ทบทวนความจำ
1. ใจความหลักของผู้เขียนคืออะไร → ไม่ต้องใช้ครบเจ็ด เลือกตัวที่ปัญหาต้องการ เริ่มจากง่ายที่สุด
2. Serverless เหมาะกับงานแบบไหน → ทราฟฟิกเป็นช่วง งานตั้งเวลา webhook ประมวลผลไฟล์ API เบา
3. Saga แก้ปัญหาอะไร → ธุรกรรมข้ามหลายบริการ ย้อนด้วย compensating action เมื่อขั้นไหนล้ม
4. CQRS เหมาะกับอะไร → dashboard อ่านหนัก โดเมนซับซ้อน ต้องการประวัติ audit ครบ
5. Strangler fig ทำงานอย่างไร → facade ส่งทราฟฟิก บริการใหม่แทนเก่าทีละส่วน ปลด monolith ทีหลังสุด

## เชื่อมโยง
- [[2026-12-13-openai-azure-agentic-architecture]] — saga และ idempotency ในธุรกรรมของ agent
- [[2026-11-17-integration-to-autonomous-orchestration]] — API, event และ data contract

## ภาคผนวก
### โครงสร้างภาพ
ป้าย "SYSTEM DESIGN TRAIL" · หัวดำ "7 Cloud Architecture Patterns" และสีส้ม "to Climb" · ขวาบนกรอบชื่อผู้เขียน · ฉากภูเขาสีพาสเทลเจ็ดลูก แต่ละยอดมีไอคอนวงกลมและป้ายชื่อ (01 ฟ้า · 02 ส้ม · 03 เขียว · 04 ฟ้า · 05 ส้ม · 06 ฟ้า · 07 เขียว) · ใต้ป้ายมี Features และ Use Cases · มีบอลลูน เมฆ ดวงอาทิตย์ประกอบ

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง |
|---|---|---|
| นิยามเจ็ดรูปแบบตามภาพ | ⚠️ แนวคิดมาตรฐาน ไม่ได้ค้นในรอบนี้ (มีในอภิธานศัพท์เดิมบางคำ) | [[glossary#Saga / Compensating transaction]] · [[glossary#Strangler fig]] |

## ถ้อยคำจากต้นฉบับ
- หัว: "SYSTEM DESIGN TRAIL" · "7 Cloud Architecture Patterns to Climb" · Sathish Kumar Subramani
- 01 Microservices Architecture — Features: Small, independent services · Each owns its own data · Deploys & scales alone · Talks via APIs or events · Use Cases: Large parallel teams · Scaling hot features · Fast release cycles
- 02 Event-Driven Architecture — Features: Reacts to events, not calls · Decoupled producers & consumers · Async via a message broker · Scales with event volume · Use Cases: Real-time alerts · Order & payment flows · IoT event streams
- 03 Serverless — Features: No servers to manage · Runs code on demand · Scales to zero · Pay per execution · Use Cases: Spiky traffic · Scheduled jobs & webhooks · File processing · Lightweight APIs
- 04 Service Mesh — Features: Sidecars route all traffic · mTLS between services · Retries & circuit breaking · Traffic splitting · Use Cases: Large K8s fleets · Zero-trust networking · Canary releases · Latency tracing
- 05 CQRS Pattern — Features: Splits writes from reads · Separate model per side · Pairs with event sourcing · Reads scale on their own · Use Cases: Read-heavy dashboards · Complex domains · Full audit history
- 06 Saga Pattern — Features: Transactions across services · Local step per service · Compensates on failure · Choreography or orchestration · Use Cases: Order, pay, ship · Travel bookings · Bank transfers
- 07 Strangler Fig — Features: Migrates legacy step by step · Facade routes old vs new · New services replace old · Retire the monolith last · Use Cases: Monolith to microservices · Mainframe modernisation · Low-risk cloud moves
- คำพูดเด่นจากโพสต์: "Start with the simplest one that solves your problem."
