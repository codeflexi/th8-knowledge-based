---
title: แผนภาพเดียวที่อธิบาย AI agent ทุกตัว — เจ็ดส่วนในวงเดียว และสองจุดตัดสินใจ
source: One Architecture Diagram That Explains Every AI Agent — Brij Kishore Pandey — LinkedIn post + infographic (แนบโดยผู้ใช้)
source_date: unknown
captured: 2026-12-09
type: infographic
tags: [#agentic-ai, #agent-architecture, #guardrails, #observability, #memory]
related: [[2026-12-08-anatomy-of-an-ai-agent]], [[2026-12-08-agentic-loop-architecture-nine-parts]], [[2026-12-02-agentic-memory-short-long-term]], [[2026-12-04-workflow-vs-agent-refund]], [[2026-12-09-agent-durability-eleven-concepts]], [[2026-12-09-agentic-ai-security-enterprise-map]]
---

# แผนภาพเดียวที่อธิบาย AI agent ทุกตัว — เจ็ดส่วนในวงเดียว และสองจุดตัดสินใจ

**Replica TH8 theme:** [2026-12-09-one-architecture-every-ai-agent-th8.html](../assets/2026-12-09-one-architecture-every-ai-agent-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-09-one-architecture-every-ai-agent-th8.html)

**Infographic:** [2026-12-09-one-architecture-every-ai-agent-infographic.html](../assets/2026-12-09-one-architecture-every-ai-agent-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-09-one-architecture-every-ai-agent-infographic.html)

> **คำถามที่เรื่องนี้ตอบ:** agent ทุกยี่ห้อมีโครงเหมือนกันไหม และเมื่อ agent ทำงานผิดใน production ควรไปดูตรงไหนก่อน

## เข้าใจใน 2 นาที
ร้านค้าออนไลน์แห่งหนึ่งใช้ agent ช่วยตอบลูกค้า ลูกค้าพิมพ์ว่า "ขอคืนเงินออเดอร์ #5821 ยอด 1,250 บาท ของมาไม่ครบ" agent ต้องอ่านข้อความ คิดว่าตอบเลยได้ไหม ถ้าไม่ได้ต้องวางแผน เช็กออเดอร์ เช็กนโยบาย ขออนุมัติ แล้วสั่งคืนเงิน และต้องรู้ว่าเมื่อไรงานเสร็จ (ตัวอย่างสมมติ)

แก่นคือ Brij Kishore Pandey บอกว่าตัดชื่อ framework ออก agent ทุกตัวคือเจ็ดส่วนต่อกันเป็นวง: รับรู้ · คิด (LLM) · วางแผน · ความจำ · ลงมือผ่านเครื่องมือ · guardrails · observability ส่วนที่น่าสนใจไม่ใช่กล่อง แต่คือข้าวหลามตัดสองอัน "ตอบเลยได้ไหม" กับ "บรรลุเป้าหรือยัง" เพราะเป็นสองจุดเดียวที่ agent ตัดสินใจจริง เมื่อ agent ทำผิด ส่วนใหญ่ผิดที่การกำหนดสองจุดนี้ ไม่ใช่ที่โมเดล

### 3 เรื่องที่ต้องจำ
1. **ห้ากล่องเป็นท่อ** — รับรู้ทำข้อมูลเข้าให้เป็นรูปเดียว · LLM คิดด้วย ReAct หรือ plan-and-execute · วางแผนแตกงาน · ความจำแยกระยะสั้น (บทสนทนา) กับระยะยาว (vector store, เหตุการณ์ที่ผ่านมา) · เครื่องมือแตะโลกจริง (MCP, API, โค้ด, ฐานข้อมูล) · *ในฉากของเรา:* ดึงออเดอร์ #5821 และนโยบายคืนเงินผ่านเครื่องมือ
2. **สองข้าวหลามตัดคือที่ตัดสินใจ** — "Can I answer directly?" แยกตอบเลยหรือวางแผน และ "Goal achieved?" แยกจบหรือวนอีกรอบ · *ในฉากของเรา:* ถ้านิยาม "เสร็จ" ว่า "ตอบลูกค้าแล้ว" agent อาจจบโดยยังไม่ได้คืนเงิน ต้องนิยามว่า "เงิน 1,250 บาทถูกสั่งคืนและแจ้งลูกค้าแล้ว"
3. **Guardrails และ observability พาดทุกส่วน ไม่ได้อยู่ประตูเดียว** — สิทธิ์ ด่านอนุมัติ กรองเนื้อหา จำกัดอัตรา คนตรวจ ทำงานข้างทุกขั้น และ trace ทั้งเส้นทาง เพราะดีบักวงไม่ได้ด้วยการดูกล่องเดียว · *ในฉากของเรา:* ด่านที่ประตูไม่ช่วยตอนที่ agent ตัดสินใจคืนเงินในขั้นที่สี่

**คำช่วยจำ:** ห้ากล่อง · สองข้าวหลามตัด · สองแถบพาด

### ระวัง
- ภาพบอกว่าใช้กับ ChatGPT, Claude, Copilot ได้ เป็นการตีความของผู้เขียนเพื่ออธิบายโครง ไม่ใช่สถาปัตยกรรมภายในที่ผู้ผลิตเปิดเผย

### เล่าต่อใน 1 นาที
> agent ทุกตัวมีโครงเดียวกันครับ Brij Kishore Pandey วาดเป็นเจ็ดส่วน รับรู้ คิด วางแผน ความจำ เครื่องมือ บวกสองแถบที่พาดทุกส่วน คือ guardrails กับ observability แต่จุดที่ต้องจับตาคือคำถามสองข้อ ตอบเลยได้ไหม และเสร็จหรือยัง ลองดู agent คืนเงิน ถ้าเรานิยาม "เสร็จ" ว่าตอบลูกค้าแล้ว มันอาจจบงานทั้งที่ยังไม่ได้คืนเงิน agent ของเรา นิยามคำว่า "เสร็จ" ไว้ชัดแค่ไหนครับ

### ทำพรุ่งนี้
เปิด agent ที่ใช้อยู่หนึ่งตัว เขียนเงื่อนไข "ตอบเลยได้" และ "เสร็จแล้ว" เป็นประโยคที่ตรวจได้ แล้วเอาไปเทียบกับ trace ของงานที่พลาดครั้งล่าสุด

---

## เจาะลึก
### โครงของต้นฉบับ
แกนกลางบนลงล่าง: Input → Perception Layer (Perceive) → Reasoning Engine / LLM (Think) → ข้าวหลามตัด "Can I answer directly?" (YES → Output, NO → Planning Module) → Tool Execution / Action Layer (Act) · ขวา Memory System (Remember) เชื่อมสองทางกับ Reasoning · ข้าวหลามตัด "Goal achieved?" สองอัน (ซ้ายจาก Planning กลับเข้า Reasoning, ขวาจาก Act ไป Output) · แถบแดงซ้าย Guardrails & Safety เส้นประไปหลายจุด · แถบส้มล่าง Observability Layer

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| Most teams underinvest in perception, then blame the model | งานรับรู้คือการทำข้อมูลเข้าให้สะอาด คล้ายข้อ 1 ของ AI-ready data (อนุมาน) |
| Planning is skipped in prototypes and retrofitted painfully | ถ้างานมีหลายขั้นตั้งแต่แรก ออกแบบ planner ตั้งแต่ต้นถูกกว่า (ความเห็น) |
| Short-term and long-term memory are collapsed too often | สองชนิดต่างนโยบายเขียน ต่างวิธีค้น ต่างแบบพัง จึงต้องแยกที่เก็บ |
| Guardrails run alongside everything | ตรงกับแนวคิด policy decision point ทุกการกระทำ (อนุมาน) |
| Agent vs workflow: does it choose its own next step? | ผู้เขียนยอมรับว่าเส้นแบ่งเบลอเมื่อ planner เขียนขั้นไว้ล่วงหน้า |

### มุมวิพากษ์
- ไม่มีส่วนที่ทำให้วงทนทาน เช่น checkpoint และ retry ตอนเครื่องมือล้ม ดู [[2026-12-09-agent-durability-eleven-concepts]]
- ข้ออ้าง "ความผิดเกือบทั้งหมดอยู่ที่สองจุดนี้" เป็นประสบการณ์ของผู้เขียน ไม่มีข้อมูลรองรับ

### นำไปใช้
- **เจ้าของงาน (ทีมบริการลูกค้า)** · ตัดสินนิยาม "เสร็จ" ของแต่ละงาน · วัดสัดส่วนงานที่ agent ปิดแต่ลูกค้ากลับมาถามซ้ำ (ต้องวัดก่อน)
- **AI engineer** · ตัดสินเกณฑ์ "ตอบเลยได้" · วัดสัดส่วนคำถามที่ตอบตรงเทียบกับที่ต้องใช้เครื่องมือ
- **ทีมความเสี่ยง** · ตัดสินด่านอนุมัติในขั้นที่มีเงิน · วัดจำนวนการคืนเงินที่ผ่านด่านคน

### คนฟังอาจถาม
- *ต่างจาก workflow อย่างไร* — workflow เดินตามเส้นที่วางไว้ agent เลือกขั้นต่อไปเอง แต่ถ้า planner เขียนแผนครั้งเดียวแล้วเดินตาม ก็ใกล้ workflow
- *ต้องมีครบเจ็ดส่วนไหม* — agent ง่าย ๆ อาจไม่มี planner แต่ guardrails และ observability ควรมีเสมอ

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Perception layer | ชั้นรับข้อมูลเข้าทุกชนิดแล้วทำให้เป็นรูปที่โมเดลคิดต่อได้ | หูตาของ agent | ข้อมูลเข้าดี คำตอบดี | ข้อความ API sensor event | โทษโมเดลแทนข้อมูลเข้า |
| Planning module | แตกเป้าหมายเป็นงานย่อยตามลำดับ | แตกงานก่อนลงมือ | งานหลายขั้นทำได้ครบ | เช็กออเดอร์ → นโยบาย → อนุมัติ → คืนเงิน | ข้ามตอนทำ prototype |
| Goal-achieved check | เงื่อนไขว่างานบรรลุเป้าหรือต้องวนต่อ | นิยามคำว่าเสร็จ | กันงานจบครึ่งทาง | เงินคืนแล้วและแจ้งลูกค้าแล้ว | นิยามว่า "ตอบแล้ว" |
| Observability layer | trace log metric ต้นทุน และเวลา ทั้งเส้นทางของวง | กล้องวงจรปิดของ agent | ดีบักและคุมค่าใช้จ่าย | trace ทั้ง 6 รอบของงานหนึ่ง | ดู log แค่กล่องเดียว |

**คำที่มีอยู่แล้ว:** [[glossary#ReAct (Reasoning + Acting)]] — รูปแบบการคิดในกล่อง Reasoning

## ทบทวนความจำ
1. เจ็ดส่วนของ agent คืออะไร → Perception · Reasoning · Planning · Memory · Tool execution · Guardrails · Observability
2. สองจุดที่ agent ตัดสินใจจริงคืออะไร → ตอบเลยได้ไหม · บรรลุเป้าหรือยัง
3. ทำไม guardrails ต้องพาดทุกส่วน → ด่านที่ประตูไม่ช่วยตอนที่ agent ตัดสินใจในขั้นหลัง
4. ความจำสองชนิดต่างกันอย่างไร → ระยะสั้น = บทสนทนาและสถานะงาน · ระยะยาว = vector store ความจำเหตุการณ์ รูปแบบที่เรียนรู้
5. ผู้เขียนแยก agent กับ workflow อย่างไร → ระบบเลือกขั้นต่อไปเองหรือเดินตามเส้นที่กำหนด

## เชื่อมโยง
- [[2026-12-08-anatomy-of-an-ai-agent]] — กายวิภาค agent อีกฉบับ เน้นด่านตรวจทุกการกระทำ
- [[2026-12-08-agentic-loop-architecture-nine-parts]] — วงเก้าหน้าที่ ละเอียดกว่าเรื่อง reflect และ improve
- [[2026-12-02-agentic-memory-short-long-term]] — ขยายกล่อง Memory
- [[2026-12-04-workflow-vs-agent-refund]] — คำถามท้ายโพสต์ agent กับ workflow ด้วยตัวอย่างคืนเงิน
- [[2026-12-09-agent-durability-eleven-concepts]] — ทำให้วงนี้ไม่หายเมื่อระบบล้ม
- [[2026-12-09-agentic-ai-security-enterprise-map]] — guardrails แบบพาดทุกส่วนของวง agent

## ภาคผนวก
### โครงสร้างภาพ
พื้นขาว หัวเรื่องดำ ขีดเส้นใต้แดงที่ "Every AI Agent" กล่องหกสี (เทา น้ำเงิน ม่วง เขียวหัวเป็ด เขียว) มีแถบป้ายแนวตั้ง Input/Think/Plan/Remember/Act ข้าวหลามตัดเหลือง แถบแดงซ้าย แถบส้มล่าง ไอคอนเครื่องมือหกตัวใต้ Act กล่องเทาขวาล่าง "This pattern applies to"

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง |
|---|---|---|
| ภาพเป็นกรอบคิดของผู้เขียน ไม่มีตัวเลข | ⚠️ ความเห็นของผู้เขียน | โพสต์ |
| ใช้ได้กับ ChatGPT, Claude, Copilot | ⚠️ การตีความของผู้เขียน ไม่ใช่ข้อมูลจากผู้ผลิต | — |

### แหล่งอ้างอิง
- Brij Kishore Pandey, "One Architecture Diagram That Explains Every AI Agent" (โพสต์ LinkedIn + ภาพ แนบโดยผู้ใช้)

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว:**
- Title: One Architecture Diagram That Explains Every AI Agent · Brij Kishore Pandey
- Intro: The universal anatomy of any AI agent, showing the common pattern every agent follows, regardless of specific tools or frameworks.
- Input: User text, API calls, sensor data, events, triggers
- Perception Layer — Perceive (Input) · Reasoning Engine / LLM — Chain-of-Thought / ReAct / Plan-and-Execute (Think)
- Memory System (Remember) — Short-term: conversation context, working state · Long-term: vector store, episodic memory, learned patterns
- Planning Module (Plan) — Breaks the goal into sub sub-tasks: Step 1 → Step 2 → Step 3
- Can I answer directly? YES → Output · NO → Planning · Goal achieved? YES / NO (two diamonds)
- Tool Execution / Action Layer (Act) — Model Context Protocol · API calls · Code execution · Database queries · File system · External services (GitHub, etc.) · Results
- Guardrails & Safety — Permissions · Approval gates · Content filtering · Rate limits · Human-in-the-loop · (lower) Content filtering · Rate limits · Human-in-the-loop checkpoints
- Observe · Observability Layer — Traces, Logs, Metrics, Cost tracking, Latency monitoring
- This pattern applies to: ChatGPT, Claude, Copilot, Custom Agents, Multi-Agent Systems, Autonomous Workflows

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. ตัดชื่อ framework ออก agent ทุกตัวคือเจ็ดส่วนต่อเป็นวง
2. งานจริงของ LLM คือการตัดสินใจเดียวซ้ำ ๆ ตอบเลยหรือต้องลงมือก่อน
3. guardrails วางแนวตั้งข้างทุกส่วน ด่านที่ input ไม่ช่วยตอนขั้นที่สี่
4. ดีบักวงด้วยการดูโหนดเดียวไม่ได้ ต้องดูทั้งเส้นทาง

**อ้างตรง:** "Everything else is plumbing."
**อ้างอิง:** Brij Kishore Pandey · One Architecture Diagram That Explains Every AI Agent · LinkedIn (ไม่มีลิงก์) · ไม่ระบุวันที่
