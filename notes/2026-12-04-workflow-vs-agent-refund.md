---
title: Workflow หรือ Agent — คำขอคืนเงินใบเดียว สร้างได้สองแบบ
source: Workflow vs Agent (ภาพ) + AI Agents vs Workflows: When Should You Use Which? (โพสต์) — ผู้เขียนไม่ระบุ — อ้างการแบ่งจาก Anthropic "Building effective agents"
source_date: unknown
captured: 2026-12-04
type: infographic
tags: [#agentic-AI, #workflow, #AI-governance, #human-in-the-loop]
related: [[2026-12-01-assess-before-building-ai-agent]], [[2026-12-03-agent-policy-decision-point]], [[2026-12-04-ba-60-questions-by-stage]], [[2026-12-04-six-agent-design-patterns]], [[2026-12-09-agent-durability-eleven-concepts]], [[2026-12-09-one-architecture-every-ai-agent]]
---

# Workflow หรือ Agent — คำขอคืนเงินใบเดียว สร้างได้สองแบบ

**Infographic:** [2026-12-04-workflow-vs-agent-infographic.html](../assets/2026-12-04-workflow-vs-agent-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-04-workflow-vs-agent-infographic.html)

**Replica:** [2026-12-04-workflow-vs-agent-replica.html](../assets/2026-12-04-workflow-vs-agent-replica.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-04-workflow-vs-agent-replica.html)

> **คำถามที่เรื่องนี้ตอบ:** งานไหนควรให้ AI agent คิดเองว่าจะทำอะไรต่อ และงานไหนเขียนเป็นขั้นตอนตายตัวก็พอ

## เข้าใจใน 2 นาที
ร้านขายอุปกรณ์ไอทีออนไลน์ได้ข้อความจากลูกค้า "หูฟังมาถึงแล้วแตก ขอเงินคืน 1,590 บาท" ทีมหนึ่งเขียนระบบให้ดึงคำสั่งซื้อ ตรวจว่าซื้อไม่เกิน 30 วันและยอดไม่เกินเพดาน ถ้าไม่ผ่านส่งให้คน อีกทีมให้ AI ดูประวัติการส่ง เปิดดูรูปที่ลูกค้าแนบ อ่านนโยบาย แล้วตัดสินเองว่าจะถามลูกค้าเพิ่มหรือไปขั้นไหนต่อ (ตัวอย่างสมมติ)

แก่นคือ **ใครเป็นคนเลือกขั้นถัดไป** ถ้าโค้ดกำหนดทางไว้หมด นั่นคือ workflow (ขั้นตอนตายตัว ทุกรอบเดินทางเดียวกัน) ถ้า LLM เลือกเครื่องมือถัดไปจากสิ่งที่เพิ่งเจอ นั่นคือ agent เหมือนพนักงานที่ทำตามคู่มือทุกบรรทัด กับพนักงานที่ได้เป้าหมายแล้วหาทางเอง แต่ทั้งสองคนไม่มีสิทธิ์กดโอนเงินเอง

### 3 เรื่องที่ต้องจำ
1. **Workflow: วาดทุกทางแยกได้ก็ใช้ workflow** — ผลซ้ำได้ ตรวจสอบง่าย ถูกกว่า และเร็วกว่า · *ในฉากของเรา:* เกณฑ์ 30 วันและเพดานยอดเป็นกฎชัด เขียนเป็นเงื่อนไขได้เลย
2. **Agent: ใช้เมื่อขั้นถัดไปขึ้นกับสิ่งที่เจอ** — เหมาะกับงานที่ทางแยกเยอะเกินเขียนเอง และถ้าเดินผิดก็ย้อนได้ถูก · *ในฉากของเรา:* รูปแตกจริงไหม ส่งถึงเมื่อไร ต้องถามอะไรลูกค้าเพิ่ม เป็นงานตีความ
3. **ขั้นที่ขยับเงิน ใช้โค้ดตายตัวและคนอนุมัติเสมอ** — เงินที่โอนไปแล้วเรียกคืนยาก ทั้งสองแบบจึงจบที่ฟังก์ชันจ่ายเงินตัวเดียวกัน · *ในฉากของเรา:* agent เสนอว่า "คืนได้" แต่หัวหน้าทีมบริการเป็นคนกดยืนยัน

**คำช่วยจำ:** วาดได้ใช้ workflow · ต้องสำรวจใช้ agent · เงินผ่านโค้ดกับคน

### ระวัง
- ถ้า `switch()` (คำสั่งเลือกทางตามเงื่อนไข) แทนส่วนวางแผนของ agent ได้ แปลว่าสิ่งที่สร้างคือ workflow การใช้ agent จะเพิ่มแค่ค่าใช้จ่ายและความไม่แน่นอน
- "Hybrid" ในโพสต์ไม่ได้แปลว่าให้ agent ทำทุกอย่าง แต่ให้ AI จัดการส่วนที่ไม่แน่นอน ส่วนงานสำคัญคุมด้วยโค้ด

### เล่าต่อใน 1 นาที
> ไม่ใช่ทุกงาน AI ต้องเป็น agent ลองนึกถึงลูกค้าขอคืนเงินค่าหูฟังที่แตก เรื่องแรก ถ้ากฎชัด เช่น ภายใน 30 วันและยอดไม่เกินเพดาน เขียนเป็นขั้นตอนตายตัวก็พอ ถูกกว่าและตรวจง่ายกว่า เรื่องที่สอง ถ้าต้องดูรูป อ่านนโยบาย และตัดสินว่าจะถามอะไรต่อ ให้ agent ช่วยหาทาง เรื่องสุดท้าย ไม่ว่าจะแบบไหน ขั้นโอนเงินต้องเป็นโค้ดเดิมและมีคนกดยืนยัน ลองดูงานของคุณว่าวาดทุกทางแยกได้ไหม

### ทำพรุ่งนี้
ทีมที่กำลังออกแบบ agent ลองวาดทางแยกทั้งหมดบนกระดาษ ถ้าวาดครบ ให้เปลี่ยนเป็น workflow ก่อน

---

## เจาะลึก
### โครงของต้นฉบับ
ภาพ: Ticket → Workflow (parse → get order → ≤ 30 days? → ≤ $100? → ไม่ผ่านไป human queue; run 1–3 ทางเดียวกัน) → Agent (LLM วน think → act → observe เลือก orders · shipping · photo check · policy · ask customer) → ทั้งคู่จบที่ `refund_payment($49)` + HUMAN OK → กติกาเลือก + ประโยคทดสอบ `switch()` · โพสต์: A Workflow · B Agent · C Both Need Guardrails · D How to Choose (Workflow · Agent · Hybrid)

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| Workflow: ทางกำหนดในโค้ด | ใช้กับกฎที่เขียนลงนโยบายแล้ว ตรวจย้อนได้ทุกรอบ |
| Agent: LLM เลือกทางจากผลระหว่างทาง | ใช้กับงานตีความ ต้องมี log ทุกขั้นเพื่อดูย้อน **(อนุมาน)** |
| Both end here: money can't be un-sent | ขั้นที่ย้อนไม่ได้ต้องอยู่หลังด่านอนุมัติ ไม่ใช่เป็นเครื่องมือที่ agent เรียกเองได้ |
| Start with workflows, add autonomy where it creates measurable value | เพิ่มอิสระทีละจุด และต้องวัดได้ว่าคุ้ม |

### มุมวิพากษ์
- ตัวอย่างคืนเงินเป็นงานง่าย ในงานจริงหลายงานผสมกัน ต้องแยกเป็นขั้นย่อยแล้วเลือกทีละขั้น
- กติกา "ทำผิดแล้วย้อนได้ถูก" ฟังง่าย แต่ในงานลูกค้า ข้อความที่ส่งไปแล้วก็ย้อนไม่ได้เหมือนกัน **(ความเห็น)**
- ภาพไม่พูดถึงค่าใช้จ่ายและเวลาตอบของ agent ซึ่งมักเป็นเหตุผลหลักในการเลือก
- คนอนุมัติทุกรายการจะกลายเป็นคอขวด ควรตั้งเพดานให้รายการเล็กผ่านตามกฎ แล้วให้คนดูเฉพาะรายการเกิน

### นำไปใช้
- Product owner · ตัดสินว่าขั้นไหนเป็น workflow ขั้นไหนเป็น agent · วัดสัดส่วนเคสที่ต้องส่งคน (ต้องวัดก่อน)
- หัวหน้าทีมบริการ · อนุมัติการจ่ายเงิน · วัดเวลาจากคำขอถึงเงินคืน (ต้องวัดก่อน)
- Risk/Audit · ตรวจว่า agent ไม่มีเครื่องมือจ่ายเงินโดยตรง · วัดจำนวนรายการจ่ายที่ไม่มีผู้อนุมัติ (เป้า 0)

### คนฟังอาจถาม
- **"ต่างกันตรงไหน ทั้งคู่ใช้ AI"** — ต่างที่ใครเลือกขั้นถัดไป workflow ให้โค้ดเลือก agent ให้โมเดลเลือก
- **"agent ฉลาดกว่า ทำไมไม่ใช้ทุกงาน"** — agent แพงกว่า ช้ากว่า และอาจเดินคนละทางในแต่ละรอบ ซึ่ง auditor ไม่ชอบ ส่วนตัวเลขค่าใช้จ่ายในงานจริงยังไม่มีข้อมูลยืนยัน
- **"เริ่มยังไง"** — วาดทางแยกของงานนั้นก่อน ส่วนที่วาดได้ทำเป็น workflow ส่วนที่วาดไม่ได้ค่อยลอง agent

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Deterministic workflow | ขั้นตอนที่กำหนดในโค้ด ได้ผลเดิมทุกครั้ง | ทำตามคู่มือทุกบรรทัด | ตรวจสอบง่าย ต้นทุนคาดได้ | ตรวจ 30 วัน → ตรวจยอด → จ่ายหรือส่งคน | ใช้กับงานที่ทางแยกเยอะเกินจนโค้ดรก |
| Think-act-observe loop | วงที่ agent คิด ลงมือ แล้วดูผลก่อนเลือกขั้นต่อไป | ลองแล้วดูผล แล้วค่อยตัดสินใจต่อ | ทำงานที่ต้องสำรวจได้ | ดูรูปก่อน แล้วค่อยอ่านนโยบาย | ไม่มีเพดานจำนวนรอบ |
| Hybrid (workflow + agent) | AI จัดการส่วนไม่แน่นอน โค้ดคุมส่วนสำคัญ | AI ช่วยคิด ระบบเดิมลงมือ | ได้ความยืดหยุ่นโดยไม่เสียการควบคุม | agent ตัดสินว่าคืนได้ โค้ดจ่ายเงินหลังคนกด | ปล่อยให้ agent เรียกเครื่องมือจ่ายเงินเอง |
| switch() test | ทดสอบว่าคำสั่งเลือกทางธรรมดาแทนตัววางแผนได้ไหม | ถ้าแทนได้ ไม่ต้องใช้ agent | ตัดค่าใช้จ่ายที่ไม่จำเป็น | ทุกเคสแยกได้ด้วยวันกับยอด | ทดสอบกับเคสง่ายอย่างเดียว |

**คำที่มีอยู่แล้ว:** [[glossary#Human-in-the-loop / Approval gate]] — ในภาพนี้คนอนุมัติอยู่ที่ขั้นจ่ายเงินขั้นเดียว

## ทบทวนความจำ
1. อะไรแยก workflow ออกจาก agent → ใครเลือกขั้นถัดไป โค้ดหรือ LLM
2. เมื่อไรควรเลือก workflow → เมื่อวาดได้ทุกทางแยก ต้องการผลเดิม และ auditor ต้องการทางเดียว
3. เมื่อไรควรเลือก agent → เมื่อขั้นถัดไปขึ้นกับสิ่งที่เจอ ทางแยกเยอะ และทำผิดแล้วย้อนได้ถูก
4. ทำไมทั้งสองแบบต้องจบที่โค้ดตายตัวกับคนอนุมัติ → เพราะเงินที่โอนแล้วเรียกคืนยาก
5. กับดัก: ถ้า switch() แทนตัววางแผนได้ แปลว่าอะไร → สิ่งที่สร้างคือ workflow ไม่ต้องใช้ agent

## เชื่อมโยง
- [[2026-12-01-assess-before-building-ai-agent]] — ประเมินของเดิมก่อนสร้าง agent ภาพนี้ให้ข้อทดสอบง่าย ๆ ว่างานนั้นต้องเป็น agent จริงไหม
- [[2026-12-03-agent-policy-decision-point]] — ขั้นจ่ายเงินที่ต้องมีคนอนุมัติคือ REQUIRE APPROVAL ใน PDP
- [[2026-12-04-ba-60-questions-by-stage]] — BA ต้องถามว่ากฎคืนเงินเป็นกฎจริงหรือนิสัย และข้อยกเว้นใครอนุมัติ ก่อนเลือกแบบ
- [[2026-12-04-six-agent-design-patterns]] — เส้นแบ่ง workflow กับ agent แบบสองขั้ว ภาพนี้แตกช่วงกลางออกเป็นหกขั้น
- [[2026-12-09-agent-durability-eleven-concepts]] — ตัวอย่างคืนเงินเดียวกัน มุม workflow กับ agent
- [[2026-12-09-one-architecture-every-ai-agent]] — คำถามท้ายโพสต์ agent กับ workflow ด้วยตัวอย่างคืนเงิน

## ภาคผนวก
### โครงสร้างภาพ
พื้นขาวลายจุด หัว "Workflow vs Agent" สีน้ำเงินกับฟ้า ห้าแถวมีเลขในวงกลม: ticket → เส้นทาง workflow สีน้ำเงินพร้อมเพชรตัดสินและ human queue สีแดงประ → agent ชิปกลางมีเครื่องมือห้าตัวล้อมและกล่อง log → กล่องจ่ายเงินกับตรา HUMAN OK → สองคอลัมน์กติกาเลือก + แถบทดสอบ switch()

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| Anthropic แยก workflow (ทางกำหนดในโค้ด) กับ agent (LLM กำหนดกระบวนการและเครื่องมือเอง) | ✅ ยืนยัน (หน้าแรกจากผลค้น + สรุปรอง) | บทความบริษัท [Anthropic](https://www.anthropic.com/engineering/building-effective-agents) · บล็อก [AIhero](https://www.aihero.dev/building-effective-agents) |
| Anthropic แนะนำเริ่มจากทางที่ง่ายที่สุด เพิ่มความซับซ้อนเมื่อจำเป็น | ✅ ยืนยัน (สำเนาบทความ) | [Simon Willison](https://simonwillison.net/2024/Dec/20/building-effective-agents) · [Anthropic](https://www.anthropic.com/engineering/building-effective-agents) |
| ประโยค switch() และกติกาเลือก | ⚠️ ความเห็นของผู้เขียนภาพ ไม่ได้มาจาก Anthropic ตรง ๆ | ภาพต้นฉบับ |
| ticket #A-311 และยอด $49 | ข้อมูลสมมติ (ภาพเขียนว่า Made-up tickets) | ภาพต้นฉบับ |

### แหล่งอ้างอิง
- ภาพ "Workflow vs Agent" และโพสต์ "AI Agents vs Workflows: When Should You Use Which?" ผู้ใช้ส่งมา ผู้เขียนไม่ระบุ
- Anthropic, "Building effective agents" (ธ.ค. 2024) https://www.anthropic.com/engineering/building-effective-agents

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว:**
- Title: Workflow vs Agent · Same refund ticket, two builds, one shared last step
- 1: TICKET #A-311 · refund · "Headphones arrived broken. I want my $49 back." · Same ticket goes to two different builds
- 2 WORKFLOW · steps fixed in code · same path every run: parse → get order → ≤ 30 days? (yes) → ≤ $100? (yes) · no → human queue · run 1 · run 2 · run 3 ✓
- 3 AGENT · the LLM picks the next step · path changes per ticket: orders · shipping · photo check · policy · ask customer · LLM · think → act → observe · run 1 · #A-311 (photo attached): 1. get_order → delivered Nov 2 · 2. check_photo → cracked case · 3. read_policy → refundable
- 4 BOTH END HERE · money can't be un-sent: fixed code + a human OK · refund_payment($49) · same code for both · HUMAN OK ✓ · support lead
- 5 Pick a WORKFLOW when: you can draw every branch · same input should give same steps · auditors need one fixed path · Pick an AGENT when: the next step depends on what it finds · too many branches to code by hand · a wrong step is cheap to undo
- Footer: Made-up tickets. Workflow vs agent split as in Anthropic, "Building effective agents".

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `Not every AI application needs an agent` — แปล: ไม่ใช่ทุกแอป AI ต้องมี agent
2. `The execution path is defined in code` — แปล: ทางทำงานกำหนดในโค้ด
3. `The LLM determines the execution path based on intermediate results` — แปล: LLM เลือกทางจากผลระหว่างทาง
4. `Hybrid: When AI handles uncertainty and deterministic code controls critical actions` — แปล: AI จัดการส่วนไม่แน่นอน โค้ดคุมส่วนสำคัญ
5. `Add autonomy only where it creates measurable value` — แปล: เพิ่มอิสระเฉพาะที่วัดได้ว่าคุ้ม

**อ้างตรง:** "If a switch() could replace the planner, you built a workflow."
**อ้างอิง:** ผู้เขียนไม่ระบุ · Workflow vs Agent / AI Agents vs Workflows · โพสต์ LinkedIn (ไม่มีลิงก์) · วันที่ไม่ระบุ
