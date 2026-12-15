---
title: Architecture Lifecycle Management — governance ไม่จบที่การอนุมัติ
source: Architecture Lifecycle Management (ALM) — infographic "Enterprise Architecture Practitioner Series" + post "Governance Doesn't End at Approval" — ผู้โพสต์ไม่ระบุ — LinkedIn
source_date: unknown
captured: 2026-11-12
type: infographic
tags: [#enterprise-architecture, #architecture-governance, #ARB, #lifecycle, #technical-debt]
related: [[2026-11-11-ea-stop-enforcing-start-influencing]], [[2026-11-11-eea-part20-capability-maturity-coherence]], [[2026-11-11-ai-enterprise-pilot-to-value-gap]], [[2026-11-11-integration-architecture-design-for-failure]], [[2026-11-11-ea-15-second-pitch-boardroom]], [[2026-11-12-ai-governance-raci-who-owns-ai]], [[2026-11-13-enterprise-app-modernization-blueprint]], [[2026-11-13-cio-10-questions-before-transformation]], [[2026-11-13-target-enterprise-architecture-layers]], [[2026-11-13-application-portfolio-assessment-7r]], [[2026-11-20-making-ea-happen-political-architecture]], [[2026-11-23-ea-vs-sa-direction-and-design]], [[2026-12-01-enterprise-agile-delivery-model]], [[2026-12-03-ea-value-realization-governance]], [[2026-12-08-architecting-artefact-to-capability]]
---

# Architecture Lifecycle Management — governance ไม่จบที่การอนุมัติ

<!-- ═══ ชั้น 1: สรุปหน้าเดียว (~40 บรรทัด) ═══ -->
## สรุปหน้าเดียว

**แก่นในประโยคเดียว:** architecture ไม่ใช่แผนภาพที่อนุมัติครั้งเดียวแล้วจบ แต่เป็นสินทรัพย์ที่มีวงจรชีวิต ตั้งแต่ร่าง อนุมัติ สร้างจริง เฝ้าดู จนถึงปลดระวาง และต้องถามอยู่เสมอว่ายังสร้างคุณค่าให้ธุรกิจอย่างปลอดภัย คุ้มค่า และยั่งยืนอยู่ไหม

**ภาพเปรียบ:** รถยนต์ในไทยมีทะเบียน มีเจ้าของในเล่ม ต้องผ่านการตรวจก่อนออกถนน ต้องต่อภาษีทุกปี และรถเก่าต้องตรวจสภาพ วันที่เลิกใช้ก็ต้องแจ้งจำหน่ายทะเบียน ไม่อย่างนั้นภาษีและความรับผิดยังผูกกับเจ้าของเดิม architecture ก็เหมือนกัน การได้ป้ายทะเบียน (อนุมัติ) เป็นแค่จุดเริ่ม (ภาพเปรียบ ใช้อธิบายกลไก)

**จำ 3 ข้อ**
1. **5 ขั้น และทุกขั้นมีประตู** — Draft (ออกแบบครบ พร้อมรีวิว) → Approved (มีบันทึกการอนุมัติ) → Implemented (สร้างตรงแบบและมีหลักฐาน) → Monitored (ยังเหมาะกับงาน) → Retired (ย้ายผู้ใช้ เก็บบันทึก ปิดจริง) และวงจรไม่ได้เป็นเส้นตรง incident, กฎหมายใหม่ หรือค่าใช้จ่ายผิดปกติ ดึงกลับไปออกแบบใหม่ได้
2. **วัดผลลัพธ์ ไม่ใช่จำนวนประชุม** — เวลาอนุมัติ, ความตรงแบบ, อายุของข้อยกเว้น, SLO, technical debt, การปลดระวางที่ทำได้และเงินที่ประหยัดได้ แต่ละเรื่องมีเจ้าของชัด
3. **ทุก architecture มีทะเบียน** — ID, สถานะ, เจ้าของ, version, บันทึกการอนุมัติ, แผนที่ dependency, วันรีวิวครั้งถัดไป, เกณฑ์ปลดระวาง แล้วตั้งให้ระบบเตือนและตรวจ policy อัตโนมัติ

**คำช่วยจำ:** "ทุกขั้นมีประตู · วัดผลไม่วัดประชุม · ทุก architecture มีทะเบียน"

**ภาพรวมเป็นขั้นตอน:** Business strategy → Draft → ARB (ต้องแก้? กลับไป Draft) → Approved → Implementation & conformance → Operational monitoring → Lifecycle assessment (ปรับปรุง / ไปต่อ / หมดอายุ) → Retirement & archival → Lessons learned → อัปเดต repository

**Think on Your Feet (60–90 วินาที)** — โครง: Past → Present → Future (Clock)
> **เมื่อก่อน** architecture governance หมายถึงการเอาแบบเข้าที่ประชุม review board ผ่านแล้วถือว่าจบ หลังจากนั้นไม่มีใครรู้ว่าระบบที่สร้างจริงตรงกับแบบไหม
> **ตอนนี้** ระบบเปลี่ยนเร็ว มีทั้ง cloud, security, กฎหมาย และค่าใช้จ่ายที่ขยับตลอด แนวคิด lifecycle จึงมองว่า architecture มีห้าขั้น คือร่าง อนุมัติ สร้างจริง เฝ้าดู และปลดระวาง ทุกขั้นมีประตูและหลักฐาน และวัดผลจากสิ่งที่เกิดจริง เช่น ความตรงแบบ SLO และ technical debt ไม่ใช่นับจำนวนครั้งที่ประชุม
> **ต่อไป** คำถามจะเปลี่ยนจาก "แบบนี้ผ่านอนุมัติหรือยัง" เป็น "แบบนี้ยังสร้างคุณค่าอยู่ไหม" จุดเริ่มง่ายมาก คือให้ทุก architecture มีทะเบียน มีเจ้าของ และมีวันรีวิวครั้งถัดไป

**ทำพรุ่งนี้ได้เลย:** เลือกระบบสำคัญ 5 ระบบ แล้วตอบให้ครบ 8 ช่อง: ID · สถานะ · เจ้าของ · version · บันทึกการอนุมัติ · dependency · วันรีวิวถัดไป · เกณฑ์ปลดระวาง ช่องไหนว่าง คือจุดที่ governance ขาด

**⚠️ ข้อควรระวัง:** ตัวเลข KPI ในภาพ (อนุมัติ ≤ 10 วันทำการ, ตรงแบบ ≥ 95%, ลด technical debt ≥ 15% ต่อปี) เป็น**ตัวอย่าง**ที่ภาพเองบอกให้ปรับตามความเสี่ยง ขนาด และความพร้อมขององค์กร อย่าเอาไปใช้เป็นเป้าตรง ๆ · ตัวย่อ ALM ในวงการ IT มักหมายถึง Application Lifecycle Management ควรพูดชื่อเต็มเพื่อไม่ให้สับสน

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## คำถามที่เรื่องนี้ตอบ และทำไมสำคัญตอนนี้
- **คำถาม:** จะทำให้ architecture governance ยังมีความหมายหลังจากอนุมัติได้อย่างไร ตั้งแต่สร้างจริงไปจนถึงปลดระวาง
- **ทำไมสำคัญตอนนี้:** องค์กรไทยหลายแห่งมีระบบเก่าที่ไม่มีใครกล้าปิด มีแบบที่อนุมัติแล้วแต่สร้างไม่ตรง และกำลังเจอเส้นตายแบบ SAP ECC ที่หมด mainstream maintenance ปลายปี 2027 การไม่มีทะเบียนและเกณฑ์ปลดระวาง ทำให้วางแผนย้ายระบบได้ยาก (ความเห็น)

## ต้นฉบับพูดว่า vs ตีความ
| ต้นฉบับพูดว่า | เราตีความว่า |
|---|---|
| architecture เป็นสินทรัพย์ที่มีชีวิต ไม่ใช่แผนภาพหรือการอนุมัติครั้งเดียว | ต้องดูแลเหมือนสินทรัพย์ มีทะเบียน เจ้าของ ค่าดูแล และวันหมดอายุ |
| Draft ต้องมี NFR, assumption, dependency, risk และ ADR | ADR คือหลักฐานว่าทำไมเลือกแบบนี้ ช่วยตอนรีวิวรอบถัดไป |
| ARB บันทึกการตัดสิน ข้อยกเว้น เงื่อนไข และเจ้าของ | ข้อยกเว้นต้องมีวันหมดอายุ ไม่อย่างนั้นจะกลายเป็นมาตรฐานเงา |
| Implemented ต้องตามรอยจากแบบถึง deployment, policy check ใน CI/CD | ตรวจความตรงแบบด้วยระบบอัตโนมัติ แทนการประชุมตรวจ |
| Monitored เชื่อม observability, CMDB, ITSM, FinOps กับผลลัพธ์ | สัญญาณการใช้งานจริงคือสิ่งที่บอกว่าต้องออกแบบใหม่หรือปลดระวาง |
| Retired: ย้ายผู้ใช้ เก็บบันทึก ถอนสิทธิ์ ยืนยันว่าปิดจริง | ขั้นที่องค์กรทำน้อยที่สุด และเป็นที่มาของต้นทุนแฝงและช่องโหว่ security |
| คำถามจริงไม่ใช่ "อนุมัติหรือยัง" แต่ "ยังสร้างคุณค่าอยู่ไหม" | ย้ายตัวชี้วัดจากกิจกรรมของทีม EA ไปเป็นผลต่อธุรกิจ |

## หลักการสำคัญ
1. **governance ต่อเนื่องตลอดชีวิตของระบบ** — การอนุมัติเป็นแค่ประตูหนึ่ง
2. **ทุกประตูต้องมีหลักฐาน** — ผ่านด้วยหลักฐาน ไม่ใช่ด้วยความรู้สึก
3. **วงจรย้อนกลับได้** — incident, กฎหมาย และค่าใช้จ่าย ดึงกลับไปออกแบบใหม่
4. **วัดผลลัพธ์** — lead time, conformance, SLO, debt และเงินที่ประหยัดได้ ไม่ใช่จำนวนรีวิว
5. **ทุกขั้นมีเจ้าของ** — EA, SA, ARB, security, engineering, SRE และเจ้าของ repository รับผิดชอบคนละส่วน
6. **ปลดระวางอย่างตั้งใจ** — มีเกณฑ์ตั้งแต่วันแรก และบทเรียนต้องกลับไปที่แบบรุ่นถัดไป

## เฟรมเวิร์ก
**5 ขั้นและประตูผ่าน**
| ขั้น | ทำอะไร | ประตู (Exit / Gate) |
|---|---|---|
| 1 Draft | requirement, ทางเลือก, NFR, dependency, risk, ADR | ออกแบบครบ พร้อมรีวิว |
| 2 Approved | ARB รีวิว security, resilience, interoperability, cost, standards | มีบันทึกการอนุมัติและเงื่อนไข |
| 3 Implemented | สร้าง ทดสอบ deploy ตรวจความตรงแบบ บันทึกส่วนที่เบี่ยง | หลักฐานการสร้าง + operational acceptance |
| 4 Monitored | KPI, technical debt, security, cost, performance, compliance | รีวิวตามรอบ และแก้ไขเมื่อจำเป็น |
| 5 Retired | ปลด artifact, platform, dependency ย้ายผู้ใช้ ถอนสิทธิ์ | ยืนยันการย้าย การเก็บบันทึก และการปิด |

**ใครรับผิดชอบอะไร (RACI ระดับสูง จากภาพ)**
| บทบาท | รับผิดชอบ |
|---|---|
| Enterprise Architect | หลักการ roadmap และความสอดคล้องของ portfolio |
| Solution Architect | ความถูกต้องของแบบ ความตรงแบบตอนสร้าง และอัปเดตสถานะ |
| ARB | อนุมัติ ข้อยกเว้น และการเปลี่ยนแปลงใหญ่ |
| Security Architect | security control และการตรวจตามกฎหมาย |
| Platform / Engineering | หลักฐานการสร้างและการดูแลทางเทคนิค |
| SRE / CloudOps | สุขภาพระบบ ความเสถียร capacity และต้นทุน |
| Architecture Repository Owner | version, traceability และบันทึกการปลดระวาง |

**Maturity roadmap (จากภาพ)**
- วันที่ 1–30: กำหนดนโยบาย lifecycle, metadata และประตูอนุมัติ
- วันที่ 31–60: เชื่อม repository, workflow การรีวิว และเจ้าของ
- วันที่ 61–90: ตรวจ compliance, dashboard และการประเมินซ้ำแบบอัตโนมัติ
- หลัง 90 วัน: เชื่อม lifecycle governance กับ ITSM, CMDB, CI/CD และการจัดการวงจรชีวิตเทคโนโลยี

## วิเคราะห์ 5 มุม
### Business
- ระบบที่ไม่ได้ปลดระวางคือค่า license ค่า infra และความเสี่ยงที่จ่ายทุกเดือน
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: มีตัวเลขเงินที่ประหยัดได้จากการปลดระวางให้ผู้บริหารเห็น

### Process
- รีวิวตามรอบแทนรีวิวครั้งเดียว และให้ incident หรือกฎหมายใหม่เป็นตัวกระตุ้นการรีวิว
- ข้อยกเว้นทุกข้อมีเจ้าของและวันหมดอายุ
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: ข้อยกเว้นค้างนานลดลง และรู้ว่าระบบไหนถึงเวลาต้องตัดสินใจ

### People
- ARB ต้องเปลี่ยนจากด่านตรวจเป็นผู้ช่วยตัดสินใจ ไม่อย่างนั้นทีมจะเลี่ยง
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: ทีมเอาแบบมาปรึกษาเร็วขึ้น แทนรอจนใกล้ go-live

### Technology
- policy check ใน CI/CD, การเชื่อม CMDB/ITSM และ FinOps ทำให้ตรวจได้ต่อเนื่องโดยไม่ต้องประชุม
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: เห็นความต่างระหว่างแบบกับของจริงเร็วขึ้น

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Architecture Lifecycle Management | การบริหาร architecture ตั้งแต่ร่างจนปลดระวาง โดยมีประตูและหลักฐานทุกขั้น | ทะเบียนรถ ตรวจสภาพ ต่อภาษี แจ้งจำหน่าย | ทำให้รู้ว่าระบบไหนยังคุ้ม ระบบไหนควรปิด | ทะเบียน architecture พร้อมสถานะและวันรีวิว | สับสนกับ Application Lifecycle Management (ALM) |
| Architecture Review Board (ARB) | คณะที่รีวิวและอนุมัติแบบ ข้อยกเว้น และการเปลี่ยนแปลงใหญ่ | กรรมการตรวจแบบก่อนสร้าง | คุมความเสี่ยงและความสอดคล้องขององค์กร | ARB รีวิวระบบ payment ใหม่ | กลายเป็นคอขวดหรือพิธีกรรม |
| Architecture Decision Record (ADR) | บันทึกสั้น ๆ ของการตัดสินใจสำคัญ: บริบท การตัดสิน ผลที่ตามมา (Nygard, 2011) | สมุดบันทึกว่าทำไมเลือกทางนี้ | คนรุ่นถัดไปไม่ต้องเดาเหตุผล | "เลือก event-driven เพราะ…" | เขียนแล้วไม่มีใครอ่านหรืออัปเดตสถานะ |
| NFR (Non-functional requirement) | ข้อกำหนดด้านคุณภาพ เช่น performance, security, availability | ไม่ใช่ "ทำอะไร" แต่ "ต้องดีแค่ไหน" | กำหนดต้นทุนและความเสี่ยงของระบบ | ตอบภายใน 2 วินาทีที่ 1,000 ผู้ใช้พร้อมกัน | ไม่มีตัวเลข จึงวัดไม่ได้ |
| Conformance / Dispensation | การตรวจว่าของจริงตรงกับแบบ / การอนุญาตให้เบี่ยงจากมาตรฐานแบบมีเงื่อนไขและมีเวลา | ใบอนุญาตก่อสร้างชั่วคราวที่มีวันหมดอายุ | รู้ว่าเบี่ยงตรงไหน และเบี่ยงได้ถึงเมื่อไหร่ | ใช้ฐานข้อมูลนอกมาตรฐาน 6 เดือนระหว่างย้าย | ข้อยกเว้นไม่มีวันหมดอายุ |
| Architecture repository | ที่เก็บกลางของ architecture พร้อม ID เจ้าของ version สถานะ และ dependency | เล่มทะเบียนกลางของทุกระบบ | ตอบได้ว่ามีอะไร ใครดูแล พึ่งพาอะไร | LeanIX, Ardoq, Bizzdesign หรือ portal ภายใน | ข้อมูลไม่อัปเดตจนไม่มีใครเชื่อ |
| CMDB / ITSM | ฐานข้อมูลรายการ IT และความสัมพันธ์ / ระบบบริหารงานบริการ IT (incident, change) | ทะเบียนครุภัณฑ์ + ระบบแจ้งซ่อม | สัญญาณจากการใช้งานจริงกลับมาที่ architecture | incident ซ้ำ ๆ กระตุ้นการออกแบบใหม่ | แยกจาก architecture repository จนข้อมูลไม่ตรงกัน |
| SLO / FinOps | เป้าระดับบริการที่วัดได้ / การบริหารค่าใช้จ่าย cloud ร่วมกันระหว่าง tech กับการเงิน | สัญญาว่าจะดีแค่ไหน + ดูบิลค่าไฟรายเดือน | รู้ว่าระบบยังเหมาะกับงานและคุ้มค่าไหม | availability 99.9%, ค่า cloud ต่อธุรกรรม | ตั้ง SLO แต่ไม่มีใครดูเมื่อหลุด |

คำที่มีแล้ว: [[glossary#Gate review]] — ประตูในแต่ละขั้นคือ gate review ที่ต้องไม่กลายเป็นด่านตรวจ · [[glossary#Governance as a Service / Shift-left]] — policy check ใน CI/CD คือ shift-left ของขั้น Implemented · [[glossary#Technical debt]] — เป็น KPI ในขั้น Monitored · [[glossary#Stage-gate]] — แนวคิดเดียวกับ stage-gate ของโครงการ AI · [[glossary#Enterprise Architect vs Solution Architect]] — RACI ในภาพแบ่งบทบาทสองตำแหน่งนี้ชัด · [[glossary#KPI evidence]]

## ต้องใช้ AI ร่วมด้วยไหม
- **คำตอบสั้น:** ไม่จำเป็น แต่ช่วยลดงานเอกสารและการตรวจซ้ำได้มาก การตัดสินยังเป็นของคน (ความเห็น)

| งาน | AI ช่วยได้ไหม | เงื่อนไข |
|---|---|---|
| ร่าง ADR และสรุปการตัดสินใจจากบันทึกประชุม | ช่วยได้ | เจ้าของแบบตรวจก่อนบันทึก |
| เทียบ infrastructure-as-code กับแบบที่อนุมัติ หาส่วนที่เบี่ยง | ช่วยได้ | ต้องมีแบบและ policy ที่อ่านได้ด้วยเครื่อง |
| เตือนรีวิวที่เลยกำหนดและข้อยกเว้นที่ใกล้หมดอายุ | โปรแกรมปกติก็พอ | ใช้ข้อมูลจาก repository |
| ตัดสินว่าจะปลดระวางระบบไหน | ไม่ควร | เป็นการตัดสินใจทางธุรกิจที่ต้องมีเจ้าของ |

- **สัญญาณว่าใช้ผิดทาง:** ให้ AI "อนุมัติ" แบบแทน ARB, ใช้ AI สร้างเอกสารปริมาณมากที่ไม่มีใครอ่าน

## มุมวิพากษ์
- **เสี่ยงกลายเป็นระบบราชการ:** 5 ประตู + ARB + RACI 7 บทบาท ถ้าทำแบบเอกสารล้วน จะกลับไปเป็น "EA ตำรวจ" ที่ทีมพยายามเลี่ยง ([[2026-11-11-ea-stop-enforcing-start-influencing]]) ทางแก้คือให้ประตูส่วนใหญ่ตรวจอัตโนมัติ และให้ ARB ดูเฉพาะการตัดสินใจใหญ่
- **ขั้น Retired ยากที่สุดแต่ภาพให้น้ำหนักเท่าขั้นอื่น:** การปลดระวางต้องมีงบ เจ้าของ และแรงจูงใจ ซึ่งภาพไม่ได้พูดถึง
- **KPI บางตัวไม่สมจริง:** "artifact มีเจ้าของปัจจุบัน 100%" ทำได้ยากในองค์กรที่คนย้ายบ่อย ภาพเองบอกว่าเป็นตัวอย่าง
- **ไม่ได้พูดถึงต้นทุนของ governance เอง:** repository ที่ไม่มีคนดูแลจะล้าสมัยเร็ว
- **ข้อดี:** ย้ายคำถามจาก "อนุมัติหรือยัง" เป็น "ยังสร้างคุณค่าอยู่ไหม" และให้จุดเริ่มที่ทำได้จริง (ทะเบียน 8 ช่อง)

## นำไปใช้
### จากหลักการสู่การปฏิบัติ
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง | ตัวชี้วัด (baseline) |
|---|---|---|---|
| ตั้งทะเบียน architecture 8 ช่องสำหรับระบบสำคัญ | หัวหน้า EA + repository owner | กรอกครั้งเดียวแล้วทิ้ง · ไม่ทำ = ไม่รู้ว่ามีอะไรและใครดูแล | % ระบบสำคัญที่มีข้อมูลครบ (ต้องวัด baseline ก่อน) |
| ให้ข้อยกเว้นทุกข้อมีวันหมดอายุ | ARB | ต้องตามต่ออายุ · ไม่ทำ = ข้อยกเว้นกลายเป็นมาตรฐานเงา | จำนวนและอายุเฉลี่ยของข้อยกเว้นที่ค้าง |
| ใส่ policy check ใน CI/CD แทนประชุมตรวจ | หัวหน้า platform + EA | กฎผิดบล็อกงาน · ไม่ทำ = รู้ว่าไม่ตรงแบบตอนเกิดปัญหา | % deployment ที่ผ่าน policy check |
| กำหนดเกณฑ์ปลดระวางและแผนสำหรับระบบใกล้หมดอายุ | เจ้าของระบบ + CIO | ต้องใช้งบย้าย · ไม่ทำ = จ่ายค่าดูแลแพงหรือเสี่ยง security | ระบบที่ปลดได้ตามแผน และเงินที่ประหยัดได้ |

- **ตัวอย่างในบริบทของเรา (ตัวอย่างประกอบ):** ผู้ผลิตรายใหญ่ในไทยใช้ SAP ECC มี interface ต่อออกไปหลายสิบเส้น มี middleware รุ่นเก่า และมีรายงาน custom ที่ไม่มีใครรู้ว่ายังใช้อยู่ไหม เมื่อ ECC ใกล้หมด mainstream maintenance (สิ้นปี 2027) ถ้ามีทะเบียนที่บอก dependency และเจ้าของ ก็จะรู้ว่าต้องย้ายอะไร และปิดอะไรได้เลย แต่ถ้าไม่มี โครงการย้ายต้องเริ่มจากการไล่สำรวจใหม่ทั้งหมด

**คำถามสำหรับที่ประชุม (รีวิว EA governance ของลูกค้า)**
1. ระบบที่อนุมัติแล้วปีที่แล้ว มีกี่ระบบที่เราตรวจว่าสร้างตรงแบบ
2. มีข้อยกเว้นค้างอยู่กี่ข้อ และข้อที่เก่าที่สุดค้างมานานแค่ไหน
3. ปีที่แล้วปลดระวางระบบไปกี่ระบบ และประหยัดได้เท่าไหร่
4. ใช้เวลาเฉลี่ยกี่วันจากส่งแบบถึงได้คำตอบจาก ARB

## เล่าต่อ
**คำถามที่คนฟังอาจถาม + แนวตอบ**
- ถาม (เข้าใจ): ทำไมต้องมีขั้น Monitored ในเมื่อ ops ดูอยู่แล้ว → ตอบ: ops ดูว่าระบบทำงานไหม แต่ขั้นนี้ถามว่าแบบนี้ยังเหมาะกับธุรกิจ ต้นทุน และความเสี่ยงไหม แล้วตัดสินว่าจะปรับหรือปลด
- ถาม (ท้าทาย): จะไม่ทำให้ทุกอย่างช้าลงเหรอ → ตอบ: ถ้าทำด้วยการประชุมจะช้าจริง จึงต้องให้ประตูส่วนใหญ่ตรวจอัตโนมัติ และวัดเวลาอนุมัติเป็น KPI ที่ต้องลดลง
- ถาม (ท้าทาย): ใครจะยอมจ่ายเงินปลดระวางระบบ → ตอบ: ต้องแสดงต้นทุนที่จ่ายอยู่ทุกเดือนและความเสี่ยงของการไม่ปิด แล้วให้เงินที่ประหยัดได้เป็น KPI ของโครงการ
- ถาม (เริ่มยังไง): ไม่มีเครื่องมือ EA เริ่มได้ไหม → ตอบ: ได้ เริ่มจากตาราง 8 ช่องสำหรับระบบสำคัญไม่กี่ระบบ และตั้งวันรีวิวถัดไป ค่อยย้ายไปเครื่องมือเมื่อข้อมูลเริ่มมีค่า

## ทบทวนความจำ
ทบทวนวันที่ 1, 3, 7, 30 — ปิดคำตอบแล้วลองตอบเอง (คำถามชุดนี้ถูกคัดลอกไปที่ [[review]] ด้วย)
1. ถาม: 5 ขั้นของ architecture lifecycle → ตอบ: Draft → Approved → Implemented → Monitored → Retired
2. ถาม: อะไรดึงวงจรกลับไปออกแบบใหม่ → ตอบ: security incident, กฎหมายใหม่ที่ต้องอนุมัติซ้ำ, ค่าใช้จ่ายผิดปกติ และบทเรียนจากการปลดระวาง
3. ถาม: ทะเบียน architecture ต้องมีอะไรบ้าง → ตอบ: ID, สถานะ, เจ้าของ, version, บันทึกการอนุมัติ, dependency, วันรีวิวถัดไป, เกณฑ์ปลดระวาง
4. ถาม: KPI ควรวัดอะไร → ตอบ: เวลาอนุมัติ, ความตรงแบบ, อายุข้อยกเว้น, SLO, technical debt, การปลดระวางและเงินที่ประหยัดได้ — ไม่ใช่จำนวนประชุม
5. ถาม: คำถามหลักของ governance เปลี่ยนจากอะไรเป็นอะไร → ตอบ: จาก "อนุมัติหรือยัง" เป็น "ยังสร้างคุณค่าทางธุรกิจอยู่ไหม อย่างปลอดภัย คุ้มค่า และยั่งยืน"

## เชื่อมโยง
- [[2026-11-11-ea-stop-enforcing-start-influencing]] — ความตึงที่ต้องจัดการ: lifecycle ต้องมีประตู แต่ประตูต้องเป็นบริการและตรวจอัตโนมัติ ไม่ใช่ด่านตรวจ
- [[2026-11-11-eea-part20-capability-maturity-coherence]] — ขั้น Monitored คือที่ที่ KPI evidence และ maturity ถูกวัดจริง
- [[2026-11-11-ai-enterprise-pilot-to-value-gap]] — use case AI ก็ต้องมีวงจรเดียวกัน: stage-gate, วัดผล และปลดเมื่อไม่คุ้ม ไม่ใช่ปล่อย pilot ค้าง
- [[2026-11-11-integration-architecture-design-for-failure]] — observability ของ integration คือแหล่งสัญญาณของขั้น Monitored
- [[2026-11-11-ea-15-second-pitch-boardroom]] — "เงินที่ประหยัดได้จากการปลดระวาง" คือภาษาที่บอร์ดเข้าใจ
- **[[2026-11-12-ai-governance-raci-who-owns-ai]]:** AI governance ใช้ RACI กับวงจรชีวิตแบบเดียวกัน: governance ไม่จบที่การอนุมัติ
- **[[2026-11-13-enterprise-app-modernization-blueprint]]:** 7R คือคำตัดสินในวงจรชีวิตแอป ทะเบียนนี้คือที่เก็บคำตัดสิน
- **[[2026-11-13-cio-10-questions-before-transformation]]:** 10 คำถามใช้เป็นเกณฑ์ stage-gate ก่อนอนุมัติ และนัดวัดผล 90/180/365 วันในขั้น Monitored
- **[[2026-11-13-target-enterprise-architecture-layers]]:** target architecture 7 ชั้นต้องมี current state, gap และ transition เพื่อเข้าวงจรนี้
- **[[2026-11-13-application-portfolio-assessment-7r]]:** คำตัดสิน 7R ต่อแอปเก็บในทะเบียน และแอป retire เข้าขั้น Retired
- [[2026-11-20-making-ea-happen-political-architecture]] — governance ไม่จบที่อนุมัติ ตรงกับ "approval เป็นสถานะกลางทาง"
- [[2026-11-23-ea-vs-sa-direction-and-design]] — ข้อยกเว้นพร้อมวันหมดอายุคือ dispensation ในวงจร governance และ RACI ของ EA/SA
- [[2026-12-01-enterprise-agile-delivery-model]] — Arch. Review Board และ Solution Architecture อยู่ในวงจรเดียวกัน
- [[2026-12-03-ea-value-realization-governance]] — governance ไม่จบที่อนุมัติ ตรงกับขั้น Realize และ Monitored
- [[2026-12-08-architecting-artefact-to-capability]] — การดูแล artefact ตลอดวงจร ไม่ใช่ทำครั้งเดียว

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->
## ภาคผนวก
### ข้อความจากภาพ
**แหล่งภาพ:** "Enterprise Architecture Practitioner Series" (มุมขวาบน) ไม่มีชื่อผู้สร้าง

**ชื่อเรื่อง:** Architecture Lifecycle Management (ALM)
**คำโปรย:** Draft → Approved → Implemented → Monitored → Retired

**What is it?** (เรียบเรียง) แนวทาง EA governance ที่บริหาร artifact การตัดสินใจ มาตรฐาน reference architecture และ solution design ตั้งแต่สร้างจนปลดระวางอย่างมีการควบคุม
**Objective:** (เรียบเรียง) ให้ architecture สอดคล้องกับธุรกิจ ทันสมัยทางเทคนิค ถูกกฎ วัดผลได้ และดูแลได้ตลอดอายุการใช้งาน

#### 1. Five-stage Architecture Lifecycle
1. **Draft** — Define requirements, options, NFRs, dependencies and risks. **Exit:** Design complete and review-ready.
2. **Approved** — ARB review, security assessment and standards alignment. **Exit:** Formal approval and recorded decisions.
3. **Implemented** — Build, integrate, test, deploy and validate conformance. **Exit:** Implementation evidence and operational acceptance.
4. **Monitored** — Measure KPIs, technical debt, security, cost, performance and compliance. **Exit:** Periodic review and corrective actions.
5. **Retired** — Decommission obsolete artifacts, platforms and dependencies. **Exit:** Verified migration, archival and closure.
- เส้นประวนกลับ: Continuous feedback drives new drafts and architecture evolution.

#### 2. Enterprise Architecture Governance Model (flowchart)
Business Strategy & Requirements → Draft Architecture → ◇ Architecture Review Board (ARB) — [Changes required → กลับ Draft] / Approved → Implementation & Conformance → Operational Monitoring → ◇ Lifecycle Assessment — [Optimize / Revise → กลับ] / [Continue → Operational Monitoring] / End of life → Retirement & Archival → Lessons Learned & Repository Update

#### 3. Governance Responsibilities (RACI — High Level)
(ดูตารางในส่วนเฟรมเวิร์ก — 7 บทบาทครบ)

#### 4. Lifecycle KPIs (Illustrative Targets)
| KPI | Target |
|---|---|
| Architecture approval lead time | ≤ 10 working days |
| Implementation conformance | ≥ 95% |
| Architecture review compliance | 100% of in-scope designs |
| Architecture artifacts with current owners | 100% |
| Overdue architecture reviews | < 5% |
| Technical debt reduction | ≥ 15% annually |
| Retirement completion against plan | ≥ 95% |
- หมายเหตุท้ายตาราง: Targets are examples and should be calibrated to enterprise risk, scale and maturity.

#### 5. Architecture Repository Integration
Use a centralized repository (e.g., LeanIX, Ardoq, Bizzdesign or an enterprise-managed portal) to maintain: Unique ID, owner and version · Lifecycle status (draft, approved, implemented, etc.) · Approval evidence and decisions · Dependencies and risk classification · Review date and retirement record

#### 6. Recommended Maturity Roadmap
Days 1–30: Define lifecycle policies, metadata and approval gates · Days 31–60: Establish repository integration, review workflows and ownership · Days 61–90: Automate compliance checks, dashboards and periodic reassessments · Beyond 90 days: Integrate lifecycle governance with ITSM, CMDB, CI/CD and technology lifecycle management

**Key Principle:** (เรียบเรียง) governance ไม่ควรจบที่การอนุมัติ architecture สร้างคุณค่าต่อเนื่องได้ก็ต่อเมื่อการสร้างจริง ประสิทธิภาพการใช้งาน การพัฒนา และการปลดระวาง ถูกบริหารอย่างจริงจัง

**การจัดกลุ่มในภาพ:**
| สี/ตำแหน่ง | กลุ่ม | ความหมาย |
|---|---|---|
| ลูกศร 5 สี (เทา → น้ำเงิน → ฟ้า → เขียว → ส้ม) | ขั้น lifecycle | จากร่างถึงปลด |
| เพชรม่วง (ARB, Lifecycle Assessment) | จุดตัดสินใจ | ประตูที่ย้อนกลับได้ |
| กล่องเหลือง (Changes required, Optimize/Revise) | ทางย้อนกลับ | วงจรไม่เป็นเส้นตรง |
| แถบน้ำเงินเข้มล่าง | Key principle | ข้อสรุป |

### โครงสร้างภาพ
- **ประเภทโครง:** ขั้นตอน (lifecycle) + flowchart การตัดสินใจ + ตารางบทบาท / KPI / เครื่องมือ / roadmap
- **ความสัมพันธ์:** ส่วนที่ 1 คือ "อะไร" ส่วนที่ 2 คือ "ไหลยังไง" ส่วนที่ 3–6 คือ "ใคร วัดอะไร เก็บที่ไหน เริ่มยังไง"
- **ลำดับการอ่าน:** What/Objective → 1 → 2 → 3 → 4 → 5 → 6 → Key principle
- **ข้อความสำคัญ:** Key principle ด้านล่าง "governance should not end at approval"

**สิ่งที่ภาพเพิ่มจากข้อความ:** flowchart ที่แสดงจุดย้อนกลับชัดเจน (Changes required, Optimize/Revise, Continue), ตัวเลข KPI ตัวอย่าง, ชื่อเครื่องมือ repository และ roadmap 90 วัน ส่วนโพสต์เพิ่มสิ่งที่ภาพไม่มี เช่น ADR, CI/CD policy check, FinOps และตัวกระตุ้นการปลดระวาง

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| ADR เป็นวิธีบันทึกการตัดสินใจทาง architecture | ✅ ยืนยัน — Michael Nygard เสนอปี 2011 รูปแบบ Context / Decision / Status / Consequences | แหล่งรอง: [Martin Fowler — ADR](https://www.martinfowler.com/bliki/ArchitectureDecisionRecord.html), [arc42 FAQ](https://faq.arc42.org/questions/C-9-3/) |
| Architecture Board อนุมัติแบบ ข้อยกเว้น และตรวจความตรงแบบ | ✅ ยืนยัน — TOGAF มี Architecture Board, Architecture Compliance และ dispensation | ต้นทาง: [The Open Group — TOGAF EA capability & governance](https://pubs.opengroup.org/togaf-standard/ea-capability-and-governance/index.html), [TOGAF 8 — Architecture Board](https://pubs.opengroup.org/architecture/togaf8-doc/arch/chap23.html) |
| KPI targets ในภาพ | เป็นตัวอย่างตามที่ภาพระบุเอง ไม่ใช่มาตรฐาน | ภาพต้นฉบับ |
| LeanIX, Ardoq, Bizzdesign เป็นเครื่องมือ EA repository | ⚠️ ยังไม่ได้ตรวจในรอบนี้ (เป็นที่รู้จักทั่วไป) | — |
| (ตัวอย่างในโน้ต) SAP ECC 6.0 หมด mainstream maintenance สิ้นปี 2027, extended ถึงสิ้นปี 2030 | ✅ ยืนยันจากหลายแหล่ง (เงื่อนไขขึ้นกับ enhancement package และสัญญา) | สื่อ: [The Register](https://www.theregister.com/2025/02/12/gartner_sap_maintenance_2030/), [SAPinsider](https://sapinsider.org/blogs/sap-support-deadlines-2027-2030-2033/) |

### แหล่งอ้างอิง
- โพสต์ LinkedIn "Architecture Lifecycle Management: Governance Doesn't End at Approval" + infographic (ผู้โพสต์ไม่ระบุในข้อความที่วาง)
- Michael Nygard, Documenting Architecture Decisions (2011) — ผ่าน Martin Fowler และ arc42
- The Open Group — TOGAF Standard, EA Capability and Governance
