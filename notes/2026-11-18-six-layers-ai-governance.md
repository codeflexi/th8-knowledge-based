---
title: AI governance 6 ชั้น — รู้ว่ามี AI อะไร ก่อนเขียนนโยบาย
source: infographic "6 Layers for AI Governance" (ภาพวาดดินสอสีบนกระดาษเก่า ไม่ระบุผู้วาด) + โพสต์ LinkedIn ที่ให้เครดิต Ashley Nicholson (โพสต์มีโฆษณาหลักสูตรรับรอง AI สำหรับผู้นำแทรกอยู่)
source_date: unknown
captured: 2026-11-18
type: infographic
tags: [#AI-governance, #AI-inventory, #model-risk, #human-in-the-loop, #compliance]
related: [[2026-11-12-ai-governance-raci-who-owns-ai]], [[2026-11-17-eaga-constitutional-governance-architecture]], [[2026-11-17-enterprise-ai-data-leak-points]], [[2026-11-18-enterprise-ai-platform-before-use-cases]], [[2026-11-17-ai-replayability]], [[2026-11-17-self-service-data-platform-ai-agents]], [[2026-11-18-ai-agent-operating-foundation]], [[2026-11-18-ai-governance-architecture-discipline]], [[2026-11-19-ai-governance-map-6-layers]], [[2026-11-20-enterprise-agentops-security-observability-governance]], [[2026-11-23-governance-stack-reliable-ai-agents]], [[2026-11-23-ai-governance-target-operating-model]], [[2026-11-23-ai-data-lineage-provenance-trust]], [[2026-12-02-ai-governance-risk-assurance-compliance-audit]], [[2026-12-03-data-governance-to-ai-governance]]
---

# AI governance 6 ชั้น — รู้ว่ามี AI อะไร ก่อนเขียนนโยบาย

**Infographic:** [six-layers-ai-governance.html](../assets/six-layers-ai-governance.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

**Replica:** [six-layers-ai-governance-replica.html](../assets/six-layers-ai-governance-replica.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

<!-- ═══ ชั้น 1: สรุปหน้าเดียว ═══ -->
## สรุปหน้าเดียว
**แก่นในประโยคเดียว:** หลายองค์กรเริ่ม AI governance จากการเขียนนโยบาย แต่นโยบายจะใช้ได้จริงก็ต่อเมื่อมีฐาน 5 ชั้นรองรับ คือรู้ว่ามี AI อะไร ข้อมูลเชื่อได้ ปิดการเข้าถึงข้อมูล ทดสอบโมเดล และกำหนดว่าใครเป็นคนตัดสิน ส่วน compliance และ audit เป็นชั้นสุดท้าย
**ภาพเปรียบ:** ตรวจสภาพรถประจำปีที่ ตรอ. ใบผ่านตรวจออกได้ในไม่กี่นาที แต่รถจะผ่านได้ก็ต้องมีเล่มทะเบียนตรงกับตัวรถ เบรกและไฟใช้ได้ และมีคนขับที่มีใบขับขี่ ถ้าไม่รู้ด้วยซ้ำว่าบริษัทมีรถกี่คัน ใบตรวจก็ไม่มีความหมาย
**จำ 3 ข้อ**
1. **นับก่อนคุม** — ทำ AI inventory ให้ครบ รวมถึง shadow AI ที่พนักงานใช้เอง แล้วแบ่งระดับความเสี่ยงและระบุเจ้าของ
2. **ฐานคือข้อมูลกับโมเดล** — lineage คุณภาพ bias การเข้าถึง แล้วทดสอบโมเดลก่อนและหลังใช้งานจริง
3. **คนรับผิด ไม่ใช่ AI** — กำหนดว่าใครทบทวน ใครสั่งหยุดหรือ override ได้ แล้วเก็บ log ไว้ให้ audit
**คำช่วยจำ:** "นับ · กรอง · กั้น · ทดสอบ · ตัดสิน · ตรวจ"
**ภาพรวมเป็นขั้นตอน:** AI Inventory → Data Foundation → Data Security & Access → Model Assurance → Human Oversight → Compliance & Audit
**Think on Your Feet (60–90 วินาที)** — โครง: Problem → Cause → Solution
> พอพูดถึง AI governance หลายองค์กรเริ่มจากการเขียนนโยบาย… ปัญหาคือนโยบายสวยแต่ใช้จริงไม่ได้ เพราะไม่มีใครตอบได้ว่าตอนนี้ทีมใช้ AI กี่ตัว ใช้ข้อมูลอะไร ใครเป็นเจ้าของ… สาเหตุคือข้ามฐานไป เหมือนจะขอใบตรวจสภาพรถ ทั้งที่ยังไม่รู้ว่าบริษัทมีรถกี่คัน… ทางแก้คือไล่จากบนลงล่าง นับ AI ทุกตัว ดูข้อมูลที่ป้อนเข้าไป ปิดการเข้าถึง ทดสอบโมเดล กำหนดคนที่มีอำนาจสั่งหยุด แล้วค่อยทำ audit… ลองถามทีมดูว่าตอนนี้ใช้ AI อยู่กี่ตัว ถ้าตอบไม่ได้ ก็เริ่มจากตรงนั้น
**ทำพรุ่งนี้ได้เลย:** ส่งแบบฟอร์มสั้น ๆ ให้หัวหน้าทุกฝ่าย ถาม 4 อย่าง: ใช้เครื่องมือ AI อะไร ใส่ข้อมูลอะไรเข้าไป ใครเป็นคนดูแล และเอาผลไปใช้ตัดสินเรื่องอะไร
**⚠️ ข้อควรระวัง:** "compliance เป็นแค่ 10% สุดท้าย" เป็นความเห็นของผู้เขียน ไม่มีข้อมูลรองรับ · องค์กรไทยต้องดู PDPA และร่าง พ.ร.บ. AI ของไทย (ETDA เปิดรับฟังความเห็นฉบับใหม่ ก.ค. 2569) มากกว่า GDPR ซึ่งเป็นกฎหมาย EU

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## ต้นฉบับพูดว่า vs ตีความ
**ตอบคำถาม:** AI governance ต้องสร้างอะไรบ้าง และควรเริ่มจากตรงไหน · **ทำไมตอนนี้:** พนักงานใช้ AI เองแพร่หลายแล้ว และกฎหมายทั้ง EU และไทยกำลังเริ่มใช้แนวทางกำกับตามระดับความเสี่ยง
| ต้นฉบับพูดว่า | เราตีความว่า |
|---|---|
| คนส่วนใหญ่คิดว่า governance คือ compliance และเอกสาร แต่นั่นเป็นแค่ 10% สุดท้าย | เอกสารเขียนเสร็จเร็ว ส่วนที่ใช้เวลาคือระบบและข้อมูลที่ทำให้เอกสารเป็นจริง |
| ถ้าไม่รู้ว่าทีมใช้ AI อะไร ก็กำกับไม่ได้ | AI inventory เป็นงานแรกและเป็นตัวเปลี่ยนบทสนทนาจาก "ต้องทำอะไรสักอย่าง" เป็น "นี่คือรายการที่ต้องดู" |
| ข้อมูลเข้าไม่ดี ผลก็ไม่ดี | governance ของ AI ส่วนใหญ่คือ data governance ที่ทำให้จริงจัง |
| AI รับผิดชอบเองไม่ได้ | ต้องระบุคนที่ตัดสินใจและคนที่มีอำนาจ override ไว้เป็นชื่อ |
| เริ่มจากบนลงล่าง | ลำดับลงมือทำ ไม่ได้แปลว่าชั้นล่างรอได้ (ความเห็น) งานเสี่ยงสูงต้องมี human oversight ตั้งแต่วันแรก |

## หลักการสำคัญ
1. **มองไม่เห็นก็คุมไม่ได้** — inventory รวม shadow AI ระบบที่ซื้อมา และ LLM wrapper ทุกตัว
2. **แบ่งระดับก่อนลงแรง** — risk tiering บอกว่าระบบไหนต้องผ่านครบ 6 ชั้น และระบบไหนพอแค่ลงทะเบียน
3. **ข้อมูลเป็นต้นเหตุของปัญหาส่วนใหญ่** — ต้องรู้ที่มา คุณภาพ ความสด และ bias ของข้อมูล
4. **ทดสอบต่อเนื่อง ไม่ใช่ครั้งเดียว** — benchmark ก่อนใช้งาน และเฝ้าดู drift หลังใช้งาน
5. **อำนาจต้องเป็นชื่อคน** — คนทบทวน ทางยกระดับเรื่อง คนที่ override ได้ และผัง accountability
6. **audit ได้เพราะมี log** — ไม่ใช่เพราะมีนโยบาย

## เฟรมเวิร์ก
**6 ชั้น (เรียงจากบนลงล่างตามภาพ):**
| ชั้น | 5 องค์ประกอบในภาพ | คำถามที่ชั้นนี้ตอบ |
|---|---|---|
| 1 AI Inventory | Shadow AI Detection · System Classification · Risk Tiering · Ownership Assignment · Model Registry | เรามี AI อะไร เสี่ยงแค่ไหน ใครเป็นเจ้าของ |
| 2 Data Foundation | Source Tracking · Lineage Mapping · Quality Validation · Freshness Monitoring · Data Bias Screening | ข้อมูลที่ป้อนเข้าไปเชื่อได้ไหม |
| 3 Data Security & Access | Encryption · Anonymization · Role-Based Access · Least Privilege · Key Management | ใครเข้าถึงข้อมูลอะไรได้ |
| 4 Model Assurance | Model Cards · Performance Benchmarks · Fairness Testing · Red-Teaming · Drift Detection | โมเดลทำงานดี ยุติธรรม และทนการโจมตีไหม |
| 5 Human Oversight | Decision Review · Escalation Paths · Override Authority · Output Validation · Accountability Mapping | ใครตัดสิน ใครสั่งหยุดได้ |
| 6 Compliance & Audit | NIST AI Risk Management Framework · GDPR Alignment · Policy Enforcement · Incident Reporting · Audit Trails | พิสูจน์ได้ไหมว่าทำตามกฎ |

## วิเคราะห์ 5 มุม
- **Business:** ช่วยให้ขยาย AI ได้เร็วขึ้น เพราะผ่านการอนุมัติด้วยเกณฑ์เดียวกัน ลดความเสี่ยงค่าปรับและข่าวเสีย
- **Process:** ต้องมีจุดลงทะเบียน AI ใหม่ในกระบวนการจัดซื้อและขออนุมัติโครงการ ไม่งั้น inventory จะล้าสมัยทันที
- **People:** ต้องมี model owner ต่อระบบ และคนที่มีอำนาจ override ซึ่งรู้ตัวว่ามีอำนาจนั้น
- **Technology:** data catalog/lineage, IAM, model registry, eval และ monitoring, log ที่เก็บ prompt และผลลัพธ์
- **Life:** ลูกค้าและพนักงานมีช่องทางโต้แย้งเมื่อ AI ตัดสินผิด
**ถ้าทำได้ จะเห็นอะไรเปลี่ยน:** ถามว่า "ตอนนี้ใช้ AI กี่ตัว ตัวไหนเสี่ยงสูง ใครดูแล" แล้วตอบได้ภายในห้านาที

## อภิธานศัพท์
**คำใหม่**
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Model card | เอกสารสั้นประจำโมเดล: ใช้ทำอะไร ข้อมูลที่ใช้ฝึก ผลทดสอบ ข้อจำกัด | ฉลากยาที่บอกสรรพคุณ ขนาด และข้อห้ามใช้ | คนใช้และ auditor รู้ขอบเขตโดยไม่ต้องอ่านโค้ด | โมเดลคัดกรองสินเชื่อ ระบุว่าไม่ใช้กับลูกค้านิติบุคคล | เขียนครั้งเดียวแล้วไม่อัปเดตเมื่อโมเดลเปลี่ยน |
| Fairness testing / Data bias screening | ทดสอบว่าผลของโมเดลหรือข้อมูลเอียงต่อกลุ่มใดกลุ่มหนึ่ง | ตรวจว่ากรรมการให้คะแนนผู้สมัครจากต่างจังหวัดต่ำกว่าโดยไม่มีเหตุผลไหม | ลดความเสี่ยงร้องเรียนและการเลือกปฏิบัติ | เทียบอัตราอนุมัติตามจังหวัดหรืออายุ | ตัดคอลัมน์อ่อนไหวทิ้งแล้วคิดว่าจบ ทั้งที่ตัวแปรอื่นยังแทนได้ |
| Override authority | สิทธิ์ของคนที่ระบุชื่อไว้ในการเปลี่ยนหรือหยุดผลของ AI | ผู้จัดการสาขาที่มีสิทธิ์ยกเลิกรายการที่เครื่องอนุมัติไปแล้ว | มีคนรับผิดชอบชัดเจนเมื่อ AI ผิด | เจ้าหน้าที่สินเชื่อปฏิเสธเคสที่โมเดลแนะนำให้อนุมัติ พร้อม reason code | มีสิทธิ์บนกระดาษแต่ไม่มีปุ่มหรือเวลาให้ใช้จริง |
| NIST AI RMF | กรอบบริหารความเสี่ยง AI ของสถาบัน NIST สหรัฐฯ ใช้โดยสมัครใจ มี 4 ฟังก์ชัน Govern · Map · Measure · Manage | คู่มือมาตรฐานที่ไม่บังคับ แต่หลายองค์กรเลือกใช้เป็นแม่แบบ | ใช้เป็นโครงเช็กลิสต์ governance ได้ แม้ไม่มีกฎหมายบังคับ | ใช้ 4 ฟังก์ชันเป็นหัวข้อของคู่มือ AI ภายใน | เข้าใจผิดว่าเป็นกฎหมาย หรือคิดว่าใช้แล้วผ่านกฎหมายไทยอัตโนมัติ |

**คำที่มีแล้ว**
- [[glossary#AI inventory]] — ภาพนี้แตกเป็น 5 งานย่อย: ตรวจหา shadow AI, จัดประเภท, แบ่งระดับความเสี่ยง, ระบุเจ้าของ, model registry
- [[glossary#Shadow AI]] — ภาพนี้วางการตรวจหา shadow AI เป็นงานแรกของ governance
- [[glossary#Risk appetite / Risk tier]] · [[glossary#Model registry]] · [[glossary#Data catalog / Lineage]] · [[glossary#Least privilege (สำหรับ agent)]] · [[glossary#Red teaming]] · [[glossary#Model drift]] · [[glossary#Human-in-the-loop / Approval gate]] · [[glossary#RACI]]

## ต้องใช้ AI ร่วมด้วยไหม
**คำตอบสั้น:** ช่วยได้ (ความเห็น) — ใช้ AI ช่วยหา shadow AI จาก log การใช้เว็บและค่าใช้จ่าย ช่วยร่าง model card และสรุป log สำหรับ audit แต่การแบ่งระดับความเสี่ยงและการกำหนดอำนาจ override ต้องเป็นคนตัดสิน
| งาน | AI ช่วยได้ไหม | หมายเหตุ |
|---|---|---|
| หา AI ที่ใช้อยู่ | ได้ | วิเคราะห์ proxy log, บิลบัตรเครดิตบริษัท, SaaS ที่ลงทะเบียน |
| ร่าง model card | ได้ | ต้องให้ model owner ตรวจ |
| แบ่งระดับความเสี่ยง | ช่วยร่าง | คนตัดสินตามเกณฑ์ที่องค์กรกำหนด |
| สั่ง override | ไม่ควร | เป็นอำนาจของคน |
**สัญญาณเตือน:** ใช้ AI ประเมินความเสี่ยงของ AI แล้วไม่มีใครเซ็นรับ

## มุมวิพากษ์
- **ไม่เหมาะเมื่อ:** องค์กรเล็กที่ใช้ AI แค่ผ่านเครื่องมือสำเร็จรูป 2–3 ตัว ทำครบ 6 ชั้นเป็นภาระเกินไป แค่ inventory, นโยบายห้ามใส่ข้อมูลลูกค้า และคนดูแลก็พอ (ความเห็น)
- **ข้อโต้แย้งที่แรงที่สุด:** ในธุรกิจที่มีหน่วยงานกำกับ (ธนาคาร ประกัน) compliance ไม่ใช่ชั้นสุดท้าย ข้อกำหนดของ regulator เป็นตัวกำหนดว่าชั้นอื่นต้องลึกแค่ไหน ควรอ่านข้อกำหนดก่อนแล้วสร้างฐานให้ตอบโจทย์
- **ความเห็น vs หลักฐาน:** "90/10" และ "compliance ง่ายที่สุด" เป็นประสบการณ์ของผู้เขียน ไม่มีตัวเลขรองรับ
- **ผลประโยชน์ทับซ้อน:** โพสต์แทรกโฆษณาหลักสูตรรับรอง AI สำหรับผู้นำ
- **สิ่งที่ภาพไม่ได้พูด:** ค่าใช้จ่าย, ความเสี่ยงจาก vendor/ผู้ให้บริการโมเดล, การยกเลิกหรือปลดระวาง AI, ช่องทางให้ลูกค้าโต้แย้ง

## นำไปใช้
**คำถามสำหรับประชุมพรุ่งนี้**
1. ตอนนี้องค์กรใช้ AI กี่ตัว รวมที่พนักงานสมัครใช้เอง
2. ระบบไหนใช้ผลไปตัดสินเรื่องลูกค้าหรือพนักงานโดยตรง
3. ถ้า AI ตัวหนึ่งตอบผิดพรุ่งนี้ ใครมีสิทธิ์สั่งหยุด และรู้ตัวหรือยัง
4. เรามี log พอจะย้อนดูได้ไหมว่า AI ตอบอะไรไปเมื่อเดือนที่แล้ว

**จากหลักการสู่การปฏิบัติ**
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง (รวมถ้าไม่ทำ) | ตัวชี้วัด |
|---|---|---|---|
| ทำ AI inventory และให้ลงทะเบียนตอนจัดซื้อ | CIO / หัวหน้า EA | ถ้าไม่ทำ ข้อมูลลูกค้ารั่วผ่านเครื่องมือที่ไม่มีใครรู้ | % ระบบ AI ที่มีเจ้าของและระดับความเสี่ยง (ต้องวัด baseline ก่อน) |
| แบ่ง 3 ระดับความเสี่ยงและกำหนดชั้นที่ต้องผ่านต่อระดับ | คณะทำงาน AI + risk | ถ้าไม่ทำ งานเล็กติดขั้นตอนเท่างานใหญ่ | เวลาอนุมัติ use case ตามระดับ |
| ระบุคนมีอำนาจ override ต่อระบบเสี่ยงสูง | เจ้าของกระบวนการธุรกิจ | ถ้าไม่ทำ AI ผิดแล้วไม่มีใครกล้าหยุด | % ระบบเสี่ยงสูงที่มีผู้ override ระบุชื่อ |
| เก็บ log prompt/ผลลัพธ์/การ override | ทีม platform | ถ้าไม่ทำ audit ไม่ได้ ตอบ regulator ไม่ได้ | % ระบบที่ย้อนดูได้ 90 วัน |

**ตัวอย่างในบริบทผู้ใช้ (สมมติ):** ธนาคารขนาดกลางสำรวจแล้วพบ AI 37 ตัว ในจำนวนนี้ 21 ตัวเป็นเครื่องมือที่พนักงานสมัครใช้เอง ทีม EA จัดระดับ: chatbot ภายในเป็นความเสี่ยงต่ำ ส่วนโมเดลคัดกรองสินเชื่อเป็นความเสี่ยงสูง ต้องมี model card ทดสอบ fairness ตามจังหวัด และมีเจ้าหน้าที่ override พร้อม reason code ทุกเดือนส่งรายงาน override และ drift ให้คณะกรรมการ (ตัวเลขสมมติ)

## เล่าต่อ
- **คนในบ้าน:** เหมือนจะขอใบตรวจสภาพรถ ต้องรู้ก่อนว่ามีรถกี่คัน เบรกใช้ได้ไหม และใครเป็นคนขับ
- **ทีมงาน:** เริ่มจากบอกว่าแต่ละคนใช้ AI ตัวไหน ใส่ข้อมูลอะไรเข้าไป ไม่ได้จะห้าม แต่ต้องรู้ก่อนถึงจะช่วยกันดูแลได้
- **ผู้บริหาร:** นโยบาย AI ที่ไม่มี inventory, log และคนรับผิด ใช้ตอบ regulator ไม่ได้ ขอเวลา 4 สัปดาห์ทำ inventory และแบ่งระดับความเสี่ยง

**คำถามที่คนฟังอาจถาม + แนวตอบ**
1. *ทำไมไม่เริ่มจากนโยบาย* — เริ่มพร้อมกันได้ แต่นโยบายที่ไม่รู้ว่ากำลังคุมอะไรจะเขียนกว้างจนบังคับใช้ไม่ได้
2. *องค์กรเล็กต้องทำครบ 6 ชั้นไหม* — ไม่ต้อง ทำ inventory, ห้ามใส่ข้อมูลอ่อนไหว และมีคนดูแลก่อน แล้วเพิ่มชั้นตามระดับความเสี่ยง
3. *GDPR เกี่ยวกับเราไหม* — เกี่ยวเมื่อประมวลผลข้อมูลคนใน EU ส่วนในไทยให้ดู PDPA และติดตามร่าง พ.ร.บ. AI
4. *จะเริ่มสัปดาห์นี้ทำอะไร* — ส่งแบบฟอร์ม 4 คำถามให้ทุกฝ่าย แล้วรวมเป็นตารางเดียว

## ทบทวนความจำ
1. 6 ชั้นเรียงอย่างไร → Inventory → Data Foundation → Security & Access → Model Assurance → Human Oversight → Compliance & Audit
2. งานแรกของ AI Inventory คืออะไร → ตรวจหา shadow AI และลงทะเบียนทุกตัว
3. ทำไม AI รับผิดเองไม่ได้ → ต้องมีคนที่ระบุชื่อเป็นผู้ตัดสินและผู้ override
4. NIST AI RMF มี 4 ฟังก์ชันอะไร → Govern, Map, Measure, Manage (ใช้โดยสมัครใจ)
5. ทำไมองค์กรไทยดู GDPR อย่างเดียวไม่พอ → ต้องดู PDPA และร่าง พ.ร.บ. AI ของไทย

## เชื่อมโยง
- [[2026-11-12-ai-governance-raci-who-owns-ai]] — ชั้น 5 Human Oversight คือ RACI ในโน้ตนั้นที่ลงไปถึงระดับคน
- [[2026-11-17-eaga-constitutional-governance-architecture]] — ชั้น 3 และ 6 ในรูปด่านที่ agent ต้องผ่านพร้อมหลักฐาน
- [[2026-11-17-enterprise-ai-data-leak-points]] — ชั้น 3 ในมุมจุดรั่วของข้อมูล
- [[2026-11-18-enterprise-ai-platform-before-use-cases]] — governance ควรอยู่ใน platform ไม่ใช่ checklist รายโครงการ
- [[2026-11-17-ai-replayability]] — ชั้น 6 Audit Trails ต้องย้อนเล่นซ้ำได้
- [[2026-11-17-self-service-data-platform-ai-agents]] — ชั้น 2 Data Foundation ในรูปเครื่องมือ
- [[2026-11-18-ai-agent-operating-foundation]] — มุมมองทั้งองค์กร ส่วนโน้ตนี้ลงระดับ agent หนึ่งตัวขณะทำงาน
- [[2026-11-18-ai-governance-architecture-discipline]] — มองจากระดับชั้นงาน ส่วนโน้ตนี้มองจากจุดตัดสินใจและสถาปัตยกรรม ทั้งสองบอกตรงกันว่า compliance ไม่ใช่จุดเริ่ม
- [[2026-11-19-ai-governance-map-6-layers]] — 6 ชั้นอีกชุดในระดับองค์กร (เทียบในเฟรมเวิร์ก)
- [[2026-11-20-enterprise-agentops-security-observability-governance]] — governance ระดับองค์กร โน้ตนี้คือ governance ระดับ runtime ของ agent แต่ละตัว
- [[2026-11-23-ai-governance-vs-ai-security-agents]] — AI inventory เป็นหนึ่งในฐานร่วมของ governance และ security
- [[2026-11-23-governance-stack-reliable-ai-agents]] — ชั้นข้อมูลและการเข้าถึงในระดับองค์กร
- [[2026-11-23-ai-governance-target-operating-model]] — ชั้นของ AI governance เทียบกับ 3 ชั้นของ TOM
- [[2026-11-23-ai-data-lineage-provenance-trust]] — ชั้นข้อมูลในกรอบ AI governance
- [[2026-12-02-ai-governance-risk-assurance-compliance-audit]] — นับ AI ให้ครบก่อน แล้วค่อยถึง compliance
- [[2026-12-03-data-governance-to-ai-governance]] — "นับ AI ให้ครบก่อน" ตรงกับการเริ่มที่ AI inventory

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->

## ภาคผนวก
### ข้อความจากภาพ
**ชื่อ:** 6 Layers for AI Governance
**ไอคอนด้านบน:** เอกสารกลางวงจรเชื่อมต่อ (สื่อถึงทะเบียน/ข้อมูล)
#### ชั้น 1 (ม่วง) AI Inventory
Shadow AI Detection · System Classification · Risk Tiering · Ownership Assignment · Model Registry
#### ชั้น 2 (ชมพู) Data Foundation
Source Tracking · Lineage Mapping · Quality Validation · Freshness Monitoring · Data Bias Screening
#### ชั้น 3 (ส้มพีช) Data Security & Access
Encryption · Anonymization · Role-Based Access · Least Privilege · Key Management
#### ชั้น 4 (เขียวอ่อน) Model Assurance
Model Cards · Performance Benchmarks · Fairness Testing · Red-Teaming · Drift Detection
#### ชั้น 5 (เขียวมิ้นต์) Human Oversight
Decision Review · Escalation Paths · Override Authority · Output Validation · Accountability Mapping
#### ชั้น 6 (น้ำเงินม่วง) Compliance & Audit
NIST AI Risk Management Framework · GDPR Alignment · Policy Enforcement · Incident Reporting · Audit Trails

**โครงสร้างภาพ:** กองแผ่นวงกลม 6 แผ่นซ้อนกันแบบเค้ก/กองเหรียญ วาดด้วยดินสอสีบนพื้นกระดาษเก่า แต่ละแผ่นมีชื่อชั้นกลางพร้อมไอคอน และป้าย 5 ป้ายเรียงรอบขอบ ลูกศรเล็กชี้ลงจากชั้นบนไปชั้นล่างตรงกลาง สื่อว่า "เริ่มจากบนแล้วไล่ลง" (ตรงกับโพสต์) จุดเน้นอยู่ที่ชั้นบนสุดซึ่งมีไอคอนทะเบียนใหญ่ ส่วน compliance อยู่ฐานล่าง (อนุมาน: วางเป็นฐานด้วยรูปทรง แต่ผู้เขียนบอกว่าเป็นขั้นสุดท้าย)
**สิ่งที่ภาพเพิ่มจากข้อความ:** 30 องค์ประกอบย่อย (โพสต์พูดแค่ระดับชั้น) เช่น freshness monitoring, key management, model cards, incident reporting

### ตรวจข้อเท็จจริง
| ข้อความ | ผล | แหล่ง |
|---|---|---|
| NIST AI RMF ใช้โดยสมัครใจ มี Govern/Map/Measure/Manage | ✅ ยืนยัน — ออก 26 ม.ค. 2023, มี Generative AI Profile (NIST-AI-600-1, ก.ค. 2024) และกำลังถูกปรับปรุงตาม White House AI Action Plan | [NIST (ต้นทาง)](https://www.nist.gov/itl/ai-risk-management-framework) |
| GDPR Alignment เป็นชั้น compliance หลัก | ⚠️ บริบท — GDPR ใช้กับข้อมูลคนใน EU องค์กรไทยต้องดู PDPA เป็นหลัก | (ความเห็น) |
| ไทยมีกฎหมาย AI | ⚠️ ยังเป็นร่าง — ETDA เผยแพร่ร่าง พ.ร.บ. ปัญญาประดิษฐ์ฉบับใหม่ 2 ก.ค. 2569 รับฟังความเห็นราว 30 วัน แนวทางตามระดับความเสี่ยง มีผลนอกอาณาเขต; ยังไม่พบว่าผ่านสภา | [Tilleke & Gibbins (สำนักกฎหมาย)](https://www.tilleke.com/insights/thailand-releases-new-draft-artificial-intelligence-act) |
| (บริบทเพิ่ม) EU AI Act เลื่อนกฎ high-risk | ⚠️ ข้อตกลงชั่วคราว 7 พ.ค. 2569: Annex III → 2 ธ.ค. 2027, Annex I → 2 ส.ค. 2028; ยังไม่พบยืนยันการประกาศใน Official Journal | [Gibson Dunn](https://www.gibsondunn.com/eu-ai-act-omnibus-agreement-postponed-high-risk-deadlines/) · [Sidley](https://datamatters.sidley.com/2026/06/22/eu-lawmakers-reach-provisional-agreement-to-delay-key-eu-ai-act-obligations/) |
| compliance เป็น 10% สุดท้าย | ⚠️ ความเห็นผู้เขียน ไม่มีข้อมูลรองรับ | — |

### แหล่งที่มา
- ภาพและโพสต์ที่ผู้ใช้แปะมา (เครดิต Ashley Nicholson ในโพสต์)
- ตรวจ ณ 18 พ.ย. 2569
