---
title: Core banking modernization ผ่าน EA — อะไรอยู่ใน core อะไรย้ายออก
source: Core Banking Modernization Through Enterprise Architecture Strategy (ภาพ Banking Value Stream · EA Strategy · Modernization Roadmap · Value Scorecard) — ผู้เขียนไม่ระบุ — โพสต์ + ภาพที่ผู้ใช้แนบ
source_date: unknown
captured: 2026-12-15
type: infographic
tags: [#core-banking, #enterprise-architecture, #banking, #modernization]
related: [[2026-12-03-core-banking-to-ai-first-banking]], [[2026-12-15-banking-api-platform]], [[2026-12-14-probabilistic-ai-deterministic-world]], [[2026-12-15-grc-standards-and-controls]]
---

# Core banking modernization ผ่าน EA — อะไรอยู่ใน core อะไรย้ายออก

**Infographic:** [2026-12-15-core-banking-ea-strategy-infographic.html](../assets/2026-12-15-core-banking-ea-strategy-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-15-core-banking-ea-strategy-infographic.html)

**Replica TH8 theme:** [2026-12-15-core-banking-ea-strategy-th8.html](../assets/2026-12-15-core-banking-ea-strategy-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-15-core-banking-ea-strategy-th8.html)

> **คำถามที่เรื่องนี้ตอบ:** ธนาคารจะปรับ core banking โดยไม่ต้องรื้อทั้งหมดได้อย่างไร และอะไรควรอยู่ใน core

## เข้าใจใน 2 นาที
ธนาคารแห่งหนึ่งปล่อยสินเชื่อ SME 500,000 บาท ทุกวันนี้ขั้นอนุมัติ เงื่อนไขพิเศษ และการแจ้งลูกค้า ถูกเขียนไว้ใน core banking ทั้งหมด จะปรับขั้นตอนอนุมัติสักข้อต้องรอรอบแก้ core ซึ่งปีละไม่กี่ครั้ง (ตัวอย่างสมมติ)

แก่นของโพสต์คือแบ่งหน้าที่ให้ชัด core เก็บบัญชี ยอดคงเหลือ และการลงบัญชี ส่วน customer journey (ขั้นตอนที่ลูกค้าเดินผ่าน) ย้ายไปจัดการข้างนอก เพื่อให้ทีมปรับได้เองโดยไม่ต้องแตะ core เหมือนบ้านที่ห้องนิรภัยต้องแน่นหนาและเปลี่ยนน้อย ส่วนห้องรับแขกตกแต่งใหม่ได้บ่อย

### 3 เรื่องที่ต้องจำ
1. **เริ่มจาก capability ตามสายคุณค่า** — ดูว่าธนาคารต้องทำอะไรได้บ้างตลอด Acquire → Onboard → Lend → Service → Collections แล้วค่อยตัดสินว่าอะไรอยู่ที่ไหน · *ในฉากของเรา:* ขั้น Lend แยกเป็นอนุมัติ (นอก core) กับเบิกจ่าย (ใน core)
2. **เส้นแบ่งชัด ตรวจยอดง่าย** — workflow สินเชื่อดูแลการอนุมัติและข้อยกเว้น core ลงบัญชีแล้วส่ง event ยืนยัน ให้ระบบ servicing แจ้งลูกค้า · *ในฉากของเรา:* core ลงบัญชีเบิก 500,000 บาท แล้วส่ง event "เบิกแล้ว" ระบบแจ้งลูกค้าอ่าน event นั้น
3. **ปรับทีละ capability ตรวจยอดก่อนปลด** — เดินหกขั้นจาก monolithic ถึง autonomous banking ที่ยังมีคนกำกับ และ reconcile (กระทบยอด) ก่อนปลดระบบเก่า · *ในฉากของเรา:* ย้ายเฉพาะ workflow สินเชื่อ SME ก่อน รันคู่กับของเดิมจนยอดตรงกัน

**คำช่วยจำ:** capability ก่อน · core ลงบัญชี ข้างนอกดูแล journey · ทีละชิ้น ตรวจยอดก่อนปลด

### ระวัง
- ขั้น 06 "Autonomous Banking Enterprise" มีเงื่อนไขในภาพว่า bounded automation และ human oversight ไม่ใช่ปล่อย AI ทำเองทั้งหมด
- รายชื่อมาตรฐานในภาพเป็นกรอบอ้างอิง เรื่องข้อกำหนดของผู้กำกับดูแลต้องเช็กกับฝ่ายกฎหมายและ compliance

### เล่าต่อใน 1 นาที
> ธนาคารหลายแห่งเขียนทุกอย่างไว้ใน core จะปรับขั้นอนุมัติสินเชื่อทีก็ต้องรอรอบแก้ core โพสต์นี้เสนอให้แบ่งชัด core เก็บบัญชีและลงบัญชี ส่วนขั้นตอนลูกค้าย้ายไปจัดการข้างนอก เวลาเบิกสินเชื่อ workflow ข้างนอกดูแลการอนุมัติ core ลงบัญชีแล้วประกาศว่าเบิกแล้ว ระบบอื่นค่อยแจ้งลูกค้า แล้วปรับทีละ capability ตรวจยอดให้ตรงก่อนปลดของเก่า

### ทำพรุ่งนี้
สถาปนิกองค์กรเลือกหนึ่ง journey เช่นเบิกสินเชื่อ แล้วเขียนว่าขั้นไหนอยู่ใน core ขั้นไหนควรอยู่ข้างนอก

---

## เจาะลึก
### โครงของต้นฉบับ
Banking Value Stream (5 ขั้น) → วงกลม EA Strategy (กลาง: Growth · Efficiency · Compliance · Innovation) ล้อมด้วย Business · Information/Data · Application · Technology Architecture → Cross-cutting overlays หกข้อ → แถบมาตรฐาน → Banking Modernization Roadmap 01–06 → Value Scorecard ดูถ้อยคำจากต้นฉบับ

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| Keep accounts, balances, and financial posting in the core | AI อ่าน core ได้ แต่การเขียนต้องผ่าน API ที่มีกติกา (ความเห็น) |
| core posts the transaction and publishes a confirmation event | event ต้องส่งหลังลงบัญชีสำเร็จเท่านั้น เช่นใช้ outbox (อนุมาน) |
| Reconcile before retiring legacy components | ช่วงรันคู่ต้องมีรายงานกระทบยอดรายวัน (ความเห็น) |
| keep humans accountable for AI-assisted decisions | ระบุชื่อคนรับผิดชอบต่อการตัดสินใจแต่ละประเภท (ความเห็น) |

### มุมวิพากษ์
- Roadmap เป็นเส้นตรง ในจริงแต่ละ capability อาจอยู่คนละขั้นพร้อมกัน
- ไม่บอกต้นทุนและระยะเวลาของแต่ละขั้น
- Value scorecard มีชื่อตัวชี้วัด แต่ไม่มี baseline หรือเป้า

### นำไปใช้
- **เจ้าของผลิตภัณฑ์สินเชื่อ** · ตัดสินกติกาอนุมัติที่ย้ายออกจาก core · วัด change lead time ของกติกา (ต้องวัดก่อน)
- **ทีม core banking** · ตัดสิน API และ event ที่เปิดให้ระบบข้างนอก · วัดจำนวนรายการที่ reconcile ไม่ตรง
- **ฝ่ายปฏิบัติการ** · ตัดสินว่าเคสไหนผ่านอัตโนมัติ · วัด STP % ของการเบิกสินเชื่อ (ต้องวัดก่อน)

### คนฟังอาจถาม
1. ทำไมไม่เปลี่ยน core ทั้งระบบทีเดียว → เสี่ยงสูงและตรวจยอดยาก ทีละ capability ถอยกลับได้
2. Event-driven ช่วยอะไร → ระบบอื่นรู้ทันทีว่าเกิดอะไรใน core โดยไม่ต้องเรียกถามซ้ำ
3. AI อยู่ขั้นไหน → ขั้น 05 AI-Augmented หลังมี API และ event พร้อมแล้ว

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Financial posting | การลงบัญชีธุรกรรมใน ledger | จดเงินเข้าออกจริง | ต้องถูกทุกครั้ง ตรวจย้อนได้ | เบิก 500,000 บาท | ให้ระบบข้างนอกลงบัญชีเอง |
| Confirmation event | ข้อความที่ core ประกาศหลังทำธุรกรรมสำเร็จ | ป้ายบอกว่าทำแล้ว | ระบบอื่นทำงานต่อได้ทันที | "เบิกแล้ว" | ส่ง event ก่อนลงบัญชีสำเร็จ |
| Reconciliation | กระทบยอดระหว่างสองระบบ | เทียบตัวเลขให้ตรงกัน | ปลดระบบเก่าได้อย่างมั่นใจ | รันคู่ 30 วัน | ปลดก่อนยอดตรง |
| STP % (straight-through processing) | สัดส่วนรายการที่ผ่านอัตโนมัติไม่ต้องมีคนแตะ | ไหลผ่านเองกี่ส่วน | ต้นทุนและความเร็ว | เบิกสินเชื่ออัตโนมัติ | ไล่ STP จนข้ามการตรวจที่จำเป็น |
| Bounded automation | อัตโนมัติภายในขอบเขตที่กำหนด | ทำเองได้ในรั้ว | คุมความเสี่ยง | วงเงินอนุมัติอัตโนมัติ | ไม่กำหนดรั้ว |
**คำที่มีอยู่แล้ว:** [[glossary#Core banking system]] — แบ่งหน้าที่ core กับ journey

## ทบทวนความจำ
1. อะไรอยู่ใน core → บัญชี ยอดคงเหลือ และการลงบัญชี
2. การเบิกสินเชื่อแบ่งงานอย่างไร → workflow จัดการอนุมัติและข้อยกเว้น core ลงบัญชีและส่ง event ยืนยัน
3. Roadmap หกขั้น → Monolithic → API-led → Microservices → Event-Driven → AI-Augmented → Autonomous Banking Enterprise
4. ตัวชี้วัดใน Value Scorecard → NPS · STP % · Cost-to-Serve · Change Lead Time · Availability · Recovery Time
5. กับดักตอนปลดระบบเก่า → ปลดก่อน reconcile ยอดตรง

## เชื่อมโยง
- [[2026-12-03-core-banking-to-ai-first-banking]] — ห้าขั้นจาก core สู่ AI-first ใช้ API ก่อน event
- [[2026-12-15-banking-api-platform]] — ชั้นแพลตฟอร์ม API ที่ทำให้ journey อยู่นอก core ได้
- [[2026-12-14-probabilistic-ai-deterministic-world]] — AI ช่วยคิด core ลงมือ
- [[2026-12-15-grc-standards-and-controls]] — มาตรฐานอย่าง COBIT และ NIST CSF ในแถบล่าง

## ภาคผนวก
### โครงสร้างภาพ
ลายเส้นขาวดำแบบสเก็ตช์ · บน: แถบ Banking Value Stream ห้าลูกศร · กลาง: วงกลมแบ่งสี่ส่วนรอบวงใน EA Strategy ป้าย Cross-cutting overlays หกกล่อง ซ้ายสามขวาสาม · แถบมาตรฐาน · ล่าง: Roadmap หกกล่องต่อลูกศร และแถบ Value Scorecard
### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง |
|---|---|---|
| NIST CSF 2.0 เป็นกรอบความปลอดภัยไซเบอร์ เผยแพร่ 26 ก.พ. 2024 เพิ่ม function Govern | ✅ ยืนยัน | NIST https://www.nist.gov/node/1895996 · CSO Online https://www.csoonline.com/article/1310046/nist-releases-expanded-2-0-version-of-the-cybersecurity-framework.html |
| ISO/IEC 42001 เป็นมาตรฐานระบบบริหาร AI | ⚠️ ยังไม่ได้ตรวจในรอบนี้ | — |
| แนวทางแบ่ง core กับ journey เป็นความเห็นของผู้เขียน | ⚠️ ความเห็น | โพสต์ต้นฉบับ |
### แหล่งอ้างอิง
- โพสต์และภาพที่ผู้ใช้แนบ ผู้เขียนไม่ระบุ (ไม่มีลิงก์)

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว:**
- BANKING VALUE STREAM: Acquire · Onboard · Lend · Service · Collections
- ENTERPRISE ARCHITECTURE STRATEGY: Growth • Efficiency • Compliance • Innovation · BUSINESS ARCHITECTURE (Lending • Payments • Servicing) · INFORMATION / DATA ARCHITECTURE (Customer 360 • Governed Data & AI) · APPLICATION ARCHITECTURE (Authoritative Core Ledger • Digital Channels) · TECHNOLOGY ARCHITECTURE (Cloud Platform • Runtime • Resilience)
- CROSS-CUTTING OVERLAYS: AI Governance · FinOps · Observability · Cybersecurity · Regulatory Compliance · Integration Fabric
- TOGAF ADM • COBIT • NIST CSF 2.0 • ISO/IEC 42001 • Architecture Review Board
- BANKING MODERNIZATION ROADMAP: 01 Monolithic Bank → 02 API-led Bank → 03 Microservices Bank → 04 Event-Driven Bank → 05 AI-Augmented Bank → 06 Autonomous Banking Enterprise (Bounded automation • Human oversight)
- VALUE SCORECARD | NPS • STP % • Cost-to-Serve • Change Lead Time • Availability • Recovery Time

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `What should stay in the core, and what should move out?` — แปล: อะไรอยู่ใน core อะไรย้ายออก
2. `Orchestrate customer journeys outside it so teams can improve them independently.` — แปล: จัดการ journey นอก core ทีมปรับเองได้
3. `That boundary gives each system a clear responsibility and makes reconciliation easier during migration.` — แปล: เส้นแบ่งชัด ตรวจยอดง่าย
4. `Modernize one capability at a time.` — แปล: ปรับทีละ capability

**อ้างตรง:** "Reconcile before retiring legacy components."
**อ้างอิง:** ผู้เขียนไม่ระบุ · Core Banking Modernization Through Enterprise Architecture Strategy · LinkedIn (ไม่มีลิงก์) · ไม่ระบุวันที่
