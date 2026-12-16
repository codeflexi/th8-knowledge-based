---
title: Data governance ทั้งกรอบ ห้าวง — decision authority คือวงที่หลายองค์กรขาด
source: Infographic "Data governance, the whole framework" + post — John Wernfeldt (แนบโดยผู้ใช้)
source_date: unknown
captured: 2026-12-13
type: infographic
tags: [#data-governance, #decision-rights, #ai-readiness, #operating-model]
related: [[2026-12-08-data-governance-14-capabilities-connected]], [[2026-11-24-data-governance-14-topics-ai-era]], [[2026-12-13-gold-is-not-the-finish-line]], [[2026-12-13-office-of-ceo-management-system]], [[2026-12-16-grc-seven-layer-model]]
---

# Data governance ทั้งกรอบ ห้าวง — decision authority คือวงที่หลายองค์กรขาด

**Replica TH8 theme:** [2026-12-13-dg-framework-th8.html](../assets/2026-12-13-dg-framework-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-dg-framework-th8.html)

**Infographic:** [2026-12-13-dg-framework-infographic.html](../assets/2026-12-13-dg-framework-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-dg-framework-infographic.html)

## คำถาม
องค์กรลงทุนข้อมูลและ AI มาก แต่ตัวเลขยังเถียงกันในห้องประชุม และ AI ยังไม่กล้าใช้กับงานจริง ขาดอะไร

## เข้าใจใน 2 นาที
**ฉาก (ตัวอย่างสมมติ):** ห้างค้าปลีกแห่งหนึ่งมี data lake, catalog และโมเดลพยากรณ์ยอดขาย แต่ทุกการประชุมรายเดือน ฝ่ายขายกับฝ่ายการเงินรายงาน "ยอดขายสุทธิ" ไม่ตรงกัน ห่างกัน 3% ไม่มีใครรู้ว่าใครเป็นเจ้าของนิยาม ใครอนุมัติการเปลี่ยนสูตร และถ้าเถียงกันต้องส่งต่อให้ใคร เมื่อตั้ง **metric owner** (ผู้อำนวยการการเงิน) · **decision rights** (ใครตัดสินนิยาม) · **change approval** (เปลี่ยนสูตรต้องผ่านใคร) · **escalation path** · **decision log** ตัวเลขเหลือหนึ่งเดียว บอร์ดลงนามได้ และค่อยต่อไปถึง AI

**แก่น:** ผู้เขียนวาด governance เป็นห้าวงซ้อนจากใน: Foundation → Management → Authority → Trust → Readiness และบอกว่าวงกลาง Decision Authority "คือ governance" ถ้าไม่มีวงนี้ การเชื่อมข้อมูลไปถึง analytics ที่ไว้ใจได้และ AI จะยากมาก เริ่มจากวงในสุด ทำให้ดีพอแล้วค่อยขยับวงถัดไป

### 3 เรื่องที่ต้องจำ
1. **สองวงแรก: มีอะไร และใช้ได้ไหม** — Data Foundation รู้ว่ามีอะไร (source systems · master data · reference data · system of record · event streams) · Data Management ทำให้ใช้ได้และเชื่อถือได้ (metadata catalog · quality rules · lineage map · classification tags · incident handling)
2. **วงกลาง: ใครตัดสินอะไร** — Decision Authority (metric owners · decision rights · change approval · escalation paths · decision log) ในฉาก: ยอดขายสุทธิมีเจ้าของคนเดียว
3. **สองวงนอก: ตัวเลขที่ป้องกันได้ และพร้อมให้เครื่องใช้** — Trusted Analytics (certified metrics · หนึ่งตัวเลขต่อ KPI · บอร์ดลงนาม · report lineage · ตรวจได้ในไม่กี่นาที) · AI Ready (ขอบเขต PII · lineage ของ input โมเดล · แหล่ง RAG ที่กำกับ · audit trail ของ agent · ตรวจ bias)

### เล่าต่อใน 1 นาที
"governance ข้อมูลมีห้าวง วงในคือรู้ว่ามีข้อมูลอะไร วงถัดไปทำให้ใช้ได้ด้วย catalog กติกาคุณภาพ lineage วงกลางคือใครตัดสินอะไร เจ้าของ metric สิทธิ์ตัดสิน การอนุมัติการเปลี่ยน ทางส่งต่อเมื่อเถียงกัน และบันทึกการตัดสิน วงนอกคือตัวเลขที่บอร์ดลงนามได้ และวงสุดท้ายคือข้อมูลที่แข็งแรงพอให้ AI ใช้ หลายองค์กรลงทุนวงแรกและวงสุดท้าย แต่ข้ามวงกลาง ตัวเลขจึงยังเถียงกันและ AI ไม่กล้าใช้"

### ทำพรุ่งนี้
เลือก KPI ที่เถียงกันบ่อยที่สุดหนึ่งตัว แล้วตอบห้าข้อ: ใครเป็นเจ้าของ ใครตัดสินนิยาม เปลี่ยนต้องผ่านใคร เถียงกันส่งต่อใคร และบันทึกไว้ที่ไหน

## เจาะลึก

### ห้าวง
| วง | หน้าที่ | ห้าองค์ประกอบ |
|---|---|---|
| Foundation · Data foundation | Know what you have | Source systems · Master data · Reference data · System of record · Event streams |
| Management · Data management | Make it usable and reliable | Metadata catalog · Quality rules · Lineage map · Classification tags · Incident handling |
| Authority · Decision authority | Who decides what. This is governance. | Metric owners · Decision rights · Change approval · Escalation paths · Decision log |
| Trust · Trusted analytics | Numbers you can defend | Certified metrics · One number per KPI · Board deck sign-off · Report lineage · Audit in minutes |
| Readiness · AI ready | Strong enough for machines to use | PII boundaries · Model input lineage · Governed RAG sources · Agent audit trails · Bias checks |

### สี่กล่องล่าง
| Key roles | Operating model | Artifacts | What scales |
|---|---|---|---|
| Data owner · Data steward · Definition authority · Governance lead · CDO | Accountability chart · Decision cadence · Who gets the call · Quarterly checkpoints · Steward hours | Ownership register · Metric cards · Data dictionary · Escalation playbook · Quality scorecards | Defensible numbers · Faster decisions · Proof in minutes · Safe AI adoption |

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| Start from the inner ring. Do it well enough to move to the next one. | ไม่ต้องสมบูรณ์ทุกวงก่อน ทำ "ดีพอ" ให้ KPI สำคัญไม่กี่ตัวแล้วขยับ (อนุมาน) |
| Decision authority = governance | ในองค์กรไทย การตั้งเจ้าของ metric ต้องมีผู้บริหารรับรอง ไม่เช่นนั้นจะเกรงใจกันจนไม่มีใครตัดสิน (ความเห็น) |

### มุมวิพากษ์
- "what we see with other clients" เป็นประสบการณ์ที่ปรึกษาของผู้เขียน ไม่มีข้อมูลประกอบ
- ภาพวาดเป็นวงซ้อน แต่ในทางปฏิบัติหลายองค์ประกอบทำขนานกันได้ เช่น ขอบเขต PII ต้องมีตั้งแต่ต้น (ความเห็น)
- ข้อดี: ชี้ชัดว่าวงกลางคือส่วนที่ขาดบ่อย พร้อมห้าองค์ประกอบที่จับต้องได้

### นำไปใช้
- **CDO / governance lead** · ตัดสินเจ้าของ metric ของ KPI หลัก · วัดสัดส่วน KPI ที่มีเจ้าของชื่อเดียว
- **Metric owner** · ตัดสินนิยามและการเปลี่ยนสูตร · วัดจำนวนรายงานที่ใช้ตัวเลขต่างกันสำหรับ KPI เดียวกัน (ต้องวัดก่อน)
- **AI lead** · ตัดสินว่าแหล่งข้อมูลไหนใช้กับ RAG ได้ · วัดสัดส่วนแหล่ง RAG ที่ผ่านการรับรอง

### คนฟังอาจถาม
1. decision log คืออะไร → บันทึกว่าใครตัดสินอะไร เมื่อไร ด้วยเหตุผลอะไร ให้ย้อนดูได้
2. ต้องทำครบห้าวงก่อนใช้ AI ไหม → ภาพแนะนำให้เริ่มจากในและทำดีพอก่อนขยับ ไม่ได้บอกให้สมบูรณ์
3. ต่างจาก data management อย่างไร → management ทำให้ข้อมูลใช้ได้ authority กำหนดว่าใครตัดสิน

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Decision authority | ชั้นที่กำหนดเจ้าของ metric สิทธิ์ตัดสิน การอนุมัติ ทางส่งต่อ และบันทึกการตัดสิน | ใครตัดสินอะไร | ตัวเลขเดียว ตัดสินเร็วขึ้น | เจ้าของยอดขายสุทธิ | ตั้งชื่อแต่ไม่มีอำนาจจริง |
| Metric owner | ผู้รับผิดชอบนิยามและความถูกต้องของ metric | เจ้าของตัวเลข | ยุติการเถียงเรื่องตัวเลข | ผู้อำนวยการการเงิน | ให้ IT เป็นเจ้าของแทนธุรกิจ |
| Escalation path | ลำดับการส่งต่อเมื่อเห็นไม่ตรงกัน | ถ้าเถียงกัน ส่งให้ใคร | ไม่ค้างเรื่อง | ฝ่ายขาย vs การเงิน → CFO | ไม่เคยเขียนไว้ |
| Certified metric | metric ที่ผ่านการรับรองนิยามและแหล่งข้อมูล | ตัวเลขที่ประทับรับรอง | บอร์ดใช้ได้ทันที | ยอดขายสุทธิ v2 | รับรองครั้งเดียวไม่ทบทวน |

[[glossary#Data lineage]]

## ทบทวนความจำ
1. ห้าวงคืออะไร → Foundation · Management · Authority · Trust · Readiness
2. ห้าองค์ประกอบของ Decision authority → metric owners · decision rights · change approval · escalation paths · decision log
3. AI Ready มีอะไร → ขอบเขต PII · lineage input โมเดล · แหล่ง RAG ที่กำกับ · audit trail ของ agent · ตรวจ bias
4. ผู้เขียนแนะนำให้เริ่มจากไหน → วงในสุด ทำดีพอแล้วค่อยขยับ
5. What scales → ตัวเลขที่ป้องกันได้ · ตัดสินเร็วขึ้น · พิสูจน์ได้ในไม่กี่นาที · ใช้ AI อย่างปลอดภัย

## เชื่อมโยง
- [[2026-12-08-data-governance-14-capabilities-connected]] — governance 14 ความสามารถ
- [[2026-11-24-data-governance-14-topics-ai-era]] — governance 14 เรื่องในยุค AI
- [[2026-12-13-gold-is-not-the-finish-line]] — governance ครอบทุกรูปแบบการใช้ข้อมูล
- [[2026-12-13-office-of-ceo-management-system]] — decision rights ในงานข้อมูล
- [[2026-12-16-grc-seven-layer-model]] — กรอบ data governance

## ภาคผนวก
### โครงสร้างภาพ
พื้นกรมท่าเข้มไล่ม่วง ป้ายบน "DATA GOVERNANCE FRAMEWORK · JOHN WERNFELDT" · หัวเรื่องขาว + บรรทัดไล่สีชมพู→ฟ้า · ห้าครึ่งวงซ้อนบนแกนนอนลูกศร: เขียว Foundation · เหลือง Management · ส้ม Authority · ชมพู Trust · ฟ้า Readiness แต่ละวงมีจุดบนเส้น · ใต้แกนห้าคอลัมน์ ชื่อวงตัวใหญ่ คำอธิบาย และห้ากล่องขอบสีตามวง · สี่กล่องมืดล่าง: Key roles (เขียว) · Operating model (ส้ม) · Artifacts (เหลือง) · What scales (ฟ้า) · บรรทัดปิด "Start from the inner ring."

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง |
|---|---|---|
| ถ้าไม่มี decision authority ส่วนอื่นจะล้มด้วย | ⚠️ ความเห็นจากประสบการณ์ที่ปรึกษาของผู้เขียน | — |

## ถ้อยคำจากต้นฉบับ
- หัว: "DATA GOVERNANCE FRAMEWORK · JOHN WERNFELDT" · "Data governance, the whole framework"
- วง: FOUNDATION · MANAGEMENT · AUTHORITY · TRUST · READINESS
- DATA FOUNDATION "Know what you have": Source systems · Master data · Reference data · System of record · Event streams
- DATA MANAGEMENT "Make it usable and reliable": Metadata catalog · Quality rules · Lineage map · Classification tags · Incident handling
- DECISION AUTHORITY "Who decides what. This is governance.": Metric owners · Decision rights · Change approval · Escalation paths · Decision log
- TRUSTED ANALYTICS "Numbers you can defend": Certified metrics · One number per KPI · Board deck sign-off · Report lineage · Audit in minutes
- AI READY "Strong enough for machines to use": PII boundaries · Model input lineage · Governed RAG sources · Agent audit trails · Bias checks
- KEY ROLES: Data owner · Data steward · Definition authority · Governance lead · CDO · OPERATING MODEL: Accountability chart · Decision cadence · Who gets the call · Quarterly checkpoints · Steward hours · ARTIFACTS: Ownership register · Metric cards · Data dictionary · Escalation playbook · Quality scorecards · WHAT SCALES: Defensible numbers · Faster decisions · Proof in minutes · Safe AI adoption
- "Start from the inner ring. Do it well enough to move to the next one."
- คำพูดเด่น (โพสต์): "That's the part I would call governance."
