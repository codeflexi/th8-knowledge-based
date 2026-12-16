---
title: AI Agentic Loop Architecture — เก้าหน้าที่ที่ทำงานเป็นเครื่องเดียว
source: "AI Agentic Loop Architecture: Plan → Act → Observe → Reflect → Improve" — Mihir Jha (ภาพ + โพสต์ LinkedIn "Inside a Production-Grade Agentic AI System" ที่ผู้ใช้วาง)
source_date: unknown (เห็น 2026-12-08)
captured: 2026-12-08
type: infographic
tags: [#agentic-AI, #agent-harness, #MCP, #AI-gateway, #evals]
related: [[2026-12-02-agentic-harness-case-study]], [[2026-11-20-enterprise-ai-gateway-architecture]], [[2026-12-01-what-is-agentic-ai-loop]], [[2026-12-08-agent-harness-model-brain-body]], [[2026-12-08-production-agentic-reference-architecture]], [[2026-12-08-self-verifying-agent-anatomy]], [[2026-12-08-anatomy-of-an-ai-agent]], [[2026-12-09-one-architecture-every-ai-agent]], [[2026-12-13-agent-reasoning-vs-privileged-execution]], [[2026-12-15-agent-harness-twelve-terms]], [[2026-12-16-agentic-ai-workflow-verified-result]]
---

# AI Agentic Loop Architecture — เก้าหน้าที่ที่ทำงานเป็นเครื่องเดียว

**Infographic:** [2026-12-08-agentic-loop-architecture-nine-parts-infographic.html](../assets/2026-12-08-agentic-loop-architecture-nine-parts-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-08-agentic-loop-architecture-nine-parts-infographic.html)

**Infographic:** [2026-12-08-agentic-loop-architecture-nine-parts-replica.html](../assets/2026-12-08-agentic-loop-architecture-nine-parts-replica.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-08-agentic-loop-architecture-nine-parts-replica.html)

**Replica TH8 theme:** [2026-12-08-agentic-loop-architecture-nine-parts-th8.html](../assets/2026-12-08-agentic-loop-architecture-nine-parts-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-08-agentic-loop-architecture-nine-parts-th8.html)

> **คำถามที่เรื่องนี้ตอบ:** ถ้าโมเดลฉลาดพอแล้ว ทำไม agent ยังพังเมื่อเอาไปใช้จริง

## เข้าใจใน 2 นาที
ฝ่ายจัดซื้อให้ agent เปรียบเทียบใบเสนอราคาจากซัพพลายเออร์สามราย แล้วร่างใบสั่งซื้อ (PO) agent แตกงานเป็นขั้น ให้ agent ย่อยตัวหนึ่งหาข้อมูลผู้ขาย อีกตัวคิดต้นทุนรวม อีกตัวตรวจทาน พอได้ผล ตัวตรวจเทียบกับเงื่อนไขที่ตั้งไว้ ไม่ผ่านก็วนใหม่ ผ่านแล้วการส่ง PO จริงต้องให้คนอนุมัติ และทุกขั้นถูกบันทึกต้นทุนและเวลาไว้ (ตัวอย่างสมมติ)

แก่นคือ agent ไม่ได้พังเพราะโมเดลไม่ฉลาดพอ แต่พังเพราะระบบรอบโมเดลไม่ได้ออกแบบดีพอ ภาพนี้วาดระบบนั้นเป็นเก้าหน้าที่ที่ต่อกัน โดยมี harness (ชั้นคุมการทำงานที่ห่อโมเดลไว้) เป็นเจ้าของวง เหมือนโรงพยาบาล หมอเก่งอย่างเดียวไม่พอ ต้องมีเวชระเบียน ห้องแล็บ ระบบสั่งยาที่ตรวจขนาดยา และการทบทวนเคส

### 3 เรื่องที่ต้องจำ
1. **วงห้าจังหวะ มีตัวตรวจเป็นคนตัดสินว่าจบ** — Plan → Act → Observe → Reflect → Improve วนจนกว่า "Goal achieved?" จะผ่าน ตัวตรวจ (verifier) ใช้ test schema และเกณฑ์ที่ตั้งไว้ ไม่ใช่ให้โมเดลบอกเองว่าเสร็จ และมีงบที่ทำให้หยุดได้ · *ในฉากของเรา:* PO ที่ราคาไม่ตรงใบเสนอถูกตีกลับให้วนใหม่
2. **ทุกการลงมือผ่านนโยบายก่อน** — action layer ตรวจทุกคำสั่งว่าอยู่ในรายการที่อนุญาต อาร์กิวเมนต์ถูก และมีสิทธิ์ การเขียนที่ย้อนไม่ได้ต้องให้คนอนุมัติ MCP (มาตรฐานเดียวสำหรับต่อเครื่องมือ) เป็นแค่ช่องทาง สิทธิ์และ sandbox เป็นอีกเรื่อง · *ในฉากของเรา:* อ่านใบเสนอราคาได้เอง ส่ง PO ต้องรอคนกด
3. **ต้นทุน คุณภาพ และร่องรอยเป็นส่วนของสถาปัตยกรรม** — AI gateway รวมการยืนยันตัวตน เลือกโมเดล cache และ log · inference economics คุม token และงบ · evals ตรวจก่อนปล่อยทุกครั้ง · observability เก็บ trace ทุกขั้น · *ในฉากของเรา:* งานเทียบราคาใช้โมเดลถูก งานตรวจสัญญาใช้โมเดลแพง และรู้ต้นทุนต่อ PO

**คำช่วยจำ:** วงที่มีกรรมการ · ลงมือผ่านด่าน · เงินกับร่องรอยอยู่ในแบบ

### ระวัง
- ภาพมีชื่อเครื่องมือหลายตัว สถานะเปลี่ยนเร็ว: promptfoo กำลังถูก OpenAI ซื้อ (ประกาศ มี.ค. 2026) และ Langfuse ถูก ClickHouse ซื้อ (ม.ค. 2026) ตรวจก่อนเลือก
- ไม่ใช่ทุกงานต้องมี supervisor + agent สามตัว งานที่ขั้นตอนตายตัวใช้ workflow ธรรมดาถูกและเชื่อได้กว่า

### เล่าต่อใน 1 นาที
> agent ส่วนใหญ่ไม่ได้พังเพราะโมเดลโง่ แต่เพราะระบบรอบ ๆ ลองนึกถึง agent จัดซื้อที่เทียบใบเสนอราคาแล้วร่าง PO เรื่องแรก มันต้องวนทำจนกว่าตัวตรวจภายนอกบอกว่าผ่าน ไม่ใช่โมเดลบอกเองว่าเสร็จ เรื่องที่สอง ทุกการลงมือผ่านด่านนโยบาย อ่านได้เอง ส่ง PO ต้องให้คนอนุมัติ เรื่องสุดท้าย ต้นทุนต่อ PO การทดสอบก่อนปล่อย และ trace ทุกขั้น ต้องอยู่ในแบบตั้งแต่วันแรก

### ทำพรุ่งนี้
เจ้าของ agent ที่มีอยู่ตอบสามข้อ: อะไรตัดสินว่างานจบ · การกระทำไหนย้อนไม่ได้และใครอนุมัติ · ต้นทุนต่องานเท่าไร ช่องไหนตอบไม่ได้คือจุดที่ต้องเติม

---

## เจาะลึก
### โครงของต้นฉบับ
Input (user text, API calls, sensor data, events, triggers) → **9 Agent Harness** [Perception → Memory · Planning (Plan) · Instructions · Supervisor agent (Reflect) → **3** Agent 1/2/3 → Action layer (Observe)] → **2 MCP** (Act) → tools · ข้าง: Guardrails and Safety (ซ้าย) · **8 Observability** (ล่าง) · ขวา: LLM providers → **4 AI gateway** → **5 Inference economics** → **1 Agentic loop** → Goal achieved? (no: loop back · yes: Output after output guardrails) · **6 Evals** gate every release — ป้ายตรงตัวดูถ้อยคำจากต้นฉบับ

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| Agent Harness: you own the loop | โมเดลเช่าได้ แต่วง กติกา และตัวตรวจเป็นของเรา เป็นส่วนที่สร้างความต่าง (อนุมาน) |
| irreversible writes need approval | ต้องแยกให้ชัดว่า action ไหนย้อนได้ เป็นงานออกแบบ ไม่ใช่ตั้งค่า |
| Authorization and sandboxing remain separate | MCP ไม่ได้ทำให้ปลอดภัยเอง สเปกของ MCP ใช้ OAuth 2.1 แต่สิทธิ์ต่อการกระทำยังต้องออกแบบเอง |
| gate every release | evals เป็นด่านก่อนปล่อย เหมือน test ของซอฟต์แวร์ |

### มุมวิพากษ์
- ภาพแน่นมาก เลขในกล่องไม่ได้เรียงตามการไหล (1 อยู่ขวา 9 อยู่ซ้ายบน) ผู้อ่านใหม่จะหลง ต้องอ่านโพสต์ประกอบ
- ไม่มีตัวตน (identity) ของ agent แยกจากผู้ใช้ ซึ่งเป็นเรื่องหลักเมื่อ agent ทำแทนคน (ความเห็น)
- ภาพมีโลโก้ผู้ให้บริการโมเดลและรูปผู้เขียน สื่อว่าเป็นเนื้อหาส่วนตัว/การตลาดด้วย ไม่ใช่ reference ทางการ

### นำไปใช้
- เจ้าของกระบวนการจัดซื้อ · ตัดสินว่าการกระทำไหนต้องคนอนุมัติ · วัดสัดส่วน PO ที่ตัวตรวจตีกลับ (ต้องวัดก่อน)
- ทีม platform AI · ตัดสินกติกาเลือกโมเดลและงบต่องาน · วัดต้นทุนเฉลี่ยต่องานจาก gateway log
- ทีม QA · ตัดสินชุด eval ที่ต้องผ่านก่อนปล่อย · วัดอัตราผ่านเทียบรุ่นก่อน

### คนฟังอาจถาม
- **harness ต่างจาก framework อย่าง LangGraph ยังไง** — framework เป็นเครื่องมือสร้าง harness คือระบบที่เราได้หลังสร้างเสร็จ รวมกติกา ตัวตรวจ และงบ
- **ต้องมีครบเก้าหน้าที่ตั้งแต่แรกไหม** — ไม่จำเป็น แต่ตัวตรวจ ด่านนโยบาย และ log ควรมีตั้งแต่ pilot
- **เริ่มยังไง** — ตอบสามคำถามในหัวข้อทำพรุ่งนี้กับ agent ที่มีอยู่

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Agentic loop (Plan–Act–Observe–Reflect) | วงที่ agent วางแผน ลงมือ ดูผล ทบทวน แล้ววนใหม่ | ลอง ดู ปรับ จนเสร็จ | งานหลายขั้นที่เดาล่วงหน้าไม่ได้ | หาราคา → คิดต้นทุน → ตรวจ → แก้ | ไม่มีงบหรือเงื่อนไขหยุด |
| Verifier (goal check) | ตัวตรวจภายนอกที่ตัดสินว่าผลผ่านเกณฑ์ | กรรมการ ไม่ใช่ผู้เล่น | ทำให้ผลเชื่อได้โดยไม่ต้องให้คนตรวจทุกชิ้น | schema PO + ราคาตรงใบเสนอ | ให้โมเดลตัวเดิมตรวจตัวเอง |
| Action policy | กติกาที่ตรวจทุกคำสั่งก่อนเรียกเครื่องมือ | ด่านก่อนลงมือ | คุมความเสียหายจากการกระทำผิด | allow-list, ตรวจอาร์กิวเมนต์, ขออนุมัติ | ใส่ไว้ใน prompt แทนโค้ด |
| Inference economics | การคุมต้นทุนและความเร็วของการเรียกโมเดล | ค่าน้ำมันของ agent | ต้นทุนต่องานกำหนดว่าคุ้มไหม | เลือกโมเดล cache จำกัด token | ดูแค่ราคาต่อ token ไม่ดูจำนวนรอบ |
| Output guardrail | ด่านตรวจผลก่อนส่งออก | ตรวจของก่อนส่งลูกค้า | กันข้อมูลรั่วและคำตอบผิดรูปแบบ | ปิดเลขบัญชี ตรวจรูปแบบ | ตรวจแค่ขาเข้า |

**คำที่มีอยู่แล้ว:** [[glossary#Harness (agent harness / model setup)]] · [[glossary#AI gateway]] · [[glossary#MCP (Model Context Protocol)]] · [[glossary#Evals]] · [[glossary#Supervisor-worker architecture]] · [[glossary#Observability]]

## ทบทวนความจำ
1. ทำไม agent พังในงานจริง ทั้งที่โมเดลเก่ง → ระบบรอบโมเดล (วง ตัวตรวจ ด่าน งบ log) ออกแบบไม่ดีพอ
2. ใครตัดสินว่างานจบ → ตัวตรวจภายนอก (test, schema, เกณฑ์) ไม่ใช่โมเดล
3. action layer ตรวจอะไรบ้าง → allow-list อาร์กิวเมนต์ สิทธิ์ และการเขียนที่ย้อนไม่ได้ต้องอนุมัติ
4. MCP แก้เรื่องอะไร ไม่แก้เรื่องอะไร → ทำให้ต่อเครื่องมือแบบเดียวกัน แต่ไม่ได้ทำสิทธิ์และ sandbox ให้
5. กับดักเรื่องเครื่องมือในภาพคืออะไร → สถานะเปลี่ยนเร็ว (promptfoo → OpenAI, Langfuse → ClickHouse)

## เชื่อมโยง
- [[2026-12-02-agentic-harness-case-study]] — ตัวตรวจภายนอกเชื่อได้กว่าให้โมเดลตรวจตัวเอง ตรงกับ Goal achieved? ในภาพนี้
- [[2026-11-20-enterprise-ai-gateway-architecture]] — ขยายกล่อง 4 AI gateway และ 5 inference economics
- [[2026-12-01-what-is-agentic-ai-loop]] — วง agent แบบง่าย ภาพนี้เพิ่ม gateway evals และ observability
- [[2026-12-08-agent-harness-model-brain-body]] — ภาพคู่: model คือสมอง harness คือร่างกาย อธิบายกล่อง 9 แบบเข้าใจง่าย
- [[2026-12-08-production-agentic-reference-architecture]] — ภาพคู่: ภาพนั้นเน้นวงและ harness ภาพนี้เน้นเส้นทางคำขอจากผู้ใช้
- [[2026-12-08-self-verifying-agent-anatomy]] — ตัวตรวจภายนอกตัดสินว่าจบ เหมือนกัน
- [[2026-12-08-anatomy-of-an-ai-agent]] — สถาปัตยกรรมวง agent เก้าส่วน
- [[2026-12-09-one-architecture-every-ai-agent]] — วงเก้าหน้าที่ ละเอียดกว่าเรื่อง reflect และ improve
- [[2026-12-13-agent-reasoning-vs-privileged-execution]] — ตัวตรวจภายนอกตัดสินว่าจบ และอนุมัติการเขียนที่ย้อนไม่ได้
- [[2026-12-15-agent-harness-twelve-terms]] — ตัวตรวจภายนอกตัดสินว่าจบ
- [[2026-12-16-agentic-ai-workflow-verified-result]] — วงเดียวกัน แต่ย้ำว่าตัวตรวจภายนอกเป็นคนตัดสินว่าจบ

## ภาคผนวก
### โครงสร้างภาพ
พื้นฟ้าอ่อน หัวเรื่องกรมท่า · แถบ Input บน · กรอบใหญ่ 9 Agent Harness กลางซ้าย มีป้ายแดง Plan/Reflect/Observe/Act · แถบเหลือง Guardrails ซ้าย · คอลัมน์ขวา LLM providers → 4 → 5 → 1 → Goal achieved? → Output · ล่าง: 2 MCP, 8 Observability, 6 Evals · แถบชื่อผู้เขียนกรมท่า

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| OpenAI ประกาศซื้อ promptfoo (9 มี.ค. 2026) | ✅ ยืนยัน | OpenAI blog https://openai.com/blog/openai-to-acquire-promptfoo |
| ClickHouse ซื้อ Langfuse (ม.ค. 2026) core ยังเป็น open source MIT | ✅ ยืนยัน | Langfuse blog https://langfuse.com/blog/joining-clickhouse |
| MCP ไม่ได้ทำ authorization ให้ทั้งหมด สเปกกำหนด OAuth 2.1 และห้าม token passthrough | ✅ ยืนยัน | MCP spec https://modelcontextprotocol.io/specification/latest/basic/authorization · best practices https://modelcontextprotocol.io/docs/draft/tutorials/security/security_best_practices |

### แหล่งอ้างอิง
- Mihir Jha — "AI Agentic Loop Architecture" ภาพและโพสต์ "Inside a Production-Grade Agentic AI System" (LinkedIn, ผู้ใช้วาง 2026-12-08)

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว:**
- Title: AI Agentic Loop Architecture · Plan → Act → Observe → Reflect → Improve · Input: user text, API calls, sensor data, events, triggers
- 9 Agent Harness: you own the loop · Perception layer: parse, classify, normalise input · Memory: short-term: working state, conversation · long-term: vectors, lessons learned · Planning: goal into sub-tasks: step 1, 2, 3; re-plans on failure · Instructions: prompt templates, AGENTS.md, skills, versioned · Supervisor agent: reasoning engine (drives the loop, reflects on results, repeats until the goal check passes or a budget runs out, delegates to agents, merges results) · 3 Agent 1 research · Agent 2 analysis · Agent 3 reviewer · Action layer: tool execution (action policy checks every call: allow-list, arguments, clearance; irreversible writes need approval; sandboxed; results go back up)
- 2 MCP: one protocol to every tool — APIs · Code exec · Databases · Files · GitHub · Email
- Guardrails and Safety: Permissions · Content filters · Rate limits · Human in the loop
- LLM providers (logos: OpenAI, Claude, Gemini, Mistral) · 4 AI gateway: auth, routing, cache, rate limits, logs · 5 Inference economics: tokens, caching, model choice, budgets · 1 Agentic loop: no: loop back · Goal achieved? the harness's verifier: tests, schemas, criteria · yes → Output (after output guardrails)
- 8 Observability: traces, logs, metrics, cost and latency from every step; feeds evals, cost reports and the audit trail — Langfuse · LangSmith · OpenObserve · Datadog · OpenTelemetry
- 6 Evals: Braintrust · promptfoo · DeepEval · Inspect — test suites + scored traces; gate every release · tests and gates changes
- Footer: Mihir Jha · Cloud & AI Engineering | Cloud Architect | AI Systems Architecture | Technical Author · Cloud Architecture · Generative AI & LLMs · RAG · Agentic AI & Multi-Agent · MLOps · Design, Build, Scale, with AI.

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `It fails because the system around it isn't engineered well enough` — แปล: agent พังเพราะระบบรอบโมเดล
2. `nine interconnected responsibilities working as one machine` — แปล: เก้าหน้าที่ที่ทำงานเป็นเครื่องเดียว
3. `Authorization and sandboxing remain separate security responsibilities` — แปล: MCP ไม่ได้ทำเรื่องสิทธิ์และ sandbox ให้
4. `Failed checks can trigger another execution cycle` — แปล: ตรวจไม่ผ่านก็วนรอบใหม่

**อ้างตรง:** "The LLM provides reasoning capabilities. The harness controls how those capabilities are applied."
**อ้างอิง:** Mihir Jha · AI Agentic Loop Architecture / Inside a Production-Grade Agentic AI System · LinkedIn (ลิงก์ไม่ได้ให้มา) · เห็น 2026-12-08
