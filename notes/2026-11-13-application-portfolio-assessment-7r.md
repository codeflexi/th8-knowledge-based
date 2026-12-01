---
title: Application Portfolio Assessment & 7R — ประเมินพอร์ตแอปก่อนตัดสินว่าจะ modernize อะไร
source: Enterprise Application Portfolio Assessment & the 7R Decision Framework (infographic #3 + LinkedIn post) — ผู้เขียนไม่ระบุในภาพ (ซีรีส์เดียวกับ modernization blueprint) — ไม่มีลิงก์
source_date: unknown
captured: 2026-11-13
type: infographic
tags: [#enterprise-architecture, #modernization, #application-portfolio, #7R, #TCO]
related: [[2026-11-13-enterprise-app-modernization-blueprint]], [[2026-11-13-target-enterprise-architecture-layers]], [[2026-11-13-finops-financial-value-realization]], [[2026-11-13-strategy-to-capability-map]], [[2026-11-13-cio-10-questions-before-transformation]], [[2026-11-12-architecture-lifecycle-management]], [[2026-11-13-thai-5b-enterprise-ops-systems-ai-readiness]], [[2026-11-13-business-capability-value-stream-architecture]], [[2026-11-13-app-modernization-executive-operating-model]], [[2026-11-16-transition-to-ea-executive-operating-tools]], [[2026-11-17-ea-investments-to-ebitda]], [[2026-11-23-why-ea-fails-to-influence-decisions]]
---

# Application Portfolio Assessment & 7R — ประเมินพอร์ตแอปก่อนตัดสินว่าจะ modernize อะไร

**Infographic:** [app-portfolio-7r-infographic.html](../assets/app-portfolio-7r-infographic.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

<!-- ═══ ชั้น 1: สรุปหน้าเดียว (~40 บรรทัด) ═══ -->
## สรุปหน้าเดียว

**แก่นในประโยคเดียว:** modernization เริ่มจากการตัดสินใจลงทุน ไม่ใช่การย้ายแอป — สำรวจทุกแอป ให้คะแนนหลายมิติแบบถ่วงน้ำหนัก แล้วให้ทุกแอปได้คำตอบ R ข้อเดียว โดยยอมรับว่าบางแอปควรเก็บไว้หรือปลดทิ้ง

**ภาพเปรียบ:** เหมือนจัดบ้านก่อนย้ายคอนโด: ทำรายการของทุกชิ้น ดูว่าใช้บ่อยไหม ซ่อมแพงไหม เข้ากับห้องใหม่ไหม แล้วตัดสินทีละชิ้น — ยกไปเลย ซ่อมก่อนยก ซื้อใหม่ หรือทิ้ง ไม่ใช่ขนทุกอย่างไปแล้วค่อยคิด (อนุมาน)

**จำ 3 ข้อ**
1. **รู้ก่อนว่ามีอะไร** — inventory จากหลายแหล่ง (CMDB, scanner, cloud account, การเงิน, สัมภาษณ์) แล้วจัดกลุ่ม ตัดซ้ำ
2. **ให้คะแนนหลายมิติ ถ่วงน้ำหนัก** — ธุรกิจ แอป เทคโนโลยี ปฏิบัติการ ความเสี่ยง ข้อมูล ความพร้อมอนาคต → คะแนนรวม + ความเสี่ยง + TCO
3. **ทุกแอปได้หนึ่ง R แล้วจัดลำดับ** — retain · retire · rehost · replatform · refactor · rearchitect · replace → เรียงตามคุณค่า ความเสี่ยง ความพยายาม และ dependency

**คำช่วยจำ:** "รู้ก่อน · ให้คะแนน · หนึ่งแอปหนึ่ง R"

**ภาพรวมเป็นขั้นตอน:** Discover → Classify → Assess (หลายมิติ) → Analyze (dependency, ซ้ำซ้อน) → Decide (7R) → Prioritize (คุณค่า vs ความพยายาม) → Execute (วัดผล)

**Think on Your Feet (60–90 วินาที)** — โครง: Problem → Cause → Solution
> โครงการ modernize เกินงบและไม่ได้ผลบ่อย มีสามเรื่อง… **ปัญหา:** องค์กรพยายาม modernize ทุกอย่างพร้อมกัน **สาเหตุ:** ไม่รู้ด้วยซ้ำว่ามีกี่แอป แอปไหนซ้ำ แอปไหนสำคัญ จึงใช้วิธีเดียวกับทุกแอป **ทางแก้:** สำรวจพอร์ตก่อน ให้คะแนนหลายมิติแบบถ่วงน้ำหนัก แล้วให้แต่ละแอปได้คำตอบเดียวจาก 7R ยกตัวอย่าง Microsoft Cloud Adoption Framework ให้ตัวเลขวางแผนคร่าว ๆ ว่าองค์กรทั่วไปปลดได้ราว 35% แทนที่ราว 15% และย้ายแบบแก้น้อยราว 50% — นั่นแปลว่าครึ่งหนึ่งของงานอาจไม่ต้องย้ายเลย องค์กรคุณรู้ไหมว่ามีแอปที่ไม่มีใครใช้อยู่กี่ตัว?

**ทำพรุ่งนี้ได้เลย:** ดึงรายการแอปจาก 3 แหล่ง (CMDB หรือสเปรดชีต IT, ใบแจ้งหนี้ license/cloud, ฝ่ายบัญชี) มาเทียบกัน — ชื่อที่โผล่ในบิลแต่ไม่มีในรายการ IT คือจุดแรกที่ต้องตาม

**⚠️ ข้อควรระวัง:** "7R" ไม่ใช่มาตรฐานเดียว — ชุดในภาพ (มี rearchitect, replace) ต่างจาก AWS (มี relocate, repurchase) และ Microsoft CAF (8 ตัวรวม rebuild) ต้องตกลงนิยามในองค์กรก่อน · ตัวเลขเป้าหมาย (ลดแอปซ้ำ 25–40%, ROI 3–5x ฯลฯ) **ไม่มีแหล่ง** · ผลรวม 7R ในภาพได้ 1,245 ไม่ใช่ 1,247

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## คำถามที่เรื่องนี้ตอบ และทำไมสำคัญตอนนี้
- จะเลือกยังไงว่าแอปไหนควร modernize แบบไหน หรือไม่ต้องทำเลย
- จะประเมินพอร์ตแอปหลายพันตัวให้เป็นระบบได้อย่างไร

**ทำไมตอนนี้:** ERP และระบบเก่าหมดอายุ (SAP ECC ปลายปี 2027 — [[2026-11-12-architecture-lifecycle-management]]) งบถูกตั้งคำถาม และ AI ต้องการพอร์ตที่เรียบง่ายพอจะเชื่อมข้อมูลได้ — เป็นโดเมน 2 ของ blueprint ([[2026-11-13-enterprise-app-modernization-blueprint]]) และมาก่อน target architecture ([[2026-11-13-target-enterprise-architecture-layers]])

## ต้นฉบับพูดว่า vs ตีความ
| ต้นฉบับพูดว่า | เราตีความว่า |
|---|---|
| modernization เริ่มจากการตัดสินใจลงทุนที่ถูก ไม่ใช่การย้ายแอป (เรียบเรียง) | ผลลัพธ์แรกของโครงการคือทะเบียนแอปพร้อมคำตัดสิน ไม่ใช่แอปที่ย้ายเสร็จ |
| สาเหตุหลักที่เกินงบ คือพยายาม modernize ทุกอย่าง (เรียบเรียง) | การปลดแอป (retire) คือการประหยัดที่เร็วและเสี่ยงต่ำที่สุด ควรทำก่อน |
| องค์กรใหญ่มี 1,000–10,000+ แอป | ⚠️ ไม่มีแหล่ง; องค์กรไทยขนาด 5 พันล้านอาจมีหลักสิบถึงหลักร้อย (อนุมาน) — วิธีเดียวกันใช้ได้แต่ย่อขนาด |
| ประเมินหลายมิติ: ความสำคัญธุรกิจ ผลต่อลูกค้า หนี้เทคนิค สุขภาพสถาปัตยกรรม cloud readiness security compliance AI readiness ความเสี่ยง integration lifecycle TCO | ใช้ weighted scoring ที่ตกลงน้ำหนักกับผู้บริหารก่อนให้คะแนน |
| เป้าหมายไม่ใช่ modernize มากขึ้น แต่ฉลาดขึ้น (เรียบเรียง) | วัดความสำเร็จด้วยจำนวนแอปที่ปลด ต้นทุนที่ลด และความเสี่ยงที่ลด ไม่ใช่จำนวนแอปที่ย้าย |

## หลักการสำคัญ
1. **ไม่ใช่ทุกแอปต้องย้าย** — retain และ retire เป็นคำตอบที่ถูกได้
2. **inventory ก่อนตัดสิน** — หลายแหล่ง ตัดซ้ำ ตั้งเจ้าของ
3. **คะแนนถ่วงน้ำหนัก ตกลงก่อนให้คะแนน** — ป้องกันการเถียงทีละแอป
4. **ความเสี่ยงกับคุณค่าแยกแกน** — heat map ผลกระทบธุรกิจ × ความเสี่ยงทางเทคนิค
5. **TCO หลายปี ไม่ใช่ค่า license ปีเดียว** — รวมโครงสร้าง ค่าดูแล คน และหนี้เทคนิค
6. **ลำดับตาม dependency** — แอปที่ระบบอื่นพึ่งเยอะ ต้องวางแผนทีหลังหรือแยกเป็นชิ้น

## เฟรมเวิร์ก

### เส้นทางประเมิน 7 ขั้น (จากภาพ)
Discover (inventory, auto discovery, stakeholder input) → Classify (categorize, de-duplicate, normalize) → Assess (score & evaluate, multi-dimension, risk & value) → Analyze (patterns, dependencies, redundancies) → Decide (7R, options, business impact) → Prioritize (rank & sequence, value vs effort, roadmap fit) → Execute (plan & mobilize, track & measure, realize value)

### คะแนนหลายมิติ (จากภาพ — น้ำหนักรวม 100%)
| มิติ | น้ำหนัก | ดูอะไร |
|---|---|---|
| Business | 20% | ความสำคัญธุรกิจ capability ที่รองรับ ความแตกต่าง ผลต่อรายได้และลูกค้า ความสอดคล้องกลยุทธ์ |
| Application | 15% | ตรงความต้องการ ใช้งานง่าย ขยายได้ เชื่อถือได้ ดูแลง่าย ความครบของฟีเจอร์ |
| Technology | 15% | คุณภาพสถาปัตยกรรม stack หนี้เทคนิค ความซับซ้อน integration cloud readiness |
| Operations | 10% | ค่ารัน ค่า support จำนวน incident ประสิทธิภาพ ความพร้อมใช้ |
| Risk & compliance | 15% | ความปลอดภัย compliance ความอ่อนไหวของข้อมูล ช่องโหว่ audit กฎระเบียบ |
| Data | 10% | คุณภาพ ความสำคัญ ปริมาณ lineage การใช้ master data คุณค่าต่อ AI/analytics |
| Future readiness | 15% | AI readiness ศักยภาพ automation นวัตกรรม ecosystem roadmap ผู้ขาย |
สเกล 1 (ต่ำมาก) – 5 (สูงมาก) · คะแนนรวม = Σ (คะแนน × น้ำหนัก)

### 7R ในภาพ เทียบกับแหล่งอื่น
| R ในภาพ | ความหมาย | ใช้เมื่อ | AWS | Microsoft CAF |
|---|---|---|---|---|
| Retain | เก็บไว้แบบเดิม | คุณค่าธุรกิจสูง เสี่ยงต่ำ ค่ารันต่ำ | ✓ | ✓ |
| Retire | ปลด | ไม่มีคุณค่าธุรกิจ ซ้ำซ้อน ใช้น้อย ค่าสูง | ✓ | ✓ |
| Rehost | ยกไปโครงสร้างใหม่ แก้น้อย | ต้องย้ายเร็ว ความซับซ้อนต่ำ | ✓ | ✓ |
| Replatform | ย้ายแพลตฟอร์ม ปรับบางส่วน | ความซับซ้อนกลาง ต้องการลดต้นทุน | ✓ | ✓ |
| Refactor | แก้โค้ดและสถาปัตยกรรมโดยไม่เปลี่ยนฟังก์ชันหลัก | หนี้เทคนิค ประสิทธิภาพ ต้องขยาย | ✓ | ✓ |
| Rearchitect | ออกแบบใหม่ระดับสถาปัตยกรรม | สถาปัตยกรรมเดิมแย่ ดูแลแพง ต้องขยายมาก | — (รวมใน refactor) | ✓ |
| Replace | แทนด้วย COTS/SaaS หรือสร้างใหม่ | ไม่ตรงกลยุทธ์ มีของดีกว่าในตลาด | ≈ Repurchase | ✓ (+ Rebuild แยก) |
| — | Relocate (ย้ายระดับ hypervisor) | — | ✓ | — |
→ ใช้ชุดไหนก็ได้ แต่ต้องตกลงนิยามเดียวในองค์กร

### TIME model (ทางเลือกที่สั้นกว่า สำหรับคุยกับผู้บริหาร)
Tolerate (ทนไว้ก่อน) · Invest (ลงทุนเพิ่ม) · Migrate (หาสิ่งทดแทน) · Eliminate (ปลด) — วางบนสองแกน business value × technical fit (แหล่งรองไม่ตรงกันเรื่องแกน)

### ตัวอย่าง decision matrix (จากภาพ — ข้อมูลตัวอย่าง)
| แอป | ความสำคัญ (1–5) | คะแนน | ความเสี่ยง (0–100) | TCO 3 ปี | 7R | ลำดับ |
|---|---|---|---|---|---|---|
| Order Mgmt System | 5 | 4.6 | 78 | $12.5M | Rearchitect | High |
| Customer Portal | 5 | 4.1 | 45 | $4.8M | Refactor | High |
| HR Management | 4 | 3.7 | 32 | $2.1M | Retain | Medium |
| Legacy Reporting Tool | 2 | 2.1 | 25 | $0.9M | Retire | High |
| Inventory System | 4 | 3.6 | 61 | $3.2M | Replatform | Medium |
| Old CRM | 2 | 1.8 | 70 | $1.1M | Replace | High |
| File Server App | 1 | 1.6 | 15 | $0.4M | Retire | Medium |
| Finance System | 5 | 4.3 | 52 | $6.7M | Refactor | High |
| Analytics Platform | 4 | 3.9 | 48 | $3.9M | Replatform | Medium |
| Marketing Automation | 3 | 2.5 | 28 | $0.6M | Retain | Low |

### Roadmap 4 ช่วง (จากภาพ)
0–3 เดือน quick wins (ปลดแอปคุณค่าต่ำ ตั้ง governance) → 3–6 เดือน foundation (rehost/replatform แอปสำคัญ, cloud/data/security) → 6–12 เดือน scale (refactor/rearchitect core, DevSecOps) → 12+ เดือน transform (replace/innovate, AI/analytics)

## วิเคราะห์ 5 มุม
### Business
- ประหยัดเร็วที่สุดจากการปลด ไม่ใช่การย้าย
- ทุกแอปมี TCO และ business case เทียบกันได้
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: งบ modernize ไปที่แอปที่สร้างมูลค่าจริง

### Process
- ประเมินเป็นรอบ (ปีละครั้ง) ผ่าน portfolio governance office และ ARB
- ใช้ร่วมกับ lifecycle 5 ขั้น (draft → retired) ของ [[2026-11-12-architecture-lifecycle-management]]
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: แอปใหม่ต้องบอกว่ามาแทนแอปไหน

### People
- เจ้าของแอปฝั่งธุรกิจต้องยืนยันคุณค่าและการใช้งาน
- การปลดแอปกระทบคนที่ชินกับมัน ต้องมี change management
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: ทุกแอปมีเจ้าของที่ตอบได้ว่าใช้ทำอะไร

### Technology
- dependency map (interface 8,345 ตัวในตัวอย่าง) สำคัญพอ ๆ กับรายการแอป
- cloud readiness และ AI readiness เป็นมิติหนึ่งของคะแนน
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: จำนวนแอป interface และ technology ลดลงต่อเนื่อง

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Application portfolio rationalization | การประเมินแอปทั้งพอร์ตเพื่อตัดสินว่าเก็บ ลงทุน ย้าย แทน หรือปลด | จัดตู้เสื้อผ้า: ทุกตัวต้องได้คำตอบว่าเก็บ ซ่อม หรือบริจาค | ลดต้นทุนและความซับซ้อนโดยไม่ลดความสามารถ | ปลดระบบรายงาน 3 ตัวที่ทำงานซ้ำกัน | ทำครั้งเดียวแล้วไม่ทบทวน พอร์ตก็กลับมารก |
| TIME model | การจัดกลุ่มแอปเป็น Tolerate · Invest · Migrate · Eliminate ตามคุณค่าธุรกิจและความเหมาะสมทางเทคนิค | สี่กล่องเวลาจัดบ้าน: ทนไว้ก่อน ลงทุน หาของใหม่ ทิ้ง | ภาษาสั้นที่ผู้บริหารเข้าใจเร็ว | ระบบ HR ที่ใช้ได้แต่เก่า → Tolerate | ใช้ Tolerate เป็นที่จอดถาวร |
| Weighted scoring | ให้คะแนนหลายเกณฑ์แล้วคูณน้ำหนักที่ตกลงไว้ รวมเป็นคะแนนเดียว | ให้คะแนนบ้านเช่า: ทำเล 40% ราคา 30% ขนาด 30% | ตัดสินใจโปร่งใส เทียบได้ทั้งพอร์ต | Business 20% + Tech 15% + … = 100% | ปรับน้ำหนักทีหลังเพื่อให้แอปที่อยากได้ชนะ |
| Rearchitect vs Refactor | refactor = ปรับโค้ด/โครงสร้างภายในโดยฟังก์ชันเดิม; rearchitect = ออกแบบสถาปัตยกรรมใหม่ (เช่น แยกเป็น service) | refactor = ทาสีและเดินสายไฟใหม่; rearchitect = ทุบผนังจัดห้องใหม่ | rearchitect แพงและเสี่ยงกว่ามาก ใช้กับ core ที่คุ้ม | Order Mgmt → rearchitect; Customer Portal → refactor | นิยามต่างกันตามผู้ขาย (AWS รวมสองอย่างเป็น refactor) |

ศัพท์ที่มีแล้ว: [[glossary#7R]] (โน้ตนี้เพิ่ม: ชุดคำต่างกันตาม AWS / Microsoft / ภาพ) · [[glossary#Technical debt]] · [[glossary#Capability heatmap]] · [[glossary#Unit economics]] · [[glossary#Value realization]] · [[glossary#Clean core]]

## ต้องใช้ AI ร่วมด้วยไหม
**คำตอบสั้น:** ช่วยได้มากในขั้น discover และ analyze แต่การให้น้ำหนักและตัดสิน R เป็นของคน (ความเห็น)
| งาน | AI ช่วยได้ | คนต้องทำ |
|---|---|---|
| รวม inventory จากหลายแหล่ง ตัดซ้ำ จับคู่ชื่อ | ✓ | ยืนยันกับเจ้าของ |
| อ่านโค้ดเก่าหา dependency และหนี้เทคนิค | ✓ | ตรวจตัวอย่าง |
| ร่างคะแนนแต่ละมิติจากข้อมูล | ✓ ร่าง | ตกลงน้ำหนักและคะแนนสุดท้าย |
| แนะนำ R | ✓ ร่าง | ARB ตัดสิน |
| ช่วย refactor/แปลงโค้ด | ✓ | review และ release |

**สัญญาณว่าใช้ผิดทาง:** ให้ AI ตัดสิน retire โดยไม่ถามผู้ใช้ · ใช้ AI ให้คะแนนแอปที่ไม่มีข้อมูลใช้งานจริง

## มุมวิพากษ์
- **"7R" ไม่ใช่มาตรฐานเดียว:** ชุดในภาพผสม AWS กับ Microsoft (ไม่มี relocate/rebuild, มี rearchitect, replace แทน repurchase) — ถ้าไม่ตกลงนิยาม ทีมจะเถียงกันว่า refactor กับ rearchitect ต่างกันแค่ไหน
- **ตัวเลขในภาพลงกันเกือบหมด แต่มีจุดสะดุด:** ผลรวม 7R = 1,245 (ไม่ใช่ 1,247) · "Business critical 312 (25%)" กับ "High risk 312 (25%)" และ "Retain 312" เป็นตัวเลขเดียวกันสามที่ ดูเหมือนคัดลอกซ้ำ
- **จุดที่ลงกันดี:** น้ำหนักรวม 100% · ค่ารัน $512M × 3 ปี = TCO ปัจจุบัน $1,536M · ลด $445M = 29% · value realization 445+120+185+210 = $960M · risk distribution รวม 100%
- **ตัวเลขเป้าหมายไม่มีแหล่ง:** ลดแอปซ้ำ 25–40%, ลดการโตของหนี้เทคนิค 30–60%, ส่งมอบเร็วขึ้น 30–50%, ลดค่ารัน 20–40%, ROI 3–5x, AI readiness เร็วขึ้น 50–70%
- **คะแนนถ่วงน้ำหนักดูแม่นแต่ขึ้นกับคนให้คะแนน:** ต้องมีหลักฐาน (incident, ค่าใช้จ่าย, ผู้ใช้จริง) ไม่ใช่ความเห็นของเจ้าของแอป
- **ขนาดไม่ตรงบริบทไทย:** ตัวอย่างมี 1,247 แอปและค่ารัน $512M/ปี — ใหญ่กว่าองค์กร 5 พันล้านบาทมาก (ค่ารันเกินรายได้ทั้งปีขององค์กรนั้น) ใช้แนวคิดได้ แต่ต้องย่อขนาด (อนุมาน)

## นำไปใช้
### จากหลักการสู่การปฏิบัติ
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง | ตัวชี้วัด (baseline) |
|---|---|---|---|
| ทำ inventory จาก 3 แหล่งขึ้นไป | CIO + EA | ข้อมูลไม่ครบ · ไม่ทำ = ตัดสินจากความจำ | จำนวนแอปที่มี owner + ค่าใช้จ่าย (ต้องวัด baseline ก่อน) |
| ตกลงชุด R และนิยามเดียว | ARB | เถียงนิยามไม่จบ · ไม่ทำ = ทีมใช้คำต่างกัน | — |
| ตกลงน้ำหนักคะแนนกับผู้บริหารก่อนให้คะแนน | CIO + CFO | ปรับน้ำหนักทีหลังเข้าข้าง · ไม่ทำ = เถียงทีละแอป | — |
| ปลดแอปคุณค่าต่ำก่อนใน 90 วันแรก | เจ้าของแอป + IT ops | ผู้ใช้ต่อต้าน · ไม่ทำ = จ่ายค่าดูแลต่อ | จำนวนแอปที่ปลด, ค่าใช้จ่ายที่ลด |
| ทบทวนพอร์ตปีละครั้ง | Portfolio governance office | กลายเป็นพิธีกรรม | จำนวนแอปสุทธิ (เพิ่ม − ปลด) |

**ตัวอย่างในบริบทของเรา (ตัวอย่างประกอบ):** สยามฟู้ดส์ (รายได้ 5,200 ล้านบาท — [[2026-11-13-strategy-to-capability-map]]) พบ 85 แอปจาก CMDB + บิล + ฝ่ายบัญชี; ระบบรายงาน 4 ตัวทำงานซ้ำ → retire 3 · SAP ECC → refactor สู่ clean core หรือ replace (ตัดสินด้วย TCO 5 ปี) · WMS → retain · CRM เก่า → replace ด้วย SaaS · ระบบโปรโมชันใน Excel → replace ด้วย workflow + semantic layer (ตัวเลขทั้งหมดเป็นตัวอย่าง)

**คำถามสำหรับที่ประชุม**
1. เรามีแอปกี่ตัว และกี่ตัวที่ไม่มีเจ้าของหรือไม่รู้ค่าใช้จ่าย
2. แอปไหนที่ทำงานซ้ำกับแอปอื่น
3. เราตกลงความหมายของ refactor, rearchitect, replace เหมือนกันหรือยัง
4. ถ้าปลดได้ 10 แอปใน 90 วัน จะประหยัดเท่าไร

## เล่าต่อ
**ปรับตามคนฟัง**
- คนที่รัก: เหมือนจัดบ้านก่อนย้าย ไม่ขนทุกอย่าง ทิ้งของที่ไม่ใช้ก่อน
- ทีม: ทุกแอปต้องมีเจ้าของ คะแนน และ R เดียว ก่อนเริ่มย้ายอะไร
- ผู้บริหาร: เงินที่ประหยัดเร็วที่สุดมาจากการปลดแอป ไม่ใช่การย้าย cloud

**คำถามที่คนฟังอาจถาม + แนวตอบ**
- ถาม (เข้าใจ): refactor กับ rearchitect ต่างกันยังไง → ตอบ: refactor ปรับโค้ดและโครงสร้างภายในโดยฟังก์ชันเดิม rearchitect ออกแบบสถาปัตยกรรมใหม่ แพงและเสี่ยงกว่า ใช้กับระบบ core ที่คุ้ม — แต่ละผู้ขายนิยามต่างกัน ต้องตกลงในองค์กร
- ถาม (ท้าทาย): 7R ไหนถูก AWS หรือ Microsoft → ตอบ: ไม่มีชุดไหนถูกที่สุด เลือกชุดเดียวที่ทีมเข้าใจตรงกัน และเขียนนิยามไว้
- ถาม (ท้าทาย): ปลดแอปแล้วผู้ใช้โวย → ตอบ: ตรวจการใช้จริงก่อน ให้เจ้าของธุรกิจยืนยัน และมีช่วงปิดแบบอ่านอย่างเดียวก่อนปลดจริง
- ถาม (เริ่มยังไง): ไม่มีเครื่องมือ APM → ตอบ: เริ่มจากสเปรดชีต 8 คอลัมน์ (ชื่อ เจ้าของ capability ผู้ใช้ ค่าใช้จ่าย/ปี ความเสี่ยง คะแนน R) แล้วค่อยย้ายเข้าเครื่องมือ

## ทบทวนความจำ
ทบทวนวันที่ 1, 3, 7, 30 — ปิดคำตอบแล้วลองตอบเอง (คำถามชุดนี้ถูกคัดลอกไปที่ review.md ด้วย)
1. ถาม: เส้นทางประเมินพอร์ต 7 ขั้นคืออะไร → ตอบ: Discover → Classify → Assess → Analyze → Decide → Prioritize → Execute
2. ถาม: 7R ในภาพมีอะไรบ้าง → ตอบ: retain, retire, rehost, replatform, refactor, rearchitect, replace
3. ถาม: 7R ของ AWS ต่างจากในภาพยังไง → ตอบ: AWS มี relocate และ repurchase ไม่แยก rearchitect; Microsoft CAF มี 8 ตัวรวม rebuild
4. ถาม: Microsoft CAF ให้ตัวเลขวางแผนคร่าว ๆ ว่าอย่างไร → ตอบ: ปลดราว 35%, แทนที่ราว 15%, ย้ายแบบแก้น้อยราว 50%
5. ถาม: ทำไมควรปลดแอปก่อน → ตอบ: ประหยัดเร็วที่สุด เสี่ยงต่ำ และลดของที่ต้องย้าย

## เชื่อมโยง
- [[2026-11-13-enterprise-app-modernization-blueprint]] — ภาพนี้ขยายโดเมน 2 (portfolio & 7R) ของ blueprint ผู้เขียนเดียวกัน
- [[2026-11-13-target-enterprise-architecture-layers]] — portfolio assessment มาก่อน target: รู้ว่ามีอะไรก่อนวาดว่าจะไปไหน (คือ current state ที่ภาพ target ขาด)
- [[2026-11-13-finops-financial-value-realization]] — TCO และ value realization 3 ปีในภาพนี้ใช้ภาษาเดียวกับ FinOps
- [[2026-11-13-strategy-to-capability-map]] — คะแนนมิติ Business ต้องอ้าง capability ที่แอปรองรับ
- [[2026-11-13-cio-10-questions-before-transformation]] — ข้อ 4 "ลดหรือเพิ่มความซับซ้อน" ตอบด้วยจำนวนแอปที่ปลด
- [[2026-11-12-architecture-lifecycle-management]] — คำตัดสิน R เก็บในทะเบียน และแอป retire เข้าขั้น Retired
- [[2026-11-13-thai-5b-enterprise-ops-systems-ai-readiness]] — องค์กรขนาดกลาง: ลดเหลือ 2–3 ระบบหลัก คือผลของ rationalization
- **[[2026-11-13-business-capability-value-stream-architecture]]:** ภาพก่อนหน้าในซีรีส์ (#2): เริ่มจาก capability ก่อนประเมินแอป
- **[[2026-11-13-app-modernization-executive-operating-model]]:** ภาพ #1 ใช้ 8 R (มี rebuild, repurchase) ไม่ตรงกับ 7R ในภาพนี้
- [[2026-11-16-transition-to-ea-executive-operating-tools]] — technical debt portfolio และ stop/start/continue/accelerate ใช้คู่กับ 7R
- [[2026-11-17-ea-investments-to-ebitda]] — แปลง app rationalization เป็นผลต่อ EBITDA
- [[2026-11-23-why-ea-fails-to-influence-decisions]] — use case ลดแอปซ้ำซ้อน

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->
## ภาคผนวก
### ข้อความจากภาพ
**แหล่งภาพ:** infographic แนวนอน หมายเลข "3" มุมซ้ายบน พื้นครีม แถบหัวข้อน้ำเงินเข้ม ไม่มีชื่อผู้เขียน (ความละเอียดต่ำ ตัวเล็กบางส่วนอ่านไม่ชัด)

**หัวเรื่อง:** ENTERPRISE APPLICATION PORTFOLIO ASSESSMENT & THE 7R DECISION FRAMEWORK
**หัวรอง:** Assess. Analyze. Decide. Prioritize. Modernize. · Optimize Value. Reduce Cost. Mitigate Risk. Accelerate Innovation.

#### Portfolio snapshot (example)
Total Applications 1,247 · Business Critical 312 (25%) · Redundant 245 (20%) · High Risk 312 (25%) · Modern/Cloud Native 156 (12%) · Retirement Candidates 222 (18%) · Annual Run Cost $512M · Potential Savings $145M (28%) · Technical Debt $187M · Cloud Ready 78% · AI Ready 42% · Compliance Risk High

#### 1. Portfolio assessment journey
Discover (inventory, auto discovery, stakeholder input) → Classify (categorize, de-duplicate, normalize data) → Assess (score & evaluate, multi-dimension, risk & value) → Analyze (identify patterns, dependencies, redundancies) → Decide (apply 7R framework, evaluate options, business impact) → Prioritize (rank & sequence, value vs effort, roadmap fit) → Execute (plan & mobilize, track & measure, realize value)

#### 2. Portfolio discovery & inventory
1,247 Applications · 8,345 Interfaces · 2,153 Databases · 425 Technologies · 1,156 Infrastructure Components
- Sources: CMDB/ITSM · App Scanners · Cloud Accounts · Financial Systems · Business Units · Vendor Inputs · Spreadsheets · Interviews
- Application classification: Business Applications · Technical/Utilities · Shared Services · Data/Analytics · AI/ML Applications · SaaS Applications · Custom Applications · COTS Applications · Legacy Applications

#### 3. Multi-dimension assessment framework
ดูตาราง "คะแนนหลายมิติ" ในส่วนเฟรมเวิร์ก · Scoring Scale: 1 (Very Low) – 5 (Very High) | Weighted Score = Σ (Score × Weight)

#### 4. Application risk heat map
แกนตั้ง Business Impact (Low–High) × แกนนอน Technical Risk (Low–High) จุดแอปกระจายบนพื้นสี · Legend: Extreme · High · Medium · Low · Minimal Risk

#### Risk index (example)
68 — High Risk · Distribution: Extreme (80–100) 18% · High (60–79) 27% · Medium (40–59) 28% · Low (20–39) 17% · Minimal (0–19) 10%

#### 5. The 7R decision framework
- **Retain (keep as is)** — ใช้เมื่อ high business fit, low cost to run, low technical risk, meets requirements · ประโยชน์: low cost, no disruption, quickest option · ข้อพิจารณา: may accumulate technical debt · ตัวอย่าง 312 (25%)
- **Retire (decommission)** — no business value, redundant, low usage, high cost/risk · ประโยชน์: cost savings, risk reduction, simplifies portfolio · ข้อพิจารณา: data migration, change mgmt · 222 (18%)
- **Rehost (lift & shift)** — quick migration need, low application complexity, infrastructure driven · ประโยชน์: fastest to migrate, lower infra cost · ข้อพิจารณา: no architecture improvement · 145 (12%)
- **Replatform (lift, tinker & shift)** — moderate complexity, need managed services, cost optimization · ประโยชน์: better performance, lower ops effort · ข้อพิจารณา: moderate effort · 168 (13%)
- **Refactor (modify application)** — technical debt, performance issues, scalability needs · ประโยชน์: improved quality, better performance · ข้อพิจารณา: development effort, testing required · 178 (14%)
- **Rearchitect (reimagine)** — poor architecture, high technical risk, needs scalability · ประโยชน์: future ready, highly scalable · ข้อพิจารณา: high effort, higher investment · 112 (9%)
- **Replace (buy or build)** — poor fit, high maintenance, no strategic fit, better alternatives · ประโยชน์: best capability fit, leverage innovation · ข้อพิจารณา: cost of change, vendor lock-in · 108 (9%)
- แถบ distribution (example): 25% · 18% · 12% · 13% · 14% · 9% · 9%

#### 6. Decision matrix (example)
ดูตาราง decision matrix ในส่วนเฟรมเวิร์ก

#### 7. Investment prioritization
Prioritization factors: Business Value · Risk Reduction · Cost Optimization · Strategic Alignment · Implementation Effort · Time to Value · Dependency Impact · Priority legend: High (top 20%) · Medium (next 30%) · Low (remaining 50%)

#### 8. Key insights (example)
- Application age profile: 0–5 yrs (22%) · 6–10 yrs (28%) · 11–15 yrs (25%) · >15 yrs (25%) (อ่านจากภาพ ค่าบางส่วน (อนุมาน))
- Technology obsolescence · Vendor risk exposure · Cloud readiness · AI readiness (donut charts, ค่าบางส่วน [อ่านไม่ออก])
- Top redundancies: multiple report generators · duplicate data entry apps · overlapping analytics tools
- Top cost drivers: infrastructure · licensing · maintenance & support
- Top risk areas: security vulnerabilities · unsupported technologies · compliance gaps
- Quick win opportunities: retire low usage apps · consolidate platforms · migrate to managed services

#### 9. Financial impact (3-year view)
Total Cost of Ownership: Current State (3 Yr) $1,536M · Future State (3 Yr) $1,091M · Reduction $445M (29%) · กราฟแท่ง infrastructure, applications, support & ops, licensing, total
Value realization (3 yr): Cost Savings $445M · Risk Avoidance $120M · Productivity Gain $185M · Revenue Uplift $210M · Total Value $960M

#### 10. Modernization roadmap (high level)
| | 0–3 months (quick wins) | 3–6 months (foundation) | 6–12 months (scale) | 12+ months (transform) |
|---|---|---|---|---|
| Portfolio actions | retire/decommission low value apps | rehost & replatform priority apps | refactor/rearchitect core systems | replace/innovate strategic platforms |
| Enablers | governance setup, standards & policies | platform readiness, cloud/data/security | DevSecOps & automation | AI/analytics enablement |
| Outcomes | cost reduction, risk reduction | improved agility, operational efficiency | scalability, better CX/EX | innovation, business growth |

#### 11. Governance & success metrics
- Governance: Steering Committee · Architecture Review Board · Investment Review Board · Portfolio Governance Office · Policies & Standards · Vendor Governance · Risk & Compliance Oversight
- Success metrics: Portfolio Rationalization % · Cost Savings Achieved · Risk Reduction Score · Application Modernization % · Time to Market Improvement · Business Value Realized · Stakeholder Satisfaction

#### แถบล่าง
"The 7R framework ensures the right applications are modernized, the right way, for the right reasons—maximizing business value while optimizing cost, risk, and agility." · Right Investment · Right Architecture · Right Time · Right Value · KPI legend: High · Medium · Low

**การจัดกลุ่มในภาพ**
| ตำแหน่ง | กลุ่ม | ความหมาย |
|---|---|---|
| บน | journey 7 ขั้น + snapshot | กระบวนการและภาพรวมพอร์ต |
| กลางบน | discovery, multi-dimension, heat map, risk index | การประเมิน |
| กลาง | 7R, decision matrix, prioritization | การตัดสินใจ |
| ล่าง | insights, financial impact, roadmap, governance | ผลและการกำกับ |

### โครงสร้างภาพ
- **ประเภทโครง:** กระบวนการ (journey) + dashboard ตัวอย่างหลายแผง
- **ความสัมพันธ์:** discover → assess → decide (7R) → prioritize → roadmap → วัดผลการเงินและ governance
- **ลำดับการอ่าน:** หัวเรื่อง → snapshot → 1 ถึง 11 ตามหมายเลข → แถบล่าง
- **ข้อความสำคัญ:** แผง 5 (7R) ตรงกลาง และประโยคแถบล่าง

**สิ่งที่ภาพเพิ่มจากข้อความ:** น้ำหนักคะแนนต่อมิติ ตัวอย่าง decision matrix การกระจาย 7R และ roadmap 4 ช่วง

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| ชุด 7R | ⚠️ ไม่ใช่มาตรฐานเดียว: AWS = retire, retain, rehost, relocate, replatform, repurchase, refactor · Microsoft CAF = 8 ตัว (retire, retain, rehost, replatform, refactor, rearchitect, rebuild, replace) · ภาพ = 7 ตัวแบบผสม | ปฐมภูมิ: [AWS Prescriptive Guidance](https://docs.aws.amazon.com/prescriptive-guidance/latest/large-migration-guide/migration-strategies.html) · [Microsoft CAF — rationalize](https://learn.microsoft.com/sv-se/azure/cloud-adoption-framework/digital-estate/rationalize) |
| ตัวเลขวางแผนคร่าว ๆ ของ Microsoft: retire ~35%, replace ~15%, migrate ~50% | ✅ ผ่านผลค้นหาที่อ้างหน้า Microsoft (ยังไม่ได้เปิดหน้าโดยตรง) | [Microsoft — cloud adoption journey](https://learn.microsoft.com/en-ca/azure/cloud-adoption-framework/adopt/cloud-adoption) |
| TIME model (Tolerate, Invest, Migrate, Eliminate) | ✅ ผ่านแหล่งรอง · ⚠️ แกนและผู้คิดค้นยังไม่ตรงกันระหว่างแหล่ง | [LeanIX](https://www.leanix.net/en/download/applying-the-gartner-time-framework-for-application-rationalization) · [Netguru](https://www.netguru.com/blog/application-portfolio-rationalization-guide) |
| องค์กรใหญ่มี 1,000–10,000+ แอป | ⚠️ ไม่มีแหล่ง | — |
| ตัวเลขเป้าหมาย (ลดแอปซ้ำ 25–40%, ROI 3–5x, ฯลฯ) | ⚠️ ไม่มีแหล่ง | — |
| ผลรวม 7R: 312+222+145+168+178+112+108 | ❌ = 1,245 ไม่ใช่ 1,247 (ต่างกัน 2) | ตรวจเลขในภาพเอง |
| 312 ปรากฏสามที่ (business critical, high risk, retain) | ⚠️ น่าจะคัดลอกซ้ำ | ตรวจเลขในภาพเอง |
| น้ำหนัก 7 มิติรวม 100% · TCO $512M×3 = $1,536M · ลด $445M (29.0%) · value $960M · savings $145M/$512M = 28% | ✅ ลงกันภายใน | ตรวจเลขในภาพเอง |

### แหล่งอ้างอิง
- Infographic #3 + โพสต์ LinkedIn ที่ผู้ใช้ส่ง (ไม่ทราบผู้เขียน)
- AWS Prescriptive Guidance — migration strategies
- Microsoft Cloud Adoption Framework — rationalize the digital estate; cloud adoption journey
- LeanIX, Netguru — TIME model
