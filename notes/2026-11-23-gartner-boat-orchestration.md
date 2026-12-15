---
title: Gartner BOAT — รวม BPMN, DMN และ AI agent ไว้บนแกน orchestration เดียว
source: "Gartner's BOAT: The Next Evolution of Enterprise Architecture" (infographic + โพสต์ LinkedIn) — ผู้เขียนไม่ระบุในข้อความที่ได้รับ — ไม่มีลิงก์ · คำว่า BOAT มาจาก Gartner
source_date: unknown (หลัง Gartner Magic Quadrant for BOAT ฉบับแรก 15 ต.ค. 2025)
captured: 2026-11-23
type: infographic
tags: [#enterprise-architecture, #orchestration, #bpmn, #dmn, #agentic-ai, #automation]
related: [[2026-11-18-bpmn-2-cheat-sheet-for-ba]], [[2026-11-17-enterprise-ai-orchestration-engine]], [[2026-11-17-integration-to-autonomous-orchestration]], [[2026-11-23-adding-ai-vs-redesigning-workflow]], [[2026-11-23-kafka-llm-event-driven-backbone]], [[2026-11-23-ai-governance-target-operating-model]], [[2026-11-23-seven-layer-enterprise-ai-agent-architecture]], [[2026-12-13-governed-autonomy-agent-orchestration-manager]]
---

# Gartner BOAT — รวม BPMN, DMN และ AI agent ไว้บนแกน orchestration เดียว

**Infographic:** [gartner-boat-orchestration.html](../assets/gartner-boat-orchestration.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

**Replica:** [gartner-boat-orchestration-replica.html](../assets/gartner-boat-orchestration-replica.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

<!-- ═══ ชั้น 1: สรุปหน้าเดียว ═══ -->
## สรุปหน้าเดียว
**แก่นในประโยคเดียว:** แทนที่จะมี RPA, workflow, iPaaS, low-code และ AI agent แยกกันคนละเครื่องมือ BOAT รวมทั้งหมดไว้บนแกน orchestration เดียว และแบ่งงานชัดเจน: BPMN คุมขั้นตอน DMN คุมการตัดสินใจที่ต้องได้ผลเดิมทุกครั้ง AI agent ทำส่วนที่ต้องใช้การคิดตามบริบท คนอนุมัติจุดสำคัญ

**ภาพเปรียบ:** เหมือนโรงพยาบาลที่มีเส้นทางผู้ป่วยกำหนดไว้ (BPMN) มีเกณฑ์คัดกรองที่พยาบาลทุกคนใช้เหมือนกัน (DMN) มีแพทย์วินิจฉัยเคสที่ไม่ตรงตำรา (AI agent) และมีหัวหน้าแพทย์เซ็นอนุมัติการผ่าตัดใหญ่ (human-in-the-loop) ทุกขั้นบันทึกในเวชระเบียนเดียว

**จำ 3 ข้อ**
1. **แบ่งงานให้ถูกตัว** — BPMN กำหนดขั้นตอน · DMN คุมกฎที่ต้องได้คำตอบเดิมทุกครั้ง · AI agent ใช้เฉพาะที่ต้องเข้าใจบริบท · API และ microservice ลงมือ · คนตัดสินจุดสำคัญ
2. **5 ความสามารถบนแกนเดียว** — Process Intelligence & Discovery · Business Process Orchestration · Decision Intelligence · Agentic AI & Intelligent Automation · Governance & Observability
3. **จาก SOP สู่การทำงานจริง** — AI อ่าน SOP แล้วสร้าง BPMN และ DMN ให้ผู้ดูแลตรวจและอนุมัติก่อนเผยแพร่ แล้วรันพร้อมติดตามและตรวจสอบได้

**คำช่วยจำ:** "ขั้นตอน BPMN · กฎ DMN · คิด agent · ตัดสิน คน"

**ภาพรวมเป็นขั้นตอน:** Business Inputs (SOP, ข้อมูล, กฎ, ข้อกำหนด) → Experience Layer → Orchestration & Execution (BOAT Core) → Platform Services → Business Outcomes

**Think on Your Feet (60–90 วินาที)** — โครง: อดีต → ปัจจุบัน → อนาคต
> หลายองค์กรมีเครื่องมือ automation หลายตัว RPA ตัวหนึ่ง workflow ตัวหนึ่ง ตัวเชื่อมระบบอีกตัว และตอนนี้มี AI agent เพิ่มมา แต่ละตัวทำงานได้ แต่ไม่มีใครเห็นภาพรวม Gartner จึงตั้งชื่อตลาดใหม่ว่า BOAT ซึ่งรวมทั้งหมดไว้บนแกนเดียว หัวใจของมันคือการแบ่งงาน ขั้นตอนเขียนด้วย BPMN กฎที่ต้องได้คำตอบเดิมทุกครั้งเขียนด้วย DMN AI ใช้เฉพาะงานที่ต้องคิดตามบริบท และคนอนุมัติจุดสำคัญ ต่อไปการเลือกเครื่องมือจะไม่ใช่เลือก RPA หรือ agent แต่เป็นการออกแบบว่างานไหนควรให้ใครทำ ในองค์กรคุณ กฎการอนุมัติตอนนี้อยู่ในหัวคน ในโค้ด หรือใน prompt

**ทำพรุ่งนี้ได้เลย:** เลือกกระบวนการอนุมัติหนึ่งเรื่อง แล้วแยกขั้นเป็นสี่กอง: กฎที่ชัด (DMN) · งานที่ต้องตีความ (agent) · งานที่ระบบทำได้เลย (API) · จุดที่ต้องให้คนตัดสิน

**⚠️ ข้อควรระวัง:** BOAT เป็นชื่อหมวดตลาดของ Gartner (Magic Quadrant ฉบับแรก ต.ค. 2025) ไม่ใช่มาตรฐานสถาปัตยกรรม การรวมทุกอย่างไว้กับผู้ขายรายเดียวมีความเสี่ยง lock-in · SOP บอกขั้นตอนที่ "ควรเป็น" แต่ไม่บอกที่ "เป็นจริง" ต้องใช้ process mining จาก log ช่วยด้วย

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## ต้นฉบับพูดว่า vs ตีความ
**ตอบคำถาม:** สถาปัตยกรรม automation ระดับองค์กรควรเป็นอย่างไรเมื่อมี AI agent · **ทำไมตอนนี้:** Gartner ออก Magic Quadrant for BOAT ฉบับแรกเมื่อ 15 ต.ค. 2025 และผู้ขาย BPM, RPA, iPaaS, low-code กำลังรวมตัวเป็นแพลตฟอร์มเดียว

| ต้นฉบับพูดว่า | เราตีความว่า |
|---|---|
| BPMN กำหนดและคุมกระบวนการ DMN คุมการตัดสินใจแบบ deterministic AI agent ทำงานที่ต้องใช้การคิด | ประเด็นที่มีค่าที่สุดคือการแบ่งงาน: กฎที่ต้องตรวจสอบได้ไม่ควรอยู่ใน prompt (ความเห็น) |
| อนาคตไม่ใช่เครื่องมือ RPA, workflow หรือ agent ตัวใหม่ แต่คือการรวม BPM + RPA + iPaaS + Low-Code + Decision Intelligence + Agentic AI + Governance | เป็นทิศทางของตลาด แต่การรวมกับผู้ขายรายเดียวต้องชั่งกับความเสี่ยง lock-in |
| SOP 200 หน้า → AI สร้าง BPMN และ DMN → ผู้ดูแลตรวจ อนุมัติ เผยแพร่ → รันพร้อมติดตาม | ขั้นตรวจและอนุมัติ (ขั้น 6) คือส่วนที่สำคัญที่สุด เพราะ SOP มักกำกวม และโมเดลที่ AI สร้างต้องผ่านการตรวจความถูกต้อง |
| Human-in-the-loop คุมการตัดสินใจสำคัญ | ตรงกับ oversight by design ในโน้ตเพิ่ม AI vs ออกแบบใหม่ |
| Long-running, stateful, adaptive automation | กระบวนการธุรกิจรอได้เป็นวันหรือสัปดาห์ (รอคนอนุมัติ) orchestration ต้องจำสถานะได้ ไม่ใช่แค่เรียก API ต่อกัน |

## หลักการสำคัญ
1. **กฎที่ต้องตรวจสอบได้อยู่ใน DMN ไม่ใช่ใน prompt** — ผลเหมือนเดิมทุกครั้ง ทดสอบได้ ผู้ตรวจอ่านได้
2. **AI agent ใช้เฉพาะที่ต้องตีความ** — เช่น อ่านเอกสารที่ไม่มีโครงสร้าง จัดประเภทคำขอที่กำกวม
3. **orchestration ต้องจำสถานะได้** — กระบวนการธุรกิจรอคนอนุมัติได้นาน ต้องกลับมาทำต่อได้
4. **โมเดลที่ AI สร้างต้องมีคนตรวจก่อนรัน** — เหมือนโค้ดที่ต้องผ่าน review

## เฟรมเวิร์ก
```
Business Inputs: SOP/นโยบาย · ข้อมูลธุรกิจ · กฎธุรกิจ · ข้อกำหนดกระบวนการ
  ↓
Experience Layer: Business Users · Process Admins · Developers/Integrators
Orchestration & Execution (BOAT Core)
  BPMN ตัวอย่าง: Start → Ingest SOP → Analyze with AI Agent → Business Decision (DMN) → Yes: Execute Automation (API/RPA) | No: Human Approval → End
  5 ความสามารถ: Process Intelligence & Discovery · Business Process Orchestration · Decision Intelligence · Agentic AI & Intelligent Automation · Governance & Observability
Platform Services: APIs & Integrations · Data & Knowledge · Microservices · LLM & Agent Frameworks · Cloud (AWS/Azure/GCP)
  ↓
Business Outcomes: ทำเร็วขึ้น · ผลิตภาพสูงขึ้น · ประสิทธิภาพการดำเนินงาน · compliance และการควบคุม · ผลลัพธ์ธุรกิจดีขึ้น
```

**แบ่งงานใครทำอะไร:**
| ผู้ทำ | เหมาะกับ | ตัวอย่าง |
|---|---|---|
| BPMN (orchestration) | ลำดับขั้น การรอ การส่งต่อ สถานะ | รอผู้จัดการอนุมัติ 3 วัน แล้วส่งเตือน |
| DMN (decision) | กฎที่ต้องได้คำตอบเดิมทุกครั้ง | วงเงินอนุมัติตามระดับ ตารางคิดค่าธรรมเนียม |
| AI agent | งานที่ต้องตีความหรือข้อมูลไม่มีโครงสร้าง | อ่านเอกสารประกอบคำขอ สรุปเหตุผล |
| API / RPA / microservice | การลงมือในระบบ | สร้าง PO ใน ERP · RPA ใช้กับระบบเก่าที่ไม่มี API |
| คน | การตัดสินที่มีผลสูงหรือกฎไม่ครอบคลุม | อนุมัติข้อยกเว้น วงเงินสูง |

**ข้อสังเกตด้าน BPMN ในภาพ (ความเห็น จากหลัก BPMN 2.0):** ภาพเขียน gateway ว่า "Business Decision (DMN)" ตามสเปก การตัดสินใจควรเป็น business rule task ที่เรียก DMN แล้วตามด้วย exclusive gateway ที่มีเงื่อนไขบนเส้นทางออก gateway เองไม่ได้ตัดสิน มันแค่แยกทางตามผลที่ได้

## วิเคราะห์ 5 มุม
- **ธุรกิจ:** ลดจำนวนเครื่องมือ automation ที่ซ้ำกัน และเห็นภาพรวมของงานอัตโนมัติทั้งองค์กร
- **กระบวนการ:** SOP ที่เป็นเอกสารนิ่งกลายเป็นกระบวนการที่รันได้และตรวจสอบได้ แต่ต้องมีเจ้าของคอยปรับเมื่อกฎเปลี่ยน
- **เทคโนโลยี:** ต้องมีแกน orchestration ที่จำสถานะได้ เชื่อมกับ event backbone (เช่น Kafka) และ API กลาง
- **ถ้าทำได้ จะเห็นอะไรเปลี่ยน:** ถามได้ว่ากฎอนุมัติข้อไหนเปลี่ยนเมื่อไร และเคสไหน AI ตัดสิน เคสไหนคนตัดสิน

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| BOAT (Business Orchestration and Automation Technologies) | หมวดตลาดของ Gartner สำหรับแพลตฟอร์มที่รวม process orchestration การเชื่อมระบบ และความสามารถแบบ agent เพื่อ automation ทั้งองค์กร | ห้องควบคุมกลางที่สั่งทั้งคน หุ่นยนต์ และระบบจากที่เดียว | ลดเครื่องมือซ้ำ เห็นภาพรวมงานอัตโนมัติ | แพลตฟอร์มที่รวม BPM, RPA, iPaaS, low-code และ agent | เข้าใจว่าเป็นมาตรฐาน หรือรวมทุกอย่างกับผู้ขายรายเดียวจน lock-in |
| DMN (Decision Model and Notation) | มาตรฐานของ OMG สำหรับเขียนการตัดสินใจและกฎธุรกิจเป็นตารางตัดสินใจที่รันได้ | ตารางเกณฑ์คัดกรองที่พยาบาลทุกคนใช้เหมือนกัน | กฎอยู่ที่เดียว ทดสอบได้ เปลี่ยนได้โดยไม่แก้โค้ด | ตารางวงเงินอนุมัติตามระดับพนักงานและประเภทค่าใช้จ่าย | ใส่กฎไว้ใน prompt ของ AI แทน |
| Business rule task | งานใน BPMN ที่เรียกกฎหรือตารางตัดสินใจ (เช่น DMN) แล้วส่งผลให้ gateway แยกทาง | ขั้นที่พยาบาลเปิดตารางเกณฑ์ก่อนส่งผู้ป่วยไปห้องต่อไป | แยกการตัดสินออกจากลำดับขั้น อ่านง่าย ตรวจง่าย | ประเมินสิทธิ์ → gateway: อนุมัติอัตโนมัติ / ส่งคน | เขียนกฎบนเส้นของ gateway จนอ่านไม่ออก |
| Long-running stateful process | กระบวนการที่รอได้นาน (เป็นวันหรือสัปดาห์) และจำสถานะไว้เพื่อทำต่อ | ใบคำขอที่วางรอเซ็นในแฟ้ม พอเซ็นแล้วเดินต่อจากจุดเดิม | กระบวนการธุรกิจจริงต้องรอคนและระบบภายนอก | รอผู้อนุมัติ 3 วัน แล้วส่งเตือน หรือยกระดับ | ใช้ chain ของ API call ที่ลืมสถานะเมื่อระบบรีสตาร์ต |

**คำที่มีอยู่แล้ว:** [[glossary#BPMN 2.0]] · [[glossary#Process mining / BPMN]] — ใช้ค้นกระบวนการจริงจาก log ไม่ใช่จาก SOP · [[glossary#Enterprise orchestration]] · [[glossary#Multi-agent system (MAS) / Orchestrator]] · [[glossary#Human-in-the-loop / Approval gate]]

## มุมวิพากษ์
- BOAT เป็นชื่อหมวดตลาดที่ผู้ขายใช้ทำการตลาด (หลายรายประกาศว่าติด Magic Quadrant) ไม่ใช่กรอบสถาปัตยกรรมที่เป็นกลาง (อนุมาน)
- ภาพใช้โลโก้ Gartner ทั้งที่เป็นงานของผู้เขียน อาจทำให้เข้าใจผิดว่าเป็นภาพทางการของ Gartner
- "Process Intelligence & Discovery" ในภาพพูดถึงการแปลง SOP แต่การค้นกระบวนการจริงต้องใช้ event log (process mining) เพราะ SOP มักต่างจากงานจริง
- ตัวอย่าง SOP 200 หน้า → BPMN อัตโนมัติ ฟังดูง่ายเกินไป SOP มีข้อกำกวมและข้อยกเว้นที่ไม่ได้เขียน ต้องมีคนกลั่นและตรวจโมเดลก่อนรัน
- การรวมทุกอย่างในแพลตฟอร์มเดียวเพิ่มความเสี่ยง lock-in และต้นทุนย้ายออก ควรเก็บ BPMN และ DMN ในรูปแบบมาตรฐานที่ย้ายได้ (ความเห็น)

## นำไปใช้
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง (รวมการไม่ทำ) | ตัวชี้วัด (baseline) |
|---|---|---|---|
| ย้ายกฎอนุมัติจาก prompt/โค้ด ไปเป็น DMN | เจ้าของกระบวนการ + Business Analyst | ไม่ทำ: กฎกระจาย ตรวจสอบไม่ได้ | % กฎที่อยู่ในตารางตัดสินใจ (ต้องวัด baseline ก่อน) |
| ทำทะเบียนเครื่องมือ automation ทั้งหมด (RPA, workflow, iPaaS, agent) | Enterprise Architect | ซ้ำซ้อนและไม่มีใครเห็นภาพรวม | จำนวนเครื่องมือและกระบวนการที่ซ้ำกัน |
| ทุกโมเดล BPMN/DMN ที่ AI สร้างต้องผ่านการตรวจก่อนเผยแพร่ | Process Admin | กระบวนการผิดถูกรันจริง | % โมเดลที่ผ่าน validator และ review |
| เก็บโมเดลในรูปแบบมาตรฐาน (BPMN XML, DMN XML) | Solution Architect | lock-in กับผู้ขาย | % โมเดลที่ export ได้ |

**ตัวอย่างในบริบทไทย (สมมติ):** บริษัทประกันไทยมี SOP การพิจารณาเคลม 120 หน้า ทีมให้ AI ร่าง BPMN และตาราง DMN จาก SOP แล้ว BA ตรวจร่วมกับหัวหน้าฝ่ายเคลม พบข้อยกเว้น 14 ข้อที่ไม่มีใน SOP แต่ทำกันจริง (ดูจาก log ระบบเคลม) จึงเพิ่มลงใน DMN ก่อนเผยแพร่ เคลมที่ตรงตามกฎ ระบบอนุมัติเอง เคลมที่เอกสารกำกวม agent สรุปให้ผู้ตรวจ ทุกการตัดสินบันทึกว่ามาจากกฎข้อไหน หรือคนไหน

## เล่าต่อ
- **ถาม (เข้าใจ):** ทำไมไม่ให้ AI agent ทำทุกอย่าง → **ตอบ:** กฎธุรกิจต้องได้คำตอบเดิมทุกครั้งและตรวจสอบได้ AI ให้คำตอบที่อาจต่างกัน จึงใช้ DMN กับกฎ และใช้ AI กับงานที่ต้องตีความ
- **ถาม (ท้าทาย):** BOAT ต่างจาก hyperautomation ที่เคยพูดกันอย่างไร → **ตอบ:** แนวคิดคล้ายกัน แต่ BOAT เน้นรวมเป็นแพลตฟอร์มเดียวที่มี agent อยู่ในตัว ส่วนการตัดสินใจซื้อยังต้องดูความเสี่ยง lock-in เหมือนเดิม
- **ถาม (เริ่มยังไง):** เริ่มจากตรงไหน → **ตอบ:** เลือกกระบวนการอนุมัติหนึ่งเรื่อง ดึงกฎออกมาเป็นตาราง DMN ก่อน แล้วค่อยถามว่าขั้นไหนต้องใช้ agent

## ทบทวนความจำ
1. ใน BOAT ใครทำอะไร → BPMN คุมขั้นตอน · DMN คุมกฎที่ต้องได้คำตอบเดิม · AI agent ทำงานที่ต้องตีความ · API ลงมือ · คนตัดสินจุดสำคัญ
2. 5 ความสามารถของ BOAT Core คืออะไร → Process Intelligence & Discovery · Business Process Orchestration · Decision Intelligence · Agentic AI & Intelligent Automation · Governance & Observability
3. Gartner ออก Magic Quadrant for BOAT ฉบับแรกเมื่อไร → 15 ต.ค. 2025
4. ตามสเปก BPMN การตัดสินใจด้วย DMN ควรวาดอย่างไร → business rule task เรียก DMN แล้วตามด้วย exclusive gateway ที่มีเงื่อนไขบนเส้นทางออก
5. ทำไม SOP อย่างเดียวไม่พอสำหรับค้นกระบวนการ → SOP บอกสิ่งที่ควรเป็น process mining จาก log บอกสิ่งที่เป็นจริง

## เชื่อมโยง
- [[2026-11-18-bpmn-2-cheat-sheet-for-ba]] — สัญลักษณ์ BPMN ที่ใช้วาด BOAT Core และจุดผิดที่พบบ่อย
- [[2026-11-17-enterprise-ai-orchestration-engine]] — orchestration engine สำหรับ AI ส่วนหนึ่งของ BOAT Core
- [[2026-11-17-integration-to-autonomous-orchestration]] — เส้นทางจาก integration สู่ orchestration ที่ BOAT สรุปเป็นหมวดตลาด
- [[2026-11-23-adding-ai-vs-redesigning-workflow]] — BOAT คือเครื่องมือของการออกแบบงานใหม่ ไม่ใช่การเพิ่ม AI บนงานเดิม ถ้าใช้ถูกวิธี
- [[2026-11-23-kafka-llm-event-driven-backbone]] — event backbone ที่ BOAT ใช้รับ event และกระจายงาน
- [[2026-11-23-ai-governance-target-operating-model]] — Governance & Observability ของ BOAT คือหลักฐานที่ TOM ต้องการ
- [[2026-11-23-seven-layer-enterprise-ai-agent-architecture]] — BOAT ขยายชั้น orchestration ด้วย BPMN และ DMN
- [[2026-12-13-governed-autonomy-agent-orchestration-manager]] — BPMN คุมขั้นตอน DMN คุมกฎ agent คิด คนตัดสิน

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->
## ภาคผนวก
### ข้อความจากภาพ
**แหล่งภาพ:** ไม่มีชื่อผู้เขียน มีโลโก้ Gartner และกล่อง "Gartner BOAT" ด้านขวาล่าง
**หัว:** Gartner's BOAT | Business Orchestration and Automation Technologies · A Unified Architecture to Orchestrate People, Processes, Decisions, Systems and AI Agents · ขวาบน: From fragmented automation to an integrated, intelligent and adaptive enterprise automation ecosystem.
**Business Inputs:** SOPs / Policies · Business Data · Business Rules · Process Requirements
**Experience Layer:** Business Users · Process Admins · Developers / Integrators
**Orchestration & Execution (BOAT Core) · BPMN – Business Process Orchestration:** Start → Ingest SOP → Analyze with AI Agent → Business Decision (DMN) → Yes: Execute Automation (API / RPA) · No: Human Approval → End
**5 ความสามารถ:** Process Intelligence & Discovery (Discover, analyze and convert SOPs into workflows) · Business Process Orchestration (BPMN-driven workflows, human-in-the-loop and long-running processes) · Decision Intelligence (DMN-based decisions, business rules and policy management) · Agentic AI & Intelligent Automation (LLM-powered agents, multi-agent collaboration and enterprise tool integrations) · Governance & Observability (Monitoring, audit trails, RBAC, compliance and explainability)
**Platform Services:** APIs & Integrations · Data & Knowledge · Microservices · LLM & Agent Frameworks · Cloud Infrastructure (AWS / Azure / GCP)
**Business Outcomes:** Faster Execution · Higher Productivity · Operational Efficiency · Compliance & Control · Better Business Outcomes
**Key Takeaways:** Unifies BPM, RPA, iPaaS, Low-Code and AI Agents · Orchestrates people, processes, systems and data · Combines BPMN (process), DMN (decisions) and AI agents (reasoning) · Enables long-running, stateful and adaptive automation · Provides enterprise-grade governance and control
**แถบล่าง:** BPMN defines the process. DMN governs business decisions. AI agents handle reasoning. BOAT orchestrates the enterprise.

**โครงสร้างภาพ:** ซ้าย inputs → กลางเป็นชั้นซ้อน (Experience → BOAT Core พร้อม BPMN ตัวอย่างและ 5 ความสามารถ → Platform Services) → ขวา outcomes · คอลัมน์ขวาสุดคือ Key Takeaways · ข้อความหลักอยู่ที่แถบล่าง
**สิ่งที่ภาพเพิ่มจากข้อความ:** BPMN ตัวอย่างที่แสดงจุดที่ DMN, agent, automation และคนเข้ามา และ Platform Services ที่โพสต์ไม่ได้ระบุ

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| BOAT เป็นแนวคิดของ Gartner | ✅ Gartner ออก Magic Quadrant for BOAT ฉบับแรก 15 ต.ค. 2025 นิยามว่าแพลตฟอร์มที่รวม process orchestration, connectivity และ agentic features เพื่อ automation ทั้งองค์กร · ⚠️ หน้า abstract เปิดตรงไม่ได้ (403) ยืนยันจากผลค้นหาและประกาศของผู้ขายหลายราย | Gartner [abstract](https://www.gartner.com/en/documents/7072898) · ผู้ขาย [Workato](https://workato.com/the-connector/gartner-magic-quadrant-boat-2025) |
| รวม BPM, RPA, iPaaS, Low-Code และ AI | ⚠️ ผู้ขายอธิบายว่าหมวดนี้รวม BPA, RPA, IDP, low-code และ AI ไว้ด้วยกัน (แหล่งรอง) | ผู้ขาย [Workato](https://workato.com/the-connector/gartner-magic-quadrant-boat-2025) |
| DMN เป็นมาตรฐานสำหรับการตัดสินใจ | ✅ มาตรฐานของ OMG ฉบับทางการล่าสุดคือ 1.5 (ส.ค. 2024) มี 1.7 beta (ก.ย. 2026) | ต้นทาง [OMG DMN](https://www.omg.org/spec/DMN) · [DMN 1.5](https://www.omg.org/spec/DMN/1.5) |

### แหล่งอ้างอิง
- Gartner, Magic Quadrant for Business Orchestration and Automation Technologies (abstract) — https://www.gartner.com/en/documents/7072898
- Workato, Gartner Magic Quadrant BOAT 2025 — https://workato.com/the-connector/gartner-magic-quadrant-boat-2025
- OMG, Decision Model and Notation — https://www.omg.org/spec/DMN
