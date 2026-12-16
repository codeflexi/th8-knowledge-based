---
title: Decision architecture — ข้อมูลไม่สร้างมูลค่า จนกว่าจะเปลี่ยนการตัดสินใจ
source: infographic + โพสต์ LinkedIn "AI-Era Enterprise Architecture Series Part 05 — Why Decision Architecture May Become the Most Strategic Enterprise Capability" — Gaitsewe Lenepa (ซีรีส์ AIEAF™)
source_date: unknown
captured: 2026-11-19
type: infographic
tags: [#decision-architecture, #enterprise-architecture, #decision-intelligence, #decision-rights, #AI-governance]
related: [[2026-11-18-ai-governance-architecture-discipline]], [[2026-11-17-ea-decision-ready-advice]], [[2026-11-17-decision-models-plus-llms]], [[2026-11-18-retail-decision-authority-engineering]], [[2026-11-12-ai-governance-raci-who-owns-ai]], [[2026-11-18-ai-agent-operating-foundation]], [[2026-11-19-value-stream-in-enterprise-architecture]], [[2026-11-19-capability-centric-enterprise]], [[2026-11-19-strategic-information-architecture]], [[2026-11-19-strategic-governance-architecture]], [[2026-11-19-government-intelligence-value-chain]], [[2026-12-02-ai-governance-policy-to-implementation-decision-architecture]], [[2026-12-13-office-of-ceo-management-system]], [[2026-12-13-aieaf-six-layer-framework]], [[2026-12-16-enterprise-influence-seven-principles]]
---

# Decision architecture — ข้อมูลไม่สร้างมูลค่า จนกว่าจะเปลี่ยนการตัดสินใจ

**Infographic:** [decision-architecture-strategic-capability.html](../assets/decision-architecture-strategic-capability.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

**Replica:** [decision-architecture-strategic-capability-replica.html](../assets/decision-architecture-strategic-capability-replica.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

<!-- ═══ ชั้น 1: สรุปหน้าเดียว ═══ -->
## สรุปหน้าเดียว
**แก่นในประโยคเดียว:** องค์กรออกแบบ application ข้อมูล platform และกระบวนการมาหลายสิบปี แต่แทบไม่มีใครออกแบบ "การตัดสินใจ" ทั้งที่กลยุทธ์ถูกทำให้เกิดจริงผ่านการตัดสินใจ decision architecture กำหนดว่ามีการตัดสินใจอะไร ใครตัดสิน ใช้ข้อมูลอะไร AI มีส่วนแค่ไหน มี control อะไร และเรียนรู้จากผลอย่างไร มันคือจุดที่ intelligence กลายเป็นมูลค่า
**ภาพเปรียบ:** ห้องควบคุมการบิน (ATC) มีเรดาร์และข้อมูลอากาศครบ แต่สนามบินปลอดภัยได้เพราะมีกติกาชัดว่าใครอนุญาตให้ขึ้นลงทางวิ่งไหน ระบบช่วยแนะนำ ใครมีอำนาจสั่ง และทุกคำสั่งถูกบันทึกไว้ทบทวน ข้อมูลอย่างเดียวไม่ทำให้เครื่องบินลงได้
**จำ 3 ข้อ**
1. **มูลค่าเกิดที่การตัดสินใจ** — Data → … → Intelligence → **Decisions** → Action → Performance → Learning → Adaptation
2. **ออกแบบ 6 องค์ประกอบ** — Decision Data · Decision Models · Decision Rights · Decision Processes · Controls & Governance · Monitoring & Feedback
3. **เลือกระดับ AI ต่อการตัดสินใจ** — คนตัดสิน · AI ช่วย · AI ตัดสินโดยคนกำกับ · AI ตัดสินเองใน guardrail และความรับผิดยังเป็นของคน
**คำช่วยจำ:** "ตัดสินอะไร · ใครตัดสิน · ใช้อะไรตัดสิน · AI แค่ไหน · คุมอย่างไร · เรียนรู้อย่างไร"
**ภาพรวมเป็นขั้นตอน:** Strategy → Capabilities → Intelligence → Decisions → Execution → Outcomes
**Think on Your Feet (60–90 วินาที)** — โครง: Past → Present → Future
> ที่ผ่านมาเราลงทุนกับการออกแบบระบบ ข้อมูล และ platform มาหลายสิบปี… วันนี้หลายองค์กรมี dashboard และ AI เต็มไปหมด แต่การตัดสินใจสำคัญ เช่น อนุมัติวงเงิน ปรับราคา สั่งของ ยังไม่มีใครเขียนไว้ว่าใครตัดสิน ใช้ข้อมูลอะไร และ AI มีส่วนแค่ไหน… ต่อจากนี้องค์กรที่ชนะไม่ใช่องค์กรที่มีข้อมูลมากที่สุด แต่เป็นองค์กรที่ระบบการตัดสินใจดีที่สุด เหมือนสนามบินที่ปลอดภัยเพราะกติกาของหอบังคับการบิน ไม่ใช่เพราะเรดาร์อย่างเดียว… ลองถามดูว่าการตัดสินใจ 10 เรื่องที่สร้างมูลค่ามากที่สุดขององค์กรคุณ มีเรื่องไหนที่ออกแบบไว้แล้วบ้าง
**ทำพรุ่งนี้ได้เลย:** เขียนการตัดสินใจ 10 เรื่องที่กระทบรายได้หรือความเสี่ยงมากที่สุด แล้วเติม 3 ช่องต่อเรื่อง: ใครตัดสิน · ใช้ข้อมูลอะไร · AI อยู่ระดับไหน
**⚠️ ข้อควรระวัง:** เป็นกรอบคิดของผู้เขียน ไม่มีกรณีศึกษาหรือตัวเลขรองรับ · นิยาม Level 3 ใน Part 05 ("AI ตัดสินโดยมีคนกำกับ") ไม่ตรงกับ Part 06 ("AI เสนอ คนอนุมัติ") ต้องเลือกนิยามเดียวก่อนนำไปใช้

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## ต้นฉบับพูดว่า vs ตีความ
**ตอบคำถาม:** intelligence สร้างมูลค่าได้อย่างไร และ EA ควรออกแบบอะไรเพิ่มในยุค AI · **ทำไมตอนนี้:** AI เริ่มทำการตัดสินใจเองได้ องค์กรต้องเลือกว่าเรื่องไหนให้ AI ทำและใครรับผิด
| ต้นฉบับพูดว่า | เราตีความว่า |
|---|---|
| intelligence อย่างเดียวไม่สร้างมูลค่า มูลค่าเกิดเมื่อการตัดสินใจดีขึ้น | วัดผลโครงการ data/AI ที่การตัดสินใจที่เปลี่ยน ไม่ใช่จำนวน dashboard |
| องค์กรออกแบบ app ข้อมูล platform กระบวนการ governance แต่แทบไม่ออกแบบการตัดสินใจ | การตัดสินใจเป็น "สิ่งที่ไม่มีใครเป็นเจ้าของ" ในงาน EA |
| EA หลายแห่งติดอยู่กับการผลิตเอกสาร จนถูกมองเป็นงานเทคนิค | decision architecture เป็นทางให้ EA กลับมาคุยภาษาธุรกิจ |
| decision architecture เชื่อม intelligence → decisions → execution → outcomes | เป็นสะพานระหว่างงาน data และงาน operating model |
| AI ช่วย ทำแทนได้ แต่เป็นเจ้าของการตัดสินใจไม่ได้ | ทุกการตัดสินใจต้องมีชื่อคนรับผิด |
| องค์กรที่ชนะคือองค์กรที่มีระบบการตัดสินใจดีที่สุด | คุณภาพและความเร็วของการตัดสินใจเป็นความได้เปรียบ (ความเห็นของผู้เขียน) |

## หลักการสำคัญ
1. **กลยุทธ์เกิดจริงผ่านการตัดสินใจ** — การลงทุน นโยบาย การดูแลลูกค้า การรับมือความเสี่ยง ล้วนเป็นการตัดสินใจ
2. **ออกแบบการตัดสินใจเหมือนออกแบบระบบ** — มีข้อมูล โมเดล สิทธิ์ กระบวนการ control และ feedback
3. **เลือกระดับ AI รายการตัดสินใจ** — องค์กรในอนาคตใช้ทั้ง 4 ระดับพร้อมกัน
4. **ปิดวงด้วยการเรียนรู้** — Performance → Learning → Adaptation ทำให้การตัดสินใจครั้งต่อไปดีขึ้น
5. **ความรับผิดเป็นของคน** — ไม่ว่าระดับไหน
6. **EA ต้องขยับจากเอกสารไปสู่ผลลัพธ์** — จาก inventory/standards/reviews ไปสู่การออกแบบจุดที่สร้างมูลค่า

## เฟรมเวิร์ก
**From Information to Decisions (ห่วงโซ่มูลค่าในยุค AI)**
| ขั้น | ความหมายในภาพ |
|---|---|
| Data | ข้อมูลดิบจากทั่วองค์กรและ ecosystem |
| Data & Digital Curation | กำกับ ทำความสะอาด เติม ใส่บริบท ให้ใช้ได้ |
| Information | ข้อมูลที่จัดระเบียบและมีความหมาย |
| Knowledge | ความเข้าใจและประสบการณ์ขององค์กร |
| Intelligence | insight การมองล่วงหน้า และการรู้สถานการณ์ |
| **Decisions** | **จุดที่ intelligence สร้างมูลค่า** |
| Action | ลงมือทำ |
| Performance | วัดและประเมิน |
| Learning | เก็บบทเรียนและปรับปรุง |
| Adaptation | ปรับตัว สร้างสิ่งใหม่ นำหน้า |

**6 องค์ประกอบของ decision architecture**
| องค์ประกอบ | ตามภาพ | คำถาม (ตามโพสต์) |
|---|---|---|
| Decision Data | เชื่อได้ คัดสรร มีบริบท | intelligence อะไรใช้ประกอบ |
| Decision Models | กติกา analytics และ AI models | AI มีส่วนอย่างไร |
| Decision Rights | อำนาจและความรับผิด | ใครตัดสิน ใครรับผล |
| Decision Processes | workflow แบบคน AI และผสม | ตัดสินใจอะไรบ้าง และเกิดที่ไหน |
| Controls & Governance | ความเสี่ยง จริยธรรม compliance | มี governance และ control อะไร |
| Monitoring & Feedback | ผลงาน การเรียนรู้ การปรับปรุง | ผลและการเรียนรู้ทำให้ครั้งต่อไปดีขึ้นอย่างไร |

**AI-Era Decision Model (Part 05):** Level 1 คนตัดสินด้วยข้อมูลและประสบการณ์ → Level 2 AI วิเคราะห์และแนะนำ คนตัดสิน → Level 3 AI ตัดสินโดยมีคนกำกับและรับผิด → Level 4 AI ตัดสินเองภายใน guardrail
**AIEAF (กลยุทธ์ → มูลค่า):** Strategy → Capabilities → Intelligence → Decisions → Execution → Outcomes
**ชั้น AIEAF:** Strategic Intent · Business Capabilities · Operating Model · Intelligence · **Decision Architecture** · Digital & AI · Platforms & Technology

**สิ่งที่ EA ทำอยู่ vs โอกาสในยุค AI**
| EA ที่ติดอยู่กับเอกสาร | โอกาสเมื่อออกแบบการตัดสินใจ |
|---|---|
| Application inventories · Technology standards · Architecture reviews · Governance bureaucracy · Documentation repositories | Better decisions · Faster execution · Improved performance · Reduced risk · Human–AI collaboration · Greater agility · Sustainable value creation |

## วิเคราะห์ 5 มุม
- **Business:** โยงการลงทุน data/AI กับการตัดสินใจที่ทำเงินหรือลดความเสี่ยง วัดผลได้ชัดขึ้น
- **Process:** ทุกกระบวนการต้องระบุจุดตัดสินใจ กติกา และเส้นทางเมื่อ AI กับคนเห็นไม่ตรงกัน
- **People:** ต้องมีเจ้าของการตัดสินใจ (decision owner) แยกจากเจ้าของระบบ
- **Technology:** decision model (เช่น DMN), decision log, feature store, monitoring ต้องเชื่อมกัน
- **Life:** คนทำงานรู้ว่าเรื่องไหนตัดสินเองได้ เรื่องไหนต้องส่งต่อ ลดการรออนุมัติที่ไม่จำเป็น
**ถ้าทำได้ จะเห็นอะไรเปลี่ยน:** EA นำเสนอผู้บริหารเป็น "การตัดสินใจ 10 เรื่องที่เราจะทำให้ดีขึ้น" แทนผังระบบ

## อภิธานศัพท์
**คำใหม่**
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Decision inventory | ทะเบียนการตัดสินใจสำคัญขององค์กร พร้อมเจ้าของ ข้อมูล ระดับ AI | รายการ "เรื่องที่ต้องเซ็น" ทั้งบริษัท | เห็นว่าลงทุน AI ตรงจุดที่สร้างมูลค่าไหม | อนุมัติวงเงิน, ตั้งราคา, เติมสต็อก | ไล่ทุกการตัดสินใจจนไม่จบ ควรเริ่มจาก 10 เรื่องที่สำคัญ |
| Data & digital curation | กำกับ ทำความสะอาด เติม และใส่บริบทให้ข้อมูลก่อนใช้ตัดสินใจ | ล้าง หั่น จัดวัตถุดิบก่อนเข้าครัว | ข้อมูลดิบมาก แต่ใช้ไม่ได้ ถ้าไม่ผ่านขั้นนี้ | ทำ master data ลูกค้าให้รวมเป็นหนึ่งเดียว | คิดว่าเก็บข้อมูลเข้า lake แล้วจบ |
| Decision owner | คนที่รับผิดชอบคุณภาพและผลของการตัดสินใจหนึ่งเรื่อง | หัวหน้าที่เซ็นและรับผิดถ้าพลาด | ไม่มีเจ้าของ = ไม่มีใครปรับปรุง | ผู้จัดการฝ่ายสินเชื่อเป็นเจ้าของการอนุมัติวงเงิน SME | สับสนกับเจ้าของระบบ (system owner) |

**คำที่มีแล้ว**
- [[glossary#Decision architecture]] — โน้ตนี้ขยายเป็น 6 องค์ประกอบ และวางเป็นจุดเชื่อม intelligence → outcomes
- [[glossary#Decision accountability model]] — ระวัง: นิยาม Level 3 ใน Part 05 ต่างจาก Part 06
- [[glossary#Decision intelligence]] · [[glossary#Decision rights]] · [[glossary#Decision model (System One model)]] · [[glossary#Decision traceability]]

## ต้องใช้ AI ร่วมด้วยไหม
**คำตอบสั้น:** จำเป็นสำหรับระดับ 2–4 (ความเห็น) แต่ decision architecture ต้องทำก่อนเลือกใช้ AI เพราะต้องรู้ว่าจะปรับการตัดสินใจไหน
| งาน | AI ช่วยได้ไหม | หมายเหตุ |
|---|---|---|
| หา decision inventory จาก SOP/อีเมล/ระบบอนุมัติ | ได้ | ช่วยร่าง ต้องให้เจ้าของยืนยัน |
| เป็น decision model | ได้ (ระดับ 2–4) | กติกาที่ต้องอธิบายได้ควรเป็น DMN/rule แยกจาก LLM |
| กำหนด decision rights | ไม่ | เป็นเรื่องของผู้บริหาร |
| วิเคราะห์ feedback และ drift | ได้ | ต้องมี decision log |
**สัญญาณเตือน:** เริ่มจาก "อยากใช้ AI ตรงไหน" แทนที่จะเริ่มจาก "การตัดสินใจไหนสร้างมูลค่า"

## มุมวิพากษ์
- **ไม่เหมาะเมื่อ:** องค์กรที่ข้อมูลพื้นฐานยังไม่พร้อม ข้ามไปออกแบบการตัดสินใจจะได้ผังที่ไม่มีข้อมูลป้อน
- **ข้อโต้แย้งที่แรงที่สุด:** แนวคิดนี้ไม่ใหม่ (decision management, DMN, decision intelligence มีมานาน) และห่วงโซ่ Data → Information → Knowledge → … ต่อยอดจาก DIKW ซึ่งถูกวิจารณ์ว่าการแปลงแต่ละขั้นไม่ได้เป็นเส้นตรง และข้อมูลมากขึ้นไม่ได้แปลว่าปัญญามากขึ้น
- **ความเห็น vs หลักฐาน:** "อาจกลายเป็น capability ที่สำคัญที่สุด" เป็นความเห็น ผู้เขียนใช้คำว่า "may" เอง
- **ความไม่สอดคล้องในภาพ:** กล่อง "Decision Architecture in the AIEAF" ซ้ำสองที่ ชื่อเต็มของกรอบในกล่องกลางอ่านไม่ออก [อ่านไม่ออก] แถบซีรีส์มี 12 ตอน (Part 06 มี 11) และนิยาม Level 3 ไม่ตรงกับ Part 06
- **ผลประโยชน์ทับซ้อน:** ซีรีส์โปรโมตกรอบ AIEAF™ ของผู้เขียน
- **คำคม** "Organizations do not compete on technology…" ในภาพไม่ระบุที่มา (อนุมาน: เป็นของผู้เขียน)

## นำไปใช้
**คำถามสำหรับประชุมพรุ่งนี้**
1. การตัดสินใจ 10 เรื่องที่กระทบรายได้หรือความเสี่ยงมากที่สุดของเราคืออะไร
2. แต่ละเรื่องใครเป็นเจ้าของ และ AI อยู่ระดับไหนอยู่ตอนนี้
3. โครงการ data/AI ที่ทำอยู่ ปรับการตัดสินใจเรื่องไหน ถ้าตอบไม่ได้ทำไมยังทำ
4. เรารู้ไหมว่าการตัดสินใจเมื่อเดือนที่แล้วได้ผลดีหรือแย่ และเรียนรู้อะไร

**จากหลักการสู่การปฏิบัติ**
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง (รวมถ้าไม่ทำ) | ตัวชี้วัด |
|---|---|---|---|
| ทำ decision inventory 10 เรื่องแรก | หัวหน้า EA + เจ้าของธุรกิจ | ถ้าไม่ทำ AI ลงผิดที่ ไม่มีใครเห็นมูลค่า | % การตัดสินใจสำคัญที่มีเจ้าของ ข้อมูล และระดับ AI |
| ผูกทุกโครงการ data/AI กับการตัดสินใจที่จะปรับ | PMO / AI portfolio | ถ้าไม่ทำ วัดผลด้วยจำนวน dashboard | % โครงการที่ระบุการตัดสินใจเป้าหมาย |
| ใส่ decision log และ feedback loop | ทีม platform | ถ้าไม่ทำ เรียนรู้จากผลไม่ได้ | เวลาจากผลลัพธ์ถึงการปรับกติกา (ต้องวัด baseline ก่อน) |
| แยกกติกาที่ต้องอธิบายได้ไปเป็น decision model | สถาปนิก + risk | ถ้าไม่ทำ กติกาซ่อนใน prompt | % กติกาที่อยู่ใน DMN/rule engine |

**ตัวอย่างในบริบทผู้ใช้ (สมมติ):** ผู้ผลิตอาหารไทยทำ decision inventory ได้ 10 เรื่อง เลือก "จำนวนผลิตรายสัปดาห์ต่อ SKU" เป็นเรื่องแรก กำหนดเจ้าของคือผู้จัดการวางแผนการผลิต ข้อมูลคือยอดขาย สต็อก โปรโมชัน AI อยู่ระดับ 2 (เสนอแผน คนตัดสิน) บันทึกทุกครั้งที่คนแก้แผนพร้อมเหตุผล หลัง 3 เดือนเทียบความแม่นของแผน AI กับแผนที่คนแก้ เพื่อตัดสินว่าจะขึ้นระดับ 3 ได้ไหม (ตัวเลขสมมติ)

## เล่าต่อ
- **คนในบ้าน:** มีแอปดูราคาหุ้นเยอะไม่ได้ทำให้รวย ที่สำคัญคือมีกติกาว่าจะซื้อขายเมื่อไหร่ ใครตัดสิน และทบทวนผลทุกเดือน
- **ทีมงาน:** ก่อนทำ dashboard ใหม่ ถามก่อนว่าจะช่วยให้ใครตัดสินใจเรื่องอะไรดีขึ้น
- **ผู้บริหาร:** แทนที่จะถามว่า AI ทำอะไรได้ ให้ถามว่าการตัดสินใจ 10 เรื่องไหนที่ถ้าดีขึ้นแล้วกำไรเปลี่ยน แล้วออกแบบจากตรงนั้น

**คำถามที่คนฟังอาจถาม + แนวตอบ**
1. *ต่างจาก process design ยังไง* — process บอกขั้นตอน decision architecture บอกจุดที่ต้องเลือก ใครเลือก ใช้อะไรเลือก และวัดว่าเลือกดีไหม
2. *ต้องทำทุกการตัดสินใจไหม* — ไม่ เริ่มจากเรื่องที่มีมูลค่าหรือความเสี่ยงสูงและเกิดซ้ำบ่อย
3. *ใครควรเป็นเจ้าของงานนี้* — EA ช่วยออกแบบ แต่เจ้าของการตัดสินใจต้องเป็นฝ่ายธุรกิจ
4. *ใหม่ตรงไหน decision management ก็มีมานาน* — ไม่ใหม่ แต่ AI ทำให้ต้องเลือกระดับว่าใครตัดสิน ซึ่งเดิมไม่ต้องคิด

## ทบทวนความจำ
1. ห่วงโซ่มูลค่า 10 ขั้น → Data, Curation, Information, Knowledge, Intelligence, Decisions, Action, Performance, Learning, Adaptation
2. มูลค่าเกิดที่ขั้นไหน → Decisions
3. 6 องค์ประกอบของ decision architecture → Data, Models, Rights, Processes, Controls & Governance, Monitoring & Feedback
4. AIEAF จากกลยุทธ์สู่มูลค่า → Strategy → Capabilities → Intelligence → Decisions → Execution → Outcomes
5. Level 3 ใน Part 05 ต่างจาก Part 06 อย่างไร → 05: AI ตัดสินโดยคนกำกับ / 06: AI เสนอ คนอนุมัติ

## เชื่อมโยง
- [[hub-aieaf-esms-series]] — hub ของซีรีส์ เรียงลำดับการอ่านและจุดที่กรอบขัดกัน
- [[2026-11-18-ai-governance-architecture-discipline]] — Part 06 ตอนต่อจากนี้: governance เป็นชั้นที่ทำให้การตัดสินใจน่าไว้ใจ
- [[2026-11-17-ea-decision-ready-advice]] — EA ที่ให้คำแนะนำพร้อมตัดสินใจ ส่วนนี้ไปไกลกว่าคือออกแบบการตัดสินใจเอง
- [[2026-11-17-decision-models-plus-llms]] — Decision Models ในรูปกติกา + LLM
- [[2026-11-18-retail-decision-authority-engineering]] — Decision Rights ตัวอย่างค้าปลีก
- [[2026-11-12-ai-governance-raci-who-owns-ai]] — ใครเป็นเจ้าของ (RACI)
- [[2026-11-18-ai-agent-operating-foundation]] — Level 4 ในระดับ agent: ความสามารถ ≠ อำนาจ
- [[2026-11-19-value-stream-in-enterprise-architecture]] — อีกแกนหนึ่งของ EA: การตัดสินใจใน value stream
- [[2026-11-19-capability-centric-enterprise]] — Part 05 ห่วงโซ่จากข้อมูลถึงการตัดสินใจ
- [[2026-11-19-strategic-information-architecture]] — ห่วงโซ่ข้อมูลถึงการตัดสินใจในมุม EA (เกือบเหมือนกัน)
- [[2026-11-19-strategic-governance-architecture]] — decision rights ในมุมการออกแบบการตัดสินใจ
- [[2026-11-19-government-intelligence-value-chain]] — ห่วงโซ่ต้นฉบับในซีรีส์ AIEAF
- [[2026-12-02-ai-governance-policy-to-implementation-decision-architecture]] — ตอนก่อนหน้าของผู้เขียนภาพสองเรื่อง decision architecture และ curation
- [[2026-12-13-office-of-ceo-management-system]] — สถาปัตยกรรมการตัดสินใจ
- [[2026-12-13-aieaf-six-layer-framework]] — AIEAF Part 05: decision architecture
- [[2026-12-16-enterprise-influence-seven-principles]] — เกี่ยวข้องกัน

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->
## ภาคผนวก
### ข้อความจากภาพ
**หัว:** AI-Era Enterprise Architecture Series · **Part 05** · Why Decision Architecture May Become the Most Strategic Enterprise Capability · รอง: AI-Era EA เปลี่ยน intelligence เป็นการตัดสินใจ และการตัดสินใจเป็นมูลค่าอย่างไร (เรียบเรียง) · ซ้าย: Architect intelligent enterprises for a brighter tomorrow · ขวา (ข้างภาพภูเขาและทางเดินเรืองแสง): Better decisions · Greater agility · Stronger enterprises · Turning insight into impact
#### The AIEAF Journey — A thought leadership series on the future of Enterprise Architecture
✓01 EA Relevance → ✓02 EA Limitations → ✓03 Information → Intelligence → ✓04 Intelligence Architecture → **05 Decision Architecture** → 06 AI Governance → 07 Business Capabilities → 08 Operating Models → 09 AIEAF Framework → 10 Reference Models → 11 ESMS Integration → (11/12) Future of Profession / Future of the Profession [ป้ายเลขซ้อน อ่านไม่ชัด] · "Same journey. A brighter tomorrow."
#### The Current Reality — EA หลายแห่งติดกับการส่งมอบเอกสารสถาปัตยกรรม (เรียบเรียง)
Application inventories · Technology standards · Architecture reviews · Governance bureaucracy · Documentation repositories · **The result:** สถาปัตยกรรมถูกมองเป็นงานเทคนิคหรือ governance ไม่ใช่ capability เชิงกลยุทธ์ (เรียบเรียง)
#### The AI-Era Decision Model — A continuum of human–AI decision making
Level 4 Autonomous Decisions · Level 3 Human-Governed AI Decisions · Level 2 AI-Assisted Decisions · Level 1 Human Decisions · "The future enterprise operates across all four."
#### Decision Architecture in the AIEAF (ปรากฏสองครั้ง: คอลัมน์ซ้ายล่างและคอลัมน์กลาง)
Strategic Intent · Business Capabilities · Operating Model · Intelligence · **Decision Architecture** · Digital & AI · Platforms & Technology · "The mechanism through which intelligence influences enterprise performance."
#### From Information to Decisions — The enterprise value chain in the AI era
Data → Data & Digital Curation → Information → Knowledge → Intelligence → **Decisions** → Action → Performance → Learning → Adaptation (คำอธิบายดูตารางเฟรมเวิร์ก)
#### The AI-Era Opportunity — Architecting decisions unlocks enterprise value
Better decisions · Faster execution · Improved performance · Reduced risk · Human–AI collaboration · Greater agility · Sustainable value creation · คำคม: องค์กรไม่ได้แข่งกันที่เทคโนโลยี แต่แข่งที่คุณภาพของการตัดสินใจและความเร็วในการปรับตัว (เรียบเรียง)
#### Key Elements of Decision Architecture — Designing decisions for trust, value and impact
Decision Data · Decision Models · Decision Rights · Decision Processes · Controls and Governance · Monitoring and Feedback · กล่อง: AI can support decisions. AI can automate decisions. AI cannot own decisions. Accountability remains human.
#### AIEAF: From Strategy to Value — Decision architecture connects the enterprise
Strategy → Capabilities → Intelligence → **Decisions** → Execution → Outcomes · ลูกศร: Architecting a more intelligent, adaptive tomorrow
#### Next in the Series
Part 06 Why AI Governance Is an Architecture Discipline — Designing trust for an AI-enabled enterprise
#### ท้ายภาพ
People empowered · Intelligence in action · Trust by design · Continuous adaptation · A sustainable tomorrow · Gaitsewe Lenepa, Strategy & Enterprise Transformation Management Leader, ESMS Thought Leader · คำคม: อนาคตของ EA คือการออกแบบการตัดสินใจที่สร้างมูลค่า การเรียนรู้ที่ขับการปรับตัว และองค์กรที่พร้อมรับสิ่งที่จะมา (เรียบเรียง) · Purpose · People · Progress

**โครงสร้างภาพ:** โปสเตอร์สามคอลัมน์ หัวเป็นภาพภูเขาและทางเรืองแสง (สื่อการเดินทาง) · ซ้าย = ปัญหาและโมเดลระดับการตัดสินใจ · กลาง = ห่วงโซ่ 10 ขั้นเป็นเสาหลัก โดย Decisions ไฮไลต์สีทองตรงกลาง · ขวา = โอกาสและองค์ประกอบ · ล่าง = จากกลยุทธ์สู่มูลค่าและตอนต่อไป · จุดเน้นคือกล่อง Decisions สีทองในเสากลาง
**สิ่งที่ภาพเพิ่มจากข้อความ:** ห่วงโซ่ 10 ขั้น, ปัญหา EA ที่ติดกับเอกสาร, โอกาส 7 ข้อ, 6 องค์ประกอบในรูปชื่อ (โพสต์เป็นคำถาม), ตำแหน่งใน AIEAF

### ตรวจข้อเท็จจริง
| ข้อความ | ผล | แหล่ง |
|---|---|---|
| ห่วงโซ่ Data → Information → Knowledge → Intelligence | ⚠️ บริบท — ต่อยอดจาก DIKW hierarchy ซึ่งมักโยงกับ Ackoff (1988/1989) แต่ที่มายังถกเถียง และถูกวิจารณ์ว่าการแปลงแต่ละขั้นไม่ชัด ข้อมูลมากขึ้นไม่ได้แปลว่าความรู้มากขึ้น | [Wikipedia: DIKW](https://www.wikipedia.org/wiki/DIKW) (ทุติยภูมิ) · [ISKO Encyclopedia](https://isko.org/cyclo/dikw) · [Rowley 2007, J. Information Science](https://journals.sagepub.com/doi/10.1177/0165551506070706) |
| "Decision architecture may become the most strategic capability" | ⚠️ ความเห็นผู้เขียน ไม่มีหลักฐานเชิงตัวเลข | — |
| คำคม "Organizations do not compete on technology…" | ⚠️ ไม่พบที่มา (ไม่ได้ค้นเพิ่ม) | — |
| นิยาม Level 3 | ❌ ขัดกันเองในซีรีส์: Part 05 = AI ตัดสินโดยมีคนกำกับ · Part 06 = AI เสนอ คนอนุมัติ | [[2026-11-18-ai-governance-architecture-discipline]] |

### แหล่งที่มา
- ภาพและโพสต์ที่ผู้ใช้แปะมา (Gaitsewe Lenepa, Part 05)
- ตรวจ ณ 19 พ.ย. 2569
