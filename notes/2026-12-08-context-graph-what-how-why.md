---
title: Context Graph — ชั้น "ทำไม" ที่เชื่อม Data Stack (WHAT) กับ Work Stack (HOW)
source: ภาพสเก็ตช์ "WHAT (Data Stack) · CONTEXT GRAPH WHY · HOW (Work Stack)" + โพสต์ LinkedIn — ผู้เขียนไม่ระบุในข้อความที่วางมา — ลิงก์ไม่ระบุ
source_date: unknown (เห็น 2026-12-08)
captured: 2026-12-08
type: infographic
tags: [#context-graph, #decision-traces, #knowledge-graph, #agentic-AI, #provenance]
related: [[2026-11-17-enterprise-context-fabric]], [[2026-12-07-data-models-to-knowledge-graphs-agentic-ai]], [[2026-12-03-agent-policy-decision-point]], [[2026-12-08-data-modelling-18-patterns-six-families]], [[2026-12-08-where-agent-memory-lives]], [[2026-12-08-data-cleaning-eight-steps]]
---

# Context Graph — ชั้น "ทำไม" ที่เชื่อม Data Stack (WHAT) กับ Work Stack (HOW)

**Replica TH8 theme:** [2026-12-08-context-graph-what-how-why-th8.html](../assets/2026-12-08-context-graph-what-how-why-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-08-context-graph-what-how-why-th8.html)

> **คำถามที่เรื่องนี้ตอบ:** มีทั้ง knowledge graph และ rule engine แล้ว ทำไม agent ยังตัดสินใจไม่เหมือนคนที่ทำงานมานาน และทำไมเรายังไม่กล้าไว้ใจมัน

## เข้าใจใน 2 นาที
ฝ่ายเคลมของบริษัทประกันมีกฎว่าห้ามจ่ายค่าซ่อมเกินราคากลาง แต่หัวหน้าเคลมอนุมัติเกินให้ลูกค้าบางรายมาหลายปี เช่น รถรุ่นที่อะไหล่ขาดตลาด เหตุผลอยู่ในหัวหัวหน้าและในแชตไลน์ ไม่ได้อยู่ในระบบ วันที่ทีมเปิดใช้ agent ตรวจเคลม agent เห็นกฎ เห็นข้อมูลลูกค้า แต่ไม่เห็นว่าเคยมีข้อยกเว้นแบบไหน และทำไมถึงอนุมัติ มันจึงปฏิเสธเคสที่หัวหน้าคงอนุมัติ (ตัวอย่างสมมติ)

แก่นคือองค์กรลงทุนกับสองฝั่งแล้ว ฝั่ง WHAT คือข้อมูลอะไรอยู่ที่ไหน (ระบบต้นทาง → ข้อมูล → ontology → knowledge graph) ฝั่ง HOW คืองานทำอย่างไร (ความรู้ในองค์กร → การเชื่อมเครื่องมือ → workflow) แต่ยังขาดชั้น WHY ที่บันทึกว่าการตัดสินใจแต่ละครั้งเกิดเพราะอะไร Context Graph (กราฟที่เก็บร่องรอยการตัดสินใจ แบบอย่างเดิม และที่มา) คือชั้นนั้น เหมือนแฟ้มคำพิพากษาของศาล: ไม่ได้เก็บแค่ตัวบท แต่เก็บว่าคดีก่อน ๆ ตัดสินอย่างไรและเพราะอะไร

### 3 เรื่องที่ต้องจำ
1. **WHAT กับ HOW ยังไม่พอ ต้องมี WHY** — knowledge graph บอกว่าอะไรเกี่ยวกับอะไร กฎบอกว่าต้องทำอะไร แต่ไม่มีใครบันทึกว่าทำไมครั้งนั้นถึงตัดสินแบบนั้น · *ในฉากของเรา:* ระบบรู้ว่าลูกค้าขับรถรุ่นไหน และรู้ว่ากฎคือราคากลาง แต่ไม่รู้ว่าเคยมีข้อยกเว้นเรื่องอะไหล่ขาด
2. **Context Graph เก็บสามอย่างนอกจากกฎ** — decision traces (ร่องรอยการตัดสินใจ: ข้อมูลที่ดู เส้นทางคิด กฎที่ใช้หรือข้าม และผลลัพธ์) · precedents (แบบอย่างเดิม) · provenance (ที่มาว่าข้อมูลและการตัดสินมาจากใคร) และมองความรู้ตามเวลาและสถานการณ์ ไม่ใช่คลังของตายตัว · *ในฉากของเรา:* agent ค้นเจอว่าเคสรถรุ่นเดียวกันเคยได้อนุมัติเกิน พร้อมเหตุผลและชื่อคนอนุมัติ
3. **agent บันทึกกลับทุกครั้ง ความจำจึงทบต้น** — ทั้งคนและ agent ใช้ Context Graph ตอนเจอเคสจริง แต่ตามภาพ มีเพียง agent ที่บันทึกร่องรอยกลับเข้ากราฟอย่างเป็นระบบ ยิ่งใช้นาน การคัดว่าอะไรน่าเชื่อ (consensus) ก็ยิ่งตรงกับวิธีตัดสินจริงขององค์กร · *ในฉากของเรา:* ทุกเคลมที่ agent ตัดสินถูกบันทึกเหตุผล เคสถัดไปจึงมีแบบอย่างมากขึ้น

**คำช่วยจำ:** มีอะไร–ทำอย่างไร–ทำไม · ร่องรอย แบบอย่าง ที่มา · agent เขียนกลับ ความจำทบต้น

### ระวัง
- ภาพให้คน "ใช้" กราฟแต่ไม่ได้บันทึกกลับ ถ้าการตัดสินใจของคนยังอยู่ในแชตและหัวคน กราฟจะเรียนรู้แค่จาก agent ซึ่งเสี่ยงวนซ้ำความคิดของตัวเอง (ความเห็น)
- "Context Graph" ยังเป็นแนวคิดใหม่ ไม่มีมาตรฐานหรือผลิตภัณฑ์กลาง อย่าอ้างว่าเป็นสถาปัตยกรรมที่ใช้กันแพร่หลายแล้ว

### เล่าต่อใน 1 นาที
> agent เก่งแต่ยังไม่น่าไว้ใจ เพราะมันไม่รู้ว่าองค์กรเคยตัดสินอะไรและทำไม ลองนึกถึงหัวหน้าเคลมที่อนุมัติเกินราคากลางให้รถที่อะไหล่ขาดมาหลายปี แต่เหตุผลอยู่ในไลน์ พอใช้ agent มันก็ปฏิเสธเคสพวกนั้น เรื่องแรก ข้อมูลกับกฎยังไม่พอ ต้องมีชั้นที่บันทึกว่าทำไม เรื่องที่สอง ชั้นนี้เก็บร่องรอยการตัดสินใจ แบบอย่างเดิม และที่มา เรื่องสุดท้าย agent ต้องบันทึกเหตุผลกลับทุกครั้ง ความจำขององค์กรจึงโตขึ้นเรื่อย ๆ ที่องค์กรคุณ เหตุผลของข้อยกเว้นเก็บไว้ที่ไหน

### ทำพรุ่งนี้
หัวหน้าฝ่ายที่มีข้อยกเว้นบ่อยที่สุด เลือกข้อยกเว้น 10 เคสล่าสุด แล้วจดเหตุผล คนอนุมัติ และผลลัพธ์ลงตารางเดียว เป็นร่องรอยชุดแรก

---

## เจาะลึก
### โครงของต้นฉบับ
ซ้าย WHAT (Data Stack): Source Systems → Data → Ontology → Knowledge Graph → (ลูกศรเข้า) · กลาง CONTEXT GRAPH WHY: Institutional Knowledge · Rules · Routing Logic · Decision Traces | Precedents | Provenance · ขวา HOW (Work Stack): Institutional Knowledge → Connectivity (MCP) → Workflow · ล่าง: คน →(Make "Why" Decision)→ agent ←(Decision Traces Recorded)← Workflow

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| A consensus mechanism continuously curates content | ต้องมีวิธีให้คะแนนว่าร่องรอยไหนน่าเชื่อ ไม่อย่างนั้นการตัดสินที่ผิดจะกลายเป็นแบบอย่าง (อนุมาน) |
| policies applied or overridden | การ override ต้องมีชื่อคนอนุมัติ ตรงกับ policy decision point ของ agent |
| temporal and situational | ต้องเก็บว่า "ตอนนั้น" รู้อะไร คล้าย SCD Type 2 ของข้อมูล แต่ใช้กับการตัดสินใจ |
| only the agent systematically records | ช่องว่างจริงขององค์กรคือการตัดสินใจของคนไม่ถูกบันทึก (ความเห็น) |

### มุมวิพากษ์
- การเก็บร่องรอยไม่ใช่ส่วนยาก ส่วนยากคือความแม่นของร่องรอย (บทวิจารณ์ของ Forrester ต่อแนวคิดนี้ ดูแหล่งอ้างอิง)
- ร่องรอยการตัดสินใจมีข้อมูลส่วนบุคคลและเหตุผลภายใน ต้องมีสิทธิ์เข้าถึงและระยะเก็บ (PDPA)
- ภาพไม่บอกว่าใครเป็นเจ้าของ Context Graph และใครแก้แบบอย่างที่ผิด

### นำไปใช้
- หัวหน้าฝ่ายปฏิบัติการ · ตัดสินว่าการตัดสินใจประเภทไหนต้องบันทึกร่องรอย · วัดสัดส่วนข้อยกเว้นที่มีเหตุผลบันทึก (ต้องวัดก่อน)
- สถาปนิก agent · ตัดสินโครงของ decision trace (input, rule, override, ผู้อนุมัติ, ผล) · วัดอัตราที่ agent ตัดสินตรงกับคนในเคสทดสอบ
- เจ้าของ governance · ตัดสินว่าร่องรอยไหนเป็นแบบอย่างได้ · วัดจำนวนแบบอย่างที่ถูกถอนเพราะผลลัพธ์ไม่ดี

### คนฟังอาจถาม
- **ต่างจาก knowledge graph ยังไง** — knowledge graph เก็บว่าสิ่งต่าง ๆ เกี่ยวกันอย่างไร context graph เก็บว่าเคยตัดสินอะไรกับสิ่งเหล่านั้น และทำไม
- **ก็แค่ log ไม่ใช่เหรอ** — log บอกว่าเกิดอะไร decision trace ต้องบอกเหตุผล กฎที่ใช้ และผลลัพธ์ และต้องค้นเป็นแบบอย่างได้
- **เริ่มยังไง** — เริ่มจากข้อยกเว้นของ workflow เดียว จดเหตุผลเป็นโครงเดียวกันก่อนจะคิดเรื่อง graph

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Context Graph | ชั้นที่เก็บร่องรอยการตัดสินใจ แบบอย่าง และที่มา เชื่อมข้อมูลกับงาน | แฟ้มคำพิพากษาขององค์กร | ให้ agent ตัดสินแบบที่องค์กรตัดสินจริง และตรวจย้อนได้ | เคลมเกินราคากลางเพราะอะไหล่ขาด เคยอนุมัติ 12 ครั้ง | เก็บทุกอย่างโดยไม่คัดคุณภาพ |
| Decision trace | บันทึกการตัดสินใจหนึ่งครั้ง: ข้อมูลที่ดู เส้นทางคิด กฎที่ใช้หรือข้าม ผลลัพธ์ | ใบบันทึกเหตุผลของการอนุมัติ | รับผิดชอบได้ เรียนรู้ซ้ำได้ | input + rule + override + ผู้อนุมัติ + ผล | บันทึกแค่ผล ไม่บันทึกเหตุผล |
| Precedent | การตัดสินครั้งก่อนที่ใช้เป็นแนวทางเคสใหม่ | คดีตัวอย่าง | ตัดสินสม่ำเสมอ ลดการพึ่งคนเดียว | เคสรถรุ่นเดียวกันเมื่อปีก่อน | ใช้แบบอย่างที่บริบทต่างไปแล้ว |
| Routing logic | เงื่อนไขที่กำหนดว่าเคสไปทางไหนหรือใครตัดสิน | ป้ายแยกทาง | ส่งเคสยากให้คน เคสง่ายให้ agent | เคลมเกิน 50,000 บาท ส่งหัวหน้า | เงื่อนไขซ่อนอยู่ในโค้ดหลายที่ |
**คำที่มีอยู่แล้ว:** [[glossary#Decision traceability]] — ร่องรอยการตัดสินใจคือรูปธรรมของมัน · knowledge graph, ontology — ดู [[2026-12-07-data-models-to-knowledge-graphs-agentic-ai]]

## ทบทวนความจำ
1. WHAT, HOW, WHY ในภาพคืออะไร → Data Stack · Work Stack · Context Graph
2. Context Graph เก็บอะไรนอกจากกฎ → decision traces · precedents · provenance
3. decision trace หนึ่งรายการมีอะไรบ้าง → ข้อมูลที่ดู · เส้นทางคิด · กฎที่ใช้หรือข้าม · ผลลัพธ์
4. ทำไมความจำของกราฟถึงทบต้น → agent บันทึกร่องรอยกลับทุกครั้ง การคัดความน่าเชื่อจึงตรงกับองค์กรขึ้นเรื่อย ๆ
5. ช่องว่างที่ภาพไม่ได้ปิดคืออะไร → การตัดสินใจของคนไม่ถูกบันทึกกลับ

## เชื่อมโยง
- [[2026-11-17-enterprise-context-fabric]] — context fabric ระดับองค์กร ภาพนี้เพิ่มชั้นการตัดสินใจ
- [[2026-12-07-data-models-to-knowledge-graphs-agentic-ai]] — ฝั่ง WHAT จาก data model ถึง knowledge graph
- [[2026-12-03-agent-policy-decision-point]] — ที่ที่กฎและ override ถูกบังคับและบันทึก
- [[2026-12-08-data-modelling-18-patterns-six-families]] — temporal modelling ของข้อมูล ใช้แนวเดียวกับการเก็บร่องรอยตามเวลา
- [[2026-12-08-where-agent-memory-lives]] — ร่องรอยเป็นความจำถาวรที่อยู่ไกลจากโมเดล ต้อง scope และค้นได้
- [[2026-12-08-data-cleaning-eight-steps]] — เหตุผลของข้อยกเว้น (ข้อ 10) เก็บใน context graph

## ภาคผนวก
### โครงสร้างภาพ
ภาพสเก็ตช์ดินสอบนกระดาษเทา สามคอลัมน์ ซ้ายสี่กล่องเรียงลงพร้อมไอคอน กลางกรอบสูงมีหัว CONTEXT GRAPH WHY + ไอคอนเครือข่าย แถบสามชั้นและกล่องสามช่องล่าง ขวาสามกล่องเรียงลง ล่างสุดรูปคน → หุ่นยนต์ และเส้นโค้งจาก Workflow กลับไปที่หุ่นยนต์
### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| แนวคิด "context graph" และ decision traces | ✅ ยืนยันว่ามีที่มา: Jaya Gupta และ Ashu Garg (Foundation Capital) "AI's trillion-dollar opportunity: Context graphs" 22 ธ.ค. 2025 · โพสต์นี้ไม่ได้อ้างถึง | บทความต้นทาง ([substack](https://ashugarg.substack.com/p/ais-trillion-dollar-opportunity-context)) · คำวิจารณ์ ([Forrester](https://www.forrester.com/blogs/context-graphs-are-a-convergence-not-an-invention/)) |
| MCP เป็น "new MCP integration protocol" | ⚠️ ไม่ได้ตรวจในรอบนี้ (ข้อความในภาพถูกตัดขอบ) | ภาพต้นฉบับ |
| "only the agent systematically records" | ⚠️ เป็นการออกแบบของผู้เขียน ไม่ใช่ข้อเท็จจริง | โพสต์ต้นฉบับ |
### แหล่งอ้างอิง
- ภาพสเก็ตช์และโพสต์ LinkedIn ที่ผู้ใช้วาง (ผู้เขียนไม่ระบุ)
- Foundation Capital — https://ashugarg.substack.com/p/ais-trillion-dollar-opportunity-context

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว:**
- WHAT (Data Stack): Source Systems (ERP, CRM, Data Lakes, Apps) → Data (structured + unstructured) → Ontology (business concepts, entities, relationships) → Knowledge Graph (entities + relationships instantiated)
- CONTEXT GRAPH WHY: Institutional Knowledge · Rules (policies, constraints, logic) · Routing Logic (conditional paths & decision logic) · Decision Traces · Precedents · Provenance
- HOW (Work Stack): Institutional Knowledge (tribal knowledge, precedents, expertise) → Connectivity (agent capabilities, tools, API a[nd] new MCP integration protocol) [ขอบภาพตัด] → Workflow (orchestrated processes & actions)
- ล่าง: Make "Why" Decision (คน → agent) · Decision Traces Recorded (Workflow → agent)

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `a substrate that records the "WHY" of decisions taken` — ชั้นฐานที่บันทึก "ทำไม" ของการตัดสินใจ
2. `a living fabric of decision traces, precedents, and provenance` — ผืนผ้าที่มีชีวิตของร่องรอย แบบอย่าง และที่มา
3. `temporal and situational` — ความรู้ขึ้นกับเวลาและสถานการณ์
4. `only the agent systematically records its decision traces back` — มีเพียง agent ที่บันทึกร่องรอยกลับอย่างเป็นระบบ
5. `capable yet untrustworthy` — เก่งแต่ยังไว้ใจไม่ได้

**อ้างตรง:** "This transforms retrieval into grounded reasoning."
**อ้างอิง:** ผู้เขียนไม่ระบุ · ภาพ WHAT / WHY / HOW Context Graph · ลิงก์ไม่ระบุ · เห็น 2026-12-08
