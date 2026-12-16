---
title: สถาปัตยกรรม AI Agent ระดับองค์กร 7 ชั้น — LLM ให้ความฉลาด สถาปัตยกรรมรอบมันให้ความน่าเชื่อถือ
source: "7-Layer Enterprise AI Agent Architecture — A production-ready blueprint to design, build, and scale AI Agents" (infographic + โพสต์ LinkedIn) — ผู้เขียนไม่ระบุในข้อความที่ได้รับ — ไม่มีลิงก์
source_date: unknown (ยังอ้าง GPT-4.1 และ Semantic Kernel)
captured: 2026-11-23
type: infographic
tags: [#ai-architecture, #ai-agents, #system-design, #mcp, #orchestration]
related: [[2026-11-16-ai-agent-reference-architecture]], [[2026-11-23-nine-ai-concepts-before-buying]], [[2026-11-23-zero-trust-ai-agents-reference]], [[2026-11-23-kafka-llm-event-driven-backbone]], [[2026-11-23-gartner-boat-orchestration]], [[2026-11-20-ai-agent-cost-context-engineering]], [[2026-12-04-ai-enabled-ea-practice]], [[2026-12-16-seven-layers-of-agentic-ai]]
---

# สถาปัตยกรรม AI Agent ระดับองค์กร 7 ชั้น — LLM ให้ความฉลาด สถาปัตยกรรมรอบมันให้ความน่าเชื่อถือ

**Infographic:** [seven-layer-enterprise-ai-agent-architecture.html](../assets/seven-layer-enterprise-ai-agent-architecture.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

**Replica:** [seven-layer-enterprise-ai-agent-architecture-replica.html](../assets/seven-layer-enterprise-ai-agent-architecture-replica.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

<!-- ═══ ชั้น 1: สรุปหน้าเดียว ═══ -->
## สรุปหน้าเดียว
**แก่นในประโยคเดียว:** AI agent ระดับองค์กรไม่ใช่แค่ LLM ต่อกับเครื่องมือ ต้องแยกเรื่องการคิด การประสานงาน ความจำ และการลงมือออกจากกันเป็นชั้น แล้วครอบด้วยความปลอดภัย guardrail การสังเกตการณ์ การประเมิน ความทนทาน และต้นทุน

**ภาพเปรียบ:** เหมือนร้านอาหารเครือใหญ่ พ่อครัวเก่ง (LLM) อย่างเดียวเปิดสาขาไม่ได้ ต้องมีหน้าร้านรับออเดอร์ (interface) หัวหน้าครัวแบ่งงาน (orchestration) สมุดบันทึกออเดอร์ค้าง (memory) เครื่องมือครัว (tools) สูตรและมาตรฐานของเครือ (configuration) และตัวอาคารกับระบบไฟ (infrastructure) แล้วยังต้องมีสุขอนามัย การตรวจชิม และการคุมต้นทุนครอบทุกส่วน

**จำ 3 ข้อ**
1. **7 ชั้นจากล่างขึ้นบน** — Infrastructure → Configuration → Model → Tool & Action → Memory & State → Orchestration → Interface
2. **แยกเรื่องให้ขาด** — การคิด (model) การประสาน (orchestration) ความจำ (memory) และการลงมือ (tools) เป็นคนละเรื่อง เปลี่ยนชิ้นหนึ่งไม่ต้องรื้อทั้งระบบ
3. **6 ความสามารถครอบทุกชั้น** — security & access control · guardrails & responsible AI · observability · evaluation & continuous improvement · reliability (retry, checkpoint) · cost & performance (model routing, caching, batching)

**คำช่วยจำ:** "คิด · ประสาน · จำ · ลงมือ — แยกกัน แล้วครอบด้วยหกเรื่อง"

**ภาพรวมเป็นขั้นตอน (ตัวอย่างจัดซื้อ):** รับคำขอ (Interface) → โหลดนโยบาย (Configuration) → ตีความและวางแผน (Model) → ดึงข้อมูลผู้ขายจาก SAP เทียบใบเสนอราคา (Tool) → เก็บสถานะงาน (Memory) → ประเมิน ตรวจนโยบาย ขออนุมัติ (Orchestration) → ส่งผลลัพธ์ (Interface)

**Think on Your Feet (60–90 วินาที)** — โครง: ปัญหา → สาเหตุ → ทางแก้
> หลายทีมทำ agent ต้นแบบได้ในสัปดาห์เดียว เอา LLM มาต่อเครื่องมือ แล้วก็ใช้ได้ แต่พอจะใช้จริงกลับติด เพราะทุกอย่างผูกอยู่ในโค้ดก้อนเดียว เปลี่ยนโมเดลก็กระทบเครื่องมือ ระบบล่มกลางงานก็ต้องเริ่มใหม่ และไม่มีใครเห็นว่า agent ทำอะไรไป ทางแก้คือแยกเป็นชั้น การคิด การประสาน ความจำ และการลงมือ อยู่คนละชั้น แล้วครอบด้วยความปลอดภัย การสังเกตการณ์ การประเมิน และการคุมต้นทุน LLM ให้ความฉลาด แต่สถาปัตยกรรมรอบมันให้ความน่าเชื่อถือ agent ตัวแรกขององค์กรคุณ ถ้าล่มกลางงาน กลับมาทำต่อได้ไหม

**ทำพรุ่งนี้ได้เลย:** เอา agent ที่มีอยู่หนึ่งตัว ไล่ทีละชั้นว่าแต่ละชั้นใช้อะไร และ 6 เรื่องที่ครอบ เรื่องไหนยังว่าง

**⚠️ ข้อควรระวัง:** รายชื่อเครื่องมือในภาพบางตัวเปลี่ยนสถานะแล้ว: Semantic Kernel อยู่ในโหมดดูแลรักษา Microsoft ให้ย้ายไป Microsoft Agent Framework (1.0 เม.ย. 2026) · Azure AI Foundry เปลี่ยนชื่อเป็น Microsoft Foundry · Langfuse ถูก ClickHouse ซื้อ (ม.ค. 2026 ยัง MIT) · GPT-4.1 ถูกถอดจาก ChatGPT แล้ว

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## ต้นฉบับพูดว่า vs ตีความ
**ตอบคำถาม:** agent ต้นแบบต่างจาก agent ระดับองค์กรตรงไหน · **ทำไมตอนนี้:** องค์กรเริ่มย้าย agent จาก demo ไปใช้งานจริงกับระบบหลักอย่าง SAP และ Jira

| ต้นฉบับพูดว่า | เราตีความว่า |
|---|---|
| การคิด การประสาน ความจำ และการลงมือ เป็นคนละเรื่องกัน | หลัก separation of concerns แบบเดิมของซอฟต์แวร์ ใช้กับ agent ได้ตรง ๆ |
| LLM ให้ความฉลาด สถาปัตยกรรมรอบมันให้ความน่าเชื่อถือ การควบคุม ความปลอดภัย และการขยาย | ความต่างระหว่าง prototype กับ production อยู่ที่ 6 ชั้นที่ไม่ใช่โมเดล และ 6 ความสามารถที่ครอบ |
| Model routing: โมเดลเล็กจัดประเภท โมเดลใหญ่ทำงานที่ต้องคิด | ต้นทุน token ลดได้มากจากการเลือกโมเดลให้ตรงงาน (อนุมาน) |
| Orchestration: supervisor-worker, retry, checkpoint, human approval | checkpoint ทำให้งานที่ยาวกลับมาทำต่อได้เมื่อระบบล่ม ไม่ต้องเริ่มใหม่ |
| ตัวอย่าง: agent จัดซื้อหาผู้ขาย เทียบราคา และเปิด purchase request | การ "เปิด PR" เป็นการกระทำที่มีผลทางเงิน ต้องผ่าน approval และสิทธิ์ต่ำสุดตาม Zero Trust (ความเห็น) |

## หลักการสำคัญ
1. **เปลี่ยนชั้นเดียวไม่ต้องรื้อทั้งหมด** — เปลี่ยนโมเดลโดยไม่แก้เครื่องมือ เปลี่ยน UI โดยไม่แก้ orchestration
2. **config แยกจากโค้ด** — prompt นโยบาย และค่าตั้งอยู่ในไฟล์ที่มี version แก้ได้โดยไม่ deploy ใหม่
3. **สถานะต้องอยู่นอกโมเดล** — โมเดลไม่จำอะไรข้ามรอบ ความจำต้องเก็บไว้ในชั้น memory
4. **6 เรื่องที่ครอบต้องออกแบบตั้งแต่แรก** — เติมทีหลังยากกว่ามาก

## เฟรมเวิร์ก
| ชั้น | หน้าที่ | ตัวอย่างในภาพ | สถานะ ณ 2026-11-23 (ตรวจแล้ว) |
|---|---|---|---|
| 7 Interface | ช่องทางที่ผู้ใช้และระบบติดต่อ | React, FastAPI, Teams, Slack | — |
| 6 Orchestration | วางแผน ส่งต่อ ประสานงานหลาย agent | LangGraph, CrewAI, Semantic Kernel | ⚠️ Semantic Kernel → Microsoft Agent Framework |
| 5 Memory & State | บริบท ประวัติ ความรู้ระยะยาว | Redis, PostgreSQL, Pinecone (โพสต์: FAISS, OpenSearch) | — |
| 4 Tool & Action | ลงมือและเชื่อมระบบองค์กร | MCP, REST API, SAP, Jira | ✅ MCP อยู่ใต้ Agentic AI Foundation |
| 3 Model | คิด วางแผน สร้างคำตอบ | OpenAI, Claude, Gemini, Llama (โพสต์: GPT-4.1) | ⚠️ GPT-4.1 ถอดจาก ChatGPT ก.พ. 2026 |
| 2 Configuration | พฤติกรรม prompt นโยบาย ค่าตั้ง | YAML, JSON, Langfuse, PromptLayer | ⚠️ Langfuse เป็นของ ClickHouse แล้ว |
| 1 Infrastructure | compute, deploy, ความปลอดภัย, observability | AWS, Azure, Kubernetes, Docker (โพสต์: Bedrock, Azure AI Foundry, Kafka, OTel) | ⚠️ Azure AI Foundry → Microsoft Foundry |

**6 ความสามารถที่ครอบ (Cross-Cutting):** Security & Access Control · Guardrails & Responsible AI · Observability (OTel, Prometheus) · Evaluation & Continuous Improvement (RAGAS, Langfuse) · Reliability (retries, checkpointing) · Cost & Performance Optimization (model routing, caching, batching)

**วาง 7 ชั้นนี้กับโน้ตอื่นในคลัง (ความเห็น):** ชั้น 4–6 คือที่ 6 control ของ Zero Trust ทำงาน · 9 คำก่อนซื้อ AI กระจายอยู่ในชั้น 2 (harness), 4 (MCP), 6 (agent loop, subagents, scheduled task) และ cross-cutting (guardrails, evals, logs, tokens) · Kafka คือส่วนหนึ่งของชั้น 1 · BOAT คือชั้น 6 ที่รวม BPMN และ DMN เข้ามา

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Supervisor-worker architecture | agent หัวหน้าแตกงานและส่งต่อให้ agent ลูกที่ถนัดแต่ละเรื่อง แล้วรวมผล | หัวหน้าครัวแบ่งงานให้สถานีทอด ต้ม ย่าง | งานซับซ้อนแบ่งได้ แต่ละ agent ปรับปรุงแยกกันได้ | supervisor แตกเป็น หาผู้ขาย · เทียบราคา · ตรวจนโยบาย | แตก agent มากเกินจนต้นทุนและจุดพังเพิ่ม |
| Checkpointing (agent) | บันทึกสถานะของงาน agent เป็นระยะ เพื่อกลับมาทำต่อได้ | เกมที่เซฟไว้ ไฟดับก็เล่นต่อจากจุดเซฟ | งานยาวหรือรอคนอนุมัติไม่ต้องเริ่มใหม่เมื่อระบบล่ม | รอผู้จัดการอนุมัติ PR 2 วัน แล้วทำต่อจากจุดเดิม | เก็บสถานะไว้ในหน่วยความจำของโปรเซสอย่างเดียว |
| Agent configuration-as-code | เก็บ prompt นโยบาย ค่าตั้ง และการเลือกโมเดลไว้ในไฟล์ที่มี version แยกจากโค้ด | คู่มือร้านที่พิมพ์เป็นฉบับ ระบุวันใช้ | เปลี่ยนนโยบายได้เร็ว ย้อนกลับได้ ตรวจสอบได้ | procurement_policy.yaml ฉบับ v7 | แก้ prompt ตรงใน production โดยไม่มีบันทึก |
| Cross-cutting capability | ความสามารถที่ทุกชั้นต้องมี ไม่ได้อยู่ชั้นเดียว | ระบบดับเพลิงที่ต้องมีทุกชั้นของอาคาร | ถ้าเติมทีหลัง ต้องแก้ทุกชั้น | security, observability, eval, cost | ให้ทีมเดียวรับผิดชอบทั้งหมดโดยไม่มีมาตรฐานกลาง |

**คำที่มีอยู่แล้ว:** [[glossary#Model routing]] · [[glossary#Semantic memory]] · [[glossary#MCP (Model Context Protocol)]] · [[glossary#Multi-agent system (MAS) / Orchestrator]] · [[glossary#Harness (agent harness / model setup)]] — ชั้น 2 ของภาพนี้ · [[glossary#Evals]] · [[glossary#Observability]]

## มุมวิพากษ์
- รายชื่อเครื่องมือหมดอายุเร็ว ภาพนี้มีอย่างน้อย 4 จุดที่เปลี่ยนแล้ว (Semantic Kernel, Azure AI Foundry, Langfuse, GPT-4.1) ควรออกแบบตามหน้าที่ของชั้น แล้วเลือกเครื่องมือทีหลัง
- 7 ชั้นนี้เป็นมุมเทคนิค ไม่มีเรื่องใครมีสิทธิ์ตัดสินอะไร (decision rights) ตัวตนของ agent และ lineage ของข้อมูล ซึ่งต้องเติมจากโน้ต TOM, Zero Trust และ data lineage
- Security & Access Control อยู่ใน cross-cutting แต่ไม่ได้บอกว่า agent ใช้สิทธิ์ของใคร ซึ่งเป็นความเสี่ยงใหญ่ที่สุดของตัวอย่างจัดซื้อ
- สำหรับองค์กรไทย ช่องทาง interface ที่ใช้มากคือ LINE มากกว่า Slack และชั้น model ควรทดสอบภาษาไทย (เช่นโมเดลไทยอย่าง Typhoon) (ความเห็น)
- ไม่พูดถึงต้นทุนความซับซ้อน agent ตัวเดียวที่ใช้ภายในทีมอาจไม่ต้องครบ 7 ชั้นตั้งแต่วันแรก

## นำไปใช้
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง (รวมการไม่ทำ) | ตัวชี้วัด (baseline) |
|---|---|---|---|
| ออกแบบตามชั้น แล้วค่อยเลือกเครื่องมือ | Solution Architect | ผูกกับเครื่องมือที่หยุดพัฒนา | จำนวนชั้นที่เปลี่ยนเครื่องมือได้โดยไม่แก้ชั้นอื่น |
| แยก config และ prompt ออกจากโค้ด พร้อม version | Tech Lead | แก้ prompt แล้วพฤติกรรมเปลี่ยนโดยไม่มีบันทึก | % prompt ที่อยู่ใน version control |
| checkpoint สำหรับงานที่ยาวหรือรอคน | Platform team | ล่มกลางงานต้องเริ่มใหม่ หรือทำซ้ำ | % งานที่กลับมาทำต่อได้หลังล่ม |
| model routing ตามประเภทงาน | AI Engineer + FinOps | ใช้โมเดลใหญ่กับทุกงาน ต้นทุนบาน | ต้นทุนต่องานที่สำเร็จ (ต้องวัด baseline ก่อน) |

**ตัวอย่างในบริบทไทย (สมมติ):** บริษัทค้าปลีกไทยทำ agent จัดซื้อ พนักงานพิมพ์ใน LINE OA ว่า "หาผู้ขายถุงพลาสติกรีไซเคิล 3 ราย เทียบราคา แล้วเปิด PR" · ชั้น 2 โหลดนโยบายจัดซื้อฉบับล่าสุด · ชั้น 3 ใช้โมเดลเล็กจัดประเภทคำขอ โมเดลใหญ่วางแผน · ชั้น 4 ดึงข้อมูลผู้ขายจาก SAP ผ่าน MCP แบบอ่านอย่างเดียว · ชั้น 6 ตรวจว่ายอดเกินวงเงินของผู้ขอหรือไม่ ถ้าเกินส่งให้ผู้จัดการอนุมัติ และ checkpoint ไว้ระหว่างรอ · เมื่ออนุมัติแล้วจึงสร้าง PR ใน SAP

## เล่าต่อ
- **ถาม (เข้าใจ):** ทำไมต้องแยกเป็นชั้น ทำในโค้ดก้อนเดียวไม่ได้หรือ → **ตอบ:** ได้ในต้นแบบ แต่ในงานจริงต้องเปลี่ยนโมเดล เพิ่มเครื่องมือ และกลับมาทำต่อเมื่อล่ม ถ้าผูกกันหมดทุกการเปลี่ยนต้องรื้อ
- **ถาม (ท้าทาย):** 7 ชั้นไม่มากเกินไปสำหรับ agent ตัวเล็กหรือ → **ตอบ:** ไม่ต้องครบตั้งแต่วันแรก แต่ควรแยก config, memory และ tool ออกจากกันตั้งแต่ต้น เพราะเติมทีหลังแพง
- **ถาม (เริ่มยังไง):** เริ่มจากชั้นไหน → **ตอบ:** ชั้น 4 (เครื่องมือผ่าน MCP แบบสิทธิ์ต่ำสุด) และ observability เพราะเป็นจุดที่ความเสี่ยงและการแก้ปัญหาอยู่

## ทบทวนความจำ
1. 7 ชั้นเรียงจากล่างขึ้นบนคืออะไร → Infrastructure · Configuration · Model · Tool & Action · Memory & State · Orchestration · Interface
2. สี่เรื่องที่ต้องแยกจากกันคืออะไร → การคิด (model) · การประสาน (orchestration) · ความจำ (memory) · การลงมือ (tools)
3. 6 ความสามารถที่ครอบทุกชั้นคืออะไร → security · guardrails · observability · evaluation · reliability · cost & performance
4. checkpointing ช่วยอะไร → งานยาวหรือรอคนอนุมัติ กลับมาทำต่อจากจุดเดิมได้เมื่อระบบล่ม
5. เครื่องมือในภาพตัวไหนเปลี่ยนสถานะแล้ว → Semantic Kernel (→ Microsoft Agent Framework) · Azure AI Foundry (→ Microsoft Foundry) · Langfuse (ClickHouse ซื้อ) · GPT-4.1 (ถอดจาก ChatGPT)

## เชื่อมโยง
- [[2026-11-16-ai-agent-reference-architecture]] — reference architecture ของ agent อีกแบบ เทียบชั้นกัน
- [[2026-11-23-nine-ai-concepts-before-buying]] — 9 คำกระจายอยู่ใน 7 ชั้นและ cross-cutting
- [[2026-11-23-zero-trust-ai-agents-reference]] — 6 control ที่ต้องอยู่ในชั้น 4–6 และ security cross-cutting
- [[2026-11-23-kafka-llm-event-driven-backbone]] — Kafka ในชั้น infrastructure สำหรับงานปริมาณมาก
- [[2026-11-23-gartner-boat-orchestration]] — BOAT ขยายชั้น orchestration ด้วย BPMN และ DMN
- [[2026-11-20-ai-agent-cost-context-engineering]] — cost & performance cross-cutting แบบละเอียด
- [[2026-12-04-ai-enabled-ea-practice]] — สถาปัตยกรรมเจ็ดชั้นเหมือนกัน แต่โน้ตนั้นมองจาก agent ส่วนภาพ 2 มองจาก EA
- [[2026-12-16-seven-layers-of-agentic-ai]] — สถาปัตยกรรม agent องค์กรเจ็ดชั้น (อีกฉบับ)

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->
## ภาคผนวก
### ข้อความจากภาพ
**แหล่งภาพ:** ไม่มีชื่อผู้เขียน มีโลโก้เครื่องมือหลายตัวในแต่ละชั้น
**หัว:** 7-Layer Enterprise AI Agent Architecture · A production-ready blueprint to design, build, and scale AI Agents
**ซ้าย:** User Request: "Find vendors, compare quotations, and initiate a purchase request." → AI Agent → Outcome: Vendors identified · Quotations compared · Policy validated · Purchase request created
**ชั้น (บนลงล่าง):** 7 Interface Layer — User and system interaction channels (React, FastAPI, Teams, Slack) · 6 Orchestration Layer — Plan, route, and coordinate tasks across agents (LangGraph, CrewAI, Semantic Kernel) · 5 Memory & State Layer — Maintain context, history, and long-term knowledge (Redis, PostgreSQL, Pinecone) · 4 Tool & Action Layer — Execute actions and interact with enterprise systems (MCP, REST API, SAP, Jira) · 3 Model Layer — Reason, plan, and generate using LLMs and specialized models (OpenAI, Claude, Gemini, Llama) · 2 Configuration Layer — Agent behavior, prompts, policies, and runtime settings (YAML, JSON, Langfuse, PromptLayer) · 1 Infrastructure Layer — Compute, deployment, security, and observability (AWS, Azure, Kubernetes, Docker)
**ขวา: Example: Enterprise Procurement Agent:** 1 Receive request (Interface) → 2 Load policies & agent config (Configuration) → 3 Interpret & create execution plan (Model) → 4 Retrieve vendor data (SAP), compare quotations (Tool) → 5 Maintain context & task state (Memory) → 6 Coordinate evaluation, policy validation & approval (Orchestration) → 7 Execute and respond with outcome (Interface)
**Cross-Cutting Capabilities (for Production):** Security & Access Control · Guardrails & Responsible AI · Observability (OTel, Prometheus) · Evaluation & Continuous Improvement (RAGAS, Langfuse) · Reliability (Retries, Checkpointing) · Cost & Performance Optimization (Model routing, caching, batching)

**โครงสร้างภาพ:** กองแผ่นซ้อน 7 ชั้นแบบสามมิติไล่สีจากฟ้า (ล่าง) ถึงม่วง (บน) แต่ละชั้นมีชื่อ คำอธิบาย และโลโก้ · ซ้ายคือคำขอและผลลัพธ์ ขวาคือตัวอย่าง 7 ขั้น · แถบล่างคือ cross-cutting · ข้อความหลักคือการแยกชั้น
**สิ่งที่ภาพเพิ่มจากข้อความ:** แถบ cross-cutting 6 เรื่อง ซึ่งโพสต์ไม่ได้แยกพูด

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| Semantic Kernel เป็นเครื่องมือ orchestration | ⚠️ ยังใช้ได้แต่อยู่ในโหมดดูแลรักษา (แก้บั๊กและความปลอดภัย ไม่มีฟีเจอร์ใหม่) Microsoft ให้ย้ายไป Microsoft Agent Framework (RC ก.พ. 2026, GA เม.ย. 2026) | ต้นทาง [Microsoft DevBlogs: migrate SK/AutoGen](https://devblogs.microsoft.com/semantic-kernel/migrate-your-semantic-kernel-and-autogen-projects-to-microsoft-agent-framework-release-candidate/) · [Introducing Microsoft Agent Framework](https://devblogs.microsoft.com/foundry/introducing-microsoft-agent-framework-the-open-source-engine-for-agentic-ai-apps/) |
| Azure AI Foundry | ⚠️ เปลี่ยนชื่อเป็น Microsoft Foundry ที่ Ignite (พ.ย. 2025) | ต้นทาง [Microsoft Foundry DevBlog](https://devblogs.microsoft.com/foundry/whats-new-in-microsoft-foundry-oct-nov-2025/) |
| Langfuse สำหรับ versioning และ eval | ⚠️ ClickHouse ซื้อกิจการ (ประกาศ 16 ม.ค. 2026) ยังเป็น MIT และ Langfuse Cloud ทำงานต่อ | ต้นทาง [Langfuse: joining ClickHouse](https://langfuse.com/blog/joining-clickhouse) |
| GPT-4.1 ในชั้น model | ⚠️ ถอดจาก ChatGPT 13 ก.พ. 2026 · API ยังใช้ได้ ณ ประกาศนั้น (แหล่งรองรายงานวันปิด API 14 ม.ค. 2027 ยังไม่ได้ยืนยันจากหน้าทางการ) | ต้นทาง [OpenAI: retiring GPT-4o and older models](https://openai.com/index/retiring-gpt-4o-and-older-models) |
| MCP สำหรับเชื่อมเครื่องมือ | ✅ มาตรฐานเปิด อยู่ใต้ Agentic AI Foundation (ธ.ค. 2025) ตรวจไว้ในโน้ต 9 คำ | [[2026-11-23-nine-ai-concepts-before-buying]] |

### แหล่งอ้างอิง
- Microsoft, Introducing Microsoft Agent Framework (1 Oct 2025) — https://devblogs.microsoft.com/foundry/introducing-microsoft-agent-framework-the-open-source-engine-for-agentic-ai-apps/
- Microsoft, Migrate Semantic Kernel and AutoGen to Microsoft Agent Framework (19 Feb 2026) — https://devblogs.microsoft.com/semantic-kernel/migrate-your-semantic-kernel-and-autogen-projects-to-microsoft-agent-framework-release-candidate/
- Microsoft Foundry, What's new Oct–Nov 2025 — https://devblogs.microsoft.com/foundry/whats-new-in-microsoft-foundry-oct-nov-2025/
- Langfuse, Joining ClickHouse — https://langfuse.com/blog/joining-clickhouse
- OpenAI, Retiring GPT-4o and older models — https://openai.com/index/retiring-gpt-4o-and-older-models
