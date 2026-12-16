---
title: Architecture governance ที่ใช้ตัดสินใจได้ — จากความรู้ในหัวคน สู่แผนที่ที่ถามได้ (TOGAF ADM + stage boundary)
source: (1) ภาพ TOGAF ADM ซ้อนด้วยวงจรบริหารโครงการแบบ stage (Planning / Execute, Monitor, Control / Ending a Stage) — ผู้ทำภาพไม่ระบุ · ADM เป็นของ The Open Group (2) โพสต์ LinkedIn "Your New Hire's First 90-Day Output Is a Map of How Your Business Works…" — ผู้เขียนไม่ระบุในข้อความที่วางมา
captured: 2026-12-13
type: infographic
tags: [#enterprise-architecture, #architecture-governance, #TOGAF]
related: [[2026-12-13-bizbok-vs-togaf-for-business-analyst]], [[2026-11-17-eaga-constitutional-governance-architecture]], [[2026-12-03-ea-value-realization-governance]], [[2026-11-18-ai-governance-architecture-discipline]], [[2026-12-13-togaf-adm-cycle]], [[2026-12-13-five-common-ea-mistakes]]
---

# Architecture governance ที่ใช้ตัดสินใจได้ — เลิกพึ่งความรู้ในหัวคน

**Replica TH8 theme:** [2026-12-13-togaf-adm-stages-th8.html](../assets/2026-12-13-togaf-adm-stages-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-togaf-adm-stages-th8.html)

**Infographic:** [2026-12-13-arch-governance-infographic.html](../assets/2026-12-13-arch-governance-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-arch-governance-infographic.html)

## คำถาม
ทำไมองค์กรที่มีทีมสถาปัตยกรรมและวาด diagram ไว้มากมาย ยังตอบไม่ได้ว่า "ถ้าเปลี่ยนระบบนี้ อะไรจะพัง"

## เข้าใจใน 2 นาที
**ฉาก (ตัวอย่างสมมติ):** บริษัทกระจายสินค้าแห่งหนึ่งเพิ่งซื้อกิจการขนส่งภูมิภาค ผู้บริหารถามในที่ประชุมงบว่า "ถ้าปิดระบบ TMS เก่าของบริษัทที่ซื้อมา จะกระทบอะไรบ้าง" ไม่มีใครตอบได้ทันที คำตอบที่ได้ยินคือ "น่าจะยังใช้ API ตัวเก่าอยู่" และ "ต้องถามพี่เอก เขาสร้างเอง" ทีมจึงต้องใช้เวลาสิบสัปดาห์ไล่หาว่าอะไรต่อกับอะไร ในขณะที่โครงการรวมระบบเดินไปแล้ว ผลที่พบคือ TMS เก่ามี 40 จุดเชื่อมต่อ ในจำนวนนั้น 12 จุดไม่อยู่ใน diagram ใดเลย

**แก่น:** ผู้เขียนโพสต์เรียกสภาพนี้ว่า "folklore" คือความรู้ว่าระบบทำงานอย่างไรอยู่ในหัวคนแทนที่จะอยู่ในองค์กร ปัญหาไม่ได้อยู่ที่เอกสารน้อย ปัญหาคือสถาปัตยกรรมเป็นแค่ **คำบรรยาย** ไม่ได้เป็น **เครื่องมือตัดสินใจ** ภาพ TOGAF ADM ที่ซ้อนด้วยวงจรบริหารโครงการช่วยตอบว่าแผนที่นี้ควรถูกปรับเมื่อไร คือทุกครั้งที่จบ stage และทุกรอบ iteration ไม่ใช่ทำครั้งเดียวแล้วเก็บ

### 3 เรื่องที่ต้องจำ
1. **หกสัญญาณเตือนว่าสถาปัตยกรรมเป็น folklore** — "คิดว่ายังใช้ API ตัวเก่า" · "อยากรวมระบบแต่ไม่รู้ว่าจะพังอะไร" · "ถามคนที่สร้างสิ" · "roadmap เราขึ้นกับ roadmap ของผู้ขาย" · "ทำ integration ชั่วคราวไปก่อน" · "diagram เป็นแค่แนวคิด" ในฉาก: ได้ยินสามข้อแรกในการประชุมเดียว
2. **แผนที่ที่ถามได้ ต้องตอบสามเรื่อง** — มีอะไรอยู่ (ระบบ วัตถุประสงค์ เจ้าของฝั่งธุรกิจ) · ต่อกับอะไร (dependency, data flow, contract) · มีต้นทุนเท่าไร (ต้นทุนรวม ความสำคัญ blast radius) ในฉาก: ถ้ามีแผนที่นี้ คำถามเรื่อง TMS ตอบได้ในสิบนาทีแทนสิบสัปดาห์
3. **ADM คือวงจรที่ต้องหมุน ไม่ใช่เอกสารชุดเดียว** — ภาพแบ่งงานเป็น stage แต่ละ stage มีวางแผน → ทำ คุม ติดตาม → ปิด และจัดเป็นสี่รอบ iteration (Architecture Capability, Development, Transition Planning, Governance) จุดจบ stage คือจังหวะบังคับให้ปรับแผนที่ ในฉาก: การรวมกิจการคือ Phase H (Change Management) ที่ควรเปิดรอบใหม่ และใช้แผนที่เดิมเป็นจุดตั้งต้น

### เล่าต่อใน 1 นาที
"ถ้าความรู้ว่าองค์กรทำงานอย่างไรอยู่ในกระดาน Miro ของพนักงานใหม่หลังสามเดือน แปลว่าสถาปัตยกรรมยังไม่ถูกกำกับ ตัวอย่างคือบริษัทกระจายสินค้าที่ซื้อกิจการแล้วถามว่าปิด TMS เก่าจะกระทบอะไร ต้องใช้สิบสัปดาห์ไล่หา เจอจุดเชื่อมที่ไม่มีใน diagram สิบสองจุด ทางออกไม่ใช่วาดรูปสวยขึ้น แต่ทำแผนที่ที่ถามได้ว่ามีอะไร ต่อกับอะไร และกระทบแค่ไหน แล้วปรับมันทุกครั้งที่จบ stage ของงาน"

### ทำพรุ่งนี้
เลือกระบบหนึ่งตัวที่ทุกคนกลัวจะแตะ เขียนสามคอลัมน์: ใครเป็นเจ้าของฝั่งธุรกิจ · ต่อกับอะไรบ้าง · ถ้าหยุดหนึ่งวันกระทบใคร ช่องที่ตอบว่า "ต้องถามคนนั้น" คือจุดเริ่ม

## เจาะลึก

### โครงของภาพ ADM + stage
- **วงใน:** Preliminary → A Architecture Vision → B Business → C Information Systems → D Technology → E Opportunities and Solutions → F Migration Planning → G Implementation Governance → H Architecture Change Management · กลางวงคือ Requirements Management ลูกศรสองทางไปทุกเฟส
- **วงนอก (สีเทา):** "Execute, Monitor, and Control a Stage" ในแต่ละช่วง คั่นด้วยแถบ "Planning a Stage" และ "Ending a Stage" ที่ขอบเฟส
- **ส่วนสีเหลือง:** "Architecture Project Start-Up / Project Planning" ก่อน Preliminary และ "Architecture Project Closing" หลัง G
- **สี่วง iteration:** Architecture Capability (Preliminary–A) · Architecture Development (B–D วนซ้ำ) · Transition Planning (E–F) · Architecture Governance (G–H)

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| Governance fails the moment architecture becomes descriptive instead of decisional | ทดสอบได้ง่าย: ครั้งล่าสุดที่ diagram ทำให้ใครเปลี่ยนการตัดสินใจคือเมื่อไร (ความเห็น) |
| A single, query-able source of architectural truth | ใกล้กับ Architecture Repository ของ TOGAF แต่เน้นให้ "ถาม" ได้ เช่น ผ่านฐานข้อมูลกราฟ ไม่ใช่ไฟล์ภาพ (อนุมาน) |
| Partner onboarding time dropped by 60% | ผลของลูกค้ารายเดียวที่ผู้เขียนเล่า ไม่มีแหล่งอิสระ |
| ภาพ: stage boundary ทุกช่วงเฟส | ใช้ stage gate ของงานโครงการเป็นจังหวะปรับแผนที่ ไม่ต้องตั้งรอบ review แยก (อนุมาน) |

### มุมวิพากษ์
- **ภาพกับโพสต์มาคนละที่** — ภาพเป็นการซ้อนวงจรบริหารโครงการ (แนว PRINCE2/stage) บน ADM ส่วนโพสต์พูดเรื่อง governance ที่ใช้ตัดสินใจ ทั้งสองไปทางเดียวกันแต่ภาพไม่ได้แสดง "แผนที่ที่ถามได้"
- **ADM ทั้งวงหนักเกินสำหรับหลายองค์กร** — ใช้เฟส H และ Requirements Management เป็นแกน แล้วหยิบเฟสอื่นตามงาน ก็ได้ผลมากแล้ว (ความเห็น)
- **แผนที่ที่ไม่มีเจ้าของจะเก่าเร็ว** — ถ้าไม่ผูกการปรับแผนที่กับการปิด stage หรือการอนุมัติ change ไม่ช้าก็กลับเป็น folklore
- **โพสต์เป็นการเล่าผลงานของที่ปรึกษา** — ตัวเลข 12 เดือน 60% และ 10 นาทีเป็นคำเล่าของผู้เขียน

### นำไปใช้
- **CIO / หัวหน้า EA** · ตัดสินว่าการอนุมัติ change ต้องอ้างแผนที่ทุกครั้ง · วัดเวลาตอบคำถาม "เปลี่ยนแล้วกระทบอะไร" (ต้องวัดก่อน)
- **PMO** · ตัดสินให้การปิด stage มีขั้นปรับแผนที่ · วัดสัดส่วน stage ที่ปิดพร้อมปรับแผนที่
- **เจ้าของระบบฝั่งธุรกิจ** · ตัดสินระดับความสำคัญและผู้รับผิดชอบของระบบตัวเอง · วัดจำนวนระบบที่ยังตอบว่า "ต้องถามคนสร้าง"

### คนฟังอาจถาม
1. ต้องซื้อเครื่องมือ EA ไหม → เริ่มจากตารางระบบกับตาราง dependency ที่มีเจ้าของก่อน เครื่องมือช่วยเมื่อข้อมูลเริ่มมีคนดูแลแล้ว (ความเห็น)
2. ADM เกี่ยวกับ PRINCE2 อย่างไร → ADM บอกว่าทำงานสถาปัตยกรรมอะไร stage ของงานโครงการบอกว่าคุมจังหวะเมื่อไร ภาพนี้ซ้อนสองอย่างไว้ด้วยกัน (อนุมาน)
3. เริ่มจากระบบไหน → ระบบที่ถูกแตะในการรวมกิจการ การเปลี่ยนผู้ขาย หรือกฎใหม่ที่ใกล้ที่สุด

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Architecture folklore | ความรู้ว่าระบบทำงานและเชื่อมกันอย่างไรที่อยู่ในหัวคน ไม่ได้อยู่ในระบบขององค์กร | "ต้องถามพี่เอก" | คนลาออกหนึ่งคน = ความเสี่ยงหนึ่งเหตุการณ์ | จุดเชื่อม TMS 12 จุดที่ไม่มีใน diagram | คิดว่าแก้ได้ด้วยการเขียนเอกสารเพิ่ม |
| Decisional architecture | สถาปัตยกรรมที่ใช้กันการตัดสินใจที่ไม่ดีและเร่งการตัดสินใจที่ดีได้ | diagram ที่ทำให้มีคนเปลี่ยนใจ | change ทุกอันต้องผ่านคำถามของแผนที่ | ขออนุมัติปิดระบบต้องแนบผลกระทบจากแผนที่ | วาดสวยแต่ไม่มีใครเปิด |
| Stage boundary | จุดปิด stage หนึ่งและวางแผน stage ถัดไปของงานโครงการ | ด่านตรวจระหว่างช่วงงาน | จังหวะทบทวนและปรับแผนที่ | Ending a Stage → Planning a Stage ระหว่างเฟส D กับ E | ปิด stage โดยไม่ปรับอะไร |
| ADM iteration | การวนซ้ำเฟสของ ADM เป็นรอบ: Capability · Development · Transition Planning · Governance | ไม่ต้องทำครบวงในรอบเดียว | ส่งงานเป็นชิ้น ทันต่อการเปลี่ยน | วน B–D สองรอบก่อนไป E | ใช้ ADM แบบ waterfall ทั้งวง |

[[glossary#TOGAF]] · [[glossary#ADM (Architecture Development Method)]] · [[glossary#Architecture repository]] · [[glossary#Blast radius]]

## ทบทวนความจำ
1. หกสัญญาณของ architecture folklore มีอะไร → ไม่แน่ใจว่าใช้ API ไหน · อยากรวมระบบแต่ไม่รู้จะพังอะไร · ถามคนสร้าง · roadmap ขึ้นกับผู้ขาย · integration ชั่วคราวกลายเป็นถาวร · diagram เป็นแค่แนวคิด
2. แผนที่ที่ถามได้ต้องตอบสามเรื่องอะไร → มีอะไรอยู่ · ต่อกับอะไร · มีต้นทุนและผลกระทบเท่าไร
3. governance ล้มเหลวเมื่อไรตามผู้เขียน → เมื่อสถาปัตยกรรมเป็นคำบรรยาย ไม่ได้ใช้ตัดสินใจ
4. สี่รอบ iteration ของ ADM ในภาพคืออะไร → Architecture Capability · Architecture Development · Transition Planning · Architecture Governance
5. วงจรของแต่ละ stage ในภาพมีอะไร → Planning a Stage → Execute, Monitor, and Control a Stage → Ending a Stage

## เชื่อมโยง
- [[2026-12-13-bizbok-vs-togaf-for-business-analyst]] — BIZBOK กับ TOGAF และเฟสของ ADM
- [[2026-11-17-eaga-constitutional-governance-architecture]] — governance ที่ฝังในสถาปัตยกรรม
- [[2026-12-03-ea-value-realization-governance]] — EA ต้องพิสูจน์คุณค่า
- [[2026-11-18-ai-governance-architecture-discipline]] — governance เป็นงานสถาปัตยกรรม
- [[2026-12-13-togaf-adm-cycle]] — architecture governance
- [[2026-12-13-five-common-ea-mistakes]] — governance ที่ใช้จริง

## ภาคผนวก
### โครงสร้างภาพ
วงกลมใหญ่ขอบเหลือง พื้นเทา · วงในเก้าวงกลมเหลืองเรียงรอบ Requirements Management ที่อยู่กลาง ลูกศรสองทาง · แถบเขียวน้ำเงินแนวรัศมี "Planning a Stage" / "Ending a Stage" คั่นระหว่างเฟส · ขอบนอกเขียน "Execute, Monitor, and Control a Stage" ทุกช่วง · ลิ่มเหลือง "Architecture Project Start-Up Project Planning" ซ้ายบน และ "Architecture Project Closing" ซ้ายล่าง · ลูกศรวนสี่วงพร้อมป้าย iteration

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง |
|---|---|---|
| ADM มี Preliminary, A–H และ Requirements Management อยู่กลาง | ✅ ยืนยัน (The Open Group) | [TOGAF pocket guide — ADM](https://pubs.opengroup.org/pocket-guides/togaf-pocket-guide/main/chap06.html) |
| รอบ iteration: Architecture Capability · Architecture Development · Transition Planning · Architecture Governance | ✅ ยืนยัน (TOGAF 9.1 บทที่ 19) | [TOGAF 9.1 — Applying Iteration to the ADM](https://pubs.opengroup.org/architecture/togaf91-doc/arch/chap19.html) |
| แถบ stage (Planning / Execute, Monitor, Control / Ending a Stage) | ⚠️ เป็นการซ้อนแนวบริหารโครงการของผู้ทำภาพ ไม่ใช่ส่วนของ ADM | — |
| ลูกค้าโลจิสติกส์: 12 เดือน · onboarding partner ลด 60% · ตอบได้ใน 10 นาที | ⚠️ คำเล่าของผู้เขียน ไม่มีแหล่งอิสระ | — |

## ถ้อยคำจากต้นฉบับ
- ภาพ วงใน: Preliminary · A. Architecture Vision · B. Business Architecture · C. Information Systems Architectures · D. Technology Architecture · E. Opportunities and Solutions · F. Migration Planning · G. Implementation Governance · H. Architecture Change Management · กลาง Requirements Management
- ภาพ iteration: Architecture Capability Iteration · Architecture Development Iteration · Transition Planning Iteration · Architecture Governance Iteration
- ภาพ วงนอก: "Execute, Monitor, and Control a Stage" · "Planning a Stage" · "Ending a Stage" · "Architecture Project Start-Up Project Planning" · "Architecture Project Closing"
- โพสต์ หัว: "Your New Hire's First 90-Day Output Is a Map of How Your Business Works. That's Not Onboarding. That's an Enterprise Architecture Governance Failure."
- คำสำคัญ: folklore · knowledge containment problem · descriptive instead of decisional · single, query-able source of architectural truth · What exists / What connects / What it costs
- คำพูดเด่น: "Good architecture governance is not a library."
