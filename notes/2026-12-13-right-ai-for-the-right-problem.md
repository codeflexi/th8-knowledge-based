---
title: AI ให้ถูกกับโจทย์ — ห้าประเภท ห้างานต่างกัน เริ่มจากกฎก่อน (Anurag Karuparti)
source: Infographic "The Right AI for the Right Problem" — Anurag (Anu) Karuparti — LinkedIn post + infographic (แนบโดยผู้ใช้)
source_date: unknown
captured: 2026-12-13
type: infographic
tags: [#use-case-selection, #ai-adoption, #agentic-AI, #machine-learning]
related: [[2026-12-13-should-this-task-be-an-ai-agent]], [[2026-12-13-hidden-costs-of-ai-eight-layers]], [[2026-12-13-ai-sdlc-15-concepts]], [[2026-12-13-ai-driven-adaptive-backfill]], [[2026-12-15-agentic-orchestration-when-not-to]]
---

# AI ให้ถูกกับโจทย์ — ห้าประเภท ห้างานต่างกัน เริ่มจากกฎก่อน

**Replica TH8 theme:** [2026-12-13-right-ai-th8.html](../assets/2026-12-13-right-ai-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-right-ai-th8.html)

**Infographic:** [2026-12-13-right-ai-infographic.html](../assets/2026-12-13-right-ai-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-right-ai-infographic.html)

## คำถาม
ทีมเสนอใช้ LLM หรือ agent กับทุกปัญหา จะรู้ได้อย่างไรว่าโจทย์นี้ต้องใช้ AI แบบไหน หรือจริง ๆ แค่กฎธรรมดาก็พอ

## เข้าใจใน 2 นาที
**ฉาก (ตัวอย่างสมมติ):** ฝ่ายบัญชีเจ้าหนี้ของบริษัทจัดจำหน่ายแห่งหนึ่งรับใบแจ้งหนี้เดือนละ 8,000 ใบ ทีมเสนอให้ agent "ตรวจใบแจ้งหนี้ทั้งหมด" พอแยกงานตามประเภท AI กลับเห็นชัดว่า
- เช็กว่ายอดเกินวงเงินอนุมัติ 500,000 บาทไหม และ PO ตรงกับใบรับของไหม → **กฎ (Rules & Logic)** เขียนเป็นเงื่อนไขได้ ตรวจย้อนหลังได้ทุกครั้ง
- อ่านข้อความจากใบแจ้งหนี้ที่เป็นภาพสแกน → **Deep Learning (OCR)**
- คาดว่าเดือนหน้าต้องเตรียมเงินจ่ายเท่าไร → **Classical ML (forecasting)**
- ร่างอีเมลถามผู้ขายเมื่อเอกสารไม่ครบ → **Generative AI**
- ใบที่ไม่ตรงและต้องไล่ข้ามหลายระบบ (PO, ใบรับของ, สัญญา) แล้วตัดสินว่าส่งใคร → **Agent** ใช้กับส่วนนี้เท่านั้น

**แก่น:** AI มีห้าประเภทที่ทำงานต่างกัน ยิ่งขึ้นไปทาง agent ยิ่งทำได้กว้าง แต่ยิ่งคาดเดายาก ตรวจยาก และแพง ผู้เขียนแนะนำให้เริ่มจากโจทย์ ถ้ากฎแก้ได้ให้ใช้กฎ แล้วค่อยขยับไปใช้โมเดลที่ให้ผลเป็นความน่าจะเป็นเมื่อโจทย์ต้องการจริง

### 3 เรื่องที่ต้องจำ
1. **ห้าประเภท ห้างาน** — Agent: เข้าใจเป้าหมาย ตัดสินใจ และลงมือ · Generative AI: สร้าง แปลง สรุปเนื้อหา · Deep Learning: จับรูปแบบซับซ้อนจากข้อมูลจำนวนมาก (ภาพ เสียง OCR) · Classical ML: ใช้ข้อมูลอดีตทำนายอนาคต (ยอดขาย churn เครดิต) · Rules & Logic: ใช้กฎที่กำหนดไว้กับเงื่อนไข (ตรวจสิทธิ์ อนุมัติ คำนวณภาษี) ในฉาก: ใบแจ้งหนี้งานเดียวใช้ได้ทั้งห้าประเภท คนละขั้น
2. **แต่ละประเภทมีจุดอ่อนของตัวเอง** — agent ดีบักยากที่สุด ใช้เมื่อเส้นทางเขียนล่วงหน้าไม่ได้ · Generative AI เก่งร่าง แต่ไม่ควรให้เป็นเจ้าของตัวเลขสุดท้าย · Deep Learning ต้องการข้อมูลมาก · Classical ML ยังสร้างคุณค่าเงียบ ๆ อยู่มาก · กฎดูน่าเบื่อแต่ตรวจย้อนหลังได้ครบ ซึ่งผู้กำกับดูแลอยากเห็น ในฉาก: ยอดเงินที่จะจ่ายต้องมาจากกฎและระบบบัญชี ไม่ใช่ข้อความที่ LLM สรุป
3. **เริ่มจากกฎ แล้วขยับเมื่อจำเป็น** — ทักษะที่ยากในปี 2026 คือรู้ว่าเมื่อไรโจทย์ต้องการแค่กฎ ผู้เขียนยกตัวอย่างการใช้ LLM ตรวจว่าใบแจ้งหนี้ต่ำกว่า 10,000 ดอลลาร์ไหม ซึ่งเป็น if-statement ที่มาพร้อมบิล API ก้อนใหญ่ ในฉาก: ครึ่งหนึ่งของงานตรวจใบแจ้งหนี้เป็นกฎ

### เล่าต่อใน 1 นาที
"AI มีห้าแบบ ทำงานต่างกัน agent ลงมือเองได้ · generative สร้างและสรุปเนื้อหา · deep learning อ่านภาพ เสียง OCR · classical ML ทำนายจากข้อมูลอดีต · และกฎธรรมดา ยกตัวอย่างงานตรวจใบแจ้งหนี้ เช็กวงเงินและจับคู่ PO เป็นกฎ อ่านใบสแกนใช้ OCR คาดเงินจ่ายเดือนหน้าใช้ ML ร่างอีเมลใช้ generative เหลือแค่ใบที่ต้องไล่หลายระบบที่คุ้มให้ agent ทำ หลักคือเริ่มจากกฎ แล้วค่อยขยับเมื่อโจทย์ต้องการจริง"

### ทำพรุ่งนี้
เอาโครงการ AI ที่กำลังเสนออยู่หนึ่งเรื่อง แตกเป็นขั้น แล้วติดป้ายแต่ละขั้นด้วยหนึ่งในห้าประเภท นับว่ามีกี่ขั้นที่เป็นกฎ

## เจาะลึก

### ห้าประเภทและงานที่เหมาะ (ตามภาพ)
| ประเภท | ทำอะไร | งานที่เหมาะ | จุดอ่อน (จากโพสต์) |
|---|---|---|---|
| AI Agents & Agentic AI | เข้าใจเป้าหมาย ตัดสินใจ ลงมือ | process อัตโนมัติทั้งสาย · แก้ปัญหาบริการเอง · ค้นข้อมูล · จัดตารางหลายขั้น · ส่งงานข้ามระบบ | ดีบักยากที่สุด |
| Generative AI | สร้าง แปลง สรุปเนื้อหา | เนื้อหาและโค้ด · สรุปเอกสารยาว · ตอบลูกค้า · รายงานและข้อเสนอ · การตลาด | ไม่รับประกันความถูกต้อง |
| Deep Learning | จับรูปแบบจากข้อมูลมาก | เข้าใจภาพและวิดีโอ · รู้จำเสียง · ตรวจของเสียในโรงงาน · OCR · แนะนำสินค้า | ต้องการข้อมูลมาก |
| Classical ML / Predictive AI | ใช้ข้อมูลอดีตทำนายอนาคต | พยากรณ์ยอดขาย · churn · เครดิตและความเสี่ยง · ซ่อมบำรุงเชิงพยากรณ์ · ตั้งราคา | (ผู้เขียนชมว่าสร้างรายได้มาก) |
| Rules & Logic | ใช้กฎกับเงื่อนไข | ตรวจ compliance · ตรวจสิทธิ์ · workflow อนุมัติ · คำนวณราคาและภาษี · fraud แบบกฎ | ไม่ยืดหยุ่น แต่ตรวจย้อนหลังได้ |

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| Start from the problem. Use rules if they solve it | สอดคล้องกับ Anthropic ที่ให้ตัดทางเลือกที่ง่ายกว่าก่อนสร้าง agent ([[2026-12-13-should-this-task-be-an-ai-agent]]) |
| Never let generative AI own the final number | ตัวเลขที่ใช้ตัดสินควรมาจากระบบบันทึกหรือกฎ LLM อธิบายได้ แต่ไม่ควรเป็นต้นทาง (ความเห็น) |
| Which layer is your team over-engineering? | งานจริงมักต้องผสมหลายประเภท การเลือกจึงทำรายขั้น ไม่ใช่รายโครงการ (อนุมาน) |

### มุมวิพากษ์
- ภาพจัดเป็นห้ากล่องแยกกัน แต่จริง ๆ ซ้อนกัน: generative AI สร้างบน deep learning และ agent มักใช้ LLM เป็นตัวคิด
- "500 labelled examples ยังไม่พอสำหรับ deep learning" เป็นกฎคร่าว ๆ ปัจจุบันการ fine-tune โมเดลที่ฝึกมาแล้วใช้ข้อมูลน้อยกว่านั้นได้ในหลายงาน (ความเห็น)
- "Classical ML สร้างรายได้มากกว่าแชตบอททั้งตลาดรวมกัน" และ "บิล API 40,000 ดอลลาร์" เป็นข้ออ้างเชิงวาทศิลป์ ไม่มีแหล่ง
- ข้อดี: บังคับให้ทีมพูดถึงประเภทของโจทย์ก่อนเลือกเครื่องมือ

### นำไปใช้
- **เจ้าของกระบวนการ** · ตัดสินประเภท AI ของแต่ละขั้น · วัดสัดส่วนขั้นที่เป็นกฎ (ต้องวัดก่อน)
- **ทีมสถาปัตยกรรม / AI CoE** · ตัดสินว่าข้อเสนอที่ใช้ LLM กับงานกฎต้องอธิบายเหตุผล · วัดต้นทุนต่อรายการเทียบกับทางเลือกแบบกฎ
- **ผู้ตรวจสอบภายใน / compliance** · ตัดสินว่าขั้นไหนต้องตรวจย้อนหลังได้ 100% · วัดสัดส่วนการตัดสินใจที่มีร่องรอยครบ

### คนฟังอาจถาม
1. แล้ว RPA อยู่ตรงไหน → เป็นเครื่องมือรันขั้นตอนตามกฎบนหน้าจอ ใกล้กับ Rules & Logic (ความเห็น)
2. ใช้หลายประเภทในงานเดียวได้ไหม → ได้ และงานส่วนใหญ่ควรเป็นแบบนั้น เช่น OCR → กฎ → agent เฉพาะเคสยาก
3. ทำไมกฎถึงยังสำคัญในยุค AI → ถูก เร็ว และตรวจย้อนหลังได้ครบ เหมาะกับงานที่ต้องอธิบายผู้กำกับดูแล

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Rules & Logic | ระบบที่ตัดสินด้วยเงื่อนไขที่กำหนดไว้ | ถ้า… แล้ว… | ถูก เร็ว ตรวจย้อนได้ | ยอดเกินวงเงินต้องอนุมัติเพิ่ม | ใช้ LLM ทำงานนี้ |
| Predictive AI | ML ที่ทำนายผลจากข้อมูลอดีต | ดูอดีตเดาอนาคต | วางแผนเงินและสต็อก | พยากรณ์เงินจ่ายเดือนหน้า | ข้อมูลอดีตไม่สะท้อนอนาคต |
| Deterministic vs probabilistic | ได้ผลเดิมทุกครั้ง vs ได้ผลเป็นความน่าจะเป็น | เครื่องคิดเลข vs คนเดา | ความเสี่ยงและการตรวจสอบต่างกัน | กฎภาษี vs LLM สรุป | ใช้แบบหลังกับงานที่ต้องแม่น 100% |

[[glossary#Agent-shaped]]

## ทบทวนความจำ
1. AI ห้าประเภทในภาพคืออะไร → Agent · Generative AI · Deep Learning · Classical ML / Predictive AI · Rules & Logic
2. agent เหมาะเมื่อไร → เมื่อเส้นทางของงานเขียนล่วงหน้าไม่ได้ และต้องตัดสินใจข้ามหลายระบบ
3. ทำไมไม่ควรให้ generative AI เป็นเจ้าของตัวเลขสุดท้าย → ร่างเก่ง แต่ไม่รับประกันความถูกต้อง
4. Rules & Logic เหมาะกับงานแบบไหน → ตรวจสิทธิ์ อนุมัติ คำนวณราคาและภาษี compliance ที่ต้องตรวจย้อนได้
5. หลักการเลือกของผู้เขียนคืออะไร → เริ่มจากโจทย์ ใช้กฎถ้าแก้ได้ แล้วค่อยขยับไปโมเดลเชิงความน่าจะเป็นเมื่อจำเป็น

## เชื่อมโยง
- [[2026-12-13-should-this-task-be-an-ai-agent]] — ตัดทางที่ง่ายกว่าก่อนสร้าง agent
- [[2026-12-13-hidden-costs-of-ai-eight-layers]] — ต้นทุนที่ทำให้ "ใช้กฎก่อน" สมเหตุสมผล
- [[2026-12-13-ai-sdlc-15-concepts]] — AI ในงานพัฒนาซอฟต์แวร์
- [[2026-12-13-ai-driven-adaptive-backfill]] — ส่วนไหนเป็นกฎได้ ใช้กฎ
- [[2026-12-15-agentic-orchestration-when-not-to]] — AI ห้าประเภท ตรงกับข้อ 01

## ภาคผนวก
### โครงสร้างภาพ
พื้นขาว หัวดำ "THE RIGHT AI FOR THE RIGHT PROBLEM" (RIGHT PROBLEM ไล่สีน้ำเงิน-เขียว) · กล่องซ้าย "Types of AI — Which one actually solves your problem?" ไอคอนสมอง · เส้นแตกไปห้ากล่อง (สีเขียว ม่วง ส้ม เขียว ม่วง) · แต่ละกล่องแตกเป็นห้าป้ายงานพร้อมไอคอน ใต้หัว "Where they fit" · ท้าย: Follow me on LinkedIn, newsletter.karuparti.com · แถบม่วง Anurag(Anu) Karuparti "Helping leaders architect AI agents at scale" พร้อมรูป (ไม่ทำซ้ำรูป)

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง |
|---|---|---|
| ใช้ LLM ตรวจยอด < 10,000 ดอลลาร์ = บิล API 40,000 ดอลลาร์ | ⚠️ ตัวอย่างเชิงวาทศิลป์ ไม่มีแหล่ง | — |
| Classical ML สร้างรายได้มากกว่าแชตบอททุกตัวรวมกัน | ⚠️ ความเห็นของผู้เขียน ไม่มีแหล่ง | — |
| 500 ตัวอย่างที่ติดป้ายยังไม่พอสำหรับ deep learning | ⚠️ กฎคร่าว ๆ ขึ้นกับงานและการใช้โมเดลที่ฝึกมาแล้ว | — |

## ถ้อยคำจากต้นฉบับ
- หัว: "THE RIGHT AI FOR THE RIGHT PROBLEM" · กล่องกลาง "Types of AI — Which one actually solves your problem?" · หัวคอลัมน์ "Where they fit"
- AI Agents & Agentic AI — "Understand goals, make decisions, and take action": End-to-end process automation · Autonomous service resolution · Research & information gathering · Multi-step scheduling & bookings · Intelligent routing across systems
- Generative AI — "Creates, transforms, and summarises content": Content and code generation · Long-document summarisation · Conversational customer support · Reports, proposals, and drafts · Marketing content & visual creation
- Deep Learning — "Recognises complex patterns from large datasets": Image and video understanding · Speech and voice recognition · Manufacturing defect detection · OCR and handwriting recognition · Personalised recommendations
- Classical ML / Predictive AI — "Uses historical data to predict future outcomes": Demand and sales forecasting · Customer churn prediction · Credit and risk assessment · Predictive maintenance · Dynamic pricing and optimisation
- Rules & Logic — "Applies predefined rules to specific conditions": Compliance and policy validation · Eligibility checks · Approval workflows · Pricing and tax calculations · Rule-based fraud detection
- ท้าย: Follow me on LinkedIn & Join my newsletter for Agentic AI strategies that deliver real business ROI — newsletter.karuparti.com · Anurag(Anu) Karuparti — Helping leaders architect AI agents at scale
- คำพูดเด่นจากโพสต์: "an if-statement wearing a $40,000 API bill"
