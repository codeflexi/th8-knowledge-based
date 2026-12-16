---
title: กายวิภาค AI agent 10 ส่วน — LLM เป็นแค่หนึ่งกล่อง ที่เหลือคือท่อ (AI Coach John)
source: Infographic "Anatomy of an AI agent — One request travels the loop through all 10 parts" — AI Coach John (PROITBRIDGE) — LinkedIn post + infographic (แนบโดยผู้ใช้)
source_date: unknown
captured: 2026-12-13
type: infographic
tags: [#agentic-AI, #agent-architecture, #guardrails, #observability]
related: [[2026-12-08-anatomy-of-an-ai-agent]], [[2026-12-08-ai-agent-eight-layer-stack]], [[2026-12-04-context-engineering-one-page]], [[2026-12-13-defense-in-depth-autonomous-agents]], [[2026-12-13-should-this-task-be-an-ai-agent]], [[2026-12-13-eval-engineering-101]], [[2026-12-13-openai-azure-agentic-architecture]], [[2026-12-13-nine-agentic-concepts-leaders]], [[2026-12-14-atlas-ai-fde-architecture]]
---

# กายวิภาค AI agent 10 ส่วน — LLM เป็นแค่หนึ่งกล่อง ที่เหลือคือท่อ

**Replica TH8 theme:** [2026-12-13-agent-10-parts-th8.html](../assets/2026-12-13-agent-10-parts-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-agent-10-parts-th8.html)

**Infographic:** [2026-12-13-agent-10-parts-infographic.html](../assets/2026-12-13-agent-10-parts-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-agent-10-parts-infographic.html)

## คำถาม
AI agent ที่ทำงานจริงได้ ต้องมีอะไรนอกจาก LLM กับ prompt และทีมควรเริ่มสร้างส่วนไหนก่อน

## เข้าใจใน 2 นาที
**ฉาก (ดัดแปลงจากตัวอย่างในภาพ):** พนักงานบริษัทหนึ่งพิมพ์ใน Teams ว่า "จองตั๋วเครื่องบินไปเชียงใหม่ศุกร์หน้า ไม่เกิน 4,000 บาท แล้วใส่ปฏิทินให้ด้วย" คำขอนี้วิ่งผ่านสิบส่วน: ช่องทางรับคำขอ → gateway เช็กว่าใครถาม มีสิทธิ์จองไหม งบเท่าไร → orchestrator วางแผน (ค้น → เลือก → จอง → ใส่ปฏิทิน) และหยุดเมื่อเสร็จหรือครบจำนวนขั้นสูงสุด → ประกอบ context (prompt เครื่องมือ ข้อเท็จจริง ประวัติ) ให้พอดีหน้าต่าง → ดึงความจำว่าชอบที่นั่งริมทางเดินและบินจากดอนเมือง → ค้นนโยบายการเดินทางของบริษัท → เรียกเครื่องมือค้นเที่ยวบินและจอง → ส่งงานจ่ายเงินให้ agent เฉพาะทาง → guardrails ตรวจราคาก่อนจองและขอคนอนุมัติ → ตอบกลับช่องทางเดิม

**แก่น:** LLM เป็นหนึ่งในสิบส่วน อีกเก้าส่วนคือระบบรอบตัวที่ให้ context สิทธิ์ เครื่องมือ และการตรวจ และยังมีอีกสามอย่างครอบทั้งหมด: observability (ตามทุกขั้น) · evals (ทดสอบก่อนและหลังปล่อย) · runtime (ที่ agent ทำงาน) ผู้เขียนย้ำว่าไม่ใช่ทุก agent ต้องมีครบทุกส่วน ให้เริ่มจากงาน แล้วเติมส่วนที่งานต้องการ

### 3 เรื่องที่ต้องจำ
1. **สิบส่วน แต่ละส่วนมีอาการพังของตัวเอง** — ภาพใส่ ✗ ใต้ทุกส่วน: ไม่มี gateway → ค่าใช้จ่ายบานปลาย · context ล้น → ข้อเท็จจริงหลุด · ไม่มีความจำ → ถามสนามบินบ้านซ้ำ · ไม่มี RAG → เดานโยบายการเดินทาง · มีแต่คุยไม่มีเครื่องมือ → คุยได้แต่ทำไม่ได้ · prompt เดียวทำทุกอย่าง → แทน multi-agent · ใช้โมเดลใหญ่ทุกขั้น → ช้าและแพง · ไม่มี guardrails → จองชั้นธุรกิจราคาสูง ในฉาก: ถ้าไม่มีนโยบายการเดินทางให้ค้น agent อาจจองเกินสิทธิ์
2. **ตัวที่ตัดสินว่าไปต่อหรือหยุดคือ orchestrator ไม่ใช่โมเดล** — วง plan → act → observe ต้องมีเงื่อนไขหยุด (เสร็จ หรือครบจำนวนขั้น) และ router เลือกโมเดล: วางแผนใช้โมเดลใหญ่ ดึงข้อมูลใช้โมเดลเล็กเร็ว ในฉาก: งานเดียว 7 ขั้น 4 เครื่องมือ (ตัวเลขประกอบภาพ)
3. **สามอย่างครอบทั้งหมด** — observability เก็บ trace ทุกขั้นพร้อมเวลาและต้นทุน · evals มีชุดทดสอบ offline, LLM judge และการให้คะแนนออนไลน์ · runtime คือ sandbox, state และ agent หลายตัว ในฉาก: ถ้า agent จองผิด ต้องย้อนดู trace ได้ว่าพลาดขั้นไหน

### เล่าต่อใน 1 นาที
"AI agent ไม่ใช่ LLM กับ prompt สมมติสั่งให้จองตั๋วไปเชียงใหม่ไม่เกิน 4,000 บาท คำขอวิ่งผ่านสิบส่วน: ช่องทาง gateway ตรวจสิทธิ์และงบ orchestrator วางแผนและรู้ว่าเมื่อไรต้องหยุด context ความจำ นโยบายบริษัท เครื่องมือจองจริง agent เฉพาะทาง guardrails ขอคนอนุมัติ แล้วตอบกลับ LLM เป็นแค่หนึ่งกล่อง และต้องมี trace, evals, runtime ครอบทั้งหมด ไม่ต้องมีครบทุกส่วนตั้งแต่วันแรก เริ่มจากงาน แล้วเติมที่ขาด"

### ทำพรุ่งนี้
เอา agent หรือ chatbot ที่ทีมมีอยู่ ไล่เช็กสิบส่วนว่ามีส่วนไหนบ้าง แล้วดูอาการพังในภาพว่าเคยเจอข้อไหน

## เจาะลึก

### สิบส่วนและอาการพัง (ตามภาพ)
| # | ส่วน | ทำอะไร | ตัวอย่างเครื่องมือในภาพ | ถ้าขาด |
|---|---|---|---|---|
| 01 | Interface / channel | รับคำขอ | chat UI · Slack · voice | — |
| 02 | Gateway + identity | ยืนยันตัวตน จำกัดการใช้ สิทธิ์ | LiteLLM · Kong AI Gateway | ใช้จ่ายไม่จำกัด |
| 03 | Orchestrator | วง plan → act → observe หยุดเมื่อเสร็จหรือครบขั้น | LangGraph · OpenAI Agents SDK | — |
| 04 | Model(s) | โมเดลใหญ่ + โมเดลเล็กเร็ว | GPT · Claude · Gemini | ช้าและแพงทุกขั้น |
| 05 | Context assembly | ใส่ทุกอย่างให้พอดีหน้าต่าง | system prompt · tool list | ล้นแล้วข้อเท็จจริงหลุด |
| 06 | Memory | ข้อเท็จจริงในเซสชันและระยะยาว | Mem0 · Letta | ถามซ้ำ |
| 07 | Knowledge / RAG | ค้นเอกสารแล้วจัดอันดับ | pgvector · OpenSearch | เดานโยบาย |
| 08 | Tools + actions | function call, MCP, API | MCP · REST APIs | คุยได้แต่ทำไม่ได้ |
| 09 | Multi-agent | ส่งงานให้ agent เฉพาะทาง | A2A protocol · sub-agents | prompt เดียวทำทุกงาน |
| 10 | Guardrails | ตรวจขาเข้า เครื่องมือ ขาออก | NeMo Guardrails · Llama Guard | จองชั้นธุรกิจแพง |
| ครอบ | Observability · Evals · Runtime | trace · ทดสอบ · ที่รัน | Langfuse, LangSmith, Datadog, OTel GenAI · Ragas, DeepEval, promptfoo, Braintrust · AgentCore Runtime, k8s, Agent Runtime (Google), Foundry Agent Service | — |

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| The LLM is one box out of ten. The rest is plumbing. | งบและเวลาส่วนใหญ่ของโครงการ agent จะไปอยู่ที่ "ท่อ" ไม่ใช่โมเดล ควรวางแผนตั้งแต่ต้น (อนุมาน) |
| Not every agent needs every component | ส่วนที่ควรมีตั้งแต่วันแรกสำหรับงานที่ลงมือได้คือ gateway, guardrails และ observability (ความเห็น) |
| Guardrails: "$362?" Approve | การขอคนอนุมัติควรผูกกับเงื่อนไข เช่น เกินงบหรือเกินสิทธิ์ ไม่ใช่ทุกครั้ง (อนุมาน) |

### มุมวิพากษ์
- ตัวเลขในภาพ (AA 1123, $362, 6.1K tokens, 7 ขั้น 6.2 วินาที, $0.04 ต่อรอบ) เป็นภาพประกอบตามที่ภาพระบุเอง
- รายชื่อเครื่องมือเป็นตัวอย่าง เปลี่ยนเร็ว ควรตรวจความทันสมัยก่อนเลือก (ใช้ freshness-check)
- ภาพจัดให้ guardrails เป็นส่วนที่ 10 แต่ในทางปฏิบัติด่านควรอยู่หลายจุด (ขาเข้า ก่อนเรียกเครื่องมือ ขาออก) ดู [[2026-12-13-defense-in-depth-autonomous-agents]]
- ข้อดี: ใช้คำขอเดียววิ่งผ่านทุกส่วน ทำให้เห็นว่าแต่ละส่วนมีไว้ทำไม

### นำไปใช้
- **AI platform lead** · ตัดสินว่าส่วนไหนเป็นของกลางทุก agent (gateway, observability, runtime) · วัดจำนวน agent ที่ใช้ของกลางร่วม
- **เจ้าของ use case** · ตัดสินว่างานต้องการส่วนไหนบ้าง · วัดอัตรางานสำเร็จและอัตราที่ต้องส่งคน (ต้องวัดก่อน)
- **Security / risk** · ตัดสินเงื่อนไขที่ต้องขออนุมัติ · วัดจำนวนการกระทำที่ถูก guardrails บล็อก

### คนฟังอาจถาม
1. Gateway ต่างจาก guardrails อย่างไร → gateway คุมใครเข้าถึงอะไรและใช้ได้เท่าไร guardrails ตรวจเนื้อหาและการกระทำในแต่ละขั้น
2. Memory ต่างจาก RAG อย่างไร → memory จำเรื่องของผู้ใช้หรือเซสชัน RAG ค้นความรู้ขององค์กร เช่น นโยบาย
3. ต้องใช้ multi-agent ตั้งแต่แรกไหม → ไม่จำเป็น ใช้เมื่อการแยกงานช่วยจริง ภาพเขียนว่า "เมื่อการมอบหมายเพิ่มคุณค่า"

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Context assembly | การประกอบ prompt เครื่องมือ ข้อเท็จจริง และประวัติให้พอดีหน้าต่างโมเดล | จัดกระเป๋าให้ปิดได้ | คุณภาพคำตอบขึ้นกับสิ่งที่ใส่ | 6.1K tokens พอดีหน้าต่าง | ใส่ทุกอย่างจนข้อเท็จจริงหลุด |
| Model router | ส่งแต่ละขั้นไปโมเดลที่เหมาะ | ใช้คนให้ตรงงาน | ลดต้นทุนและเวลา | วางแผนใช้โมเดลใหญ่ ดึงข้อมูลใช้โมเดลเล็ก | ใช้โมเดลใหญ่ทุกขั้น |
| Stopping rule | เงื่อนไขหยุดวง agent | รู้ว่าเมื่อไรพอ | กันวนไม่จบและค่าใช้จ่ายบาน | หยุดเมื่อเสร็จหรือครบจำนวนขั้น | ไม่มีเพดานขั้น |

[[glossary#AI gateway]] · [[glossary#Observability]] · [[glossary#RAG (retrieval-augmented generation)]] · [[glossary#Multi-agent system (MAS) / Orchestrator]] · [[glossary#Context engineering]]

## ทบทวนความจำ
1. สิบส่วนของ agent ในภาพคืออะไร → interface · gateway + identity · orchestrator · models · context assembly · memory · knowledge/RAG · tools + actions · multi-agent · guardrails
2. สามอย่างที่ครอบทั้งหมดคืออะไร → observability · evals · runtime
3. ไม่มี gateway จะเกิดอะไร → ค่าใช้จ่ายบานปลายเพราะไม่มีการจำกัด
4. orchestrator ต้องมีอะไรเสมอ → เงื่อนไขหยุด (เสร็จ หรือครบจำนวนขั้นสูงสุด)
5. บทเรียนหลักของภาพคืออะไร → LLM เป็นหนึ่งในสิบกล่อง ระบบรอบตัวให้ context และการควบคุม เริ่มจากงานแล้วเติมส่วนที่ต้องการ

## เชื่อมโยง
- [[2026-12-08-anatomy-of-an-ai-agent]] — กายวิภาค agent อีกภาพ (วงคิด ความจำ เครื่องมือ ด่านตรวจ)
- [[2026-12-08-ai-agent-eight-layer-stack]] — stack แปดชั้น
- [[2026-12-04-context-engineering-one-page]] — context engineering
- [[2026-12-13-defense-in-depth-autonomous-agents]] — ด่านหลายชั้น
- [[2026-12-13-should-this-task-be-an-ai-agent]] — งานนี้ควรเป็น agent ไหม
- [[2026-12-13-eval-engineering-101]] — สิบส่วนของ agent
- [[2026-12-13-openai-azure-agentic-architecture]] — สิบส่วนของ agent
- [[2026-12-13-nine-agentic-concepts-leaders]] — กายวิภาค agent สิบส่วน
- [[2026-12-14-atlas-ai-fde-architecture]] — สิบส่วนของ agent

## ภาคผนวก
### โครงสร้างภาพ
พื้นขาว หัว "Anatomy of an AI agent" (AI agent สีน้ำเงิน) · รอง "One request travels the loop through all 10 parts" · กรอบเส้นประใหญ่ล้อมสิบการ์ด: 01 ซ้ายบน (กรอบน้ำเงินเข้ม) 02 กลางบน Reply ขวาบน · 05–07 คอลัมน์ซ้าย 08, 09, 04 คอลัมน์ขวา · วงกลางใหญ่ 03 Orchestrator (plan → act → observe รอบ LLM, "the LLM: 1 part of 10") · 10 Guardrails กลางล่างพร้อมโล่ · แถบ "wrapped around all 10 parts" แล้วสามการ์ด Observability · Evals · Runtime / deploy · แถบน้ำเงินอ่อน "The LLM is one box out of ten. The rest is plumbing." · ที่มา · ท้าย AI Coach John พร้อมรูป (ไม่ทำซ้ำ) และโลโก้ PROITBRIDGE (ไม่ทำซ้ำ)

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง |
|---|---|---|
| LiteLLM และ Kong AI Gateway เป็น AI gateway | ✅ ยืนยัน | [Kong: Kong AI Gateway vs LiteLLM](https://konghq.com/blog/enterprise/kong-ai-gateway-vs-litellm) |
| Amazon Bedrock AgentCore มี runtime, memory และ tool execution (เปิดตัว 2025) | ✅ ยืนยัน (แหล่งรอง) | [Atlan](https://atlan.com/know/litellm-vs-portkey-vs-bedrock-gateway/) |
| OpenTelemetry มี semantic conventions สำหรับ GenAI agent spans | ✅ ยืนยันในรอบก่อนของเซสชันนี้ สถานะ spec ยังเป็น "Development" | — |
| ตัวเลขเที่ยวบิน ราคา tokens trace ต้นทุน | ⚠️ ภาพระบุเองว่าเป็นภาพประกอบ | — |

## ถ้อยคำจากต้นฉบับ
- หัว: "Anatomy of an AI agent" · "One request travels the loop through all 10 parts"
- 01 Interface / channel: "Book me a flight to Austin next Friday under $400 and put it in my calendar." · chat UI · Slack · voice
- 02 Gateway + identity: Auth, limits, permissions · LiteLLM · Kong AI Gateway · auth ✓ can_book_travel · budget ✓ · ✗ no limits: runaway spend
- Reply · same channel: "Booked AA 1123 · $362 added to calendar" · via chat UI · sess s_42 · 7 steps · 6.2 s
- 03 Orchestrator "the agent loop — stops when done or at max steps": LangGraph · OpenAI Agents SDK · plan: search → pick → book → calendar · วง plan / act / observe รอบ LLM · "the LLM: 1 part of 10"
- 05 Context assembly "Fits it all in the window": system prompt · tool list · prompt+tools+facts+hist fits in 6.1K tokens · ✗ overflow: facts dropped
- 06 Memory "Session + long-term facts": Mem0 · Letta · recall: aisle seat, home airport SFO · ✗ re-asks your home airport
- 07 Knowledge / RAG "Search docs, then rerank": pgvector · OpenSearch · hit: travel_policy.pdf "economy under $500" · ✗ guesses the travel policy
- 08 Tools + actions "Function calls, MCP, APIs": MCP · REST APIs · search_flights → 3 fares · book_flight · add_event · ✗ can talk, can't act
- 09 Multi-agent "Hand off to a specialist": A2A protocol · sub-agents · handoff → payments agent, charge card · receipt · ✗ one prompt does every job
- 04 Model(s) "1 part of 10" "Big LLM + small fast model": GPT · Claude · Gemini · small fast model · router: plan → big LLM, extract → small model · ✗ slow + pricey every step
- 10 Guardrails "in · tool · out checks": NeMo Guardrails · Llama Guard · injection ✓ PII ✓ "$362?" Approve · ✗ books $2,000 biz
- "↓ WRAPPED AROUND ALL 10 PARTS": Observability "Trace every step" (Langfuse · LangSmith · Datadog · OTel GenAI · 7 steps · 4 tools · $0.04 · 6.2 s/run) · Evals "Test before + after ship" (Ragas · DeepEval · promptfoo · Braintrust · test set · LLM judge · online · offline sets + live scoring) · Runtime / deploy "Where the agent runs" (agent ×3 · sandbox · state · AgentCore Runtime · k8s · Agent Runtime (Google) · Foundry Agent Service)
- แถบ: "The LLM is one box out of ten. The rest is plumbing."
- ที่มาในภาพ: Anthropic "Building effective agents"; OpenAI Agents SDK, Google ADK, LangGraph docs; OpenTelemetry GenAI semantic conventions. "Flight, price, tokens, trace and cost values are illustrative. Tools are examples per part. Logos belong to their owners."
- ท้าย: AI Coach John · Follow · PROITBRIDGE "Strive For Better Future" · Repost
