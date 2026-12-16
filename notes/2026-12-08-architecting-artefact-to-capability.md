---
title: จาก artefact สู่ capability — วัดงานสถาปัตยกรรมจากการตัดสินใจที่มันช่วย ไม่ใช่จำนวนเอกสาร
source: Architecting the enterprise from artefact to capability — Kaine Ugwu — LinkedIn post + infographic (แนบโดยผู้ใช้)
source_date: unknown
captured: 2026-12-08
type: infographic
tags: [#enterprise-architecture, #architecture-artefact, #ADR, #architecture-governance]
related: [[2026-11-17-ea-decision-ready-advice]], [[2026-11-13-strategy-to-capability-map]], [[2026-11-13-target-enterprise-architecture-layers]], [[2026-11-12-architecture-lifecycle-management]], [[2026-12-13-bizbok-vs-togaf-for-business-analyst]]
---

# จาก artefact สู่ capability — วัดงานสถาปัตยกรรมจากการตัดสินใจที่มันช่วย ไม่ใช่จำนวนเอกสาร

**Replica TH8 theme:** [2026-12-08-architecting-artefact-to-capability-th8.html](../assets/2026-12-08-architecting-artefact-to-capability-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-08-architecting-artefact-to-capability-th8.html)

**Infographic:** [2026-12-08-artefact-to-capability-infographic.html](../assets/2026-12-08-artefact-to-capability-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-08-artefact-to-capability-infographic.html)

> **คำถามที่เรื่องนี้ตอบ:** ทีม enterprise architecture ควรทำเอกสารอะไรบ้าง และผู้บริหารควรวัดงานของทีมนี้จากอะไร

## เข้าใจใน 2 นาที
ทีม EA ของบริษัทแห่งหนึ่งรายงานผลงานไตรมาสนี้ว่าทำแผนภาพครบ 40 ชิ้น สไลด์สวยทุกหน้า แต่ในเดือนเดียวกัน ฝ่ายขายเพิ่งเซ็นสัญญาซื้อ CRM ตัวใหม่ ทั้งที่ฝ่ายบริการใช้ CRM อีกตัวอยู่แล้ว ไม่มีใครเปิด capability map หรือรายการระบบก่อนตัดสินใจ ตอนนี้บริษัทจ่ายค่า license สองตัวสำหรับงานเดียวกัน (ตัวอย่างสมมติ)

แก่นคือ **artefact ของสถาปัตยกรรมมีค่าเท่ากับการตัดสินใจที่มันช่วยให้ดีขึ้น** ภาพต้นฉบับรวม artefact 16 ชิ้นใน 5 กลุ่ม (Business · Data · Application & Integration · Technology · Cross-cutting) และจับคู่แต่ละชิ้นกับเหตุผลที่ต้องมี เช่น capability map ช่วยวางแผนและแบ่งความเป็นเจ้าของ application portfolio catalogue ช่วยตัดสินใจลดระบบซ้ำและลงทุน ถ้าทีมนับแต่จำนวนแผนภาพ งานจะไม่เปลี่ยนการตัดสินใจจริง ผู้เขียนจึงชวนให้วัดจากผลลัพธ์ เช่น ตัดสินใจเร็วขึ้น ข้อยกเว้นน้อยลง การเชื่อมระบบราบรื่นขึ้น

### 3 เรื่องที่ต้องจำ
1. **ทุก artefact ต้องผูกกับการตัดสินใจหนึ่งเรื่อง** — 16 ชิ้นในภาพมีคู่ "ทำไมต้องมี" ทุกชิ้น · *ในฉากของเรา:* application portfolio catalogue มีไว้ให้คนเปิดก่อนซื้อระบบใหม่ ถ้าไม่มีใครเปิด ก็เหมือนไม่มี
2. **ให้สถาปนิกอยู่ในห้องตั้งแต่ต้น และให้การตัดสินใจใหญ่อ้างอิงหลักฐาน** — การตัดสินใจสำคัญต้องชี้ได้ว่าอิงหลักการ capability map หรือ ADR ข้อไหน · *ในฉากของเรา:* ถ้าใบขออนุมัติซื้อ CRM ต้องระบุ capability ที่แตะ ความซ้ำซ้อนจะโผล่ก่อนเซ็น
3. **วัดทีมจากผลลัพธ์ ไม่ใช่จำนวนเอกสาร** — ดูเวลาตัดสินใจ จำนวนข้อยกเว้น ความราบรื่นของการเชื่อมระบบ และเก็บเฉพาะ artefact ที่ถูกใช้จริง · *ในฉากของเรา:* แทนที่จะรายงาน 40 แผนภาพ ให้รายงานว่าช่วยตัดสินใจเรื่องอะไรไปบ้าง และกันการซื้อซ้ำได้กี่ครั้ง

**คำช่วยจำ:** ผูกกับการตัดสินใจ · อยู่ในห้องตั้งแต่ต้น · วัดที่ผล

### ระวัง
- ภาพนี้ไม่ได้บอกให้ทำครบ 16 ชิ้น ผู้เขียนเรียกว่า "ตัวอย่าง" และย้ำว่า artefact ไม่เท่ากับ deliverable ให้เลือกเฉพาะชิ้นที่ตอบการตัดสินใจที่องค์กรกำลังเผชิญ
- ผู้เขียนบอกเองว่างานสถาปัตยกรรมส่วนใหญ่อยู่ในการทำงานกับคน เอกสารเป็นแค่ส่วนหนึ่ง

### เล่าต่อใน 1 นาที
> ลองถามทีมสถาปัตยกรรมดูครับว่า แผนภาพที่ทำเดือนที่แล้ว ช่วยให้ใครตัดสินใจอะไรได้บ้าง ถ้าตอบไม่ได้ ก็แปลว่าเรากำลังนับเอกสาร Kaine Ugwu รวม artefact 16 ชิ้นใน 5 กลุ่ม ตั้งแต่ Business Model Canvas ถึง Risk Catalogue และแต่ละชิ้นมีเหตุผลกำกับ เช่น application catalogue มีไว้ตัดสินใจลดระบบซ้ำ ADR มีไว้ให้ย้อนดูเหตุผลได้ ข้อเสนอของเขาคือดึงสถาปนิกเข้าห้องตั้งแต่ต้น ให้การตัดสินใจใหญ่อ้างอิง capability map หรือ ADR แล้ววัดทีมจากผล เช่น ตัดสินใจเร็วขึ้น ข้อยกเว้นน้อยลง

### ทำพรุ่งนี้
หัวหน้าทีม EA เขียนรายการ artefact ที่มีอยู่ แล้วเติมคอลัมน์ "ไตรมาสนี้ช่วยตัดสินใจเรื่องอะไร" ชิ้นไหนว่าง ให้ถามว่าควรเก็บไว้หรือเลิกทำ

---

## เจาะลึก
### โครงของต้นฉบับ
พื้นดำ เส้นแกนกลางสีเขียวอมฟ้า หัวคอลัมน์สามช่อง: Example outputs* · Domain · Why you need this · ห้ากลุ่มเรียงลงมา แต่ละกลุ่มมีกล่องซ้าย (ชื่อ artefact + หน้าที่ ลงท้าย "; enables") ป้ายชื่อกลุ่มแนวตั้งบนแกน และกล่องขวา (เหตุผล) จับคู่บรรทัดต่อบรรทัด · Business 3 ชิ้น · Data 2 · Application & Integration 4 · Technology 1 · Cross-cutting 6 · หมายเหตุท้าย: outputs ในภาพหมายถึง artefact ไม่ใช่ deliverable · ลายเซ็นผู้เขียนมุมซ้ายล่าง

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| The test of an architecture artefact is the decision it influences | ทุก artefact ควรมีช่อง "ใช้ตัดสินใจเรื่องอะไร" และเจ้าของการตัดสินใจ (ความเห็น) |
| Require major decisions to reference the principles, capability map or ADR | ทำเป็นช่องบังคับในแบบฟอร์มขออนุมัติโครงการหรือจัดซื้อ (อนุมาน) |
| Retain only the artefacts that are actually used in real decisions | ทบทวน artefact ทุกไตรมาส ชิ้นที่ไม่มีใครใช้ ให้เลิกดูแล (ความเห็น) |
| an enterprise that already makes decisions this way can change course faster | เมื่อทางเลือกและข้อแลกเปลี่ยนถูกบันทึกไว้ใน ADR การเปลี่ยนทิศไม่ต้องเริ่มคิดใหม่ทั้งหมด (เรียบเรียง) |

### มุมวิพากษ์
- ผลลัพธ์ที่ผู้เขียนเสนอให้วัด (ตัดสินใจเร็วขึ้น ข้อยกเว้นน้อยลง) วัดยากและต้องมี baseline ก่อน ไม่งั้นจะกลับไปนับเอกสารเพราะนับง่ายกว่า
- รายการ 16 ชิ้นเอียงไปทางงานออกแบบและกำกับ ยังไม่มี artefact ด้านการเงิน เช่น business case หรือ TCO ที่ผู้บริหารใช้ตัดสินใจจริง
- เป็นความเห็นจากประสบการณ์ของผู้เขียน ไม่มีข้อมูลเชิงสำรวจประกอบ

### นำไปใช้
- **CIO / CEO** · ตัดสินว่าการตัดสินใจระดับไหนต้องอ้างอิง capability map หรือ ADR · วัดสัดส่วนการตัดสินใจใหญ่ที่มีการอ้างอิง (ต้องวัดก่อน)
- **หัวหน้าทีม EA** · ตัดสิน artefact ที่จะเก็บหรือเลิก · วัดจำนวนครั้งที่แต่ละชิ้นถูกใช้ในการตัดสินใจต่อไตรมาส
- **PMO / จัดซื้อ IT** · ตัดสินให้ใบขออนุมัติมีช่อง capability ที่แตะ · วัดจำนวนระบบซ้ำที่จับได้ก่อนซื้อ

### คนฟังอาจถาม
- *ต้องทำครบ 16 ชิ้นไหม* — ไม่ต้อง เริ่มจากชิ้นที่ตอบการตัดสินใจที่กำลังจะเกิด เช่น capability map กับ application catalogue
- *ADR คืออะไร* — บันทึกสั้น ๆ ของการตัดสินใจทางสถาปัตยกรรม: บริบท ทางเลือก สิ่งที่เลือก และผลที่ตามมา
- *วัดผลทีม EA ยังไง* — เวลาที่ใช้ตัดสินใจ จำนวนข้อยกเว้น ปัญหาการเชื่อมระบบ และการตัดสินใจที่ทีมช่วยให้คนอื่นทำ

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Architecture artefact | ชิ้นงานที่ใช้อธิบายหรือตัดสินใจเรื่องโครงสร้างองค์กร เช่น แผนภาพ แคตตาล็อก บันทึก | เครื่องมือช่วยคิดและคุย | ใช้ตัดสินใจลงทุน เปลี่ยนแปลง กำกับ | capability map, API catalogue | นับจำนวนแทนดูการใช้ |
| Application portfolio catalogue | รายการระบบทั้งหมด พร้อมเจ้าของ สถานะ และวงจรชีวิต | สมุดรายชื่อระบบ | ลดระบบซ้ำ วางงบลงทุนและเลิกใช้ | ระบบ CRM สองตัวที่ทำงานเดียวกัน | ไม่อัปเดต จนไม่มีใครเชื่อ |
| Solution context diagram | แผนภาพขอบเขตระบบและสิ่งที่ระบบพึ่งพาภายนอก | ระบบนี้คุยกับใครบ้าง | วิเคราะห์ผลกระทบก่อนแก้ | ระบบสั่งซื้อเชื่อม ERP, payment, LINE | วาดครั้งเดียวไม่ปรับตามจริง |
| Environments & locations diagram | แผนภาพว่าระบบรันที่ไหน ผ่านสภาพแวดล้อมใดก่อนขึ้นจริง | แผนที่เส้นทางขึ้นใช้งาน | ลดปัญหาตอน deploy | dev → UAT → production บน cloud | ไม่รวมระบบที่อยู่นอก cloud |

**คำที่มีอยู่แล้ว:** [[glossary#Architecture Decision Record (ADR)]]

## ทบทวนความจำ
1. ผู้เขียนบอกว่าบททดสอบของ artefact คืออะไร → การตัดสินใจที่มันมีผล
2. 5 กลุ่มในภาพคืออะไร → Business · Data · Application & Integration · Technology · Cross-cutting
3. Application portfolio catalogue ใช้ทำอะไร → ตัดสินใจลดระบบซ้ำและการลงทุน
4. ADR ใช้ทำอะไร → บันทึกเหตุผลและข้อแลกเปลี่ยน เพื่อการตรวจสอบและการเรียนรู้
5. ควรวัดทีมสถาปัตยกรรมจากอะไร → ผลลัพธ์ เช่น ตัดสินใจเร็วขึ้น ข้อยกเว้นน้อยลง การเชื่อมระบบราบรื่น

## เชื่อมโยง
- [[2026-11-17-ea-decision-ready-advice]] — งาน EA ต้องออกมาเป็นคำแนะนำที่พร้อมให้ตัดสินใจ
- [[2026-11-13-strategy-to-capability-map]] — วิธีทำ capability map จากกลยุทธ์ ซึ่งเป็น artefact กลางของกลุ่ม Business
- [[2026-11-13-target-enterprise-architecture-layers]] — ชั้นของสถาปัตยกรรมเป้าหมาย ใช้จัดกลุ่ม artefact
- [[2026-11-12-architecture-lifecycle-management]] — การดูแล artefact ตลอดวงจร ไม่ใช่ทำครั้งเดียว
- [[2026-12-13-bizbok-vs-togaf-for-business-analyst]] — จาก artefact ถึง capability

## ภาคผนวก
### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| ผู้เขียนมีประสบการณ์กว่า 15 ปีด้านเทคโนโลยี | ⚠️ ยังไม่ได้ตรวจ (ผู้เขียนเล่าเอง) | — |
| EA ชะงักเมื่อผู้นำวัดทีมด้วยจำนวนเอกสาร | ⚠️ ความเห็นจากประสบการณ์ | — |
| 16 artefact ใน 5 กลุ่ม | ✅ นับจากภาพ: 3 + 2 + 4 + 1 + 6 = 16 | ภาพต้นฉบับ |

### แหล่งอ้างอิง
- Kaine Ugwu — Architecting the enterprise from artefact to capability (โพสต์ LinkedIn + ภาพ)

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว:**
- Title: Architecting the enterprise from artefact to capability · หัวคอลัมน์: Example outputs* · Domain · Why you need this
- Business: Business Model Canvas — Exposes how value is created and constrained → Investment targeting and scope alignment · Capability Map — Provides a stable language for what the business does → Capability-led planning and ownership · Process Map — Details work steps and handoffs → Operational design and improvement
- Data: Conceptual Data Model — Aligns meaning of core entities across teams → Information coherence and stewardship · Data Flow Diagram — Visualises movement and exposure of data → Data governance and control
- Application & Integration: Solution Context Diagram — Defines system boundaries and external dependencies → Safe integration and impact analysis · Component Diagram — Shows modular structure and responsibilities → Composability and maintainability · Application Portfolio Catalogue — Provides inventory and lifecycle insight → Rationalisation and investment decisions · API Catalogue — Makes integrations explicit and governed → Reliable interoperability
- Technology: Environments & Locations Diagram — Maps runtime topology and paths to live → Deployment reliability
- Cross-cutting: Strategy Map — Makes intent measurable and traceable to change → Strategy-to-execution alignment · Stakeholder Map — Clarifies ownership, influence and expectations → Accountable change governance · Journey Map — Reveals experience gaps to prioritise improvements → Experience-led prioritisation · Architecture Roadmap — Sequences outcomes and dependencies into an executable plan → Change orchestration · Architecture Decision Record — Captures rationale and trade-offs for audit and learning → Decision transparency · Risk Catalogue — Connects design choices to risks and controls → Risk-informed architecture
- Footnote: * Outputs as used in this visual refer to artefacts and are not the same as deliverables

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `EA efforts stall when leaders measure the team by the volume of documents they create`
2. `Require major decisions to reference the principles, capability map or Architecture Decision Record (ADR)`
3. `Track progress by looking at the outcomes not the artefacts: quicker decisions, fewer exceptions, smoother integrations`
4. `Retain only the artefacts that are actually used in real decisions`

**อ้างตรง:** "The test of an architecture artefact is the decision it influences."
**อ้างอิง:** Kaine Ugwu · Architecting the enterprise from artefact to capability · LinkedIn · ไม่ระบุวันที่
