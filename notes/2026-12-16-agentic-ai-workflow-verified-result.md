---
title: Agentic AI workflow — agent เปลี่ยนคำขอให้เป็น "ผลที่ตรวจแล้ว" อย่างไร
source: Infographic "Agentic AI Workflow Every AI Engineer Should Know" + โพสต์ประกอบ — Sivasankar Natarajan (Shiva.bytes) — แนบโดยผู้ใช้
source_date: unknown
captured: 2026-12-16
type: infographic
tags: [#agentic-AI, #agent-loop, #guardrails, #multi-agent, #evals]
related: [[2026-12-08-agentic-loop-architecture-nine-parts]], [[2026-11-30-agentic-ai-complete-course]], [[2026-12-08-production-agentic-reference-architecture]], [[2026-12-08-self-verifying-agent-anatomy]], [[2026-11-24-four-agentic-loops]], [[2026-12-13-hidden-costs-of-ai-eight-layers]], [[2026-12-16-ontology-agentic-rag-vs-agentic-rag]]
---

# Agentic AI workflow — agent เปลี่ยนคำขอให้เป็น "ผลที่ตรวจแล้ว" อย่างไร

**Replica TH8 theme:** [2026-12-16-agentic-ai-workflow-th8.html](../assets/2026-12-16-agentic-ai-workflow-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-16-agentic-ai-workflow-th8.html)

> **คำถามที่เรื่องนี้ตอบ:** chatbot ที่ต่อเครื่องมือได้หนึ่งตัว กับ agent ที่ใช้งานจริงได้ ต่างกันตรงไหน

## เข้าใจใน 2 นาที
ผู้จัดการภาคเหนือของร้านค้าปลีกพิมพ์ถาม agent ว่า "ทำไมยอดสาขาเชียงใหม่สัปดาห์นี้ลด 12%" chatbot จะดึงยอดขายมาครั้งเดียว แล้วเดาเหตุผลให้ทันที ส่วน agent ที่ดีจะดึงยอดขาย แล้วถามตัวเองว่า "ตอบคำว่า 'ทำไม' ได้หรือยัง" ถ้ายัง ก็ไปดูของขาดสต็อกและปฏิทินโปรโมชันต่อ จนได้คำตอบที่ตัวเลขตรงกับระบบ POS แล้วค่อยส่ง (ตัวอย่างสมมติ)

แก่นคือ **agent ทำงานเป็นวง ไม่ได้ตอบครั้งเดียว** ทุกรอบมันอ่านเป้า วางขั้นต่อไป ลงมือ ดูผล แล้วเทียบกับเป้า วงนี้เรียกว่า agent loop (วงทำงานของ agent) และรอบวงยังต้องมีชิ้นส่วนอื่นอีกหลายชิ้น เหมือนพนักงานใหม่ที่เก่งอย่างเดียวไม่พอ ต้องมีแฟ้มงานเก่า สิทธิ์ที่จำกัด หัวหน้าที่ตรวจงาน และตัวชี้วัด

### 3 เรื่องที่ต้องจำ
1. **วงห้าจังหวะ จบเมื่อผ่านการตรวจ** — Perceive (อ่านเป้าและบริบท) → Plan → Act (เรียกเครื่องมือ) → Observe (อ่านผล) → Reflect (เทียบกับเป้า) ถ้ายังไม่เสร็จก็วนใหม่ · *ในฉากของเรา:* รอบแรกได้แค่ยอดขาย ยังตอบ "ทำไม" ไม่ได้ จึงวนรอบสองไปดูสต็อก
2. **โมเดลเป็นแค่ชิ้นเดียว** — ด้านเข้ามี context & memory (ความจำงานเก่า) กับ goal understanding (เข้าใจว่าถูกขออะไร ข้อจำกัดคืออะไร) ด้านออกมี action layer คู่กับ safety controls (สิทธิ์ · sandbox · การอนุมัติ · กรองคำตอบ) · *ในฉากของเรา:* agent อ่านฐานข้อมูลได้อย่างเดียว ส่งอีเมลถึงผู้บริหารต้องรอคนอนุมัติ
3. **ต้องวัดและตรวจทุกครั้ง** — Monitor & evaluate ดู tracing (รอยการทำงาน) อัตราสำเร็จ ต้นทุนและเวลา และ regression (งานที่เคยผ่าน ยังผ่านอยู่ไหม) ก่อนจะเรียกว่า verified result · *ในฉากของเรา:* ทุกตัวเลขในคำตอบต้องตรงกับ POS และรู้ว่าแต่ละคำถามใช้เงินกี่บาท

**คำช่วยจำ:** วนจนผ่าน · โมเดลชิ้นเดียว · วัดก่อนส่ง

### ระวัง
- ภาพวาดทีม supervisor กับ specialist ห้าตัวไว้เป็นส่วนมาตรฐาน งานส่วนใหญ่เริ่มด้วย agent ตัวเดียวพร้อมเครื่องมือดี ๆ ได้ แยกทีมเมื่อวัดแล้วว่าตัวเดียวไม่พอ (ความเห็น)
- "Reflect" ถ้าให้โมเดลตัวเดิมตรวจตัวเอง มักผ่านง่ายเกินไป ตัวตรวจที่ดีคือของภายนอก เช่น ยอดที่ต้องตรงกับระบบ หรือ test ที่รันได้

### เล่าต่อใน 1 นาที
> chatbot ตอบครั้งเดียวแล้วหยุด agent ที่ใช้ได้จริงทำงานเป็นวง อ่านเป้า วางแผน ลงมือ ดูผล แล้วเทียบกับเป้า ถ้ายังไม่ได้ก็วนใหม่ สมมติผู้จัดการถามว่าทำไมยอดเชียงใหม่ลด รอบแรก agent ได้แค่ยอดขาย ยังไม่ตอบคำว่าทำไม มันก็วนไปดูสต็อกกับโปรโมชันต่อ แต่วงนี้อย่างเดียวไม่พอ ต้องมีความจำงานเก่า สิทธิ์ที่จำกัด คนอนุมัติก่อนส่งเรื่องสำคัญ และการวัดต้นทุนกับความถูกต้องทุกครั้ง ผู้เขียนภาพเลยบอกว่าโมเดลเป็นแค่ชิ้นเดียวของทั้งระบบ ผลที่ส่งให้ผู้ใช้ต้องเป็นผลที่ตรวจแล้ว

### ทำพรุ่งนี้
หัวหน้าทีมที่ดูแล agent หรือ chatbot ตัวใดตัวหนึ่ง เขียนว่า "งานนี้ถือว่าเสร็จเมื่อ ___" หนึ่งบรรทัด ถ้าเขียนไม่ได้ agent ก็ยังไม่มีจุดให้ Reflect เทียบ

---

## เจาะลึก
### โครงของต้นฉบับ
Environment + User Request → Context & Memory · Goal Understanding → **Agent Loop** (Perceive → Plan → Act → Observe → Reflect, วนถ้ายังไม่เสร็จ) → Action Layer · Safety Controls → Supervisor Agent → Specialist Team → Monitor & Evaluate · Frameworks & Protocols → **VERIFIED RESULT** → ส่งให้ผู้ใช้ (ป้ายครบอยู่ใน "ถ้อยคำจากต้นฉบับ")

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับพูด | เราตีความ |
|---|---|
| agent ส่วนใหญ่เป็นแค่ prompt กับ tool call ครั้งเดียว (เรียบเรียง) | ถ้าไม่มีเงื่อนไข "เสร็จ" ที่ตรวจได้ ก็ยังเป็น chatbot ที่เรียกเครื่องมือได้ |
| ระบบต้องทำต่อจนเสร็จ แล้วตรวจว่าตอบถูกไหม (เรียบเรียง) | จุดตรวจต้องอยู่นอกโมเดล จึงจะเชื่อได้ |
| safety, memory, tools, monitoring สำคัญพอ ๆ กับโมเดล หรือมากกว่า (เรียบเรียง) | งบและเวลาส่วนใหญ่จะไปอยู่ที่ชิ้นรอบโมเดล ([[2026-12-13-hidden-costs-of-ai-eight-layers]]) (อนุมาน) |
| Safety Controls อยู่แถวเดียวกับ Action Layer | การกระทำทุกอย่างต้องผ่านสิทธิ์และการอนุมัติก่อนถึงระบบจริง |

### มุมวิพากษ์
- ภาพเรียงทุกอย่างเป็นเส้นตรงลงมา แต่ในระบบจริง safety และ monitoring คลุมทุกจังหวะของวง ไม่ได้อยู่หลัง Observe (ความเห็น)
- ไม่บอกว่าวงหยุดเมื่อไรถ้าไม่สำเร็จ เช่น จำกัดจำนวนรอบ งบ หรือส่งต่อให้คน ([[2026-12-08-self-verifying-agent-anatomy]] เติมส่วนนี้)
- รายชื่อ framework เปลี่ยนเร็ว ควรมองเป็นตัวอย่างของเครื่องมือในแต่ละแบบ
- เป็นภาพสรุปเพื่อการเรียนรู้ ไม่มีกรณีศึกษาหรือตัวเลขรองรับ

### นำไปใช้
- **เจ้าของกระบวนการ** · ตัดสินว่างานไหน "เสร็จ" แปลว่าอะไร · วัดอัตรางานที่ผ่านการตรวจรอบแรก (ต้องวัดก่อน)
- **ทีม IT/ความเสี่ยง** · ตัดสินว่าการกระทำไหนต้องมีคนอนุมัติ · วัดจำนวนครั้งที่ agent ถูกกันไม่ให้ทำ และเหตุผล (ต้องวัดก่อน)
- **ผู้สนับสนุนงบ** · ตัดสินว่าไปต่อหรือหยุด · วัดต้นทุนต่องานที่สำเร็จ เทียบกับคนทำ (baseline ต้องวัดก่อน)

### คนฟังอาจถาม
- **ต้องมีครบทุกกล่องตั้งแต่วันแรกไหม** → ไม่ต้อง เริ่มที่วง + สิทธิ์ + การวัด ส่วน multi-agent ค่อยเพิ่มเมื่อจำเป็น
- **Reflect ต่างจาก Observe อย่างไร** → Observe อ่านผลของเครื่องมือ Reflect ถามว่าผลนั้นทำให้ถึงเป้าหรือยัง
- **MCP กับ A2A ต่างกันอย่างไร** → MCP ต่อ agent กับเครื่องมือและข้อมูล A2A ต่อ agent กับ agent

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Reflect (agent loop) | จังหวะที่ agent เทียบผลกับเป้า แล้วตัดสินว่าจะจบหรือวนใหม่ | ถามตัวเองว่า "ได้ตามที่ถูกขอหรือยัง" | เป็นจุดที่คุณภาพถูกตัดสิน ก่อนถึงมือผู้ใช้ | ได้ยอดขายแล้ว แต่ยังตอบ "ทำไม" ไม่ได้ → วนต่อ | ให้โมเดลเดิมตรวจตัวเอง ผ่านง่ายเกินไป |
| Verified result | ผลที่ผ่านการตรวจกับเกณฑ์ภายนอกก่อนส่ง | คำตอบที่เช็กกับของจริงแล้ว | ลดงานแก้และความเสี่ยงจากคำตอบผิด | ตัวเลขในรายงานตรงกับ POS | ไม่กำหนดว่า "ตรวจ" กับอะไร |
| Output filter | ตัวกรองคำตอบก่อนออกจากระบบ | ด่านสุดท้ายก่อนถึงผู้ใช้ | กันข้อมูลลับหรือเนื้อหาผิดนโยบายรั่วออกไป | ปิดเลขบัญชีลูกค้าในคำตอบ | คิดว่ากรองขาออกพอ แล้วไม่คุมสิทธิ์ขาเข้า |
| Regression (agent eval) | ทดสอบว่างานที่เคยผ่าน ยังผ่านหลังแก้ prompt หรือเปลี่ยนโมเดล | กันของเก่าพังตอนแก้ของใหม่ | เปลี่ยนโมเดลได้โดยไม่เสี่ยงคุณภาพตก | ชุดคำถาม 50 ข้อรันทุกครั้งที่แก้ | ไม่มีชุดทดสอบ เลยรู้ตอนผู้ใช้บ่น |

**คำที่มีอยู่แล้ว:** [[glossary#Agent loop]] — ภาพนี้แยกจังหวะ Reflect ชัด · [[glossary#Supervisor-worker architecture]] — ทีมห้าบทบาท Planner/Researcher/Coder/Reviewer/Executor · [[glossary#MCP (Model Context Protocol)]] · [[glossary#A2A (Agent2Agent)]]

## ทบทวนความจำ
1. agent loop ในภาพมีกี่จังหวะ อะไรบ้าง → ห้า: Perceive → Plan → Act → Observe → Reflect
2. Reflect ต่างจาก Observe อย่างไร → Observe อ่านผลเครื่องมือ Reflect เทียบผลกับเป้าแล้วตัดสินว่าจบหรือวน
3. Safety Controls สี่อย่างในภาพคือ → Permissions · Sandbox · Approval · Output filter
4. Monitor & Evaluate วัดอะไร → Tracing · Success · Cost·latency · Regression
5. กับดักของการให้ agent ตรวจตัวเองคือ → ผ่านง่ายเกินไป ต้องใช้ตัวตรวจภายนอก

## เชื่อมโยง
- [[2026-12-08-agentic-loop-architecture-nine-parts]] — วงเดียวกัน แต่ย้ำว่าตัวตรวจภายนอกเป็นคนตัดสินว่าจบ
- [[2026-11-30-agentic-ai-complete-course]] — วง perceive→think→act→observe (ReAct) ที่ภาพนี้เติม Reflect
- [[2026-12-08-production-agentic-reference-architecture]] — Planner/Research/Validator ใต้ guardrails แบบเดียวกับทีม specialist
- [[2026-12-08-self-verifying-agent-anatomy]] — เติมส่วนที่ภาพไม่บอก: หยุดเมื่อไร ส่งคนเมื่อไร
- [[2026-11-24-four-agentic-loops]] — ใครเริ่มวงและคนอยู่ตรงไหนในวง
- [[2026-12-13-hidden-costs-of-ai-eight-layers]] — ต้นทุนของชิ้นรอบโมเดล
- [[2026-12-16-ontology-agentic-rag-vs-agentic-rag]] — วง agent และ verified result ที่ภาพนี้เติมชั้นความหมาย

## ภาคผนวก
### โครงสร้างภาพ
บนลงล่าง: สองกล่องบน (Environment · User Request) → สองแถบ (Context & Memory ส้ม · Goal Understanding น้ำเงิน) → วง Agent Loop ตรงกลาง → Action Layer (เขียว) · Safety Controls (น้ำเงิน) → Supervisor → Specialist Team (ส้ม) → Monitor & Evaluate (เขียว) · Frameworks & Protocols (น้ำเงิน) → VERIFIED RESULT · เส้นซ้าย "If the task is not done, iterate again" · เส้นขวา "Deliver result to user"

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| MCP (ของ Anthropic) อยู่ใต้ Agentic AI Foundation ของ Linux Foundation ตั้งแต่ ธ.ค. 2025 | ✅ ยืนยัน | ประกาศ LF + บล็อก MCP: [linuxfoundation.org](https://www.linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation) · [blog.modelcontextprotocol.io](https://blog.modelcontextprotocol.io/posts/2025-12-09-mcp-joins-agentic-ai-foundation/) |
| A2A (ของ Google) ถูกยกให้ Linux Foundation · MCP ต่อเครื่องมือ A2A ต่อ agent | ✅ ยืนยัน | ข่าว: [thenewstack.io](https://thenewstack.io/google-donates-the-agent2agent-protocol-to-the-linux-foundation/) |
| "Agents SDK" ในภาพ — OpenAI Agents SDK เปิดตัว มี.ค. 2025 | ⚠️ ภาพไม่ระบุค่าย ไอคอนอาจเป็นของค่ายอื่น (อนุมาน) | ข่าว: [infoq.com](https://www.infoq.com/news/2025/03/openai-responses-api-agents-sdk) |
| ระบบส่วนใหญ่เป็นแค่ prompt กับ tool call ครั้งเดียว | ⚠️ ความเห็นผู้เขียน ไม่มีตัวเลข | — |

### แหล่งอ้างอิง
- Sivasankar Natarajan (Shiva.bytes) — "Agentic AI Workflow Every AI Engineer Should Know" (ภาพ + โพสต์ที่ผู้ใช้แนบ)

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว:**
- Title: AGENTIC AI WORKFLOW EVERY AI ENGINEER SHOULD KNOW · Sivasankar Natarajan · Driving Smarter Outcomes with AI, Cloud & Data
- Subtitle: How an AI agent turns a request into a verified result
- Environment: Apps · Data · APIs → Context & Memory: Session · Long-term · Vector DB · Graph
- User Request: task · intent → Goal Understanding: Intent · Instructions · Constraints · Inputs
- Agent Loop: Perceive (Read goal + context) → Plan (Decide next step) → Act (Call a tool) → Observe (Read the result) → Reflect (Check vs. goal)
- Left: If the task is not done, iterate again · Right: Deliver result to user
- Action Layer: Web search · Run code · Browser · APIs · MCP
- Safety Controls: Permissions · Sandbox · Approval · Output filter
- Supervisor Agent → Specialist Team: Planner · Researcher · Coder · Reviewer · Executor
- Monitor & Evaluate: Tracing · Success · Cost · latency · Regression
- Frameworks & Protocols: LangGraph · CrewAI · Agents SDK · MCP · A2A
- Bottom: VERIFIED RESULT

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `just a prompt and one tool call` — แปล: agent ส่วนใหญ่เป็นแค่ prompt กับเรียกเครื่องมือครั้งเดียว
2. `keeps going until the job is actually done` — แปล: ทำต่อจนงานเสร็จจริง
3. `checks whether it got the answer right` — แปล: ตรวจว่าตอบถูกไหม
4. `the model is only one piece of the puzzle` — แปล: โมเดลเป็นแค่ชิ้นเดียว

**อ้างตรง:** "A chatbot replies once and stops."

**อ้างอิง:** Sivasankar Natarajan (Shiva.bytes) · Agentic AI Workflow Every AI Engineer Should Know · โพสต์ (ไม่มีลิงก์ในที่แนบ) · ไม่ระบุวันที่
