---
title: Turn Data Governance Into AI Governance — ต่อยอดหกตัวควบคุมที่มีอยู่แล้ว
source: "Turn Data Governance Into AI Governance" (ภาพ + โพสต์ LinkedIn) — Arosti Nahas (Think AI First) — ลิงก์ไม่ระบุ
source_date: unknown
captured: 2026-12-03
type: infographic
tags: [#AI-governance, #data-governance, #EU-AI-Act, #ISO-42001, #agent-guardrails]
related: [[2026-11-24-data-governance-14-topics-ai-era]], [[2026-11-18-six-layers-ai-governance]], [[2026-11-12-ai-governance-raci-who-owns-ai]], [[2026-12-03-agent-policy-decision-point]], [[2026-12-03-ai-agent-security-control-map]], [[2026-12-08-data-governance-14-capabilities-connected]], [[2026-12-08-data-to-ai-governance-five-upgrades]], [[2026-12-13-data-governance-evolves-into-ai-governance-lumay]], [[2026-12-13-ai-governance-four-layers]]
---

# Turn Data Governance Into AI Governance — ต่อยอดหกตัวควบคุมที่มีอยู่แล้ว

**Infographic:** [data-governance-to-ai-governance-infographic.html](../assets/data-governance-to-ai-governance-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/data-governance-to-ai-governance-infographic.html)

**Replica:** [data-governance-to-ai-governance-replica.html](../assets/data-governance-to-ai-governance-replica.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/data-governance-to-ai-governance-replica.html)

> **คำถามที่เรื่องนี้ตอบ:** ถูกสั่งให้ "ทำ AI governance" แต่ไม่รู้จะเริ่มตรงไหน ต้องเขียนใหม่ทั้งหมด หรือใช้ของที่มีอยู่ได้

## เข้าใจใน 2 นาที
ธนาคารแห่งหนึ่งมีทีม data governance ที่ทำงานมาหลายปีตั้งแต่ PDPA: ทุกชุดข้อมูลมีเจ้าของ มี data catalog มีป้ายระดับความลับ มีระบบสิทธิ์ และมี audit log วันหนึ่งผู้บริหารสั่งให้ทีมนี้ "ทำ AI governance ให้เสร็จในไตรมาส" เพราะธนาคารเริ่มใช้โมเดลให้คะแนนสินเชื่อ และแชตบอตค้นเอกสารสำหรับพนักงานสาขา (ตัวอย่างสมมติ)

แก่นของภาพคือ AI governance ไม่ใช่หน้ากระดาษเปล่า ตัวควบคุมข้อมูลที่ทำอยู่แล้วหกตัว แต่ละตัวอัปเกรดหนึ่งขั้นก็กลายเป็นตัวควบคุม AI และทุกขั้นย้ายความสนใจจาก "อะไรเข้าระบบ" ไปที่ "อะไรออกจากระบบ" เหมือนร้านอาหารที่มีมาตรฐานคัดวัตถุดิบอยู่แล้ว พอจะเปิดครัวอัตโนมัติ ก็ไม่ต้องสร้างมาตรฐานใหม่ทั้งหมด แต่ต้องเพิ่มการตรวจจานที่ออกจากครัวด้วย

### 3 เรื่องที่ต้องจำ
1. **ทำบัญชี AI ให้ครบก่อน** — data catalog กลายเป็น AI inventory (บัญชีรายการ AI ทั้งหมด) ที่บันทึกทุกโมเดล agent prompt และผู้ขาย รวมถึง AI ที่ซ่อนอยู่ในซอฟต์แวร์ที่ซื้อมา (shadow AI) เพราะคุมสิ่งที่ยังไม่เจอไม่ได้ · ในฉากของเรา: เจอว่าระบบ CRM มีฟีเจอร์สรุปบทสนทนาด้วย AI ที่ผู้ขายเปิดไว้โดยไม่มีใครรู้
2. **จัดระดับความเสี่ยงตามงาน ไม่ใช่ตามโมเดล** — ป้ายความลับของข้อมูลกลายเป็นระดับความเสี่ยงของ AI ตามสเกลของ EU AI Act โมเดลภาษาตัวเดียวกันอาจเสี่ยงต่ำในทีมหนึ่ง และเสี่ยงสูงในอีกทีม · ในฉากของเรา: โมเดลให้คะแนนสินเชื่ออยู่ระดับเสี่ยงสูง ส่วนแชตบอตสรุปข่าวภายในเสี่ยงต่ำ
3. **คุมสิ่งที่ AI ทำได้และสิ่งที่ออกมา ไม่ใช่แค่สิ่งที่อ่าน** — เจ้าของข้อมูลกลายเป็นเจ้าของระบบ AI ที่สั่งหยุดได้, lineage กลายเป็นการตามรอยจากข้อมูลถึงการตัดสินใจและเฝ้าดู drift กับ bias, สิทธิ์เข้าถึงกลายเป็น guardrail ของ agent, audit log กลายเป็นหลักฐานการอนุมัติของคน · ในฉากของเรา: แชตบอตต้องค้นได้เฉพาะเอกสารที่พนักงานคนนั้นมีสิทธิ์เห็น เอกสารบอร์ดต้องไม่โผล่ให้พนักงานสาขา

**คำช่วยจำ:** หาให้ครบ · จัดระดับตามงาน · คุมทางออก

### ระวัง
- การจับคู่หกต่อหกเป็นวิธีเริ่ม ไม่ใช่ครบทุกเรื่อง เรื่องที่ไม่มีคู่ในฝั่งข้อมูล เช่น การทดสอบโมเดล ความปลอดภัยจาก prompt injection และสัญญากับผู้ขาย ยังต้องเพิ่มเอง

### เล่าต่อใน 1 นาที
> AI governance ไม่ต้องเริ่มจากศูนย์ครับ ถ้าทำ data governance อยู่แล้ว มีหกตัวที่อัปเกรดได้ สมมติธนาคารจะใช้ AI ให้คะแนนสินเชื่อกับแชตบอตค้นเอกสาร เรื่องแรก เอา data catalog มาทำบัญชี AI ให้ครบ รวม AI ที่ผู้ขายแอบเปิดในระบบที่ซื้อมา เรื่องที่สอง เอาป้ายความลับมาทำระดับความเสี่ยง และจัดตามงานที่ AI ทำ ไม่ใช่ตามชื่อโมเดล เรื่องที่สาม คุมทางออก ให้มีเจ้าของที่สั่งหยุดได้ ตามรอยได้ว่าการตัดสินใจมาจากไหน และงานเสี่ยงสูงมีคนเซ็น

### ทำพรุ่งนี้
เปิด data catalog ที่มีอยู่ แล้วเพิ่มแท็บใหม่ชื่อ "AI ที่ใช้อยู่" ถามแต่ละฝ่ายว่าใช้ AI อะไรบ้าง รวมฟีเจอร์ AI ในซอฟต์แวร์ที่ซื้อมา

---

## เจาะลึก
### โครงของต้นฉบับ
สองคอลัมน์ Layer 1 Data governance → EXTEND → Layer 2 AI governance หกแถว มีภาพเล็กตรงกลางแต่ละแถว

| ตัวควบคุมข้อมูล | อัปเกรดเป็น | สิ่งที่เพิ่ม |
|---|---|---|
| 01 Data owner | AI system owner | รับผิดชอบผลลัพธ์ สั่งหยุดหรือปลดระบบได้ |
| 02 Data catalog | AI inventory | บันทึกโมเดล agent prompt ผู้ขาย และ shadow AI |
| 03 Sensitivity labels | AI risk tiers | ระดับตาม EU AI Act · credit scoring อยู่ high risk |
| 04 Lineage & quality | Output tracing | ตามรอยจากแหล่งถึงการตัดสินใจ ดู drift และ bias |
| 05 Access control | Agent guardrails | RAG ตามสิทธิ์ต้นทาง · agent มีขีดจำกัดการกระทำ |
| 06 Audit logs | Human oversight | คนเซ็นงานเสี่ยงสูง แมปกับ ISO/IEC 42001 |

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| Give them the power to switch it off, or the role is just a title | เจ้าของระบบ AI ต้องมีอำนาจจริง เขียนไว้ใน RACI **(เรียบเรียง)** |
| Tier the use case, not the model | ทะเบียน AI ต้องเก็บที่ระดับ use case ไม่ใช่ระดับโมเดล **(เรียบเรียง)** |
| Cap what agents can do, not just what they can read | ตรงกับ PDP: ตัดสินทุกการกระทำก่อนลงมือ **(ความเห็น)** |
| from what goes into your systems to what comes out | data governance คุมขาเข้า AI governance ต้องคุมขาออกเพิ่ม **(เรียบเรียง)** |

### มุมวิพากษ์
- EU AI Act เป็นกฎหมายยุโรป ใช้เป็นสเกลอ้างอิงได้ แต่องค์กรไทยต้องดูหลักเกณฑ์ของผู้กำกับไทยด้วย **(ความเห็น)**
- ISO/IEC 42001 เป็นมาตรฐานระบบบริหาร ไม่ได้ทำให้ถือว่าผ่าน EU AI Act อัตโนมัติ
- ภาพไม่ได้พูดถึงความต่างของ agent ที่ทำงานต่อเนื่อง เช่น การส่งงานต่อระหว่าง agent และความจำของ agent

### นำไปใช้
- **หัวหน้า data governance** · ตัดสินว่าจะเพิ่มทะเบียน AI ในระบบ catalog เดิมหรือแยก · วัดจำนวน AI ที่ลงทะเบียนเทียบกับที่สำรวจเจอ (ต้องวัดก่อน)
- **Risk + เจ้าของ use case** · ตัดสินระดับความเสี่ยงของแต่ละ use case · วัดสัดส่วน use case ที่มีระดับและเจ้าของ
- **ทีม platform** · ตัดสินให้ RAG ใช้สิทธิ์ของผู้ถาม · วัดจำนวนคำตอบที่ดึงเอกสารเกินสิทธิ์จากการทดสอบ (เป้าศูนย์)

### คนฟังอาจถาม
- **"ไทยต้องใช้ EU AI Act ไหม"** — ไม่บังคับ ถ้าไม่ได้ทำธุรกิจในยุโรป แต่สเกลความเสี่ยงของมันใช้เป็นจุดตั้งต้นได้ดี
- **"shadow AI คืออะไร"** — AI ที่ใช้อยู่โดยไม่มีใครลงทะเบียน เช่น ฟีเจอร์ AI ที่ผู้ขายเปิดในซอฟต์แวร์ที่ซื้อมา หรือพนักงานใช้แชตบอตภายนอก
- **"เริ่มตัวไหนก่อน"** — ผู้เขียนบอกให้เริ่มที่ AI inventory

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| AI system owner | คนที่รับผิดชอบผลลัพธ์ของระบบ AI และมีอำนาจหยุดหรือปลดระบบ | เจ้าของที่กดปุ่มหยุดได้ | มีคนตอบได้เมื่อ AI ตัดสินผิด | หัวหน้าสินเชื่อเป็นเจ้าของโมเดลให้คะแนน | ตั้งชื่อเจ้าของแต่ไม่มีอำนาจหยุด |
| AI risk tier | ระดับความเสี่ยงของ use case AI | ป้ายเสี่ยงต่ำถึงห้ามใช้ | กำหนดระดับการควบคุมที่ต้องมี | ให้คะแนนสินเชื่อ = high risk | จัดระดับตามโมเดลแทนตาม use case |
| Shadow AI | AI ที่ใช้อยู่โดยไม่อยู่ในทะเบียน | AI ที่ไม่มีใครรู้ว่ามี | ความเสี่ยงที่ไม่มีใครคุม | ฟีเจอร์สรุปใน CRM ที่ผู้ขายเปิด | สำรวจแค่โครงการ AI ที่ทีม IT สร้างเอง |
| Output tracing | การตามรอยการตัดสินใจกลับไปที่รุ่นโมเดลและข้อมูล | ใบเสร็จของคำตอบ | อธิบายและแก้ไขเมื่อผิด | ปฏิเสธสินเชื่อรายนี้ใช้โมเดล v3 กับข้อมูลวันที่ไหน | ตามรอยแค่ตอนทดสอบ ไม่ดู drift หลังใช้จริง |
| ISO/IEC 42001 | มาตรฐานสากลของระบบบริหารจัดการ AI (ฉบับ 2023) | ISO สำหรับการบริหาร AI | ใช้จัดหลักฐานให้ตรวจสอบซ้ำได้ | แมปบันทึกการอนุมัติเข้ากับข้อกำหนด | คิดว่าได้ ISO แล้วผ่านกฎหมายทุกฉบับ |

**คำที่มีอยู่แล้ว:** [[glossary#AI inventory]] · [[glossary#Policy Decision Point (PDP)]] — ใช้คุม "สิ่งที่ agent ทำได้"

## ทบทวนความจำ
1. แก่นของภาพคืออะไร → AI governance ไม่ใช่หน้ากระดาษเปล่า ต่อยอดหกตัวควบคุมข้อมูลที่มีอยู่
2. Data catalog อัปเกรดเป็นอะไร → AI inventory ที่รวม shadow AI
3. จัดระดับความเสี่ยงตามอะไร → ตาม use case ไม่ใช่ตามโมเดล
4. Access control อัปเกรดเป็นอะไร → agent guardrails: RAG ตามสิทธิ์ต้นทาง agent มีขีดจำกัดการกระทำ
5. Audit logs แมปกับมาตรฐานอะไร → ISO/IEC 42001

## เชื่อมโยง
- [[2026-11-24-data-governance-14-topics-ai-era]] — data governance ฐานเดิมรองรับชั้น AI แนวคิดเดียวกัน
- [[2026-11-18-six-layers-ai-governance]] — "นับ AI ให้ครบก่อน" ตรงกับการเริ่มที่ AI inventory
- [[2026-11-12-ai-governance-raci-who-owns-ai]] — AI system owner ต้องอยู่ใน RACI
- [[2026-12-03-agent-policy-decision-point]] — agent guardrails ทำได้จริงด้วย PDP และ PEP
- [[2026-12-03-ai-agent-security-control-map]] — มองฝั่งความปลอดภัยของ agent คู่กัน
- [[2026-12-08-data-governance-14-capabilities-connected]] — ต่อยอดตัวควบคุมข้อมูลเป็นตัวควบคุม AI
- [[2026-12-08-data-to-ai-governance-five-upgrades]] — ชื่อเรื่องเดียวกัน คนละผู้เขียน ต่อยอดหกตัวควบคุมอีกชุด
- [[2026-12-13-data-governance-evolves-into-ai-governance-lumay]] — หกตัวควบคุมเดิมที่อัปเกรดทีละขั้น
- [[2026-12-13-ai-governance-four-layers]] — ต่อยอดจาก data governance

## ภาคผนวก
### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| EU AI Act แบ่งระดับความเสี่ยง (minimal · limited · high · unacceptable/prohibited) และการให้คะแนนเครดิตบุคคลเป็น high risk ตาม Annex III(5)(b) | ✅ ยืนยัน | หน่วยงาน — [EBA letter on AI Act mapping](https://www.eba.europa.eu/sites/default/files/2025-11/2019d1b5-59f8-4149-ad3b-23cfcd4388a1/EBA%20Chair%20letter%20to%20Mr%20Berrigan%20and%20Mr%20Viola%20on%20outcome%20of%20EBA%E2%80%99s%20AI%20Act%20mapping%20exercise.pdf) · [EC: Navigating the AI Act](https://digital-strategy.ec.europa.eu/en/faqs/navigating-ai-act) · [Forvis Mazars](https://www.forvismazars.com/ie/en/insights/news-opinions/eu-ai-act-different-risk-levels-of-ai-systems) |
| ISO/IEC 42001 เป็นมาตรฐานระบบบริหาร AI (2023) | ✅ ยืนยัน · ใช้เป็นหลักฐานได้ แต่ไม่ได้ทำให้ถือว่าผ่าน EU AI Act อัตโนมัติ | [CSA whitepaper 2026](https://labs.cloudsecurityalliance.org/research-rb/csa-whitepaper-eu-ai-act-iso42001-enterprise-compliance-2026/) |
| การจับคู่หกต่อหก | ⚠️ ความเห็นของผู้เขียน | ภาพต้นฉบับ |

### แหล่งอ้างอิง
- Arosti Nahas (Think AI First) — "Turn Data Governance Into AI Governance" (ภาพ + โพสต์ LinkedIn)

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว:**
- หัว: Turn Data Governance Into AI Governance · You already run the controls. Each one needs one upgrade. · Arosti Nahas, Think AI First
- LAYER 1 Data governance — EXTEND → — LAYER 2 AI governance
- 01 Data owner: A named owner signs off on every dataset. → AI system owner: Owns model outputs. Can pause or retire the system. (ภาพ: dataset ---- model ปุ่มหยุด)
- 02 Data catalog: Every dataset listed with its source and owner. → AI inventory: Logs every model, agent, prompt and vendor, shadow AI too. (ภาพ: model ✓ · agent ✓ · prompt · shadow AI)
- 03 Sensitivity labels: Public, internal and confidential tags on all data. → AI risk tiers: EU AI Act tiers. Credit scoring lands in high risk. (ภาพ: แท่งระดับ มีป้าย Credit)
- 04 Lineage and quality: Source to report, with accuracy and completeness checks. → Output tracing: Traces source to model to decision. Flags drift and bias. (ภาพ: source → model → decision · drift)
- 05 Access control: Roles decide which people can see which data. → Agent guardrails: RAG keeps source permissions. Agents get hard action limits. (ภาพ: RAG ✓ · agent ✕ action)
- 06 Audit logs: Access and change logs kept for every system. → Human oversight: Human sign-off on high-risk calls, mapped to ISO/IEC 42001. (ภาพ: log · sign-off ✓)

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `AI governance is not a blank page` — แปล: AI governance ไม่ใช่หน้ากระดาษเปล่า
2. `You can't govern what you haven't found` — แปล: คุมสิ่งที่ยังหาไม่เจอไม่ได้
3. `Tier the use case, not the model` — แปล: จัดระดับตาม use case ไม่ใช่ตามโมเดล
4. `Cap what agents can do, not just what they can read` — แปล: จำกัดสิ่งที่ agent ทำได้ ไม่ใช่แค่สิ่งที่อ่านได้
5. `from what goes into your systems to what comes out of them` — แปล: จากสิ่งที่เข้าระบบ ไปสู่สิ่งที่ออกจากระบบ

**อ้างตรง:** "Don't build AI governance from zero. Extend what you already own."
**อ้างอิง:** Arosti Nahas · Turn Data Governance Into AI Governance (ภาพ + โพสต์ LinkedIn) · ลิงก์ไม่ระบุ · บันทึก 2026-12-03
