---
title: Decision model + LLM — ตัดสินเร็วก่อน ใช้เหตุผลลึกเฉพาะที่คุ้ม
source: 'Infographic "Decision Models + LLMs: Better Together" + โพสต์ LinkedIn "Stop using an LLM for every AI decision" (#JEV) — ไม่ระบุผู้เขียน — ผู้ใช้แนบมา ไม่มีลิงก์'
source_date: unknown
captured: 2026-11-17
type: infographic
tags: [#AI-agent, #model-routing, #LLM, #AI-governance, #cost]
related: [[2026-11-17-enterprise-context-fabric]], [[2026-11-16-ai-agent-reference-architecture]], [[2026-11-16-newsroom-multi-agent-architecture]], [[2026-11-11-multi-agent-orchestration-vs-swarm]], [[2026-11-17-integration-to-autonomous-orchestration]], [[2026-11-18-bpmn-2-cheat-sheet-for-ba]], [[2026-11-18-ai-governance-architecture-discipline]], [[2026-11-19-decision-architecture-strategic-capability]], [[2026-11-20-supply-chain-ai-three-tiers]], [[2026-12-01-what-is-agentic-ai-loop]], [[2026-12-14-mosaic-multi-agent-clinical-trial]], [[2026-12-14-probabilistic-ai-deterministic-world]]
---

# Decision model + LLM — ตัดสินเร็วก่อน ใช้เหตุผลลึกเฉพาะที่คุ้ม

**Infographic:** [decision-llm-infographic.html](../assets/decision-llm-infographic.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

**Replica:** [decision-llm-replica.html](../assets/decision-llm-replica.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

<!-- ═══ ชั้น 1: สรุปหน้าเดียว ═══ -->
## สรุปหน้าเดียว
**แก่นในประโยคเดียว:** ก่อนส่งทุกคำขอให้ LLM ให้ "ชั้นตัดสินใจ" ที่เร็วและมีโครงสร้างดูก่อนว่าผู้ใช้ต้องการอะไร เสี่ยงแค่ไหน และควรส่งไปทางไหน — งานง่ายที่มั่นใจสูงใช้ workflow ที่แน่นอน งานซับซ้อนหรือไม่แน่ใจจึงส่ง LLM ไปคิด วางแผน ใช้เครื่องมือ แล้วตรวจผลก่อนตอบ
**ภาพเปรียบ:** พยาบาลคัดกรองหน้าห้องฉุกเฉิน: ดูอาการ ความเสี่ยง แล้วส่งต่อ — เคสทั่วไปตามขั้นตอนมาตรฐาน เคสซับซ้อนส่งแพทย์เฉพาะทาง ไม่ใช่ให้แพทย์เฉพาะทางตรวจทุกคนที่เดินเข้ามา (อนุมาน)
**จำ 3 ข้อ**
1. **คัดกรองก่อน: intent · risk · route** — decision layer ตอบสามคำถาม ผู้ใช้ต้องการอะไร เสี่ยงด้านไหน ควรให้ใครจัดการ
2. **กติกาและความมั่นใจเป็นด่าน** — policy, guardrail และคะแนนความมั่นใจตัดสินว่าไปทาง deterministic หรือ LLM
3. **LLM เฉพาะงานที่ต้องคิด และต้องตรวจผล** — plan, tools, knowledge (RAG) แล้ว review/verify ก่อนตอบ
**คำช่วยจำ:** "คัดกรอง · ผ่านด่าน · คิดเมื่อคุ้ม"
**ภาพรวมเป็นขั้นตอน:** User request → context + business state → decision layer (intent · risk · route) → policy + confidence check → [มั่นใจสูง: deterministic workflow] / [ซับซ้อน: LLM plan · tools · knowledge → review] → action or response
**Think on Your Feet (60–90 วินาที)** — โครง: Problem → Cause → Solution
> หลายบริษัทเอา LLM ตัวใหญ่ตอบทุกคำถามของลูกค้า แล้วเจอทั้งค่าใช้จ่ายสูงและคำตอบช้า มีสามเรื่อง… ปัญหา คำถามส่วนใหญ่เป็นเรื่องง่าย เช่น เช็กสถานะพัสดุ แต่ทุกคำถามวิ่งผ่านโมเดลที่แพงที่สุด… สาเหตุ ไม่มีจุดคัดกรองว่าคำถามไหนต้องใช้เหตุผล คำถามไหนแค่ต้องเรียก API… ทางแก้ วางชั้นตัดสินใจไว้ข้างหน้า ดู intent ความเสี่ยง และความมั่นใจ งานง่ายส่ง workflow งานยากส่ง LLM แล้วตรวจผลก่อนตอบ เหมือนพยาบาลคัดกรองหน้าห้องฉุกเฉิน — ในระบบของคุณ คำถามกี่เปอร์เซ็นต์ที่จริง ๆ แค่ต้องเรียก API?
**ทำพรุ่งนี้ได้เลย:** ดึง log คำขอ 200 รายการจาก chatbot หรือ agent ที่มีอยู่ แล้วติดป้ายสามกลุ่ม: workflow ตอบได้ · ต้องใช้ LLM · เสี่ยงต้องให้คนดู สัดส่วนนี้คือ baseline ของการทำ routing
**⚠️ ข้อควรระวัง:** โพสต์ติด #JEV — Jev เป็นผลิตภัณฑ์ของ TypeSafe AI (เปิด early access ก.ย. 2026) จึงอ่านเป็นเนื้อหาส่งเสริมผลิตภัณฑ์ได้ · การทดสอบอิสระพบว่า Jev เร็วกว่าแต่แม่นน้อยกว่า LLM ชั้นนำราว 7 จุดในการแยก intent 77 กลุ่ม หลักคิดใช้ได้ แต่ต้องวัดความแม่นกับงานของตัวเอง

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## ต้นฉบับพูดว่า vs ตีความ
**ตอบคำถาม:** ทำอย่างไรไม่ให้ทุกคำขอต้องผ่าน LLM ตัวใหญ่ · **ทำไมตอนนี้:** agent เริ่มใช้งานจริงในปริมาณสูง ค่า token และความหน่วงกลายเป็นต้นทุนหลัก และการคุมความเสี่ยงต้องตรวจสอบได้
| ต้นฉบับพูดว่า | เราตีความว่า |
|---|---|
| ไม่ใช่ทุกคำขอต้องใช้ reasoning, tool call, RAG และ token หลายพัน (เรียบเรียง) | ต้นทุน AI ส่วนใหญ่มาจากการใช้โมเดลใหญ่กับงานเล็ก |
| decision layer ทำ intent, risk, classification, routing, confidence check | เป็นด่านที่สร้าง log ตรวจได้ว่าเพราะอะไรคำขอจึงไปทางนั้น |
| มั่นใจสูงและง่าย → deterministic workflow · ซับซ้อนหรือไม่แน่ใจ → LLM | ตรงกับหลัก "AI เมื่อต้องคิด ซอฟต์แวร์เมื่อทำได้แน่นอน" ใน context fabric |
| อนาคตไม่ใช่ JEV vs LLM แต่ JEV + LLM (เรียบเรียง) | ใช้โมเดลเล็ก/เร็วคัดกรอง โมเดลใหญ่คิด — หลักนี้ใช้ได้กับเครื่องมืออื่น ไม่ต้องเป็น Jev |
| เป้าหมายคือความฉลาดที่พอดีกับงาน ไม่ใช่ฉลาดที่สุดทุกคำขอ (เรียบเรียง) | ตั้งเกณฑ์ต้นทุนและความหน่วงต่อประเภทงาน ไม่ใช่เลือกโมเดลเดียวสำหรับทั้งหมด |
## หลักการสำคัญ
1. **คัดกรองก่อนคิด** — decision layer เร็วและถูก จึงวางไว้หน้าทุกคำขอได้
2. **กติกาแข็งอยู่ในโค้ด** — policy ที่ต้องไม่พลาดเขียนเป็นกฎ ไม่ปล่อยให้โมเดลตัดสิน (แหล่งรองแนะนำ "hard policy in code, before probabilistic routing")
3. **ความมั่นใจเป็นตัวแยกทาง** — ต่ำกว่าเกณฑ์ส่ง LLM หรือคน ไม่เดา
4. **ทางของ LLM ต้องมีขั้นตรวจ** — review/verify ข้อเท็จจริงและความปลอดภัยก่อนตอบ
## เฟรมเวิร์ก
```
User request → Context + business state → Decision layer (Intent · Risk · Route) → Policy + confidence check
   ├─ มั่นใจสูง / งานประจำ → Deterministic workflow (status lookup · simple routing · known process)
   └─ ซับซ้อน / ไม่แน่ใจ → LLM reasoning (Plan · Tools · Knowledge) → Review / Verify
→ Action or response → ต้นทุนต่ำลง · เร็วขึ้น · ใช้เหตุผลเมื่อจำเป็น · ควบคุมได้ดีขึ้น
```
## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Decision model (System One model) | โมเดลที่อ่านสถานะแล้วตอบเป็นการตัดสินแบบมีโครงสร้าง (เลือกข้อ / ใช่ไม่ใช่ / คะแนน) พร้อมความน่าจะเป็น ในรอบเดียว ไม่เขียนข้อความยาว | พนักงานคัดแยกจดหมายที่ดูหน้าซองแล้วใส่ช่อง ไม่ได้เปิดอ่านทุกฉบับ | ตัดสินใจปริมาณมากได้เร็วและถูก | ระบุว่าคำขอเป็น "เช็กสถานะ" ความมั่นใจ 0.94 | ได้รูปแบบคำตอบถูกเสมอ แต่ไม่ได้แปลว่าคำตอบถูก |
| Confidence-based routing | ใช้คะแนนความมั่นใจของการตัดสินเป็นตัวเลือกทาง: สูงทำต่ออัตโนมัติ ต่ำส่งโมเดลใหญ่หรือคน | ด่านตรวจที่ปล่อยผ่านเมื่อเอกสารครบ ไม่ครบส่งเจ้าหน้าที่ตรวจละเอียด | คุมความผิดพลาดโดยไม่ช้าทุกเคส | intent มั่นใจ < 0.8 → ส่ง LLM | ตั้งเกณฑ์โดยไม่วัดจากข้อมูลจริง |
| Intent detection | ระบุว่าผู้ใช้ต้องการทำอะไรจากคำขอ | พนักงานต้อนรับถามว่ามาติดต่อเรื่องอะไร | ส่งงานไปถูกที่ตั้งแต่ต้น | "ของยังไม่มา" → intent ติดตามพัสดุ | ชุด intent ไม่ครอบคลุม คำขอใหม่ถูกยัดเข้ากลุ่มผิด |
| Model routing | เลือกว่าคำขอนี้ให้ระบบหรือโมเดลตัวไหนจัดการ ตามความยาก ความเสี่ยง และต้นทุน | แยกคิวด่วน คิวปกติ คิวเฉพาะทาง | จ่ายค่าโมเดลใหญ่เฉพาะงานที่ต้องใช้ | คำถามนโยบายซับซ้อน → LLM ใหญ่ + RAG | routing ผิดแต่ไม่มีใครวัด เพราะไม่มี log |
**คำที่มีอยู่แล้ว:** [[glossary#Deterministic execution]] — ทาง "high confidence / routine" ของภาพนี้ · [[glossary#Guardrail]] · [[glossary#Human-in-the-loop / Approval gate]]
## มุมวิพากษ์
- **เนื้อหาเชิงการตลาด:** แฮชแท็ก #JEV ชี้ไปที่ผลิตภัณฑ์ของ TypeSafe AI ภาพเรียก decision layer ว่า "JEV / System One" ทั้งที่หลักการทำได้ด้วยโมเดลเล็ก classifier หรือกฎธรรมดา
- **ความแม่นยังเป็นคำถาม:** การทดสอบของ AIMLAPI (ก.ย.–ต.ค. 2026) พบ Jev แม่นกว่าแค่บางงาน (content moderation) แต่แพ้ LLM ชั้นนำในการแยก intent 77 กลุ่มราว 7 จุด และแพ้ในการให้คะแนนคุณภาพคำตอบ ส่วนความเร็วชนะทุกงาน
- **ตัวคัดกรองผิด = ทั้งระบบผิด:** ถ้า intent หรือ risk ผิด คำขอเสี่ยงอาจไปทาง workflow อัตโนมัติ ต้องมี log และการสุ่มตรวจ
- **"System One"** มาจากแนวคิดระบบคิดเร็ว/ช้าของ Kahneman ใช้เป็นภาพเปรียบได้ แต่ไม่ใช่ข้อพิสูจน์ทางเทคนิค
- ภาพไม่มีตัวเลขประโยชน์ (ดี) แต่ "lower cost / faster" ขึ้นกับสัดส่วนงานง่ายในระบบจริง
## นำไปใช้
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง (รวมการไม่ทำ) | ตัวชี้วัด (baseline) |
|---|---|---|---|
| วางชั้นคัดกรอง intent/risk หน้า agent ที่ใช้งานจริง | AI product owner | ไม่ทำ: ค่า token และความหน่วงโตตามปริมาณ | % คำขอที่จบด้วย workflow (ต้องวัด baseline ก่อน) |
| กำหนดเกณฑ์ความมั่นใจและกติกาแข็งในโค้ด | AI engineer + risk | เกณฑ์ต่ำเกินจนงานเสี่ยงหลุดไปทางอัตโนมัติ | อัตราผิดพลาดจากการสุ่มตรวจรายสัปดาห์ |
| บังคับขั้น review/verify ในทาง LLM | AI platform team | ตอบเร็วแต่ผิด | % คำตอบ LLM ที่ผ่านการตรวจ |
| เทียบเครื่องมือคัดกรองกับข้อมูลจริงของเรา | architect | เชื่อ benchmark ของผู้ขาย | ความแม่น + ความหน่วงบนชุดทดสอบของเราเอง |
**ตัวอย่างในบริบทไทย (สมมติ):** ศูนย์บริการลูกค้าธุรกิจขนส่ง — "พัสดุถึงไหนแล้ว" (intent ชัด เสี่ยงต่ำ) → API tracking ตอบทันที · "ขอเปลี่ยนที่อยู่ปลายทาง" → workflow ที่มีขั้นยืนยันตัวตน · "พัสดุเสียหาย ขอเคลมพร้อมค่าเสียหาย" (เสี่ยง ซับซ้อน) → LLM อ่านนโยบายและประวัติ ร่างคำตอบ ส่งเจ้าหน้าที่อนุมัติ
## เล่าต่อ
- **ถาม (เข้าใจ):** ต่างจากใช้ LLM ตัวเล็กราคาถูกตอบทุกอย่างยังไง → **ตอบ:** ตัวเล็กยังเขียนข้อความและอาจเดา ส่วนชั้นคัดกรองตอบแค่ "ไปทางไหน" พร้อมความมั่นใจ แล้วให้ workflow หรือโมเดลที่เหมาะทำต่อ
- **ถาม (ท้าทาย):** ถ้าตัวคัดกรองผิดล่ะ → **ตอบ:** จึงต้องมีกติกาแข็งในโค้ดสำหรับเรื่องเสี่ยง เกณฑ์ความมั่นใจที่ส่งเคสก้ำกึ่งไป LLM หรือคน และ log ไว้สุ่มตรวจ
- **ถาม (เริ่มยังไง):** → **ตอบ:** ติดป้ายคำขอจริง 200 รายการ ดูสัดส่วนงานง่าย ถ้าเกินครึ่ง การคัดกรองคุ้มทันที
## ทบทวนความจำ
1. decision layer ตอบสามคำถามอะไร → intent (ต้องการอะไร) · risk (เสี่ยงอะไร) · route (ให้ใครจัดการ)
2. อะไรเป็นตัวแยกทาง deterministic กับ LLM → policy + confidence check
3. ทาง LLM ในภาพมีกี่ส่วนและจบด้วยอะไร → plan · tools · knowledge แล้วจบด้วย review/verify
4. Jev ทำได้ดีและแพ้ตรงไหนในการทดสอบอิสระ → เร็วกว่าทุกงาน ดีที่สุดใน content moderation แต่แพ้ LLM ชั้นนำราว 7 จุดในการแยก intent 77 กลุ่ม
5. กับดักของ decision model คืออะไร → ได้คำตอบรูปแบบถูกเสมอ แต่ไม่ได้แปลว่าตัดสินถูก
## เชื่อมโยง
- [[2026-11-17-enterprise-context-fabric]] — ทางแยก "ต้องใช้เหตุผลไหม" ของ context fabric คือ decision layer ในภาพนี้
- [[2026-11-16-ai-agent-reference-architecture]] — autonomy ตามระดับความเสี่ยง ตรงกับขั้น risk + confidence ก่อนให้ agent ลงมือ
- [[2026-11-16-newsroom-multi-agent-architecture]] — guardrail ด่านแรกกรองคำขอ คล้ายกับชั้นคัดกรองนี้
- [[2026-11-11-multi-agent-orchestration-vs-swarm]] — router เลือกว่าคำขอไปหา agent ตัวไหน
- [[2026-11-17-integration-to-autonomous-orchestration]] — "Autonomous decisioning" ควรใช้ decision model คุมกฎ แล้วให้ LLM ช่วยส่วนที่เป็นภาษา
- [[2026-11-18-bpmn-2-cheat-sheet-for-ba]] — กฎการตัดสินใจควรแยกเป็น DMN ไม่ใช่ซ่อนใน gateway
- [[2026-11-18-ai-governance-architecture-discipline]] — แยกกติกา (decision model) ออกจาก LLM เพื่อให้อธิบายได้
- [[2026-11-19-decision-architecture-strategic-capability]] — Decision Models ในรูปกติกา + LLM
- [[2026-11-20-supply-chain-ai-three-tiers]] — หลักเดียวกับข้อ "Traditional AI ดีที่สุดเมื่อคู่กับ audited skills": ให้โมเดลตัดสินใจ/คำนวณ แล้ว LLM อธิบาย
- [[2026-12-01-what-is-agentic-ai-loop]] — ขั้นประเมินใช้กติกาตัดสินร่วมกับ LLM ได้
- [[2026-12-14-mosaic-multi-agent-clinical-trial]] — ผ่านด่านด้วย policy + confidence
- [[2026-12-14-probabilistic-ai-deterministic-world]] — decision model คู่กับ LLM

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->
## ภาคผนวก
### ข้อความจากภาพ
**แหล่งภาพ:** infographic แนวตั้ง พื้นขาว ไม่มีชื่อผู้เขียน
**หัวเรื่อง:** Decision Models + LLMs: Better Together · ใช้การตัดสินเร็วก่อน ใช้เหตุผลลึกเฉพาะที่เพิ่มคุณค่า (เรียบเรียง)
**ลำดับ:** User request (question, task or goal) → Context + business state (user profile, history, data, tools, policies, real-time state) → Decision layer (JEV / System One): fast, structured decision model for intent understanding, risk assessment and routing → Intent (ผู้ใช้ต้องการอะไร) · Risk (ความเสี่ยงด้านความปลอดภัย compliance ธุรกิจ) · Route (จัดการเองหรือให้ LLM) → Policy + confidence check (rules, guardrails, confidence scoring)
**แยกทาง:** High confidence / routine (simple, well-defined requests) → Deterministic workflow (rules, APIs, predefined logic): status lookup · simple routing · known process · Complex / uncertain (deeper reasoning, planning, tool use) → LLM reasoning layer: Plan (break down the task) · Tools (use APIs and actions) · Knowledge (RAG and external data) → Review / Verify (validate results, check facts and safety)
**รวม:** Action or response (deliver the final answer, action or outcome) → Lower cost (routine decisions) · Faster (response times) · Reasoning used (only when needed) · Better control (real-world workflows)
**โพสต์:** หยุดใช้ LLM กับทุกการตัดสินใจ · decision layer: intent detection, risk assessment, classification, routing, confidence checks · ประโยชน์: faster, lower cost, reasoning only when needed, better control · "The future isn't necessarily JEV vs LLM. It could be JEV + LLM" · #JEV
**โครงสร้างภาพ:** flowchart แนวตั้งเป็นกรวย บนลงล่าง แยกสองทางหลังด่าน policy (ซ้ายเขียว = deterministic, ขวาม่วง = LLM) แล้วมารวมที่ action แถบล่างเป็นประโยชน์สี่ข้อ · สีส้มคือ decision layer · ข้อความหลักอยู่ที่ทางแยก
### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| JEV เป็น decision model แบบ "System One" | ✅ Jev เป็นโมเดลของ TypeSafe AI เปิด early access 15 ก.ย. 2026 ตอบเป็นการตัดสินแบบมีโครงสร้าง (yes/no, เลือกข้อ, คะแนน) พร้อมความมั่นใจ ไม่สร้างข้อความ | [AIMLAPI](https://aimlapi.com/blog/what-is-jev) · [nexos.ai](https://nexos.ai/blog/what-is-jev/) (แหล่งรอง) |
| decision model เร็วกว่าและถูกกว่า LLM | ✅ เร็วกว่า: server ~0.14 วินาที เทียบ LLM 0.9–2.6 วินาที · ⚠️ ความแม่น: แยก intent 77 กลุ่มได้ 78.3% เทียบ Claude Opus 5.5 85.7% และ GPT-6 Sol 85.3% | [AIMLAPI benchmark](https://aimlapi.com/blog/what-is-jev) (ทดสอบโดยบุคคลที่สาม) |
| Jev ใช้ใน agent loop สำหรับ risk และ approval | ⚠️ แหล่งไม่ตรงกัน — บางแหล่งบอกเอกสารวางไว้สำหรับซอฟต์แวร์ ไม่ใช่ agent | [Wavect review](https://wavect.io/blog/jev-ai-decision-model-review/) (แหล่งรอง) |
### แหล่งอ้างอิง
- Infographic และโพสต์ LinkedIn ที่ผู้ใช้แนบ (2026-11-17)
- AIMLAPI "What Is Jev? TypeSafe's Decision Model, Tested Against LLMs" (ก.ย. 2026, ปรับ ต.ค. 2026)
- nexos.ai, Wavect — บทความแนะนำและรีวิว Jev
