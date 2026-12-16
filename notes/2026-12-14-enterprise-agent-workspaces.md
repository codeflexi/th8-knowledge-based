---
title: Enterprise Agent Workspaces — ให้ agent ร้อยตัวทำงานร่วมกันโดยมีกติกา
source: LinkedIn post + infographic "Enterprise Agent Workspaces: The Next Evolution of Agentic AI Architecture" (ผู้เขียนไม่ระบุในข้อความที่ได้มา; ภาพระบุว่าดัดแปลงแนวคิดจากงานเรื่อง Agent Workspace ของ Eric Broda)
source_date: 2026-12
captured: 2026-12-14
type: image + post
tags: [#agentic-AI, #multi-agent, #agent-identity, #control-plane, #AIOps]
related: [[2026-12-13-agent-control-plane-seven-capabilities]], [[2026-12-13-nine-agentic-concepts-leaders]], [[2026-12-03-shared-enterprise-ontology-agents]], [[2026-11-30-ai-governance-vs-ai-control-plane]], [[2026-12-14-enterprise-semantic-architecture]], [[2026-12-14-rip-saas-agentic-as-a-service]], [[2026-12-14-ai-pilot-vs-actual-implementation]], [[2026-12-15-gartner-application-centric-agentic-crm]]
---

# Enterprise Agent Workspaces — ให้ agent ร้อยตัวทำงานร่วมกันโดยมีกติกา

**Replica TH8 theme:** [2026-12-14-enterprise-agent-workspaces-th8.html](../assets/2026-12-14-enterprise-agent-workspaces-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-14-enterprise-agent-workspaces-th8.html)

**Infographic:** [2026-12-14-enterprise-agent-workspaces-infographic.html](../assets/2026-12-14-enterprise-agent-workspaces-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-14-enterprise-agent-workspaces-infographic.html)

## คำถาม
สร้าง agent ตัวเดียวไม่ยาก แต่ถ้าองค์กรมี agent เป็นร้อยตัวที่ต่างทีมดูแล จะให้มันคุยกัน ส่งงานต่อกัน และทำงานที่แตะระบบจริงอย่างปลอดภัยได้อย่างไร

## เข้าใจใน 2 นาที
**ฉาก (ตัวอย่างสมมติ):** ธนาคารแห่งหนึ่ง วันเงินเดือนออก แอปโอนเงินเริ่มช้าตอนเที่ยง ระบบแจ้งเตือนว่า SLO หลุด
- agent ของทีม SRE, network, แอป และ security ต่างคนต่างเริ่มตรวจ และต่างคนต่างเรียกหากัน
- agent ของ SRE เห็นว่าควร restart บริการโอนเงิน มันมีตัวตนในระบบอยู่แล้ว จึงทำได้ทันที
- ไม่มีใครอนุมัติ และไม่มีบันทึกว่าใครตัดสินจากหลักฐานอะไร

**แก่น:** ภาพเสนอ **agent workspace** คือพื้นที่แยกเฉพาะงาน (เช่น "สืบสวน incident นี้") ที่ agent เข้ามาค้นหาความสามารถของกันและกัน แลกบริบท ส่งงานต่อ และทิ้งหลักฐานที่ตรวจสอบได้ ทุก workspace คุยผ่าน **ชั้นสื่อสารกลาง** (A2A, MCP, event bus) และอยู่ใต้ **ecosystem control plane** ที่คุมวงจรชีวิต workspace การส่งงาน นโยบาย งบ และการถอนสิทธิ์ หลักที่สำคัญที่สุดคือ **ตัวตนไม่ใช่อำนาจ (identity is not authority)**: agent มีตัวตนถาวรได้ แต่สิทธิ์ restart ระบบจริงต้องเป็นสิทธิ์ชั่วคราว แคบ และอนุมัติแยกต่างหาก

### 3 เรื่องที่ต้องจำ
1. **ต่อตรงทุกคู่ไม่ไหว ต้องมีชั้นกลาง**
   - agent 100 ตัวต่อกันทุกคู่ได้ 100 × 99 ÷ 2 = 4,950 เส้น ถ้าต่อผ่านชั้นกลางเหลือ 100 จุด (หนึ่งจุดต่อ agent)
   - ข้อสังเกตจากโพสต์เอง: วิธีนี้ลดการผูกกันทางเทคนิค แต่ไม่ได้ลดความซับซ้อนของการประสานงาน
   - ในฉาก: agent สี่ทีมไม่ต้องรู้จักกันล่วงหน้า แค่เข้า workspace "incident โอนเงินช้า" เดียวกัน
2. **มีบริการพื้นฐานหกตัวรองรับทุก workspace** ได้แก่ registry (ใครทำอะไรได้ ใครเป็นเจ้าของ เวอร์ชันไหน) · identity · trust authority (ออกสิทธิ์เฉพาะงาน) · messaging · records (หลักฐานที่แก้ไม่ได้) · knowledge fabric (ความหมาย นโยบาย ขั้นตอน)
   - ในฉาก: knowledge fabric บอกว่า "บริการโอนเงิน" คือระบบไหน และนโยบายห้าม restart ช่วงคนโอนมากโดยไม่มีคนอนุมัติ
3. **ทุกการกระทำวิ่งตามวงความไว้ใจหกขั้น** ยืนยันตัวตน → ค้นหา → มอบงาน → ขอสิทธิ์ → ลงมือ → ถอนสิทธิ์ ด้วย credential อายุสั้น สิทธิ์เท่าที่จำเป็น คนอนุมัติงานเสี่ยง และตรวจนโยบายทั้งก่อนและระหว่างทำ
   - ในฉาก: agent SRE ขอสิทธิ์ restart 15 นาที ผู้จัดการเวรกดอนุมัติ ทำเสร็จแล้วสิทธิ์หมดเอง จากนั้นตรวจว่า SLO กลับมาก่อนปิด ticket ถ้า restart ไม่ช่วย ระบบลองใหม่ ส่งต่อคน หรือย้อนกลับ

### เล่าต่อใน 1 นาที
พอองค์กรมี agent หลายสิบหลายร้อยตัว การให้มันต่อหากันเองตรง ๆ จะพันกันจนคุมไม่ได้ แนวคิด agent workspace คือเปิดห้องทำงานเฉพาะเรื่อง ให้ agent ที่เกี่ยวข้องเข้ามาทำงานร่วมกันผ่านช่องทางกลาง โดยมี control plane คุมว่าใครเข้าได้ ทำอะไรได้ ใช้งบเท่าไร และถอนสิทธิ์เมื่อไร หลักสำคัญคือมีตัวตนไม่ได้แปลว่ามีสิทธิ์ การแตะระบบจริงต้องขอสิทธิ์ชั่วคราวและมีคนอนุมัติทุกครั้ง แล้ววัดผลด้วย MTTR ต้นทุนต่อเรื่อง และความครบของหลักฐาน

### ทำพรุ่งนี้
เลือก agent หนึ่งตัวที่แตะระบบจริงอยู่แล้ว เขียนตารางสองคอลัมน์: มันมีตัวตนอะไร · มันมีสิทธิ์อะไรที่ไม่มีวันหมดอายุ แถวในคอลัมน์ที่สองคือสิ่งที่ต้องเปลี่ยนเป็นสิทธิ์ชั่วคราวก่อน

## เจาะลึก

### ภาพทั้งเจ็ดส่วน
| ส่วน | เนื้อหา |
|---|---|
| 01 ปัญหาการขยาย | full-mesh 100 agent = 4,950 เส้น vs ชั้นสื่อสารกลาง 100 จุด (ตัวเลขประกอบ) |
| 02 สถาปัตยกรรมอ้างอิง | ชั้น business domain (CloudOps, ITSM, FinOps, Security) → ecosystem control plane (workspace lifecycle, agent discovery, task routing, policy enforcement, budget controls, revocation) → agent workspaces (A: incident investigation, B: change management; agent SRE/network/app/security แต่ละตัวมี harness = skills, tools, memory; มีขอบเขตแยกกัน) → shared communication layer (A2A, MCP, event bus) |
| 03 บริการพื้นฐานหกตัว | registry · identity (เช่น SPIFFE ID) · trust authority · messaging · records · knowledge fabric |
| 04 วงความไว้ใจ | authenticate → discover → delegate → authorize → execute → revoke |
| 05 ฉาก CloudOps | alert → สร้าง workspace → วินิจฉัยขนาน → รวมหลักฐาน → คนอนุมัติ → รัน runbook → ตรวจ SLO → ปิด ITSM ticket · ทางแยก retry / escalate / compensate |
| 06 stack ตัวอย่าง (ไม่บังคับ) | Kubernetes · Google ADK · Temporal · Kafka · SPIFFE · OPA · OpenTelemetry · ServiceNow |
| 07 ความมั่นใจในการปฏิบัติ | บันทึกต่อการรัน: trace ID, workspace ID, agent ID, grant ID, policy version, outcome evidence · KPI: MTTR, task success, cost per outcome, policy violations, audit completeness |

### ต้นฉบับพูด vs เราตีความ
- **ต้นฉบับ:** อนาคตของ AI องค์กรไม่ใช่แค่ agent ที่อิสระขึ้น แต่คือการทำงานร่วมกันที่มีการกำกับ ข้าม agent ที่ต่างทีมดูแล
- **ต้นฉบับ:** หัวข้อปิดภาพ "Govern the ecosystem, not just the agent."
- **(ความเห็น):** แนวคิดนี้เหมาะกับองค์กรที่มี agent หลายทีมแล้ว องค์กรไทยส่วนใหญ่ยังมี agent ไม่กี่ตัว ควรเริ่มจากข้อ "ตัวตนไม่ใช่อำนาจ" และบันทึกหลักฐานต่อการรันก่อน ส่วน workspace และ control plane ค่อยตามมาเมื่อจำนวน agent โต
- **(ความเห็น):** ในธนาคารไทย ขั้นคนอนุมัติและบันทึกหลักฐานตรงกับสิ่งที่ฝ่าย IT risk และผู้ตรวจสอบถามอยู่แล้ว จึงเป็นจุดที่ขายแนวคิดนี้ได้ง่ายที่สุด

### มุมวิพากษ์
- ตัวเลข 4,950 vs 100 เป็นภาพประกอบ ในความจริงองค์กรไม่ได้ต่อ agent ทุกคู่ และโพสต์เองก็ยอมรับว่าความซับซ้อนของการประสานงานไม่ได้ลดลง
- stack ในข้อ 06 เป็นตัวอย่างเท่านั้น (ภาพเขียนว่า illustrative, not prescriptive) หลายตัวหนักเกินไปสำหรับทีมเล็ก
- ภาพไม่ได้บอกว่าใครเป็นเจ้าของ control plane ระหว่างทีม platform, security และเจ้าของ agent ซึ่งเป็นคำถามแรกที่จะเกิดในองค์กรจริง
- ผู้เขียนโพสต์ไม่ปรากฏในข้อความที่ได้มา และค้นไม่พบงานของ Eric Broda ที่ภาพอ้างถึง จึงอ้างอิงในฐานะ "ได้แรงบันดาลใจจาก" ตามที่ภาพเขียนเท่านั้น

### นำไปใช้
- **หัวหน้า SRE / IT operations** · ตัดสินว่า action ไหนต้องมีคนอนุมัติ · วัด MTTR ก่อนและหลังใช้ agent (ต้องวัดก่อน)
- **ฝ่าย security / IAM** · ตัดสินอายุและขอบเขตของสิทธิ์ที่ออกให้ agent · วัดจำนวนสิทธิ์ถาวรที่ agent ถืออยู่ (ต้องวัดก่อน)
- **ผู้ตรวจสอบ / IT risk** · ตัดสินว่าบันทึกหกช่องต่อการรันครบพอสำหรับการตรวจหรือไม่ · วัด audit completeness (% การรันที่มีหลักฐานครบ)

### คนฟังอาจถาม
1. workspace ต่างจาก multi-agent framework อย่างไร → framework ช่วยสร้าง agent ส่วน workspace คือพื้นที่ทำงานร่วมที่มีขอบเขต สิทธิ์ และหลักฐาน ข้าม agent ที่ต่างทีมดูแล
2. ต้องใช้ stack ทั้งแปดตัวไหม → ไม่ต้อง ภาพระบุว่าเป็นตัวอย่าง สิ่งที่ต้องมีคือหน้าที่ของบริการหกตัว
3. A2A กับ MCP ต่างกันไหม → A2A ให้ agent คุยกับ agent ส่วน MCP ให้ agent เข้าถึงเครื่องมือและข้อมูล ใช้คู่กันได้

## อภิธานศัพท์
| คำ | ความหมาย |
|---|---|
| Agent workspace | พื้นที่แยกเฉพาะงานที่ agent หลายตัวเข้ามาค้นหาความสามารถ แลกบริบท ส่งงานต่อ และทิ้งหลักฐานที่ตรวจสอบได้ |
| Ecosystem control plane | ชั้นที่คุม agent ทั้งระบบนิเวศ: วงจรชีวิต workspace การค้นหา agent การส่งงาน นโยบาย งบ และการถอนสิทธิ์ |
| Trust authority | บริการที่ออกสิทธิ์ชั่วคราวเฉพาะงาน (ทำอะไร ที่ไหน นานเท่าไร) ให้ agent แยกจากตัวตนของ agent |
| Knowledge fabric | ชั้นความรู้ร่วมขององค์กร: ontology นโยบาย ขั้นตอน และบริบทการปฏิบัติงาน ที่ agent ทุกตัวอ่านได้ |
| Compensation (workflow) | การทำงานย้อนกลับเพื่อยกเลิกผลของขั้นที่ทำไปแล้วเมื่อขั้นถัดไปล้มเหลว เช่น rollback |
- ดู [[glossary#A2A (Agent2Agent)]] · [[glossary#Agent identity]] · [[glossary#Agent control plane]]

## ทบทวนความจำ
1. agent 100 ตัวต่อกันทุกคู่ได้กี่เส้น คิดอย่างไร → 4,950 เส้น จาก n(n−1)/2 = 100 × 99 ÷ 2
2. "identity is not authority" หมายความว่าอะไร → agent มีตัวตนถาวรได้ แต่สิทธิ์ทำงานเสี่ยงต้องชั่วคราว แคบ และอนุมัติแยก
3. บริการพื้นฐานหกตัวคืออะไร → registry · identity · trust authority · messaging · records · knowledge fabric
4. วงความไว้ใจมีกี่ขั้น ขั้นสุดท้ายคืออะไร → หกขั้น จบที่ revoke (ถอนสิทธิ์)
5. ถ้า remediation ล้มเหลว ภาพให้ทำอะไรได้บ้าง → retry, escalate ให้คน หรือ compensate (เช่น rollback)

## เชื่อมโยง
- [[2026-12-13-agent-control-plane-seven-capabilities]] — control plane เจ็ดความสามารถ
- [[2026-12-13-nine-agentic-concepts-leaders]] — harness, MCP, A2A ในภาษาผู้นำ
- [[2026-12-03-shared-enterprise-ontology-agents]] — protocol เชื่อม agent แต่ ontology ทำให้เข้าใจตรงกัน (ตรงกับ knowledge fabric)
- [[2026-11-30-ai-governance-vs-ai-control-plane]] — governance กำหนด control plane บังคับใช้
- [[2026-12-14-enterprise-semantic-architecture]] — ชั้นความหมายขององค์กรที่ knowledge fabric ต้องอ่าน
- [[2026-12-14-rip-saas-agentic-as-a-service]] — วัดผล agent ด้วย cost per outcome และหลักฐานครบ
- [[2026-12-14-ai-pilot-vs-actual-implementation]] — เมื่อมี agent หลายตัวข้ามทีม
- [[2026-12-15-gartner-application-centric-agentic-crm]] — มุมตรงข้าม: ชั้นกลางสำหรับ agent จำนวนมากข้ามแอป

## ภาคผนวก
### ตรวจข้อเท็จจริง
| ข้อความ | สถานะ | แหล่ง |
|---|---|---|
| 100 agent แบบ full-mesh = 4,950 เส้น | ✅ เลขคณิตถูก: 100 × 99 ÷ 2 = 4,950 | คำนวณเอง |
| A2A เป็นโปรโตคอล agent-to-agent ที่ Google เปิดตัว แล้วย้ายไป Linux Foundation และใช้คู่กับ MCP | ✅ ยืนยัน: Linux Foundation เปิดโครงการ A2A มิ.ย. 2025 | [Linux Foundation](https://linuxfoundation.org/press/linux-foundation-launches-the-agent2agent-protocol-project-to-enable-secure-intelligent-communication-between-ai-agents) · [Google Developers Blog](https://developers.googleblog.com/en/google-cloud-donates-a2a-to-linux-foundation/) |
| SPIFFE (ตัวตน workload) และ OPA (policy-as-code) เป็นโครงการที่ใช้จริงในองค์กร | ✅ ยืนยัน: ทั้งคู่เป็นโครงการ CNCF ระดับ graduated (OPA ก.พ. 2021, SPIFFE/SPIRE ก.ย. 2022) | [CNCF OPA](https://cncf.io/announcements/2021/02/04/cloud-native-computing-foundation-announces-open-policy-agent-graduation/) · [CNCF SPIFFE/SPIRE](https://www.cncf.io/announcements/2022/09/20/spiffe-and-spire-projects-graduate-from-cloud-native-computing-foundation-incubator) |
| แนวคิดมาจากงาน Agent Workspace / Agent Ecosystem Harness ของ Eric Broda | ⚠️ ยังไม่ได้ตรวจ: ค้นแล้วไม่พบงานต้นทาง | — |

## ถ้อยคำจากต้นฉบับ
- ชื่อภาพ: "ENTERPRISE AGENT WORKSPACES" · ซับ: "Secure collaboration, shared context and governed execution at scale"
- 01 SCALING CHALLENGE: "As agent count grows, point-to-point connections don't scale." · "A full-mesh creates O(n²) links, adding complexity, cost and risk." · "Use agent workspaces with a shared communication layer to scale securely and with governance." · Full-mesh (not practical at scale) 100 agents · 4,950 potential full-mesh links · Workspace (shared-layer) model · 100 illustrative shared-layer attachments
- 02 LAYERED REFERENCE ARCHITECTURE: Business Domains (use cases): CloudOps · ITSM · FinOps · Security / Ecosystem Control Plane (governance & coordination): Workspace Lifecycle · Agent Discovery · Task Routing · Policy Enforcement · Budget Controls · Revocation / Agent Workspaces (isolated, task-focused execution): Workspace A: Incident Investigation · Workspace B: Change Management · SRE / Network / App / Security Agent · Harness: Skills, Tools, Memory · Workspace boundary (isolated) / Shared Communication Layer (interoperability & integration): A2A (Agent-to-Agent) · MCP (Model Context Protocol) · Event Bus
- 03 SIX FOUNDATIONAL SERVICES (ENTERPRISE-GRADE BUILDING BLOCKS): Registry · Identity · Trust Authority · Messaging · Records · Knowledge Fabric
- 04 AGENT TRUST LIFECYCLE (GOVERNED, LEAST-PRIVILEGE EXECUTION): Authenticate → Discover → Delegate → Authorize → Execute → Revoke · Short-lived credentials · Least privilege · Human approval · Policy checks
- 05 CLOUDOPS INCIDENT SCENARIO (END-TO-END WORKFLOW): Alert · Create Workspace · Parallel Diagnosis · Correlate Evidence · Approve Change · Execute Runbook · Validate SLO · Close ITSM Ticket · Retry / escalate / compensate
- 06 PROPOSED IMPLEMENTATION STACK (ILLUSTRATIVE): Kubernetes · Google ADK · Temporal · Kafka · SPIFFE · OPA · OpenTelemetry · ServiceNow · "Illustrative (not prescriptive)"
- 07 OPERATIONAL ASSURANCE (VISIBILITY, GOVERNANCE AND OUTCOMES): Trace ID · Workspace ID · Agent ID · Grant ID · Policy Version · Outcome Evidence · MTTR · Task Success · Cost per Outcome · Policy Violations · Audit Completeness
- แถบปิด: "GOVERN THE ECOSYSTEM, NOT JUST THE AGENT." · footer: "Conceptual adaptation inspired by Eric Broda's Agent Workspace publications."
- ประโยคที่จำได้ (โพสต์): "identity is not authority."
