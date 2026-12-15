---
title: Context ของ AI agent 10 แบบ — ตัดสินว่าอะไรต้องจำกัด ไม่ใช่ให้เห็นทุกอย่าง
source: Types of Contexts for AI Agents (infographic) — Deviyoti Seal (AI Enthusiast) + post "Most AI agent failures are not model problems. They are context problems." (ผู้โพสต์ไม่ระบุ) — LinkedIn
source_date: unknown
captured: 2026-11-12
type: infographic
tags: [#agentic-AI, #context-engineering, #AI-governance, #data-privacy, #AI-architecture]
related: [[2026-11-11-multi-agent-orchestration-vs-swarm]], [[2026-11-12-ai-governance-raci-who-owns-ai]], [[2026-11-11-redis-ten-use-cases]], [[2026-11-11-integration-architecture-design-for-failure]], [[2026-11-11-medallion-gold-layer-use-case]], [[2026-11-12-context-ontology-semantic-layer]], [[2026-11-12-modern-data-platform-meaning-layers]], [[2026-11-16-newsroom-multi-agent-architecture]], [[2026-11-16-claude-code-data-engineer]], [[2026-11-17-enterprise-context-fabric]], [[2026-11-17-traditional-vs-agentic-development]], [[2026-11-17-eaga-constitutional-governance-architecture]], [[2026-11-17-enterprise-ai-orchestration-engine]], [[2026-11-17-enterprise-ai-data-leak-points]], [[2026-11-17-ai-agent-end-to-end-loop]], [[2026-11-17-visualizing-rag-pipeline]], [[2026-11-18-claude-ai-operating-system]], [[2026-11-20-ai-agent-cost-context-engineering]], [[2026-12-02-agentic-memory-short-long-term]], [[2026-12-03-systematic-ai-backend-solo-work]], [[2026-12-03-second-brain-para-code-ai-era]], [[2026-12-04-context-engineering-one-page]], [[2026-12-08-where-agent-memory-lives]]
---

# Context ของ AI agent 10 แบบ — ตัดสินว่าอะไรต้องจำกัด ไม่ใช่ให้เห็นทุกอย่าง

<!-- ═══ ชั้น 1: สรุปหน้าเดียว (~40 บรรทัด) ═══ -->
## สรุปหน้าเดียว

**แก่นในประโยคเดียว:** agent พังบ่อยเพราะ context ไม่ใช่เพราะโมเดล และคำถามที่ถูกไม่ใช่ "ให้ agent เห็นทุกอย่างได้ไหม" แต่คือ "context ไหนต้องจำกัดเพื่อปกป้องธุรกิจ" ซึ่งเป็นการตัดสินใจระดับองค์กร ไม่ใช่งานที่ปล่อยให้วิศวกรคิดทีหลัง

**ภาพเปรียบ:** พนักงาน call center ธนาคารคนใหม่ได้คู่มือและนโยบาย (static) ฟังสิ่งที่ลูกค้าพูดตอนนี้ (dynamic) เห็นประวัติลูกค้าใน CRM (historical) มีใบงานที่ต้องปิด (task) มีวงเงินที่อนุมัติเองได้ (operational) login ได้บางระบบ (tool) รู้ว่าเรื่องไหนต้องส่งต่อหัวหน้า (organizational) ทำตาม PDPA (compliance) และมีเวลาต่อสายจำกัด (economic) ธนาคารไม่เปิดทุกแฟ้มให้พนักงานใหม่ และก็ไม่ควรเปิดทุกอย่างให้ agent (ภาพเปรียบ ใช้อธิบายกลไก)

**จำ 3 ข้อ**
1. **10 แบบ จัดเป็น 3 กลุ่ม** (ความเห็น) — **รู้อะไร:** static, dynamic, historical, task, external · **ทำอะไรได้:** tool · **อยู่ในกรอบอะไร:** operational, organizational, compliance, economic
2. **ทุกแบบมีราคา** — ภาพจับคู่ข้อดีกับข้อเสียไว้ทุกช่อง เช่น dynamic ตรงประเด็นแต่แพงและช้า, historical จำได้แต่เสี่ยง privacy และ drift, tool ทำงานจริงได้แต่ tool พังได้ ใส่เพิ่มจึงไม่ได้ดีขึ้นเสมอ และ context ยาวเกินทำให้โมเดลแม่นน้อยลง (context rot)
3. **การจำกัด context คือการตัดสินใจขององค์กร** — ต้องมีเจ้าของตัดสินว่า agent เห็น จำ และทำอะไรได้ ใช้หลักสิทธิ์น้อยที่สุด และ task context ต้องหมดอายุเร็ว

**คำช่วยจำ:** "รู้ · ทำ · รั้ว — ทุกชิ้นมีราคา ใครเป็นคนเลือก"

**ภาพรวมเป็นขั้นตอน:** ระบุงานของ agent → เลือก context ที่ "ต้องรู้" น้อยที่สุด → ให้ tool เท่าที่งานต้องใช้ → ใส่กรอบ (กฎธุรกิจ, ผู้อนุมัติ, กฎหมาย, งบ) → กำหนดอายุและการลบความจำ → มีเจ้าของรีวิว

**Think on Your Feet (60–90 วินาที)** — โครง: Problem → Cause → Solution
> หลายทีมคิดว่า agent ตอบผิดเพราะโมเดลไม่เก่ง แต่ส่วนใหญ่เป็นเรื่อง context มีสามเรื่องครับ
> **ปัญหา** คือเราให้ agent เห็นข้อมูลเยอะเกินจำเป็น ทั้งประวัติลูกค้า ระบบภายใน และ tool ทุกตัว
> **สาเหตุ** คือไม่มีใครตัดสินว่า agent ควรรู้อะไร ทำอะไรได้ และอยู่ในกรอบไหน ทุก context มีราคา ประวัติลูกค้าเพิ่มความเสี่ยงเรื่องข้อมูลส่วนบุคคล ข้อมูลสดเพิ่มต้นทุนและความช้า tool เพิ่มโอกาสพัง และ context ที่ยาวเกินก็ทำให้โมเดลแม่นน้อยลง
> **ทางแก้** คือแบ่ง context เป็นสามกลุ่ม รู้อะไร ทำอะไรได้ และอยู่ในกรอบอะไร แล้วให้เจ้าของธุรกิจเลือกว่าแต่ละกลุ่มให้แค่ไหน
> สรุปคือ การออกแบบ context เป็นการตัดสินใจขององค์กร คำถามแรกไม่ใช่ agent เข้าถึงอะไรได้บ้าง แต่คือเรื่องไหนที่ agent ไม่ควรเห็น

**ทำพรุ่งนี้ได้เลย:** เลือก agent หรือแชตบอตที่ใช้อยู่หนึ่งตัว แล้วเขียนตาราง 10 แถว: context แต่ละแบบมีไหม มาจากไหน ใครอนุมัติ และเก็บนานแค่ไหน แถวที่ตอบว่า "ไม่รู้" คือจุดเสี่ยง

**⚠️ ข้อควรระวัง:** "agent ส่วนใหญ่พังเพราะ context" เป็นความเห็นของผู้โพสต์ ไม่มีตัวเลขรองรับ · โพสต์พูดถึง 5 แบบ แต่ภาพมี 10 แบบ (ภาพเพิ่ม task, tool, organizational, compliance, economic และแยก tool ออกจาก external)

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## คำถามที่เรื่องนี้ตอบ และทำไมสำคัญตอนนี้
- **คำถาม:** agent ใช้ context แบบไหนได้บ้าง แต่ละแบบได้อะไรเสียอะไร และใครควรตัดสินว่าแบบไหนต้องจำกัด
- **ทำไมสำคัญตอนนี้:** องค์กรไทยเริ่มให้ agent ต่อกับ CRM, core banking, SAP และข้อมูลลูกค้าจริง แนวทาง AI ของ ธปท. ให้บอร์ดรับผิดชอบการใช้ AI และ PDPA คุมข้อมูลส่วนบุคคล การปล่อยให้ agent เห็นทุกอย่างจึงเป็นความเสี่ยงทางธุรกิจ ไม่ใช่แค่ปัญหาเทคนิค (ความเห็น)

## ต้นฉบับพูดว่า vs ตีความ
| ต้นฉบับพูดว่า | เราตีความว่า |
|---|---|
| agent ส่วนใหญ่พังเพราะ context ไม่ใช่โมเดล | ก่อนเปลี่ยนโมเดล ให้ตรวจว่า agent ได้ context อะไร และ context นั้นถูก สด และพอดีไหม |
| ทีมขยาย agent โดยไม่ตัดสินว่า agent เห็น จำ และทำอะไรได้ | เห็น / จำ / ทำ = สามสิทธิ์ที่ต้องมีเจ้าของ เหมือนสิทธิ์ของพนักงาน |
| ทุก context มีข้อดีและข้อเสียคู่กัน | การเพิ่ม context คือการแลก ต้องตัดสินแบบรู้ราคา |
| Task context ต้องหมดอายุเร็ว | ความจำระยะสั้นที่ค้างนานทำให้ agent ใช้ข้อมูลเก่าตัดสินงานใหม่ |
| คำถามคือ context ไหนต้องจำกัดเพื่อปกป้องธุรกิจ | เริ่มจาก "ห้ามเห็นอะไร" แทน "เห็นอะไรได้บ้าง" = หลักสิทธิ์น้อยที่สุด |
| การออกแบบ context เป็นการตัดสินใจขององค์กร | ต้องอยู่ใน RACI: model owner เป็น A, DPO และ compliance เป็น C |

## หลักการสำคัญ
1. **เริ่มจากสิ่งที่ห้ามเห็น** — เปิดเท่าที่งานต้องใช้ ปิดที่เหลือ
2. **ทุก context มีราคา** — ต้นทุน ความช้า privacy การพึ่งพา หรือความเป็นอิสระที่ลดลง
3. **มากไปทำให้แม่นน้อยลง** — context ยาวเกินทำให้โมเดลจับประเด็นพลาด (context rot) ให้เลือกชิ้นที่ให้สัญญาณสูงสุดที่น้อยที่สุด
4. **ความจำต้องมีอายุ** — task หมดเร็ว, historical มีนโยบายเก็บและลบ
5. **กรอบคือ context เหมือนกัน** — กฎธุรกิจ ผู้อนุมัติ กฎหมาย และงบ ต้องส่งให้ agent รู้ ไม่ใช่ตรวจตอนท้าย
6. **มีเจ้าของตัดสิน** — การให้หรือไม่ให้ context เป็นการตัดสินใจทางธุรกิจ

## เฟรมเวิร์ก
**10 แบบในภาพ จัดเป็น 3 กลุ่ม** (การจัดกลุ่มเป็นความเห็น)
| กลุ่ม | # | Context | มีอะไร | ได้ | เสีย |
|---|---|---|---|---|---|
| รู้อะไร | 1 | Static | system instructions, policies/guardrails, role | พฤติกรรมคงที่ คาดเดาได้ | ยืดหยุ่นน้อย |
| รู้อะไร | 2 | Dynamic | input สด, session state, สัญญาณจากสภาพแวดล้อม | ตรงประเด็น | ต้นทุนและความช้าเพิ่ม |
| รู้อะไร | 3 | Historical | การโต้ตอบเก่า, ความจำระยะยาว, พฤติกรรม | personalization, ต่อเนื่อง | เสี่ยง privacy และ drift |
| รู้อะไร | 4 | Task | เป้าหมายตอนนี้, งานย่อย, สถานะ | คิดได้โฟกัส | ต้องหมดอายุเร็ว |
| รู้อะไร | 7 | External | ข้อมูลสด, ฐานข้อมูล, API ภายนอก | คำตอบมีหลักฐาน | พึ่งพาความเสถียรของแหล่ง |
| ทำอะไรได้ | 6 | Tool | tool ที่มี, API schema, ประวัติการใช้ tool | ลงมือในโลกจริงได้ | tool พังได้ |
| อยู่ในกรอบ | 5 | Operational | กฎธุรกิจ, งบและวงเงิน, SLA และการอนุมัติ | สอดคล้องกับ ROI | อิสระน้อยลง |
| อยู่ในกรอบ | 8 | Organizational | โครงสร้างทีม, ขอบเขตความเป็นเจ้าของ, เส้นทาง escalation | ใช้ในองค์กรได้ปลอดภัยขึ้น | ตัดสินใจช้าลง |
| อยู่ในกรอบ | 9 | Compliance | ข้อจำกัดทางกฎหมาย, data residency, audit | ลดความเสี่ยง | ทำงานช้าลง |
| อยู่ในกรอบ | 10 | Economic | ต้นทุนต่อ action, งบ token, เกณฑ์ ROI | ขยายได้อย่างยั่งยืน | จำกัดความลึกของการคิด |

**รูปแบบที่เห็นในภาพ (อนุมาน):** กลุ่ม "รู้" ได้ความแม่นแต่เสียต้นทุนหรือความเป็นส่วนตัว กลุ่ม "ทำ" ได้ผลจริงแต่เสี่ยงพัง กลุ่ม "กรอบ" ได้ความปลอดภัยแต่เสียความเร็ว ทุกกลุ่มจึงมีจุดที่ต้องตั้งให้พอดี

## วิเคราะห์ 5 มุม
### Business
- context ที่ไม่จำเป็นคือต้นทุน token และความเสี่ยงที่จ่ายทุกครั้งที่ agent ทำงาน
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: ต้นทุนต่องานลดลงและผ่าน risk review ได้เร็วขึ้น

### Process
- ทุก agent ต้องมี "context sheet" ว่าเห็นอะไร จำอะไร นานเท่าไหร่ และใช้ tool อะไร ก่อนขึ้นใช้งานจริง
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: รีวิว agent ใหม่ได้ด้วยรายการเดียวกันทุกครั้ง

### People
- เจ้าของธุรกิจตัดสินกลุ่ม "กรอบ", DPO ตัดสินเรื่อง historical, ทีมเทคนิคทำให้ได้ตามนั้น
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: เลิกถามว่าใครอนุญาตให้ agent จำข้อมูลลูกค้า

### Technology
- ความจำต้องมี TTL และการลบ, สิทธิ์ tool ต้องแยกตาม agent, ข้อมูลภายนอกควรมาจากชั้นที่รับรองแล้ว
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: agent ตอบจากข้อมูลชุดเดียวกับรายงาน และลบความจำได้เมื่อลูกค้าขอ

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Context engineering | การเลือกและจัดข้อมูลที่ส่งให้โมเดลในแต่ละครั้ง ให้ได้ชิ้นที่ให้สัญญาณสูงสุดในจำนวนน้อยที่สุด | จัดแฟ้มให้พนักงานก่อนคุยกับลูกค้า เอาเฉพาะที่ต้องใช้ | คุมความแม่น ต้นทุน และความเสี่ยงของ agent | ดึงเฉพาะ 3 ธุรกรรมล่าสุด แทนประวัติทั้งหมด | เข้าใจว่าเป็นแค่การเขียน prompt ให้ยาวขึ้น |
| Context rot | ความแม่นของโมเดลลดลงเมื่อ input ยาวขึ้น แม้งานจะง่าย | อ่านแฟ้มหนาเกินจนพลาดบรรทัดสำคัญ | ใส่ข้อมูลเพิ่มอาจทำให้ผลแย่ลง | ข้อมูลคล้ายกันแต่ผิดทำให้โมเดลสับสน | เชื่อว่า context window ใหญ่ = ใส่ได้ทั้งหมด |
| Static / Dynamic context | ส่วนที่คงที่ (นโยบาย, บทบาท) / ส่วนที่เปลี่ยนทุกครั้ง (input, session) | คู่มือพนักงาน / สิ่งที่ลูกค้าพูดตอนนี้ | แยกส่วนที่ cache ได้ออกจากส่วนที่ต้องดึงใหม่ | system prompt + ข้อความล่าสุดของลูกค้า | ใส่ข้อมูลที่เปลี่ยนบ่อยไว้ในส่วนคงที่ |
| Agent memory (historical context) | ความจำระยะยาวของ agent จากการโต้ตอบในอดีต | สมุดบันทึกลูกค้าของพนักงาน | personalization และงานต่อเนื่อง | จำว่าลูกค้าชอบติดต่อทางอีเมล | ไม่มีนโยบายเก็บ ลบ และขอบเขตตาม PDPA |
| Least privilege (สำหรับ agent) | ให้ข้อมูลและสิทธิ์เท่าที่งานต้องใช้เท่านั้น | พนักงานใหม่เปิดได้เฉพาะแฟ้มของงานตัวเอง | ลดความเสียหายเมื่อ agent ผิดหรือถูกหลอก | agent ตอบ FAQ ไม่มีสิทธิ์อ่านยอดเงิน | ให้สิทธิ์กว้างไว้ก่อนเพื่อความสะดวก |
| Data residency | ข้อกำหนดว่าข้อมูลต้องถูกเก็บหรือประมวลผลในพื้นที่ที่กำหนด | ห้ามเอาแฟ้มลูกค้าออกนอกสาขา | กำหนดว่าใช้ AI บริการไหน region ไหนได้ | ข้อมูลลูกค้าห้ามออกนอกประเทศตามสัญญาหรือกฎ | ไม่รู้ว่าผู้ให้บริการ AI ประมวลผลที่ไหน |

คำที่มีแล้ว: [[glossary#Blackboard / Shared context]] — context ร่วมของหลาย agent · [[glossary#TTL (Time to live)]] — task context ต้องหมดอายุเร็ว · [[glossary#Model drift]] — historical context ทำให้เกิด drift ได้ · [[glossary#MCP (Model Context Protocol)]] — ช่องทางส่ง tool และ external context · [[glossary#Human-in-the-loop / Approval gate]] — "SLAs and approvals" ใน operational context · [[glossary#Gold layer]] — external context ควรมาจากข้อมูลที่รับรองแล้ว

## ต้องใช้ AI ร่วมด้วยไหม
- **คำตอบสั้น:** เรื่องนี้คือการออกแบบ AI โดยตรง AI ช่วยสรุปและคัดกรอง context ได้ แต่การตัดสินว่าให้หรือไม่ให้ context ไหนเป็นของคน (ความเห็น)

| งาน | AI ช่วยได้ไหม | เงื่อนไข |
|---|---|---|
| สรุปประวัติยาวให้เหลือสาระ (compaction) | ช่วยได้ | ตรวจว่าไม่ทิ้งข้อมูลที่ต้องใช้ตัดสินใจ |
| ดึง context เฉพาะที่เกี่ยวตอนต้องใช้ (just-in-time retrieval) | ช่วยได้ | แหล่งข้อมูลต้องมีสิทธิ์ตาม agent |
| ตัดสินว่า agent จำข้อมูลลูกค้าได้ไหม | ไม่ควร | DPO และเจ้าของธุรกิจตัดสิน |

- **สัญญาณว่าใช้ผิดทาง:** ใส่ประวัติลูกค้าทั้งหมดทุกครั้ง "เผื่อใช้", agent มี tool เขียนข้อมูลทั้งที่งานแค่อ่าน, ไม่มีใครตอบได้ว่าความจำของ agent ถูกลบเมื่อไหร่

## มุมวิพากษ์
- **ไม่มีหลักฐาน:** "ส่วนใหญ่พังเพราะ context" เป็นความเห็น ไม่มีตัวเลขหรือกรณีศึกษา
- **10 ประเภทซ้อนกัน:** tool context กับ external context ใกล้กันมาก, operational กับ economic ซ้อนเรื่องงบ ภาพใช้เป็น checklist ได้ แต่ไม่ใช่การแบ่งที่ไม่ทับกัน
- **ไม่ได้บอกวิธีตัดสิน:** บอกว่าต้องจำกัด แต่ไม่บอกเกณฑ์หรือใครตัดสิน ต้องเอา RACI และการจัดระดับความเสี่ยงมาเติม
- **ไม่พูดถึง prompt injection:** context จากภายนอก (เอกสาร เว็บ อีเมล) อาจมีคำสั่งแฝงที่หลอก agent ได้ ซึ่งเป็นเหตุผลสำคัญที่สุดของการจำกัด context (ความเห็น)
- **ข้อดี:** จับคู่ข้อดีกับราคาให้ทุกประเภท และเปลี่ยนคำถามจาก "เข้าถึงอะไรได้" เป็น "อะไรต้องจำกัด"

## นำไปใช้
### จากหลักการสู่การปฏิบัติ
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง | ตัวชี้วัด (baseline) |
|---|---|---|---|
| ทำ context sheet ให้ทุก agent ก่อนขึ้นใช้งาน | Model owner | กรอกแล้วไม่อัปเดต · ไม่ทำ = ไม่มีใครรู้ว่า agent เห็นอะไร | % agent ที่มี context sheet ครบ |
| นโยบายความจำ: เก็บอะไร นานเท่าไหร่ ลบยังไง | DPO + model owner | ความจำสั้นลง ลูกค้าต้องเล่าซ้ำ · ไม่ทำ = ผิด PDPA | % ความจำที่มี TTL, เวลาลบเมื่อลูกค้าขอ |
| แยกสิทธิ์ tool อ่าน/เขียนตาม agent | Platform lead + CISO | agent ทำงานบางอย่างไม่ได้ · ไม่ทำ = agent ถูกหลอกให้เขียนข้อมูล | จำนวน agent ที่มีสิทธิ์เขียน |
| ตั้งงบ token และเพดานความลึกการคิดต่องาน | เจ้าของ use case + FinOps | คำตอบตื้นลง · ไม่ทำ = ต้นทุนบานปลาย | ต้นทุนต่องาน (ต้องวัด baseline ก่อน) |

- **ตัวอย่างในบริบทของเรา (ตัวอย่างประกอบ):** ธนาคารไทยทำ agent ช่วยพนักงานสาขาตอบคำถามสินเชื่อ
  - **รู้:** นโยบายสินเชื่อ (static), คำถามลูกค้า (dynamic), สถานะคำขอปัจจุบัน (task)
  - **ไม่ให้เห็น:** ยอดเงินในบัญชีอื่นของลูกค้า และประวัติการคุยที่ไม่เกี่ยวกับคำขอนี้
  - **ทำ:** อ่านสถานะคำขอได้ แต่แก้ไขไม่ได้
  - **กรอบ:** เรื่องเกินวงเงินส่งต่อเจ้าหน้าที่สินเชื่อ (organizational), เก็บบันทึกให้ audit (compliance), ลูกค้าต้องรู้ว่ากำลังคุยกับ AI ตามแนวทางของ ธปท.

**คำถามสำหรับที่ประชุม (รีวิว agent ของลูกค้า)**
1. agent นี้เห็นข้อมูลอะไรที่งานไม่ได้ใช้จริง
2. agent จำอะไรไว้ข้ามครั้ง นานเท่าไหร่ และลบได้ไหมเมื่อลูกค้าขอ
3. tool ตัวไหนที่ agent ใช้เขียนหรือสั่งงานในระบบจริงได้
4. ใครเป็นคนอนุมัติรายการ context เหล่านี้

## เล่าต่อ
**คำถามที่คนฟังอาจถาม + แนวตอบ**
- ถาม (เข้าใจ): context ต่างจาก prompt ยังไง → ตอบ: prompt คือคำสั่ง ส่วน context คือทุกอย่างที่ agent เห็นตอนตัดสินใจ ทั้งคำสั่ง ข้อมูล ความจำ tool และกฎ
- ถาม (ท้าทาย): context window ใหญ่ขึ้นทุกปี ใส่ทั้งหมดไม่ง่ายกว่าเหรอ → ตอบ: งานวิจัยพบว่าความแม่นลดลงเมื่อ input ยาวขึ้น และทุกชิ้นที่ใส่มีต้นทุนกับความเสี่ยง ใส่ให้พอดีจึงดีกว่า
- ถาม (ท้าทาย): จำกัด context มากไป agent ก็ไม่มีประโยชน์ → ตอบ: จริง จึงต้องเริ่มจากงาน แล้วเปิดเท่าที่งานต้องใช้ ไม่ใช่ปิดทั้งหมดหรือเปิดทั้งหมด
- ถาม (เริ่มยังไง): เริ่มตรงไหน → ตอบ: ทำ context sheet 10 แถวให้ agent ที่ใช้อยู่ แล้วเริ่มจากแถว historical และ tool เพราะเสี่ยงที่สุด

## ทบทวนความจำ
ทบทวนวันที่ 1, 3, 7, 30 — ปิดคำตอบแล้วลองตอบเอง (คำถามชุดนี้ถูกคัดลอกไปที่ [[review]] ด้วย)
1. ถาม: คำถามเชิงกลยุทธ์เรื่อง context คืออะไร → ตอบ: ไม่ใช่ "agent เข้าถึงทุกอย่างได้ไหม" แต่คือ "context ไหนต้องจำกัดเพื่อปกป้องธุรกิจ"
2. ถาม: 10 แบบจัดเป็น 3 กลุ่มอะไร → ตอบ: รู้อะไร (static, dynamic, historical, task, external) · ทำอะไรได้ (tool) · อยู่ในกรอบอะไร (operational, organizational, compliance, economic)
3. ถาม: historical context ได้อะไรและเสี่ยงอะไร → ตอบ: ได้ personalization และความต่อเนื่อง เสี่ยงเรื่อง privacy และ drift
4. ถาม: context rot คืออะไร → ตอบ: ความแม่นของโมเดลลดลงเมื่อ input ยาวขึ้น ใส่ข้อมูลเพิ่มจึงอาจทำให้ผลแย่ลง
5. ถาม: context ไหนต้องหมดอายุเร็ว และทำไม → ตอบ: task context เพราะถ้าค้าง agent จะใช้สถานะงานเก่าตัดสินงานใหม่

## เชื่อมโยง
- [[2026-11-11-multi-agent-orchestration-vs-swarm]] — Context เป็นเรื่องแรกใน 5 เรื่องที่ต้องออกแบบเสมอ โน้ตนี้ขยายว่า context มีกี่แบบ
- [[2026-11-12-ai-governance-raci-who-owns-ai]] — "ใครเลือก context" ต้องอยู่ใน RACI: model owner เป็น A, DPO และ compliance เป็น C
- [[2026-11-11-redis-ten-use-cases]] — AI chat memory และ session บน Redis คือ historical และ dynamic context ที่ต้องมี TTL
- [[2026-11-11-integration-architecture-design-for-failure]] — tool และ external context พังได้ ต้องมี timeout, retry และ idempotency แบบ integration
- [[2026-11-11-medallion-gold-layer-use-case]] — external context ที่ agent ใช้ควรมาจาก Gold ที่รับรองแล้ว ไม่ใช่ข้อมูลดิบ
- **[[2026-11-12-context-ontology-semantic-layer]]:** ชั้นความหมาย (context, ontology, semantic layer) คือ external context ที่ agent ควรใช้
- **[[2026-11-12-modern-data-platform-meaning-layers]]:** โน้ตสรุปว่า external context ของ agent มาจากชั้นไหนของ data platform
- **[[2026-11-16-newsroom-multi-agent-architecture]]:** blackboard คือ context ร่วม; guardrail และ least privilege ของเครื่องมือ
- [[2026-11-16-claude-code-data-engineer]] — CLAUDE.md และ incident log คือ context ที่ coding agent ใช้จริงในงาน data
- [[2026-11-17-enterprise-context-fabric]] — ชนิดของบริบทที่ agent ต้องใช้ และหลัก "รู้เท่าที่จำเป็น" ตรงกับ minimum sufficient context
- [[2026-11-17-traditional-vs-agentic-development]] — knowledge layer และ memory ในภาพคือ context แบบ "รู้" ส่วน guardrails คือ "รั้ว"
- [[2026-11-17-eaga-constitutional-governance-architecture]] — context governance domain คือการคุม context แบบ "รู้" ให้สดและเชื่อถือได้
- [[2026-11-17-enterprise-ai-orchestration-engine]] — context orchestration ในภาพคือการเลือก context แบบ "รู้" ทุกชิ้นมีราคาเป็น token
- [[2026-11-17-enterprise-ai-data-leak-points]] — ทุกชิ้นที่ใส่เข้า context คือสิ่งที่อาจรั่วออกทางคำตอบ
- [[2026-11-17-ai-agent-end-to-end-loop]] — ขั้น 1 ของภาพนี้คือการเลือก context 10 แบบในโน้ตนั้น
- [[2026-11-17-visualizing-rag-pipeline]] — retrieved docs คือ context แบบ "รู้" ที่มีราคาเป็น token
- [[2026-11-18-claude-ai-operating-system]] — ME.md, Projects, Skills คือบริบทคนละชนิด (ตัวตน ความรู้ วิธีทำ)
- [[2026-11-20-ai-agent-cost-context-engineering]] — ชนิดของบริบท agent ที่ต้องเลือกส่งต่อขั้น
- [[2026-12-02-agentic-memory-short-long-term]] — ประเภทของ context และ context rot
- [[2026-12-03-systematic-ai-backend-solo-work]] — HOW-TO-WORK, DECISIONS, HANDOFF ตรงกับประเภทบริบทที่ agent ต้องได้
- [[2026-12-03-second-brain-para-code-ai-era]] — DECISIONS และ HOW-TO-WORK คือบริบทประเภทกติกาและประวัติ
- [[2026-12-04-context-engineering-one-page]] — แยกชนิด context ที่ agent ใช้ ภาพนี้จัดเป็นหกช่องในหน้าต่างเดียว
- [[2026-12-08-where-agent-memory-lives]] — ชนิดของ context ที่ใส่ในแต่ละรอบ

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->
## ภาคผนวก
### ข้อความจากภาพ
**แหล่งภาพ:** Deviyoti Seal, AI Enthusiast (ป้ายชื่อกลางภาพ)

**ศูนย์กลาง:** TYPES OF CONTEXTS FOR AI AGENTS (ภาพหุ่นยนต์ และโซ่ที่ผูกจากวงกลางออกไป)

ภาพแบ่งพื้นที่เป็น 10 ส่วนรอบวงกลาง ไล่ตามเลข:
1. **Static Context** — System instructions · Policies, constraints, guardrails · Role definition → (เขียว) Stable, predictable behavior · Low flexibility
2. **Dynamic Context** — Real-time user input · Session state · Environment signals → (ฟ้า) High relevance · Higher cost & latency
3. **Historical Context** — Past interactions · Long-term memory · Behavioral patterns → (ชมพู) Personalization and continuity · Privacy & drift risk
4. **Task Context** — Current goal · Subtasks & dependencies · Execution state → (ฟ้า) Focused reasoning · Must expire quickly
5. **Operational Context** — Business rules · Budgets and limits · SLAs and approvals → (ชมพู) Aligns agents with ROI · Reduces autonomy
6. **Tool Context** — Available tools · API schemas · Tool usage history → (ฟ้า) Enables real-world action · Tool failure risk
7. **External Context** — Live data sources · Databases · Third-party APIs → (เขียว) Grounded responses · Reliability dependency
8. **Organizational Context** — Team structure · Ownership boundaries · Escalation paths → (ชมพู) Safer enterprise deployment · Adds decision friction
9. **Compliance Context** — Legal constraints · Data residency rules · Audit requirements → (เขียว) Risk mitigation · Slower execution
10. **Economic Context** — Cost per action · Token budgets · ROI thresholds → (ฟ้า) Sustainable scaling · Limits reasoning depth

**การจัดกลุ่มในภาพ:**
| สี | ใช้กับ | ความหมาย |
|---|---|---|
| หัวข้อเขียว / น้ำเงิน / แดง | สลับกันรอบวง | แยกช่องให้อ่านง่าย ไม่ได้บอกกลุ่ม (อนุมาน) |
| กล่องผลเขียว / ฟ้า / ชมพู | ข้อดีและราคาของแต่ละแบบ | ชมพูมักอยู่กับแบบที่เสี่ยงหรือลดความเป็นอิสระ (อนุมาน) |
| โซ่ | เชื่อมวงกลางกับ Task Context | สื่อว่า context ผูก agent ไว้ (อนุมาน) |

### โครงสร้างภาพ
- **ประเภทโครง:** วงล้อ 10 ช่องรอบแนวคิดกลาง
- **ความสัมพันธ์:** ทุกช่องเท่ากัน ไม่มีลำดับหรือเหตุผล แต่ทุกช่องมีโครงเดียวกัน (มีอะไร → ได้/เสีย)
- **ลำดับการอ่าน:** ตามเลข 1→10 วนรอบ
- **ข้อความสำคัญ:** ไม่มีข้อสรุปในภาพ ข้อสรุปอยู่ในโพสต์ ("Which context must be constrained")

**สิ่งที่ภาพเพิ่มจากข้อความ:** ภาพเพิ่มอีก 5 แบบที่โพสต์ไม่มี (task, tool, organizational, compliance, economic) พร้อมข้อดีและราคาของแต่ละแบบ ส่วนโพสต์เพิ่มคำถามเชิงกลยุทธ์ และบอกว่าการออกแบบ context คือการตัดสินใจขององค์กร

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| agent ส่วนใหญ่พังเพราะ context ไม่ใช่โมเดล | ⚠️ ความเห็นของผู้โพสต์ ไม่มีข้อมูลรองรับ | — |
| context ที่ยาวขึ้นทำให้ความแม่นของโมเดลลดลง (context rot) | ✅ ยืนยัน — Chroma ทดสอบ 18 โมเดล (ก.ค. 2025) พบความแม่นลดลงไม่สม่ำเสมอเมื่อ input ยาวขึ้น | ต้นทาง: [Chroma Research — Context Rot](https://research.trychroma.com/context-rot) |
| แนวคิด context engineering: เลือกชิ้นข้อมูลที่ให้สัญญาณสูงที่สุดในจำนวนน้อยที่สุด, just-in-time retrieval, compaction | ✅ ยืนยัน — บทความ Anthropic (ก.ย. 2025) | ต้นทาง: [Anthropic — Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) (อ่านผ่านข้อความบางส่วนและแหล่งรอง) |
| (บริบทไทย) แนวทาง AI ของ ธปท. ให้ลูกค้ารู้ว่าคุยกับ AI | ✅ ยืนยันจากแหล่งรอง (ดูโน้ต [[2026-11-12-ai-governance-raci-who-owns-ai]]) | แหล่งรอง: [Tilleke & Gibbins](https://www.tilleke.com/insights/thailand-issues-ai-risk-management-guidelines-for-financial-service-providers/) |

### แหล่งอ้างอิง
- Deviyoti Seal, "Types of Contexts for AI Agents" — infographic (ไม่ทราบวันที่) + โพสต์ LinkedIn (ผู้โพสต์ไม่ระบุในข้อความที่วาง)
- Chroma, Context Rot: How Increasing Input Tokens Impacts LLM Performance (ก.ค. 2025)
- Anthropic, Effective context engineering for AI agents (ก.ย. 2025)
