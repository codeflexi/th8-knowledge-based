---
title: ข้อมูลสะอาด กติกาชัด ด่านต่อกัน — Reference/Master data · มาตรฐาน AI หกตัว · AI guardrails แปดด่าน · privacy controls 50 ข้อ (ตัวอย่างแชตบอทสินเชื่อ)
source: ภาพ "Reference Data vs. Master Data" (ผู้เขียนไม่ระบุ) · "6 AI Governance Standards Every Leader Should Know" (ผู้เขียนไม่ระบุ) · "AI Guardrails — Responsible AI · Practical Guide" (ผู้เขียนไม่ระบุ · โพสต์ "Day 22 of Making AI Human") · "50 Privacy Controls Every Organisation Needs" (Devika Subbaiah · Senior Manager, Privacy Operations) พร้อมโพสต์ LinkedIn สี่โพสต์
source_date: unknown (ราวปลายปี 2026)
captured: 2026-12-02
type: infographic
tags: [#data-governance, #master-data, #AI-governance, #guardrails, #privacy, #PDPA]
related: [[2026-11-24-data-governance-14-topics-ai-era]], [[2026-12-01-ai-guardrails-working-layers]], [[2026-12-02-ai-governance-policy-to-implementation-decision-architecture]], [[2026-12-02-ai-governance-risk-assurance-compliance-audit]], [[2026-11-17-enterprise-ai-data-leak-points]], [[2026-12-02-as-is-to-be-ai-harness-secure-rag]], [[2026-12-08-data-cleaning-eight-steps]]
---

# ข้อมูลสะอาด กติกาชัด ด่านต่อกัน: สี่ภาพเรื่องข้อมูล มาตรฐาน AI guardrails และ privacy

**Infographic:** [reference-master-data-ai-standards-guardrails-privacy-infographic.html](../assets/reference-master-data-ai-standards-guardrails-privacy-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/reference-master-data-ai-standards-guardrails-privacy-infographic.html)

**Replica:** [reference-master-data-ai-standards-guardrails-privacy-replica.html](../assets/reference-master-data-ai-standards-guardrails-privacy-replica.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/reference-master-data-ai-standards-guardrails-privacy-replica.html)

> **คำถามที่เรื่องนี้ตอบ:** ก่อนต่อ AI เข้ากับข้อมูลลูกค้า ต้องเตรียมอะไรบ้าง ข้อมูลต้องพร้อมแค่ไหน กติกาไหนบังคับจริง และด่านควบคุมต้องอยู่ตรงไหน

## เข้าใจใน 2 นาที
ลองนึกถึงบริษัทสินเชื่อรายย่อยไทยแห่งหนึ่ง จะเปิดแชตบอทให้ลูกค้าถามยอดค้างชำระผ่าน LINE ทีมพบว่าลูกค้าคนเดียวมีสองรหัสในระบบ เพราะสมัครจากสาขากับแอปคนละครั้ง ช่องจังหวัดมีทั้ง "กทม." "กรุงเทพฯ" และ "Bangkok" ฝ่ายกฎหมายส่งรายชื่อกฎและมาตรฐาน AI มาหกตัวโดยไม่บอกว่าตัวไหนต้องทำ และฝ่ายความเสี่ยงถามว่าบอทจะส่งข้อความหรือแก้ข้อมูลเองได้ไหม (ตัวอย่างสมมติ)

แก่นของเรื่องคือ **AI จะไว้ใจได้เท่ากับข้อมูลและการควบคุมรอบตัวมัน ข้อมูลหลักต้องมีหนึ่งเดียว ค่ามาตรฐานต้องมีชุดเดียว ต้องรู้ว่ากติกาไหนบังคับ และด่านควบคุมต้องอยู่ในระบบและเชื่อมกัน ไม่ใช่อยู่ในเอกสาร** ภาพเปรียบคือสนามบิน: ผู้โดยสารหนึ่งคนมีหนังสือเดินทางเล่มเดียว (master data) · ทุกสายการบินใช้รหัสสนามบินชุดเดียวกัน เช่น BKK หรือ CNX (reference data) · กฎการบินระหว่างประเทศต้องทำ ส่วนคู่มือบริการของสายการบินเลือกได้ (กฎหมาย vs มาตรฐาน vs กรอบ) · ด่านตรวจหลายชั้นตั้งแต่เช็กอินถึงขึ้นเครื่อง และทุกด่านส่งข้อมูลต่อกัน (guardrails และ privacy controls)

### 3 เรื่องที่ต้องจำ
1. **หนึ่งคน หนึ่งรหัส · หนึ่งค่า หนึ่งชุด** — reference data คือรายการค่าที่ตกลงกันไว้ล่วงหน้าเพื่อจัดกลุ่มและตรวจข้อมูล (รหัสประเทศ สกุลเงิน สถานะ) master data คือสิ่งหลักที่ธุรกิจดูแล (ลูกค้า สินค้า ผู้ขาย) reference data ใช้ตรวจและทำให้ช่องของ master data เป็นมาตรฐาน ถ้าดูแลไม่ดีจะได้ระเบียนซ้ำ รหัสไม่ตรงกัน รายงานผิด และเชื่อมระบบพัง · *ในฉากของเรา:* รวมสองรหัสเป็น golden record หนึ่งระเบียนก่อน ไม่อย่างนั้นบอทอาจตอบยอดของอีกรหัสหนึ่ง และใช้รายการจังหวัดชุดเดียวทั้งบริษัท
2. **แยกว่าอะไรบังคับ อะไรเลือกใช้** — ภาพที่สองวางหกตัวไว้ในวงเดียว แต่โพสต์ของผู้เขียนเองแยกไว้: กฎหมายที่ต้องทำ (EU AI Act, California SB 53) · กฎของหน่วยกำกับ (OSFI E-23 ของแคนาดา) · มาตรฐานที่ขอใบรับรองได้ (ISO/IEC 27001, 42001) · กรอบที่หยิบไปใช้ได้ (NIST AI RMF) และแต่ละตัวมีคำถามหนึ่งข้อ เช่น "ใครเข้าถึงได้" หรือ "บริหารความเสี่ยงอย่างไร" · *ในฉากของเรา:* กฎที่ต้องทำจริงคือ PDPA ของไทย ส่วน EU AI Act, SB 53 และ OSFI ไม่บังคับบริษัทนี้ แต่ใช้คำถามของแต่ละตัวเป็นรายการตรวจได้
3. **ด่านต้องอยู่ในระบบ และต่อกันเป็นเครือข่าย** — ภาพสามวางแปดด่านรอบสิ่งที่ AI เห็น พูด และทำ: กรองคำถาม · ปิดบังข้อมูลส่วนบุคคล · ถือว่าเอกสารที่ค้นมาไม่ใช่คำสั่ง · ตรวจคำตอบ · จำกัดหัวข้อ · จำกัดสิทธิ์เครื่องมือ · ให้คนอนุมัติงานผลกระทบสูง · ติดตามและทดสอบ ภาพสี่ขยายเป็น 50 การควบคุมใน 10 กลุ่ม เชื่อมผ่านสามศูนย์ (Governance · Operational Privacy · Risk & Assurance) และให้ถามทุกข้อสี่คำถาม: มีไหม · ใครเป็นเจ้าของ · ทำงานจริงไหม · พิสูจน์ได้ไหม · *ในฉากของเรา:* บอทอ่านยอดได้ แต่ส่งหนังสือทวงถามหรือแก้ที่อยู่ต้องให้เจ้าหน้าที่อนุมัติ และเมื่อลูกค้าขอลบข้อมูล คำขอต้องไหลไปถึงทั้งระบบหลักและ log ของบอท

**คำช่วยจำ:** หนึ่งคนหนึ่งรหัส · บังคับหรือเลือกใช้ · ด่านต่อกันเป็นเครือข่าย

### ระวัง
- กำหนดวันในภาพสองถูกต้อง แต่เป็นกฎของ EU, แคลิฟอร์เนีย และแคนาดา บริษัทไทยต้องดู PDPA และกฎของหน่วยกำกับในประเทศก่อน
- ภาพสามเขียนเองว่า guardrails ลดความเสี่ยง แต่ไม่ได้ทำให้หายไป และ 50 ข้อในภาพสี่ไม่ใช่ทุกองค์กรต้องทำครบในแบบเดียวกัน

### เล่าต่อใน 1 นาที
> บริษัทสินเชื่อแห่งหนึ่งจะเปิดแชตบอทตอบยอดหนี้ แล้วพบว่าลูกค้าคนเดียวมีสองรหัส ถ้าไม่รวมก่อน บอทอาจตอบยอดของอีกคน งานแรกจึงเป็นงานข้อมูล ไม่ใช่งาน AI ต่อมาคือแยกกติกาให้ออกว่าอะไรเป็นกฎหมายที่ต้องทำ อะไรเป็นมาตรฐานที่เลือกใช้ แล้ววางด่านรอบสิ่งที่บอทเห็น พูด และทำ บอทอ่านได้ แต่ส่งหรือแก้ต้องมีคนอนุมัติ สุดท้ายถามทุกด่านสี่ข้อ: มีไหม ใครดูแล ทำงานจริงไหม พิสูจน์ได้ไหม ลองถามทีมคุณว่าลูกค้าหนึ่งคน มีกี่รหัสในระบบของเรา

### ทำพรุ่งนี้
สุ่มลูกค้า 20 รายจากระบบหลัก แล้วนับว่ามีกี่รายที่มีมากกว่าหนึ่งรหัส หรือช่องจังหวัดและสถานะไม่ตรงกับรายการมาตรฐาน

## เจาะลึก

### โครงของต้นฉบับ
**ภาพ 1 — Reference vs Master:** สองกล่องซ้ายขวา (น้ำเงิน: Standardising Values · เขียว: Defining Business Entities) เชื่อมด้วยเครื่องหมายบวก → ตัวอย่างระเบียน CUST10025 → ถ้าดูแลไม่ดี (แดง) · ควรโฟกัสอะไร (ม่วง) · ข้อสรุป (เขียว) → คำถามปิด

**ภาพ 2 — วง "YOUR AI":** หกมิติรอบวง (Data & Access · Governance & Oversight · Risk Management · Compliance & Accountability · Frontier Risk & Transparency · Model Risk & Validation) แต่ละมิติชี้ไปที่หนึ่งกติกา
| ประเภท (ตามโพสต์) | กติกา | คำถาม |
|---|---|---|
| กฎหมาย | EU AI Act · California SB 53 | ใช้กฎไหน · เปิดเผยความเสี่ยงขั้นสูงอย่างไร |
| กฎหน่วยกำกับ | OSFI E-23 | คุมความเสี่ยงของโมเดลอย่างไร |
| มาตรฐานรับรองได้ / กรอบ | ISO 27001 · ISO 42001 · NIST AI RMF | ใครเข้าถึงได้ · กำกับ AI อย่างไร · บริหารความเสี่ยงอย่างไร |

**ภาพ 3 — แปดด่าน:** Screen inputs · Protect sensitive data · Defend against prompt injection · Validate outputs · Keep AI in scope · Limit tool access · Require human approval · Monitor and improve → "Layer the controls. Match them to the risk."

**ภาพ 4 — แผนที่รถไฟ 10 สาย × 5 สถานี:** สายเข้าสามศูนย์ ข้อความข้างทาง: ไม่มีโปรแกรม privacy ใดทำงานได้ด้วยนโยบายอย่างเดียว · เริ่มที่ data flow ที่เสี่ยงที่สุด · ช่องโหว่มักอยู่ระหว่างการออกแบบการควบคุมกับการทำงานจริง

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับพูด (เรียบเรียง) | เราตีความ |
|---|---|
| reference data ใช้ตรวจและทำให้ master data เป็นมาตรฐาน | สำหรับ AI ข้อมูลหลักที่ซ้ำคือความเสี่ยงข้อมูลรั่วข้ามลูกค้า ไม่ใช่แค่รายงานผิด (ความเห็น) |
| ไม่มีกฎ AI เฉพาะ ไม่ได้แปลว่าไม่มีความเสี่ยง | ไทยยังไม่มีกฎหมาย AI เฉพาะ แต่ PDPA ใช้กับข้อมูลที่ AI อ่านแล้ว (อนุมาน) |
| อ่านกับแก้ ร่างกับส่ง แนะนำกับลงมือ ต่างกันมาก | สิทธิ์ของ AI ควรแยกตามคำกริยา ไม่ใช่ตามระบบ |
| privacy เป็นระบบนิเวศ ไม่ใช่กิจกรรมแยกกัน | ด่าน AI ในภาพสามคือสาย "9. AI & emerging tech" ในภาพสี่ |

### มุมวิพากษ์
- ภาพสองวางกฎหมาย มาตรฐาน และกรอบไว้ในวงเดียวเหมือนเท่ากัน ผู้เขียนเองยอมรับในโพสต์ว่าไม่เท่ากัน
- ภาพหนึ่งไม่พูดถึงข้อมูลอ้างอิงภายนอก เช่น ISO 3166 และ ISO 4217 ซึ่งช่วยให้ไม่ต้องตั้งรหัสเอง (ความเห็น)
- 50 ข้อเป็นรายการตรวจ ไม่ใช่ลำดับทำ ทีมเล็กควรเริ่มที่ RoPA กับ data flow ที่เสี่ยงที่สุดตามที่ภาพแนะ

### นำไปใช้
- **เจ้าของข้อมูลลูกค้า (หัวหน้าปฏิบัติการสินเชื่อ)** ตัดสินกติการวมระเบียนซ้ำ · วัดสัดส่วนลูกค้าที่มีมากกว่าหนึ่งรหัส (ต้องวัด baseline ก่อน)
- **DPO / ฝ่ายกฎหมาย** ตัดสินว่ากติกาไหนบังคับบริษัท · วัดสัดส่วน use case AI ที่อยู่ใน RoPA
- **เจ้าของแชตบอท** ตัดสินว่าการกระทำใดต้องมีคนอนุมัติ · วัดจำนวนการกระทำที่ผ่านด่านอนุมัติเทียบกับที่บอททำเอง

### คนฟังอาจถาม
- **"ทำ AI ก่อน แล้วค่อยทำความสะอาดข้อมูลได้ไหม"** — ได้ถ้า AI แค่สรุปเอกสาร แต่ถ้าตอบเรื่องเงินของลูกค้าเป็นรายคน ระเบียนซ้ำคือความเสี่ยงตั้งแต่วันแรก
- **"ได้ ISO 42001 แล้วพอไหม"** — เป็นหลักฐานว่ามีระบบบริหาร AI แต่ไม่ได้แทนหน้าที่ตาม PDPA
- **"ต้องทำครบ 50 ข้อไหม"** — ไม่ ผู้เขียนเองบอกให้ดูตามกฎที่ใช้กับเรา บริบท และความเสี่ยง

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Reference data | รายการค่าที่ตกลงไว้ล่วงหน้าเพื่อจัดกลุ่ม แยกประเภท และตรวจข้อมูล ใช้ร่วมกันทุกระบบ | รหัสสนามบิน BKK, CNX ที่ทุกสายการบินใช้เหมือนกัน | รายงานและระบบเชื่อมกันได้ | รหัสประเทศ (ISO 3166) · สกุลเงิน (ISO 4217) · สถานะสัญญา | ให้แต่ละระบบตั้งรหัสเอง |
| Golden record | ระเบียนหลักหนึ่งเดียวที่เชื่อถือได้ของสิ่งหนึ่ง เช่น ลูกค้าหนึ่งคน ได้จากการรวมระเบียนซ้ำด้วย MDM | แฟ้มคนไข้เล่มเดียวที่ทุกแผนกใช้ | ไม่ตอบยอดผิดคน ไม่ส่งจดหมายซ้ำ | ลูกค้าที่สมัครทั้งสาขาและแอปเหลือหนึ่งรหัส | รวมผิดคนเพราะชื่อเหมือนกัน |
| PDPA | พ.ร.บ.คุ้มครองข้อมูลส่วนบุคคล พ.ศ. 2562 ของไทย บังคับใช้เต็มที่ตั้งแต่ 1 มิ.ย. 2565 | กติกาว่าร้านเก็บเบอร์ลูกค้าไปทำอะไรได้บ้าง | ใช้กับข้อมูลลูกค้าที่ AI อ่านด้วย | แชตบอทอ่านที่อยู่ลูกค้าต้องมีฐานทางกฎหมาย | คิดว่าเป็นเรื่องของฝ่ายกฎหมายฝ่ายเดียว |
| RoPA | บันทึกกิจกรรมการประมวลผลข้อมูลส่วนบุคคล (PDPA มาตรา 39): เก็บอะไร เพื่ออะไร นานเท่าไร | สมุดทะเบียนว่าของแต่ละชิ้นในโกดังมาจากไหน ใช้ทำอะไร | จุดตั้งต้นของการตรวจ privacy ทุกเรื่อง | เพิ่มแถว "แชตบอทตอบยอดค้างชำระ" | ทำครั้งเดียวแล้วไม่อัปเดตเมื่อมีระบบใหม่ |
| Pseudonymisation | แทนข้อมูลที่ระบุตัวด้วยรหัสแฝง โดยเก็บกุญแจจับคู่แยกไว้ ยังกลับไประบุตัวได้ถ้ามีกุญแจ | ใช้เลขคิวแทนชื่อคนไข้บนจอเรียก | ลดความเสี่ยงเมื่อส่งข้อมูลให้ AI หรือทีมวิเคราะห์ | "สมชาย ใจดี" → `<PERSON_17>` ก่อนส่งให้โมเดล | คิดว่าเป็นข้อมูลนิรนาม จึงไม่ต้องคุ้มครอง |

**คำที่มีอยู่แล้ว:** [[glossary#Master data (ข้อมูลหลัก)]] · [[glossary#Data owner / Data steward]] · [[glossary#EU AI Act]] · [[glossary#ISO/IEC 42001]] · [[glossary#NIST AI RMF]] · [[glossary#Guardrail]] · [[glossary#Prompt guardrail]] · [[glossary#Action guardrail]] · [[glossary#Prompt injection]] · [[glossary#Least privilege (สำหรับ agent)]] · [[glossary#Human-in-the-loop / Approval gate]] · [[glossary#AI inventory]] · [[glossary#DPIA (Data Protection Impact Assessment)]]

## ทบทวนความจำ
1. reference data ต่างจาก master data อย่างไร → reference = ค่ามาตรฐานที่ใช้จัดกลุ่มและตรวจ · master = สิ่งหลักที่ธุรกิจดูแล เช่น ลูกค้า สินค้า ผู้ขาย
2. สี่ประเภทของกติกา AI ตามโพสต์ภาพสอง → กฎหมาย · กฎหน่วยกำกับ · มาตรฐานรับรองได้ · กรอบที่หยิบไปใช้
3. สามสิ่งที่ guardrails ครอบ → สิ่งที่ AI เห็น · พูด · ทำ
4. สี่คำถามต่อการควบคุม privacy หนึ่งข้อ → มีไหม · ใครเป็นเจ้าของ · ทำงานจริงไหม · พิสูจน์ได้ไหม
5. EU AI Act กฎ high-risk เริ่มเมื่อไร → ธ.ค. 2027 (Annex III) และ ส.ค. 2028 (AI ในผลิตภัณฑ์ Annex I)

## เชื่อมโยง
- [[2026-11-24-data-governance-14-topics-ai-era]] — data governance ยุค AI ที่ master data เป็นหนึ่งหัวข้อ
- [[2026-12-01-ai-guardrails-working-layers]] — guardrails ทำงานอย่างไรในแต่ละด่าน
- [[2026-12-02-ai-governance-policy-to-implementation-decision-architecture]] · [[2026-12-02-ai-governance-risk-assurance-compliance-audit]] — ชั้นละการควบคุมและหลักฐาน
- [[2026-11-17-enterprise-ai-data-leak-points]] · [[2026-12-02-as-is-to-be-ai-harness-secure-rag]] — จุดที่ข้อมูลรั่วเมื่อ AI อ่านเอกสาร
- [[2026-12-08-data-cleaning-eight-steps]] — รายชื่อมาตรฐาน (reference data) คือคำตอบของขั้น standardize ในระดับองค์กร

## ภาคผนวก
### โครงสร้างภาพ
- ภาพ 1: แถบหัวน้ำเงินเข้ม สองกล่องใหญ่ (น้ำเงิน/เขียว) มีเครื่องหมาย + คั่น · แถบส้มอ่อน "How Do They Work Together?" มีคนและระเบียนลูกค้า · สามกล่องล่าง แดง ม่วง เขียว · แถบคำถามน้ำเงินเข้ม
- ภาพ 2: พื้นครีมเหลือง วงกลางเขียว "YOUR AI" ล้อมหกส่วน (เหลืองสลับเขียว) หกกล่องกติการอบวง แต่ละกล่องมีประเภท ชื่อ คำอธิบาย คำถาม "Ask:" และป้ายหัวข้อ
- ภาพ 3: พื้นฟ้าอ่อน หัวเรื่องน้ำเงินไล่เขียว แปดการ์ดสองคอลัมน์ มีเลข 01–08 ไอคอน คำอธิบาย และป้ายสรุป แถบปิดน้ำเงินเข้ม
- ภาพ 4: แผนที่รถไฟ สิบสายสี ศูนย์กลางสามวง ป้ายคำพูดข้างทางสามป้าย ภาพรถไฟและเมืองมุมขวาบน ภาพผู้เขียนมุมซ้ายล่าง
- สิ่งที่ภาพเพิ่มจากโพสต์: ภาพ 2 ใส่ป้ายวันบังคับใช้ ภาพ 4 ใส่ศูนย์กลางสามวงที่โพสต์ไม่ได้อธิบาย

### ตรวจข้อเท็จจริง
| ข้อความ | ผล | หลักฐาน |
|---|---|---|
| OSFI E-23 ใช้ 1 พ.ค. 2027 ครอบคลุม AI/ML | ✅ ฉบับสุดท้ายออก 11 ก.ย. 2025 มีผล 1 พ.ค. 2027 ใช้กับโมเดลทุกเทคโนโลยี รวม AI/ML | [OSFI](https://www.osfi-bsif.gc.ca/node/1893) |
| California SB 53 มีผล 1 ม.ค. 2026 | ✅ ลงนาม 29 ก.ย. 2025 · ใช้กับผู้พัฒนา frontier model | [White & Case](https://www.whitecase.com/insight-alert/california-enacts-landmark-ai-transparency-law-transparency-frontier-artificial) |
| EU AI Act high-risk: Dec 2027 / Aug 2028 | ✅ AI Omnibus (Reg. 2026/1744): Annex III 2 ธ.ค. 2027 · Annex I 2 ส.ค. 2028 | [Cuatrecasas](https://www.cuatrecasas.com/en/portugal/intellectual-property/art/digital-omnibus-ai-has-been-published) |
| NIST AI RMF เป็นกรอบสมัครใจ สี่ฟังก์ชัน | ✅ Govern · Map · Measure · Manage | [NIST AI 100-1](https://nvlpubs.nist.gov/nistpubs/ai/nist.ai.100-1.pdf) |
| PDPA ไทย (ใช้ในฉาก) | ✅ บังคับใช้เต็มที่ 1 มิ.ย. 2565 · มาตรา 39 กำหนด RoPA | [DLA Piper](https://www.dlapiperdataprotection.com/?t=law&c=TH) · [Forvis Mazars](https://www.forvismazars.com/th/en/insights/doing-business-in-thailand/legal/record-of-processing-activities) |
| guardrails ลดความเสี่ยง ไม่ได้ทำให้หาย | ℹ️ ข้อความของภาพเอง สอดคล้องกับที่ OWASP บอกว่ากัน prompt injection ไม่ได้ทั้งหมด | [OWASP LLM01](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) |

## ถ้อยคำจากต้นฉบับ
**ภาพ 1 (ผู้เขียนไม่ระบุ):** Reference Data vs. Master Data · Understand the Difference for Better Data Quality · Reference Data — Standardising Values: Country Codes (IN, US, DE) · Currency Codes (INR, USD, EUR) · Status Codes (Active, Inactive, Pending) · Master Data — Defining Business Entities: Customer Data · Product Data · Supplier Data · How Do They Work Together? Customer ID: CUST10025 · Country Code: US · Currency: USD · Poorly managed: Duplicate records · Inconsistent codes · Incorrect reporting · Integration failures · Focus: Clear data ownership · Standardised reference data · MDM & Golden Record · Data quality checks · Consistent business rules

**ภาพ 2 (ผู้เขียนไม่ระบุ):** 6 AI GOVERNANCE STANDARDS EVERY LEADER SHOULD KNOW · ISO/IEC 27001 (Ask: Who can access it?) · ISO/IEC 42001 (How is AI governed?) · NIST AI RMF (How do we manage risk?) · EU AI Act (What rules apply? · High-risk: Dec 2027 / Aug 2028) · California SB 53 (How are frontier risks disclosed? · In effect 1 Jan 2026) · OSFI E-23 (How is model risk controlled? · Applies 1 May 2027) · YOUR AI — Governed by standards, frameworks and laws

**ภาพ 3 (ผู้เขียนไม่ระบุ):** RESPONSIBLE AI • PRACTICAL GUIDE · AI GUARDRAILS · Build checks around what AI sees, says and does. · 01 Screen inputs … 08 Monitor and improve · Retrieved content ≠ instructions · Read-only by default · Payments • Deletions • External emails · Layer the controls. Match them to the risk.

**ภาพ 4 (Devika Subbaiah · Senior Manager, Privacy Operations):** 50 Privacy Controls Every Organisation Needs · A practitioner's metro map for operational privacy · 1 Governance · 2 Transparency & lawful use · 3 Individual rights · 4 Data lifecycle · 5 Security & privacy by design · 6 Vendors & sharing · 7 Incidents & response · 8 Training & culture · 9 AI & emerging tech · 10 Assurance & improvement · Governance Hub · Operational Privacy Hub · Risk & Assurance Hub

**ข้อความสำคัญจากโพสต์ (ใกล้ต้นฉบับ):**
1. `Reference Data helps validate and standardise Master Data attributes.` — แปล: reference data ช่วยตรวจและทำให้ช่องของ master data เป็นมาตรฐาน
2. `That doesn't mean no risk. It means no excuse later.` — แปล: ไม่มีกฎ ไม่ได้แปลว่าไม่มีความเสี่ยง แต่แปลว่าภายหลังไม่มีข้ออ้าง
3. `What should AI actually be allowed to do with that access?` — แปล: AI ควรได้ทำอะไรกับสิทธิ์ที่เข้าถึง
4. `Does it exist? Who owns it? Is it operationally effective? Can we demonstrate its effectiveness?` — แปล: มีไหม · ใครเป็นเจ้าของ · ทำงานจริงไหม · พิสูจน์ได้ไหม
- ประโยคปิดภาพ 4: "Privacy maturity is not one control. It is the network working together."
