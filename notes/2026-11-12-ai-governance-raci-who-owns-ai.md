---
title: ใครเป็นเจ้าของ AI ในองค์กร — RACI สำหรับ AI governance
source: Who Owns AI in Your Company? (RACI infographic + post "Everyone wants AI. But who owns the risks?") — Greg Coquillo (Product Leader) — LinkedIn
source_date: unknown
captured: 2026-11-12
type: infographic
tags: [#AI-governance, #RACI, #accountability, #AI-adoption, #risk]
related: [[2026-11-11-ai-enterprise-pilot-to-value-gap]], [[2026-11-11-how-a-bank-works-interview]], [[2026-11-12-architecture-lifecycle-management]], [[2026-11-11-multi-agent-orchestration-vs-swarm]], [[2026-11-11-ea-stop-enforcing-start-influencing]], [[2026-11-12-ai-agent-context-types]], [[2026-11-16-ai-agent-reference-architecture]], [[2026-11-17-self-service-data-platform-ai-agents]], [[2026-11-17-eaga-constitutional-governance-architecture]], [[2026-11-17-ai-replayability]], [[2026-11-18-retail-decision-authority-engineering]], [[2026-11-18-six-layers-ai-governance]], [[2026-11-18-ai-governance-architecture-discipline]], [[2026-11-19-decision-architecture-strategic-capability]], [[2026-11-19-strategic-governance-architecture]], [[2026-11-23-project-risk-five-questions-act-deadline]], [[2026-11-23-ai-governance-target-operating-model]], [[2026-12-01-enterprise-agile-delivery-model]], [[2026-12-01-accountability-without-authority-ai-handoff]], [[2026-12-03-data-governance-to-ai-governance]], [[2026-12-08-data-to-ai-governance-five-upgrades]], [[2026-12-08-ai-ethics-responsible-ai-governance]]
---

# ใครเป็นเจ้าของ AI ในองค์กร — RACI สำหรับ AI governance

**Infographic:** [ai-governance-raci-infographic.html](../assets/ai-governance-raci-infographic.html) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่)

<!-- ═══ ชั้น 1: สรุปหน้าเดียว (~40 บรรทัด) ═══ -->
## สรุปหน้าเดียว

**แก่นในประโยคเดียว:** AI governance ไม่ได้อยู่ที่นโยบาย แต่อยู่ที่ว่าเมื่อ AI ทำพลาด มีชื่อคนรับผิดชอบชัดเจนหรือเปล่า ทุกกิจกรรมต้องมีเจ้าของผลลัพธ์คนเดียว ทุกระบบ AI ที่ใช้จริงต้องมีเจ้าของ และคนตรวจต้องไม่ใช่คนสร้าง

**ภาพเปรียบ:** คนไข้ในโรงพยาบาลมี "แพทย์เจ้าของไข้" หนึ่งคน แม้จะมีแพทย์เฉพาะทางหลายคนมาให้ความเห็น (Consulted) พยาบาลเป็นคนดูแลทุกวัน (Responsible) และญาติได้รับแจ้งอาการ (Informed) แต่การตัดสินใจรักษามีคนรับผิดชอบคนเดียว (Accountable) ส่วนการตรวจคุณภาพมาจากคณะที่ไม่ได้รักษาคนไข้รายนั้น ระบบ AI ก็ต้องมี "เจ้าของไข้" แบบเดียวกัน (ภาพเปรียบ ใช้อธิบายกลไก)

**จำ 3 ข้อ**
1. **4 หมวดงาน และเจ้าของที่ขยับไปตามหมวด** — Strategy & Policy (Board เป็น A) → Build & Buy (Chief AI Officer เป็น A ส่วน Model Owner เป็นคนทำ) → Run & Monitor (Model Owner เป็นทั้ง A และ R) → Assurance (CAIO รายงานบอร์ด, Internal Audit ตรวจอิสระ)
2. **3 กฎ** — หนึ่ง A ต่อหนึ่งบรรทัด (เป็นเจ้าของร่วมเท่ากับไม่มีเจ้าของ) · ทุกระบบ AI ต้องมี model owner ที่มีชื่อ ไม่มีห้ามขึ้นใช้งานจริง · audit ตรวจได้แต่ไม่สร้าง เพื่อรักษาความเป็นอิสระ
3. **ทีมเล็กก็ใช้ได้** — คนเดียวถือหลายบทบาทได้ แต่ทุกบรรทัดต้องมีชื่อคน ในไทย ธปท. ออกแนวทางบริหารความเสี่ยง AI ให้ผู้ให้บริการทางการเงิน (ก.ย. 2568) ที่ให้บอร์ดและผู้บริหารระดับสูงรับผิดชอบ

**คำช่วยจำ:** "หนึ่ง A ต่อบรรทัด · ทุกโมเดลมีเจ้าของไข้ · คนตรวจไม่สร้าง"

**ภาพรวมเป็นขั้นตอน:** Board กำหนดกลยุทธ์และระดับความเสี่ยงที่รับได้ → อนุมัตินโยบาย AI → ขึ้นทะเบียน use case + จัดระดับความเสี่ยง → DPIA, ตรวจ vendor, security/red team, bias → ขึ้นใช้งานพร้อมคนกำกับ → เฝ้าดู drift และรับมือ incident → รายงานความเสี่ยงต่อบอร์ด + audit อิสระ

**Think on Your Feet (60–90 วินาที)** — โครง: Problem → Cause → Solution
> ทุกองค์กรอยากใช้ AI แต่ถ้าวันหนึ่ง AI ปฏิเสธสินเชื่อผิด หรือข้อมูลลูกค้ารั่ว คำถามแรกคือใครรับผิดชอบ มีสามเรื่องครับ
> **ปัญหา** คือคำตอบที่มักได้ยินคือ "ทีม AI" "IT" หรือ "ทุกคนช่วยกัน" ซึ่งแปลว่าไม่มีใคร
> **สาเหตุ** คือเรามีนโยบาย AI แต่ไม่มีตารางว่าใครทำ ใครเป็นเจ้าของผล ใครให้ความเห็น และใครแค่รับทราบ ในแต่ละกิจกรรม
> **ทางแก้** คือทำ RACI สี่หมวด ตั้งแต่วางกลยุทธ์ สร้างหรือซื้อ ใช้งานและเฝ้าดู ไปจนถึงตรวจสอบ แล้วยึดสามกฎ หนึ่งบรรทัดมีเจ้าของคนเดียว ทุกระบบ AI ต้องมีเจ้าของที่มีชื่อ และคนตรวจต้องไม่ใช่คนสร้าง
> สรุปคือ AI governance คือเรื่องความรับผิดชอบก่อนเรื่องนโยบาย ที่องค์กรคุณ ถ้าโมเดลพังพรุ่งนี้ รู้ไหมว่าต้องโทรหาใคร

**ทำพรุ่งนี้ได้เลย:** ไล่ดูระบบ AI ที่ใช้งานจริงอยู่ทุกตัว (รวมที่ซื้อจาก vendor) แล้วเขียนชื่อ model owner หนึ่งคนต่อหนึ่งระบบ ระบบไหนเขียนชื่อไม่ได้ คือความเสี่ยงอันดับแรก

**⚠️ ข้อควรระวัง:** ร่าง พ.ร.บ. AI ของไทยยังอยู่ระหว่างรับฟังความเห็นและผลักดัน (ข่าวกลางปี 2569) ยังไม่ได้ตรวจว่าผ่านแล้วหรือยัง อย่าพูดว่า "กฎหมายบังคับแล้ว" · ตารางในภาพเป็นแม่แบบ บทบาทอย่าง Chief AI Officer หลายองค์กรไทยยังไม่มี ต้องแทนด้วยตำแหน่งที่มีจริง

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## คำถามที่เรื่องนี้ตอบ และทำไมสำคัญตอนนี้
- **คำถาม:** ใครควรทำ ใครเป็นเจ้าของผล ใครให้ความเห็น และใครรับทราบ ในแต่ละกิจกรรมของ AI ตั้งแต่กลยุทธ์ถึงการตรวจสอบ
- **ทำไมสำคัญตอนนี้:** AI ในองค์กรไทยหลุดจาก pilot ไปใช้กับลูกค้าจริงมากขึ้น ธปท. ออกแนวทางบริหารความเสี่ยง AI สำหรับผู้ให้บริการทางการเงินแล้ว และร่างกฎหมาย AI กำลังเดินหน้า ในโน้ต AI ติด pilot มีเหตุผลข้อหนึ่งว่า "ไม่มีเจ้าของ" ตารางนี้คือเครื่องมือแก้ข้อนั้นโดยตรง (ความเห็น)

## ต้นฉบับพูดว่า vs ตีความ
| ต้นฉบับพูดว่า | เราตีความว่า |
|---|---|
| ถ้าไม่มีเจ้าของชัด AI governance จะยุ่งเหยิง | ปัญหาไม่ได้อยู่ที่ไม่มีนโยบาย แต่อยู่ที่นโยบายไม่มีชื่อคนผูกอยู่ |
| Board เป็น A ของกลยุทธ์และนโยบาย แต่เป็นแค่ I ในงานปฏิบัติ | บอร์ดกำหนดว่ารับความเสี่ยงได้แค่ไหน ไม่ต้องลงไปอนุมัติทีละ use case |
| Model Owner เป็น R หรือ A/R ในเกือบทุกบรรทัดของ Build และ Run | model owner คือคนสำคัญที่สุดในตาราง ต้องมีอำนาจจริง ไม่ใช่แค่คนเขียนโมเดล (อนุมาน) |
| CISO เป็น A/R ของ security testing และ red teaming | security ของ AI เป็นความรับผิดชอบของ CISO ไม่ใช่ของทีม AI เอง |
| Internal Audit เป็น A/R เฉพาะการตรวจอิสระ และเป็น I ในงานอื่น | คนตรวจต้องไม่อยู่ในสายสร้าง ตรงกับ line 3 ของ three lines |
| คนเดียวถือหลายบทบาทได้ แต่ทุกบรรทัดต้องมีชื่อ | ไม่มีข้ออ้างว่า "องค์กรเราเล็กเกินจะทำ governance" |

## หลักการสำคัญ
1. **หนึ่ง A ต่อหนึ่งกิจกรรม** — ความรับผิดชอบร่วมทำให้ไม่มีใครรับผิดชอบจริง
2. **ทุกระบบ AI มีเจ้าของที่มีชื่อ** — ไม่มีเจ้าของ ห้ามขึ้นใช้งานจริง
3. **แยกคนสร้างกับคนตรวจ** — audit ที่ช่วยสร้างจะตรวจงานตัวเองไม่ได้
4. **บอร์ดกำหนดกรอบ ไม่ลงรายละเอียด** — risk appetite มาจากบน การอนุมัติรายตัวอยู่ที่ CAIO และ model owner
5. **governance ครอบคลุมทั้งวงจร** — ตั้งแต่กลยุทธ์ สร้าง/ซื้อ ใช้งาน จนถึงตรวจสอบ ไม่ใช่แค่ตอนอนุมัติ
6. **ทะเบียน AI ต้องเป็นปัจจุบัน** — ไม่รู้ว่ามีระบบอะไร ก็กำกับไม่ได้

## เฟรมเวิร์ก
**ตาราง RACI (จากภาพ)** — A = เจ้าของผล, R = คนทำ, C = ให้ความเห็นก่อน, I = แจ้งหลังทำ, — = ไม่เกี่ยว
| กิจกรรม | Board | CAIO | Model Owner | CISO | DPO | Legal & Compliance | Internal Audit |
|---|---|---|---|---|---|---|---|
| **Strategy & Policy** | | | | | | | |
| Set AI strategy and risk appetite | A | R | C | C | C | C | I |
| Approve the AI policy | A | R | I | C | C | C | C |
| Keep the AI inventory current | — | A | R | C | I | I | I |
| **Build & Buy** | | | | | | | |
| Approve new use cases + risk tier | I | A | R | C | C | C | — |
| Data protection impact assessment | — | I | A/R | C | C | C | — |
| Vendor and model due diligence | — | A | R | C | C | C | — |
| Security testing and red teaming | — | I | C | A/R | — | — | — |
| Bias and performance testing | — | A | R | — | C | C | — |
| **Run & Monitor** | | | | | | | |
| Human oversight in production | — | C | A/R | — | — | — | I |
| Monitor drift and performance | — | I | A/R | C | — | — | — |
| Respond to AI incidents | I | A | R | R | C | C | I |
| **Assurance** | | | | | | | |
| Report AI risk to the board | I | A/R | C | C | C | C | C |
| Independent audit of AI controls | I | C | C | C | C | C | A/R |

**อ่านแนวนอน (ความเห็น):** A ขยับลงตามวงจร คือ Board (กลยุทธ์) → CAIO (สร้าง/ซื้อ) → Model Owner (ใช้งาน) → Internal Audit (ตรวจ) ความรับผิดชอบจึงอยู่ใกล้คนที่รู้เรื่องที่สุดในแต่ละช่วง

**ตรวจภาพ:** ทุกบรรทัดมี A คนเดียวจริงตามกฎของภาพ ส่วนบรรทัด incident มี R สองคน (Model Owner + CISO) ซึ่งไม่ผิดกฎ RACI

## วิเคราะห์ 5 มุม
### Business
- เมื่อ AI ทำพลาด องค์กรตอบลูกค้า ผู้กำกับ และสื่อได้ทันทีว่าใครรับผิดชอบ
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: ขยาย use case ได้เร็วขึ้น เพราะผู้บริหารกล้าอนุมัติเมื่อรู้ว่าใครคุม

### Process
- ทุก use case ใหม่ต้องผ่านทะเบียน + จัดระดับความเสี่ยง + DPIA ก่อนขึ้นใช้งาน
- incident ของ AI มีขั้นตอนเหมือน incident ของ IT แต่เพิ่ม DPO และ Legal
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: ไม่มี AI ที่ขึ้นใช้งานโดยไม่มีใครรู้

### People
- model owner ต้องเป็นคนที่มีอำนาจตัดสินใจในกระบวนการนั้น ไม่ใช่แค่ทีมเทคนิค
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: เลิกโยนกันระหว่างธุรกิจกับ IT

### Technology
- ทะเบียน AI, การเฝ้าดู drift, log สำหรับ audit และ red teaming ต้องมีเครื่องมือรองรับ
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: ตอบคำถาม auditor ได้จากระบบ ไม่ต้องรวบรวมเอกสารใหม่ทุกครั้ง

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| RACI | ตารางบทบาท: Responsible (ทำ), Accountable (เจ้าของผล), Consulted (ให้ความเห็นก่อน), Informed (แจ้งหลัง) | ใครทำ ใครรับผิด ใครถาม ใครรู้ | ทำให้ความรับผิดชอบชัด | ตาราง AI governance 13 กิจกรรม | ใส่ A หลายคนในบรรทัดเดียว |
| AI inventory | ทะเบียนระบบ AI ทั้งหมดที่องค์กรใช้ ทั้งสร้างเองและซื้อ | สมุดทะเบียนครุภัณฑ์ของ AI | รู้ว่ามีความเสี่ยงอยู่ที่ไหนบ้าง | ชื่อระบบ เจ้าของ ระดับความเสี่ยง ข้อมูลที่ใช้ | ไม่นับ AI ใน SaaS และ shadow AI |
| Model owner | คนที่เป็นเจ้าของระบบ AI หนึ่งระบบ รับผิดชอบการใช้งาน การเฝ้าดู และความเสี่ยง | แพทย์เจ้าของไข้ | มีคนตอบได้เมื่อระบบมีปัญหา | หัวหน้าฝ่ายสินเชื่อเป็นเจ้าของโมเดลอนุมัติสินเชื่อ | แต่งตั้ง data scientist ที่ไม่มีอำนาจทางธุรกิจ |
| Chief AI Officer (CAIO) | ผู้บริหารที่ดูแลโปรแกรม AI ทั้งองค์กร | หัวหน้าแพทย์ที่ดูแลทั้งแผนก | รวมการอนุมัติ use case และรายงานความเสี่ยงไว้ที่เดียว | CAIO อนุมัติ use case และระดับความเสี่ยง | ไม่มีตำแหน่งนี้ แล้วไม่มีใครรับบทบาทแทน |
| Risk appetite / Risk tier | ระดับความเสี่ยงที่องค์กรยอมรับได้ / การจัดระดับความเสี่ยงของแต่ละ use case | บอกว่ากล้าเสี่ยงแค่ไหน แล้วแยกเคสเบากับหนัก | กำหนดว่าเคสไหนต้องตรวจเข้ม | แชตบอตตอบ FAQ = ต่ำ, อนุมัติสินเชื่อ = สูง | ใช้ขั้นตอนเข้มเท่ากันทุกเคสจนช้า |
| DPIA (Data Protection Impact Assessment) | การประเมินผลกระทบต่อข้อมูลส่วนบุคคลก่อนเริ่มประมวลผล | ตรวจว่าการใช้ข้อมูลนี้เสี่ยงต่อเจ้าของข้อมูลแค่ไหน | ลดความเสี่ยงผิดกฎหมายข้อมูลส่วนบุคคล | ก่อนใช้ข้อมูลลูกค้าฝึกโมเดล | ทำเป็นแบบฟอร์มแล้วไม่ใช้ผลจริง |
| Red teaming | การให้ทีมพยายามโจมตีหรือหลอกระบบ AI เพื่อหาช่องโหว่ก่อนผู้ไม่หวังดี | ซ้อมปล้นเพื่อหาจุดอ่อนของระบบกันขโมย | เจอปัญหาก่อนลูกค้าหรือผู้โจมตีเจอ | prompt injection, หลอกให้เปิดเผยข้อมูล | ทำครั้งเดียวก่อนเปิด แล้วไม่ทำอีก |
| Model drift | ผลงานของโมเดลแย่ลงเพราะข้อมูลหรือสภาพแวดล้อมเปลี่ยน | แผนที่เก่าที่ถนนเปลี่ยนไปแล้ว | โมเดลที่เคยแม่นเริ่มตัดสินใจผิด | พฤติกรรมลูกค้าเปลี่ยนหลังโควิด | ไม่มีใครดูตัวเลขหลังเปิดใช้งาน |

คำที่มีแล้ว: [[glossary#DRI]] — A ใน RACI คือ DRI ของแต่ละกิจกรรม · [[glossary#Three lines model]] — Model Owner = line 1, CISO/DPO/Legal = line 2, Internal Audit = line 3 · [[glossary#Shadow AI]] — AI ที่ไม่อยู่ในทะเบียนคือจุดบอดของตารางนี้ · [[glossary#Human-in-the-loop / Approval gate]] — "human oversight in production" · [[glossary#Evals]] — bias และ performance testing ต้องใช้ evals

## ต้องใช้ AI ร่วมด้วยไหม
- **คำตอบสั้น:** เรื่องนี้คือการกำกับ AI ตัว RACI ไม่ต้องใช้ AI แต่ AI ช่วยงานบางบรรทัดได้ ส่วนการตัดสินใจและความรับผิดชอบเป็นของคนเสมอ (ความเห็น)

| บรรทัดใน RACI | AI ช่วยได้ไหม | เงื่อนไข |
|---|---|---|
| Keep the AI inventory current | ช่วยค้นหา AI ใน SaaS และ log การใช้งานได้ | model owner ยืนยัน |
| Monitor drift and performance | เครื่องมือเฝ้าดูอัตโนมัติช่วยได้ | ต้องมีคนรับ alert ที่มีชื่อ |
| Red teaming | AI ช่วยสร้างกรณีโจมตีได้ | CISO เป็นเจ้าของผล |
| Approve use cases / audit | ไม่ควร | เป็นการตัดสินใจและการตรวจที่ต้องมีคนรับผิดชอบ |

- **สัญญาณว่าใช้ผิดทาง:** ให้ AI ตรวจ AI แล้วถือว่าเป็น audit อิสระ, ใช้ agent ตัดสินใจเรื่องที่มี A เป็นคน

## มุมวิพากษ์
- **ไม่มีฝ่ายบริหารความเสี่ยง (CRO / Risk Management):** ในธนาคารและองค์กรที่ใช้ three lines ฝ่ายความเสี่ยงคือ line 2 หลัก แต่ในตารางมีแค่ CISO, DPO, Legal & Compliance (ความเห็น)
- **ไม่มี vendor, จัดซื้อ และ HR:** AI ส่วนมากในองค์กรไทยมากับ SaaS และพนักงานใช้เอง ตารางเน้นระบบที่ทีมสร้าง
- **บทบาท CAIO รับ A หลายบรรทัด:** ถ้าองค์กรใหญ่ CAIO คนเดียวจะเป็นคอขวด ต้องแบ่ง A ตามระดับความเสี่ยง (เคสความเสี่ยงต่ำให้ model owner อนุมัติเอง)
- **"model owner" ยังกำกวม:** ธุรกิจหรือเทคนิค ภาพนิยามแค่ "owns one system"
- **ข้อดี:** ตารางนี้ใช้งานได้ทันที กฎสามข้อชัด และแยก audit ออกจากการสร้างอย่างถูกต้อง

## นำไปใช้
### จากหลักการสู่การปฏิบัติ
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง | ตัวชี้วัด (baseline) |
|---|---|---|---|
| ตั้ง model owner ให้ทุกระบบ AI ที่ใช้จริง | ผู้รับผิดชอบโปรแกรม AI (CAIO หรือตำแหน่งที่มีจริง) | ได้ชื่อแต่ไม่มีอำนาจ · ไม่ทำ = พังแล้วไม่มีคนตอบ | % ระบบ AI ที่มี owner ที่มีชื่อ (ต้องวัด baseline ก่อน) |
| ทำทะเบียน AI รวมที่มากับ SaaS และ vendor | CAIO + จัดซื้อ + IT | ไม่ครบเพราะ shadow AI · ไม่ทำ = ไม่รู้ว่าเสี่ยงที่ไหน | จำนวนระบบในทะเบียนเทียบกับที่สำรวจเจอ |
| กำหนดระดับความเสี่ยงและเส้นทางอนุมัติตามระดับ | Board กำหนด appetite, CAIO ออกแบบเกณฑ์ | เกณฑ์เข้มเกินจนช้า · ไม่ทำ = ทุกเคสเข้มเท่ากัน | เวลาอนุมัติแยกตามระดับความเสี่ยง |
| แผนรับมือ AI incident | Model owner + CISO | ซ้อมไม่จริง · ไม่ทำ = ตอบช้าเมื่อเกิดเหตุ | เวลาตั้งแต่พบจนควบคุมได้ |

- **ตัวอย่างในบริบทของเรา (ตัวอย่างประกอบ):**
  - **ธนาคารไทยที่ใช้ AI ช่วยพิจารณาสินเชื่อ** — แนวทางของ ธปท. ให้บอร์ดและผู้บริหารระดับสูงรับผิดชอบ จึงต้อง map ตารางนี้กับ three lines: หัวหน้าสินเชื่อเป็น model owner (line 1), risk/compliance/DPO ให้ความเห็นและ challenge (line 2), internal audit ตรวจ (line 3) และลูกค้าต้องรู้ว่ากำลังคุยกับ AI และติดต่อพนักงานได้
  - **บริษัทค้าปลีกขนาดกลางที่ไม่มี CAIO** — CIO รับบทบาท CAIO, หัวหน้าฝ่ายบริการลูกค้าเป็น model owner ของแชตบอต, ที่ปรึกษากฎหมายภายนอกเป็น Legal, DPO เป็นคนเดิมของ PDPA ทุกบรรทัดยังมีชื่อคน

**คำถามสำหรับที่ประชุม (คุยเรื่อง AI governance กับลูกค้า)**
1. ระบบ AI ที่ใช้กับลูกค้าตอนนี้มีกี่ระบบ และแต่ละระบบใครเป็นเจ้าของ
2. ถ้าแชตบอตให้ข้อมูลผิดคืนนี้ ใครเป็นคนแรกที่ต้องรู้ และใครตัดสินใจปิด
3. ใครกำหนดว่า use case ไหนเสี่ยงสูง และใช้เกณฑ์อะไร
4. internal audit เคยตรวจระบบ AI หรือยัง

## เล่าต่อ
**คำถามที่คนฟังอาจถาม + แนวตอบ**
- ถาม (เข้าใจ): Responsible กับ Accountable ต่างกันยังไง → ตอบ: R คือคนลงมือทำ มีหลายคนได้ A คือคนที่ต้องตอบเมื่อผลออกมาผิด ต้องมีคนเดียว
- ถาม (ท้าทาย): องค์กรเราไม่มี Chief AI Officer จะใช้ตารางนี้ได้ไหม → ตอบ: ได้ ให้ตำแหน่งที่มีอยู่รับบทบาทแทน เช่น CIO หรือ CDO สิ่งที่ห้ามคือปล่อยบรรทัดนั้นว่าง
- ถาม (ท้าทาย): ทำไม Internal Audit ไม่ช่วยตั้งแต่ตอนสร้าง จะได้ไม่ต้องแก้ทีหลัง → ตอบ: ถ้าช่วยสร้าง ก็จะตรวจงานตัวเองไม่ได้อย่างอิสระ ให้ความเห็นได้ (C) แต่ไม่เป็นคนสร้างหรือเจ้าของผล
- ถาม (เริ่มยังไง): ควรเริ่มบรรทัดไหน → ตอบ: ทะเบียน AI กับ model owner ก่อน เพราะทุกบรรทัดอื่นต้องรู้ว่ามีระบบอะไรและใครเป็นเจ้าของ

## ทบทวนความจำ
ทบทวนวันที่ 1, 3, 7, 30 — ปิดคำตอบแล้วลองตอบเอง (คำถามชุดนี้ถูกคัดลอกไปที่ [[review]] ด้วย)
1. ถาม: RACI ย่อมาจากอะไร และต่างกันยังไง → ตอบ: Responsible ทำงาน · Accountable เจ้าของผล (คนเดียว) · Consulted ให้ความเห็นก่อน · Informed แจ้งหลัง
2. ถาม: 4 หมวดของ AI governance ในภาพ → ตอบ: Strategy & Policy · Build & Buy · Run & Monitor · Assurance
3. ถาม: 3 กฎของภาพ → ตอบ: หนึ่ง A ต่อบรรทัด · ทุกระบบ AI มี model owner ที่มีชื่อ · audit ตรวจแต่ไม่สร้าง
4. ถาม: ใครเป็น A ของการใช้งานจริงและเฝ้าดู drift → ตอบ: Model Owner (เป็นทั้ง A และ R)
5. ถาม: ในไทย มีแนวทางอะไรที่วางความรับผิดชอบ AI ไว้ที่บอร์ดแล้ว → ตอบ: แนวทางบริหารความเสี่ยง AI ของ ธปท. สำหรับผู้ให้บริการทางการเงิน (ก.ย. 2568) ส่วนร่าง พ.ร.บ. AI ยังอยู่ระหว่างผลักดัน

## เชื่อมโยง
- [[2026-11-11-ai-enterprise-pilot-to-value-gap]] — "ไม่มีเจ้าของ" เป็นสาเหตุหนึ่งที่ AI ติด pilot ตาราง RACI คือเครื่องมือแก้ และทะเบียน AI ช่วยลด shadow AI
- [[2026-11-11-how-a-bank-works-interview]] — RACI นี้ map เข้ากับ three lines ได้ตรง: model owner = line 1, CISO/DPO/Legal = line 2, Internal Audit = line 3
- [[2026-11-12-architecture-lifecycle-management]] — ทั้งสองเรื่องใช้ RACI กับวงจรชีวิต: architecture มี 5 ขั้น AI มี 4 หมวด และทั้งคู่บอกว่า governance ไม่จบที่การอนุมัติ
- [[2026-11-11-multi-agent-orchestration-vs-swarm]] — "อิสระในรั้ว" ของ agent ต้องมีเจ้าของรั้ว คือ model owner และจุดอนุมัติของคน
- [[2026-11-11-ea-stop-enforcing-start-influencing]] — ถ้าการอนุมัติ use case ช้าและเข้มเท่ากันทุกเคส คนจะเลี่ยงไปใช้ shadow AI ต้องแบ่งตามระดับความเสี่ยงและทำให้เป็นบริการ
- **[[2026-11-12-ai-agent-context-types]]:** การเลือกว่า agent เห็น จำ ทำอะไรได้ ต้องอยู่ใน RACI
- [[2026-11-16-ai-agent-reference-architecture]] — ชั้น Policy ของ agent: ใครเป็นเจ้าของ policy และใครอนุมัติงานที่แตะ production
- [[2026-11-17-self-service-data-platform-ai-agents]] — ใครเป็นเจ้าของ agent และข้อมูลที่ agent ใช้
- [[2026-11-17-eaga-constitutional-governance-architecture]] — decision rights ในเส้น traceability ต้องมีเจ้าของตาม RACI
- [[2026-11-17-ai-replayability]] — "คนตรวจไม่สร้าง" ตรงกับ independent verification
- [[2026-11-18-retail-decision-authority-engineering]] — กฎ "หนึ่ง A ต่อบรรทัด" ใช้ตรงกับ decision catalog
- [[2026-11-18-six-layers-ai-governance]] — ชั้น 5 Human Oversight คือ RACI ในโน้ตนั้นที่ลงไปถึงระดับคน
- [[2026-11-18-ai-governance-architecture-discipline]] — Accountability ในรูป RACI
- [[2026-11-19-decision-architecture-strategic-capability]] — ใครเป็นเจ้าของ (RACI)
- [[2026-11-19-strategic-governance-architecture]] — RACI ใช้ทำ accountability model
- [[2026-11-23-project-risk-five-questions-act-deadline]] — การแยกเจ้าของความเสี่ยงกับคนลงมือ ตรงกับหลัก RACI
- [[2026-11-23-ai-governance-target-operating-model]] — RACI ของ AI แบบละเอียด ใช้ตรวจ RACI ในภาพนี้
- [[2026-12-01-enterprise-agile-delivery-model]] — RACI และเจ้าของเดียวต่อการตัดสินใจ ใช้หลักเดียวกัน
- [[2026-12-01-accountability-without-authority-ai-handoff]] — ใครเป็นเจ้าของ AI ด้วย RACI ภาพนี้เพิ่มเรื่องการโอนตามเวลา
- [[2026-12-03-data-governance-to-ai-governance]] — AI system owner ต้องอยู่ใน RACI
- [[2026-12-08-data-to-ai-governance-five-upgrades]] — ใครเป็นเจ้าของ kill switch และกติกา
- [[2026-12-08-ai-ethics-responsible-ai-governance]] — RACI ใช้แบ่งงานซ้อนกันของสามคำนี้ต่อ use case

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->
## ภาคผนวก
### ข้อความจากภาพ
**แหล่งภาพ:** Greg Coquillo, Product Leader (ป้ายชื่อมุมซ้ายบน)

**ชื่อเรื่อง:** WHO OWNS AI IN YOUR COMPANY?
**คำโปรย:** A RACI chart for AI governance: who does it, who owns it, who weighs in
**คำอธิบายสัญลักษณ์:** R Responsible – does the work · A Accountable – owns the outcome · C Consulted – input before · I Informed – told after

**บทบาท (คอลัมน์):** Board — sets risk appetite · Chief AI Officer — runs AI program · Model Owner — owns one system · CISO — security · DPO — privacy advice · Legal & Compliance — laws + regulators · Internal Audit — independent

**ตาราง 13 กิจกรรมใน 4 หมวด:** คัดลอกครบในส่วนเฟรมเวิร์ก (Strategy & Policy 3 บรรทัด · Build & Buy 5 บรรทัด · Run & Monitor 3 บรรทัด · Assurance 2 บรรทัด)

**กล่องท้ายภาพ 3 กล่อง:**
- **One A per row** — Shared ownership means no ownership.
- **Name every model owner** — No AI system goes live without one.
- **Audit checks, never builds** — Keep internal audit independent.

**บรรทัดสุดท้าย:** Small team? One person can hold several roles. Each line still needs a name.

**การจัดกลุ่มในภาพ:**
| สี | กลุ่ม | ความหมาย |
|---|---|---|
| ส้ม (หัวหมวด) | Strategy & Policy, Run & Monitor | สลับสีกับหมวดฟ้าเพื่อแบ่งช่วง |
| น้ำเงิน (หัวหมวด) | Build & Buy, Assurance | — |
| วงเขียว | A หรือ A/R | เจ้าของผล |
| วงน้ำเงิน | R | คนทำ |
| วงส้ม | C | ให้ความเห็น |
| วงเทา | I | รับทราบ |

### โครงสร้างภาพ
- **ประเภทโครง:** ตารางเมทริกซ์ (กิจกรรม × บทบาท) แบ่ง 4 หมวดตามวงจร + กฎ 3 ข้อด้านล่าง
- **ความสัมพันธ์:** หมวดเรียงตามวงจรชีวิตของ AI จากวางแผนถึงตรวจสอบ
- **ลำดับการอ่าน:** หัวเรื่อง → คำอธิบาย RACI → บทบาท → อ่านทีละหมวด → กฎ 3 ข้อ → บรรทัดสุดท้าย
- **ข้อความสำคัญ:** กล่อง "One A per row" และบรรทัด "Each line still needs a name"

**สิ่งที่ภาพเพิ่มจากข้อความ:** การกำหนดบทบาทรายบรรทัด 13 กิจกรรม × 7 บทบาท ซึ่งโพสต์ไม่มี และคำแนะนำสำหรับทีมเล็ก ส่วนโพสต์อธิบาย RACI ให้คนที่ไม่รู้จักเข้าใจ

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| ตารางในภาพมี A คนเดียวทุกบรรทัดตามกฎของตัวเอง | ✅ ตรวจแล้ว 13 บรรทัด | ตรวจจากภาพ |
| (บริบทไทย) ธปท. ออกแนวทางบริหารความเสี่ยง AI ให้ผู้ให้บริการทางการเงิน 12 ก.ย. 2025 บอร์ดและผู้บริหารระดับสูงรับผิดชอบ ลูกค้าต้องรู้ว่าคุยกับ AI และติดต่อคนได้ | ✅ ยืนยันจากสำนักกฎหมาย (ยังไม่ได้เปิดเอกสาร ธปท. ฉบับจริง) | แหล่งรอง: [Tilleke & Gibbins](https://www.tilleke.com/insights/thailand-issues-ai-risk-management-guidelines-for-financial-service-providers/) |
| (บริบทไทย) ร่าง พ.ร.บ. AI: ETDA เปิดรับฟังหลักการ มิ.ย. 2568, ร่างใหม่เผยแพร่ ก.ค. 2569, มี sandbox และให้หน่วยกำกับรายสาขาออกกฎ | ⚠️ ยืนยันจากข่าว สถานะล่าสุดยังไม่ได้ตรวจ | สื่อ: [The Standard](https://thestandard.co/?p=1082318), [กรุงเทพธุรกิจ](https://www.bangkokbiznews.com/tech/ai/1215376), [ฐานเศรษฐกิจ](https://www.thansettakij.com/economy/664191) |
| (มาตรฐานอ้างอิง) ISO/IEC 42001 (ธ.ค. 2023) เป็นมาตรฐานระบบบริหาร AI ที่รับรองได้; NIST AI RMF (ม.ค. 2023) มี Govern, Map, Measure, Manage | ✅ ยืนยันจากแหล่งรอง | แหล่งรอง: [Bradley](https://www.bradley.com/insights/publications/2025/08/global-ai-governance-five-key-frameworks-explained), [CompliancePoint](https://www.compliancepoint.com/assurance/early-ai-security-standards-iso-iec-42001-nist-ai-rmf/) |
| PDPA ไทยบังคับทำ DPIA หรือไม่ | ⚠️ ยังไม่ได้ตรวจ ให้ฝ่ายกฎหมายยืนยัน | — |

### แหล่งอ้างอิง
- Greg Coquillo, "Who Owns AI in Your Company?" — infographic + โพสต์ LinkedIn (ไม่ทราบวันที่)
- Tilleke & Gibbins — Thailand Issues AI Risk Management Guidelines for Financial Service Providers
- ข่าวร่าง พ.ร.บ. AI: The Standard, กรุงเทพธุรกิจ, ฐานเศรษฐกิจ (ลิงก์ในตาราง)
- ISO/IEC 42001, NIST AI RMF — ผ่านแหล่งรอง (ลิงก์ในตาราง)
