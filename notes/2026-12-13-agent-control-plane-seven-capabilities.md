---
title: AI agent ไม่ได้ autonomous แต่ไม่มีใครคุม — control plane เจ็ดความสามารถ
source: Infographic "Your AI Agent Is Not Autonomous. It's Uncontrolled." + LinkedIn post โดย Suhruth Dantu (แนบโดยผู้ใช้)
source_date: unknown
captured: 2026-12-13
type: infographic
tags: [#AI-agent, #control-plane, #agent-governance, #pharma]
related: [[2026-11-30-ai-governance-vs-ai-control-plane]], [[2026-12-13-ai-governance-four-layers]], [[2026-12-13-openai-azure-agentic-architecture]], [[2026-12-13-agent-instructions-protocol-aip]], [[2026-12-13-it-grc-governance-risk-compliance]], [[2026-12-13-ai-architectural-obsolescence-caer]], [[2026-12-14-enterprise-agent-workspaces]], [[2026-12-15-gartner-application-centric-agentic-crm]], [[2026-12-16-agentic-ai-governance-quick-guide]], [[2026-12-16-shadow-agents-to-governed-agents]]
---

# AI agent ไม่ได้ autonomous แต่ไม่มีใครคุม — control plane เจ็ดความสามารถ

**Replica TH8 theme:** [2026-12-13-agent-control-th8.html](../assets/2026-12-13-agent-control-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-agent-control-th8.html)

**Infographic:** [2026-12-13-agent-control-infographic.html](../assets/2026-12-13-agent-control-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-agent-control-infographic.html)

## คำถาม
สร้าง agent ที่เรียก API ค้นฐานข้อมูล และรัน workflow ได้ง่ายขึ้นทุกวัน แต่จะปล่อยให้ทำงานในองค์กรอย่างปลอดภัยต้องมีอะไรบ้าง

## เข้าใจใน 2 นาที
**ฉาก (ตัวอย่างสมมติ ดัดแปลงจากตัวอย่างในภาพ):** บริษัทยาแห่งหนึ่งใช้ agent สามตัวช่วยทีมวิจัย ตัวแรกดึงข้อมูลการศึกษาทางคลินิก ตัวที่สองตรวจข้อกำหนดของ protocol ตัวที่สามร่างแบบประเมิน วันหนึ่ง agent ตัวที่สามพบข้อความใน protocol ที่ "ควรแก้" และมีสิทธิ์เขียนไฟล์อยู่ ถ้าไม่มี control plane มันอาจแก้เอกสารที่อนุมัติแล้วได้เอง ทีม architecture จึงวางชั้นควบคุมไว้ระหว่าง agent กับข้อมูลและระบบ: agent แต่ละตัวมี identity และเจ้าของ · policy บอกว่าตัวที่สามร่างได้แต่แก้เอกสารต้นฉบับไม่ได้ · ข้อมูลผู้ป่วยไม่ออกนอกขอบเขต · ทุกการเรียก tool ถูกบันทึก · การส่งแบบประเมินต้องมีคนอนุมัติ · และมีงบ ขีดจำกัด retry และ kill switch

**แก่น:** Suhruth Dantu เห็นว่าความท้าทายไม่ใช่ทำให้ agent ลงมือได้ แต่คือรู้ว่าใครอนุญาต เข้าถึงข้อมูลอะไร ทำอะไรได้ ใช้เงินได้เท่าไร เมื่อไรต้องถามคน และย้อนดูได้ไหมเมื่อพลาด ระบบ agentic ระดับ production จึงต้องมี control plane ที่มีเจ็ดความสามารถ และวัดความ mature จากความสามารถในการกำกับ อธิบาย ตรวจสอบ และกู้คืนการกระทำ ไม่ใช่จำนวนงานที่ทำได้โดยไม่มีคน

### 3 เรื่องที่ต้องจำ
1. **Control plane อยู่ระหว่าง agent กับทรัพยากรขององค์กร** — ข้างบนคือข้อมูล เครื่องมือธุรกิจ API ผู้ใช้และหน่วยงาน knowledge base ข้างล่างคือ agent ขาย วิจัย วิเคราะห์ ปฏิบัติการ บริการ ชั้นกลางทำหน้าที่ govern · monitor · enforce และมีวงป้อนกลับเพื่อปรับปรุง ในฉาก: agent ร่างแบบประเมินเข้าถึงเอกสารผ่านชั้นนี้เท่านั้น
2. **เจ็ดความสามารถ** — (1) agent identity: identity เจ้าของ สิทธิ์ · (2) policy enforcement: อ่าน เขียน แก้ อนุมัติ รันอะไรได้ · (3) context governance: ข้อมูลไหนเข้า context ได้และไปที่ไหนได้ · (4) runtime evaluation: ประเมินการตัดสินใจ การเลือก tool เส้นทางการทำงาน ไม่ใช่แค่คำตอบสุดท้าย · (5) observability & auditability: trace ทุก model call, tool call, การตัดสินใจ ข้อยกเว้น การส่งต่อ · (6) human approval gates: งานผลกระทบสูง ย้อนไม่ได้ หรืออยู่ใต้กฎระเบียบต้องมีคนอนุมัติ · (7) cost & failure controls: งบ retry limit timeout circuit breaker kill switch ในฉาก: ข้อ 2 กันการแก้เอกสาร ข้อ 6 กันการส่งโดยไม่ตรวจ
3. **วัดความ mature แบบใหม่** — ผู้เขียนเสนอให้วัดจากความน่าเชื่อถือในการกำกับ อธิบาย ตรวจสอบ และกู้คืน ประโยชน์ตามภาพ: ลดการกระทำที่ไม่ตั้งใจและความเสี่ยง compliance · สร้างความเชื่อใจ · ทำ multi-agent ได้ปลอดภัย · เปลี่ยน demo ให้เป็นระบบ production ในฉาก: ไม่มีการแก้เอกสารที่อยู่ใต้กฎระเบียบโดยไม่ผ่านการตรวจ

### เล่าต่อใน 1 นาที
"สร้าง agent ให้ทำงานได้ไม่ยากแล้ว ที่ยากคือรู้ว่าใครอนุญาต มันเข้าถึงอะไร ทำอะไรได้ ใช้เงินเท่าไร เมื่อไรต้องถามคน และย้อนดูได้ไหม Suhruth Dantu เสนอ control plane ที่อยู่ระหว่าง agent กับข้อมูลและระบบ มีเจ็ดความสามารถ identity, policy, การคุม context, การประเมินขณะรัน, การ trace, ด่านอนุมัติโดยคน และการคุมงบกับความล้มเหลว ตัวอย่างคือ agent สามตัวในงานวิจัยยา ที่ดึงข้อมูล ตรวจ protocol และร่างแบบประเมิน แต่ไม่มีตัวไหนแก้เอกสารที่อนุมัติแล้วได้เอง เขาบอกว่าอย่าวัดความเก่งของ agent จากจำนวนงานที่ทำได้โดยไม่มีคน ให้วัดจากว่าเรากำกับและกู้คืนมันได้แค่ไหน"

### ทำพรุ่งนี้
เลือก agent หรือ automation หนึ่งตัวที่ใช้อยู่ แล้วตอบหกคำถาม: ใครอนุญาต · เข้าถึงข้อมูลอะไร · ทำอะไรได้ · ใช้เงินได้เท่าไร · เมื่อไรต้องถามคน · ย้อนดูได้ไหม

## เจาะลึก

### เจ็ดความสามารถ กับคำถามที่ตอบ
| # | ความสามารถ | ตอบคำถาม | ในฉาก |
|---|---|---|---|
| 1 | Agent identity | ใครคือ agent นี้ ใครเป็นเจ้าของ | agent ร่างแบบประเมินมีเจ้าของคือหัวหน้าทีมวิจัย |
| 2 | Policy enforcement | ทำอะไรได้บ้าง | ร่างได้ แก้ต้นฉบับไม่ได้ |
| 3 | Context governance | ข้อมูลไหนเข้าได้ ไปไหนได้ | ข้อมูลผู้ป่วยไม่ออกนอกขอบเขตการศึกษา |
| 4 | Runtime evaluation | ตัดสินใจและเลือก tool ถูกไหม | ตรวจว่าเลือก protocol ฉบับล่าสุด |
| 5 | Observability & auditability | เกิดอะไรขึ้นบ้าง | trace ทุก tool call และการส่งต่อ |
| 6 | Human approval gates | เมื่อไรต้องถามคน | ส่งแบบประเมินต้องอนุมัติ |
| 7 | Cost & failure controls | ใช้เงินได้เท่าไร หยุดอย่างไร | งบต่องาน · retry 3 ครั้ง · kill switch |

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| Measure it by how reliably you can govern, explain and recover from its actions | KPI ที่วัดได้: สัดส่วนการกระทำที่ trace ย้อนได้ครบ และเวลาหยุด agent เมื่อพบปัญหา (ความเห็น) |
| The next competitive advantage ... systems organisations can actually trust | ความเชื่อใจเป็นเงื่อนไขก่อนขยายจำนวน agent (อนุมาน) |

### มุมวิพากษ์
- ภาพไม่ได้บอกว่า control plane สร้างจากอะไร ซื้อ ทำเอง หรือใช้ของแพลตฟอร์ม
- เจ็ดข้อซ้อนกับ AI governance ที่มีอยู่ เช่น identity และ audit เป็นงาน IAM และ logging เดิม ต่างตรงที่ต้องรู้จัก agent เป็นผู้กระทำ
- ข้อดี: ตัวอย่าง pharma แสดงเส้นแบ่งชัดว่า agent ช่วยได้ถึงไหน

### นำไปใช้
- **Head of AI / platform** · ตัดสินว่า control plane อยู่ที่แพลตฟอร์มกลางหรือแต่ละทีม · วัดสัดส่วน agent ที่ลงทะเบียน identity และเจ้าของ (ต้องวัดก่อน)
- **เจ้าของกระบวนการ** · ตัดสินว่างานไหนต้องผ่านด่านคน · วัดจำนวนครั้งที่ด่านคนจับข้อผิดพลาดได้
- **Risk / audit** · ตัดสินระดับ trace ที่ต้องมี · วัดเวลาที่ใช้ตอบว่า "agent ทำอะไรไปบ้าง" เมื่อมีเหตุ

### คนฟังอาจถาม
1. Control plane ต่างจาก AI governance อย่างไร → governance กำหนดนโยบายและความรับผิด control plane บังคับใช้ขณะรัน (ดูโน้ตเชื่อมโยง)
2. Runtime evaluation ต่างจาก eval ก่อนขึ้นระบบอย่างไร → ประเมินระหว่างทำงานจริง รวมเส้นทางและการเลือก tool
3. ด่านคนทำให้ช้าไหม → ใช้กับงานผลกระทบสูง ย้อนไม่ได้ หรืออยู่ใต้กฎระเบียบเท่านั้น

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Context governance | การคุมว่าข้อมูลองค์กรไหนเข้า context ของ agent และไปที่ไหนต่อได้ | คุมว่าส่งเอกสารอะไรให้ผู้ช่วยอ่าน | กันข้อมูลรั่วผ่าน agent | ข้อมูลผู้ป่วยอยู่ในขอบเขตการศึกษา | คุมแค่สิทธิ์ระบบ ลืมข้อมูลที่ส่งต่อใน prompt |
| Runtime evaluation | ประเมินการตัดสินใจ การเลือก tool และเส้นทางขณะ agent ทำงาน | ผู้ตรวจที่ยืนดูระหว่างทำ | จับพฤติกรรมผิดก่อนเกิดผล | ตรวจว่าใช้ protocol ฉบับล่าสุด | ดูแค่คำตอบสุดท้าย |
| Human approval gate | จุดที่ agent ต้องรอคนอนุมัติก่อนทำงานผลกระทบสูง | ลายเซ็นก่อนส่ง | คุมความเสี่ยงงานย้อนไม่ได้ | ส่งแบบประเมิน | ตั้งด่านทุกเรื่องจนคนกดผ่านโดยไม่อ่าน |
| Circuit breaker | กลไกหยุดการเรียกซ้ำเมื่อพบความล้มเหลวต่อเนื่อง | ฟิวส์ตัด | กันค่าใช้จ่ายและผลเสียลุกลาม | หยุดเมื่อ API ล้มสามครั้ง | ไม่มีคนรับแจ้งเมื่อตัด |

[[glossary#Agent identity]] · [[glossary#Kill switch]] · [[glossary#Evals]] · [[glossary#Shift left / Policy as code]]

## ทบทวนความจำ
1. หกคำถามที่ control plane ต้องตอบ → ใครอนุญาต · ข้อมูลอะไร · ทำอะไรได้ · ใช้เงินเท่าไร · เมื่อไรถามคน · ย้อนดูได้ไหม
2. เจ็ดความสามารถ → identity · policy · context governance · runtime evaluation · observability & audit · human approval · cost & failure
3. Runtime evaluation ประเมินอะไร → การตัดสินใจ การเลือก tool เส้นทาง การทำตาม policy ไม่ใช่แค่คำตอบ
4. ตัวอย่าง pharma มี agent อะไร → study (ดึงข้อมูล) · analysis (ตรวจ protocol) · authoring (ร่างแบบประเมิน มีการอนุมัติ)
5. ผู้เขียนให้วัดความ mature อย่างไร → ความน่าเชื่อถือในการกำกับ อธิบาย ตรวจสอบ และกู้คืน

## เชื่อมโยง
- [[2026-11-30-ai-governance-vs-ai-control-plane]] — governance กับ control plane
- [[2026-12-13-ai-governance-four-layers]] — สี่ชั้นของ AI governance
- [[2026-12-13-openai-azure-agentic-architecture]] — control plane ในสถาปัตยกรรมจริง
- [[2026-12-13-agent-instructions-protocol-aip]] — control plane เจ็ดความสามารถ
- [[2026-12-13-it-grc-governance-risk-compliance]] — การควบคุมขณะรัน
- [[2026-12-13-ai-architectural-obsolescence-caer]] — control plane ที่ควรอยู่ในกลุ่ม Retain
- [[2026-12-14-enterprise-agent-workspaces]] — control plane เจ็ดความสามารถ
- [[2026-12-15-gartner-application-centric-agentic-crm]] — ขยายชั้น agent control plane เป็นเจ็ดความสามารถ
- [[2026-12-16-agentic-ai-governance-quick-guide]] — control plane ที่รวม control หลายข้อนี้ไว้
- [[2026-12-16-shadow-agents-to-governed-agents]] — control plane ที่รวมสี่เสานี้ไว้

## ภาคผนวก
### โครงสร้างภาพ
แบนเนอร์น้ำเงินเข้ม "Your AI Agent Is Not Autonomous. It's Uncontrolled." (คำสุดท้ายสีส้ม) · "The missing control plane behind production-grade Agentic AI." · กล่อง Enterprise Agentic AI Architecture: ห้ากล่องบน (Enterprise Data, Business Tools, APIs & Services, Users & Departments, Knowledge Bases) → แถบ Control Plane (Govern · Monitor · Enforce · Govern at Scale) → ห้า agent (Sales, Research, Analytics, Operations, Support) · ลูกศรส้ม Feedback & Continuous Improvement วนกลับ ป้าย AI Agents · แถบ "7 Production-Grade Capabilities" เจ็ดการ์ดสี · ล่าง: Why It Matters? (สี่ติ๊ก) · Real-World Example: Pharma R&D (สาม agent ลูกศร) · Key Takeaway (ถ้วยรางวัล) · ท้ายมีโลโก้ LinkedIn และชื่อผู้เขียน (ไม่ทำซ้ำโลโก้)

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง |
|---|---|---|
| เจ็ดความสามารถของ control plane | ⚠️ ข้อเสนอเชิงสถาปัตยกรรมของผู้เขียน ไม่ได้ตรวจ | — |

## ถ้อยคำจากต้นฉบับ
- หัว: "Your AI Agent Is Not Autonomous. It's Uncontrolled." · "The missing control plane behind production-grade Agentic AI."
- Enterprise Agentic AI Architecture: Enterprise Data · Business Tools · APIs & Services · Users & Departments · Knowledge Bases → Control Plane "Govern • Monitor • Enforce • Govern at Scale" → Sales Agent · Research Agent · Analytics Agent · Operations Agent · Support Agent · Feedback & Continuous Improvement · AI Agents
- 7 Production-Grade Capabilities for Agentic AI: 1 Agent Identity (Unique identity, ownership & permissions) · 2 Policy Enforcement (Define what can be done) · 3 Context Governance (Control data access & scope) · 4 Runtime Evaluation (Assess decisions & actions) · 5 Observability & Auditability (Trace every activity) · 6 Human Approval (Validate high-impact actions) · 7 Cost & Failure Controls (Set budgets, limits & kill switch)
- Why It Matters?: Prevents unintended actions and compliance risks · Builds trust in enterprise AI · Enables safe multi-agent workflows · Turns impressive demos into production-ready systems
- Real-World Example: Pharma R&D: Study Agent (Fetch clinical study info) → Analysis Agent (Check protocol requirements) → Authoring Agent (Prepare assessment (with approvals)) · "No independent changes to regulated documents without validation."
- Key Takeaway: "Don't measure agentic maturity by how many tasks an agent can execute without humans. Measure it by how reliably you can govern, explain and recover from its actions."
- ท้ายภาพ: Suhruth Dantu · "Engineering Agentic AI for an Enterprise-Ready Future"
- โพสต์ (หกคำถาม): Who authorised it? · What data can it access? · Which actions can it execute? · How much can it spend? · When must it ask a human? · How do we reconstruct what happened when something goes wrong?
- คำถามปิดโพสต์: "Where is your biggest architectural gap today: Agent Identity, Runtime Governance, Observability or Human-in-the-Loop?"
