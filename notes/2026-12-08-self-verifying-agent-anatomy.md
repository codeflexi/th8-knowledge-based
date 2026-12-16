---
title: กายวิภาค agent ที่ตรวจงานตัวเอง — เครื่องมือตัดสิน โมเดลซ่อม คนชี้ขาด
source: Anatomy of a self-verifying agent — ผู้เขียนไม่ระบุ — LinkedIn post + diagram (LangGraph · LangChain · MCP · Langfuse)
source_date: unknown
captured: 2026-12-08
type: infographic
tags: [#agentic-AI, #evals, #human-in-the-loop, #LangGraph]
related: [[2026-12-08-nine-ways-grade-ai-agent]], [[2026-12-04-six-agent-design-patterns]], [[2026-12-08-agentic-loop-architecture-nine-parts]], [[2026-12-08-ai-security-eight-checkpoints]], [[2026-12-08-agents-and-skills-desk-shelf]], [[2026-12-13-eval-engineering-101]], [[2026-12-16-agentic-ai-workflow-verified-result]]
---

# กายวิภาค agent ที่ตรวจงานตัวเอง — เครื่องมือตัดสิน โมเดลซ่อม คนชี้ขาด

**Replica TH8 theme:** [2026-12-08-self-verifying-agent-anatomy-th8.html](../assets/2026-12-08-self-verifying-agent-anatomy-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-08-self-verifying-agent-anatomy-th8.html)

> **คำถามที่เรื่องนี้ตอบ:** จะให้ agent เขียนโค้ดเองได้อย่างไร โดยไม่ต้องเชื่อคำว่า "เสร็จแล้ว" ของมัน

## เข้าใจใน 2 นาที
ทีมพัฒนาระบบของธนาคารให้ agent เขียนฟังก์ชันคำนวณค่าธรรมเนียมโอนเงินตามสเปก agent ส่งงานพร้อมเทสต์ที่ผ่านหมด แต่เทสต์เขียนโดยตัวมันเองหลังเห็นโค้ด จึงผ่านแม้สูตรผิด พอไปเทียบกับตัวอย่างจากฝ่ายปฏิบัติการ ตัวเลขไม่ตรงสามเคส (ตัวอย่างสมมติ)

แก่นคือห้ามให้โมเดลตรวจการบ้านตัวเอง ให้เครื่องมือจริงเป็นกรรมการ ให้โมเดลแค่ซ่อม และให้คนชี้ขาดเมื่อซ่อมแล้วยังไม่ลงตัว เหมือนโรงงานที่คนงานประกอบชิ้นงาน แต่เครื่องวัดเป็นคนบอกว่าผ่านไหม และหัวหน้าเข้ามาเมื่อเครื่องวัดกับคนงานเถียงกันไม่จบ

### 3 เรื่องที่ต้องจำ
1. **แยกคนเขียนเทสต์ออกจากคนเขียนโค้ด** — ก่อนเขียนอะไร ต้องคัดสัญญา (contract: สเปกแบบมีโครง ทุกช่องอ้างข้อความต้นทาง) แล้วคนเขียนเทสต์เห็นแค่สเปก ไม่เห็นโค้ด · *ในฉากของเรา:* เทสต์ค่าธรรมเนียมเขียนจากตารางค่าธรรมเนียมของธนาคาร ไม่ใช่จากโค้ดที่ agent เพิ่งเขียน
2. **เครื่องมือจริงตัดสิน แล้วค่อยแยกว่าใครผิด** — ประตูตรวจสี่ด่าน (interface, static analysis, รันเทียบผลอ้างอิง, build) เรียกผ่าน MCP ถ้าไม่ผ่าน ขั้น triage ใช้กฎก่อน และถ้าต้องวิเคราะห์ ให้โทษโค้ดหรือเทสต์ทีละอย่าง · *ในฉากของเรา:* ผลไม่ตรงสามเคส triage ดูว่าสูตรผิด (ซ่อมโค้ด) หรือเทสต์อ่านสเปกผิด (ซ่อมเทสต์)
3. **รู้ว่าเมื่อไรต้องหยุด** — มีงบ (จำนวนรอบ token เวลา) และถ้าโทษกลับไปกลับมาสองครั้ง ให้ส่งคน ก่อนปล่อยงานคนอนุมัติ และมีรายงานทุกการซ่อม · *ในฉากของเรา:* ถ้า agent สลับโทษโค้ดกับเทสต์ แปลว่าสเปกกำกวม ต้องให้ฝ่ายปฏิบัติการตอบ

**คำช่วยจำ:** แยกคนเขียน · เครื่องมือตัดสิน · มีทางออกไปหาคน

### ระวัง
- ตัวเลขในภาพ (ไม่เกิน 3 tool call, 2 blame flips, 20 tasks) เป็นค่าที่ผู้เขียนตั้งในงานของตัวเอง ไม่ใช่มาตรฐาน

### เล่าต่อใน 1 นาที
> ถ้าให้ agent เขียนทั้งโค้ดและเทสต์เอง เทสต์จะผ่านเสมอ เพราะมันเขียนตามโค้ดที่ตัวเองทำ แบบที่ดีกว่าคือแยกคนเขียนเทสต์ออกไป ให้เห็นแค่สเปก แล้วให้เครื่องมือจริงเป็นกรรมการ ถ้าไม่ผ่าน ให้ระบบแยกว่าโค้ดผิดหรือเทสต์ผิด ซ่อมทีละอย่าง และถ้าเถียงกันเองสองรอบ หรืองบหมด ให้ส่งคน คำว่า "ต้องให้คนดู" เป็นคำตอบที่ดีกว่าคำตอบผิดแบบมั่นใจ

### ทำพรุ่งนี้
หัวหน้าทีมพัฒนาเลือกงาน agent หนึ่งงาน แล้วเขียนให้ชัดว่า กรรมการคือเครื่องมืออะไร และงบเท่าไรถึงส่งคน

---

## เจาะลึก
### โครงของต้นฉบับ
Task description → Input guard → Contract extraction → Memory recall (MCP) → Test writer → Implementation writer → GATES (4 ด่าน) → all pass → Human approval → Report · ถ้า fail → Triage → repair the code / repair the tests (วนกลับ) · budget spent or 2 blame flips → Stop and escalate to a human · รอบนอก: Observability · Model layer · Evals · สีบอกชนิด: model step / deterministic code / tool via MCP / human

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| Memory recall ให้บทเรียน ไม่ให้คำตอบเก่า | กันการลอกคำตอบเดิมที่อาจผิดบริบท (อนุมาน) |
| implementation writer ได้ "สิ่งที่ด่านล่าสุดรายงาน" | ซ่อมจากหลักฐาน ไม่ใช่เดาใหม่ทั้งหมด (เรียบเรียง) |
| agent ส่วนใหญ่ควรเป็น workflow | ความอิสระมีเป็นช่องเล็ก ๆ ที่มีเพดาน (เรียบเรียง) |
| เมื่อคะแนนตก สงสัย harness ก่อน | ระบบทดสอบพังบ่อยกว่าโมเดล (ความเห็นผู้เขียน) |

### มุมวิพากษ์
- เหมาะกับงานโค้ดที่มีผลอ้างอิงและเครื่องมือตรวจได้ งานที่ไม่มี "คำตอบที่ถูก" เช่นเขียนจดหมาย ใช้แบบนี้ตรง ๆ ไม่ได้
- ต้องมี reference implementation หรือผลอ้างอิงก่อน ซึ่งองค์กรส่วนใหญ่ไม่มี
- ไม่บอกผลตัวเลขจาก eval ยี่สิบงาน (ดีกว่า one-shot เท่าไร)
- ผู้เขียนไม่ระบุในข้อความที่วางมา

### นำไปใช้
- หัวหน้าทีมพัฒนา · กำหนดกรรมการและงบส่งคน · วัดอัตรา escalation และงานที่ผ่านโดยไม่ต้องแก้ (ต้องวัดก่อน)
- QA · เขียนชุด eval ที่มีเวอร์ชันฝังบั๊ก · วัดว่า agent จับบั๊กที่ฝังได้กี่เปอร์เซ็นต์ (ต้องวัดก่อน)
- ฝ่ายความเสี่ยง · อนุมัติก่อนปล่อยโค้ดที่แตะเงิน · วัดเวลารออนุมัติ (ต้องวัดก่อน)

### คนฟังอาจถาม
- **ทำไมโทษได้ทีละฝั่ง?** — ถ้าแก้ทั้งโค้ดและเทสต์พร้อมกัน จะผ่านแบบผิดทั้งคู่ได้
- **blame flip คืออะไร?** — triage โทษโค้ด แล้วรอบถัดไปโทษเทสต์ สลับไปมา สัญญาณว่าสเปกไม่ชัด
- **ทำไมต้องคนอนุมัติ ถ้าผ่านทุกด่านแล้ว?** — ด่านตรวจได้แค่สิ่งที่เขียนไว้ คนดูว่าตรงเจตนาธุรกิจ

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Contract extraction | คัดสเปกแบบมีโครง ทุกช่องอ้างข้อความต้นทาง | ทำสัญญางานก่อนลงมือ | ลดการเข้าใจผิดสเปก | ตารางค่าธรรมเนียมแปลงเป็น schema | ปล่อยให้โมเดลเติมช่องเอง |
| Gate | ด่านตรวจด้วยเครื่องมือจริง ผ่าน/ไม่ผ่าน | เครื่องวัดในสายพาน | คุณภาพที่ตรวจซ้ำได้ | static analysis, build check | ให้โมเดลประเมินแทนเครื่องมือ |
| Triage | ขั้นแยกว่าใครผิดก่อนซ่อม | หมอคัดกรอง | ลดรอบซ่อมที่เปล่าประโยชน์ | กฎก่อน แล้วค่อย ReAct ไม่เกินสามครั้ง | ซ่อมทุกอย่างพร้อมกัน |
| Blame flip | การโทษสลับไปมาระหว่างโค้ดกับเทสต์ | เถียงกันไม่จบ | สัญญาณส่งคน | โค้ดผิด → เทสต์ผิด → โค้ดผิด | วนไม่รู้จบจนเปลืองงบ |
| Escalation | ส่งงานให้คนเมื่อเกินงบหรือไม่ลงตัว | เรียกหัวหน้า | ลดคำตอบผิดแบบมั่นใจ | งบ tries/tokens/time หมด | มองว่าเป็นความล้มเหลว |
| Planted-bug variant | เวอร์ชันงานที่ฝังบั๊กไว้เพื่อทดสอบตัวตรวจ | ข้อสอบหลอก | พิสูจน์ว่ากรรมการจับได้จริง | ฝังสูตรผิดหนึ่งบรรทัด | ฝังบั๊กง่ายเกินจริง |

**คำที่มีอยู่แล้ว:** [[glossary#Human-in-the-loop / Approval gate]] — ใช้ interrupt ของ LangGraph · [[glossary#Evaluator-optimizer]] — แบบนี้คือ evaluator-optimizer ที่กรรมการเป็นเครื่องมือ · [[glossary#Input guardrail]] — ขั้น Input guard

## ทบทวนความจำ
1. คำขวัญของภาพคืออะไร → เครื่องมือตัดสิน โมเดลซ่อม คนชี้ขาดเมื่อเห็นไม่ตรงกัน
2. คนเขียนเทสต์เห็นอะไรบ้าง → เห็นแค่สเปก ไม่เห็นโค้ด
3. Triage ทำอะไรก่อนเรียกโมเดล → ใช้กฎก่อน ความล้มเหลวส่วนใหญ่ไม่ต้องเรียกโมเดล
4. เมื่อไรต้องส่งคน → งบหมด (tries, tokens, time) หรือโทษสลับสองครั้ง
5. กับดัก: ผ่านทุกด่านแล้วปล่อยได้เลยไหม → ไม่ได้ ต้องให้คนอนุมัติก่อน

## เชื่อมโยง
- [[2026-12-08-nine-ways-grade-ai-agent]] — เก้าวิธีให้คะแนนคือชุด eval ที่ใช้วัดแบบนี้
- [[2026-12-04-six-agent-design-patterns]] — นี่คือ evaluator-optimizer ที่ให้ code คุมเส้นทาง
- [[2026-12-08-agentic-loop-architecture-nine-parts]] — ตัวตรวจภายนอกตัดสินว่าจบ เหมือนกัน
- [[2026-12-08-ai-security-eight-checkpoints]] — Input guard คือด่านก่อนโมเดลในเรื่องนั้น
- [[2026-12-08-agents-and-skills-desk-shelf]] — กรณี "ต้องการคนตรวจที่ไม่ได้ทำเอง" คือ verifier แยกจากผู้ทำในโน้ตนั้น
- [[2026-12-13-eval-engineering-101]] — agent ที่ตรวจงานตัวเอง
- [[2026-12-16-agentic-ai-workflow-verified-result]] — เติมส่วนที่ภาพไม่บอก: หยุดเมื่อไร ส่งคนเมื่อไร

## ภาคผนวก
### โครงสร้างภาพ
คอลัมน์ซ้ายเก้ากล่องเรียงลงพร้อมลูกศร กรอบประประสีเขียว "GATES" สี่กล่อง · ขวา: Triage (ม่วง) รับเส้น fail และส่งเส้นวนกลับสองเส้นไป Test writer และ Implementation writer · Stop and escalate (แดง) ใต้ Triage · แถบล่าง Around every run สามกล่อง และคำอธิบายสี

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| LangGraph พักกราฟด้วย interrupt บันทึกสถานะ และทำต่อเมื่อส่ง `Command(resume=…)` | ✅ ยืนยัน | เอกสารทางการ: [LangGraph interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts) |
| Langfuse: trace ต่อ run, span ต่อ node, บันทึกผลตรวจเป็น score | ⚠️ ยังไม่ได้ตรวจในรอบนี้ | — |
| ตัวเลข 3 tool calls · 2 blame flips · 20 tasks | ⚠️ ค่าที่ผู้เขียนตั้งเอง ตรวจไม่ได้ | — |

### แหล่งอ้างอิง
- "Anatomy of a self-verifying agent" (LinkedIn, ผู้เขียนไม่ระบุในข้อความที่วางมา)
- LangGraph docs — Interrupts

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว:**
- Title: Anatomy of a self-verifying agent · Tools judge. The model repairs. A human decides when they disagree.
- Task description — untrusted input · Input guard — prompt-injection filter · PII redaction, before any model call · Contract extraction — typed schema; every field must quote the source · Memory recall (MCP) — lessons from earlier runs, never earlier answers · Test writer — reads the spec only, never the code it will test · Implementation writer — spec + memory + exactly what the last check reported
- GATES · REAL TOOLS, CALLED THROUGH AN MCP SERVER: Interface check: matches the contract · Static analysis · Execute and compare with the reference · Build check
- all pass → Human approval — the graph pauses (interrupt) and resumes on a yes → Report — result, every repair and why, tokens used
- fail → Triage: who is wrong? — Rules first: most failures need no model call. On a mismatch: ReAct diagnosis with at most 3 read-only tool calls, then blame the code or the tests, never both at once. · repair the tests · repair the code
- budget spent or 2 blame flips → Stop and escalate to a human — budget: tries · tokens · time · blame flips
- AROUND EVERY RUN: Observability — Langfuse: one trace per run, a span per node, checks as scores, PII masked before export · Model layer — LangChain: one interface over cloud and local models; temperature 0, prompt-keyed cache, token budget · Evals — 20 tasks, agent vs one-shot baseline, a planted-bug variant per task, ablations before any rollback
- Legend: model step · deterministic code · tool via MCP · human — LangGraph · LangChain · MCP · Langfuse

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `Never let the model grade its own homework` — แปล: อย่าให้โมเดลตรวจการบ้านตัวเอง
2. `When scores drop, suspect your harness first` — แปล: คะแนนตก สงสัยระบบทดสอบก่อน
3. `"I need a human" is a valid output` — แปล: "ต้องให้คนดู" เป็นคำตอบที่ใช้ได้
4. `small, capped pockets of autonomy` — แปล: ความอิสระเป็นช่องเล็กที่มีเพดาน
5. `A clean escalation beats a confident wrong answer` — แปล: ส่งคนอย่างเรียบร้อย ดีกว่าตอบผิดอย่างมั่นใจ

**อ้างตรง:** "Agents aren't magic. They're loops with judges, budgets and an exit."
**อ้างอิง:** ผู้เขียนไม่ระบุ · Anatomy of a self-verifying agent · LinkedIn · วันที่ไม่ระบุ
