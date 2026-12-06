---
title: AI agent ทำงานอย่างไรตั้งแต่ต้นจนจบ — โมเดลแค่ขอ แอปเป็นคนทำ และวงต้องมีจุดหยุด
source: infographic "How an AI Agent Works End-to-End — From a user's goal to a finished, checked task" — Prashant Rathi (ตามที่ระบุในภาพ) + โพสต์ประกอบที่ผู้ใช้แปะมา
source_date: unknown
captured: 2026-11-17
type: infographic
tags: [#AI-agent, #AI-architecture, #LLMOps, #agentic-AI]
related: [[2026-11-16-ai-agent-reference-architecture]], [[2026-11-12-ai-agent-context-types]], [[2026-11-17-enterprise-ai-orchestration-engine]], [[2026-11-17-ai-replayability]], [[2026-11-17-enterprise-ai-data-leak-points]], [[2026-11-18-ai-agent-operating-foundation]], [[2026-11-20-ai-agent-cost-context-engineering]], [[2026-11-23-nine-ai-concepts-before-buying]], [[2026-12-01-what-is-agentic-ai-loop]]
---

# AI agent ทำงานอย่างไรตั้งแต่ต้นจนจบ — โมเดลแค่ขอ แอปเป็นคนทำ และวงต้องมีจุดหยุด

**Infographic:** [ai-agent-loop-infographic.html](../assets/ai-agent-loop-infographic.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

**Replica:** [ai-agent-loop-replica.html](../assets/ai-agent-loop-replica.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

<!-- ═══ ชั้น 1: สรุปหน้าเดียว ═══ -->
## สรุปหน้าเดียว
**แก่นในประโยคเดียว:** agent คือวงที่หมุนซ้ำ: ประกอบ context → โมเดลคิดและเลือก (เรียกเครื่องมือหรือตอบ) → แอปเป็นคนรันเครื่องมือหลังตรวจสิทธิ์ → ผลกลับเข้า context → ตรวจว่าเสร็จหรือชนลิมิตหรือยัง แล้วจึงตอบพร้อม guardrail, trace และการประเมินผล
**ภาพเปรียบ:** เชฟกับผู้ช่วยในครัว: เชฟอ่านออเดอร์และสูตร (context) คิดว่าต้องทำอะไรก่อน (plan) แล้ว "สั่ง" ผู้ช่วยให้หยิบของ (tool call) ผู้ช่วยเป็นคนเปิดตู้เย็นจริงและตรวจว่าของนั้นเชฟใช้ได้ไหม (safety check) เชฟชิมแล้วสั่งต่อ (loop) และมีกติกาว่าถ้าเกิน 20 นาทีหรือพลาดซ้ำสามครั้งต้องเรียกหัวหน้า (stop limits) ก่อนเสิร์ฟมีคนตรวจจาน (guardrail)
**จำ 3 ข้อ**
1. **โมเดลไม่ลงมือเอง** — มันส่งคำขอเรียกเครื่องมือ แอปของเราเป็นคนรัน ดังนั้นการตรวจสิทธิ์และคนอนุมัติอยู่ในแอป ไม่ใช่ใน prompt
2. **ทุกอย่างที่โมเดลรู้อยู่ใน context window** — system prompt, เครื่องมือ, memory, เอกสาร, เป้าหมาย ผลเครื่องมือทุกรอบก็ถูกเติมเข้าไป
3. **วงต้องมีจุดหยุด** — max steps, token budget, time limit, repeated errors แล้วจบด้วย guardrail, trace และ evaluation
**คำช่วยจำ:** "โมเดลขอ แอปทำ · context คือทั้งโลก · วงต้องมีเบรก"
**ภาพรวมเป็นขั้นตอน:** Input & context → [Reason & plan → Act (tool call) → Observe & remember → Loop control] วนซ้ำ → Respond & oversee
**Think on Your Feet (60–90 วินาที)** — โครง: Problem → Cause → Solution
> หลายคนคิดว่า agent คือ LLM ที่ต่อเครื่องมือไม่กี่ตัว… ปัญหา พอขึ้นระบบจริง agent วนไม่จบ เผาเงินค่า token หรือทำสิ่งที่ไม่ควรทำ… สาเหตุ เพราะเข้าใจผิดว่าโมเดลลงมือเอง จึงไปคุมที่ prompt และไม่ได้ตั้งจุดหยุด… ทางแก้ มองแบบครัว เชฟสั่ง ผู้ช่วยทำ ผู้ช่วยตรวจก่อนหยิบของทุกครั้ง มีนาฬิกาจับเวลาและกติกาว่าพลาดกี่ครั้งต้องเรียกหัวหน้า และมีคนตรวจจานก่อนเสิร์ฟ… agent ที่ทีมคุณสร้าง ตั้งไว้ว่าวนได้สูงสุดกี่รอบ
**ทำพรุ่งนี้ได้เลย:** เปิดโค้ด agent ที่มีอยู่ แล้วหาว่ามี max steps, token budget และ timeout หรือยัง ถ้าไม่มี ใส่สามค่านี้ก่อนทำอย่างอื่น
**⚠️ ข้อควรระวัง:** ตัวอย่างในภาพมีกฎ "read-only" แต่ให้เครื่องมือ send_email ซึ่งเป็นการเขียนออกนอกระบบ ต้องมีคนอนุมัติ · เครื่องมือบางแบบผู้ให้บริการรันให้ (server tools) ไม่ได้รันในแอปเราทั้งหมด

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## ต้นฉบับพูดว่า vs ตีความ
**ตอบคำถาม:** agent ทำงานจริงอย่างไรตั้งแต่รับเป้าหมายจนได้งานที่ตรวจแล้ว · **ทำไมตอนนี้:** ทีมจำนวนมากสร้าง agent ได้ใน demo แต่ไม่รู้ว่าส่วนไหนต้องเพิ่มเมื่อใช้งานจริง
| ต้นฉบับพูดว่า | เราตีความว่า |
|---|---|
| ทุกอย่างที่โมเดลเห็นถูกแพ็กรวมใน context window เดียว | ออกแบบ agent คือออกแบบว่าจะใส่อะไรลง context ทุกชิ้นเพิ่มต้นทุนและความเสี่ยงรั่ว |
| โมเดลไม่ลงมือเอง มันส่งคำขอเรียกเครื่องมือหรือคำตอบ | จุดคุมความปลอดภัยที่แน่นอนคือก่อนแอปรันเครื่องมือ ไม่ใช่ใน prompt |
| Safety check: agent identity, allowed scope, human approval if risky | ทุก tool call ต้องผ่านด่านเดียวกัน ไม่ว่าโมเดลจะ "ตั้งใจ" อะไร |
| Short-term memory (งานนี้) vs long-term memory (ข้าม session) | memory ระยะยาวคือที่เก็บข้อมูลถาวร ต้องมีขอบเขตต่อผู้ใช้และวันหมดอายุ |
| ส่วนใหญ่ใช้หลายรอบ reason-act-observe และ trace กับ evaluation ป้อนกลับไปปรับ prompt เครื่องมือ guardrail | agent ที่ดีขึ้นมาจากการวัดและปรับ ไม่ใช่จากโมเดลใหม่อย่างเดียว |

## หลักการสำคัญ
1. **คุมที่ด่านรันเครื่องมือ** — prompt ขอได้ แต่ด่านในแอปคือสิ่งที่บังคับได้จริง
2. **ตั้งเบรกก่อนเปิดใช้** — ไม่มี max steps และ budget คือการเซ็นเช็คเปล่า
3. **context มีราคา** — ใส่เท่าที่จำเป็น ย่อผลเครื่องมือก่อนเติมกลับ
4. **บันทึกทุกขั้น** — trace คือสิ่งเดียวที่บอกได้ว่าทำไม agent ทำแบบนั้น

## เฟรมเวิร์ก
| ขั้น | ทำอะไร | ส่วนประกอบในภาพ |
|---|---|---|
| 01 Input & context | รวมทุกอย่างที่โมเดลต้องรู้ | user goal · system prompt (role, rules, tone) · tool definitions (run_sql, search_crm, send_email) · memory + knowledge (chat history, preferences, retrieved docs) → context window |
| 02 Reason & plan | โมเดลคิดและตัดสินใจขั้นถัดไป | LLM reads context → reason → plan (query, draft, rank) → call a tool หรือ give final answer |
| 03 Act: tool calling | แอปรันเครื่องมือ | tool call (run_sql quarter Q3, top 3) → safety check (identity, scope, approval) → execute (API, database, code, web search, MCP server) → tool result |
| 04 Observe & remember | ผลกลับเข้า context | observation (context + tool result) → short-term memory → long-term memory → reflect (data complete, email not sent yet) |
| 05 Loop control | ตัดสินว่าวนต่อหรือหยุด | goal met? · stop limits (max steps, token budget, time limit, repeated errors) → ไม่เสร็จและยังไม่ชนลิมิต: กลับขั้น 2 · เสร็จหรือชนลิมิต: ไปขั้น 6 |
| 06 Respond & oversee | ตอบและกำกับ | output guardrails (no harmful content, no private data, grounded) → final answer → trace → evaluate (task success, cost, latency) |
**Agent loop:** ขั้น 2–5 วนซ้ำจนบรรลุเป้าหมายหรือชนลิมิต (ตรงกับแนว ReAct: reason → act → observe)

## วิเคราะห์ 5 มุม
- **Technology:** โครงนี้เป็นกลางต่อผู้ให้บริการ ใช้กับ API ของเจ้าไหนก็ได้ ส่วน MCP ทำให้เครื่องมือใช้ซ้ำข้าม agent ได้
- **Process:** evaluation (task success, cost, latency) ต้องมีชุดทดสอบและรอบทบทวน ไม่ใช่ดูเป็นครั้งคราว
- **People:** คนอนุมัติงานเสี่ยงต้องมีเวลาและข้อมูลพอ ไม่งั้นกด "อนุมัติ" อัตโนมัติ
**ถ้าทำได้ จะเห็นอะไรเปลี่ยน:** agent ไม่วนไม่จบ ค่าใช้จ่ายต่องานคาดเดาได้ และทุกการกระทำตามรอยได้

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Agent loop | วงที่โมเดลคิด → เรียกเครื่องมือ → ดูผล → คิดต่อ ซ้ำจนเสร็จหรือชนลิมิต | เชฟชิมแล้วปรับรสซ้ำจนพอใจ | งานหลายขั้นจบได้โดยคนไม่ต้องส่งต่อทีละขั้น | ค้นยอดขาย → จัดอันดับ → ร่างอีเมล → ส่ง | ไม่มีเงื่อนไขหยุด วนจนหมดงบ |
| Context window | ทุกข้อความที่ส่งให้โมเดลในหนึ่งครั้ง: system prompt, เครื่องมือ, memory, เอกสาร, ผลเครื่องมือ | ถาดที่วางทุกอย่างที่เชฟจะใช้ทำจานนี้ | ของที่ไม่อยู่ในถาด โมเดลไม่รู้ ของที่อยู่ในถาดมีราคาเป็น token | ผล SQL 3 แถวถูกเติมเข้า context รอบถัดไป | ใส่ทุกอย่างเผื่อไว้ ต้นทุนบาน และข้อมูลลับรั่วได้ |
| Tool call | คำขอแบบมีโครงสร้างที่โมเดลส่งออกมาให้แอปรันฟังก์ชันพร้อมพารามิเตอร์ | ใบสั่งของที่เชฟเขียนให้ผู้ช่วย | ทำให้ตรวจ บันทึก และอนุมัติได้ก่อนลงมือ | run_sql({quarter: "Q3", top: 3}) | คิดว่าโมเดล "รันเอง" เลยไม่ใส่ด่านตรวจ |
| Stop limits | เกณฑ์หยุดวง: จำนวนรอบ, token budget, เวลา, ข้อผิดพลาดซ้ำ | นาฬิกาจับเวลาในครัว และกติกาพลาดสามครั้งเรียกหัวหน้า | คุมต้นทุนและความเสียหายเมื่อ agent หลง | หยุดที่ 15 รอบหรือ 50,000 token | ตั้งต่ำไปจนงานจริงไม่จบ |
| Execution trace | บันทึกทุกขั้นของ agent: prompt, tool call, ผล, การตัดสินใจ | บันทึกการทำงานของครัวทุกออเดอร์ | หาสาเหตุเมื่อผิด และใช้ปรับปรุง | trace แสดงว่ารอบที่ 4 เรียก search_crm ผิดพารามิเตอร์ | เก็บ trace ที่มีข้อมูลลับโดยไม่ปิดบัง |
**คำที่มีอยู่แล้ว:** [[glossary#MCP (Model Context Protocol)]] — หนึ่งในวิธี execute ในขั้น 3 · [[glossary#Agent memory (historical context)]] · [[glossary#Semantic memory]] — long-term memory · [[glossary#Human-in-the-loop / Approval gate]] — human approval if risky · [[glossary#Evals]] — ขั้น 6 · [[glossary#Tool gateway / Policy enforcement point]] — ที่ตั้งของ safety check

## มุมวิพากษ์
- ตัวอย่างในภาพขัดกันเอง: system prompt บอก "read-only" แต่มีเครื่องมือ send_email และคำตอบสุดท้ายคือ "Sent" ถ้าส่งอีเมลได้ต้องผ่านการอนุมัติ และ output guardrail "no private data leaked" ต้องตรวจก่อนส่งอีเมล ไม่ใช่หลัง
- "แอปรันเครื่องมือ ไม่ใช่โมเดล" ถูกสำหรับ client tools แต่ผู้ให้บริการบางรายมี server tools (เช่น web search, code execution) ที่รันบนโครงสร้างของผู้ให้บริการ ด่านตรวจของเราจึงไม่ครอบคลุมทุกเครื่องมือ
- ภาพวาด output guardrail หลังวงจบ แต่การกระทำในวง (ขั้น 3) เกิดไปแล้ว guardrail ที่สำคัญคือ safety check ก่อนแต่ละ tool call
- ไม่พูดถึง prompt injection จากผลเครื่องมือ (เช่น เอกสารที่ดึงมามีคำสั่งซ่อน) ซึ่งเข้ามาทางขั้น 4
- เป็นแผนภาพการศึกษาที่ดี ไม่มีตัวเลขให้ตรวจ ค่าลิมิตจริงต้องตั้งจากงานของเรา

## นำไปใช้
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง (รวมการไม่ทำ) | ตัวชี้วัด (baseline) |
|---|---|---|---|
| ตั้ง stop limits ทุก agent | Engineering lead | ตั้งต่ำไปงานไม่จบ · ไม่ทำ = วนไม่จบ เผางบ | % งานที่ชนลิมิต, token ต่องาน |
| แยกเครื่องมืออ่านกับเครื่องมือเขียน เครื่องมือเขียนต้องผ่านการอนุมัติ | Security + เจ้าของกระบวนการ | งานช้าลง | % tool call ประเภทเขียนที่มีผู้อนุมัติ |
| เก็บ trace ทุกขั้นพร้อมปิดบัง PII | Platform / SRE | trace กลายเป็นที่รั่ว | % งานที่มี trace ครบ |
| ชุด eval วัด task success, cost, latency ก่อนปล่อยเวอร์ชันใหม่ | QA lead | ชุดทดสอบไม่สะท้อนงานจริง | ค่าทั้งสามเทียบเวอร์ชันก่อน (ต้องวัด baseline ก่อน) |
**ตัวอย่างในบริบทไทย (สมมติ):** ทีมขายของบริษัทจัดจำหน่ายใช้ agent "สรุปลูกค้า 3 อันดับแรกของไตรมาสแล้วส่งอีเมลให้ผู้จัดการ" รอบแรก agent วน 40 รอบเพราะ SQL ผิดซ้ำ ใช้ token เกินงบหลายเท่า ทีมใส่ max steps 12 และ repeated errors 3 ครั้งให้หยุดแล้วแจ้งคน แยก send_email เป็นเครื่องมือที่ต้องกดอนุมัติ และเก็บ trace ทุกรอบ หลังปรับ งานจบเฉลี่ย 5 รอบ และไม่มีอีเมลออกโดยไม่มีคนเห็น

## เล่าต่อ
- **ถาม (เข้าใจ):** ถ้าโมเดลไม่ลงมือเอง แล้วใครเรียก API → **ตอบ:** แอปของเรา โมเดลแค่ตอบกลับว่าอยากเรียกเครื่องมือไหนด้วยค่าอะไร แอปตรวจสิทธิ์แล้วรัน ส่งผลกลับให้โมเดลคิดต่อ
- **ถาม (ท้าทาย):** มี guardrail ตอนท้ายแล้ว ทำไมต้องตรวจทุก tool call อีก → **ตอบ:** เพราะการกระทำเกิดระหว่างวง อีเมลที่ส่งไปแล้วเรียกคืนไม่ได้ guardrail ท้ายวงตรวจได้แค่คำตอบ
- **ถาม (เริ่มยังไง):** ทีมเพิ่งเริ่มสร้าง agent ควรทำอะไรก่อน → **ตอบ:** ตั้ง stop limits แยกเครื่องมืออ่านกับเขียน และเก็บ trace สามอย่างนี้ทำได้ในวันเดียวและกันปัญหาใหญ่ที่สุดได้

## ทบทวนความจำ
1. 6 ขั้นของ agent ในภาพคืออะไร → Input & context · Reason & plan · Act (tool calling) · Observe & remember · Loop control · Respond & oversee
2. ขั้นไหนเป็นวงซ้ำ → ขั้น 2–5 จนบรรลุเป้าหมายหรือชนลิมิต
3. ใครเป็นคนรันเครื่องมือ → แอปของเรา (สำหรับ client tools) โมเดลแค่ส่งคำขอ
4. Stop limits มีอะไรบ้าง → max steps, token budget, time limit, repeated errors
5. แนวคิด reason + act สลับกันมาจากงานไหน → ReAct (Yao et al., ต.ค. 2022)

## เชื่อมโยง
- [[2026-11-16-ai-agent-reference-architecture]] — 6 ส่วนของ agent ระดับองค์กรเน้นด่าน policy นอกโมเดล ซึ่งคือ safety check ในขั้น 3
- [[2026-11-12-ai-agent-context-types]] — ขั้น 1 ของภาพนี้คือการเลือก context 10 แบบในโน้ตนั้น
- [[2026-11-17-enterprise-ai-orchestration-engine]] — ภาพนั้นมองระดับองค์กรหลายคำขอ ภาพนี้มองวงของ agent ตัวเดียว
- [[2026-11-17-ai-replayability]] — trace ในขั้น 6 คือวัตถุดิบของ replay package
- [[2026-11-17-enterprise-ai-data-leak-points]] — memory, trace และ send_email คือจุดรั่วข้อ 6, 11, 12
- [[2026-11-18-ai-agent-operating-foundation]] — วงจรทำงานของ agent อีกแบบ เทียบกับ Understand → Observe
- [[2026-11-20-ai-agent-cost-context-engineering]] — วงรอบ agent ที่ทำให้เรียกโมเดลหลายครั้ง
- [[2026-11-23-nine-ai-concepts-before-buying]] — agent loop แบบละเอียด
- [[2026-12-01-what-is-agentic-ai-loop]] — วง agent ฉบับละเอียดที่มีอยู่ในคลัง ภาพนี้เป็นฉบับย่อพร้อมตัวอย่าง

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->
## ภาคผนวก
### ข้อความจากภาพ
**แหล่งภาพ:** infographic แนวตั้ง มุมซ้ายบนมีชื่อ Prashant Rathi (@prashantrathi1)
**หัวเรื่อง:** How an AI Agent Works End-to-End · From a user's goal to a finished, checked task
**01 Input and context (เขียว):** User goal: "Email me our top 3 customers from last quarter" · System prompt: Role: sales analyst · Rules: read-only dat[a] (ตัดขาดในภาพ — อนุมาน) · Tone: short and clear · Tool definitions: run_sql · search_crm · send_email · Memory + knowledge: chat history · user preferences · retrieved docs · Context window: system prompt · tools · memory · user goal · ทุกอย่างที่โมเดลเห็นถูกแพ็กใน context window เดียว (เรียบเรียง)
**02 Reason and plan (น้ำเงิน):** LLM reads context (LLM reasoning engine) → Reason: "I need the sales numbers first. Then I can write the email." → Plan: query sales data · draft summary · rank customers · draft summary (ซ้ำในภาพ) → Decide next step: call a tool · give final answer · โมเดลไม่ลงมือเอง ส่งคำขอเครื่องมือหรือคำตอบ (เรียบเรียง)
**03 Act: tool calling (ม่วง):** Tool call: run_sql({"quarter": "Q3", "top": 3}) → Safety check: agent identity · allowed scope · human approval if risky → Execute: API · database · code · web search · MCP server → Tool result: Acme · Zence · Nova (แถบเปรียบเทียบ ไม่มีตัวเลข) · แอปเป็นคนรันเครื่องมือ ไม่ใช่โมเดล และส่งผลกลับ (เรียบเรียง)
**04 Observe and remember (เขียว):** Observation: context so far + tool result → Short-term memory: งานนี้เท่านั้น (ขั้นที่ทำ ผล สิ่งที่เหลือ) → Long-term memory: ข้าม session (preferences, งานก่อนหน้า, ขั้นตอนที่เรียนรู้) → Reflect: data is complete · email not sent yet · ผลแต่ละรอบกลายเป็น context ของรอบถัดไป (เรียบเรียง)
**05 Loop control (ม่วง):** Goal met? Is the whole task finished? → Stop limits: max steps · token budget · time limit · repeated errors → Next move: not done, within limits: loop to step 2 · done, or a limit hit: go to step 6 · งานจริงส่วนใหญ่ใช้หลายรอบ (เรียบเรียง) · เส้น "Agent loop" ด้านซ้ายเชื่อมขั้น 5 กลับขั้น 2
**06 Respond and oversee (น้ำเงิน):** Output guardrails: no harmful content · no private data leaked · grounded in results → Final answer: "Sent. Top 3: Acme, Zence, Nova." → Trace: ทุกขั้นถูกบันทึก (prompts, tool calls, results) → Evaluate: task success · cost · latency (แถบ ไม่มีตัวเลข) · trace และ evaluation ป้อนกลับไปปรับ prompt เครื่องมือ guardrail (เรียบเรียง)
**ท้ายภาพ:** Steps 2 to 5 repeat as a loop until the goal is met or a limit is reached.
**โครงสร้างภาพ:** 6 แถบเรียงลงมีเลขกำกับ สลับสีเขียว-น้ำเงิน-ม่วง แต่ละแถบอ่านซ้ายไปขวา 4–5 กล่องมีลูกศร และมีบรรทัดสรุปตัวเอียงใต้แถบ · เส้น agent loop แนวตั้งด้านซ้ายจากขั้น 5 กลับขั้น 2 · ตัวอย่างเดียว (อีเมลลูกค้า 3 อันดับ) ร้อยทุกขั้น
**สิ่งที่ภาพเพิ่มจากข้อความ:** ตัวอย่างงานเดียวที่ไหลผ่านทุกขั้น ทำให้เห็นว่า context โตขึ้นทุกรอบ และจุดหยุดอยู่ตรงไหน

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| โมเดลไม่ลงมือเอง ส่งคำขอเครื่องมือ แอปรันแล้วส่งผลกลับ | ✅ ยืนยันสำหรับ client tools — โมเดลตอบ tool_use แล้วโค้ดของเรารันและส่ง tool_result กลับ · ⚠️ server tools (web search, code execution) ผู้ให้บริการรันให้ | ต้นทาง: [Anthropic — Tool use overview](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview) |
| วง reason → act → observe | ✅ ตรงกับ ReAct: Yao et al. เสนอให้โมเดลสร้างเหตุผลและการกระทำสลับกัน (arXiv, 6 ต.ค. 2022) | งานวิจัย: [ReAct (arXiv 2210.03629)](https://arxiv.org/abs/2210.03629) |
| MCP server เป็นช่องทาง execute | ✅ MCP เปิดเป็น open source โดย Anthropic 25 พ.ย. 2024 เป็นมาตรฐานเชื่อม AI กับระบบที่เก็บข้อมูล | ต้นทาง: [Anthropic — Model Context Protocol](https://www.anthropic.com/news/model-context-protocol) |

### แหล่งอ้างอิง
- infographic ต้นฉบับ (Prashant Rathi) และโพสต์ประกอบที่ผู้ใช้แนบมา
- [Anthropic — Tool use with Claude](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)
- [Yao et al., ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629)
