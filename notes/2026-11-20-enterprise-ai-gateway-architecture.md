---
title: Enterprise AI gateway — control plane กลางระหว่างแอปกับโมเดล และ agent gateway คู่กันสำหรับเครื่องมือ
source: infographic "Enterprise AI Gateway Architecture — An Enterprise Guide to Multi-LLM Platforms, Intelligent Model Routing, Security, Governance, Interoperability and Agentic AI" + โพสต์ LinkedIn "The Missing Control Plane for Scalable Agentic AI" (ไม่ระบุผู้เขียนในข้อความที่แปะ)
source_date: unknown
captured: 2026-11-20
type: infographic
tags: [#AI-gateway, #LLMOps, #model-routing, #agentic-AI, #FinOps, #zero-trust]
related: [[2026-11-16-ai-agent-reference-architecture]], [[2026-11-17-enterprise-ai-orchestration-engine]], [[2026-11-18-ai-agent-operating-foundation]], [[2026-11-19-ai-governance-map-6-layers]], [[2026-11-17-enterprise-ai-data-leak-points]], [[2026-11-18-enterprise-ai-platform-before-use-cases]], [[2026-11-20-enterprise-agentops-security-observability-governance]], [[2026-11-20-ea-enabled-ai-architecture-overview]], [[2026-11-20-ai-agent-cost-context-engineering]], [[2026-11-23-aws-enterprise-multimodal-ai-architecture]], [[2026-12-02-agent-evolution-mcp-api-identity]], [[2026-12-08-agentic-loop-architecture-nine-parts]]
---

# Enterprise AI gateway — control plane กลางระหว่างแอปกับโมเดล และ agent gateway คู่กันสำหรับเครื่องมือ

**Infographic:** [enterprise-ai-gateway-architecture.html](../assets/enterprise-ai-gateway-architecture.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

**Replica:** [enterprise-ai-gateway-architecture-replica.html](../assets/enterprise-ai-gateway-architecture-replica.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

<!-- ═══ ชั้น 1: สรุปหน้าเดียว ═══ -->
## สรุปหน้าเดียว
**แก่นในประโยคเดียว:** เมื่อหลายแอปต่อตรงไปหาโมเดลหลายเจ้า จะได้ security กระจัดกระจาย ต้นทุนคุมไม่ได้ ถูกผูกกับผู้ให้บริการ และมองไม่เห็นภาพรวม ทางออกไม่ใช่โมเดลใหม่ แต่คือ AI gateway กลางที่ทุกคำขอต้องผ่าน (identity, policy/DLP, routing, budget, fallback, guardrail, telemetry) และ agent gateway อีกตัวที่คุมการเรียกเครื่องมือของ agent
**ภาพเปรียบ:** ด่านศุลกากรกับหอบังคับการบินของสนามบิน ผู้โดยสาร (คำขอ) ทุกคนต้องผ่านด่านเดียว ตรวจตัวตน ตรวจของต้องห้าม ส่งไปเครื่องบินที่เหมาะ (เส้นทาง ราคา ความเร็ว) และบันทึกทุกเที่ยว ส่วนพนักงานภาคพื้นที่จะเข้าลานจอด (agent ที่จะไปแตะระบบจริง) ต้องผ่านด่านอีกชุดที่ตรวจสิทธิ์คนละแบบ
**จำ 3 ข้อ**
1. **ทุกคำขอผ่านจุดเดียว** — identity, policy/DLP, router, budget, retry/fallback, guardrail, telemetry อยู่ที่ gateway ไม่ใช่ในทุกแอป
2. **routing ตรวจกฎก่อน แล้วค่อยหาตัวถูก** — ความอ่อนไหวและ residency ของข้อมูลก่อน จากนั้นค่อยเลือกตามคุณภาพ latency ต้นทุน และความพร้อม · fallback ต้องผ่านเงื่อนไขเดียวกัน
3. **AI gateway ≠ agent gateway** — ตัวแรกคุมการเรียกโมเดล ตัวหลังคุม MCP/A2A ตัวตนของ agent สิทธิ์ใช้เครื่องมือ และการอนุมัติ การผ่าน AI gateway ไม่ได้แปลว่า agent ได้รับอนุญาตให้แก้ระบบ
**คำช่วยจำ:** "ผ่านด่านเดียว · กฎก่อนราคา · โมเดลด่านหนึ่ง เครื่องมืออีกด่าน"
**ภาพรวมเป็นขั้นตอน:** Apps/Copilots/RAG/Agents → API Management + WAF → AI Gateway → Cloud LLMs / Private models · Agent Orchestrator → Agent Gateway → MCP tools / Enterprise APIs · ทั้งหมดบน Shared control plane (IdP, secrets, OPA, model registry, OTel, SIEM, FinOps)
**Think on Your Feet (60–90 วินาที)** — โครง: Past → Present → Future
> ปีที่แล้วแต่ละทีมทดลอง AI เอง ต่อ API key ของโมเดลเข้าแอปตรง ๆ… วันนี้มีสิบกว่าแอป ใช้สามผู้ให้บริการ ไม่มีใครรู้ว่าเดือนนี้จ่ายเท่าไร ข้อมูลลูกค้าไหลไปไหน และถ้าผู้ให้บริการล่ม อะไรจะหยุด… ต่อไปต้องมี gateway กลางแบบด่านสนามบิน ทุกคำขอผ่านจุดเดียว ตรวจตัวตน กรองข้อมูล เลือกโมเดลที่ผ่านกฎแล้วถูกที่สุด มีโมเดลสำรอง และบันทึกทุกครั้ง และเมื่อ agent เริ่มเรียกเครื่องมือจริง ต้องมีอีกด่านที่ตรวจว่า agent มีสิทธิ์ทำสิ่งนั้นไหม… ถ้าผู้ให้บริการโมเดลหลักล่มบ่ายนี้ ระบบของคุณสลับไปตัวสำรองได้เองไหม และตัวสำรองนั้นผ่านกฎข้อมูลของคุณหรือเปล่า
**ทำพรุ่งนี้ได้เลย:** ทำรายการทุกที่ที่มี API key ของผู้ให้บริการโมเดลอยู่ในโค้ดหรือ config ของแอป จำนวนนั้นคือจำนวนจุดที่ควรย้ายมาอยู่หลัง gateway
**⚠️ ข้อควรระวัง:** "~30% lower inference spend" ในภาพเป็นตัวอย่าง ไม่มีแหล่ง · เครื่องมือในภาพเป็น "illustrative" ต้องประเมินเองก่อนเลือก · ฟีเจอร์เฉพาะของบางโมเดลอาจใช้ผ่าน API มาตรฐานของ gateway ไม่ได้ (โพสต์ยอมรับเอง)

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## ต้นฉบับพูดว่า vs ตีความ
**ตอบคำถาม:** เมื่อ AI ขยายจาก pilot ไปหลายแอปหลายโมเดล ต้องมีอะไรคุมตรงกลาง · **ทำไมตอนนี้:** agent เริ่มเรียกเครื่องมือจริงผ่าน MCP ความเสี่ยงเปลี่ยนจาก "ข้อมูลหลุด" เป็น "ทำสิ่งที่ไม่ได้รับอนุญาต"
| ต้นฉบับพูดว่า | เราตีความว่า |
|---|---|
| ต่อตรงหลายผู้ให้บริการ = security แยกส่วน ต้นทุนคาดเดาไม่ได้ lock-in มองไม่เห็น | ปัญหาเกิดจากสถาปัตยกรรม ไม่ใช่จากโมเดล |
| วิวัฒนาการ API gateway → LLM gateway → AI gateway → Agent gateway | ทุกขั้นเพิ่มสิ่งที่ต้องคุม: request → token → policy → การกระทำ |
| routing: ตรวจ compliance และความสามารถก่อน แล้วค่อย optimize | ห้ามให้ราคาถูกชนะกฎข้อมูล |
| fallback มีประโยชน์ต่อเมื่อยังผ่าน security และคุณภาพ | fallback ที่ข้ามกฎคือช่องโหว่ |
| ต่อ inference span กับ RAG retrieval, agent step, tool call ด้วย OpenTelemetry · อย่าเก็บ prompt อ่อนไหวเป็นค่าเริ่มต้น | observability กับ privacy ต้องออกแบบคู่กัน (ตรงข้ามกับแนว "log ทุก prompt" ใน [[2026-11-19-ai-governance-map-6-layers]]) |
| AI gateway คุม inference / agent gateway คุมเครื่องมือ ตัวตน การมอบหมาย | สองด่านเสริมกัน ไม่ใช่ตัวเดียวทำได้หมด |
| เป้าหมาย: AI execution fabric ที่ปลอดภัย มองเห็นได้ คุ้มค่า | gateway เป็น capability ของสถาปัตยกรรม ไม่ใช่แค่ผลิตภัณฑ์ |

## หลักการสำคัญ
1. **กำกับที่ศูนย์กลาง บังคับสิทธิ์ทุกขอบเขต** — architecture principle ของโพสต์
2. **แอปไม่ถือ credential ของโมเดล** — ใช้ API มาตรฐานของ gateway
3. **กฎก่อน แล้วค่อยถูกและเร็ว** — routing แบบ eligibility ก่อน optimization
4. **ออกแบบให้พังได้** — timeout, bounded retry, circuit breaker, quota, fallback ที่ผ่านกฎ และทดสอบผู้ให้บริการล่มก่อนขึ้นจริง
5. **วัดตั้งแต่ต้นจนจบ** — token, ต้นทุนรายทีม, P95, error, fallback rate, คุณภาพ ต่อกับ RAG/agent/tool
6. **ค่อย ๆ นำมาใช้แบบมี governance และคิด TCO** — 90 วัน

## เฟรมเวิร์ก
**วิวัฒนาการ 4 ขั้น**
| # | Gateway | คุมอะไร |
|---|---|---|
| 01 | API Gateway | API auth, routing, throttling |
| 02 | LLM Gateway | model abstraction, tokens, retries, budgets |
| 03 | AI Gateway | policy, governance, intelligent routing, observability |
| 04 | Agent Gateway | agent identities, tool access, delegation, A2A |

**7 capability หลัก:** Intelligent model routing · Multi-LLM management · Enterprise security (authN/Z, RBAC/ABAC, zero-trust, DLP, masking) · AI governance (central policies, model registry, access control, compliance & audit) · Observability & FinOps · Agentic AI integration (agent identity, MCP, A2A, delegation) · Enterprise scalability (hybrid, multi-cloud, containers)

**Reference architecture (ภาพ)**
| ชั้น | ส่วนประกอบ |
|---|---|
| ผู้ใช้ | Web apps · Copilots · RAG · LangGraph agents · Automation workflows |
| Ingress | API Management / WAF: authentication, API quotas, traffic protection, TLS |
| Enterprise AI Gateway | Identity & RBAC/ABAC · Policy & DLP · Model Router · Rate limits & Budgets · Provider Adapters (OpenAI, Azure, Bedrock…) · Retries & Fallback · Guardrails & Audit · Telemetry & Cost Metering |
| ปลายทาง | Cloud LLMs (OpenAI, Anthropic, Gemini, AWS Bedrock, Azure OpenAI) · Private models (vLLM, self-hosted, on-prem/VPC) · Agent Gateway (MCP tools, A2A, scoped & delegated access) |
| Shared control plane | IdP (Entra/Okta) · Secrets manager · Policy engine (OPA) · Model registry · OpenTelemetry · SIEM · FinOps · Compliance |

**เกณฑ์ routing 5 ข้อ:** ความซับซ้อนของงาน (RCA, code, summarization) · ความอ่อนไหวและ residency ของข้อมูล · คุณภาพ/ความแม่น (evaluation, success rate) · latency และต้นทุน (response time, token price) · capacity และความเสถียร (context window, provider health)

**AI gateway vs Agent gateway**
| มิติ | AI Gateway (model inference) | Agent Gateway (agent & tools) |
|---|---|---|
| บทบาทหลัก | กำกับการเรียกโมเดล | กำกับการทำงานของ agent กับเครื่องมือ |
| ทราฟฟิก | LLM API requests | MCP, A2A requests |
| ตัวตน | app / user identity | agent / workload identity |
| การอนุญาต | model access policies | tool and action permissions |
| governance | token limits, models, guardrails | tool policies, delegation, approvals |
| ความเสี่ยงหลัก | data exposure, prompt attacks | unauthorized enterprise actions |

**Roadmap 90 วัน (ภาพ 6 ช่วง × 15 วัน):** 1–15 assessment & architecture · 16–30 gateway foundation · 31–45 security & observability (IAM, policies, DLP, OTel, dashboards) · 46–60 intelligent routing & resilience · 61–75 agentic AI integration (MCP tools, approvals) · 76–90 production readiness (security tests, load tests, rollout, handover) — โพสต์แบ่งเป็น 3 ช่วง × 30 วัน เนื้อหาเดียวกัน
**ตัวชี้วัด:** ต้นทุน (เช่น ~30% ถูกลง — ตัวอย่าง) · performance (P50/P95, time to first token) · reliability (error, retries, fallback) · quality (evaluation, task success) · visibility (end-to-end traces, policy decisions)
**เครื่องมือ (illustrative):** LiteLLM · Portkey · Kong (AI plugins) · Bifrost · TrueFoundry · AWS Bedrock · Azure APIM + OpenAI · Google Apigee + Vertex

## วิเคราะห์ 5 มุม
- **Business:** เห็นต้นทุน AI รายทีมรายแอป ลด lock-in ต่อรองราคาผู้ให้บริการได้
- **Process:** ทุกแอปใหม่ต้องลงทะเบียนกับ gateway แทนขอ API key เอง และมีขั้นอนุมัติเครื่องมือของ agent
- **People:** ทีม platform เป็นเจ้าของ gateway ทีม security เป็นเจ้าของ policy ทีม FinOps ดูงบ
- **Technology:** gateway + IdP + OPA + OTel + SIEM เป็น control plane เดียว
- **Life:** นักพัฒนาไม่ต้องจัดการ key ของแต่ละผู้ให้บริการ ผู้ใช้ได้ระบบที่ไม่ล่มตามผู้ให้บริการ
**ถ้าทำได้ จะเห็นอะไรเปลี่ยน:** ตอบได้ภายในนาทีว่าเดือนนี้ทีมไหนใช้โมเดลไหนเท่าไร และสลับผู้ให้บริการได้โดยไม่แก้แอป

## อภิธานศัพท์
**คำใหม่**
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| AI gateway | ตัวกลางที่ทุกคำขอไปยังโมเดลต้องผ่าน ทำหน้าที่ identity, policy, routing, budget, fallback, guardrail, telemetry | ด่านศุลกากรของสนามบิน | คุมต้นทุน ความปลอดภัย และ lock-in ที่จุดเดียว | ทุกแอปเรียก /v1/chat ของ gateway แทน OpenAI โดยตรง | คิดว่าเป็นแค่ proxy ส่งต่อ |
| Agent gateway | ตัวกลางที่คุมการเรียกเครื่องมือของ agent (MCP, A2A) ตัวตน สิทธิ์ การมอบหมาย และการอนุมัติ | ด่านเข้าลานจอดสำหรับพนักงานภาคพื้น | กันการกระทำที่ไม่ได้รับอนุญาตในระบบจริง | agent ขอ restart server ต้องผ่านสิทธิ์และอนุมัติ | ใช้ AI gateway อย่างเดียวแล้วคิดว่าคุม agent ได้ |
| Provider adapter | ตัวแปลง API ของผู้ให้บริการแต่ละเจ้าให้เป็นรูปแบบเดียว | ปลั๊กแปลงไฟสากล | เปลี่ยนผู้ให้บริการไม่ต้องแก้แอป | OpenAI-compatible endpoint สำหรับ Bedrock | ฟีเจอร์เฉพาะบางตัวใช้ไม่ได้ |
| Compliant fallback | การสลับไปโมเดลสำรองที่ยังผ่านกฎข้อมูลและคุณภาพเดิม | เครื่องบินสำรองที่ต้องมีใบอนุญาตบินเส้นทางเดียวกัน | ระบบไม่ล่มตามผู้ให้บริการ | ถ้าโมเดล A ใน region ไทยล่ม สลับไป B ที่อยู่ region ที่อนุญาต | fallback ไป region ที่ผิดกฎ |


**คำที่มีแล้ว**
- [[glossary#Circuit breaker]] · [[glossary#Model routing]] · [[glossary#API Gateway]] · [[glossary#Gateway]] · [[glossary#MCP (Model Context Protocol)]] · [[glossary#Tool gateway / Policy enforcement point]] · [[glossary#SLO / FinOps]] · [[glossary#Agent identity]] · [[glossary#Prompt guardrail]] · [[glossary#Excessive agency]]

## ต้องใช้ AI ร่วมด้วยไหม
**คำตอบสั้น:** gateway เป็นโครงสร้างพื้นฐานสำหรับ AI (ความเห็น) ตัว gateway ใช้ AI ในบางจุด เช่น guardrail classifier และ router ที่ประเมินความซับซ้อนของงาน แต่ policy การอนุญาต และ budget ต้องเป็นกติกาที่กำหนดไว้ ไม่ใช่ให้โมเดลตัดสินเอง
| ส่วน | AI ช่วยได้ไหม | หมายเหตุ |
|---|---|---|
| ประเมินความซับซ้อนเพื่อ routing | ได้ | ต้องมี eval และ fallback |
| guardrail (injection, PII) | ได้ | วัด false positive |
| policy / authorization | ไม่ควร | ใช้ OPA หรือกติกาที่ตรวจได้ |
| อนุมัติการกระทำเสี่ยงของ agent | ไม่ | คนอนุมัติ |

## มุมวิพากษ์
- **ไม่เหมาะเมื่อ:** องค์กรที่ใช้โมเดลเจ้าเดียวกับแอปไม่กี่ตัว gateway เต็มรูปแบบอาจหนักเกินไป เริ่มจาก API management ที่มีกับการรวม key ก็พอ
- **ข้อโต้แย้งที่แรงที่สุด:** gateway กลางกลายเป็น single point of failure และคอขวดของ latency ต้องออกแบบให้ HA และวัด overhead
- **ความขัดแย้งระหว่างสองแหล่ง:** โพสต์นี้บอก "อย่าเก็บ prompt อ่อนไหวเป็นค่าเริ่มต้น" ส่วนแผนที่ governance 6 ชั้นบอก "log ทุก prompt" ต้องตัดสินตาม use case (mask หรือเก็บแบบเข้ารหัสพร้อมสิทธิ์จำกัด)
- **ภาพกับโพสต์:** roadmap 6×15 วัน vs 3×30 วัน เนื้อหาเดียวกัน
- **ตัวเลข:** ~30% เป็นตัวอย่างไม่มีแหล่ง
- **ความไม่สอดคล้องเล็กน้อย:** ภาพวาด Agent Gateway อยู่ใต้ AI gateway เป็นปลายทาง แต่โพสต์บอกว่าเป็นเส้นทางขนาน (Agent Orchestrator → Agent Gateway) ซึ่งถูกต้องกว่า

## นำไปใช้
**คำถามสำหรับประชุมพรุ่งนี้**
1. มีกี่แอปที่ถือ API key ของผู้ให้บริการโมเดลเอง
2. รู้ไหมว่าเดือนที่แล้วแต่ละทีมใช้ token เท่าไร
3. ถ้าผู้ให้บริการหลักล่ม 2 ชั่วโมง อะไรหยุด
4. agent ตัวไหนเรียกเครื่องมือที่เปลี่ยนแปลงระบบได้ และผ่านด่านอะไร

**จากหลักการสู่การปฏิบัติ**
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง (รวมถ้าไม่ทำ) | ตัวชี้วัด |
|---|---|---|---|
| ย้ายทุกการเรียกโมเดลมาหลัง gateway | ทีม platform | key กระจาย ต้นทุนมองไม่เห็น | % การเรียกโมเดลที่ผ่าน gateway (ต้องวัด baseline ก่อน) |
| กำหนด routing policy: กฎข้อมูลก่อน ต้นทุนทีหลัง | Architecture + Security | ข้อมูลอ่อนไหวไปโมเดลที่ไม่อนุญาต | % คำขอที่ข้อมูลระดับ restricted ไปเฉพาะโมเดลที่อนุญาต |
| budget และ chargeback รายทีม | FinOps | ค่าใช้จ่ายบานปลาย | ต้นทุนต่อ 1,000 คำขอ / ต่อทีม |
| ทดสอบผู้ให้บริการล่มและ fallback ก่อนขึ้นจริง | SRE | ล่มตามผู้ให้บริการ | fallback success rate, P95 ระหว่าง failover |
| agent gateway + การอนุมัติงานเสี่ยง | Security + เจ้าของระบบ | agent ทำการกระทำที่ไม่ได้รับอนุญาต | % การเรียกเครื่องมือที่ผ่าน agent gateway |

**ตัวอย่างในบริบทผู้ใช้ (สมมติ):** ธนาคารไทยมี 12 แอปที่ใช้ LLM จาก 3 ผู้ให้บริการ ย้ายมาหลัง gateway ใน 90 วัน กำหนดว่าข้อมูลลูกค้าระดับ restricted ใช้ได้เฉพาะโมเดลที่ host ใน region ที่อนุญาตหรือ private model เท่านั้น งานสรุปทั่วไปไปโมเดลราคาถูก งานวิเคราะห์ RCA ไปโมเดล reasoning ที่ผ่าน eval แล้ว ตั้ง budget รายทีม และให้ agent ที่ดูแลระบบ IT เรียกเครื่องมือ restart ได้เฉพาะ non-prod ส่วน prod ต้องมีคนอนุมัติ (ตัวเลขสมมติ)

## เล่าต่อ
- **คนในบ้าน:** เหมือนให้ลูกใช้บัตรเติมเงินบัตรเดียวที่ตั้งวงเงินและดูประวัติได้ แทนให้รหัสบัตรเครดิตไปทุกแอป
- **ทีมงาน:** แอปใหม่ห้ามใส่ API key ของโมเดลเอง ให้เรียกผ่าน gateway
- **ผู้บริหาร:** gateway ทำให้เห็นต้นทุน AI รายทีม ลดการผูกกับผู้ให้บริการ และคุม agent ไม่ให้ทำเกินสิทธิ์

**คำถามที่คนฟังอาจถาม + แนวตอบ**
1. *ใช้ API management ที่มีอยู่ได้ไหม* — ได้บางส่วน (auth, quota) แต่ต้องเพิ่ม token budget, routing ตามความอ่อนไหวของข้อมูล, guardrail และ telemetry ระดับ token
2. *ซื้อหรือสร้าง* — มีทั้ง open source และบริการ cloud ต้องประเมินเองตาม residency และทีม ภาพเป็นตัวอย่างเท่านั้น
3. *gateway ช้าลงไหม* — มี overhead ต้องวัด P95 และออกแบบ HA
4. *ต้องมี agent gateway ตอนนี้ไหม* — ถ้า agent เรียกเครื่องมือที่เปลี่ยนแปลงระบบได้ ใช่

## ทบทวนความจำ
1. วิวัฒนาการ 4 ขั้น → API → LLM → AI → Agent gateway
2. ใน AI gateway มี 8 กล่องอะไร → identity, policy/DLP, router, rate limits/budgets, provider adapters, retries/fallback, guardrails/audit, telemetry/cost
3. routing ตัดสินจากอะไร 5 ข้อ → ความซับซ้อน, ความอ่อนไหว/residency, คุณภาพ, latency/ต้นทุน, capacity/ความเสถียร
4. AI gateway กับ agent gateway ต่างกันที่ความเสี่ยงหลัก → data exposure/prompt attack vs unauthorized enterprise actions
5. fallback ใช้ได้เมื่อไร → เมื่อยังผ่านกฎ security และคุณภาพเดิม

## เชื่อมโยง
- [[2026-11-16-ai-agent-reference-architecture]] — ตำแหน่งของ gateway ในสถาปัตยกรรม agent
- [[2026-11-17-enterprise-ai-orchestration-engine]] — orchestrator ที่อยู่หน้า agent gateway
- [[2026-11-18-ai-agent-operating-foundation]] — ความสามารถ ≠ อำนาจ (เหตุผลของ agent gateway)
- [[2026-11-19-ai-governance-map-6-layers]] — control 6 ชั้นที่ gateway เป็นจุดบังคับใช้
- [[2026-11-17-enterprise-ai-data-leak-points]] — จุดรั่วที่ DLP ใน gateway ปิด
- [[2026-11-18-enterprise-ai-platform-before-use-cases]] — gateway เป็นของกลางใน platform
- [[2026-11-20-enterprise-agentops-security-observability-governance]] — โน้ตก่อนหน้าอธิบาย AI gateway กับ agent gateway โน้ตนี้วางทั้งสองตัวลงใน reference architecture และเพิ่มชั้น observability กับ release gate
- [[2026-11-20-ea-enabled-ai-architecture-overview]] — ตัวอย่างจริงของชั้น AI capabilities + platform ที่ฝัง governance ไว้ในด่านเดียว
- [[2026-11-20-ai-agent-cost-context-engineering]] — model routing, budget และ telemetry ระดับ gateway
- [[2026-11-23-aws-enterprise-multimodal-ai-architecture]] — ชั้น 2 ของภาพยังไม่มี AI gateway แยก โน้ตนั้นอธิบายว่าทำไมควรมี
- [[2026-12-02-agent-evolution-mcp-api-identity]] — agent gateway คือที่วาง identity และ policy ของภาพ 3
- [[2026-12-08-agentic-loop-architecture-nine-parts]] — ขยายกล่อง 4 AI gateway และ 5 inference economics

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->
## ภาคผนวก
### ข้อความจากภาพ
**หัว:** Enterprise AI Gateway Architecture — An Enterprise Guide to Multi-LLM Platforms, Intelligent Model Routing, Security, Governance, Interoperability and Agentic AI (ไอคอน AI ชิป และอาคาร+เมฆ)
**Executive Summary:** ความสำเร็จของ AI ไม่ใช่แค่เลือก LLM ที่ดีที่สุด แต่คือการจัดการ ปกป้อง กำกับ ปรับ และมองเห็นระบบ AI ทั้งหมดจากศูนย์กลางผ่าน Enterprise AI Gateway (เรียบเรียง)
**The Evolution of Enterprise Integration:** 01 API Gateway → 02 LLM Gateway → 03 AI Gateway → 04 Agent Gateway (รายละเอียดในเฟรมเวิร์ก)
**Why It Matters:** Unify access to multiple LLMs · Control cost and usage (FinOps) · Enforce security and data policies · Improve model performance & reliability · Secure agent and tool operations · Provide end-to-end visibility and audit
**7 Core Capabilities:** (ดูเฟรมเวิร์ก)
**Reference Architecture:** (ดูตาราง) · ลูกศร HTTPS/API จากผู้ใช้ไป ingress
**Intelligent Model Routing:** Dynamically select the best model using 5 เกณฑ์ (ดูเฟรมเวิร์ก)
**AI Gateway vs Agent Gateway:** ตาราง 6 แถว (ดูเฟรมเวิร์ก)
**Technology Landscape (Illustrative):** LiteLLM — model abstraction, routing, budgets · Portkey — managed AI gateway, guardrails, telemetry · Kong — enterprise API management (AI plugins) · Bifrost — LLM proxy and routing · TrueFoundry — AI platform, gateway and governance · AWS (Bedrock) — enterprise LLM access, IAM, networking · Azure (APIM + OpenAI) — enterprise integration, Entra, AI services · Google (Apigee + Vertex) — model access, governance and controls
**90-Day Adoption Roadmap:** 6 ช่วง (ดูเฟรมเวิร์ก)
**Key Metrics & Outcomes:** Cost optimization (e.g., ~30% lower inference spend) · Performance (P50/P95 latency, time to first token) · Reliability (error rate, retries, fallback) · Quality (evaluation score, task success) · Visibility & Audit (end-to-end traces, policy decisions)
**Key Takeaways:** A gateway is an architectural capability, not just a product · Route models to optimize business outcomes, not token price alone · Extend identity and authorization to agents and tools · Ensure end-to-end observability across models, agents and tools · Adopt in a phased, governed and TCO-aware manner

**โครงสร้างภาพ:** โปสเตอร์ dashboard สามคอลัมน์โทนน้ำเงิน แถวบน: สรุป | วิวัฒนาการ 4 กล่องสี (ฟ้า เขียว ม่วง เหลือง) | ทำไมสำคัญ · แถวกลาง: 7 capability | reference architecture (กรอบม่วงตรงกลางคือ gateway 8 กล่อง แตกลงสามปลายทาง และ control plane ด้านล่าง) | routing 5 เกณฑ์ + ตาราง AI vs Agent gateway · แถวล่าง: เครื่องมือ | roadmap 90 วัน | ตัวชี้วัด | ข้อสรุป · จุดเน้นคือ reference architecture ตรงกลาง

### ตรวจข้อเท็จจริง
| ข้อความ | ผล | แหล่ง |
|---|---|---|
| LiteLLM, Portkey gateway, Bifrost, Kong ยังพัฒนาต่อเนื่อง | ✅ Active (ตรวจ 20 พ.ย. 2569): LiteLLM release v1.110.2 (20 พ.ย. 2026) · Portkey gateway push 20 พ.ย. 2026 (release ล่าสุดบน GitHub v1.15.2, ม.ค. 2026) · Bifrost (maximhq) push 20 พ.ย. 2026 · Kong 3.9.5 (19 พ.ย. 2026) · ไม่มีตัวไหน archived | GitHub API: [BerriAI/litellm](https://github.com/BerriAI/litellm) · [Portkey-AI/gateway](https://github.com/Portkey-AI/gateway) · [maximhq/bifrost](https://github.com/maximhq/bifrost) · [Kong/kong](https://github.com/Kong/kong) |
| TrueFoundry, AWS Bedrock, Azure APIM, Google Apigee + Vertex | ⚠️ ยังไม่ได้ตรวจในรอบนี้ (บริการเชิงพาณิชย์) | — |
| MCP เป็นมาตรฐานเชื่อมเครื่องมือ และต้องมี control ภายนอก | ✅ spec ล่าสุด 2026-07-28 ใช้ JSON-RPC 2.0 กำหนด resources/prompts/tools และระบุว่า MCP บังคับหลักความปลอดภัยในระดับ protocol เองไม่ได้ ผู้ implement ต้องสร้าง consent และ authorization เอง (สนับสนุนเหตุผลของ agent gateway) | [MCP specification](https://modelcontextprotocol.io/specification/latest) |
| OpenTelemetry มี convention สำหรับ GenAI | ⚠️ หน้าเอกสารบอกว่าย้ายไป repo GenAI semantic conventions และมีหน้า agent spans กับ MCP แต่ยังไม่ได้ตรวจสถานะ stability | [OTel GenAI semconv](https://opentelemetry.io/docs/specs/semconv/gen-ai/) |
| ~30% lower inference spend | ⚠️ ตัวอย่างในภาพ ไม่มีแหล่ง | — |

### แหล่งที่มา
- ภาพและโพสต์ที่ผู้ใช้แปะมา
- ตรวจ ณ 20 พ.ย. 2569
