---
title: ต้นทุน AI agent เป็นปัญหาบริบท ไม่ใช่แค่ราคาโมเดล — context engineering 6 ตัวลด token
source: infographic "AI Agent Cost Is a Context Problem" + โพสต์ LinkedIn "AI Agent Cost Is a Context Problem, Not Just a Model Pricing Problem" — Sudarshan Reddy (AI Architecture Insights) — ไม่มีลิงก์ตรง
source_date: unknown
captured: 2026-11-20
type: infographic + post
tags: [#context-engineering, #agentic-AI, #AI-cost, #FinOps, #LLMOps, #AI-architecture]
related: [[2026-11-17-enterprise-context-fabric]], [[2026-11-12-ai-agent-context-types]], [[2026-11-20-enterprise-ai-gateway-architecture]], [[2026-11-13-finops-financial-value-realization]], [[2026-11-17-ai-agent-end-to-end-loop]], [[2026-11-20-enterprise-agentops-security-observability-governance]], [[2026-11-23-nine-ai-concepts-before-buying]], [[2026-11-23-seven-layer-enterprise-ai-agent-architecture]], [[2026-12-02-agentic-memory-short-long-term]], [[2026-12-02-eight-ai-risks-cto-owners]], [[2026-12-04-context-engineering-one-page]], [[2026-12-14-total-cost-of-ai-ownership]]
---

# ต้นทุน AI agent เป็นปัญหาบริบท ไม่ใช่แค่ราคาโมเดล — context engineering 6 ตัวลด token

**Infographic:** [ai-agent-cost-context-engineering.html](../assets/ai-agent-cost-context-engineering.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

**Replica:** [ai-agent-cost-context-engineering-replica.html](../assets/ai-agent-cost-context-engineering-replica.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

<!-- ═══ ชั้น 1: สรุปหน้าเดียว ═══ -->
## สรุปหน้าเดียว
**แก่นในประโยคเดียว:** คำขอเดียวของผู้ใช้กลายเป็นการเรียกโมเดลหลายรอบ (plan → retrieve → reason → tool call → re-plan → validate → respond) และแต่ละรอบแบกบริบทก้อนเดิมไปด้วย ส่วนที่แพงจึงมักไม่ใช่การเรียกครั้งเดียว แต่เป็นบริบทที่ส่งซ้ำ ทางแก้คือวาง context engineering เป็นชั้นลดต้นทุน: ค้นเฉพาะที่ต้องใช้ ย่อบริบท แคชส่วนคงที่ โหลดเครื่องมือตามงาน เลือกโมเดลตามความยาก คุม output แล้ววัดต้นทุนต่องานที่สำเร็จ
**ภาพเปรียบ:** พนักงานส่งเอกสารที่ทุกครั้งที่เดินไปถามหัวหน้า ต้องหอบแฟ้มลูกค้าทั้งตู้ คู่มือทุกเล่ม และบันทึกการประชุมทั้งปีไปด้วย ทั้งที่คำถามรอบนี้ใช้แค่สองหน้า เดินเจ็ดรอบก็หอบเจ็ดรอบ
**จำ 3 ข้อ**
1. **แพงเพราะส่งซ้ำ** — 1 คำขอ ≈ หลายการเรียกโมเดล × บริบทก้อนใหญ่ทุกรอบ (system prompt, ประวัติแชต, memory, เอกสาร RAG, schema เครื่องมือทั้งหมด, ผลเครื่องมือเก่า, นโยบาย, ข้อมูลธุรกิจ)
2. **ตัวลด 6 ตัว** — retrieve only what's needed · compaction · prompt/context caching · dynamic tool loading · model routing · output control
3. **วัดต่องาน ไม่ใช่ต่อเดือน** — cost per task, cost per successful task, tokens per run, model calls per task, context tokens per step, cache hit rate
**คำช่วยจำ:** "ค้น-ย่อ-แคช-โหลด-เลือก-คุม แล้ววัด" หรือ "Right context → right model → right time → lower cost"
**ภาพรวมเป็นขั้นตอน:** แหล่งบริบท (business state, RAG, memory, tools, conversation) → Context router → Context engineering layer (6 ตัว) → AI agent runtime ได้ minimal relevant context → telemetry → cost dashboard → optimization feedback
**Think on Your Feet (60–90 วินาที)** — โครง: Problem → Cause → Solution
> พอค่า AI ขึ้น คำถามแรกคือ "ใช้โมเดลถูกกว่าได้ไหม" ซึ่งช่วยได้… แต่ใน agent ต้นทุนก้อนใหญ่มาจากบริบท คำขอเดียวอาจเรียกโมเดลหกเจ็ดรอบ และทุกรอบส่ง system prompt ยาว ประวัติแชตทั้งหมด เครื่องมือทุกตัว และเอกสารก้อนใหญ่ไปซ้ำ… ทางแก้คือส่งให้น้อยลงแต่ตรงขึ้น ค้นแล้วจัดอันดับส่งแค่ไม่กี่ชิ้น ย่องานที่ทำเสร็จแล้ว แคชส่วนที่ไม่เปลี่ยน เปิดเครื่องมือเฉพาะที่งานนี้ใช้ ใช้โมเดลเล็กกับงานง่าย และวัดต้นทุนต่องานที่สำเร็จ… context window ใหญ่คือความจุ ไม่ใช่เป้าที่ต้องเติมให้เต็ม agent ของคุณส่งบริบทเกินที่ต้องใช้กี่เท่า
**ทำพรุ่งนี้ได้เลย:** เปิด trace ของ agent หนึ่งงาน นับว่าเรียกโมเดลกี่รอบ และแต่ละรอบมี input token เท่าไร ส่วนไหนซ้ำทุกรอบ
**⚠️ ข้อควรระวัง:** ตัวเลขในภาพ (6 model calls, ค้น 20 ส่ง 3, เครื่องมือ 50 เหลือ 3) เป็นตัวอย่าง ไม่ใช่ผลวัด · ตัดบริบทมากเกินไปทำให้คำตอบผิด ต้องวัดคุณภาพคู่กับต้นทุน (cost per *successful* task)

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## ต้นฉบับพูดว่า vs ตีความ
| ต้นฉบับพูดว่า (เรียบเรียง) | ตีความ |
|---|---|
| เมื่อค่า AI ขึ้น ปฏิกิริยาแรกคือเปลี่ยนเป็นโมเดลถูกกว่า ซึ่งช่วยได้ แต่ใน agent ต้นทุนส่วนใหญ่มาจากบริบทที่มากเกิน | ราคาต่อ token × จำนวน token ทั้งสองตัวคูณกัน ทีมมักแก้แค่ตัวแรก |
| agent แทบไม่เคยเรียก LLM ครั้งเดียว ทุกขั้นแบกบริบทต่อไป | ต้นทุนโตตามจำนวนรอบ × ขนาดบริบทต่อรอบ การลดขนาดต่อรอบจึงคุ้มหลายเท่า (อนุมาน) |
| context engineering กำลังกลายเป็นชั้นลดต้นทุนด้วย | context engineering ไม่ใช่แค่เรื่องคุณภาพคำตอบ แต่เป็นเรื่อง FinOps |
| วัดต้นทุนต่อการรันและต่องานที่สำเร็จ แทนแค่ยอด token รายเดือน | ยอดรายเดือนบอกว่าแพง แต่ไม่บอกว่าแพงตรงไหน |
| อย่าส่งทุกอย่างให้โมเดลแค่เพราะ context window รับได้ | window ใหญ่ขึ้นเรื่อย ๆ ทำให้ทีมเลิกคัดบริบท และต้นทุนแฝงจะโต |

## หลักการสำคัญ
1. **นับต้นทุนต่อ workflow ไม่ใช่ต่อการเรียก** — เพราะ agent หนึ่งงานเรียกโมเดลหลายรอบ
2. **ส่งบริบทน้อยที่สุดที่ยังพอ** — เพราะ token ที่ไม่เกี่ยวทั้งเพิ่มเงินและเพิ่มโอกาสโมเดลหลง
3. **แยกส่วนคงที่ออกจากส่วนเปลี่ยน** — ส่วนคงที่ (system prompt, นโยบาย, schema) แคชได้ ส่วนเปลี่ยนต้องคัด
4. **เครื่องมือก็คือบริบท** — schema เครื่องมือ 50 ตัวกิน token ทุกการเรียก
5. **output ก็มีราคา** — ขั้นภายในของ agent ไม่ต้องเขียนเป็นภาษาคนยาว ๆ ใช้ JSON สั้น ๆ พอ
6. **วัด → หาจุดสูญเปล่า → ปรับ → วัดใหม่** — ทำเป็นวงรอบ ไม่ใช่ทำครั้งเดียว

## เฟรมเวิร์ก
**ทำไมคำขอเดียวถึงแพง**
User request → Plan → Retrieve → Reason → Tool call → Re-plan → Validate → Respond
1 user request → 6 model calls → large context × 6 → higher token cost + latency (ตัวเลขตัวอย่างในภาพ)
บริบทที่แบกไปทุกขั้น: system prompt · conversation history · memory (short/long term) · RAG results · tool schemas (ทุกตัว) · previous tool outputs · policies/business rules · business state (customer, txn, workflow)

**สถาปัตยกรรม context engineering**
| ส่วน | ทำอะไร |
|---|---|
| แหล่งบริบท 5 กลุ่ม | Business state · Knowledge/RAG · Memory · Tools (API, MCP server, DB, enterprise apps) · Conversation (ข้อความล่าสุด + ประวัติที่สรุปแล้ว) |
| Context router | ตัดสินว่าขั้นนี้ต้องใช้ข้อมูลอะไร |
| Context engineering layer | 6 ตัวด้านล่าง |
| AI agent runtime | Plan · Decide · Execute · Validate โดยรับ minimal relevant context |

**6 ตัวลด token**
| # | ตัว | ในภาพ | ลดอะไร |
|---|---|---|---|
| 1 | Retrieve only what is needed | ค้น 20 → จัดอันดับ → ส่ง 3 | RAG token ที่ไม่เกี่ยว |
| 2 | Context compaction | สรุปขั้นที่เสร็จ → เก็บ state ปัจจุบัน + การตัดสินใจสำคัญ | ประวัติที่ซ้ำ |
| 3 | Prompt/context caching | system instructions, นโยบาย, tool schema → แคชและใช้ซ้ำ | การประมวลผลซ้ำ |
| 4 | Dynamic tool loading | 50 tools → จำแนกงาน → เปิดแค่ 3 | schema เครื่องมือที่ไม่ใช้ |
| 5 | Model routing | ความยากของงาน → โมเดลเล็ก/ทั่วไป/reasoning | ค่าโมเดลใหญ่กับงานง่าย |
| 6 | Output control | output ยาว → JSON มีโครงสร้าง/คำตอบสั้น | output token |

**ก่อน vs หลัง**
- ก่อน: prompt ใหญ่ + ประวัติทั้งหมด + เครื่องมือทุกตัว + RAG ก้อนใหญ่ → LLM → token สูง ช้า แพง
- หลัง: บริบทที่เกี่ยว + เครื่องมือที่เลือก + ประวัติย่อ + โมเดลที่เลือก → agent → token ต่ำ เร็วขึ้น คุมต้นทุนได้

**3 use case ในภาพ**
| Use case | ก่อน | หลังปรับ | ผล |
|---|---|---|---|
| Customer support agent | แชตทั้งหมด เอกสารทั้งหมด เครื่องมือทั้งหมด ประวัติทั้งหมด | ข้อความล่าสุด สถานะบัญชี เอกสารอันดับต้น เครื่องมือที่ต้องใช้ | บริบทเล็กลง ตอบเร็วขึ้น ถูกลง |
| RAG/policy agent | ค้น 20 ส่งทั้ง 20 | ค้น 20 → rerank → top 3 → ย่อ → LLM | คุณภาพการค้นลด token ที่เสีย |
| Operations/agentic workflow | incident → investigate → API call → validate → recover | ใช้ checkpoint + state ปัจจุบัน + ผลเครื่องมือที่เกี่ยว (ไม่ใช่ประวัติทั้งหมด) | agent ที่รันนานต้องทำ compaction |

**Token & cost observability:** agent execution → telemetry (token, calls, latency) → cost dashboard → optimization feedback (measure → identify waste → optimize → measure again)
**ตัววัดที่สำคัญ:** cost per task · cost per successful task · tokens per agent run · model calls per task · context tokens per step · cache hit rate · retrieval efficiency · tool calls per run

## วิเคราะห์ 5 มุม
**Business**
- ต้นทุนต่องานที่สำเร็จทำให้คุยเรื่องความคุ้มกับฝ่ายการเงินได้
- ต้นทุนต่อการรันที่คาดได้ ทำให้ตั้งราคาหรือขยาย use case ได้กล้าขึ้น
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: ค่า AI ต่อเดือนโตช้ากว่าจำนวนงาน
**Process**
- ทุก agent ใหม่ต้องมี token budget ต่อขั้นก่อนขึ้น production
- review trace เป็นรอบ หาบริบทที่ส่งซ้ำ
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: เจอจุดสูญเปล่าจากข้อมูล ไม่ใช่จากความรู้สึก
**People**
- ทีมพัฒนาต้องเห็นต้นทุนของ agent ตัวเอง ไม่ใช่แค่ทีม platform
- ทีมธุรกิจกำหนดว่า "งานสำเร็จ" คืออะไร เพื่อให้วัดต่องานได้
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: ทีมเลือกตัดบริบทเองเพราะเห็นตัวเลข
**Technology**
- ต้องมี telemetry ต่อการเรียก (input, output, cached token, latency) ผูกกับ run และ task
- RAG ต้องมี reranker; agent ที่รันนานต้องมี checkpoint/compaction
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: cache hit rate และ context tokens per step เป็นตัวเลขบน dashboard
**Life**
- เหมือนจัดกระเป๋าเดินทาง: ไม่ใช่เพราะกระเป๋าใหญ่ แล้วต้องใส่ให้เต็ม
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: เดินทางเบาและหาของเจอเร็ว

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Prompt caching | ให้ผู้ให้บริการโมเดลเก็บส่วนต้นของ prompt ที่ไม่เปลี่ยน แล้วคิดราคาถูกลงเมื่ออ่านซ้ำ | ร้านกาแฟจำออร์เดอร์ประจำ ไม่ต้องอธิบายใหม่ทุกวัน | ลดต้นทุนและเวลาของส่วนที่ส่งซ้ำ เช่น system prompt และ schema | Claude คิด cache read ที่ 0.1 เท่าของราคา input ปกติ (บางรุ่น 0.05) | วางส่วนที่เปลี่ยนบ่อยไว้หน้า prompt จนแคชไม่ติด |
| Dynamic tool loading | เปิดเฉพาะ schema ของเครื่องมือที่งานนี้น่าจะใช้ แทนการส่งทุกตัวทุกครั้ง | ช่างหยิบเฉพาะเครื่องมือที่ต้องใช้ ไม่ขนทั้งกล่อง | ลด token และลดโอกาส agent เลือกเครื่องมือผิด | ค้นจาก catalog แล้วโหลดเฉพาะที่เจอ (เช่น tool search ของ Claude) | ตัวจำแนกงานพลาด เครื่องมือที่ต้องใช้ไม่ถูกโหลด |
| Context router | ส่วนที่ตัดสินว่าขั้นนี้ของ agent ต้องใช้บริบทจากแหล่งไหนบ้าง | เลขาที่หยิบเฉพาะแฟ้มที่เกี่ยวกับวาระประชุมนี้ | บริบทต่อขั้นเล็กและตรง | ขั้น validate ไม่ต้องได้ประวัติแชต | ทำเป็นกฎตายตัวจนบางขั้นขาดข้อมูล |
| Output control | บังคับรูปแบบและความยาวของคำตอบ โดยเฉพาะขั้นภายใน | ให้กรอกแบบฟอร์มแทนเขียนเรียงความ | ลด output token และ latency ส่งต่อให้โปรแกรมง่าย | ขั้น plan ตอบเป็น JSON ไม่กี่ฟิลด์ | บีบสั้นจนโมเดลไม่มีที่คิดในงานที่ต้องให้เหตุผล |
| Cost per successful task | ต้นทุนรวมของ agent หารด้วยจำนวนงานที่สำเร็จจริง | ค่าน้ำมันต่อการส่งของที่ถึงมือ ไม่ใช่ต่อเที่ยววิ่ง | วัดความคุ้มโดยรวมคุณภาพเข้าไปด้วย | ลด token 40% แต่สำเร็จน้อยลง ต้นทุนต่องานสำเร็จอาจสูงขึ้น | ไม่ได้นิยามว่า "สำเร็จ" คืออะไร |

คำที่มีอยู่แล้ว: [[glossary#Context engineering]] · [[glossary#Minimum sufficient context]] · [[glossary#Context compression]] (ภาพเรียก compaction) · [[glossary#Model routing]] · [[glossary#Reranking]] · [[glossary#Context window]] · [[glossary#Context rot]] (บริบทยาวทำให้คุณภาพตก อีกเหตุที่ควรตัด) · [[glossary#Static / Dynamic context]] (ส่วนคงที่แคชได้) · [[glossary#Semantic cache]] (ต่างจาก prompt caching) · [[glossary#MCP (Model Context Protocol)]] · [[glossary#LLMOps]] · [[glossary#SLO / FinOps]]

## ต้องใช้ AI ร่วมด้วยไหม
**คำตอบสั้น:** เนื้อหาคือการออกแบบระบบ AI เอง บางตัวลดใช้โมเดลเล็กช่วยได้ (ความเห็น)
| คำถาม | ถ้าใช่ → |
|---|---|
| ต้องจำแนกงานเพื่อเลือกเครื่องมือหรือโมเดล | ใช้โมเดลเล็กหรือกฎง่าย ๆ ไม่ต้องใช้โมเดลใหญ่ |
| ต้องย่อประวัติ agent ที่รันนาน | ใช้โมเดลเล็กสรุป แต่เก็บการตัดสินใจสำคัญแบบมีโครงสร้าง |
| ต้องจัดอันดับเอกสาร | ใช้ reranker เฉพาะทาง |
**สัญญาณอันตราย:** ตัวสรุปทำข้อมูลสำคัญหาย (เลขบัญชี จำนวนเงิน), ไม่มี eval หลังตัดบริบท, ใช้ token น้อยลงแต่ไม่มีใครวัดว่าตอบถูกน้อยลงไหม

## มุมวิพากษ์
- **ภาพใช้ตัวเลขตัวอย่าง:** "6 model calls", "20 → 3", "50 → 3" ไม่ได้มาจากการวัด จำนวนจริงขึ้นกับงาน
- **การตัดบริบทมีต้นทุนแฝง:** router, reranker และตัวสรุปก็เรียกโมเดลหรือใช้ compute และอาจทำข้อมูลหาย
- **แคชมีเงื่อนไข:** ได้ผลเมื่อส่วนต้นของ prompt คงที่และเรียกถี่พอภายในอายุแคช ถ้า prompt เปลี่ยนทุกครั้งก็ไม่ได้ผล
- **โมเดลถูกลงเร็ว:** บางกรณีการลดราคาโมเดลมีผลมากกว่าการปรับบริบท ต้องวัดทั้งสองด้าน (ความเห็น)
- **ช่องว่าง:** ไม่พูดถึงการแบ่ง budget ต่อทีม การคิดเงินคืน (chargeback) และการกำหนดเพดาน token ต่อการรัน ซึ่งอยู่ใน AI gateway

## นำไปใช้
**คำถามสำหรับประชุมพรุ่งนี้**
1. agent ตัวหลักของเราเรียกโมเดลเฉลี่ยกี่รอบต่องาน
2. input token ต่อรอบเท่าไร ส่วนไหนซ้ำทุกรอบ
3. เราส่ง schema เครื่องมือกี่ตัวต่อการเรียก
4. cache hit rate ตอนนี้เท่าไร หรือยังไม่ได้เปิดแคช
5. เรานิยาม "งานสำเร็จ" ของ agent แต่ละตัวว่าอะไร

**จากหลักการสู่การปฏิบัติ**
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง (รวมการไม่ทำ) | ตัวชี้วัด |
|---|---|---|---|
| เก็บ telemetry ต่อการเรียก ผูกกับ run และ task | ทีม platform/LLMOps | ไม่ทำ: เห็นแค่บิลรายเดือน | % การเรียกที่มี run_id และ task_id |
| เรียง prompt ให้ส่วนคงที่อยู่หน้า และเปิด prompt caching | ทีมพัฒนา agent | prompt เปลี่ยนบ่อย แคชไม่ติด | cache hit rate (ต้องวัด baseline ก่อน) |
| เพิ่ม reranker และส่งเฉพาะเอกสารอันดับต้น | ทีม RAG | ตัดเอกสารที่จำเป็นทิ้ง คำตอบผิด | context tokens per step + accuracy จาก eval |
| ตั้ง cost per successful task เป็นตัววัดหลัก | เจ้าของ use case + FinOps | นิยามความสำเร็จไม่ตรงกัน | ต้นทุนต่องานสำเร็จรายเดือน |

**ตัวอย่างในบริบทไทย (สมมติ)** — บริษัทประกันมี agent ตอบคำถามเคลมทาง LINE ทุกรอบส่งประวัติแชตทั้งหมด เอกสารเงื่อนไขกรมธรรม์ 20 ฉบับ และเครื่องมือ 30 ตัว ทีมเริ่มจากเปิด trace พบว่าขั้น validate ได้ประวัติแชตเต็มทั้งที่ไม่ต้องใช้ จึงทำ router ให้ขั้นนี้รับแค่เลขเคลมกับสถานะ ให้ RAG ส่งเฉพาะข้อเงื่อนไขอันดับต้น 3 ข้อ แคช system prompt กับนโยบาย PDPA และให้ขั้นภายในตอบเป็น JSON แล้ววัดต้นทุนต่อเคลมที่ตอบถูกเทียบกับก่อนปรับ

## เล่าต่อ
- **คนในครอบครัว:** "AI คิดเงินตามจำนวนคำที่อ่าน ถ้าทุกรอบส่งเอกสารทั้งกองให้อ่าน ก็จ่ายแพงทุกรอบ"
- **ทีม:** "ก่อนเปลี่ยนโมเดล ให้ดู trace ก่อนว่าแต่ละรอบส่งอะไรซ้ำ แล้ววัดต่องานที่สำเร็จ"
- **ผู้บริหาร:** "ต้นทุน agent ไม่ได้ขึ้นกับราคาโมเดลอย่างเดียว แต่ขึ้นกับว่าเราป้อนข้อมูลเกินไปกี่เท่า เราจะรายงานเป็นต้นทุนต่องานที่สำเร็จ"

**คำถามที่คนฟังอาจถาม + แนวตอบ**
1. *context window ใหญ่ขึ้นแล้ว ทำไมต้องคัด* — ใหญ่คือความจุ ไม่ใช่เป้า ส่งมากเท่าไรจ่ายมากเท่านั้น และคุณภาพอาจตกด้วย
2. *เปลี่ยนเป็นโมเดลถูกไม่ง่ายกว่าหรือ* — ช่วยได้ และควรทำกับงานง่าย (model routing) แต่ถ้าบริบทยังบวม ต้นทุนก็ยังโตตามจำนวนรอบ
3. *ตัดบริบทแล้วตอบผิดทำยังไง* — ต้องมี eval ก่อนและหลัง และวัด cost per successful task ไม่ใช่แค่ token
4. *เริ่มตรงไหนเร็วสุด* — เปิด prompt caching กับส่วนคงที่ และดู trace ว่าเครื่องมือกี่ตัวถูกส่งทุกรอบ

## ทบทวนความจำ
1. ทำไมคำขอเดียวของ agent ถึงแพง → เรียกโมเดลหลายรอบ และทุกรอบแบกบริบทก้อนใหญ่ซ้ำ
2. 6 ตัวลด token คืออะไร → retrieve only needed · compaction · caching · dynamic tool loading · model routing · output control
3. ทำไมวัด cost per successful task ไม่ใช่แค่ token → ลด token แล้วตอบผิดมากขึ้น ต้นทุนต่องานจริงอาจสูงขึ้น
4. prompt caching ได้ผลเมื่อไร → ส่วนต้นของ prompt คงที่ และเรียกซ้ำถี่พอ
5. ประโยคหลักเรื่อง context window → ใหญ่คือความจุ ไม่ใช่เป้า: right context → right model → right time → lower cost

## เชื่อมโยง
- [[2026-11-17-enterprise-context-fabric]] — ชั้นบริบทระดับองค์กร (คัดก่อนส่ง) ที่ context router ในภาพนี้ไปดึง
- [[2026-11-12-ai-agent-context-types]] — ชนิดของบริบท agent ที่ต้องเลือกส่งต่อขั้น
- [[2026-11-20-enterprise-ai-gateway-architecture]] — model routing, budget และ telemetry ระดับ gateway
- [[2026-11-13-finops-financial-value-realization]] — หลักต้นทุนต่อหน่วย ตรงกับ cost per successful task
- [[2026-11-17-ai-agent-end-to-end-loop]] — วงรอบ agent ที่ทำให้เรียกโมเดลหลายครั้ง
- [[2026-11-20-enterprise-agentops-security-observability-governance]] — trace ทั้งเส้นที่ใช้หาจุดสูญเปล่าของ token
- [[2026-11-23-nine-ai-concepts-before-buying]] — ต้นทุน token และการจัด context
- [[2026-11-23-seven-layer-enterprise-ai-agent-architecture]] — cost & performance cross-cutting แบบละเอียด
- [[2026-12-02-agentic-memory-short-long-term]] — ต้นทุนบริบทที่ส่งซ้ำ ภาพนี้ให้ตัวเลขทบต้นและแยกชั้นความจำชัดขึ้น
- [[2026-12-02-eight-ai-risks-cto-owners]] — ข้อ 06 ต้นทุน agent
- [[2026-12-04-context-engineering-one-page]] — เรื่องต้นทุน token ที่ภาพนี้แตะผ่านงบ 6.2K/128K
- [[2026-12-14-total-cost-of-ai-ownership]] — ต้นทุน agent กับ context engineering

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->
## ภาคผนวก
### ข้อความจากภาพ
**หัว:** AI Agent Cost Is a *Context Problem* · รอง: Reduce Tokens, Latency, and Agent Cost with Better Context Engineering
**แผง 1 — Why Does One Agent Request Become Expensive?**
- แถวบน: User Request → Plan → Retrieve → Reason → Tool Call → Re-plan → Validate → Respond
- แถวล่าง: 1 User Request → 6 Model Calls → Large Context × 6 → Higher Token Cost + Latency
- กล่องขวา "Context carried into every step": System prompt · Conversation history · Memory (short / long term) · RAG results (documents) · Tool schemas (all tools) · Previous tool outputs · Policies / business rules · Business state (customer, txn, workflow) · ป้ายแดง: Every model call can carry context again.
- แถบล่าง: The expensive part is often not one model call. It is repeated context across an agent workflow.
**แผง 2 — Context Engineering Architecture for Cost-Efficient AI Agents**
- ซ้าย 5 แหล่ง: Business State (customer, transaction, workflow) · Knowledge / RAG (documents, policies, enterprise knowledge) · Memory (short-term, relevant long-term memory) · Tools (APIs, MCP servers, databases, enterprise apps) · Conversation (recent messages, summarized history)
- กลาง: Context Router — Decides what information is needed for the current step
- Context Engineering Layer: 1. Retrieve Only What Is Needed (Retrieve 20 → Rank → Send Top 3; reduce irrelevant RAG tokens) · 2. Context Compaction (summarize completed steps → keep current state + key decisions; avoid full replay) · 3. Prompt / Context Caching (system instructions, policies, tool schemas → cache & reuse; avoid repeated processing) · 4. Dynamic Tool Loading (50 tools → classify task → expose only 3 tools; send only relevant tools) · 5. Model Routing (task complexity → small / general / reasoning model; "Ave the right model" [อ่านได้ตามภาพ น่าจะพิมพ์ผิดจาก use]) · 6. Output Control (long output → structured JSON / short response; reduce output tokens)
- ขวา: AI Agent Runtime (Plan · Decide · Execute · Validate) ← Minimal Relevant Context
**แผง 3 — BEFORE (Higher Cost) / AFTER (Optimized)**
- Before: Large Prompt + Full History + All Tools + Large RAG Context → LLM → High Tokens | High Latency | High Cost
- After: Relevant Context + Selected Tools + Compact History + Routed Model → AI Agent → Lower Tokens | Lower Latency | Controlled Cost
**แผง 4 — Real Enterprise Use Cases:** 1. Customer Support Agent · 2. RAG / Policy Agent · 3. Operations / Agentic Workflow (รายละเอียดตามตารางในเฟรมเวิร์ก)
**แผง 5 — Token & Cost Observability (Cost Governance):** Agent Execution → Telemetry (tokens, calls, latency) → Cost Dashboard → Optimization Feedback · วง: Measure → Identify Waste → Optimize → Measure Again
**แผง 6 — Measure What Matters (Not Just Monthly Spend):** Cost per Task · Cost per Successful Task · Tokens per Agent Run · Model Calls per Task · Context Tokens per Step · Cache Hit Rate · Retrieval Efficiency · Tool Calls per Run
**แผง 7 — Key Takeaway:** AI cost optimization is not only a model-selection problem · It is also a context-engineering problem · More context gives capacity · Better context gives efficiency
**แผง 8 — Context Window Capacity Is Not a Target:** โมเดลรับบริบทได้มาก ไม่ได้แปลว่าควรส่งมาก (เรียบเรียง) · Right Context → Right Model → Right Time → Lower Cost
**แผง 9 — Production Impact:** Fewer input tokens · Fewer unnecessary model calls · Lower inference cost · Faster agent responses · Better tool selection · Improved retrieval relevance · More predictable AI spend · Scalable agent workflows
**ท้าย:** Sudarshan Reddy | AI Architecture Insights

**โครงสร้างภาพ:** poster พื้นดำแบบนีออน แบ่งแผงเป็นชั้นจากบนลงล่าง: ปัญหา (ทำไมแพง) → สถาปัตยกรรม (แหล่ง → router → 6 ตัว → runtime) → ก่อน/หลัง + use case → การวัด → ข้อสรุป สีแบ่งบทบาท: ส้ม = ปัญหาและกรอบหลัก, ฟ้าอมเขียว = สถาปัตยกรรมและการวัด, ม่วง = ขั้นของ agent, เขียว = ผลที่ดีขึ้น, แดง = ต้นทุนสูง ข้อความสำคัญอยู่ที่แถบท้ายแผง 1 และแผง "Context Window Capacity Is Not a Target"
**สิ่งที่ภาพเพิ่มจากข้อความ:** แหล่งบริบท 5 กลุ่ม, context router, ตัวอย่างตัวเลข, 3 use case, และวง observability ซึ่งโพสต์ไม่มี ส่วนโพสต์แยกรายการ token ที่ต้องวัด (input, output, cached)

### ตรวจข้อเท็จจริง
| ข้อความ | ผล | หลักฐาน |
|---|---|---|
| ส่วนคงที่ (system prompt, นโยบาย, schema) แคชได้ ไม่ต้องประมวลผลเต็มทุกครั้ง | ✅ Claude prompt caching คิด cache read ที่ 0.1 เท่าของราคา input ปกติ และ 0.05 เท่าในบางรุ่นใหม่ (ตรวจ 2026-11-20) | [Prompt caching — Claude docs](https://docs.claude.com/en/docs/build-with-claude/prompt-caching) |
| agent ที่มีเครื่องมือมากไม่จำเป็นต้องโหลด schema ทุกตัว | ✅ tool search tool ของ Claude ใช้ `defer_loading` แล้วค้นและโหลดเฉพาะเครื่องมือที่ต้องใช้ แทนการโหลดทุกตัวเข้า context window | [Tool search tool — Claude docs](https://docs.claude.com/en/docs/agents-and-tools/tool-use/tool-search-tool) |
| ต้องย่อบริบทของ agent ที่รันนาน | ✅ Claude docs ระบุว่า server-side compaction เป็นวิธีหลักสำหรับบทสนทนายาว และมี context editing เช่นล้างผลเครื่องมือเก่า | [Context editing — Claude docs](https://docs.claude.com/en/docs/build-with-claude/context-editing) |
| 1 คำขอ = 6 model calls, ค้น 20 ส่ง 3, 50 เครื่องมือเหลือ 3 | ⚠️ ตัวเลขตัวอย่างในภาพ ไม่มีที่มา | — |

### แหล่งที่มา
- Infographic และโพสต์ LinkedIn "AI Agent Cost Is a Context Problem, Not Just a Model Pricing Problem" — Sudarshan Reddy (AI Architecture Insights) วันที่ไม่ทราบ
- Claude Platform docs: prompt caching, tool search tool, context editing (ตรวจ 2026-11-20)
