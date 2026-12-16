---
title: TOGAF ADM — วงจรสถาปัตยกรรมองค์กรที่ไม่มีวันจบ มี requirements อยู่ตรงกลาง
source: Infographic "TOGAF ADM – Architecture Development Method" + LinkedIn post — ผู้เขียนไม่ระบุในภาพ (แนบโดยผู้ใช้)
source_date: unknown
captured: 2026-12-13
type: infographic
tags: [#TOGAF, #enterprise-architecture, #EA-method]
related: [[2026-12-13-bizbok-vs-togaf-for-business-analyst]], [[2026-12-13-architecture-governance-folklore-to-living-map]], [[2026-11-16-evolution-of-enterprise-architecture]], [[2026-12-13-business-service-design-methodologies]], [[2026-12-13-value-stream-in-enterprise-architecture]], [[2026-12-13-five-common-ea-mistakes]], [[2026-12-13-technical-leadership-to-enterprise-influence]], [[2026-12-16-business-technology-integrated-discipline-map]]
---

# TOGAF ADM — วงจรสถาปัตยกรรมองค์กรที่ไม่มีวันจบ มี requirements อยู่ตรงกลาง

**Replica TH8 theme:** [2026-12-13-togaf-adm-th8.html](../assets/2026-12-13-togaf-adm-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-togaf-adm-th8.html)

**Infographic:** [2026-12-13-togaf-adm-infographic.html](../assets/2026-12-13-togaf-adm-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-togaf-adm-infographic.html)

## คำถาม
TOGAF ADM มีสิบเฟส แต่ละเฟสทำอะไร ได้อะไรออกมา และทำไมผู้เขียนย้ำว่า EA เป็นการเดินทางต่อเนื่อง ไม่ใช่โครงการครั้งเดียว

## เข้าใจใน 2 นาที
**ฉาก (ตัวอย่างสมมติ):** บริษัทประกันแห่งหนึ่งตั้งเป้าให้ลูกค้าเคลมรถผ่านแอปได้ภายใน 1 วัน ทีม EA ไล่ ADM: **Preliminary** ตั้งทีม EA หลักการ และ repository · **A Vision** ตกลงขอบเขต "เคลมรถรายย่อย" ผู้เกี่ยวข้อง และ business case · **B Business** วาด capability "จัดการเคลม" และกระบวนการ พบ gap ที่การตรวจเอกสาร · **C Information Systems** กำหนดข้อมูลเคลมและแอปที่ต้องเชื่อมกัน · **D Technology** เลือกแพลตฟอร์มรับรูปและ API · **E Opportunities** เลือกระหว่างซื้อระบบเคลมสำเร็จรูปกับปรับระบบเดิม · **F Migration** วาง roadmap สามระยะ · **G Implementation governance** ตรวจว่าโครงการทำตามสถาปัตยกรรม · **H Change management** เมื่อ คปภ. ออกเกณฑ์ใหม่หรือเทคโนโลยีเปลี่ยน ก็วนกลับไปปรับ ตลอดทาง requirement ใหม่ ๆ เช่น "ต้องรองรับรูปจากอู่" ถูกบันทึกและไล่ผลกระทบในทุกเฟส

**แก่น:** ADM เป็นวงจรที่พาจากวิสัยทัศน์ธุรกิจไปถึงสถาปัตยกรรม การลงมือ การกำกับ และการเปลี่ยนแปลงต่อเนื่อง มี requirements management อยู่ตรงกลางเชื่อมทุกเฟส แต่ละเฟสมีผลผลิตชัด (key output) ที่เฟสถัดไปใช้ต่อ

### 3 เรื่องที่ต้องจำ
1. **เตรียมและตั้งทิศ (Preliminary, A)** — Preliminary สร้างความสามารถด้าน EA: governance หลักการ ทีมและบทบาท เครื่องมือและ repository และปรับ TOGAF ให้เข้ากับองค์กร · A กำหนด stakeholder ขอบเขต ตัวขับเคลื่อนธุรกิจ สถาปัตยกรรมเป้าหมายระดับสูง และ business case ในฉาก: ขอบเขตแคบที่ "เคลมรถรายย่อย" ทำให้เริ่มได้เร็ว
2. **ออกแบบสี่โดเมน (B, C, D)** — B ธุรกิจ: capability, บริการ, value stream, กระบวนการ, องค์กร · C ระบบสารสนเทศ: ข้อมูล (entity, model, governance, integration) และแอป (portfolio, บริการ, API, map กับ capability) · D เทคโนโลยี: หลักการ แพลตฟอร์ม เครือข่าย ความปลอดภัย building blocks ทุกเฟสจบด้วย gap analysis ในฉาก: gap ที่การตรวจเอกสารเชื่อมไปถึงความต้องการ API รับรูป
3. **พาไปสู่ของจริงและวนต่อ (E, F, G, H + requirements)** — E หา building blocks และทางเลือก · F จัด work package, roadmap, ต้นทุน และ dependency · G ตรวจการ conform, review, ข้อยกเว้น และประโยชน์ที่ได้ · H เฝ้าดูคุณค่าและปรับตามการเปลี่ยนแปลง · requirements management บันทึก ไล่ traceability และ validate งานทุกเฟส ในฉาก: เกณฑ์ใหม่จากผู้กำกับทำให้วนกลับเข้า A อีกรอบ

### เล่าต่อใน 1 นาที
"TOGAF ADM คือวงจรทำสถาปัตยกรรมองค์กร เริ่มจาก Preliminary ตั้งทีมและหลักการ เฟส A ตกลงวิสัยทัศน์และขอบเขต B C D ออกแบบธุรกิจ ข้อมูลกับแอป และเทคโนโลยี แต่ละเฟสจบด้วย gap analysis E หาทางเลือก F วาง roadmap G คุมให้โครงการทำตาม H ปรับเมื่อโลกเปลี่ยน ตรงกลางมี requirements management เชื่อมทุกเฟส ตัวอย่างคือประกันที่อยากให้เคลมรถจบใน 1 วัน ไล่ตั้งแต่ capability ไปจนถึง roadmap และเมื่อมีเกณฑ์ใหม่ก็วนกลับมาอีกรอบ EA จึงเป็นการเดินทาง ไม่ใช่โครงการครั้งเดียว"

### ทำพรุ่งนี้
เลือกโครงการหนึ่งที่กำลังทำ แล้วถามว่าตอนนี้อยู่เฟสไหนของ ADM และผลผลิตของเฟสก่อนหน้า (เช่น gap analysis) มีอยู่จริงไหม

## เจาะลึก

### สิบส่วนของ ADM และผลผลิต
| เฟส | ทำอะไร | Key output |
|---|---|---|
| Preliminary | EA governance · หลักการ · ทีมและบทบาท · เครื่องมือ/repository · ปรับ TOGAF | EA governance framework · principles & standards · architecture capability · repository |
| A. Architecture Vision | stakeholder · driver · ขอบเขต · เป้าหมายระดับสูง · business case | architecture vision · stakeholder map · high-level target · business case |
| B. Business | capability · บริการและ value stream · กระบวนการและองค์กร · บทบาท · gap | capability map · process models · target business architecture · gap analysis |
| C. Information Systems | data (entity, model, governance, integration) · application (portfolio, services, API, map กับ capability) | data architecture · application architecture · gap analysis |
| D. Technology | หลักการและมาตรฐาน · แพลตฟอร์ม · เครือข่ายและความปลอดภัย · building blocks | technology architecture · standards · infrastructure design · gap analysis |
| E. Opportunities & Solutions | ABB · solution concept · ประเมินทางเลือก · แนวทางลงมือ | solution building blocks · solution architecture · updated roadmap |
| F. Migration Planning | ผลกระทบ · work package · roadmap · ต้นทุน · dependency | migration plan · implementation roadmap · work packages |
| G. Implementation Governance | กำกับโครงการ · conformance · review · ข้อยกเว้น · ตรวจประโยชน์ | compliance reports · review results · approved exceptions |
| H. Change Management | กระบวนการเปลี่ยน · เฝ้าดูคุณค่า · compliance · ดูแล repository · ปรับตามการเปลี่ยน | change management plan · review results · updated EA assets |
| Requirements Management | บันทึกและจัดการ requirement · traceability · validate ทุกเฟส | requirements repository · traceability matrix |

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| EA is a continuous journey — not a one-time project | ความเสี่ยงคือทำเฟส A–D ละเอียดแล้วหมดแรงก่อนถึง F–H ซึ่งเป็นช่วงที่สร้างคุณค่า (ความเห็น) |
| Tailor the TOGAF framework | ไม่ต้องทำครบทุกผลผลิต เลือกเท่าที่การตัดสินใจต้องใช้ (อนุมาน) |

### มุมวิพากษ์
- ภาพแสดงวงจรเรียงทีละเฟส ในทางปฏิบัติ ADM วนซ้ำในแต่ละเฟสและระหว่างเฟสได้ (iteration)
- ไม่ได้บอกขนาดงานที่เหมาะ องค์กรเล็กอาจใช้ ADM แบบย่อ (ความเห็น)
- ข้อดี: ทุกเฟสมี key output ทำให้ตรวจได้ว่าเฟสนั้น "เสร็จ" แล้วหรือยัง

### นำไปใช้
- **Chief architect** · ตัดสินว่าจะปรับ ADM ให้เข้ากับองค์กรอย่างไร · วัดสัดส่วนโครงการที่ผ่าน architecture review (ต้องวัดก่อน)
- **Business architect / BA** · ตัดสิน capability และ gap ในเฟส B · วัดจำนวน gap ที่เชื่อมไปถึง work package
- **PMO** · ตัดสินลำดับ work package ในเฟส F · วัดจำนวนข้อยกเว้นที่อนุมัติต่อไตรมาส

### คนฟังอาจถาม
1. ต้องทำครบทุกเฟสไหม → ADM ออกแบบให้ปรับได้ เลือกความลึกตามขอบเขต
2. Requirements management อยู่ตรงกลางทำไม → requirement เปลี่ยนได้ทุกเฟส ต้องไล่ผลกระทบทั้งวง
3. ADM กับ agile ขัดกันไหม → ไม่จำเป็น ADM ให้ทิศและขอบเขต agile ใช้ส่งมอบในเฟส E–G (ความเห็น)

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| TOGAF ADM | วิธีพัฒนาสถาปัตยกรรมของ TOGAF เป็นวงจรเฟส Preliminary, A–H และ requirements management | แผนที่ขั้นตอนทำ EA | พาจากกลยุทธ์ไปถึงโครงการอย่างมีระบบ | โครงการเคลมรถ 1 วัน | ทำเป็นพิธีกรรมผลิตเอกสาร |
| Gap analysis | เปรียบเทียบสถาปัตยกรรมปัจจุบันกับเป้าหมาย เพื่อหาสิ่งที่ขาด | ดูว่าต้องเติมอะไร | เป็นฐานของ work package | ขาด API รับรูปจากอู่ | หา gap แต่ไม่เชื่อมไปถึงงาน |
| Architecture Building Block (ABB) | ชิ้นส่วนสถาปัตยกรรมที่กำหนดความสามารถ ยังไม่ผูกกับผลิตภัณฑ์ | สเปกของชิ้นส่วน | เทียบผู้ขายได้อย่างเป็นธรรม | "บริการรับรูปและตรวจความเสียหาย" | เขียน ABB เป็นชื่อผลิตภัณฑ์ |
| Implementation governance | การกำกับให้โครงการทำตามสถาปัตยกรรมเป้าหมาย | ผู้ตรวจงานก่อสร้าง | กันโครงการหลุดจากทิศเดียวกัน | review ก่อนขึ้นระบบ | ตรวจหลังสร้างเสร็จจนแก้ไม่ได้ |

[[glossary#TOGAF]] · [[glossary#Business capability]] · [[glossary#Value stream]]

## ทบทวนความจำ
1. ADM มีเฟสอะไรบ้าง → Preliminary · A Vision · B Business · C Information Systems · D Technology · E Opportunities & Solutions · F Migration · G Implementation Governance · H Change Management + Requirements Management
2. เฟส C แบ่งเป็นอะไร → data architecture และ application architecture
3. ผลผลิตที่ B, C, D มีเหมือนกันคืออะไร → gap analysis
4. เฟส G ทำอะไร → ตรวจให้โครงการ conform กับสถาปัตยกรรม จัดการข้อยกเว้น ตรวจประโยชน์
5. ทำไม requirements management อยู่ตรงกลาง → เชื่อมและ validate ทุกเฟสตลอดวง

## เชื่อมโยง
- [[2026-12-13-bizbok-vs-togaf-for-business-analyst]] — BIZBOK กับ TOGAF
- [[2026-12-13-architecture-governance-folklore-to-living-map]] — architecture governance
- [[2026-11-16-evolution-of-enterprise-architecture]] — ที่มาของ EA
- [[2026-12-13-business-service-design-methodologies]] — model-driven และ principle-driven ใน EA
- [[2026-12-13-value-stream-in-enterprise-architecture]] — value stream ในเฟส B
- [[2026-12-13-five-common-ea-mistakes]] — วงจร ADM
- [[2026-12-13-technical-leadership-to-enterprise-influence]] — วงจร ADM ที่คุณค่าเกิดตอนลงมือ
- [[2026-12-16-business-technology-integrated-discipline-map]] — TOGAF ADM

## ภาคผนวก
### โครงสร้างภาพ
แถบหัวน้ำเงิน "TOGAF ADM – Architecture Development Method" · กลางภาพวงกลมสิบวง (Preliminary น้ำเงินเข้มบนสุด แล้ว A เหลือง B เขียว C ฟ้า D ม่วง E ชมพูแดง F เขียวน้ำทะเล G ส้ม H ม่วง) ลูกศรวนตามเข็ม กลางวงสีเทา Requirements Management · ซ้ายมีการ์ด Preliminary, H, G, F, E · ขวามีการ์ด A, B, C (แบ่ง Data/Application), D · กลางล่างการ์ด Continuous: Requirements Management · ทุกการ์ดมีรายการซ้ายและกล่อง Key Output ขวา

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง |
|---|---|---|
| โครงสร้างเฟส ADM ตามภาพ | ⚠️ แนวคิดมาตรฐานของ The Open Group ไม่ได้ค้นในรอบนี้ | [[glossary#TOGAF]] |

## ถ้อยคำจากต้นฉบับ
- หัว: "TOGAF ADM – Architecture Development Method" · "A structured approach to develop, govern, and evolve Enterprise Architecture"
- Preliminary Phase – Architecture Capability ("Prepare the organization to practice Enterprise Architecture"): Establish EA governance · Define architecture principles · Set up architecture organization and roles · Define tools, repository and methods · Tailor the TOGAF framework · Key Output: EA Governance Framework · Principles and Standards · Architecture Capability · Architecture Repository
- A. Architecture Vision ("Define the scope, vision and business case"): Establish stakeholders and concerns · Define business drivers and objectives · Determine scope and boundaries · Create high-level target architecture · Develop the business case · Key Output: Architecture Vision · Stakeholder Map · High-level Target Architecture · Business Case
- B. Business Architecture ("Define the target business architecture"): Identify and model business capabilities · Define business services and value streams · Model business processes and organization · Identify business roles and stakeholders · Conduct gap analysis · Key Output: Business Capability Map · Business Process Models · Target Business Architecture · Gap Analysis
- C. Information Systems Architecture ("Define data and application architectures"): Data Architecture (Identify data entities and domains · Define data models and flows · Establish data governance · Define data integration and sharing · Conduct gap analysis) · Application Architecture (Define application portfolio · Identify application services · Design application integration (APIs) · Map applications to business capabilities · Conduct gap analysis) · Key Output: Data Architecture · Application Architecture · Data and Application Gap Analysis
- D. Technology Architecture ("Define the target technology architecture"): Define technology principles and standards · Identify infrastructure and platform components · Design network, security and environments · Define technology building blocks · Conduct gap analysis · Key Output: Technology Architecture · Technology Standards · Infrastructure Design · Gap Analysis
- E. Opportunities and Solutions ("Identify and evaluate solution options"): Identify architecture building blocks (ABBs) · Develop solution concepts · Evaluate and prioritize options · Define implementation approach · Update the roadmap · Key Output: Solution Building Blocks · Solution Architecture · Updated Roadmap · Implementation Approach
- F. Migration Planning ("Plan and prioritize implementation of the target architecture"): Assess gaps and impacts · Develop work packages and projects · Define migration roadmap · Estimate costs and resources · Identify dependencies · Key Output: Migration Plan · Implementation Roadmap · Work Packages · Project Dependencies
- G. Implementation Governance ("Ensure solutions conform to the target architecture"): Govern implementation of projects · Ensure compliance with architecture · Conduct architecture reviews · Manage exceptions · Verify architecture benefits · Key Output: Architecture Compliance Reports · Review Results · Approved Exceptions · Implementation Guidance
- H. Architecture Change Management ("Monitor, evaluate and drive continuous improvement"): Establish change management processes · Monitor architecture value · Manage governance and compliance · Maintain EA repository · Adapt to new business and technology changes · Key Output: Architecture Change Management Plan · Architecture Review Results · Updated EA Assets
- Continuous: Requirements Management: Capture, analyze and manage requirements · Ensure traceability across all ADM phases · Manage changes to requirements · Provide input to and validate all architecture work · Key Output: Requirements Repository · Traceability Matrix · Updated Requirements
- คำพูดเด่นจากโพสต์: "Enterprise Architecture is a continuous journey—not a one-time project."
