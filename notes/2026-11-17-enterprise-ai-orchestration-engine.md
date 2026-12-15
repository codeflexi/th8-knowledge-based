---
title: Enterprise AI orchestration engine — สิ่งที่แยก demo ออกจากระบบจริงคือชั้นรอบโมเดล
source: infographic "Inside the Enterprise AI Orchestration Engine" — Sudarshan Reddy Gurampatti (ตามที่ระบุในภาพ) + โพสต์ประกอบที่ผู้ใช้แปะมา
source_date: unknown
captured: 2026-11-17
type: infographic
tags: [#AI-architecture, #AI-agent, #LLMOps, #AI-governance]
related: [[2026-11-16-ai-agent-reference-architecture]], [[2026-11-17-eaga-constitutional-governance-architecture]], [[2026-11-12-ai-agent-context-types]], [[2026-11-11-multi-agent-orchestration-vs-swarm]], [[2026-11-17-traditional-vs-agentic-development]], [[2026-11-17-ai-replayability]], [[2026-11-17-digital-workforce-system-challenges]], [[2026-11-17-enterprise-ai-data-leak-points]], [[2026-11-17-ai-agent-end-to-end-loop]], [[2026-11-17-visualizing-rag-pipeline]], [[2026-11-18-enterprise-ai-platform-before-use-cases]], [[2026-11-20-enterprise-ai-gateway-architecture]], [[2026-11-23-kafka-llm-event-driven-backbone]], [[2026-11-23-gartner-boat-orchestration]], [[2026-12-02-agentic-harness-case-study]], [[2026-12-14-ai-pilot-vs-actual-implementation]]
---

# Enterprise AI orchestration engine — สิ่งที่แยก demo ออกจากระบบจริงคือชั้นรอบโมเดล

**Infographic:** [ai-orchestration-engine-infographic.html](../assets/ai-orchestration-engine-infographic.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

**Replica:** [ai-orchestration-engine-replica.html](../assets/ai-orchestration-engine-replica.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

<!-- ═══ ชั้น 1: สรุปหน้าเดียว ═══ -->
## สรุปหน้าเดียว
**แก่นในประโยคเดียว:** ระบบ AI ที่ใช้งานจริงไม่ได้ต่างจาก demo ที่โมเดล แต่ต่างที่ชั้นรอบโมเดล: ประกอบบริบทให้ถูก ตรวจสิทธิ์ เลือกโมเดลตามความยาก เรียกเครื่องมืออย่างทนทาน ตรวจคำตอบก่อนส่ง และวัดทุกอย่างเพื่อปรับปรุง
**ภาพเปรียบ:** ห้องฉุกเฉินโรงพยาบาล: พยาบาลคัดกรองก่อน (intent) ดึงประวัติคนไข้ (context) ตรวจสิทธิ์การรักษา (policy) เคสเบาให้แพทย์เวร เคสหนักเรียกแพทย์เฉพาะทาง (router) สั่ง lab หลายอย่างพร้อมกัน (tools) ตรวจผลก่อนจ่ายยา (validation) และบันทึกทุกขั้นเพื่อทบทวน (observability) ไม่มีโรงพยาบาลไหนให้ศาสตราจารย์ตรวจทุกเคส
**จำ 3 ข้อ**
1. **บริบทถูกก่อน โมเดลเก่ง** — memory, RAG, ประวัติสนทนา ที่ผ่านการตรวจสิทธิ์แล้ว สำคัญกว่าการเลือกโมเดลใหญ่สุด
2. **โมเดลเล็กสำหรับงานง่าย** — router เลือกโมเดลตามความยาก ถ่วงต้นทุน คุณภาพ เวลา
3. **ตรวจก่อนส่ง วัดหลังส่ง** — groundedness, hallucination, business rules ก่อนตอบ แล้ววัด latency, token, cache hit, tool success, business KPI
**คำช่วยจำ:** "บริบทก่อน · เล็กก่อนใหญ่ · ตรวจแล้ววัด"
**ภาพรวมเป็นขั้นตอน:** User request → Intent classification → Context → Policy & security → Model router → Tool orchestration → Response validation → Enterprise response → Observability
**Think on Your Feet (60–90 วินาที)** — โครง: Problem → Cause → Solution
> หลายคนคิดว่า orchestration คือต่อ LLM เข้ากับเครื่องมือไม่กี่ตัว… ปัญหา demo ทำงานดีในห้องประชุม แต่พอใช้จริง ค่าใช้จ่ายพุ่ง คำตอบหลุด เครื่องมือล่มแล้วทั้งระบบค้าง… สาเหตุ ทุกคำขอถูกส่งไปโมเดลใหญ่ที่สุด ไม่มีการตรวจคำตอบ และไม่มีใครวัดอะไรเลย… ทางแก้ ทำเหมือนห้องฉุกเฉิน คัดกรองก่อน เคสง่ายใช้โมเดลเล็ก เคสยากค่อยเรียกโมเดลใหญ่ เรียกเครื่องมือแบบมี timeout และทางสำรอง ตรวจคำตอบก่อนส่ง และวัดทุกขั้น… ระบบ AI ของคุณตอนนี้ กี่เปอร์เซ็นต์ของคำขอที่จริง ๆ โมเดลเล็กก็ตอบได้
**ทำพรุ่งนี้ได้เลย:** ดึง log คำขอ 200 รายการล่าสุด จัดกลุ่มเป็นง่าย กลาง ยาก แล้วดูว่ากลุ่มง่ายจ่ายค่าโมเดลใหญ่ไปเท่าไร
**⚠️ ข้อควรระวัง:** ลำดับในภาพประกอบบริบท (RAG) ก่อนตรวจสิทธิ์ ถ้าทำตามตรง ๆ ข้อมูลที่ผู้ใช้ไม่มีสิทธิ์อาจหลุดเข้า context ได้ · semantic cache ต้องแยกตามสิทธิ์ผู้ใช้ ไม่งั้นคำตอบของคนหนึ่งไปถึงอีกคน

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## ต้นฉบับพูดว่า vs ตีความ
**ตอบคำถาม:** ชั้น orchestration ของระบบ AI องค์กรต้องมีอะไรบ้าง ถึงจะพาจาก demo ไปใช้จริง · **ทำไมตอนนี้:** องค์กรผ่านช่วง proof of concept แล้ว ปัญหาที่เจอคือค่าใช้จ่าย ความน่าเชื่อถือ และ governance ไม่ใช่ความฉลาดของโมเดล
| ต้นฉบับพูดว่า | เราตีความว่า |
|---|---|
| orchestration ตัดสินว่าจะ execute คำขออย่างไร ไม่ใช่แค่เรียกโมเดลไหน | ชั้นนี้คือ "ระบบปฏิบัติการ" ของงาน AI โมเดลเป็นแค่ส่วนหนึ่งที่สลับได้ |
| Cost-aware router: small / medium / large ตามความซับซ้อนของ prompt | งานส่วนใหญ่ในองค์กรเป็นคำถามซ้ำ ๆ โมเดลเล็กพอ แต่ router เองต้องแม่น ไม่งั้นงานยากไปตกที่โมเดลเล็ก |
| Tool engine: parallel, retry with backoff, circuit breaker, timeout, fallback, human approval | ใช้แนวทาง reliability ของ microservices กับการเรียกเครื่องมือของ agent |
| Response validation: groundedness, accuracy, hallucination, policy, confidence, business rules | ตรวจที่ "คำตอบ" ได้ แต่ "การกระทำ" ที่ทำไปแล้วผ่านเครื่องมือต้องตรวจก่อนลงมือ |
| Observability: latency, token, cost, cache hit, tool success, model utilization, retry, hallucination rate, user feedback, business KPI | วัดทั้งด้านเทคนิคและด้านธุรกิจในที่เดียว ถึงจะรู้ว่าการปรับ router หรือ cache ช่วยจริงไหม |

## หลักการสำคัญ
1. **สิทธิ์ก่อนค้นหา** — RAG ต้องค้นเฉพาะเอกสารที่ผู้ใช้มีสิทธิ์ (permission-aware retrieval) ไม่ใช่ค้นทั้งหมดแล้วกรองทีหลัง
2. **ล้มอย่างมีแผน** — ทุกเครื่องมือมี timeout, retry ที่จำกัด และทางสำรอง ระบบไม่ควรค้างเพราะ API ตัวเดียว
3. **ตรวจก่อนลงมือ ไม่ใช่หลัง** — การกระทำที่เปลี่ยนข้อมูล (คืนเงิน, ส่งอีเมล) ต้องผ่าน policy หรือคนอนุมัติก่อนเรียกเครื่องมือ
4. **ทุก optimization ต้องวัดผล** — cache, routing, context compression ลดต้นทุนได้ แต่ต้องดูว่าคุณภาพไม่ตก

## เฟรมเวิร์ก
| ขั้น | ทำอะไร | ส่วนประกอบในภาพ |
|---|---|---|
| 0 Intent classification | แยกคำขอตามความซับซ้อน | — |
| 1 Context orchestration | ประกอบบริบทก่อนเรียกโมเดล | session memory, long-term memory, enterprise RAG, context compression, prompt assembly, conversation history, metadata enrichment |
| 2 Policy, security, governance | ให้ทุกคำขอเป็นไปตามนโยบาย | RBAC, PII detection, prompt injection checks, compliance validation, safety filters, approval policies |
| 3 Cost-aware model router | เลือกโมเดลถ่วงต้นทุน คุณภาพ เวลา | small LLM ($) → FAQ · medium ($$) → document summary · large ($$$$) → financial analysis |
| 4 Intelligent tool orchestration | เรียกเครื่องมืออย่างทนทาน | parallel, sequential, dynamic selection, retry with backoff, circuit breaker, timeout, fallback models, response aggregation, human approval · search, database, vector DB, API, knowledge base |
| 5 Response validation | ตรวจก่อนส่ง | groundedness, accuracy, hallucination detection, policy compliance, confidence score, business rules |
| 6 Enterprise response | ส่งผลให้เกิดการกระทำ | AI response → business decision → automation → human review |
**ด้านข้าง (optimization techniques):** semantic cache · adaptive context · model routing · parallel processing · circuit breakers · retry logic · response caching · dynamic prompting
**ฐาน (observability):** latency · token usage · cost · cache hit ratio · tool success rate · model utilization · retry rate · hallucination rate · user feedback · business KPI

## วิเคราะห์ 5 มุม
- **Business:** ต้นทุนต่อคำขอลดได้จาก routing และ cache โดยไม่ต้องลดคุณภาพทั้งหมด วัดเป็นต้นทุนต่องานที่สำเร็จ
- **Technology:** หลายส่วนมีเครื่องมือสำเร็จรูป (gateway, guardrail, eval) ส่วนที่ต้องออกแบบเองคือ router และกฎธุรกิจที่ใช้ตรวจคำตอบ
- **Process:** ต้องมีวงจรทบทวน: ดู hallucination rate และ user feedback ทุกสัปดาห์ แล้วปรับ prompt, router, เอกสาร RAG
**ถ้าทำได้ จะเห็นอะไรเปลี่ยน:** ค่าใช้จ่ายต่อเดือนคาดเดาได้ ระบบไม่ล่มตาม API ภายนอก และตอบได้ว่าคำตอบผิดเพราะบริบท โมเดล หรือเครื่องมือ

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Semantic cache | เก็บคำตอบเดิมไว้ใช้ซ้ำเมื่อคำถามใหม่ "ความหมายใกล้" คำถามเดิม ไม่ต้องเหมือนทุกตัวอักษร | ร้านกาแฟที่รู้ว่า "ลาเต้เย็นหวานน้อย" กับ "ลาเต้เย็น ไม่หวานมาก" คือแก้วเดียวกัน | ลดค่าโมเดลและเวลาตอบของคำถามซ้ำ | "ลาพักร้อนได้กี่วัน" กับ "พักร้อนมีกี่วัน" ใช้คำตอบเดียว | ไม่แยกตามสิทธิ์หรือข้อมูลส่วนตัว คำตอบของคนหนึ่งไปถึงอีกคน · ข้อมูลเปลี่ยนแต่ cache ยังเก่า |
| Context compression | ย่อหรือคัดบริบทก่อนส่งให้โมเดล เหลือเฉพาะส่วนที่เกี่ยวข้อง | สรุปแฟ้มคนไข้หนา ๆ เหลือหน้าเดียวก่อนส่งหมอ | ลด token และลดโอกาสโมเดลหลงกับข้อมูลไม่เกี่ยว | ตัดประวัติแชท 40 ข้อความ เหลือสรุป 5 บรรทัด | ย่อจนตัดรายละเอียดสำคัญ เช่น ตัวเลขหรือเงื่อนไข |
| Groundedness check | ตรวจว่าทุกข้ออ้างในคำตอบมีที่มาจากบริบทที่ให้ไป | ครูตรวจรายงานว่าทุกประโยคมีเชิงอรรถอ้างแหล่ง | ลดคำตอบที่แต่งขึ้นเองในเรื่องนโยบายหรือตัวเลข | คำตอบบอก "คืนสินค้าได้ 30 วัน" ต้องเจอใน policy ที่ดึงมา | grounded ในเอกสารที่ผิดหรือเก่า ก็ยังผิดอยู่ดี |
| Circuit breaker | ตัดการเรียกเครื่องมือที่ล้มต่อเนื่องชั่วคราว แล้วใช้ทางสำรอง แทนการลองซ้ำไปเรื่อย ๆ | เบรกเกอร์ไฟบ้านที่ตัดเมื่อไฟเกิน กันบ้านไหม้ | ระบบไม่ล่มตาม API ภายนอกตัวเดียว | API ค่าขนส่งล้ม 5 ครั้งติด หยุดเรียก 1 นาที ใช้ราคามาตรฐานแทน | ตั้งค่าไวเกินจนตัดบ่อยโดยไม่จำเป็น |
| Fallback model | โมเดลหรือทางเลือกสำรองเมื่อโมเดลหลักล่ม ช้า หรือคำตอบไม่ผ่านการตรวจ | พนักงานสำรองที่เข้าแทนเมื่อคนหลักลา | บริการไม่สะดุดเมื่อผู้ให้บริการโมเดลมีปัญหา | โมเดลหลัก timeout เปลี่ยนไปโมเดลอีกเจ้า | โมเดลสำรองไม่ได้ทดสอบกับ prompt เดิม คุณภาพตกแบบเงียบ ๆ |
**คำที่มีอยู่แล้ว:** [[glossary#Model routing]] — ภาพนี้ใช้ความซับซ้อนของ prompt เป็นเกณฑ์ · [[glossary#Confidence-based routing]] · [[glossary#Evals]] — response validation คือ eval ที่รันทุกคำขอ · [[glossary#Observability]] · [[glossary#Idempotency]] — จำเป็นเมื่อ retry เครื่องมือที่เปลี่ยนข้อมูล · [[glossary#Semantic memory]] — long-term memory ใน context orchestration · [[glossary#Prompt injection]]

## มุมวิพากษ์
- ลำดับ context (1) ก่อน policy (2) ถ้าทำตามตรง ๆ อาจดึงเอกสารที่ผู้ใช้ไม่มีสิทธิ์เข้ามาใน context แล้วค่อยกรอง ควรให้ RBAC คุม retrieval ตั้งแต่ต้น (ความเห็น)
- Response validation อยู่หลัง tool orchestration: การกระทำผ่านเครื่องมือเกิดไปแล้วก่อนตรวจ ภาพมี human approval ใน tool engine แต่ไม่บอกว่างานไหนต้องผ่าน
- ทุกชั้นเพิ่ม latency และต้นทุน การตรวจด้วย LLM-as-judge อาจเพิ่มการเรียกโมเดลอีกเท่าตัว ภาพไม่พูดถึง budget ของแต่ละชั้น
- Router ตามความซับซ้อนของ prompt ฟังง่าย แต่การวัด "ความยาก" เองก็ผิดได้ ต้องมี eval ของ router แยก
- ภาพมีคำสะกดผิด ("OROCHESTRATION", "ORCHESTRATION PROVEMENT") และไม่มีตัวเลขผลลัพธ์ใด ๆ เป็นแผนผังแนวคิด ไม่ใช่ผลวัด

## นำไปใช้
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง (รวมการไม่ทำ) | ตัวชี้วัด (baseline) |
|---|---|---|---|
| แบ่งคำขอเป็นระดับความยาก แล้วลองใช้โมเดลเล็กกับกลุ่มง่าย | AI platform lead | งานยากตกไปโมเดลเล็ก คุณภาพตก · ไม่ทำ = จ่ายโมเดลใหญ่ให้คำถามง่าย | ต้นทุนต่อคำขอ และ % คำตอบผ่าน eval แยกตามระดับ (ต้องวัด baseline ก่อน) |
| ทำ RAG แบบตรวจสิทธิ์ตั้งแต่การค้นหา | Security + data owner | ข้อมูลลับหลุดเข้าคำตอบ | จำนวนเอกสารนอกสิทธิ์ที่ถูกดึง (ทดสอบด้วยชุดเคส) |
| กำหนด timeout, retry, fallback ทุกเครื่องมือ | Engineering lead | retry เครื่องมือที่เปลี่ยนข้อมูลซ้ำ ทำงานซ้อน | tool success rate, % คำขอที่ใช้ทางสำรอง |
| เลือกกฎธุรกิจที่ใช้ตรวจคำตอบ | เจ้าของกระบวนการ | กฎน้อยไป คำตอบผิดผ่าน · กฎมากไป ปฏิเสธเยอะ | % คำตอบถูกบล็อก, % ที่ผู้ใช้แจ้งว่าผิด |
**ตัวอย่างในบริบทไทย (สมมติ):** ผู้ช่วย AI ฝ่ายบุคคลของบริษัทค้าปลีก รับคำถามวันละ 1,500 ข้อ ส่วนใหญ่เรื่องวันลาและสวัสดิการ ทีมให้โมเดลเล็กตอบคำถามที่ตรงกับ FAQ พร้อม semantic cache แยกตามกลุ่มพนักงาน ส่วนคำถามเรื่องคำนวณเงินชดเชยส่งไปโมเดลใหญ่ และต้องอ้างข้อบังคับบริษัทได้ทุกข้อ ไม่งั้นส่งต่อเจ้าหน้าที่ วัดต้นทุนต่อคำถามและจำนวนคำตอบที่เจ้าหน้าที่ต้องแก้

## เล่าต่อ
- **ถาม (เข้าใจ):** orchestration ต่างจาก agent framework ยังไง → **ตอบ:** framework ช่วยเขียน agent ส่วน orchestration engine คือชั้นที่คุมทุกคำขอในองค์กร: สิทธิ์ การเลือกโมเดล การตรวจ และการวัด อาจสร้างบน framework ก็ได้
- **ถาม (ท้าทาย):** มีหลายชั้นแบบนี้ไม่ช้าเหรอ → **ตอบ:** ช้าลงแน่ จึงต้องเลือกว่าคำขอแบบไหนผ่านชั้นไหน คำถาม FAQ ที่เจอ cache ข้ามได้เกือบทั้งหมด งานที่เปลี่ยนข้อมูลต้องผ่านครบ
- **ถาม (เริ่มยังไง):** ทีมเล็กควรทำชั้นไหนก่อน → **ตอบ:** observability ก่อน เพราะไม่วัดก็ไม่รู้ว่าต้นทุนและความผิดพลาดอยู่ตรงไหน จากนั้น timeout/fallback ของเครื่องมือ แล้วค่อยทำ router

## ทบทวนความจำ
1. ภาพแบ่ง orchestration engine เป็นกี่ขั้นหลักอะไรบ้าง → 6: context, policy/security/governance, cost-aware router, tool orchestration, response validation, enterprise response
2. Router เลือกโมเดลด้วยอะไร และถ่วงอะไร → ความซับซ้อนของ prompt · ถ่วง cost, quality, latency
3. Tool engine ใช้กลไกทนทานอะไรบ้าง → parallel, retry with backoff, circuit breaker, timeout, fallback, human approval
4. Response validation ตรวจอะไร → groundedness, accuracy, hallucination, policy compliance, confidence score, business rules
5. ข้อควรระวังเรื่องลำดับในภาพคืออะไร → ประกอบ context (RAG) ก่อนตรวจสิทธิ์ อาจดึงข้อมูลนอกสิทธิ์ ควรตรวจสิทธิ์ตั้งแต่การค้นหา

## เชื่อมโยง
- [[2026-11-16-ai-agent-reference-architecture]] — 6 ส่วนของ agent ระดับองค์กร ทับกับ 6 ขั้นนี้ แต่เน้น policy นอกโมเดลและการลงมือแบบย้อนได้มากกว่า
- [[2026-11-17-eaga-constitutional-governance-architecture]] — EAGA บอกว่าต้องคุมอะไร ภาพนี้บอกว่าชั้น runtime ทำงานอย่างไรทีละคำขอ
- [[2026-11-12-ai-agent-context-types]] — context orchestration ในภาพคือการเลือก context แบบ "รู้" ทุกชิ้นมีราคาเป็น token
- [[2026-11-11-multi-agent-orchestration-vs-swarm]] — tool orchestration engine เป็นแบบ orchestrator ที่มีรั้ว
- [[2026-11-17-traditional-vs-agentic-development]] — มิติ testing และ ops ในภาพนั้น ปรากฏที่นี่เป็น response validation และ observability
- [[2026-11-17-ai-replayability]] — ผู้สร้างภาพคนเดียวกัน ชั้น observability ในภาพนั้นวัดภาพรวม ส่วน replay ตรวจรายการตัดสินใจ
- [[2026-11-17-digital-workforce-system-challenges]] — "autonomous workflows" และ "scalable AI operating model" ต้องมีชั้น orchestration แบบนั้นรองรับ
- [[2026-11-17-enterprise-ai-data-leak-points]] — ชั้น policy (RBAC, PII detection) และ response validation คือที่อุดข้อ 1, 4, 8
- [[2026-11-17-ai-agent-end-to-end-loop]] — ภาพนั้นมองระดับองค์กรหลายคำขอ ภาพนี้มองวงของ agent ตัวเดียว
- [[2026-11-17-visualizing-rag-pipeline]] — enterprise RAG และ context compression คือขั้น context orchestration ของภาพนั้น
- [[2026-11-18-enterprise-ai-platform-before-use-cases]] — ไส้ในของชั้น 2–3: router, context, validation
- [[2026-11-20-enterprise-ai-gateway-architecture]] — orchestrator ที่อยู่หน้า agent gateway
- [[2026-11-23-kafka-llm-event-driven-backbone]] — agent orchestrator ที่เป็น consumer ในภาพนี้
- [[2026-11-23-gartner-boat-orchestration]] — orchestration engine สำหรับ AI ส่วนหนึ่งของ BOAT Core
- [[2026-12-02-agentic-harness-case-study]] — orchestration engine ระดับองค์กร ใหญ่กว่า harness ของ agent ตัวเดียว
- [[2026-12-14-ai-pilot-vs-actual-implementation]] — orchestration engine, router และ validation

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->
## ภาคผนวก
### ข้อความจากภาพ
**แหล่งภาพ:** infographic แนวตั้ง ท้ายภาพเขียน "Created by Sudarshan Reddy Gurampatti" · ผู้ใช้แนบโพสต์ภาษาอังกฤษประกอบ (จบด้วยคำถามว่าความสามารถไหนสำคัญที่สุด)
**หัวเรื่อง:** Inside the Enterprise AI Orchestration Engine · ชั้นปัญญาที่เปลี่ยน AI demo เป็นระบบองค์กรที่พร้อมใช้จริง (เรียบเรียง)
**ทางไหลกลาง:** User request → Intent classification (route the request by complexity) → 1 → 2 → 3 → 4 → 5 → 6 → Observability → Enterprise AI orchestration
**1 Context orchestration** (สร้างบริบทที่ถูกก่อนเรียกโมเดล): Session memory · Long-term memory · Enterprise RAG · Context compression · Prompt assembly · Conversation history · Metadata enrichment
**2 Policy + security + governance** (ให้ทุกคำขอเป็นไปตามนโยบายองค์กร): RBAC · PII detection · Prompt injection checks · Compliance validation · Safety filters · Approval policies
**3 Cost-aware model router** (เลือกโมเดลให้สมดุลต้นทุน คุณภาพ เวลา): Prompt complexity → Small LLM ($) — FAQ (simple Q&A) → small model · Medium LLM ($$) — document summary (medium complexity) → medium model · Large LLM ($$$$) — financial analysis (complex reasoning) → large reasoning model · Automatically balance: cost · quality · latency
**4 Intelligent tool orchestration** (ลงมือให้ทนทานด้วยเครื่องมือที่ถูก): กล่อง "TOOL OROCHESTRATION ENGINE" (สะกดผิดในภาพ) · Parallel execution · Sequential workflows · Dynamic tool selection · Retry with exponential backoff · Circuit breaker · Timeout management · Fallback models · Response aggregation · Human approval · Agent → Search · Database · Vector DB · API · Knowledge base (running in parallel)
**5 Response validation** (ตรวจก่อนส่งคำตอบ): Groundedness (check facts) · Accuracy (check correctness) · Hallucination detection · Policy compliance · Confidence score · Business rules
**6 Enterprise response** (ส่งคำตอบและขับผลลัพธ์): AI response (structured output) → Business decision (insights & actions) → Automation (system actions) → Human review (approval / oversight)
**Optimization techniques (แถบขวา เส้นประชี้เข้าขั้น 1, 3, 4, 5):** Semantic cache · Adaptive context · Model routing · Parallel processing · Circuit breakers · Retry logic · Response caching · Dynamic prompting
**Observability & orchestration "provement"** (น่าจะหมายถึง improvement — อนุมาน): Latency · Token usage · Cost · Cache hit ratio · Tool success rate · Model utilization · Retry rate · Hallucination rate · User feedback · Business KPI
**แถบล่าง:** Enterprise AI orchestration — Reliability · Scalability · Cost optimization · Security · Governance · Performance · Continuous improvement
**โครงสร้างภาพ:** flow แนวตั้งบนลงล่าง 6 กล่องมีเลขและคำอธิบาย "Purpose" ด้านซ้าย · แต่ละขั้นมีสีของตัวเอง (เขียว, เขียว, น้ำเงิน, ม่วง, ส้ม, เขียวน้ำทะเล) · แถบ optimization ด้านขวาเชื่อมเข้าหลายขั้น · ฐานเป็น observability และแถบน้ำเงินเข้ม · ข้อความหลักอยู่ที่ router (กล่องใหญ่สุดตรงกลาง)
**สิ่งที่ภาพเพิ่มจากข้อความ:** ทำให้เห็นว่า router เป็นแค่หนึ่งในหกขั้น และ optimization เป็นเทคนิคที่เสียบได้หลายจุด ไม่ใช่ขั้นแยก

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| Routing ตามความซับซ้อน ลดต้นทุนโดยไม่เสียคุณภาพ | ✅ ยืนยันในงานวิจัย — RouteLLM (Ong et al., LMSYS/UC Berkeley, มิ.ย. 2024) รายงานประหยัดต้นทุนได้มากกว่า 2 เท่าในบางกรณีโดยคงคุณภาพคำตอบ | งานวิจัย: [RouteLLM (arXiv 2406.18665)](https://arxiv.org/abs/2406.18665) |
| ผู้สร้างภาพคือ Sudarshan Reddy Gurampatti | ⚠️ ตามที่เขียนในภาพ ไม่ได้ตรวจกับโพสต์ต้นทาง | — |
| ภาพไม่มีตัวเลขผลลัพธ์ (ต้นทุน %, latency) ให้ตรวจ | — เป็นแผนผังแนวคิด | — |

### แหล่งอ้างอิง
- infographic ต้นฉบับและโพสต์ประกอบที่ผู้ใช้แนบมา
- [Ong et al., RouteLLM: Learning to Route LLMs with Preference Data (arXiv 2406.18665)](https://arxiv.org/abs/2406.18665)
