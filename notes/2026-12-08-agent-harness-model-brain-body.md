---
title: Agent harness คืออะไร — โมเดลคือสมอง harness คือร่างกาย
source: "What is Actually an Agent Harness?" — Prasad Rao (@kprasadrao) (ภาพ + โพสต์ LinkedIn ที่ผู้ใช้วาง)
source_date: unknown (เห็น 2026-12-08)
captured: 2026-12-08
type: infographic
tags: [#agent-harness, #agentic-AI, #AI-coding]
related: [[2026-11-23-nine-ai-concepts-before-buying]], [[2026-12-02-agent-evolution-mcp-api-identity]], [[2026-12-02-agentic-memory-short-long-term]], [[2026-12-08-agentic-loop-architecture-nine-parts]], [[2026-12-08-where-agent-memory-lives]], [[2026-12-08-anatomy-of-an-ai-agent]], [[2026-12-09-agent-durability-eleven-concepts]], [[2026-12-13-ai-architectural-obsolescence-caer]], [[2026-12-13-nine-agentic-concepts-leaders]], [[2026-12-15-agent-harness-twelve-terms]]
---

# Agent harness คืออะไร — โมเดลคือสมอง harness คือร่างกาย

**Infographic:** [2026-12-08-agent-harness-model-brain-body-infographic.html](../assets/2026-12-08-agent-harness-model-brain-body-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-08-agent-harness-model-brain-body-infographic.html)

**Infographic:** [2026-12-08-agent-harness-model-brain-body-replica.html](../assets/2026-12-08-agent-harness-model-brain-body-replica.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-08-agent-harness-model-brain-body-replica.html)

**Replica TH8 theme:** [2026-12-08-agent-harness-model-brain-body-th8.html](../assets/2026-12-08-agent-harness-model-brain-body-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-08-agent-harness-model-brain-body-th8.html)

> **คำถามที่เรื่องนี้ตอบ:** ใช้ ChatGPT ช่วยเขียนโค้ดอยู่แล้ว ทำไมยังต้องมี "agent" และมันต่างกันตรงไหน

## เข้าใจใน 2 นาที
นักพัฒนาในธนาคารมี test ที่พังอยู่หนึ่งตัว แบบแรกเขาถามโมเดลผ่านหน้าแชท ได้โค้ดมา คัดลอกไปวางใน IDE รัน test ยังพัง คัดลอก error กลับไปวางในแชท วนแบบนี้หกรอบ แบบที่สองเขาสั่งเครื่องมืออย่าง Claude Code ว่า "แก้ test ที่พัง" มันอ่าน repo แก้ไฟล์ รัน test ดูผล แล้วแก้ต่อเองจนผ่าน ระหว่างทางขออนุญาตก่อนรันคำสั่งที่ไม่เคยรัน (ตัวอย่างสมมติ)

แก่นคือโมเดลทำนายข้อความ หน้าแชทแสดงข้อความ ส่วน harness (ชั้นที่ห่อโมเดลไว้ ให้มีเครื่องมือ ความจำ กติกา และวงทำงาน) ทำให้มันลงมือได้ ในแบบแรก คนคือวงทำงานเอง ต้องคัดลอก รัน และวางทุกขั้น เหมือนพ่อครัวเก่งที่ไม่มีครัว: harness คือครัว มีด เตา ใบสั่งอาหาร และกติกาความปลอดภัย

### 3 เรื่องที่ต้องจำ
1. **สองอย่างที่ยังไม่ใช่ harness** — โมเดลเปล่าวนแค่ทำนายคำถัดไป ไม่มีความจำ ไฟล์ shell หรือ API · หน้าแชทเป็นแค่หน้าจอ คนต้องคัดลอก รัน และวางเองทุกขั้น "you are the loop" · *ในฉากของเรา:* แบบแรกคือหน้าแชท ตัวนักพัฒนาเป็นวง
2. **ข้างในมีหกส่วน รอบวง Think → Act → Observe** — Context (system prompt, memory, compaction) · Tools (Bash, Edit, Web, MCP servers) · วงทำงานจนเสร็จหรือถึงเงื่อนไขหยุด · Permissions (Allow, Ask, Deny, Sandbox) · Sub-agents (แบ่งงาน ทำขนาน แยก context) · Environment (repo, shell, browser, API) · *ในฉากของเรา:* แบบที่สองรัน test เองแล้วดูผล
3. **สิทธิ์คือส่วนที่องค์กรต้องตัดสิน** — Allow ทำได้เลย · Ask ถามก่อน · Deny ห้าม · Sandbox ทำในพื้นที่ปิด ทำให้ใช้ harness ในงานจริงได้อย่างปลอดภัย · *ในฉากของเรา:* แก้ไฟล์ทำเองได้ รันคำสั่งใหม่ต้องถาม ส่งโค้ดขึ้น production ห้าม

**คำช่วยจำ:** แชทไม่ใช่ agent · หกส่วนรอบวงเดียว · สิทธิ์สี่แบบ

### ระวัง
- ภาพยกตัวอย่าง harness สำหรับงานเขียนโค้ด (Claude Code, Codex CLI) หลักเดียวกันใช้กับ agent งานธุรกิจได้ แต่ environment และสิทธิ์ต่างกันมาก
- harness ไม่ได้ทำให้โมเดลฉลาดขึ้น ถ้าโมเดลตัดสินผิด harness ช่วยแค่จำกัดความเสียหายและให้ตรวจย้อนได้

### เล่าต่อใน 1 นาที
> หน้าแชทไม่ใช่ agent ลองนึกถึงนักพัฒนาที่แก้ test พังโดยคัดลอกโค้ดจากแชทไปวาง รัน แล้วคัดลอก error กลับมาหกรอบ ตรงนั้นคนเป็นวงทำงานเอง เรื่องแรก โมเดลเปล่ากับหน้าแชทยังไม่ใช่ harness เรื่องที่สอง harness มีหกส่วนรอบวงคิด ทำ ดูผล ทำให้มันรัน test และแก้ต่อเองได้ เรื่องสุดท้าย สิทธิ์ อนุญาต ถาม ห้าม และ sandbox คือสิ่งที่องค์กรต้องตั้งเอง

### ทำพรุ่งนี้
หัวหน้าทีมพัฒนาเขียนรายการคำสั่งของ harness ที่ทีมใช้ แบ่งเป็นสี่กลุ่ม Allow / Ask / Deny / Sandbox แล้วตกลงกันในทีม

---

## เจาะลึก
### โครงของต้นฉบับ
บน: "These are Not an Agent Harness" — The Model Alone (Inputs → Context Window → LLM → Text Out; Memory/Files/Shell/APIs ขีดฆ่า) · A Chat UI (Chat UI ↔ LLM, History; You copy/run/paste ↔ Your IDE; Repo/Tests ขีดฆ่า)
ล่าง: "This is an Agent Harness" — Inside the Harness (e.g. Claude Code, Codex CLI): Task → Think → Act → Observe → Done? → Result · Context · Tools · Permissions · Sub-agents · Environment (ขวา)

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| Model = the brain, Harness = the body | ร่างกายเป็นของคนสร้าง harness ไม่ใช่ของผู้ขายโมเดล จึงเป็นที่ที่องค์กรใส่กติกาได้ (อนุมาน) |
| You are the loop | ในแชท ความรับผิดอยู่ที่คนทุกขั้น ใน harness ต้องออกแบบว่าคนอยู่ตรงไหน |
| Compaction | การย่อบริบทเมื่อยาวเกิน ทำให้ทำงานยาวได้ แต่ข้อมูลบางส่วนอาจหาย |
| Sub-agents: Own Context | แยกบริบทกันปนและประหยัด token ของตัวหลัก |

### มุมวิพากษ์
- ไม่มี evals หรือ observability ในภาพ ซึ่งจำเป็นเมื่อใช้ในองค์กร (ดูภาพคู่ Agentic Loop Architecture)
- ตัวตรวจว่า "Done?" ไม่ได้บอกว่าใครตัดสิน ถ้าให้โมเดลตัดสินเองจะเชื่อได้น้อยกว่าใช้ test (ความเห็น)
- ภาพมีชื่อผลิตภัณฑ์จริง ควรอ่านเป็นตัวอย่าง ไม่ใช่คำแนะนำให้ซื้อ

### นำไปใช้
- หัวหน้าทีมพัฒนา · ตัดสินกติกาสิทธิ์สี่แบบ · วัดจำนวนครั้งที่ต้องกดอนุมัติต่อวัน (ต้องวัดก่อน)
- ทีม security · ตัดสินว่างานไหนต้องรันใน sandbox · วัดจำนวนคำสั่งที่ถูกปฏิเสธ
- ผู้จัดการ AI ขององค์กร · ตัดสินว่า agent งานธุรกิจใช้ harness ร่วมกันหรือแยก · วัดจำนวน harness ที่ต้องดูแล

### คนฟังอาจถาม
- **harness ต่างจาก agent ยังไง** — agent คือโมเดลบวก harness ที่ทำงานอยู่ harness คือร่างกายที่ทำให้มันเป็น agent
- **ใช้แชทอย่างเดียวไม่พอเหรอ** — พอสำหรับถามตอบ แต่งานหลายขั้นที่ต้องรันและดูผล คนจะกลายเป็นวงทำงานเอง
- **เริ่มยังไง** — ลองเครื่องมือ harness สำหรับโค้ดในทีมเล็ก พร้อมรายการสิทธิ์สี่แบบที่ตกลงกันก่อน

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Think–Act–Observe loop | วงคิด ลงมือ ดูผล จนเสร็จหรือถึงเงื่อนไขหยุด | ทำแล้วดูผลแล้วแก้ | งานหลายขั้นเสร็จได้โดยไม่ต้องให้คนส่งต่อทุกขั้น | แก้โค้ด → รัน test → แก้ต่อ | ไม่มีเงื่อนไขหยุด |
| Permission modes (Allow/Ask/Deny/Sandbox) | ระดับสิทธิ์ต่อการกระทำของ agent | ทำได้ ถามก่อน ห้าม ทำในห้องปิด | องค์กรคุมความเสี่ยงได้ต่อคำสั่ง | แก้ไฟล์ = Allow, ลบไฟล์ = Ask | ตั้ง Allow ทั้งหมดเพื่อความเร็ว |
| Agent environment | สิ่งที่ agent ทำงานด้วย เช่น repo shell browser API | ที่ทำงานของ agent | กำหนดขอบเขตความเสียหายที่เป็นไปได้ | repo ของทีม, browser | ให้เข้าถึง production ตั้งแต่แรก |

**คำที่มีอยู่แล้ว:** [[glossary#Harness (agent harness / model setup)]] · [[glossary#AI coding agent harness]] · [[glossary#Context compaction (auto-compaction)]] · [[glossary#Subagent]] · [[glossary#Sub-agent isolation]] · [[glossary#MCP (Model Context Protocol)]]

## ทบทวนความจำ
1. ทำไมหน้าแชทยังไม่ใช่ agent harness → คนต้องคัดลอก รัน และวางเองทุกขั้น คนคือวง
2. harness มีหกส่วนอะไรบ้าง → context · tools · วงทำงาน · permissions · sub-agents · environment
3. สิทธิ์สี่แบบคืออะไร → Allow · Ask · Deny · Sandbox
4. harness ทำให้โมเดลฉลาดขึ้นไหม → ไม่ ช่วยให้ลงมือได้ จำกัดความเสียหาย และตรวจย้อนได้
5. ภาพนี้ขาดอะไรเมื่อใช้ในองค์กร → evals, observability และตัวตรวจภายนอกว่างานเสร็จ

## เชื่อมโยง
- [[2026-11-23-nine-ai-concepts-before-buying]] — harness เป็นหนึ่งในเก้าคำที่ต้องรู้ก่อนซื้อ ภาพนี้อธิบายข้างใน
- [[2026-12-02-agent-evolution-mcp-api-identity]] — harness ทำให้เป็น agent (ACT · CONNECT · RUN) ตรงกับ tools และ environment ในภาพนี้
- [[2026-12-02-agentic-memory-short-long-term]] — ขยายกล่อง Context: memory และ compaction
- [[2026-12-08-agentic-loop-architecture-nine-parts]] — ภาพคู่ระดับองค์กร เพิ่ม gateway evals observability
- [[2026-12-08-where-agent-memory-lives]] — ความจำเป็นส่วน Context ของ harness
- [[2026-12-08-anatomy-of-an-ai-agent]] — โมเดลคือสมอง harness คือร่างกาย
- [[2026-12-09-agent-durability-eleven-concepts]] — harness คือที่ที่ชั้นนี้อยู่
- [[2026-12-13-ai-architectural-obsolescence-caer]] — harness คือร่างกายของโมเดล
- [[2026-12-13-nine-agentic-concepts-leaders]] — harness คือร่างกาย โมเดลคือสมอง
- [[2026-12-15-agent-harness-twelve-terms]] — โมเดลคือสมอง harness คือร่างกาย และสิทธิ์ Allow/Ask/Deny/Sandbox

## ภาคผนวก
### โครงสร้างภาพ
พื้นครีมลายกระดาษ หัวเรื่องในแถบส้มอิฐ ผู้เขียนขวาบน · บน: สองกรอบเขียวมะกอก "Not an Agent Harness" มีกากบาทแดง · ล่าง: กรอบใหญ่ "Inside the Harness" วงกลม Think/Act/Observe/Done? รอบ Model · Task ซ้าย Result ซ้ายล่าง Environment ขวา

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| Claude Code และ Codex CLI เป็นตัวอย่างของ harness | ⚠️ ไม่ได้ค้นในรอบนี้ (โน้ตก่อนหน้าใช้คำนี้เหมือนกัน) | [[2026-11-23-nine-ai-concepts-before-buying]] |
| harness = ชั้นที่ห่อโมเดลให้มีเครื่องมือ context และวงทำงาน | ⚠️ นิยามของผู้เขียน สอดคล้องกับโน้ตเดิม | [[2026-12-02-agentic-harness-case-study]] |

### แหล่งอ้างอิง
- Prasad Rao (@kprasadrao) — "What is Actually an Agent Harness?" ภาพและโพสต์ LinkedIn (ผู้ใช้วาง 2026-12-08)

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว:**
- Title: What is Actually an Agent Harness? · A model predicts text. A chat window shows it. A harness lets it act. · Prasad Rao @kprasadrao
- These are Not an Agent Harness · The Model Alone: Inputs (User Query, System Prompt) → Context Window (System, User) → LLM (Next Token) → Text Out "then forgets it all" · temp · top-p · Memory ✗ Files ✗ Shell ✗ APIs ✗ · "Next-token loop only. No tools, no memory, no actions."
- A Chat UI: request/stream ↔ LLM · saves chat → History · Fix my bug / Here's the code / It still fails… · copy code → You "you are the loop" → run it → Your IDE → paste error · Repo ✗ Tests ✗ · "Just an interface. You copy, run and paste every step."
- This is an Agent Harness · Inside the Harness (e.g. Claude Code, Codex CLI) · Model = the brain · Harness = the body · hands, memory and rules wrapped around the model
- Context: Sys Prompt · Memory · Compaction · Tools: Bash · Edit · Web · MCP Servers · Task "Fix the failing test" → goal → Think → Act → tool call → Environment (Repo · Shell · Browser · APIs) → result → Observe → Done? → when done → Result (PR · Answer · File)
- Permissions: Allow · Ask · Deny · Sandbox · Sub-agents: Delegate · Parallel · Own Context

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `An LLM is the brain. An agent harness is the body.` — แปล: โมเดลคือสมอง harness คือร่างกาย
2. `the execution layer surrounding an AI model` — แปล: ชั้นทำงานที่ห่อโมเดล
3. `Think, act, observe and repeat until completion or a stopping condition` — แปล: วนจนเสร็จหรือถึงเงื่อนไขหยุด
4. `Approval mechanisms, access restrictions and sandboxing` — แปล: สิทธิ์และความปลอดภัยของ harness

**อ้างตรง:** "A model generates responses. A harness enables actions, feedback and execution."
**อ้างอิง:** Prasad Rao (@kprasadrao) · What is Actually an Agent Harness? · LinkedIn (ลิงก์ไม่ได้ให้มา) · เห็น 2026-12-08
