---
title: Value stream ใน EA — ไล่คุณค่าจากความต้องการของลูกค้าถึงผลลัพธ์ แล้วผูกกับ capability แอป และเทคโนโลยี
source: Infographic "Value Stream in Enterprise Architecture — From Customer Need to Business Value" + LinkedIn post — ผู้เขียนไม่ระบุในภาพ (แนบโดยผู้ใช้)
source_date: unknown
captured: 2026-12-13
type: infographic
tags: [#value-stream, #business-architecture, #capability, #banking]
related: [[2026-12-01-strategy-to-pilots-capabilities-value-streams]], [[2026-12-13-togaf-adm-cycle]], [[2026-12-13-bizbok-vs-togaf-for-business-analyst]], [[2026-12-13-business-service-design-methodologies]], [[2026-12-13-product-prioritization-techniques]], [[2026-12-13-five-common-ea-mistakes]], [[2026-12-16-21-end-to-end-business-processes]]
---

# Value stream ใน EA — ไล่คุณค่าจากความต้องการของลูกค้าถึงผลลัพธ์ แล้วผูกกับ capability แอป และเทคโนโลยี

**Replica TH8 theme:** [2026-12-13-value-stream-ea-th8.html](../assets/2026-12-13-value-stream-ea-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-value-stream-ea-th8.html)

**Infographic:** [2026-12-13-value-stream-ea-infographic.html](../assets/2026-12-13-value-stream-ea-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-value-stream-ea-infographic.html)

## คำถาม
EA มักพูดถึง capability กระบวนการ แอป ข้อมูล เทคโนโลยี แยกกัน จะเห็นได้อย่างไรว่าทั้งหมดรวมกันสร้างคุณค่าให้ลูกค้าตรงไหน และควรลงทุนแก้ตรงไหนก่อน

## เข้าใจใน 2 นาที
**ฉาก (ตัวอย่างสมมติ ดัดแปลงจากตัวอย่างในภาพ):** ธนาคารแห่งหนึ่งพบว่าลูกค้าเปิดบัญชีผ่านแอปไม่สำเร็จจำนวนมาก ทีม EA วาด value stream "เปิดบัญชี" หกช่วง: ค้นหา → สมัคร → ยืนยันตัวตน → เปิดบัญชี → เปิดใช้งาน → ได้บัญชีพร้อมใช้ แล้วผูกแต่ละช่วงกับ capability บริการ และแอป เมื่อประเมิน capability พบว่า "KYC management" อยู่ระดับ 2 จากเป้า 5 ช่องว่างสูงสุด ขณะที่ capability อื่นห่างแค่ 1–2 ระดับ ธนาคารจึงรู้ว่าการลงทุนแอปหน้าบ้านใหม่จะช่วยน้อยกว่าการแก้ KYC platform ที่ช่วง "ยืนยันตัวตน"

**แก่น:** value stream แสดงการไหลของคุณค่าแบบครบวง ตั้งแต่ความต้องการแรกของ stakeholder จนถึงผลลัพธ์ที่มีคุณค่า และเชื่อม strategy → value stream → capability → บริการธุรกิจ → แอป → ข้อมูล → เทคโนโลยี ผู้เขียนเห็นว่า EA ไม่ใช่แค่อธิบายว่าองค์กรมีอะไร แต่ต้องเข้าใจว่าองค์กรสร้างคุณค่าอย่างไร และสถาปัตยกรรมช่วยให้คุณค่านั้นดีขึ้นได้อย่างไร

### 3 เรื่องที่ต้องจำ
1. **Value stream ไม่ใช่กระบวนการ และไม่ใช่ capability** — value stream: คุณค่าแบบครบวง มุมภายนอก (stakeholder) ถามว่า "คุณค่าไหลอย่างไร" · กระบวนการ: งานทำอย่างไร มุมภายใน · capability: องค์กรต้องทำอะไรได้ มุมเชิงกลยุทธ์ value stream ไม่ขึ้นกับโครงสร้างองค์กร มีสามประเภท: หันหาลูกค้า · ภายใน/ปฏิบัติการ · กฎระเบียบ/compliance ในฉาก: "เปิดบัญชี" คือ value stream · "ตรวจคำขอและอนุมัติ" คือกระบวนการ · "customer management" คือ capability
2. **ผูกแต่ละช่วงลงไปถึงระบบ** — ช่วง (discover, apply, verify, open, activate) ผูกกับ capability (product management, customer management, KYC management, account management, digital banking) บริการธุรกิจ และแอป (website/app, mobile app, KYC platform, core banking, digital channels) ในฉาก: ช่วง verify ผูกกับ KYC platform
3. **ประเมิน capability แล้วจัดลำดับการลงทุน** — แต่ละ capability ดูว่ารองรับ value stream ดีแค่ไหน ระดับปัจจุบัน เป้าหมาย และ gap แปดขั้นสร้าง value stream: ขอบเขตและ stakeholder → value stream หลัก → ช่วง → capability → ยืนยันกับธุรกิจ → ประเมินปัจจุบันและเป้า → หา gap → ผูกกับ initiative และ roadmap ในฉาก: KYC gap สูง จึงลงทุนก่อน

### เล่าต่อใน 1 นาที
"value stream คือการไล่ว่าคุณค่าไหลจากความต้องการของลูกค้าไปถึงผลลัพธ์อย่างไร มันต่างจากกระบวนการที่ดูว่างานทำอย่างไร และต่างจาก capability ที่ดูว่าองค์กรต้องทำอะไรได้ ตัวอย่างคือเปิดบัญชีผ่านแอป มีหกช่วง ค้นหา สมัคร ยืนยันตัวตน เปิดบัญชี เปิดใช้ ได้บัญชี แล้วผูกแต่ละช่วงกับ capability และระบบ พอประเมินพบว่า KYC อยู่ระดับ 2 จากเป้า 5 ห่างที่สุด ธนาคารจึงรู้ว่าควรลงทุนที่ KYC ก่อนทำแอปใหม่ EA จึงไม่ใช่แค่บอกว่ามีอะไร แต่บอกว่าคุณค่าเกิดและติดตรงไหน"

### ทำพรุ่งนี้
เลือกบริการลูกค้าหนึ่งตัว แบ่งเป็น 5–6 ช่วงจากมุมลูกค้า แล้วเขียน capability และระบบหลักใต้แต่ละช่วง

## เจาะลึก

### Value stream vs กระบวนการ vs capability (ตามภาพ)
| มุม | Value stream | Business process | Business capability |
|---|---|---|---|
| เน้น | คุณค่าลูกค้าครบวง | งานทำอย่างไร | องค์กรต้องทำอะไรได้ |
| มุมมอง | ภายนอก (stakeholder) | ภายใน (ปฏิบัติการ) | องค์กร (กลยุทธ์) |
| ขอบเขต | journey ครบวง | ชุดกิจกรรม | ความสามารถ |
| ตัวอย่างธนาคาร | Open bank account | Validate application, approve account | Customer management |

### Capability assessment (ตัวอย่างในภาพ)
| Capability | รองรับ value stream | ปัจจุบัน | เป้า | Gap |
|---|---|---|---|---|
| Product management | ดี | 3 | 4 | Medium |
| Customer management | ดี | 4 | 5 | Low |
| KYC management | ไม่ดี | 2 | 5 | High |
| Account management | ดี | 3 | 5 | Medium |
| Digital banking | พอใช้ | 3 | 5 | Medium |

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| EA is not only about describing what the enterprise has | ใช้ value stream เป็นตัวกรองว่า capability ไหนควรลงรายละเอียด ไม่ต้องทำครบทุกตัว (อนุมาน) |
| The goal is not architecture for the sake of architecture | วัดความสำเร็จของ EA ที่ผลลัพธ์ของ value stream เช่นอัตราเปิดบัญชีสำเร็จ (ความเห็น) |

### มุมวิพากษ์
- ตาราง gap ไม่ได้บอกว่า Medium/High คิดจากอะไร (gap 1 ระดับเป็น Medium แต่ gap 2 ก็ Medium) เกณฑ์ไม่สม่ำเสมอ
- ตารางในภาพมีคำพิมพ์ผิด "Wow is the work done?"
- ข้อดี: ตัวอย่างเดียวไล่ตั้งแต่นิยามจนถึงการประเมิน capability

### นำไปใช้
- **Business architect** · ตัดสินช่วงของ value stream และ capability ที่รองรับ · วัดจำนวน capability ที่ผูกกับช่วงได้ครบ
- **เจ้าของผลิตภัณฑ์เงินฝาก** · ตัดสินผลลัพธ์ที่ต้องได้ · วัดอัตราเปิดบัญชีสำเร็จแยกตามช่วง (ต้องวัดก่อน)
- **คณะกรรมการลงทุน IT** · ตัดสินลำดับการลงทุนจาก gap · วัดสัดส่วนงบที่ลงใน capability gap สูง

### คนฟังอาจถาม
1. Value stream ต่างจาก customer journey อย่างไร → journey เน้นประสบการณ์และอารมณ์ลูกค้า value stream เน้นการสร้างคุณค่าและผูกกับ capability
2. ต้องวาดกี่ value stream → เริ่มจากที่สำคัญต่อกลยุทธ์ 3–5 ตัว (ความเห็น)
3. Value stream แบบ compliance คืออะไร → เช่น ทำ KYC รายงานผู้กำกับ ตรวจสอบการฉ้อโกง ซึ่ง stakeholder คือผู้กำกับหรือองค์กรเอง

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Capability assessment | ประเมินระดับความพร้อมปัจจุบันและเป้าหมายของ capability เพื่อหา gap | ตรวจสุขภาพความสามารถ | จัดลำดับการลงทุน | KYC 2 → 5 | ให้คะแนนตามความรู้สึก ไม่มีเกณฑ์ |
| Customer-facing value stream | value stream ที่ stakeholder คือลูกค้าภายนอก | งานที่ลูกค้าเห็นผล | ผูกกับรายได้และประสบการณ์ลูกค้า | เปิดบัญชี ขอสินเชื่อ | วาดตามแผนกแทนมุมลูกค้า |
| Regulatory value stream | value stream ที่ส่งคุณค่าให้ผู้กำกับหรือการปฏิบัติตามกฎ | งานเพื่อให้ถูกเกณฑ์ | ลดความเสี่ยงค่าปรับและชื่อเสียง | รายงานผู้กำกับ | มองเป็นต้นทุนจนไม่ลงทุน |

[[glossary#Value stream]] · [[glossary#Value stream stage]] · [[glossary#Cross-mapping (value stream × capability)]] · [[glossary#Business capability]] · [[glossary#Regulatory value stream]]

## ทบทวนความจำ
1. Value stream คืออะไร → การไหลของคุณค่าจากความต้องการแรกของ stakeholder ถึงผลลัพธ์ที่มีคุณค่า
2. ต่างจากกระบวนการและ capability อย่างไร → value stream ดูคุณค่าครบวงจากภายนอก · กระบวนการดูว่างานทำอย่างไร · capability ดูว่าต้องทำอะไรได้
3. Value stream มีสามประเภทอะไร → หันหาลูกค้า · ภายใน/ปฏิบัติการ · กฎระเบียบ/compliance
4. ห่วงโซ่ที่ value stream เชื่อมคืออะไร → strategy → value stream → capability → บริการ → แอป → ข้อมูล → เทคโนโลยี
5. ในตัวอย่าง capability ไหน gap สูงสุด → KYC management (2 → 5)

## เชื่อมโยง
- [[2026-12-01-strategy-to-pilots-capabilities-value-streams]] — จากกลยุทธ์สู่ pilot ผ่าน value stream
- [[2026-12-13-togaf-adm-cycle]] — value stream ในเฟส B
- [[2026-12-13-bizbok-vs-togaf-for-business-analyst]] — BIZBOK
- [[2026-12-13-business-service-design-methodologies]] — ออกแบบบริการ
- [[2026-12-13-product-prioritization-techniques]] — จัดลำดับการลงทุนระดับ EA
- [[2026-12-13-five-common-ea-mistakes]] — เริ่มจากคุณค่า
- [[2026-12-16-21-end-to-end-business-processes]] — ความต่างของ value stream, process และ capability

## ภาคผนวก
### โครงสร้างภาพ
พื้นขาวอมฟ้า หัว "Value Stream in Enterprise Architecture" (ครึ่งหลังสีฟ้า) · สิบการ์ดมีวงกลมเลขน้ำเงิน: 1 What is (stakeholder → ลูกศร → valuable outcome) · 2 Key characteristics (เจ็ดข้อ) · 3 Types (สามกลุ่ม) · 4 ตารางเปรียบเทียบ · 5 Example: Open Bank Account (หกลูกศรไอคอน) · 6 Mapping (ตาราง stage × capability/service/app) · 7 How to build (แปดขั้น) · 8 Using value streams (strategy ถึง technology เจ็ดแถว) · 9 Capability assessment (ไฟเขียว/แดง/เหลือง) · 10 Benefits (เจ็ดข้อ)

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง |
|---|---|---|
| นิยาม value stream และการ cross-map กับ capability | ⚠️ แนวคิดมาตรฐาน (BIZBOK, TOGAF) ไม่ได้ค้นในรอบนี้ | [[glossary#Value stream]] |

## ถ้อยคำจากต้นฉบับ
- หัว: "Value Stream in Enterprise Architecture" · "From Customer Need to Business Value" · "A value stream describes how value flows from a stakeholder's initial need to the realization of a valuable outcome, connecting business strategy, capabilities, processes, services, applications, data and technology."
- 2 Key Characteristics: End-to-end view · Focused on stakeholder value · Cross-functional · Shows value creation stages · Independent of organizational structure · Used to identify improvement opportunities · Links strategy to execution
- 3 Types of Value Streams: Customer-facing (Open Bank Account · Make Payment · Obtain Loan · Manage Credit Card · Resolve Customer Issue) · Internal / Operational (Manage Supplier · Manage Employee · Manage Financial Reporting · Manage Technology Service) · Regulatory / Compliance (Perform KYC · Manage Regulatory Reporting · Respond to Regulatory Request · Investigate Fraud)
- 4 Value Stream vs. Process vs. Capability: Focus (Customer value end-to-end · How work is performed · What the organization must be able to do) · Perspective (External (stakeholder) · Internal (operational) · Organizational (strategic)) · Scope (End-to-end journey · Set of activities · Ability / capacity) · Question (What value flows? · "Wow is the work done?" · What must we be able to do?) · Example (Banking) (Open Bank Account · Validate application, Approve account · Customer Management)
- 5 Example: Open Bank Account Value Stream: 1 Discover (Customer explores account options) · 2 Apply (Customer submits application) · 3 Verify (Identity and document verification (KYC)) · 4 Open (Account creation and approval) · 5 Activate (Account activation and access setup) · 6 Value (Active bank account ready for use)
- 6 Mapping: Discover / Apply / Verify / Open / Activate × Key Capabilities (Product Management · Customer Management · KYC Management · Account Management · Digital Banking) · Business Services (Account Information · Application Submission · Identity Verification · Account Creation · Account Activation) · Applications (Website/App · Mobile App · KYC Platform · Core Banking · Digital Channels)
- 7 How to Build a Value Stream: Define the scope and key stakeholders · Identify major value streams · Define the value stream stages (from need to outcome) · Map supporting capabilities · Validate with business stakeholders · Assess current and target state · Identify gaps and improvement opportunities · Link to initiatives and roadmap
- 8 Using Value Streams in EA: Strategy (Strategic goals and objectives) · Value Streams (Where value is created) · Capabilities (What must we be able to do) · Business Services (What services do we provide) · Applications (Which systems support it) · Data (What data is used) · Technology (On what technology does it run)
- 9 Capability Assessment (Example): Product Management 3→4 Medium · Customer Management 4→5 Low · KYC Management 2→5 High · Account Management 3→5 Medium · Digital Banking 3→5 Medium
- 10 Benefits: Aligns business and IT with strategy · Focuses on customer and stakeholder value · Identifies end-to-end value creation · Helps prioritize investments · Reveals capability and technology gaps · Improves business transformation planning · Supports resilience and continuous value delivery
- คำพูดเด่นจากโพสต์: "EA is not only about describing what the enterprise has."
