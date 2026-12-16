---
title: เทคนิคจัดลำดับงานของ product — สิบเครื่องมือ ใช้คนละคำถาม
source: Infographic "Product Prioritization Techniques" + LinkedIn post "Helpfull for Product Owners" — ผู้เขียนไม่ระบุในภาพ (แนบโดยผู้ใช้)
source_date: unknown
captured: 2026-12-13
type: infographic
tags: [#product-management, #prioritization, #WSJF, #RICE]
related: [[2026-12-13-business-service-design-methodologies]], [[2026-12-13-value-stream-in-enterprise-architecture]]
---

# เทคนิคจัดลำดับงานของ product — สิบเครื่องมือ ใช้คนละคำถาม

**Replica TH8 theme:** [2026-12-13-prioritization-th8.html](../assets/2026-12-13-prioritization-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-prioritization-th8.html)

**Infographic:** [2026-12-13-prioritization-infographic.html](../assets/2026-12-13-prioritization-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-prioritization-infographic.html)

## คำถาม
backlog ยาวกว่าเวลา งบ และคนเสมอ ทุกฝ่ายมีเรื่องด่วนของตัวเอง product owner จะตัดสินอย่างไรว่าอะไรทำก่อน อะไรรอ และอะไรไม่ทำ โดยอธิบายเหตุผลได้

## เข้าใจใน 2 นาที
**ฉาก (ตัวอย่างสมมติ):** เครือร้านค้าปลีกแห่งหนึ่งมีแอปสมาชิก ไตรมาสหน้าทำได้ราวสามเรื่อง แต่ backlog มีสี่: เชื่อม payment API ใหม่ ปรับหน้าแอป รายงานยอดขายสาขา และปรับระบบหลังบ้าน ฝ่ายการเงินอยากได้ payment ก่อนเพราะสัญญาผู้ให้บริการเดิมหมดอายุ ฝ่ายการตลาดอยากปรับหน้าแอป ผู้จัดการสาขาอยากได้รายงาน product owner ใช้สามเครื่องมือ: **100-point** ให้ผู้เกี่ยวข้องแบ่งคะแนน (payment 40 · หน้าแอป 25 · รายงาน 20 · หลังบ้าน 15) เพื่อเห็นความเห็นตรงกัน · **cost of delay** ถามว่าถ้าเลื่อน payment จะเสียอะไร (สัญญาหมด ค่าธรรมเนียมสูงขึ้น) · **WSJF** หารต้นทุนการรอด้วยขนาดงาน เพื่อเลือกเรื่องที่ให้คุณค่าต่อแรงสูงสุดก่อน แล้วสื่อสารลำดับใน roadmap

**แก่น:** การจัดลำดับตอบสามคำถาม: สร้างอะไร สร้างอะไรก่อน และตั้งใจเลื่อนหรือไม่สร้างอะไร ภาพรวบรวมสิบเทคนิค แต่ละเทคนิคเหมาะกับงานต่างกัน product owner ที่มีหลายเครื่องมือจะตัดสินใจได้โปร่งใสและเชิงกลยุทธ์มากขึ้น เป้าหมายตามผู้เขียน: สร้างสิ่งที่ถูก ในเวลาที่ถูก ด้วยเหตุผลที่ถูก เพื่อผลที่ถูก

### 3 เรื่องที่ต้องจำ
1. **เทคนิคแบบคะแนน ใช้เมื่อต้องเปรียบเทียบหลายรายการ** — WSJF = (CoD + TC + RR + OE) / ขนาดงาน (ตามภาพ) เหมาะกับ SAFe และโปรแกรมใหญ่ · RICE = (Reach × Impact × Confidence) / Effort เหมาะกับ roadmap ฟีเจอร์ ตัวอย่างในภาพ: 1,000 × 3 × 0.8 / 4 = 600 ในฉาก: WSJF ทำให้ payment ขึ้นก่อนเพราะต้นทุนการรอสูงและงานไม่ใหญ่
2. **เทคนิคแบบจัดกลุ่มและ matrix ใช้คุยกับคนให้เห็นภาพเร็ว** — MoSCoW (must · should · could · won't) · value vs effort และ impact vs effort (quick wins · plan carefully · do later · defer) · impact vs confidence · opportunity scoring (สำคัญมากแต่ลูกค้ายังไม่พอใจ = ลำดับสูง) · Kano (basic · performance · excitement · indifferent · reverse) ในฉาก: รายงานสาขาเป็น "should" ไม่ใช่ "must" ของไตรมาสนี้
3. **เทคนิคแบบเสียงผู้เกี่ยวข้องและต้นทุนการรอ** — 100-point method ให้ผู้เกี่ยวข้องแบ่งคะแนนรวม 100 · cost of delay ถามว่า "ถ้าเลื่อนจะเสียอะไร" (รายได้ ลูกค้า เส้นตายกฎระเบียบ ความเสี่ยง โอกาส dependency) ผู้เขียนเล่าวิธีของตัวเองหกขั้น: เข้าใจบริบทและลูกค้า → ประเมินคุณค่า แรง ความเร่งด่วน ความเสี่ยง dependency → ใช้เทคนิคที่เหมาะ → คุยกับผู้เกี่ยวข้อง → ปรับต่อเนื่อง → สื่อสารใน roadmap

### เล่าต่อใน 1 นาที
"backlog ยาวกว่าทรัพยากรเสมอ งานยากของ product owner คือเลือกว่าอะไรทำก่อน ภาพนี้รวมสิบเครื่องมือ แบ่งได้สามแบบ แบบคะแนนอย่าง WSJF และ RICE ใช้เทียบหลายรายการ แบบจัดกลุ่มอย่าง MoSCoW, Kano และ matrix คุณค่ากับแรง ใช้คุยให้เห็นภาพเร็ว แบบเสียงผู้เกี่ยวข้องอย่าง 100 คะแนน และ cost of delay ใช้หาข้อตกลงและถามว่าถ้ารอจะเสียอะไร ตัวอย่างคือแอปสมาชิกร้านค้าปลีก ที่ทุกฝ่ายแบ่งคะแนนให้ payment มากที่สุด และการเลื่อนมีต้นทุนจากสัญญาที่หมดอายุ จึงทำก่อน"

### ทำพรุ่งนี้
เอา backlog 5 รายการบนสุด ถามทีละรายการว่า "ถ้าเลื่อนไปหนึ่งไตรมาส จะเสียอะไร" แล้วดูว่าลำดับเปลี่ยนไหม

## เจาะลึก

### สิบเทคนิค
| # | เทคนิค | วิธี | เหมาะกับ (ตามภาพ) |
|---|---|---|---|
| 1 | WSJF | (CoD + TC + RR + OE) / Job size | SAFe / enterprise agile / โปรแกรมใหญ่ |
| 2 | RICE | (Reach × Impact × Confidence) / Effort | roadmap และฟีเจอร์ |
| 3 | MoSCoW | must · should · could · won't | วางแผน release และต่อรองขอบเขต |
| 4 | Value vs effort | matrix 2×2 | refine backlog เห็นภาพ |
| 5 | Kano | basic · performance · excitement · indifferent · reverse | ประสบการณ์ลูกค้าและ discovery |
| 6 | Cost of delay | ผลกระทบธุรกิจจากการเลื่อน | การตัดสินใจที่ไวต่อเวลา |
| 7 | Impact vs confidence | ผลที่คาด × ความมั่นใจ | ไอเดียระยะแรกที่ไม่แน่นอน |
| 8 | Opportunity scoring | ความสำคัญ × ความพอใจของลูกค้า | product ที่ขับด้วยลูกค้า |
| 9 | 100-point method | ผู้เกี่ยวข้องแบ่ง 100 คะแนน | สร้างความเห็นตรงกัน |
| 10 | Impact vs effort | matrix: quick wins · major initiatives · fill-ins · defer | refine backlog และวางแผน |

### ตรวจเลขในภาพ
- WSJF feature A: (20+10+8+6)/5 = 44/5 = 8.8 ✓ · feature B: (15+5+5+8)/8 = 33/8 = 4.125 ≈ 4.1 ✓
- RICE: 1000 × 3 × 0.8 / 4 = 600 ✓
- 100-point: 40+25+20+15 = 100 ✓

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| WSJF = (CoD + TC + RR + OE) / Job Size | SAFe นิยาม CoD = business value + time criticality + (risk reduction และ/หรือ opportunity enablement) เป็นผลรวมแล้ว ภาพเขียน CoD ซ้อนกับ business value และแยก RR กับ OE เป็นสองตัว |
| What should we deliberately delay or not build? | "won't" และ "defer" ที่บันทึกพร้อมเหตุผล มีค่าพอ ๆ กับลำดับที่ทำ (ความเห็น) |

### มุมวิพากษ์
- value vs effort กับ impact vs effort แทบเป็นเครื่องมือเดียวกัน
- เทคนิคคะแนนดูแม่นแต่ตัวเลขข้างในมักเป็นการประมาณ ควรใช้คุยมากกว่าตัดสินแทน (ความเห็น)
- ข้อดี: ทุกการ์ดมี "best for" และแผ่นสรุปท้ายใช้เตรียมสัมภาษณ์งานได้

### นำไปใช้
- **Product owner** · ตัดสินลำดับ backlog ต่อไตรมาส · วัดสัดส่วนงานที่ส่งตามลำดับที่ตกลง (ต้องวัดก่อน)
- **ผู้บริหารที่ให้งบ** · ตัดสินว่ารับลำดับไหม · วัดผลลัพธ์ธุรกิจของงานสามอันดับแรกหลังส่ง
- **ทีมพัฒนา** · ให้ข้อมูลขนาดงานและ dependency · วัดความคลาดเคลื่อนของขนาดงานที่ประมาณ

### คนฟังอาจถาม
1. ใช้เทคนิคเดียวพอไหม → ภาพแนะนำให้เลือกตามบริบท ผู้เขียนเองใช้หลายตัวร่วมกัน
2. WSJF ต่างจาก RICE อย่างไร → WSJF เน้นต้นทุนการรอและขนาดงาน RICE เน้นจำนวนคนที่ได้ผลและความมั่นใจ
3. Kano "reverse" คืออะไร → ฟีเจอร์ที่ใส่แล้วลูกค้าบางกลุ่มพอใจน้อยลง

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| WSJF | Weighted Shortest Job First: cost of delay หารด้วยขนาดงาน | ได้คุณค่ามากต่อแรงน้อยทำก่อน | จัดลำดับงานใหญ่หลายทีมอย่างมีหลัก | payment API ขึ้นก่อน | ให้คะแนนเองคนเดียว |
| Cost of delay | มูลค่าที่เสียไปเมื่อเลื่อนงานออกไป | ถ้ารอจะเสียอะไร | เห็นงานที่ไวต่อเวลา | สัญญาผู้ให้บริการหมด | นับแต่รายได้ ลืมความเสี่ยงและกฎระเบียบ |
| Kano model | จัดฟีเจอร์ตามผลต่อความพอใจลูกค้า | ของที่ต้องมี ของยิ่งมากยิ่งดี ของว้าว | ไม่ลงทุนเกินในของพื้นฐาน | จ่ายเงินได้ = basic | ของว้าววันนี้กลายเป็นพื้นฐานพรุ่งนี้ |
| 100-point method | ผู้เกี่ยวข้องแบ่งคะแนนรวม 100 ให้รายการต่าง ๆ | แบ่งงบสมมติ | บังคับให้เลือก เห็นความเห็นร่วม | payment 40 คะแนน | คนเสียงดังแบ่งแทนคนอื่น |
| Opportunity scoring | เทียบความสำคัญกับความพอใจของลูกค้า | สำคัญแต่ยังทำได้ไม่ดี | หาจุดปรับที่ลูกค้าเห็นค่า | ระบบสะสมแต้มช้า | ไม่ได้ถามลูกค้าจริง |

[[glossary#MoSCoW]] · [[glossary#RICE]]

## ทบทวนความจำ
1. การจัดลำดับตอบสามคำถามอะไร → สร้างอะไร · สร้างอะไรก่อน · เลื่อนหรือไม่สร้างอะไร
2. สูตร RICE → (Reach × Impact × Confidence) / Effort
3. SAFe นิยาม cost of delay อย่างไร → business value + time criticality + risk reduction/opportunity enablement
4. Kano มีห้ากลุ่มอะไร → basic · performance · excitement · indifferent · reverse
5. วิธีของผู้เขียนหกขั้น → เข้าใจบริบท · ประเมิน · ใช้เทคนิค · คุยผู้เกี่ยวข้อง · ปรับต่อเนื่อง · สื่อสารใน roadmap

## เชื่อมโยง
- [[2026-12-13-business-service-design-methodologies]] — เลือกวิธีตามสถานการณ์ เหมือนกัน
- [[2026-12-13-value-stream-in-enterprise-architecture]] — จัดลำดับการลงทุนระดับ EA

## ภาคผนวก
### โครงสร้างภาพ
พื้นขาวอมฟ้า หัวน้ำเงินเข้ม "Product Prioritization" + "Techniques" สีฟ้า · ขวาบนกล่องเป้า + สี่ติ๊ก · สองแถว แถวละห้าการ์ดสีต่างกัน มีวงเลข สูตร/ภาพ และแถบ "Best for" · แถวล่าง 11 How I prioritize (หกไอคอนลูกศร) และ 12 Quick interview cheat sheet

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง |
|---|---|---|
| สูตร WSJF ตามภาพ | ⚠️ ต่างจาก SAFe: SAFe ให้ CoD = user-business value + time criticality + RR&OE (รวมเป็นค่าเดียว) แล้ว WSJF = CoD / job size | framework.scaledagile.com/wsjf/ · pmi.org/disciplined-agile (improving WSJF) |
| เลขตัวอย่าง WSJF, RICE, 100-point | ✅ ตรวจเลขแล้ว | คำนวณเอง |

## ถ้อยคำจากต้นฉบับ
- หัว: "Product Prioritization Techniques" · "Choose the right features, at the right time, for the right impact." · กล่องขวา: Greater value · Happier customers · Better decisions · Efficient use of resources
- 1 WSJF – Weighted Shortest Job First: "WSJF = (CoD + TC + RR + OE) / Job Size" · CoD – Cost of Delay (business value) · TC – Time Criticality · RR – Risk Reduction · OE – Opportunity Enablement · Job Size – Effort · Example: Feature A (20+10+8+6)/5 = 8.8 · Feature B (15+5+5+8)/8 = 4.1 · Best for: SAFe / Enterprise Agile / Large programs
- 2 RICE: "RICE = (Reach × Impact × Confidence) / Effort" · Example Reach 1,000 users · Impact 3 · Confidence 80% · Effort 4 · RICE = 600 · Best for: Product roadmap and feature prioritization
- 3 MoSCoW: Must Have (Essential for the release) · Should Have (Important but not essential) · Could Have (Nice to have) · Won't Have (Not planned for this release) · Example: login (Must), dark mode (Should), social sharing (Could), multi-language (Won't) · Best for: Release planning and scope negotiation
- 4 Value vs. Effort: Do first (Quick wins) · Plan carefully (Strategic initiatives) · Do later (If needed) · Usually defer · Best for: Backlog refinement and visual prioritization
- 5 Kano Model: Basic / Must-be (Customer expects them) · Performance (More capability increases satisfaction) · Excitement (Unexpected features that delight) · Indifferent (Little effect) · Reverse (May decrease satisfaction) · Best for: Customer experience and product discovery
- 6 Cost of Delay: "What does it cost the business if we delay this item?" · Lost revenue · Customer impact · Regulatory deadlines · Operational risk · Market opportunity · Dependencies · Best for: Time-sensitive decisions
- 7 Impact vs. Confidence: Impact (value or benefit) × Confidence (How confident are we?) · Best for: Early-stage ideas and uncertain opportunities
- 8 Opportunity Scoring: Importance × Satisfaction · High priority (improve) · Maintain · Low priority · Deprioritize · Best for: Customer-driven products
- 9 100-Point Method: Payment API 40 · Mobile enhancement 25 · Reporting 20 · Admin improvements 15 · Best for: Stakeholder alignment and prioritization
- 10 Impact vs. Effort Matrix: Quick wins · Major initiatives · Fill-ins · Defer · Best for: Backlog refinement and planning
- 11 How I Prioritize as a Product Owner: 1 Understand context and customer needs · 2 Evaluate items based on value, effort, urgency, risk, dependencies · 3 Use relevant prioritization techniques · 4 Collaborate with stakeholders · 5 Continuously refine and adjust · 6 Communicate and align on roadmap
- 12 Quick Interview Cheat Sheet: WSJF – Value, urgency, risk, opportunity, effort · RICE – Reach, impact, confidence, effort · MoSCoW – Must, should, could, won't · Kano – Basic, performance, excitement, indifferent · Value vs. Effort – Quick wins and strategic items · Cost of Delay – Business impact of delay · 100-Point – Stakeholder alignment · Impact vs. Confidence – Early-stage ideas validation · Opportunity Scoring – Customer importance vs. satisfaction · Impact vs. Effort – Visual prioritization and planning
- คำพูดเด่นจากโพสต์: "Build the right thing → at the right time → for the right reason → to create the right impact."
