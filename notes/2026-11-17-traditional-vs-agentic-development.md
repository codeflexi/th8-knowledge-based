---
title: Traditional software vs agentic AI development — สิบมิติที่เปลี่ยน และสิ่งที่ไม่เปลี่ยน
source: infographic "Traditional Software Development vs Agentic AI Development — The Evolution from Applications to Autonomous Digital Workforces" (โลโก้ //A ไม่ระบุชื่อผู้เขียน) + คำอธิบายภาษาไทยที่ผู้ใช้แปะมาพร้อมภาพ
source_date: unknown
captured: 2026-11-17
type: infographic
tags: [#agentic-AI, #agentic-SDLC, #AI-architecture, #AI-governance]
related: [[2026-11-16-levi-strauss-17-agents-sdlc]], [[2026-11-16-ai-agent-reference-architecture]], [[2026-11-12-ai-agent-context-types]], [[2026-11-17-integration-to-autonomous-orchestration]], [[2026-11-11-ai-enterprise-pilot-to-value-gap]], [[2026-11-17-eaga-constitutional-governance-architecture]], [[2026-11-17-enterprise-ai-orchestration-engine]], [[2026-11-17-digital-workforce-system-challenges]], [[2026-11-20-enterprise-agentops-security-observability-governance]], [[2026-11-20-supply-chain-ai-three-tiers]], [[2026-12-04-sdlc-to-adlc-artifact-chain]], [[2026-12-08-ai-dlc-why-it-matters]]
---

# Traditional software vs agentic AI development — สิบมิติที่เปลี่ยน และสิ่งที่ไม่เปลี่ยน

**Infographic:** [traditional-vs-agentic-infographic.html](../assets/traditional-vs-agentic-infographic.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

**Replica:** [traditional-vs-agentic-replica.html](../assets/traditional-vs-agentic-replica.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

<!-- ═══ ชั้น 1: สรุปหน้าเดียว ═══ -->
## สรุปหน้าเดียว
**แก่นในประโยคเดียว:** เมื่อสร้าง agent งานวิศวกรรมย้ายจาก "เขียนโค้ดให้ทำตามกฎ" ไปเป็น "ออกแบบเป้าหมาย ความรู้ เครื่องมือ และรั้วให้ agent ทำงานถึงผล" แต่ระบบเดิม (ERP, API, database) ไม่ได้หายไป มันกลายเป็นเครื่องมือที่ agent เรียกใช้
**ภาพเปรียบ:** ร้านอาหารที่เปลี่ยนจากพนักงานทำตามสูตรทีละขั้น เป็นหัวหน้าครัวที่ได้โจทย์ "เมนูวันนี้ ต้นทุนไม่เกิน 80 บาท" แล้วเลือกวัตถุดิบเอง ครัว เตา ตู้เย็น ยังอยู่ครบ สิ่งที่เพิ่มคือสูตรกลางให้อ่าน กฎว่าห้ามใช้อะไร และการชิมก่อนเสิร์ฟ
**จำ 3 ข้อ**
1. **แอปกลายเป็นเครื่องมือ ไม่ได้หายไป** — ERP, CRM ยังเป็นที่เก็บความจริง agent เรียกผ่าน API ชั้นใหม่คือ orchestrator, knowledge layer, guardrails
2. **ทดสอบผลลัพธ์ ไม่ใช่แค่ฟังก์ชัน** — วัดว่าจบงานไหม เหตุผลถูกไหม ปลอดภัยไหม เพราะ agent ไม่ deterministic
3. **ความปลอดภัยย้ายไปที่การตัดสินใจ** — นอกจากกันคนเข้าระบบ ต้องคุมว่า agent เรียกเครื่องมือไหนได้ จำอะไรได้ และทิ้ง audit trail
**คำช่วยจำ:** "แอปเป็นเครื่องมือ · ทดสอบผล · คุมการตัดสินใจ"
**ภาพรวมเป็นขั้นตอน:** Goal → Reason → Plan → Execute → Observe → Learn
**Think on Your Feet (60–90 วินาที)** — โครง: Past → Present → Future
> วันนี้อยากพูดเรื่องเดียว คือการสร้าง agent เปลี่ยนวิธีทำซอฟต์แวร์ แต่ไม่ได้ลบของเดิม… อดีต เราเขียนกฎทุกขั้น ระบบทำตามเป๊ะ ทดสอบด้วย input กับ output ที่รู้ล่วงหน้า… ปัจจุบัน agent ได้โจทย์เป็นเป้าหมาย แล้ววางแผนเอง เหมือนหัวหน้าครัวที่ได้งบกับเมนู ไม่ใช่สูตรทีละขั้น งานเราจึงย้ายไปออกแบบความรู้ที่ให้อ่าน เครื่องมือที่ให้ใช้ และรั้วที่ห้ามข้าม… อนาคต ERP ยังอยู่ แต่เป็นเครื่องมือที่ agent เรียก ทีมต้องมีคนทดสอบพฤติกรรมและคนดูแล agent ในระบบจริง… คำถามคือ ระบบไหนในองค์กรคุณที่พร้อมให้ agent เรียกผ่าน API แล้วจริง ๆ
**ทำพรุ่งนี้ได้เลย:** เลือกงานหนึ่งงานที่คนต้องเปิดหลายระบบเพื่อตัดสินใจ แล้วจดว่ามี API ครบทุกจุดไหม ถ้าไม่ครบ นั่นคืองานแรก ไม่ใช่ agent
**⚠️ ข้อควรระวัง:** "+40% ตำแหน่งงานใหม่" ไม่มีแหล่ง · Gartner คาดว่าโครงการ agentic AI มากกว่า 40% จะถูกยกเลิกภายในสิ้นปี 2027 เพราะต้นทุนและคุณค่าไม่ชัด

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## ต้นฉบับพูดว่า vs ตีความ
**ตอบคำถาม:** การพัฒนาแบบ agentic ต่างจากซอฟต์แวร์แบบเดิมตรงไหนบ้าง ตั้งแต่สถาปัตยกรรมถึงทีมและ ops · **ทำไมตอนนี้:** องค์กรเริ่มทดลอง agent แต่ยังใช้ SDLC ทีม และการทดสอบแบบเดิม จึงไม่รู้ว่าต้องเพิ่มอะไร
| ต้นฉบับพูดว่า | เราตีความว่า |
|---|---|
| Applications are becoming tools. Agents are becoming the workforce. | ระบบเดิมยังเป็นแหล่งความจริงและกฎ agent ทำงานบนมัน ถ้า API ไม่พร้อม agent ก็ทำงานไม่ได้ |
| สถาปัตยกรรมใหม่: AI experience → orchestrator → multi-agent → tools & APIs → knowledge → infra | เพิ่มสามชั้นกลาง (orchestrator, multi-agent, knowledge) ส่วน infra และ API เดิมเป็นฐาน |
| Code-centric → behavior-centric engineering | สเปกเขียนเป็นเป้าหมาย ตัวอย่าง และข้อห้าม แล้ววัดพฤติกรรม แต่ยังต้องเขียนโค้ดสำหรับ tool และ integration |
| Agentic QA: goal completion, hallucination, adversarial, explainability | ต้องมีชุดข้อมูลประเมิน (eval set) และเกณฑ์ผ่าน เหมือน test case แต่ให้คะแนนเป็นสัดส่วน ไม่ใช่ผ่าน/ไม่ผ่าน |
| Security: protecting systems → governing autonomous decisions | เพิ่มสิทธิ์ระดับเครื่องมือ การป้องกัน prompt injection และการบันทึกเหตุผล ไม่ได้แทนการ authentication เดิม |

## หลักการสำคัญ
1. **เป้าหมายต้องวัดได้** — agent ที่ได้โจทย์กว้าง ๆ จะ "ทำเสร็จ" ในแบบที่ไม่มีใครต้องการ
2. **ความรู้คือสเปกใหม่** — นโยบาย เอกสาร นิยามข้อมูลที่ agent อ่าน กำหนดพฤติกรรมมากกว่าโค้ด
3. **สิทธิ์น้อยที่สุดต่อเครื่องมือ** — agent ทำได้เท่าที่เครื่องมือที่ให้ไปทำได้ คุมที่เครื่องมือแม่นกว่าคุมที่ prompt
4. **เรียนรู้ต้องผ่านประตู** — "continuous learning" ในระบบจริงต้องผ่าน eval ก่อนปล่อย ไม่ใช่ปรับตัวเองเงียบ ๆ

## เฟรมเวิร์ก
สิบมิติในภาพ (รายละเอียดดูภาคผนวก):
| มิติ | เดิม | Agentic |
|---|---|---|
| 1 Paradigm | Input → rules → logic → DB → output | Goal → reason → plan → execute → observe → learn |
| 2 Architecture | Users → UI → apps → ERP/CRM → DB → infra | Users → AI experience → orchestrator → multi-agent → tools/APIs → knowledge → infra |
| 3 SDLC | Requirements → design → dev → test → deploy → maintain | Business goals → agent/knowledge/memory design → tools → behavior testing → deploy → continuous learning |
| 4 Team | BA, dev, QA, DevOps, SA, PM | + agent architect, AI product owner, knowledge/prompt/safety/LLMOps/AgentOps engineer, AI governance lead |
| 5 Data | Structured → DB → reports | ข้อมูลทุกรูปแบบ → knowledge graph, vector DB + semantic memory, context engine |
| 6 Stack | Frontend, backend, DB, infra | + agent, reasoning, memory, planning, knowledge, tool, guardrails, LLMOps |
| 7 Testing | Functional, regression, UAT, performance | Goal completion, reasoning, hallucination, safety, adversarial, explainability |
| 8 Infra | VM, containers, DB, network | + foundation models, GPU, vector DB, agent runtime, RAG, agent observability |
| 9 Security | AuthN, AuthZ, network, encryption | + prompt injection defense, audit trail, tool access control, memory protection |
| 10 Ops | CI/CD, monitoring, logging | PromptOps, ModelOps, KnowledgeOps, MemoryOps, LLMOps, AgentOps · observe → evaluate → learn → improve |

## วิเคราะห์ 5 มุม
- **Business:** เริ่มจากงานหลายขั้นที่คนต้องเปิดหลายระบบ วัดที่ผลลัพธ์ (เวลาจบงาน ความถูกต้อง) ไม่ใช่จำนวน agent
- **People:** ตำแหน่งใหม่ส่วนใหญ่เป็นทักษะที่คนเดิมเรียนเพิ่มได้ (QA → behavior testing, DevOps → AgentOps) องค์กรขนาดกลางไม่ต้องจ้างครบ 9 ตำแหน่ง
- **Technology:** knowledge layer และ tool access control เป็นสองชิ้นที่ขาดบ่อยที่สุด (ความเห็น)
**ถ้าทำได้ จะเห็นอะไรเปลี่ยน:** งานที่คนต้องสลับห้าหน้าจอเพื่อตัดสินใจ agent เตรียมให้ครบในครั้งเดียว และทุกการกระทำตามรอยได้

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Digital worker | agent ที่รับผิดชอบงานหลายขั้นจนจบ โดยเรียกระบบและเครื่องมือเอง มีขอบเขตสิทธิ์ชัด | พนักงานพาร์ทไทม์ที่มีบัตรผ่านเฉพาะบางห้อง | ขยายกำลังทำงานโดยไม่เพิ่มคนเท่ากัน | agent ตรวจใบแจ้งหนี้ เทียบ PO แล้วส่งเรื่องไม่ตรงให้คน | นับเป็น "หัว" แทนคน แล้วลืมว่าใครรับผิดชอบผลงาน |
| Behavior-centric engineering | ออกแบบและวัดพฤติกรรมของ agent (เป้าหมาย ความรู้ เครื่องมือ รั้ว) แทนการเขียนทุกขั้นเป็นโค้ด | สอนงานพนักงานใหม่ด้วยคู่มือ ตัวอย่าง และข้อห้าม แทนการบอกทีละคลิก | เปลี่ยนงานได้เร็วกว่าแก้โค้ด | แก้นโยบายคืนสินค้าในเอกสาร agent ทำตามทันที | คิดว่าไม่ต้องเขียนโค้ดอีก ทั้งที่ tool และ integration ยังเป็นโค้ด |
| AgentOps | การดูแล agent ในระบบจริง: ติดตาม trace, ต้นทุน, คุณภาพผลลัพธ์, เหตุผิดพลาด และการปล่อยเวอร์ชันใหม่ | หัวหน้ากะที่ดูกล้องวงจรปิดและบันทึกงานของทุกคน | รู้ว่า agent ทำอะไร เสียเงินเท่าไร พลาดตรงไหน | dashboard ต่อ agent: งานจบ, งานส่งต่อคน, token ต่องาน | มีแค่ log ไม่มีเกณฑ์ว่าเมื่อไรต้องหยุด agent |
| Goal completion testing | วัดว่า agent ทำงานถึงเป้าหมายในชุดสถานการณ์ทดสอบกี่เปอร์เซ็นต์ และผลถูกต้องไหม | ข้อสอบปฏิบัติ ให้ทำจริงแล้วตรวจผล ไม่ใช่ถามทฤษฎี | ตัดสินใจปล่อยใช้จริงจากตัวเลข ไม่ใช่ความรู้สึก | 200 เคสคืนสินค้า agent จบถูก 182 เคส = 91% | ชุดทดสอบง่ายเกิน ไม่มีเคสยากหรือเคสหลอก |
| Semantic memory | ความจำระยะยาวของ agent ที่เก็บข้อเท็จจริงและความสัมพันธ์ ค้นตามความหมายได้ | สมุดบันทึกลูกค้าประจำของพนักงานขาย | agent จำบริบทลูกค้าและองค์กรข้ามบทสนทนา | จำว่าลูกค้ารายนี้ขอใบกำกับภาษีเต็มรูปเสมอ | จำข้อมูลส่วนบุคคลเกินจำเป็น หรือจำของผิดแล้วใช้ต่อ |
**คำที่มีอยู่แล้ว:** [[glossary#Agentic AI]] · [[glossary#Agentic SDLC]] — ภาพนี้วาด lifecycle 8 ขั้นที่เพิ่ม knowledge/memory design · [[glossary#Prompt injection]] — ภาพใส่เป็นข้อแรกของ agentic security · [[glossary#Knowledge graph]] — อยู่ใน knowledge layer คู่ vector database

## มุมวิพากษ์
- ภาพเป็น "ก่อน/หลัง" สะอาดเกินจริง องค์กรจริงจะมีทั้งสองแบบพร้อมกันอีกหลายปี และงานที่ต้องถูกเป๊ะ (คำนวณภาษี โอนเงิน) ยังควร deterministic
- Gartner คาดว่าโครงการ agentic AI มากกว่า 40% จะถูกยกเลิกภายในสิ้นปี 2027 เพราะต้นทุนสูง คุณค่าไม่ชัด และคุมความเสี่ยงไม่พอ ภาพไม่พูดเรื่องต้นทุนเลย
- "Continuous learning" และ "Adaptive intelligence" ฟังดี แต่ในระบบที่ต้อง audit การปรับตัวเองโดยไม่ผ่าน eval คือความเสี่ยง
- 9 ตำแหน่งใหม่ และ ops 6 ชนิด (PromptOps ถึง AgentOps) เหมาะกับองค์กรใหญ่ องค์กรไทยขนาดกลางควรรวมเป็นบทบาทเดียวก่อน (ความเห็น)
- คำบรรยายที่แนบมาบอกว่าเป็น "การปฏิรูปใหญ่ที่สุดตั้งแต่ Cloud และ Mobile" เป็นความเห็น ไม่มีหลักฐานในภาพ

## นำไปใช้
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง (รวมการไม่ทำ) | ตัวชี้วัด (baseline) |
|---|---|---|---|
| เลือก use case นำร่องที่เป็นงานหลายขั้นข้ามหลายระบบ และวัดผลได้ | AI product owner + เจ้าของกระบวนการ | เลือกงานที่ไม่มี API หรือไม่มีเกณฑ์ถูกผิด · ไม่ทำ = คู่แข่งลดเวลางานได้ก่อน | เวลาจบงานต่อรายการ (ต้องวัด baseline ก่อน) |
| สร้างชุด eval ก่อนเขียน agent | QA lead | ชุดทดสอบไม่มีเคสยาก ผ่านง่ายเกินจริง | % goal completion, % hallucination ในชุด 100–200 เคส |
| กำหนดสิทธิ์เครื่องมือของ agent และ audit trail | Security + เจ้าของระบบ | agent เข้าถึงข้อมูลเกินงาน · prompt injection ผ่านเอกสาร | จำนวนเครื่องมือที่ agent เรียกได้ต่องาน, % action ที่มี trace |
| กำหนดต้นทุนต่องานและเกณฑ์หยุดโครงการ | Sponsor ฝั่งธุรกิจ | ต้นทุน token และ infra เกินคุณค่า กลายเป็น 40% ที่ถูกยกเลิก | ต้นทุนต่องานที่จบ เทียบต้นทุนคนทำ |
**ตัวอย่างในบริบทไทย (สมมติ):** บริษัทจัดจำหน่ายอุปกรณ์ไฟฟ้า ฝ่ายขายใช้เวลาราว 40 นาทีต่อใบเสนอราคา เพราะต้องเปิด ERP ดูสต็อก ดูราคาพิเศษใน Excel และเช็กเครดิตลูกค้า ทีมทำ agent ที่เรียก API สต็อก ราคา และเครดิต (สิทธิ์อ่านอย่างเดียว) ร่างใบเสนอราคาให้พนักงานขายตรวจและกดส่งเอง ทดสอบกับใบเสนอราคาเก่า 150 ใบก่อนใช้จริง วัดเวลาต่อใบและจำนวนใบที่ต้องแก้ราคา

## เล่าต่อ
- **ถาม (เข้าใจ):** agent ต่างจาก automation แบบ RPA หรือ workflow เดิมยังไง → **ตอบ:** workflow เดิมเดินตามเส้นที่เขียนไว้ agent เลือกขั้นตอนเองจากเป้าหมายและเครื่องมือที่มี จึงยืดหยุ่นกว่า แต่ก็คาดเดายากกว่าและต้องทดสอบต่างกัน
- **ถาม (ท้าทาย):** แบบนี้แอปเดิมไม่ต้องพัฒนาต่อแล้วใช่ไหม → **ตอบ:** ตรงข้าม แอปเดิมต้องมี API ที่ดีและข้อมูลที่ถูก เพราะ agent พึ่งมันทั้งหมด ถ้า ERP ส่งข้อมูลผิด agent ก็ตัดสินใจผิดเร็วขึ้น
- **ถาม (เริ่มยังไง):** ทีมเล็ก ๆ จะเริ่มจากตรงไหน → **ตอบ:** หนึ่งงาน หนึ่งชุด eval สิทธิ์อ่านอย่างเดียว คนกดยืนยันเสมอ แล้วค่อยขยายสิทธิ์เมื่อตัวเลขดีพอ

## ทบทวนความจำ
1. Paradigm ของ agent ในภาพมีกี่ขั้นอะไรบ้าง → Goal → Reason → Plan → Execute → Observe → Learn
2. ในสถาปัตยกรรม agentic ระบบ ERP/CRM อยู่ตรงไหน → เป็น tools & enterprise APIs ที่ agent เรียกใช้ ไม่ได้หายไป
3. Agentic QA เน้นทดสอบอะไร → ผลลัพธ์: goal completion, reasoning, hallucination, safety, adversarial, explainability
4. Security shift ในภาพคืออะไร → จากปกป้องระบบ เป็นกำกับการตัดสินใจอัตโนมัติ (tool access, audit trail, prompt injection)
5. Gartner คาดอะไรกับโครงการ agentic AI → มากกว่า 40% จะถูกยกเลิกภายในสิ้นปี 2027 เพราะต้นทุน คุณค่าไม่ชัด และคุมความเสี่ยงไม่พอ

## เชื่อมโยง
- [[2026-11-16-levi-strauss-17-agents-sdlc]] — กรณีจริงของ agentic SDLC: วาดกระบวนการใหม่ก่อนใส่ agent และคนอนุมัติที่ spec กับ merge
- [[2026-11-16-ai-agent-reference-architecture]] — ชั้นสถาปัตยกรรม agent ละเอียดกว่ามิติที่ 2 และ 6 ของภาพนี้
- [[2026-11-12-ai-agent-context-types]] — knowledge layer และ memory ในภาพคือ context แบบ "รู้" ส่วน guardrails คือ "รั้ว"
- [[2026-11-17-integration-to-autonomous-orchestration]] — ภาพนั้นมองจากฝั่ง integration ภาพนี้มองจากฝั่งทีมพัฒนา ข้อสรุปตรงกันว่า API และข้อมูลต้องพร้อมก่อน
- [[2026-11-11-ai-enterprise-pilot-to-value-gap]] — คำเตือนเรื่องโครงการ AI ที่ไม่ถึงคุณค่า สอดคล้องกับตัวเลขยกเลิกของ Gartner
- [[2026-11-17-eaga-constitutional-governance-architecture]] — security shift "governing autonomous decisions" ถูกขยายเป็นสถาปัตยกรรมเต็มในภาพนี้
- [[2026-11-17-enterprise-ai-orchestration-engine]] — มิติ testing และ ops ในภาพนั้น ปรากฏที่นี่เป็น response validation และ observability
- [[2026-11-17-digital-workforce-system-challenges]] — ภาพจากบริษัทเดียวกัน (โลโก้ //A) ภาพนั้นพูดถึงการพัฒนา ภาพนี้พูดถึงการขาย
- [[2026-11-20-enterprise-agentops-security-observability-governance]] — ที่มาของคำ AgentOps ในคลัง โน้ตนี้ขยายเป็น 3 เสาที่จับต้องได้
- [[2026-11-20-supply-chain-ai-three-tiers]] — การแยก traditional กับ agentic ในฝั่งพัฒนาซอฟต์แวร์
- [[2026-11-23-ai-quality-engineering-lifecycle]] — ลงลึกมิติ QA: ใช้ AI ทั้งวงจรทดสอบ โดยให้ assertion ตัดสินและคนปล่อยงาน
- [[2026-12-04-sdlc-to-adlc-artifact-chain]] — เทียบสองแบบเป็นสิบมิติ ภาพนี้เพิ่มสาย artifact เป็นแกน
- [[2026-12-08-ai-dlc-why-it-matters]] — เทียบการพัฒนาแบบเดิมกับแบบ agentic 10 มิติ

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->
## ภาคผนวก
### ข้อความจากภาพ
**แหล่งภาพ:** infographic แนวนอน โลโก้ "//A" มุมซ้ายบนและลายน้ำมุมขวาบน ไม่มีชื่อผู้เขียน · ผู้ใช้แนบคำอธิบายภาษาไทยมาด้วย (มีบทสรุปผู้บริหารและแผน 1–30 วัน / 1–3 เดือน / 3–6 เดือน)
**หัวเรื่อง:** Traditional Software Development vs Agentic AI Development · The Evolution from Applications to Autonomous Digital Workforces
**1 Paradigm shift:** Traditional: Input → Business Rules → Application Logic → Database → Output (Rule driven · Process centric · Human controlled · Static workflows · Deterministic outcomes) · Key shift: From building applications to building digital workers · Agentic AI: Goal → Reason → Plan → Execute → Observe → Learn (Goal driven · Outcome centric · Autonomous decisions · Dynamic workflows · Adaptive intelligence)
**2 Architecture evolution:** Traditional: Users → Web/Mobile UI → Business Applications → ERP/CRM/HRMS → Databases → Infrastructure · Agentic: Users → AI Experience Layer → Agent Orchestrator → Multi-Agent System → Tools & Enterprise APIs → Knowledge Layer → Infrastructure · Transformation: Applications are the center → Agents are the center · Workflows execute tasks → Agents achieve goals · Systems drive processes → Intelligence drives processes
**3 SDLC:** Requirements → Design → Development → Testing → Deployment → Maintenance · Agentic: Business Goals → Agent Design → Knowledge Design → Memory Design → Tool Integration → Behavior Testing → Deployment → Continuous Learning · Major difference: Traditional code-centric engineering vs Agentic AI behavior-centric engineering
**4 Team:** Business Analyst · Software Developer · QA Engineer · DevOps Engineer · Solution Architect · Project Manager → Agent Architect · AI Product Owner · Knowledge Engineer · Prompt Engineer · AI Safety Engineer · LLMOps Engineer · AgentOps Engineer · AI Governance Lead · กลาง: Workforce evolution — New roles created, +40% AI-specific engineering functions
**5 Data & knowledge:** Structured Data → Database → Reports · Agentic knowledge layer: Structured data · Documents · Emails · Policies · Images · Videos · Knowledge Graph · Vector Database · New components: Semantic Memory · Knowledge Base · Vector Search · Knowledge Graph · Context Engine
**6 Tech stack:** Frontend · Backend · Database · Infrastructure → Agent Layer · Reasoning Engine · Memory Layer · Planning Engine · Knowledge Layer · Tool Layer · Guardrails · LLMOps · Infrastructure · Additional layers: AI Models · Agent Frameworks · Memory Systems · Vector Databases · Agent Orchestration · AI Governance
**7 Testing:** Functional · Regression · UAT · Performance · Integration → Goal Completion · Reasoning Validation · Hallucination · Agent Collaboration · Safety Validation · Adversarial · Explainability · Behavioral Evaluation · New focus: testing outcomes instead of functions
**8 Infrastructure:** Virtual Machines · Cloud Servers · Containers · Databases · Networking → Foundation Models · GPU Clusters · Vector Databases · Agent Runtime · Memory Stores · RAG Layer · Agent Observability · AI Governance · Shift: compute-centric → intelligence-centric
**9 Security:** Authentication · Authorization · Network Security · Encryption → Prompt Injection Defense · Agent Audit Trails · Governance Policies · Tool Access Control · Memory Protection · Explainability Layer · Risk Monitoring · Shift: protecting systems → governing autonomous decisions
**10 Operations:** DevOps era: CI/CD · Monitoring · Logging · Deployment → AgentOps era: PromptOps · ModelOps · KnowledgeOps · MemoryOps · LLMOps · AgentOps · Continuous improvement loop: Observe → Evaluate → Learn → Improve
**Enterprise of the future:** Today: People + Applications + Processes · Tomorrow: People + AI Agents + Digital Workers + Applications + Autonomous Processes
**The great transformation:** traditional software development สร้างระบบที่ทำตามกฎ → agentic AI development สร้าง digital worker ที่ทำงานถึงผลลัพธ์ทางธุรกิจ (เรียบเรียง)
**คำปิด:** Applications are becoming tools. Agents are becoming the workforce. · The next era of enterprise technology has begun.
**แถบล่าง:** More intelligent decisions · Higher productivity · Continuous learning · Greater agility · Scalable automation · Sustainable growth
**โครงสร้างภาพ:** ตาราง 10 กล่องมีเลขกำกับ (แถวบน 2 กล่องใหญ่, แถวกลาง 3, แถวล่าง 5) ทุกกล่องเป็นคอลัมน์ "เดิม" ซ้าย และ "agentic" ขวา บางกล่องมีกล่องสรุปเพิ่มด้านขวา · แถบล่างสามส่วน: Today → Tomorrow, The great transformation, คำปิด · อ่านตามเลข 1 → 10 ข้อความหลักอยู่คำปิดมุมขวาล่าง
**สิ่งที่ภาพเพิ่มจากข้อความ:** วางเทียบทีละมิติจนเห็นว่าการเปลี่ยนแปลงกระจายทั้งทีม ทดสอบ security และ ops ไม่ใช่แค่ตัวโมเดล

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| +40% AI-specific engineering functions / ตำแหน่งงานใหม่ | ⚠️ ยังไม่ได้ตรวจ — ภาพไม่ระบุแหล่งและไม่บอกว่า 40% ของอะไร | — |
| (บริบทเพิ่ม) Gartner: โครงการ agentic AI มากกว่า 40% จะถูกยกเลิกภายในสิ้นปี 2027 | ✅ ยืนยัน (สื่อรายงาน press release ของ Gartner มิ.ย. 2025) | สื่อ: [The Star](https://www.thestar.com.my/tech/tech-news/2025/06/25/over-40-of-agentic-ai-projects-will-be-scrapped-by-2027-gartner-says) · [W.Media](https://w.media/over-40-percent-of-agentic-ai-projects-could-face-the-axe-by-end-of-2027-gartner/) |
| "ปฏิรูปใหญ่ที่สุดตั้งแต่ Cloud และ Mobile" (คำบรรยายที่แนบ) | ⚠️ ความเห็น ไม่ใช่ข้อเท็จจริงที่ตรวจได้ | — |

### แหล่งอ้างอิง
- infographic ต้นฉบับและคำอธิบายภาษาไทยที่ผู้ใช้แนบมา
- [Over 40% of agentic AI projects will be scrapped by 2027, Gartner says — The Star](https://www.thestar.com.my/tech/tech-news/2025/06/25/over-40-of-agentic-ai-projects-will-be-scrapped-by-2027-gartner-says)
