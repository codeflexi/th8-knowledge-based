---
title: เจ็ดชั้นของ Agentic AI — รับรู้ · ความรู้ · ประสาน · คิด · ลงมือ · จำ · โครงสร้างและการกำกับ
source: ภาพ "7 Layers of Agentic AI" (QuantumEdgeX) + โพสต์ — แนบโดยผู้ใช้
source_date: unknown
captured: 2026-12-16
type: infographic
tags: [#agentic-ai, #agent-architecture, #orchestration, #agent-memory, #ai-governance]
related: [[2026-11-23-seven-layer-enterprise-ai-agent-architecture]], [[2026-12-02-agentic-banking-8-layers-skills-vs-mcp]], [[2026-12-15-agentic-orchestration-when-not-to]], [[2026-11-24-fifteen-ai-layers-what-breaks]], [[2026-12-16-agentic-ai-governance-quick-guide]]
---

# เจ็ดชั้นของ Agentic AI — รับรู้ · ความรู้ · ประสาน · คิด · ลงมือ · จำ · โครงสร้างและการกำกับ

**Infographic:** [2026-12-16-seven-layers-agentic-ai-infographic.html](../assets/2026-12-16-seven-layers-agentic-ai-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-16-seven-layers-agentic-ai-infographic.html)

**Replica TH8 theme:** [2026-12-16-seven-layers-agentic-ai-th8.html](../assets/2026-12-16-seven-layers-agentic-ai-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-16-seven-layers-agentic-ai-th8.html)

> **คำถามที่เรื่องนี้ตอบ:** agent ที่ทำงานได้จริงต่างจาก chatbot ตรงไหน และต้องมีชิ้นส่วนอะไรบ้าง

## เข้าใจใน 2 นาที
ลูกค้าค่ายมือถือส่งรูปใบแจ้งหนี้มาในแชตพร้อมพิมพ์ว่า "ทำไมเดือนนี้แพงขึ้น 300 บาท" agent ต้องอ่านรูป เข้าใจว่าลูกค้าถามเรื่องค่าบริการ ดึงประวัติการใช้งานจากระบบบิล ให้ agent ย่อยที่ดูแพ็กเกจช่วยเทียบ คิดทีละขั้นว่าค่าโรมมิ่งมาจากไหน เสนอคืนเงินผ่าน API ถ้าเข้าเงื่อนไข จำไว้ว่าลูกค้าคนนี้เคยถามเรื่องเดียวกันเดือนก่อน และทั้งหมดต้องอยู่ในกติกาว่าคืนเงินเกิน 500 บาทต้องให้คนอนุมัติ (ตัวอย่างสมมติ)

แก่นคือ **agent ที่ทำงานได้จริงประกอบด้วยเจ็ดชั้น ตั้งแต่รับรู้ผู้ใช้ หาความรู้ ประสาน agent หลายตัว คิดเป็นขั้น ลงมือผ่านเครื่องมือ จำและเรียนรู้ ไปจนถึงโครงสร้างที่ดูแลความปลอดภัยและการกำกับ** ภาพของ QuantumEdgeX วาดเป็นชั้นของโลกที่ซ้อนกัน แต่ละชั้นมีสามความสามารถ

### 3 เรื่องที่ต้องจำ
1. **สามชั้นบน: รับรู้ ความรู้ ประสาน** — Interaction & Perception เข้าใจเสียง ข้อความ ภาพ วิดีโอ และเจตนา · Knowledge Acquisition ดึงข้อมูลข้ามระบบ ค้นตาม context ตรวจข้อเท็จจริง · Agent Orchestration แบ่งบทบาทให้ agent หลายตัว มอบหมายและประสาน · *ในฉากของเรา:* อ่านรูปบิล ดึงประวัติ ส่งให้ agent แพ็กเกจเทียบ
2. **สามชั้นกลาง: คิด ลงมือ จำ** — Cognitive Reasoning วางแผนหลายขั้น ตรวจตัวเอง ผสม LLM กับตรรกะเชิงสัญลักษณ์ · Execution & Integration เรียกเครื่องมือและ API ทำ workflow อย่างปลอดภัย ติดตามผลการกระทำ · Memory, Learning & Context จำระยะสั้นและยาว จำความชอบ ปรับปรุงจากการใช้งาน · *ในฉากของเรา:* คิดว่าค่าโรมมิ่งมาจากไหน เรียก API คืนเงิน จำว่าลูกค้าเคยถาม
3. **ชั้นฐาน: โครงสร้าง การกำกับ** — Deployment, Governance & Infrastructure โฮสต์ agent อย่างปลอดภัยและขยายได้ บังคับนโยบายและ safety control และมองเห็นการทำงานทั้งหมด · *ในฉากของเรา:* กติกาคืนเงินเกิน 500 บาทต้องให้คนอนุมัติ อยู่ที่ชั้นนี้

**คำช่วยจำ:** รับ → รู้ → แบ่ง → คิด → ทำ → จำ บนฐานที่กำกับได้

### ระวัง
- โพสต์บอกว่า "agent ขั้นสูงทุกตัว" สร้างบนเจ็ดชั้นนี้ เป็นการพูดเกินจริง จำนวนและชื่อชั้นต่างกันไปตามผู้เขียนแต่ละคน
- ภาพมาจากบริษัท QuantumEdgeX ซึ่งเป็นสื่อการตลาด
- ชื่อชั้นในโพสต์สั้นกว่าในภาพ (Interaction Layer กับ Interaction & Perception Layer) แต่หมายถึงชั้นเดียวกัน
- การกำกับอยู่ชั้นล่างสุดในภาพ ในการออกแบบจริงควรคิดตั้งแต่ต้น ไม่ใช่ทำท้ายสุด (ความเห็น)

### เล่าต่อใน 1 นาที
> ลูกค้าส่งรูปบิลถามว่าทำไมแพงขึ้น agent ที่ตอบได้จริงต้องมีเจ็ดชั้น รับรู้ภาพและข้อความ หาความรู้จากระบบบิล แบ่งงานให้ agent ที่ดูแพ็กเกจ คิดเป็นขั้นว่าค่าโรมมิ่งมาจากไหน ลงมือคืนเงินผ่าน API จำว่าลูกค้าเคยถาม และทั้งหมดอยู่บนโครงสร้างที่บังคับกติกา เช่นคืนเงินเกินห้าร้อยต้องให้คนอนุมัติ chatbot ธรรมดามีแค่ชั้นแรก agent ต้องมีครบ

### ทำพรุ่งนี้
ทีมที่กำลังสร้าง agent เอาเจ็ดชั้นมาเช็กกับระบบของตัวเอง ชั้นไหนยังไม่มีเจ้าของ ให้เขียนชื่อคนรับผิดชอบไว้ โดยเริ่มจากชั้นโครงสร้างและการกำกับ

---

## เจาะลึก
### โครงของต้นฉบับ
| ชั้น (ภาพ) | ชื่อในโพสต์ | ความสามารถในภาพ |
|---|---|---|
| Interaction & Perception | Interaction | Multimodal understanding · Adaptive interfaces · Real-time intent detection and dialogue flow |
| Knowledge Acquisition | Knowledge | Autonomous data retrieval across systems · Context-aware search and synthesis · Instant fact-checking and validation |
| Agent Orchestration | Orchestration | Multi-agent collaboration with defined roles · Dynamic delegation and coordination · Goal-driven workflows that adapt in real time |
| Cognitive Reasoning | Reasoning | Multi-step planning and structured thinking · Self-reflection and error correction · LLM reasoning + symbolic logic |
| Execution & Integration | Execution | Tool and API action execution · Secure workflow automation · Real-time monitoring of action outcomes |
| Memory, Learning & Context | Memory | Short-term and long-term memory · User preference and history retention · Continuous improvement from interactions |
| Deployment, Governance & Infrastructure | Infrastructure | Scalable and secure agent hosting · Policy enforcement and safety controls · Full observability and performance tracking |

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับพูด | เราตีความ |
|---|---|
| Combination of LLM reasoning + symbolic logic | ตรงกับหลัก "ให้ AI เสนอ ให้กติกาตัดสิน" ดู [[2026-12-14-probabilistic-ai-deterministic-world]] |
| Multi-agent collaboration | ไม่ใช่ทุกงานต้องมี agent หลายตัว ดู [[2026-12-15-agentic-orchestration-when-not-to]] |
| Instant fact-checking and validation | "instant" เป็นคำโฆษณา การตรวจข้อเท็จจริงต้องมีแหล่งที่เชื่อถือได้ ไม่ได้เกิดเอง (ความเห็น) |

### มุมวิพากษ์
- ไม่มีชั้นข้อมูลและความหมายธุรกิจ (ontology, semantic) ที่ agent องค์กรต้องใช้ ดู [[2026-12-16-enterprise-context-architecture-buy-vs-own]]
- ไม่พูดถึงการประเมินผล (evaluation) และต้นทุน
- "autonomous digital performers" ทำให้ดูเหมือน agent ไม่ต้องมีคนกำกับ

### นำไปใช้
- **หัวหน้าวิศวกรรม AI** · ตัดสินว่าชั้นไหนซื้อ ชั้นไหนสร้าง · วัดสัดส่วนการกระทำของ agent ที่มี log ครบ (ต้องวัดก่อน)
- **เจ้าของกระบวนการ** · ตัดสินเกณฑ์ว่าการกระทำไหนต้องให้คนอนุมัติ · วัดอัตราส่งต่อคน (ต้องวัดก่อน)
- **CISO** · ตัดสินสิทธิ์ของ agent ในชั้นลงมือ · วัดจำนวน API ที่ agent เรียกได้และมีเจ้าของ (ต้องวัดก่อน)

### คนฟังอาจถาม
- **chatbot กับ agent ต่างกันตรงไหน** → chatbot ตอบได้ agent ลงมือผ่านเครื่องมือ จำ และประสานงานได้
- **ต้องสร้างครบเจ็ดชั้นตั้งแต่แรกไหม** → ไม่ต้อง แต่ชั้นการกำกับควรมีตั้งแต่ agent ลงมือได้
- **memory ต่างจาก knowledge อย่างไร** → knowledge ดึงจากระบบองค์กร memory คือสิ่งที่ agent จำจากการคุยและการทำงาน

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Multimodal understanding | เข้าใจข้อมูลหลายรูปแบบ เสียง ข้อความ ภาพ วิดีโอ | อ่านรูปและฟังเสียงได้ | ลูกค้าไม่ต้องพิมพ์ทุกอย่าง | อ่านรูปใบแจ้งหนี้ | อ่านผิดแล้วไม่มีใครตรวจ |
| Self-reflection | agent ตรวจผลของตัวเองแล้วแก้ก่อนส่ง | ทวนงานก่อนตอบ | ลดคำตอบผิด | ตรวจว่ายอดคืนเงินตรงบิลไหม | ตรวจด้วยโมเดลเดียวกันจนพลาดซ้ำ |
| Symbolic logic | ตรรกะจากกติกาที่เขียนชัด | กฎที่คำนวณได้แน่นอน | ใช้กับเรื่องเงินและกติกา | เกิน 500 บาทต้องอนุมัติ | ปล่อยให้ LLM ตัดสินกติกาเอง |

**คำที่มีอยู่แล้ว:** [[glossary#Agent orchestrator]] · [[glossary#Multi-agent system (MAS) / Orchestrator]] · [[glossary#Agent memory (historical context)]]

## ทบทวนความจำ
1. เจ็ดชั้นเรียง → Interaction · Knowledge · Orchestration · Reasoning · Execution · Memory · Infrastructure
2. ชั้นไหนบังคับนโยบายและ safety → Deployment, Governance & Infrastructure
3. Reasoning ผสมอะไรสองอย่าง → LLM reasoning กับ symbolic logic
4. Execution ทำอะไรสามอย่าง → เรียกเครื่องมือและ API · workflow ที่ปลอดภัย · ติดตามผลการกระทำ
5. ข้อวิพากษ์หลักของภาพ → ไม่มีชั้นความหมายธุรกิจ การประเมินผล และต้นทุน

## เชื่อมโยง
- [[2026-11-23-seven-layer-enterprise-ai-agent-architecture]] — สถาปัตยกรรม agent องค์กรเจ็ดชั้น (อีกฉบับ)
- [[2026-12-02-agentic-banking-8-layers-skills-vs-mcp]] — agentic banking แปดชั้น
- [[2026-12-15-agentic-orchestration-when-not-to]] — เมื่อไม่ควรใช้ orchestration
- [[2026-11-24-fifteen-ai-layers-what-breaks]] — สิบห้าชั้นของ AI และจุดที่พัง
- [[2026-12-16-agentic-ai-governance-quick-guide]] — กำกับ agent

## ภาคผนวก
### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| agent ขั้นสูงทุกตัวสร้างบนเจ็ดชั้นนี้ | ⚠️ ข้ออ้างเชิงการตลาด ไม่มีมาตรฐานกลางที่กำหนดเจ็ดชั้น | — |

### แหล่งอ้างอิง
- QuantumEdgeX (@quantumedgex-llc) — "7 Layers of Agentic AI" (ภาพ) และโพสต์ที่แนบ

## คำแปลโพสต์ (อังกฤษคู่ไทย)
> แปลจากโพสต์ที่แนบ · แต่ละบรรทัดอังกฤษตามด้วยคำแปลไทย

"AI agents aren't just tools - they're becoming full digital coworkers with their own layered intelligence."
"AI agent ไม่ได้เป็นแค่เครื่องมือ มันกำลังกลายเป็นเพื่อนร่วมงานดิจิทัลเต็มตัว ที่มีความฉลาดเป็นชั้น ๆ ของตัวเอง"

Every advanced AI agent today is built on a powerful 7-layer architecture.
AI agent ขั้นสูงทุกตัวในวันนี้สร้างบนสถาปัตยกรรมเจ็ดชั้นที่ทรงพลัง

And understanding these layers is the difference between using AI and designing AI that actually thinks, learns, and acts.
และการเข้าใจชั้นเหล่านี้ คือความต่างระหว่างการใช้ AI กับการออกแบบ AI ที่คิด เรียนรู้ และลงมือได้จริง

Here's the framework shaping next-gen agentic systems:
นี่คือกรอบที่กำลังกำหนดรูปร่างของระบบ agentic รุ่นถัดไป:

→ Interaction Layer
→ ชั้นปฏิสัมพันธ์
• Handles multimodal input, dynamic UI, natural human–agent conversations
• รับข้อมูลหลายรูปแบบ UI ที่ปรับได้ และการสนทนาระหว่างคนกับ agent อย่างเป็นธรรมชาติ

→ Knowledge Layer
→ ชั้นความรู้
• Pulls, validates, and synthesizes information across data sources
• ดึง ตรวจสอบ และสังเคราะห์ข้อมูลข้ามแหล่งข้อมูล

→ Orchestration Layer
→ ชั้นการประสาน
• Coordinates multiple specialized agents to achieve complex goals
• ประสาน agent เฉพาะทางหลายตัวเพื่อบรรลุเป้าหมายที่ซับซ้อน

→ Reasoning Layer
→ ชั้นการให้เหตุผล
• Thinks through steps, plans actions, and self-corrects
• คิดเป็นขั้น วางแผนการกระทำ และแก้ไขตัวเอง

→ Execution Layer
→ ชั้นการลงมือ
• Performs actions through tools, APIs, and real-world integrations
• ลงมือผ่านเครื่องมือ API และการเชื่อมกับโลกจริง

→ Memory Layer
→ ชั้นความจำ
• Remembers past interactions, preferences, and long-term context
• จำการโต้ตอบที่ผ่านมา ความชอบ และ context ระยะยาว

→ Infrastructure Layer
→ ชั้นโครงสร้างพื้นฐาน
• Ensures security, deployment, scaling, and governance
• ดูแลความปลอดภัย การ deploy การขยาย และการกำกับ

This is how AI agents evolve from simple chatbots to autonomous digital performers.
นี่คือวิธีที่ AI agent วิวัฒน์จาก chatbot ธรรมดา ไปเป็นผู้ทำงานดิจิทัลที่ทำงานได้เอง

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว:**
- หัว: 7 LAYERS OF AGENTIC AI (AGENTIC AI สีแดง) · ป้ายมุมขวา QuantumEdgeX @quantumedgex-llc · ลายน้ำ QuantumEdgeX
- ภาพซ้าย: ครึ่งลูกโลกตัดเป็นชั้นสี (เหลือง ครีม ส้ม แดง น้ำตาลอ่อน น้ำตาลเข้ม โลก) เส้นประเชื่อมไปกล่องแต่ละชั้น
- Interaction & Perception Layer (กรอบทอง): Multimodal understanding (voice, text, image, video) · Adaptive interfaces based on user behavior · Real-time intent detection and dialogue flow
- Knowledge Acquisition Layer (น้ำตาลส้ม): Autonomous data retrieval across systems · Context-aware search and synthesis · Instant fact-checking and validation
- Agent Orchestration Layer (ส้ม): Multi-agent collaboration with defined roles · Dynamic delegation and coordination · Goal-driven workflows that adapt in real time
- Cognitive Reasoning Layer (แดง): Multi-step planning and structured thinking · Self-reflection and error correction · Combination of LLM reasoning + symbolic logic
- Execution & Integration Layer (น้ำตาล): Tool and API action execution · Secure workflow automation · Real-time monitoring of action outcomes
- Memory, Learning & Context Layer (น้ำตาลเข้ม): Short-term and long-term memory · User preference and history retention · Continuous improvement from interactions
- Deployment, Governance & Infrastructure Layer (น้ำเงิน): Scalable and secure agent hosting · Policy enforcement and safety controls · Full observability and performance tracking (ไอคอนเซิร์ฟเวอร์)

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `full digital coworkers with their own layered intelligence` — แปล: เพื่อนร่วมงานดิจิทัลที่มีความฉลาดเป็นชั้น
2. `actually thinks, learns, and acts` — แปล: คิด เรียนรู้ และลงมือได้จริง
3. `Policy enforcement and safety controls` — แปล: บังคับนโยบายและ safety control

**อ้างตรง:** "AI agents aren't just tools"

**อ้างอิง:** QuantumEdgeX · 7 Layers of Agentic AI · โพสต์ (ไม่มีลิงก์ในที่แนบ) · ไม่ระบุวันที่
