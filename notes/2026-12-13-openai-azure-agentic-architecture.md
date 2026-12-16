---
title: OpenAI GPT × Microsoft Azure — สถาปัตยกรรม agent ระดับองค์กร: AI คิด ระบบธุรกิจลงมือ governance ขีดเส้น
source: Infographic "OpenAI GPT × Microsoft Azure — End-to-End Enterprise Agentic AI Architecture" + LinkedIn post — ผู้เขียนไม่ระบุในภาพ ("Independent enterprise reference architecture") (แนบโดยผู้ใช้)
source_date: unknown
captured: 2026-12-13
type: infographic
tags: [#agentic-AI, #enterprise-architecture, #microsoft, #openai]
related: [[2026-12-13-anatomy-of-an-ai-agent-ten-parts]], [[2026-12-13-ai-governance-four-layers]], [[2026-12-13-should-this-task-be-an-ai-agent]], [[2026-12-13-eval-engineering-101]], [[2026-12-13-seven-cloud-architecture-patterns]], [[2026-12-13-agent-control-plane-seven-capabilities]], [[2026-12-13-agent-instructions-protocol-aip]], [[2026-12-14-probabilistic-ai-deterministic-world]], [[2026-12-15-gartner-application-centric-agentic-crm]]
---

# OpenAI GPT × Microsoft Azure — สถาปัตยกรรม agent ระดับองค์กร: AI คิด ระบบธุรกิจลงมือ governance ขีดเส้น

**Replica TH8 theme:** [2026-12-13-openai-azure-th8.html](../assets/2026-12-13-openai-azure-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-openai-azure-th8.html)

**Infographic:** [2026-12-13-openai-azure-infographic.html](../assets/2026-12-13-openai-azure-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-openai-azure-infographic.html)

## คำถาม
องค์กรที่ใช้ทั้ง OpenAI และ Microsoft อยู่แล้ว จะวางชิ้นส่วน agent อย่างไร เลือก managed agent หรือเขียนเอง และใครรับผิดชอบส่วนไหนเมื่อ agent ทำธุรกรรมจริง

## เข้าใจใน 2 นาที
**ฉาก (ตัวอย่างสมมติ):** ร้านเครื่องใช้ไฟฟ้าออนไลน์แห่งหนึ่งให้ agent รับเรื่องเปลี่ยนเครื่องปั่นที่ชำรุด ลูกค้าแจ้งผ่าน LINE agent ดึงข้อมูลลูกค้า คำสั่งซื้อ และนโยบายรับประกัน (บริบทองค์กร) GPT ใช้เหตุผลว่ารุ่นนี้เปลี่ยนเป็นรุ่นใหม่ได้ (ปัญญา) ตรวจสิทธิ์ว่า agent อนุมัติได้เองไม่เกิน 3,000 บาท (governance) เช็กสต็อก แล้วเรียกบริการสั่งของและปรับยอดเงินที่ทำงานแบบ deterministic (การลงมือ) สุดท้ายกระทบยอดคำสั่งซื้อ เงิน และสต็อกให้ตรงกันก่อนแจ้งลูกค้า ถ้าระบบชำระเงินตอบช้าจนไม่รู้ว่าปรับยอดสำเร็จหรือยัง agent ต้องตรวจสถานะก่อนลองใหม่ ไม่ใช่กดซ้ำจนลูกค้าได้เงินคืนสองครั้ง

**แก่น:** ผู้เขียนแบ่งสถาปัตยกรรมเป็นสี่เสาที่เสริมกัน ไม่ใช่ขั้นที่ต้องทำตามลำดับ: OpenAI GPT (ปัญญา: ใช้เหตุผล วางแผน ตัดสิน) · Microsoft IQ (บริบทองค์กร: ความรู้และข้อมูล) · Microsoft Foundry (การลงมือ: สร้าง ปล่อย และดูแล agent) · Microsoft Agent 365 (governance: มองเห็น agent ความเสี่ยง และการกำกับ) แล้วชี้ว่ามีความรับผิดชอบสามแบบที่ต้องแยกกัน: AI หาว่าควรทำอะไร · บริการธุรกิจแบบ deterministic รักษาความถูกต้องของธุรกรรม · governance กำหนดขอบเขตที่ agent ทำเองได้

### 3 เรื่องที่ต้องจำ
1. **เลือกวิธีสร้างจากงาน ไม่ใช่จากค่าย** — สี่ทางเลือก: OpenAI-managed (Agents API) · Azure-managed (Foundry Agent Service) · developer-controlled (Microsoft Agent Framework / OpenAI Agents SDK บน AKS หรือ Container Apps) · low-code (Copilot Studio / Workspace Agents) เลือกหรือผสมตามงาน ในฉาก: ฝ่ายบริการลูกค้าสร้าง flow ง่ายใน low-code ส่วนการปรับยอดเงินให้ทีมพัฒนาเขียนเองเพื่อคุมได้เต็มที่
2. **แปดโดเมนจากหน้าจอถึงคลาวด์** — ประสบการณ์และแอปธุรกิจ · แพลตฟอร์ม agent · agent engineering และ runtime · โมเดลและ inference · บริบท ความรู้ และ memory · tool และการเชื่อมต่อ (MCP, A2A, API) · ระบบธุรกิจและ systems of record · ฐานคลาวด์ ข้อมูล และ AI ครอบด้วยแปดตัวควบคุมข้ามชั้น: agent governance · identity · security · safety · human oversight · reliability · evaluation · operational excellence ในฉาก: การปรับยอดเงินอยู่ในโดเมน 7 ซึ่งต้องมี business rule และ transaction integrity
3. **AI เสนอ ระบบธุรกิจทำ governance ขีดเส้น และต้องรับมือข้อยกเว้น** — ตัวอย่างแปดขั้น: รับคำขอ → ดึงข้อมูลลูกค้า คำสั่งซื้อ นโยบาย → ตัดสินสิทธิ์ → อนุญาตการกระทำ → เช็กสต็อก → สั่งของและปรับยอด → กระทบยอด → ยืนยันและแจ้ง การจัดการข้อยกเว้น: reconcile · retry อย่างปลอดภัย · compensate · escalate และตรวจสถานะก่อนลองธุรกรรมที่ไม่แน่ใจซ้ำ ในฉาก: ระบบชำระเงินตอบช้า ต้องตรวจก่อนลองใหม่

### เล่าต่อใน 1 นาที
"ภาพนี้วาง agent ระดับองค์กรด้วยชิ้นส่วน OpenAI และ Microsoft เป็นสี่เสา GPT เป็นปัญญา Microsoft IQ ให้บริบทองค์กร Foundry ใช้สร้างและรัน agent และ Agent 365 ใช้กำกับดูแล สร้างได้สี่แบบ ตั้งแต่ให้ผู้ให้บริการจัดการให้ ไปจนถึงเขียนเองหรือ low-code และไล่แปดโดเมนตั้งแต่หน้าจอถึงคลาวด์ ข้อคิดสำคัญคือแยกสามหน้าที่ AI หาว่าควรทำอะไร ระบบธุรกิจทำธุรกรรมให้ถูก governance บอกว่า agent ทำเองได้แค่ไหน ตัวอย่างคือการเปลี่ยนสินค้าชำรุด ถ้าระบบเงินตอบช้า agent ต้องตรวจสถานะก่อนลองใหม่ ไม่งั้นลูกค้าได้เงินคืนสองครั้ง"

### ทำพรุ่งนี้
เลือก agent หรือ workflow หนึ่งตัวที่เขียนข้อมูลลงระบบหลัก แล้วถามว่า "ถ้าขั้นตอนเขียนตอบช้าจนไม่รู้ผล ระบบเราจะตรวจสถานะก่อนลองใหม่ไหม"

## เจาะลึก

### ส่วนต่าง ๆ ในภาพ
| ส่วน | ในภาพ |
|---|---|
| สี่เสา | OpenAI GPT (Intelligence) · Microsoft IQ (Enterprise Context) · Microsoft Foundry (Execution) · Microsoft Agent 365 (Governance) · "Complementary capabilities, not sequential dependencies." |
| ทางเลือกการสร้าง | OpenAI-managed · Azure-managed · Developer-controlled · Low-code / configurable |
| แปดโดเมน | ประสบการณ์ · แพลตฟอร์ม · engineering/runtime · โมเดล · บริบท/memory · tool/interop · ระบบธุรกิจ · ฐานคลาวด์/ข้อมูล |
| ตัวอย่าง | Customer Product Replacement แปดขั้น + Conditional Exception Handling |
| ตัวควบคุมข้ามชั้น | Agent governance · Identity & access · Security & compliance · Safety & policy · Human oversight · Reliability · Evaluation & observability · Operational excellence |
| KPI | task success · productivity · operational efficiency · customer experience · economics · risk & compliance ("Measurement categories — not performance claims") |

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| Deterministic business services enforce transaction integrity | ตรงกับหลัก "LLM เสนอ engine ตัดสิน" ห้ามให้ model เขียนลงระบบเงินโดยตรง (อนุมาน) |
| Distinct platforms with overlapping capabilities | OpenAI Frontier กับ Microsoft Foundry ทำงานซ้อนกันหลายส่วน ต้องตัดสินว่าใครเป็นแหล่งหลักของแต่ละหน้าที่ (ความเห็น) |
| Measurement categories — not performance claims | ผู้เขียนระวังไม่อ้างตัวเลขผลลัพธ์ เป็นข้อดี |

### มุมวิพากษ์
- เป็นแผนที่ของสองผู้ให้บริการ ชื่อผลิตภัณฑ์จำนวนมากเป็น preview และเปลี่ยนชื่อบ่อย ควรตรวจสถานะก่อนใช้ตัดสินจัดซื้อ
- ชื่อ model ในภาพ (เช่น GPT-6.2 Astra, GPT-6.2 Sol, GPT-6.1 Terra, GPT-6 Luna) ไม่ได้ตรวจในรอบนี้
- องค์กรไทยหลายแห่งใช้ผู้ให้บริการหลายราย การผูกกับสองค่ายเพิ่มต้นทุนการย้ายในอนาคต (ความเห็น)
- ข้อดี: มีตัวอย่างธุรกรรมจริงครบวง และเน้นการรับมือข้อยกเว้นซึ่งภาพสถาปัตยกรรมส่วนใหญ่ข้ามไป

### นำไปใช้
- **Enterprise architect** · ตัดสินว่าแต่ละหน้าที่ใช้แพลตฟอร์มไหนเป็นหลัก · วัดจำนวน agent ที่ลงทะเบียนเทียบกับที่ใช้งานจริง (ต้องวัดก่อน)
- **เจ้าของระบบธุรกิจ (คำสั่งซื้อ การเงิน)** · ตัดสินว่า agent เรียกบริการไหนได้และวงเงินเท่าไร · วัดจำนวนธุรกรรมที่ต้องกระทบยอดด้วยมือ
- **ทีม AgentOps** · ตัดสินกฎ retry และ escalate · วัดต้นทุนต่อผลลัพธ์ที่ยืนยันแล้ว

### คนฟังอาจถาม
1. Microsoft IQ คืออะไร → ชั้นบริบทองค์กรที่รวม Work IQ, Fabric IQ, Foundry IQ (และต่อมา Web IQ) ให้ agent เข้าใจข้อมูลและงานขององค์กร
2. Agent 365 ทำอะไร → control plane สำหรับลงทะเบียน เฝ้าดู และรักษาความปลอดภัยของ agent ทั้งที่สร้างใน Foundry, Copilot Studio หรือจากภายนอก
3. ควรเลือก managed หรือเขียนเอง → managed เร็วและดูแลน้อย เขียนเองคุมได้มากกว่า เหมาะกับงานที่เขียนธุรกรรมสำคัญ (ความเห็น)

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Agent control plane | ชั้นกลางที่ลงทะเบียน เฝ้าดู และคุมสิทธิ์ agent ทั้งองค์กร | ทะเบียนและหอบังคับการของ agent | รู้ว่ามี agent อะไรบ้าง ใครเป็นเจ้าของ | Microsoft Agent 365 | ลงทะเบียนแต่ไม่มีใครดูแล |
| Developer-controlled agent | agent ที่ทีมพัฒนาเขียน orchestration เองด้วย SDK หรือ framework | สร้างเองทุกชิ้น | คุมได้เต็มที่ แต่ต้องดูแลเอง | Agent Framework บน AKS | เลือกเพราะอยากคุม แต่ไม่มีทีมดูแล |
| Conditional exception handling | กติการับมือเมื่อธุรกรรมไม่เป็นไปตามแผน: reconcile, retry อย่างปลอดภัย, compensate, escalate | แผนสำรองเมื่อมีปัญหา | กันความเสียหายจากการลองซ้ำ | ตรวจสถานะการปรับยอดก่อนลองใหม่ | retry อัตโนมัติจนจ่ายเงินซ้ำ |
| Transaction integrity | ธุรกรรมสำเร็จครบหรือไม่เกิดเลย และสอดคล้องข้ามระบบ | ไม่มีครึ่ง ๆ กลาง ๆ | ยอดเงิน สต็อก คำสั่งซื้อตรงกัน | สั่งของ + ปรับยอดพร้อมกัน | ปล่อยให้ LLM เรียกหลายระบบโดยไม่มี saga |

[[glossary#MCP (Model Context Protocol)]] · [[glossary#A2A (Agent2Agent)]] · [[glossary#Saga / Compensating transaction]] · [[glossary#Idempotency]]

## ทบทวนความจำ
1. สี่เสาในภาพมีอะไร → OpenAI GPT (ปัญญา) · Microsoft IQ (บริบท) · Microsoft Foundry (การลงมือ) · Microsoft Agent 365 (governance)
2. ทางเลือกการสร้างสี่แบบ → OpenAI-managed · Azure-managed · developer-controlled · low-code
3. ความรับผิดชอบสามแบบที่ผู้เขียนแยก → AI หาการกระทำ · บริการ deterministic รักษาธุรกรรม · governance ขีดขอบเขต
4. การรับมือข้อยกเว้นมีอะไร → reconcile · retry อย่างปลอดภัย · compensate · escalate · ตรวจสถานะก่อนลองซ้ำ
5. KPI หกหมวด → task success · productivity · efficiency · customer experience · economics · risk & compliance

## เชื่อมโยง
- [[2026-12-13-anatomy-of-an-ai-agent-ten-parts]] — สิบส่วนของ agent
- [[2026-12-13-ai-governance-four-layers]] — governance สี่ชั้น
- [[2026-12-13-should-this-task-be-an-ai-agent]] — งานนี้ควรเป็น agent ไหม
- [[2026-12-13-eval-engineering-101]] — eval ในตัวควบคุม evaluation
- [[2026-12-13-seven-cloud-architecture-patterns]] — saga และ idempotency ในธุรกรรมของ agent
- [[2026-12-13-agent-control-plane-seven-capabilities]] — control plane ในสถาปัตยกรรมจริง
- [[2026-12-13-agent-instructions-protocol-aip]] — สถาปัตยกรรม agent จริง
- [[2026-12-14-probabilistic-ai-deterministic-world]] — สถาปัตยกรรม agent ระดับองค์กร
- [[2026-12-15-gartner-application-centric-agentic-crm]] — AI เสนอ บริการ deterministic ทำธุรกรรม คล้าย Core CRM กับ framework

## ภาคผนวก
### โครงสร้างภาพ
พื้นขาว ซ้ายบนโลโก้สองบริษัท (ไม่ทำซ้ำ) · หัว "OpenAI GPT × Microsoft Azure / End-to-End Enterprise Agentic AI Architecture" · แถวเสาห้ากล่อง (กล่องแรกน้ำเงินเข้ม Architectural Pillars, ตามด้วยเขียว ฟ้า ฟ้า ม่วง) · สามคอลัมน์: ซ้าย Implementation Alternatives (สี่การ์ดเขียวอ่อน) · กลาง 8 Domains (แถวตัวเลขวงกลมน้ำเงิน) · ขวา Business Execution Example (แปดขั้น + กล่องชมพู exception) · แถบน้ำเงิน Cross-Cutting Controls แปดช่อง · แถบเขียว Verified Business Outcomes & KPIs หกช่อง · footnote เรื่อง preview

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง |
|---|---|---|
| Agent 365 (control plane ของ agent) และ Work IQ, Fabric IQ, Foundry IQ เปิดตัวที่ Ignite 2025 | ✅ ยืนยัน | [Microsoft Blog (พ.ย. 2025)](https://blogs.microsoft.com/blog/2025/11/18/from-idea-to-deployment-the-complete-lifecycle-of-ai-on-display-at-ignite-2025/) · [Microsoft News HK](https://news.microsoft.com/en-hk/2025/11/19/microsoft-ignite-2025-empowering-the-frontier-firm-with-ai-agents-and-copilot/) |
| Microsoft IQ เป็นชื่อรวมของ Work/Fabric/Foundry/Web IQ | ✅ ยืนยันจากรายงานเดียว | [Constellation Research (Ignite 2026)](https://www.constellationr.com/insights/news/ignite-2026-microsoft-makes-case-be-your-work-operating-system-intelligence-layer) |
| Microsoft Agent Framework (ผู้สืบต่อ Semantic Kernel และ AutoGen) GA 1.0 เม.ย. 2026 | ✅ ยืนยัน (วันที่แหล่งต่างกัน 2–22 เม.ย.) | [Tech Community](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/the-future-of-agentic-ai-inside-microsoft-agent-framework-1-0/4510698) · [Azure Blog](https://azure.microsoft.com/en-us/blog/introducing-microsoft-agent-framework/) · [InfoQ](https://infoq.com/news/2026/08/agent-framework-harness-ga) |
| ชื่อ model GPT-6.2 Astra / Sol, GPT-6.1 Terra, GPT-6 Luna | ⚠️ ไม่ได้ตรวจในรอบนี้ | — |

## ถ้อยคำจากต้นฉบับ
- หัว: "OpenAI GPT × Microsoft Azure" · "End-to-End Enterprise Agentic AI Architecture" · "Intelligence · Enterprise Context · Execution · Governance"
- Architectural Pillars: "Complementary capabilities, not sequential dependencies." · OpenAI GPT — Intelligence (Reasoning, planning and decisions) · Microsoft IQ — Enterprise Context (Organizational knowledge and data) · Microsoft Foundry — Execution (Build, deploy and operate agents) · Microsoft Agent 365 — Governance (Agent visibility, risk and oversight)
- Implementation Alternatives: 1 OpenAI-Managed (OpenAI Agents API (Beta) · Codex Harness · GPT · Hosted or connected sandbox · Managed programmable agents) · 2 Azure-Managed (Foundry Agent Service (Core GA) · Prompt agents · Managed harness · Foundry Models · Azure-native managed agents) · 3 Developer-Controlled (Microsoft Agent Framework / OpenAI Agents SDK · Foundry Hosted Agents · AKS · Container Apps · Custom orchestration and control) · 4 Low-Code / Configurable (Copilot Studio / Workspace Agents · Business workflows · Approved connectors · Business-led development) · "Select or combine based on workload requirements."
- 8 Domains: 1 Agentic Experiences & Business Applications (ChatGPT Enterprise · ChatGPT Work · Workspace Agents · Codex · Microsoft 365 Copilot · Copilot Studio · Dynamics 365 Agents · GitHub Copilot · Web · Mobile · Voice · Contact Center · APIs) · 2 Enterprise AI & Agent Platforms (OpenAI Frontier — Business Context · Execution · Evaluation · Governance · Microsoft Foundry — Foundry Models · Foundry Agent Service · Control Plane · Distinct platforms with overlapping capabilities) · 3 Agent Engineering, Orchestration & Runtime (OpenAI Responses API · Agents API (Beta) · OpenAI Agents SDK · Microsoft Agent Framework · Durable Task · Microsoft Copilot Harness (Preview) · Planning · Multi-Agent Orchestration · Graph Workflows · Sessions · Sandboxes · Checkpoints) · 4 Foundation Intelligence & Model Inference (GPT-6.2 Astra · GPT-6.2 Sol · GPT-6.1 Terra · GPT-6 Luna · OpenAI API · Azure OpenAI · Foundry Models / Model Router · Multimodal · Voice · Image · Embeddings · Microsoft AI / Partner / Open-weight Models) · 5 Enterprise Context, Knowledge & Memory (Microsoft IQ: Work IQ* · Fabric IQ* · Foundry IQ† · Web IQ · Frontier Business Context · Azure AI Search · File Search & Vector Stores · Context Engineering · RAG / GraphRAG · Agent Skills · Short- & Long-Term Memory · Foundry Memory (Preview)) · 6 Tools, Integration & Interoperability (Function Calling · Foundry Tools & Toolboxes · Computer Use · Code Execution · MCP · A2A · Open Responses · OpenAPI · APIs & Connectors · Azure API Management · Microsoft Graph · Azure Functions · Azure Logic Apps · Azure Service Bus · Azure Event Grid · Power Automate) · 7 Enterprise Business Execution & Systems of Record (CRM / Service (Dynamics 365, Salesforce) · Commerce / CX (Adobe, OMS) · ERP (SAP, Oracle) · HR (Workday) · IT Operations (ServiceNow) · Finance / Payments · Supply Chain / Inventory / Fulfillment · Deterministic Business Rules · Authorized Actions · Transaction Integrity) · 8 Cloud, Data & AI Engineering Foundation (Microsoft Fabric / OneLake · Azure Databricks · Azure Cosmos DB / SQL · Azure Machine Learning · AKS · Azure Container Apps · Azure Storage · Model Training & Customization · Compute · Networking · CI/CD · MLOps)
- Business Execution Example — Customer Product Replacement ("Illustrative end-to-end enterprise workflow"): 1 Receive replacement request (Web, voice or Copilot) · 2 Retrieve customer, order & policy (Microsoft IQ / enterprise retrieval) · 3 Determine eligible replacement (GPT reasoning and business rules) · 4 Authorize proposed action (Entra, policies and required approvals) · 5 Check replacement inventory (Enterprise tools and APIs) · 6 Execute order & payment adjustment (Durable workflows and business services) · 7 Reconcile transaction state (Verify order, payment and inventory) · 8 Confirm replacement and delivery (Verify outcome and notify customer) · Conditional Exception Handling: "Reconcile · Retry safely · Compensate · Escalate" · "Verify state before retrying uncertain transactions."
- Cross-Cutting Controls: Agent Governance (Microsoft Agent 365 · Agent Registry) · Identity & Access (Microsoft Entra Agent ID · Least Privilege) · Security & Compliance (Defender · Purview · Sentinel · Data Protection) · Safety & Policy (Guardrails · Authorization) · Human Oversight (Approvals · Intervention · Escalation) · Reliability (Durable State · Idempotency · Reconciliation) · Evaluation & Observability (Foundry Evaluations · Promptfoo · OpenTelemetry) · Operational Excellence (Foundry Insights · Azure Monitor · AgentOps · FinOps)
- Verified Business Outcomes & Measurable KPIs ("Measurement categories — not performance claims"): Task Success (Verified completion rate) · Productivity (Tasks completed per hour) · Operational Efficiency (End-to-end cycle time) · Customer Experience (CSAT / NPS) · Economics (Cost per verified outcome) · Risk & Compliance (Policy violation rate)
- Footnote: "* Work IQ / Fabric IQ in Foundry: preview. † Foundry IQ: API GA; portal preview. Availability may vary. Independent enterprise reference architecture."
- คำพูดเด่นจากโพสต์: "Deterministic business services enforce transaction integrity."
