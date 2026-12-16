---
title: EA สำหรับโรงงานผลิตด้วย AI agent — แผนที่ capability ของอุตสาหกรรม · สายโซ่ Why-What-How · แมปแอปก่อนซื้อ
source: Enterprise Architecture that Accelerates Manufacturing Transformation + 3 สไลด์ ("AI Workflow Examples for Enterprise Architecture", "From Strategy to Execution", "Our Differentiator") — Business Architecture Info — https://www.businessarchitecture.info/manufacturing-use-case
source_date: 2025–2026 (ตามป้ายในสไลด์)
captured: 2026-12-04
type: infographic
tags: [#enterprise-architecture, #manufacturing, #capability-map, #agentic-AI]
related: [[2026-12-04-ai-enabled-ea-practice]], [[2026-12-02-ea-reference-model-smart-manufacturing]], [[2026-11-13-strategy-to-capability-map]], [[2026-12-01-strategy-to-pilots-capabilities-value-streams]], [[2026-12-16-enterprise-plm-8-building-blocks]]
---

# EA สำหรับโรงงานผลิตด้วย AI agent — แผนที่ capability ของอุตสาหกรรม · สายโซ่ Why-What-How · แมปแอปก่อนซื้อ

**Infographic:** [2026-12-04-manufacturing-ea-infographic.html](../assets/2026-12-04-manufacturing-ea-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-04-manufacturing-ea-infographic.html)

**Replica:** [2026-12-04-manufacturing-ea-replica.html](../assets/2026-12-04-manufacturing-ea-replica.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-04-manufacturing-ea-replica.html)

**Capability map L1–L4:** [2026-12-04-manufacturing-capability-map.html](../assets/2026-12-04-manufacturing-capability-map.html) (เปิดในเบราว์เซอร์) · [CSV](../assets/manufacturing-capability-map-l1-l4.csv) · [JSON](../assets/manufacturing-capability-map-l1-l4.json) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-04-manufacturing-capability-map.html) — ร่างของเราเอง (ตัวอย่าง) 6 L1 · 20 L2 · 66 L3 · 198 L4

> **คำถามที่เรื่องนี้ตอบ:** โรงงานที่จะลงทุนระบบใหม่ จะรู้ได้อย่างไรก่อนเซ็นสัญญาว่าระบบนั้นช่วยกลยุทธ์จริง และไม่ซ้ำกับของที่มีอยู่

## เข้าใจใน 2 นาที
ลองนึกถึงผู้ผลิตบรรจุภัณฑ์พลาสติกที่มีสองโรงงานและกำลังจะเปิดโรงงานที่สาม ฝ่ายผลิตอยากซื้อ MES ใหม่ ฝ่ายไอทีอยากย้าย ERP ขึ้น cloud ฝ่ายวางแผนขอระบบพยากรณ์ AI ทุกข้อเสนอฟังดูดี แต่ไม่มีใครตอบได้ว่าระบบไหนซ้ำกัน และระบบไหนช่วยเป้าหมาย "เปิดโรงงานใหม่ให้เร็ว" จริง ผลคือโรงงานที่สามต้องตั้งระบบใหม่เกือบทั้งหมดเหมือนเริ่มจากศูนย์ (ตัวอย่างสมมติ)

แก่นของต้นฉบับคือ ใช้ capability map (แผนที่ว่าองค์กร "ต้องทำอะไรได้" โดยไม่ผูกกับคนหรือระบบ) ของอุตสาหกรรมเป็นจุดเริ่ม แล้วให้ AI agent ช่วยไล่จากกลยุทธ์ลงไปถึงระบบและโครงการ เหมือนผู้รับเหมาที่มีแบบบ้านมาตรฐานอยู่แล้ว ไม่ต้องร่างจากกระดาษเปล่า แต่ยังต้องเดินดูที่ดินจริงกับเจ้าของบ้านก่อนตอกเสาเข็ม

### 3 เรื่องที่ต้องจำ
1. **เริ่มจากแผนที่ของอุตสาหกรรม แต่ต้องยืนยันกับคนจริง** — ต้นฉบับขายกรอบ capability การผลิตที่มีอยู่แล้ว และ AI agent ช่วยร่างเร็ว แต่ภาพตัวอย่างเขียนเองว่า "Unvalidated" ต้องผ่าน workshop ก่อนใช้ · *ในฉากของเรา:* ได้ร่าง L1 สิบกว่าข้อในวันแรก แล้วนั่งกับหัวหน้าโรงงานทั้งสองแห่งเพื่อแก้ชื่อและขอบเขต
2. **ไล่ Why → What → How ให้ต่อกันเป็นเส้นเดียว** — กลยุทธ์ (ทำไม) → เป้าหมายและโครงการริเริ่ม → customer journey และ value stream → capability ที่ต้องมี (อะไร) → โครงการไอที โครงการปฏิบัติการ → สถาปัตยกรรมเป้าหมายและ TOM (operating model เป้าหมาย) (อย่างไร) · *ในฉากของเรา:* เป้าหมาย "เปิดโรงงานใหม่ใน 6 เดือน" ชี้ไปที่ capability การวางแผนผลิตและการจัดการเครื่องจักร ไม่ใช่ทุกระบบพร้อมกัน
3. **แมปแอปกับ capability ก่อนลงเงิน** — ดูว่าแต่ละแอปรองรับ capability ไหน ตรงไหนซ้ำ ตรงไหนขาด ก่อนเซ็นสัญญา · *ในฉากของเรา:* พบว่า MES ใหม่ซ้ำกับโมดูลผลิตใน ERP ที่จะย้ายขึ้น cloud อยู่แล้วครึ่งหนึ่ง

**คำช่วยจำ:** แผนที่สำเร็จรูป · ทำไม-อะไร-อย่างไร · แมปก่อนซื้อ

### ระวัง
- นี่คือหน้าขายบริการ ตัวเลข "3,000+ capabilities" และผลลัพธ์ของ use case ยังไม่มีตัวเลขหรือหลักฐานภายนอก
- รายการ L1 ในสไลด์ไม่มี Quality Management แยก ทั้งที่เป็นหัวใจของโรงงานที่อยู่ใต้กฎระเบียบ (ความเห็น)

### เล่าต่อใน 1 นาที
> โรงงานที่จะเปิดไซต์ใหม่มักเจอข้อเสนอระบบเต็มโต๊ะ MES ใหม่ ERP ขึ้น cloud ระบบพยากรณ์ AI แต่ไม่มีใครบอกได้ว่าอะไรซ้ำอะไรจำเป็น เรื่องแรก เริ่มจาก capability map ของอุตสาหกรรมที่ร่างไว้แล้ว AI ช่วยร่างได้เร็ว แต่ต้องยืนยันกับหัวหน้าโรงงาน เรื่องที่สอง ไล่จากทำไม ไปอะไร ไปอย่างไร ให้เป้าหมายชี้ไปที่ capability ไม่กี่ตัว เรื่องสุดท้าย แมปแอปกับ capability ก่อนเซ็นสัญญา จะเห็นว่าระบบไหนซ้ำ คำถามคือ โครงการล่าสุดของคุณ เริ่มจากกลยุทธ์หรือเริ่มจากเดโมของผู้ขาย

### ทำพรุ่งนี้
หัวหน้าทีม EA เอาร่าง capability map การผลิต (ไฟล์ด้านล่าง) ไปนั่ง 1 ชั่วโมงกับหัวหน้าโรงงานหนึ่งแห่ง ขีดฆ่า เพิ่ม และเปลี่ยนชื่อให้เป็นคำของโรงงานเอง

---

## เจาะลึก
### โครงของต้นฉบับ
- **บทความ:** EA เร่งการเปลี่ยนแปลงโรงงาน → ทำไม EA สำคัญในโรงงาน (ซับซ้อน กฎระเบียบ เปลี่ยนเร็ว) → จุดต่าง (ความรู้อุตสาหกรรม + กรอบ capability + AI agent + workshop) → From Strategy to Execution → Applications & Fit → use case ย้ายขึ้น cloud → นัดประชุม
- **สไลด์ 1:** workflow AI สำหรับ EA 17 ข้อ (ดูถ้อยคำจากต้นฉบับ) "ลำดับความสำคัญต่างกันในแต่ละบริษัท ปรับแต่งและเปิดเป็น agent ได้"
- **สไลด์ 2:** Enterprise Architecture = Why? (Strategy → Goals) · What? (Business Architecture: Strategic Initiatives → Customer Journeys / Value Streams → Required Capabilities) · How? (Commercial & Marketing / IT / Operational Strategic Projects → IT Architecture: Target Architecture + TOM)
- **สไลด์ 3:** "Unvalidated Manufacturing Level-1 Capability Map" 12 ข้อ

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| proprietary Manufacturing framework (3,000+ capabilities) | น่าจะนับรวมทุกระดับ L1–L4 ไม่ใช่ 3,000 ข้อในระดับเดียว (อนุมาน) |
| Unvalidated Level-1 map | AI ร่างได้ แต่ความถูกต้องมาจาก workshop กับคนในโรงงาน (เรียบเรียง) |
| Required Capabilities อยู่ตรงกลางแผนภาพ | capability คือจุดต่อระหว่างธุรกิจกับไอที ทุกโครงการต้องชี้กลับมาที่นี่ |
| Applications & Fit — early fit analysis | ทำ application-to-capability mapping (workflow ข้อ 1) ก่อนจัดซื้อ |
| 17 AI workflow | หน้าก่อนหน้าบอก "40+" สไลด์นี้แสดง 17 ตัวเลขไม่ตรงกัน |

### มุมวิพากษ์
- **ตัวเลขไม่ตรงกัน:** หน้า AI-in-EA ว่ามี 40+ workflow สไลด์นี้แสดง 17 อาจเป็นคนละรุ่น ควรถามก่อนอ้าง
- **L1 เน้นโรงงานแคบ:** 12 ข้อไม่มีงานขาย การรับคำสั่งซื้อ คุณภาพ และการเงิน เหมาะเป็นแผนที่ฝั่ง "ผลิต" ไม่ใช่ทั้งบริษัท (ความเห็น)
- **use case ไม่มีตัวเลข:** "ต้นทุนลด เปิดโรงงานใหม่เร็วขึ้น" ไม่ระบุเท่าไร
- **จุดแข็งจริง:** โครง Why-What-How เป็นภาษาที่ผู้บริหารกับไอทีใช้ร่วมกันได้

### นำไปใช้
- **หัวหน้า EA** · ยืนยัน capability map กับโรงงานจริง · วัดจำนวน L2 ที่หัวหน้าโรงงานยอมรับชื่อและขอบเขต (ต้องวัดก่อน)
- **CIO** · ตัดสินซื้อ MES/ERP โดยดูแผนที่แอปกับ capability · วัดจำนวนแอปที่ซ้ำ capability เดียวกัน (ต้องวัดก่อน)
- **ผู้อำนวยการโรงงาน** · เลือก capability ที่เป้าหมาย "เปิดไซต์ใหม่" ต้องพึ่ง · วัดเวลาตั้งระบบโรงงานใหม่ (baseline: โรงงานที่สอง ต้องวัดก่อน)

### คนฟังอาจถาม
- **capability ต่างจาก process ยังไง** — capability บอกว่า "ต้องทำอะไรได้" เช่น วางแผนการผลิต ส่วน process บอกว่า "ทำทีละขั้นอย่างไร" capability เปลี่ยนช้ากว่ามาก
- **ใช้ AI ร่าง capability map เชื่อได้ไหม** — ได้เป็นร่างแรก ต้นฉบับเองยังติดป้าย Unvalidated ต้องผ่านคนในโรงงาน
- **เริ่มยังไง** — เอาร่าง L1–L2 ไปนั่งกับหัวหน้าโรงงานหนึ่งแห่ง แล้วแมปแอปที่มีอยู่ลงไปก่อนพิจารณาของใหม่

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Applications & Fit | ประเมินว่าแอปรองรับ capability ได้ดีแค่ไหนตั้งแต่ต้น | ดูว่าของที่จะซื้อเข้ากับงานไหม ก่อนจ่าย | ลดการลงทุนซ้ำและช่องว่าง | MES vs โมดูลผลิตใน ERP | ประเมินจากเดโม ไม่ใช่จาก capability |
| Target Operational Model (TOM) | รูปแบบการทำงานเป้าหมาย: คน กระบวนการ องค์กร และระบบ | หน้าตาการทำงานวันที่เปลี่ยนเสร็จ | ทำให้สถาปัตยกรรมไอทีไปด้วยกันกับการจัดองค์กร | โรงงานใหม่ใช้ทีมวางแผนกลาง | วาดแต่ระบบ ลืมคน |
| Why-What-How (EA) | โครงต่อกลยุทธ์ (ทำไม) กับ capability (อะไร) และโครงการ/ระบบ (อย่างไร) | ไล่จากเหตุผลลงไปถึงวิธีทำ | ทุกโครงการชี้กลับถึงเป้าหมายได้ | เป้าเปิดไซต์ใหม่ → planning capability → MES | ข้ามขั้น What ไปซื้อระบบเลย |
| Capability level (L1–L4) | ระดับความละเอียดของ capability จากกว้างไปลึก | L1 หมวดใหญ่ · L4 งานย่อยที่จับต้องได้ | ใช้ L1–L2 คุยผู้บริหาร L3–L4 แมประบบ | L1 ผลิต → L4 ปล่อยใบสั่งงาน | ลงลึกทุกกิ่งตั้งแต่แรก เสียเวลา |

**คำที่มีอยู่แล้ว:** [[glossary#End-to-End Value Test]] — workflow 17 ข้อในสไลด์คือตัวเลือกที่ต้องผ่านเกณฑ์นี้

## ทบทวนความจำ
1. ทำไมโรงงานที่ซื้อระบบใหม่หลายตัวพร้อมกันมักลงทุนซ้ำ → ไม่มีแผนที่ capability กลางให้เห็นว่าระบบไหนรองรับงานเดียวกัน
2. Why-What-How ในสไลด์ ต่ออะไรกับอะไร → กลยุทธ์/เป้าหมาย → capability ที่ต้องมี → โครงการและสถาปัตยกรรมเป้าหมาย/TOM
3. ทำไมสไลด์ L1 ติดป้าย "Unvalidated" → AI/กรอบมาตรฐานร่างได้ แต่ต้องยืนยันกับคนในโรงงาน
4. Applications & Fit ทำเมื่อไร → ก่อนตัดสินใจซื้อ เพื่อเห็นช่องว่างและความซ้ำ
5. กับดัก: L1 สิบสองข้อในสไลด์ใช้เป็นแผนที่ทั้งบริษัทได้ไหม → ไม่ได้ ขาดขาย คำสั่งซื้อ คุณภาพ การเงิน

## เชื่อมโยง
- [[2026-12-04-ai-enabled-ea-practice]] — ภาคต่อจากผู้เขียนเดียวกัน: workflow 17 ข้อคือรายการ workflow ที่หน้านั้นพูดถึง
- [[2026-12-02-ea-reference-model-smart-manufacturing]] — โมเดลอ้างอิงโรงงานอัจฉริยะเป็นมุมชั้นสถาปัตยกรรม ส่วนที่นี่เป็นมุม capability
- [[2026-11-13-strategy-to-capability-map]] — วิธีทำ capability map จากกลยุทธ์แบบเดียวกับ Why-What-How
- [[2026-12-01-strategy-to-pilots-capabilities-value-streams]] — ต่อจาก capability ไปหา pilot
- [[2026-12-16-enterprise-plm-8-building-blocks]] — แผนที่ capability ของโรงงาน PLM อยู่ในกลุ่ม product engineering

## ภาคผนวก
### โครงสร้างภาพ
- สไลด์ 1: หัวข้อน้ำเงินเข้ม รายการสองคอลัมน์ 1–7 และ 8–17 ข้อความตัวหนาด้านล่าง แถบน้ำเงินท้าย + โลโก้
- สไลด์ 2: ซ้าย หัวข้อใหญ่ + bullet · ขวา แผนภาพกรอบฟ้า EA มีลูกศร Why?/What?/How? กล่องเหลือง Business Architecture กล่องส้ม IT Architecture
- สไลด์ 3: ซ้าย หัวข้อ + bullet + checkbox · ขวา ตาราง L1 สองคอลัมน์ 12 กล่องสีม่วงอ่อน

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| กรอบการผลิต 3,000+ capabilities | ⚠️ คำของผู้ขาย ไม่ได้ค้น | ต้นฉบับเท่านั้น |
| มี AI workflow 17 ข้อ (หน้าก่อน 40+) | ⚠️ ตัวเลขในแหล่งเดียวกันไม่ตรงกัน | สไลด์ 1 vs [[2026-12-04-ai-enabled-ea-practice]] |
| use case: ต้นทุนโครงสร้างพื้นฐานลด เปิดไซต์ใหม่เร็วขึ้น | ⚠️ ไม่มีตัวเลข | ต้นฉบับ |

### แหล่งอ้างอิง
- Business Architecture Info — Enterprise Architecture that Accelerates Manufacturing Transformation (ข้อความที่ผู้ใช้วาง) · use case: https://www.businessarchitecture.info/manufacturing-use-case

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว:**
- สไลด์ 1 "AI Workflow Examples for Enterprise Architecture": 1 Application-to-Capability Mapping · 2 Capability-Based Roadmap Generation · 3 Application Rationalization and Decommissioning · 4 Strategy-to-Execution Traceability · 5 Total Cost of Ownership and ROI Establishment · 6 AI Governance and Model Traceability · 7 Collect Available Token, Usage & Cost from Connected AI Services and Generate Allocation, Consumption and Trend Reporting · 8 Bridge PPM, BPM/BPMS, and BI/reporting · 9 Map Financial Data to EA Concepts · 10 Cyber Impact and Dependency Analysis · 11 Business Case and Solution Comparison · 12 Enterprise Knowledge Grounding · 13 Value Stream Discovery and Capability Alignment · 14 Governance Approval Orchestration · 15 Digital Twin Synchronization · 16 Architecture Artifact Refresh · 17 IT Architecture and Engineering
- สไลด์ 2 "From Strategy to Execution": Enterprise Architecture · Why? What? How? · Strategy (Picking the winners? Customer Segments, Products, Territory, Channels, Partners) · Goals (Measuring strategic progress?) · Business Architecture: Strategic Initiatives (Identification of areas with high leverage for strategic actions) · Customer Journeys · Value Streams · Required Capabilities · Commercial and Marketing Strategic Projects · IT Strategic Projects · Operational Strategic Projects · IT Architecture: Target Architecture · Target Operational Model (TOM)
- สไลด์ 3 "Our Differentiator": Industry-Tailored EA with Generative AI · proprietary Manufacturing architecture framework (3,000+ capabilities) · Custom AI enterprise architecture agents · Collaborative result-driven workshop · "Unvalidated Manufacturing Level-1 Capability Map": 1 Equipment Management · 2 Facility Management · 3 Inventory Management · 4 Manufacturing Contract Management · 5 Manufacturing Sustainability Management · 6 Material / Component Management · 7 Product Management · 8 Production Capacity Planning · 9 Production Execution Management · 10 Production Planning · 11 Supply Chain Management · 12 Workforce Management

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `move decisively from strategy to execution` — แปล: จากกลยุทธ์สู่การลงมือ
2. `early application fit analysis` — แปล: ประเมินความเข้ากันของแอปตั้งแต่ต้น
3. `Turning strategy into execution is where most transformations stall` — แปล: การเปลี่ยนแปลงส่วนใหญ่ติดตรงนี้
4. `Workflow priority varies from one company to the next` — แปล: ลำดับ workflow ต่างกันตามบริษัท
5. `gaps, overlaps, and opportunities before costly commitments` — แปล: เห็นช่องว่างและความซ้ำก่อนผูกมัดเงิน

**อ้างตรง:** "Enterprise Architecture should deliver results, not just diagrams."

**อ้างอิง:** Business Architecture Info · Enterprise Architecture that Accelerates Manufacturing Transformation + 3 สไลด์ · businessarchitecture.info · 2025–2026
