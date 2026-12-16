---
title: Why AI Agents Need a Shared Enterprise Ontology — protocol เชื่อม agent แต่ ontology ทำให้เข้าใจตรงกัน
source: "Why AI Agents Need a Shared Enterprise Ontology" (ภาพ + โพสต์ LinkedIn) — Josephine Joyce, Ph.D. และ Prashanth Bhat — ลิงก์ไม่ระบุ
source_date: unknown
captured: 2026-12-03
type: infographic
tags: [#ontology, #agentic-AI, #multi-agent, #A2A, #MCP, #semantic-layer]
related: [[2026-12-03-ontology-connective-tissue-agentic-ai]], [[2026-12-03-ai-native-enterprise-h2l-ontology]], [[2026-12-01-semantic-model-ontology-knowledge-graph]], [[2026-11-30-ontology-driven-ai-reference-architecture]], [[2026-11-24-ontology-taxonomy-knowledge-graph-semantic-layer]], [[2026-11-12-context-ontology-semantic-layer]], [[2026-12-03-agent-policy-decision-point]], [[2026-12-03-ai-agent-security-control-map]], [[2026-12-03-ontology-knowledge-layer-answer-path]], [[2026-12-04-ai-enabled-ea-practice]], [[2026-12-04-agent-wrong-answers-three-context-gaps]], [[2026-12-08-own-your-ontology]], [[2026-12-13-nine-agentic-concepts-leaders]], [[2026-12-14-enterprise-agent-workspaces]], [[2026-12-16-enterprise-context-architecture-buy-vs-own]], [[2026-12-16-fractal-business-ontology-okr-to-operations]]
---

# Why AI Agents Need a Shared Enterprise Ontology — protocol เชื่อม agent แต่ ontology ทำให้เข้าใจตรงกัน

**Infographic:** [shared-enterprise-ontology-infographic.html](../assets/shared-enterprise-ontology-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/shared-enterprise-ontology-infographic.html)

**Replica:** [shared-enterprise-ontology-replica.html](../assets/shared-enterprise-ontology-replica.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/shared-enterprise-ontology-replica.html)

> **คำถามที่เรื่องนี้ตอบ:** agent หลายตัวคุยกันได้แล้วผ่าน MCP และ A2A ทำไมงานข้ามฝ่ายยังออกมาผิด และต้องเพิ่มอะไร

## เข้าใจใน 2 นาที
ร้านค้าออนไลน์แห่งหนึ่งมี agent สามตัว ตัวหนึ่งดูแลคำสั่งซื้อ ตัวหนึ่งคืนเงิน อีกตัวตอบลูกค้า วันหนึ่งลูกค้าขอคืนเงินค่าหูฟัง agent ตอบลูกค้าส่งงานต่อให้ agent คืนเงินได้ทันที เพราะเชื่อมกันด้วย protocol แล้ว แต่คำว่า "ลูกค้า" ของฝ่ายขายคือรายชื่อใน CRM ของฝ่ายการเงินคือบัญชีเรียกเก็บเงิน ของฝ่ายบริการคือคนที่ถือสมาชิก ส่วนฝ่าย compliance มองเป็นนิติบุคคล agent คืนเงินจึงหาบัญชีไม่เจอ หรือคืนเข้าบัญชีผิด (ตัวอย่างสมมติ)

แก่นของเรื่องคือ protocol ทำให้ agent ส่งข้อความถึงกันได้ แต่ไม่ได้ทำให้เข้าใจคำเดียวกันตรงกัน สิ่งที่ทำให้ตรงกันคือ shared enterprise ontology (แผนที่ความหมายกลางขององค์กร) ที่บอกว่ามีอะไรบ้างในธุรกิจ แต่ละอย่างเกี่ยวกันอย่างไร agent ตัวไหนทำอะไรได้ และอยู่ใต้กติกาใด เหมือนโทรศัพท์ที่ต่อสายได้ทุกเบอร์ แต่ถ้าสองฝั่งพูดคนละภาษา ต่อสายได้ก็ยังคุยไม่รู้เรื่อง

### 3 เรื่องที่ต้องจำ
1. **ต่อสายได้ ไม่ได้แปลว่าเข้าใจตรงกัน** — MCP ต่อ agent กับเครื่องมือ A2A ต่อ agent กับ agent แต่ทั้งสองไม่ได้นิยามว่า "ลูกค้า" หรือ "คืนเงิน" คืออะไร · ในฉากของเรา: ส่งงานคืนเงินถึงกันได้ แต่ส่งรหัสลูกค้าคนละแบบ
2. **ให้ agent หากันจากความหมาย ไม่ใช่จากชื่อ** — ontology ผูก agent → ความสามารถ (capability) → สิ่งในธุรกิจที่มันแตะ → นโยบายและข้อจำกัด คำขอจึงเดินเป็นเส้นทาง: คำขอ → เจตนา → ความสามารถ → agent ที่มีสิทธิ์ → ตรวจนโยบาย → เลือก → ลงมือ · ในฉากของเรา: คำขอคืนเงินหาเจอ RefundAgent เพราะมันมีความสามารถ ProcessRefund ที่ใช้กับ Refund และ Payment และต้องผ่านกติกาอนุมัติก่อน
3. **ความหมายต้องมีเจ้าของและมีเวอร์ชัน** — แต่ละฝ่ายดูแล ontology ของตัวเองแล้วโยงเข้าแกนกลาง มีการกำกับกลาง มีเวอร์ชัน ประเมินผลกระทบ และทดสอบว่าการแก้ความหมายไม่ทำให้ agent พัง เริ่มเล็กจากสิ่งสำคัญไม่กี่อย่าง · ในฉากของเรา: เริ่มที่ Customer Order Payment Refund กับ agent สามตัวและกติกาคืนเงิน

**คำช่วยจำ:** สายต่อได้ ≠ คุยรู้เรื่อง · หากันด้วยความหมาย · ความหมายมีเจ้าของ

### ระวัง
- ontology ไม่ได้แทน PDP หรือระบบสิทธิ์ มันบอกว่ากติกาไหนเกี่ยวกับงานนี้ แต่การตัดสินอนุญาตหรือไม่ ยังต้องมีจุดตัดสินจริง

### เล่าต่อใน 1 นาที
> ทุกวันนี้ agent ต่อกันได้ง่ายแล้วด้วย MCP กับ A2A แต่ต่อได้ไม่ได้แปลว่าเข้าใจกัน ลองนึกถึงร้านออนไลน์ที่มี agent คืนเงินกับ agent ตอบลูกค้า คำว่า "ลูกค้า" ของแต่ละฝ่ายหมายถึงคนละอย่าง งานจึงส่งถึงกันได้แต่คืนเงินผิดบัญชี สิ่งที่ขาดคือแผนที่ความหมายกลาง ที่บอกว่า agent ไหนทำอะไรได้ กับอะไร ใต้กติกาไหน พอมีแผนที่นี้ คำขอคืนเงินก็หา agent ที่ถูกตัวได้เอง และผ่านการตรวจกติกาก่อนลงมือ อย่าเริ่มทำทั้งองค์กร เริ่มจากสี่คำสำคัญกับ agent สามตัวก่อน

### ทำพรุ่งนี้
เลือก use case agent ที่ทำอยู่หนึ่งเรื่อง เขียนคำสำคัญ 4–5 คำที่ agent ส่งต่อกัน แล้วถามเจ้าของแต่ละฝ่ายว่าแต่ละคำหมายถึงอะไรและใช้รหัสอะไร ดูว่าตรงกันไหม

---

## เจาะลึก
### โครงของต้นฉบับ
ภาพเป็นกราฟ 9 ชนิดของสิ่ง (node) กับความสัมพันธ์ระหว่างกัน

| ความสัมพันธ์ | จาก → ถึง | ความหมาย |
|---|---|---|
| hasCapability | Agent → Capability | agent ทำงานนี้ได้ |
| authorizedFor | Agent → Domain | agent มีสิทธิ์ในโดเมนนี้ |
| belongsTo | Agent → Organization/Team | agent สังกัดทีมนี้ |
| appliesTo | Capability → Business Entity | งานนี้แตะสิ่งนี้ในธุรกิจ |
| governedBy | Capability → Policy | งานนี้อยู่ใต้นโยบายนี้ |
| uses | Capability → Tool/Service | งานนี้เรียกเครื่องมือนี้ |
| relatedTo | Data → Business Entity | ข้อมูลนี้เป็นของสิ่งนี้ |
| operatesIn | Domain → Constraint | โดเมนนี้มีข้อจำกัดนี้ |
| hasDataSensitivity | Data → Constraint | ข้อมูลนี้มีระดับความลับนี้ |

กล่อง legend ด้านล่างมี 10 ความสัมพันธ์ ตัวที่ 10 คือ `enforces` (บังคับใช้ข้อจำกัดนโยบายตอนทำงาน) แต่ในกราฟไม่มีเส้นไหนติดป้ายนี้ **(อนุมาน: น่าจะหมายถึง Policy → Constraint)**

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| Protocols connect AI agents. A shared enterprise ontology aligns them. | MCP/A2A แก้เรื่องการส่ง ontology แก้เรื่องความหมาย **(เรียบเรียง)** |
| semantic capability discovery | ค้นหา agent ด้วย capability กับสิ่งที่แตะ ไม่ใช่ด้วยชื่อ agent **(เรียบเรียง)** |
| Request → Intent → Capability → Eligible Agents → Policy Evaluation → Selection → Execution | ขั้น Policy Evaluation คือที่ที่ PDP เข้ามา **(ความเห็น)** |
| federated domain ontologies mapped to a common core | คล้าย data mesh: ฝ่ายเป็นเจ้าของความหมาย แกนกลางเป็นสัญญาร่วม **(ความเห็น)** |

### มุมวิพากษ์
- ต้นทุนจริงอยู่ที่การให้ฝ่ายตกลงความหมายกัน ไม่ใช่การวาดกราฟ ถ้าไม่มีคนตัดสินเมื่อสองฝ่ายนิยามขัดกัน ontology จะค้าง **(ความเห็น)**
- โพสต์ไม่ได้พูดถึงเครื่องมือหรือภาษา (OWL, RDF, property graph) จึงยังเป็นระดับแนวคิด
- "semantic regression testing" ยังไม่มีวิธีมาตรฐานที่ตกลงกันทั่วไป ต้องออกแบบชุดทดสอบเอง **(ความเห็น)**

### นำไปใช้
- **เจ้าของ use case agent + data owner ของแต่ละฝ่าย** · ตัดสินนิยามคำหลัก 4–5 คำและรหัสที่ใช้ร่วม · วัดจำนวนงานส่งต่อระหว่าง agent ที่ล้มเพราะหาข้อมูลไม่เจอหรือรหัสไม่ตรง (ต้องวัดก่อน)
- **ทีม platform agent** · ตัดสินให้การเลือก agent ใช้ทะเบียน capability แทนการเขียนชื่อ agent ตายตัวในโค้ด · วัดสัดส่วนคำขอที่ระบบเลือก agent ถูกตัวในชุดทดสอบ
- **ผู้กำกับความหมายกลาง (semantic governance)** · ตัดสินว่าการแก้นิยามใดต้องประเมินผลกระทบก่อนปล่อย · วัดจำนวนครั้งที่แก้นิยามแล้ว agent ปลายทางพัง (เป้าศูนย์)

### คนฟังอาจถาม
- **"ต่างจาก semantic layer ของ BI อย่างไร"** — semantic layer นิยามตัวเลขให้รายงาน ontology ในโพสต์นี้นิยามเพิ่มว่า agent ไหนทำอะไรได้และอยู่ใต้กติกาไหน
- **"ต้องทำทั้งองค์กรก่อนไหม"** — ไม่ ผู้เขียนให้เริ่มจากสิ่งสำคัญไม่กี่อย่าง agent ที่ใช้มัน และนโยบายที่คุม
- **"MCP กับ A2A ต่างกันอย่างไร"** — MCP ต่อ agent กับเครื่องมือและข้อมูล A2A ต่อ agent กับ agent

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Shared enterprise ontology | แบบจำลองความหมายร่วมขององค์กร: สิ่ง ความสัมพันธ์ ความสามารถ สิทธิ์ และบริบท | พจนานุกรมกลางที่ agent ทุกตัวใช้ | งานข้ามฝ่ายไม่ผิดเพราะคำเดียวกันคนละความหมาย | "Customer" โยงกับ CRM contact, billing account, subscriber | ทำเป็นเอกสารนิยามที่ไม่มีระบบไหนอ่าน |
| Capability (agent) | งานที่ agent ทำได้ ผูกกับสิ่งที่แตะและนโยบาย | ใบรับรองว่าทำงานอะไรได้ | เลือก agent จากงาน ไม่ใช่จากชื่อ | ProcessRefund ใช้กับ Refund, Payment | ตั้ง capability กว้างจนครอบทุกอย่าง |
| Semantic capability discovery | การหา agent ที่ทำงานได้จากความหมายของคำขอ | ค้นจากสิ่งที่ต้องการ ไม่ใช่ชื่อคน | เพิ่ม agent ใหม่ได้โดยไม่แก้โค้ดผู้เรียก | คำขอคืนเงินหา RefundAgent เจอเอง | ข้ามขั้นตรวจนโยบายหลังหาเจอ |
| Federated ontology | แต่ละโดเมนดูแล ontology ของตัวเองและโยงเข้าแกนกลาง | แต่ละฝ่ายดูแลพจนานุกรมของตัวเอง | ความหมายอยู่กับคนที่รู้จริง | การเงินดูแล Payment, บริการดูแล Subscriber | ไม่มีคนตัดสินเมื่อนิยามขัดกัน |
| Semantic regression testing | ทดสอบว่าการแก้นิยามไม่ทำให้ agent หรือรายงานปลายทางพัง | test ของความหมาย | แก้ ontology ได้โดยไม่กลัว | เปลี่ยนนิยาม Refund แล้วรันชุดคำขอเดิม | ทดสอบแค่ schema ไม่ทดสอบพฤติกรรม agent |

**คำที่มีอยู่แล้ว:** [[glossary#Ontology]] · [[glossary#Enterprise ontology]] · [[glossary#Operational ontology]] · [[glossary#Semantic layer]] · [[glossary#Knowledge graph]] · [[glossary#Policy Decision Point (PDP)]]

## ทบทวนความจำ
1. protocol กับ ontology ต่างกันอย่างไร → protocol เชื่อมให้ส่งถึงกัน ontology ทำให้เข้าใจความหมายตรงกัน
2. ภาพมี node กี่ชนิด → 9: Agent, Capability, Business Entity, Organization/Team, Domain, Policy, Tool/Service, Data, Constraint
3. เส้นทางของคำขอมีกี่ขั้น → 7: Request → Intent → Capability → Eligible Agents → Policy Evaluation → Selection → Execution
4. Capability → Policy ใช้ความสัมพันธ์อะไร → governedBy
5. ผู้เขียนให้เริ่มจากอะไร → สิ่งสำคัญไม่กี่อย่าง agent ที่ใช้มัน และนโยบายที่คุม

## เชื่อมโยง
- [[2026-12-03-ontology-connective-tissue-agentic-ai]] — ontology เป็นตัวเชื่อมของ agentic AI มองเรื่องเดียวกันจากชิ้นส่วนเก้าอย่าง
- [[2026-12-03-ai-native-enterprise-h2l-ontology]] — ทำไม AI ต้องมีชั้นความหมายนอกเหนือ vector search
- [[2026-12-01-semantic-model-ontology-knowledge-graph]] — ความต่างของ semantic model, ontology, knowledge graph
- [[2026-11-30-ontology-driven-ai-reference-architecture]] — ontology วางตรงไหนในสถาปัตยกรรม
- [[2026-11-24-ontology-taxonomy-knowledge-graph-semantic-layer]] — นิยามพื้นฐานของ ontology
- [[2026-11-12-context-ontology-semantic-layer]] — สามชั้นความหมายของ AI ที่เชื่อได้
- [[2026-12-03-agent-policy-decision-point]] — ขั้น Policy Evaluation ทำจริงด้วย PDP
- [[2026-12-03-ai-agent-security-control-map]] — สิทธิ์และขอบเขตของ agent ฝั่งความปลอดภัย
- [[2026-12-03-ontology-knowledge-layer-answer-path]] — ontology ร่วมให้ agent เข้าใจตรงกัน ภาพนี้คือวิธีสร้างและใช้
- [[2026-12-04-ai-enabled-ea-practice]] — "Shared intelligence core" ของภาพ 1 คือ shared ontology ที่โน้ตนั้นอธิบาย
- [[2026-12-04-agent-wrong-answers-three-context-gaps]] — ความหมายร่วมมีเจ้าของและเวอร์ชัน คือชั้น trust ในภาพนี้
- [[2026-12-08-own-your-ontology]] — shared ontology ทำให้ agent หลายตัวเข้าใจตรงกัน ความหมายมีเจ้าของและเวอร์ชัน
- [[2026-12-13-nine-agentic-concepts-leaders]] — MCP/A2A เชื่อม แต่ ontology ทำให้เข้าใจตรงกัน
- [[2026-12-14-enterprise-agent-workspaces]] — protocol เชื่อม agent แต่ ontology ทำให้เข้าใจตรงกัน (ตรงกับ knowledge fabric)
- [[2026-12-16-enterprise-context-architecture-buy-vs-own]] — ontology ร่วมของ agent
- [[2026-12-16-fractal-business-ontology-okr-to-operations]] — ontology ร่วมของ agent

## ภาคผนวก
### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| A2A (Agent2Agent) เปิดตัวโดย Google เมษายน 2025 และมอบให้ Linux Foundation มิถุนายน 2025 | ✅ ยืนยัน | องค์กร — [Linux Foundation press](https://www.linuxfoundation.org/press/linux-foundation-launches-the-agent2agent-protocol-project-to-enable-secure-intelligent-communication-between-ai-agents) · [Google Developers Blog](https://developers.googleblog.com/en/google-cloud-donates-a2a-to-linux-foundation/) |
| MCP (Model Context Protocol) เปิดตัวโดย Anthropic 25 พ.ย. 2024 | ✅ ยืนยัน | องค์กร — [Anthropic](https://www.anthropic.com/news/model-context-protocol) |
| Linux Foundation ระบุว่า A2A เสริมกับ MCP | ✅ ยืนยัน | องค์กร — [Linux Foundation press](https://www.linuxfoundation.org/press/linux-foundation-launches-the-agent2agent-protocol-project-to-enable-secure-intelligent-communication-between-ai-agents) |
| ontology ร่วมทำให้ agent ทำงานข้ามฝ่ายได้ถูกต้อง | ⚠️ ความเห็นของผู้เขียน | โพสต์ต้นฉบับ |
| legend มี `enforces` แต่กราฟไม่มีเส้นนี้ | ข้อสังเกตจากภาพ | ภาพต้นฉบับ |

### แหล่งอ้างอิง
- Josephine Joyce, Ph.D. และ Prashanth Bhat — "Why AI Agents Need a Shared Enterprise Ontology" (ภาพ + โพสต์ LinkedIn) · ข้อความที่แปะมามีโปรโมต Connected Data London (#CDL26) ปนอยู่ ไม่ใช่เนื้อหาของบทความ

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว (ภาพ):**
- Agent — e.g. RefundAgent, OrderAgent
- Capability — e.g. ProcessRefund, CreateOrder, UpdateProfile
- Business Entity — e.g. Customer, Order, Payment, Refund
- Organization / Team — e.g. Finance, Support
- Domain — e.g. Order Management, Customer Service
- Policy — e.g. Access Control, Compliance, Risk Rules
- Tool / Service — e.g. API, MCP Tool, Internal Service
- Data — e.g. PII, Order Data, Transaction Data
- Constraint — e.g. Region, Data Classification, Time Window, Approval Required
- เส้น: Agent –hasCapability→ Capability · Agent –authorizedFor→ Domain · Agent –belongsTo→ Organization/Team · Capability –appliesTo→ Business Entity · Capability –governedBy→ Policy · Capability –uses→ Tool/Service · Data –relatedTo→ Business Entity · Domain –operatesIn→ Constraint · Data –hasDataSensitivity→ Constraint
- legend: 10 relations รวม `enforces` — "Applies policy constraints for execution."

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `customer = CRM contact (sales) · billing account (finance) · subscriber (support) · legal entity (compliance)` — แปล: คำว่าลูกค้าหมายถึงคนละอย่างในแต่ละฝ่าย
2. `entities, relationships, capabilities, permissions and operational context` — แปล: ontology อธิบายสิ่ง ความสัมพันธ์ ความสามารถ สิทธิ์ และบริบทการทำงาน
3. `semantic capability discovery` — แปล: หา agent จากความหมายของความสามารถ
4. `Request → Intent → Capability → Eligible Agents → Policy Evaluation → Selection → Execution` — แปล: เส้นทางของคำขอเจ็ดขั้น
5. `federated domain ontologies mapped to a common core` · `versioning, impact analysis, semantic regression testing` — แปล: ontology ของแต่ละโดเมนโยงเข้าแกนกลาง พร้อมเวอร์ชัน การประเมินผลกระทบ และการทดสอบความหมาย
6. `start small: key entities, the agents that act on them, the policies that govern them` — แปล: เริ่มเล็กจากสิ่งสำคัญ agent ที่ใช้ และนโยบายที่คุม

**อ้างตรง:** "Protocols connect AI agents. A shared enterprise ontology aligns them."
**อ้างอิง:** Josephine Joyce, Ph.D. และ Prashanth Bhat · Why AI Agents Need a Shared Enterprise Ontology (ภาพ + โพสต์ LinkedIn) · ลิงก์ไม่ระบุ · บันทึก 2026-12-03
