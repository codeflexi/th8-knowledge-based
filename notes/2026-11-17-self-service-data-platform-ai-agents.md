---
title: Data platform สองมุม — ใครเป็นเจ้าของ (self-service, data mesh) และใครช่วยทำงาน (AI agents)
source: 'สองภาพ infographic: (1) "Modern Self-Service Data Platform Architecture (AI-Ready)" — ผู้เขียนไม่ระบุ · (2) "End-to-End Enterprise Data Architecture with AI Agents" — ลายเซ็น "CJ Gill" ที่มุมขวาล่าง · ผู้ใช้แนบมา ไม่ทราบวันที่และลิงก์ต้นทาง'
source_date: ไม่ทราบ
captured: 2026-11-17
type: image
tags: [#data-architecture, #data-mesh, #self-service, #AI-agent, #data-governance, #lakehouse, #AI-ready-data]
related: [[2026-11-11-onelake-five-architecture-patterns]], [[2026-11-12-modern-data-platform-meaning-layers]], [[2026-11-12-databricks-medallion-architecture-guide]], [[2026-11-12-context-ontology-semantic-layer]], [[2026-11-12-sales-e2e-readiness-example]], [[2026-11-16-ai-agent-reference-architecture]], [[2026-11-16-claude-code-data-engineer]], [[2026-11-13-target-enterprise-architecture-layers]], [[2026-11-12-ai-governance-raci-who-owns-ai]], [[2026-11-17-medallion-architecture-three-infographics]], [[2026-11-17-enterprise-context-fabric]], [[2026-11-17-event-driven-architecture-tech-lead]], [[2026-11-17-gcp-lakehouse-reference-architecture]], [[2026-11-17-data-fabric-mesh-knowledge-graph]], [[2026-11-18-enterprise-ai-platform-before-use-cases]], [[2026-11-18-six-layers-ai-governance]], [[2026-11-19-strategic-information-architecture]], [[2026-12-01-data-engineering-vs-ai-engineering]], [[2026-12-02-end-to-end-data-mesh-architecture]], [[2026-12-03-etl-elt-dbt-what-changed]], [[2026-12-04-anatomy-of-a-data-product]]
---

# Data platform สองมุม — ใครเป็นเจ้าของ และใครช่วยทำงาน

**Infographic:** [self-service-data-platform-infographic.html](../assets/self-service-data-platform-infographic.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

**Replica (โครงและสีตามภาพต้นฉบับ ทั้งสองภาพในหน้าเดียว):** [data-platform-two-images-replica.html](../assets/data-platform-two-images-replica.html) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่)

<!-- ═══ ชั้น 1: สรุปหน้าเดียว (~40 บรรทัด) ═══ -->
## สรุปหน้าเดียว

**แก่นในประโยคเดียว:** data platform ที่ AI ใช้ได้ต้องตอบสามเรื่องพร้อมกัน — ใครเป็นเจ้าของข้อมูล (domain + data product + governance กลาง), ข้อมูลไหลผ่านชั้นคุณภาพอย่างไร (ingest → lakehouse → semantic → serve โดยมี metadata ครอบทุกชั้น) และ AI agent ช่วยงานตรงไหนโดยอยู่ใต้กติกาเดียวกับคน — ภาพแรกตอบเรื่องแรกได้ดี ภาพที่สองตอบเรื่องที่สองและสาม แต่ไม่มีภาพไหนครบ

**ภาพเปรียบ:** ตลาดสดที่ดี — แผงแต่ละเจ้ามีเจ้าของ ป้ายราคาและแหล่งที่มาชัด (data product ของ domain) · ตลาดมีทางเดิน ห้องเย็น และระบบขนของร่วมกัน (platform) · มีกติกาตลาดกลาง เช่น ตาชั่งต้องผ่านการรับรอง (federated governance) · และเริ่มมีพนักงานช่วยจัดของและตรวจตาชั่งทุกเช้า (agents) ที่ทำได้เฉพาะงานที่ตลาดอนุญาต (อนุมาน)

**จำ 3 ข้อ**
1. **เจ้าของก่อนเครื่องมือ** — ภาพแรกวาง domain team เป็นเจ้าของ data product มีสัญญา (schema, SLA, terms) และให้คนค้น-ขอสิทธิ์-ใช้ได้เองผ่าน marketplace · ภาพที่สองมีรายชื่อ data product แต่ไม่มีเจ้าของ
2. **ทางไหลเดียว ชั้นคุณภาพชัด metadata ครอบทุกชั้น** — แหล่งข้อมูล → ingest (batch / streaming / CDC) → Bronze-Silver-Gold → modeling & semantic → serve (BI, API, feature store, AI) · catalog, lineage, glossary อยู่ข้างทาง ไม่ใช่กล่องสุดท้าย
3. **Agent ช่วยงานทุกขั้น แต่อยู่ใต้กติกาเดียวกับคน** — ภาพที่สองวาง agent 6 ตัว (ingestion, data quality, integration, metadata & lineage, analytics, governance) บน runtime เดียว ใช้ MCP/A2A และมี AI governance แยก (risk, model inventory, guardrail, audit trail)

**คำช่วยจำ:** "เจ้าของ · ทางไหล · ผู้ช่วย"

**ภาพรวมเป็นขั้นตอน:** domain เป็นเจ้าของ → ข้อมูลไหลผ่าน Bronze → Silver → Gold → semantic → เปิดเป็น data product ใน marketplace → คน / BI / AI ใช้ → agent ช่วยตรวจและเสนอ → คนอนุมัติ → audit trail

**Think on Your Feet (60–90 วินาที)** — โครง: Problem → Cause → Solution
> หลายองค์กรลงทุน data platform แล้ว แต่ AI ยังใช้ข้อมูลไม่ได้ มีสามเรื่อง… **ปัญหา:** ข้อมูลอยู่ในที่เดียวแล้ว แต่ไม่มีใครตอบได้ว่าตัวเลขนี้ของใคร เชื่อได้แค่ไหน และขอใช้ยังไง ทุกคำขอเลยต้องวิ่งไปที่ทีม data กลาง **สาเหตุ:** เราออกแบบเป็นท่อส่งข้อมูล ไม่ได้ออกแบบความเป็นเจ้าของ และ governance มักเป็นกล่องสุดท้ายในแผนภาพ **ทางแก้:** ให้ domain เป็นเจ้าของ data product ที่มีสัญญาและเปิดให้ค้น-ขอสิทธิ์ได้เอง ใช้ platform กลางชุดเดียว แล้วค่อยให้ agent ช่วยตรวจคุณภาพและเขียน metadata โดยคนยังอนุมัติ ยกตัวอย่าง ยอดขายรายวันรายสาขา ฝ่ายขายเป็นเจ้าของ ถ้าข้อมูลสาขาขาด agent แจ้งและเสนอวิธีแก้ เจ้าของกดอนุมัติ — ข้อมูลชุดไหนในองค์กรคุณที่ยังไม่มีเจ้าของตัวจริง?

**ทำพรุ่งนี้ได้เลย:** เลือก dataset ที่คนขอบ่อยที่สุด 1 ชุด แล้วเขียนหนึ่งหน้า: เจ้าของ (domain + ชื่อคน) · ใครใช้ · ความสดที่สัญญา · กฎคุณภาพ 3 ข้อ · วิธีขอสิทธิ์ — นี่คือร่าง data product แรก

**⚠️ ข้อควรระวัง:**
- ภาพที่สองเป็นรายชื่อเครื่องมือราว 100 ชื่อ บางตัวเปลี่ยนสถานะแล้ว (AutoGen และ Semantic Kernel ถูกแทนที่ด้วย Microsoft Agent Framework, Talend Open Studio ถูกยกเลิก, SageMaker/Vertex AI/Azure OpenAI เปลี่ยนชื่อ, Informatica/dbt/Langfuse เปลี่ยนเจ้าของ — ดูภาคผนวก "ตรวจความสดของเครื่องมือ") และมีข้อความเพี้ยน ("R..l-time", "ManuReservices") — ใช้เป็นแผนที่หมวดหมู่ ไม่ใช่รายการซื้อ
- ทั้งสองภาพเป็น reference ไม่ใช่แผน — ภาพแรกเขียนเองว่า "เริ่มเล็ก ขยายอย่างตั้งใจ"

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## คำถามที่เรื่องนี้ตอบ และทำไมสำคัญตอนนี้
- data platform สมัยใหม่ควรมีชั้นอะไรบ้าง ถ้าจะให้ทั้งคนและ AI ใช้ได้เอง
- AI agent จะเข้ามาอยู่ตรงไหนของ data platform และต้องมีอะไรคุม

**ทำไมตอนนี้:** องค์กรเริ่มให้ AI agent อ่านและแก้ข้อมูลจริง (ดู [[2026-11-16-claude-code-data-engineer]]) ขณะที่ปัญหาเดิม — ข้อมูลไม่มีเจ้าของ ความหมายไม่ตรงกัน — ยังไม่หาย ([[2026-11-11-ai-enterprise-pilot-to-value-gap]]) สองภาพนี้วาดสองครึ่งของคำตอบ

## ต้นฉบับพูดว่า vs ตีความ
| ต้นฉบับพูดว่า | เราตีความว่า |
|---|---|
| ภาพ 1: domain-driven · federated governance · self-service · trusted · scalable · AI-first | เป็นหลัก data mesh สี่ข้อ (domain ownership, data as a product, self-serve platform, federated governance) วาดเป็นชั้น |
| ภาพ 1: governance เป็นแถบบนสุด เขียนว่า "platform owned" | กติกากลางอยู่เหนือทุก domain แต่คำว่า platform owned ขัดกับ "federated" เล็กน้อย — ในต้นฉบับ data mesh กติกาตั้งร่วมกัน platform แค่บังคับใช้อัตโนมัติ |
| ภาพ 1: marketplace ค้น → เข้าใจ → ขอสิทธิ์ → ใช้ → แชร์/ใช้ซ้ำ พร้อม data contract, rating, versioning | data product ต้องมีวงจรชีวิตเหมือนสินค้า: มีสเปก รีวิว เวอร์ชัน และการเลิกใช้ |
| ภาพ 2: agent 6 ตัวทำงานข้ามวงจรข้อมูล บนความสามารถร่วม (memory, tools, RAG, MCP, multi-agent orchestration) | งาน data ops ที่ทำซ้ำ (ingest, ตรวจคุณภาพ, lineage, ตอบคำถาม) กำลังกลายเป็นงานของ agent — คนเปลี่ยนเป็นผู้กำหนดกติกาและอนุมัติ |
| ภาพ 2: แยก "Data governance & intelligence" กับ "AI governance & trust" เป็นสองกล่อง | ข้อมูลกับโมเดล/agent ต้องมีเจ้าของและ audit แยกกัน แต่ต้องต่อกัน — agent ควรใช้เฉพาะข้อมูลที่ certified |
| ภาพ 2: ปิดว่า "สถาปัตยกรรมเดียว ข้อมูลที่เชื่อได้ agent ที่ฉลาด ผลธุรกิจจริง" (เรียบเรียง) | คำขวัญ ไม่ใช่หลักฐาน — ภาพไม่มีตัวเลขผลลัพธ์ |

## หลักการสำคัญ
1. **ความเป็นเจ้าของคือสถาปัตยกรรม** — ภาพ 1 วาง domain และ data product เป็นชั้นของตัวเอง เพราะถ้าไม่มีเจ้าของ ทุกคำขอจะย้อนไปที่ทีมกลาง
2. **Self-service = ค้นเจอ เข้าใจ ขอสิทธิ์ได้เอง** — ไม่ใช่ให้ทุกคนเขียน SQL เอง
3. **Governance ครอบ ไม่ใช่ปิดท้าย** — ภาพ 1 วางไว้บนสุด; ภาพ 2 วางไว้ขวาสุดหลัง consumption ซึ่งชวนให้เข้าใจผิดว่าตรวจทีหลังได้ (ความเห็น)
4. **Metadata เป็นชั้นหนึ่ง** — catalog, glossary, lineage, impact analysis มีแถบของตัวเองในภาพ 1 และมี agent ของตัวเองในภาพ 2
5. **Agent ใช้ของที่ platform ให้** — memory, tools, MCP, runtime, observability เป็นของกลาง ไม่ใช่ให้แต่ละ agent ต่อเอง
6. **AI ต้องมีกติกาของตัวเอง** — model inventory, bias/explainability, guardrail, audit trail แยกจาก data governance

## เฟรมเวิร์ก

**ภาพ 1 — 6 ชั้น + สองแถบข้าง**
```
[แหล่งข้อมูล] → 1 Governance & data management (บนสุด) + Data culture
                2 Domain ownership (Sales · Finance · HR · Supply chain · …)
                3 Data products & marketplace: ค้น → เข้าใจ → ขอสิทธิ์ → ใช้ → แชร์
                4 Self-service platform: Ingest → Land & store (Bronze/Silver/Gold)
                  → Prepare & transform → Modeling & semantic → Serve & access
                  + Metadata & discoverability (ทั้งแถบ)
                5 Cloud-native foundation
                6 Business outcomes
→ [การใช้งาน: BI · self-service analytics · DS/ML · GenAI · API · marketplace] + [AI/ML enablement]
```

**ภาพ 2 — สามชั้นซ้อน**
| ชั้น | ประกอบด้วย |
|---|---|
| Agent (บน) | agent 6 ตัว · ความสามารถร่วม (memory, tools/skills, RAG, MCP, multi-agent) · runtime & orchestration · การสร้าง agent · โปรโตคอลการสื่อสาร |
| Data flow (กลาง) | sources → 1 integration & ingestion → 2 real-time processing → 3 lakehouse (lake → curated → warehouse + data products) → 4 consumption & analytics → 5 data governance → 6 AI governance |
| ฐาน (ล่าง) | 7 foundation & operations (security, monitoring, scale, DevOps, cost) · cloud foundation · outcomes |

**เทียบสองภาพ**
| เรื่อง | ภาพ 1 (self-service) | ภาพ 2 (AI agents) |
|---|---|---|
| จัดหมวดตาม | ใครเป็นเจ้าของ / ใครใช้ | ข้อมูลไหลและเครื่องมือ |
| Domain และเจ้าของ | ชัด เป็นชั้นของตัวเอง | ไม่มี |
| Data product | มี contract, marketplace, rating, versioning | มีแค่รายชื่อ (Customer 360, Sales analytics, …) |
| Governance | บนสุด ครอบทุกชั้น | กล่องที่ 5 หลัง consumption |
| AI | ปลายทาง (AI/ML enablement, LLM integration) | agent ทำงานในทุกขั้น + AI governance |
| Real-time | streaming และ event ใน ingest | มีชั้นของตัวเอง (stream, CEP, ODS) |
| เครื่องมือ | น้อย (Delta Lake, Iceberg, Parquet, dbt) | ราว 100 ชื่อ — เสี่ยงล้าสมัย |
| เหมาะกับ | คุยกับผู้บริหารเรื่อง operating model | คุยกับทีมเทคนิคเรื่องหมวดเครื่องมือ |

## วิเคราะห์ 5 มุม
### Business
- คุณค่าอยู่ที่ "ลดคิวขอข้อมูล" — คนธุรกิจหาและขอใช้ข้อมูลได้เอง ทีมกลางทำ platform ไม่ใช่รับงานทีละใบ
- data product ที่มีเจ้าของทำให้คิดต้นทุนและคุณค่าต่อชุดได้ เชื่อมกับ [[2026-11-13-finops-financial-value-realization]]
- ภาพ 2 ไม่มีตัวเลขผลลัพธ์ — outcomes เป็นคำ ไม่ใช่ KPI

ถ้าทำได้ จะเห็นอะไรเปลี่ยน: เวลาตั้งแต่ขอข้อมูลจนได้ใช้ลดลง และมีรายชื่อ data product พร้อมเจ้าของที่ผู้บริหารเปิดดูได้

### Process
- วงจร data product: ออกแบบ → contract → เผยแพร่ใน catalog → รับคำขอสิทธิ์ → ติดตามการใช้ → versioning → เลิกใช้ ([[2026-11-12-architecture-lifecycle-management]])
- ขั้นอนุมัติของ agent ต้องเขียนเป็นกระบวนการ: agent เสนอ คนอนุมัติ ระบบบันทึก
- incident ข้อมูลต้องรู้ผลกระทบปลายทางผ่าน lineage ก่อนแก้

ถ้าทำได้ จะเห็นอะไรเปลี่ยน: การเปลี่ยน schema ต้นทางไม่ทำ dashboard ปลายทางพังเงียบ

### People
- บทใหม่: data product owner ในแต่ละ domain, platform team, governance council, AI risk owner
- ภาพ 1 มีแถบ "data culture & enablement" (training, community, CoE) — ยอมรับว่าเครื่องมืออย่างเดียวไม่พอ
- คนทำ data ops เปลี่ยนจากลงมือเองเป็นตั้งกติกาและรีวิวงาน agent

ถ้าทำได้ จะเห็นอะไรเปลี่ยน: ทุก data product มีชื่อคนที่ตอบคำถามได้

### Technology
- แกนร่วมทั้งสองภาพ: lakehouse (Bronze/Silver/Gold), open table format (Delta, Iceberg), semantic layer, catalog/lineage, streaming/CDC
- ชั้น agent ต้องการ: runtime, memory/vector store, tool connectivity (MCP), agent-to-agent (A2A), observability (OpenTelemetry, LangSmith ฯลฯ), security (OAuth, RBAC/ABAC)
- เครื่องมือในภาพ 2 ต้องตรวจความสดก่อนใช้ (ดูภาคผนวก)

ถ้าทำได้ จะเห็นอะไรเปลี่ยน: agent เรียกข้อมูลผ่านช่องทางเดียวที่มีสิทธิ์และ log

### Life
- เหมือนจัดบ้านที่อยู่ร่วมกันหลายคน: แต่ละคนดูแลห้องตัวเอง แต่มีกติกาบ้านเดียว และของส่วนกลางต้องมีป้ายบอกว่าใครรับผิดชอบ

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Self-serve data platform | platform กลางที่ให้ domain สร้างและเผยแพร่ data product ได้เองโดยไม่ต้องรอทีมกลาง | ครัวกลางที่ทุกร้านในศูนย์อาหารเช่าใช้ เตา ตู้เย็น ระบบน้ำมีให้ แต่ละร้านทำเมนูเอง | ทีมกลางเลิกเป็นคอขวด | ฝ่ายขายเปิด data product ใหม่ได้ในสัปดาห์เดียว | ซื้อเครื่องมือแล้วเรียกว่า self-service ทั้งที่ยังต้องเปิด ticket |
| Data marketplace | ที่ค้น อ่านรายละเอียด ขอสิทธิ์ และให้คะแนน data product | ร้านค้าออนไลน์ที่มีสเปก รีวิว และปุ่มสั่ง แต่ของคือข้อมูล | ลดเวลาหาข้อมูลและรู้ว่าชุดไหนมีคนใช้จริง | ค้น "ยอดขายรายสาขา" เห็นเจ้าของ ความสด และกดขอสิทธิ์ | มีแค่หน้า catalog แต่การอนุมัติยังทำทางอีเมล |
| Change Data Capture (CDC) | ดึงเฉพาะแถวที่เปลี่ยนจากฐานข้อมูลต้นทาง โดยอ่านจาก log การเปลี่ยนแปลง | สมุดบันทึกการแก้ไขบัญชี ส่งเฉพาะรายการที่แก้ ไม่ต้องถ่ายเอกสารทั้งเล่ม | ข้อมูลสดขึ้นโดยไม่ถ่วงระบบหลัก | สต็อกสาขาเปลี่ยน → lakehouse เห็นในไม่กี่นาที | ลืมจัดการการลบและการเปลี่ยน schema |
| Operational Data Store (ODS) | ที่เก็บข้อมูลล่าสุดจากหลายระบบสำหรับงานปฏิบัติการ ไม่เก็บประวัติยาว | กระดานสถานะหน้าห้องฉุกเฉิน: บอกตอนนี้ ไม่ใช่ประวัติทั้งปี | ให้ระบบหน้าบ้านดูสถานะล่าสุดได้เร็ว | ศูนย์บริการเห็นออเดอร์และการชำระล่าสุดของลูกค้า | ใช้แทน warehouse จนประวัติหาย |
| Complex Event Processing (CEP) | ดู event หลายตัวพร้อมกันเพื่อจับรูปแบบตามกติกา แล้วสั่งการทันที | ยามที่เห็นคนเดิมเดินผ่านประตูสามรอบในห้านาทีแล้วแจ้งหัวหน้า | จับทุจริตหรือความผิดปกติขณะเกิด | บัตรเดียวรูดสองประเทศในหนึ่งชั่วโมง → ระงับ | กติกาเยอะจนแจ้งเตือนผิดบ่อย |
| Feature store | ที่เก็บ feature สำหรับ ML ให้ตอน train กับตอนใช้งานจริงคำนวณแบบเดียวกัน | สูตรน้ำซุปกลางที่ทุกสาขาใช้ รสชาติเลยเท่ากันทั้งตอนทดลองและตอนขายจริง | โมเดลไม่เพี้ยนเพราะข้อมูลคนละสูตร | "ยอดซื้อ 30 วัน" ใช้ทั้งโมเดล churn และโมเดลโปรโมชัน | ทำ feature ซ้ำหลายที่โดยไม่มีเจ้าของ |
| A2A (Agent2Agent) | โปรโตคอลเปิดให้ agent ต่างระบบคุยและส่งงานกัน (Google เปิดตัว 2025 แล้วมอบให้ Linux Foundation) | วิทยุสื่อสารมาตรฐานที่หน่วยกู้ภัยต่างสังกัดใช้คุยกันได้ | agent จากผู้ขายต่างเจ้าทำงานร่วมกันได้ | agent จัดซื้อส่งงานให้ agent ตรวจสัญญา | คิดว่าโปรโตคอลจัดการเรื่องสิทธิ์ให้ทั้งหมด |
| Data culture & enablement | การฝึก ชุมชน และศูนย์เชี่ยวชาญ (CoE) ที่ทำให้คนใช้ข้อมูลเป็น | ชมรมทำอาหารของคอนโดที่สอนใช้ครัวกลาง | platform ถูกใช้จริง | สอนผู้จัดการสาขาอ่าน dashboard ของตัวเอง | อบรมครั้งเดียวแล้วจบ |

**คำที่มีอยู่แล้ว:**
- [[glossary#Data mesh]] — ภาพ 1 วาดหลักสี่ข้อเป็นชั้นของสถาปัตยกรรม
- [[glossary#Data product]] — เพิ่มเติม: marketplace, rating, versioning และการเลิกใช้
- [[glossary#Federated governance]] — ภาพ 1 เขียนว่า "platform owned" ซึ่งต้องอ่านว่า platform บังคับใช้ ไม่ใช่ตั้งกติกาคนเดียว
- [[glossary#Medallion architecture]] — ภาพ 1 ใส่ใน "Land & store" ส่วนภาพ 2 ใช้ชื่อ raw → curated → serving zone
- [[glossary#Data contract]] — ภาพ 1 ระบุ schema, SLA, terms
- [[glossary#Semantic layer]] · [[glossary#Data catalog / Lineage]] · [[glossary#Master data (ข้อมูลหลัก)]] · [[glossary#MCP (Model Context Protocol)]] · [[glossary#Multi-agent system (MAS) / Orchestrator]] · [[glossary#Guardrail]] · [[glossary#Vector index / KNN]]

## ต้องใช้ AI ร่วมด้วยไหม
**คำตอบสั้น:** ช่วยได้มาก (helpful) ในงาน data ops ที่ทำซ้ำ แต่ไม่จำเป็นสำหรับส่วน ownership และ governance ซึ่งเป็นการตัดสินใจของคน (ความเห็น)

| งาน | AI ช่วยได้ไหม | เงื่อนไข |
|---|---|---|
| profile source / ตรวจคุณภาพ | ช่วยมาก | อ่านข้อมูลจริงด้วยสคริปต์ ไม่เดา |
| เขียน metadata / glossary ร่าง | ช่วยมาก | เว้นว่างเมื่อไม่มีหลักฐาน เจ้าของรีวิว |
| lineage และ impact analysis | ช่วยได้ | ต้องมี lineage จากเครื่องมือก่อน |
| ตอบคำถามธุรกิจด้วยภาษาธรรมดา | ช่วยได้ | ผ่าน semantic layer และข้อมูล certified เท่านั้น |
| ตั้งเจ้าของ / ตัดสิน policy | ไม่ควร | เป็นการตัดสินใจขององค์กร |
| แก้ข้อมูลใน production | เสี่ยง | ต้องย้อนได้ มีคนอนุมัติ และ audit |

**สัญญาณเตือน:** agent อ่านจาก Bronze ตรง ๆ · agent มีสิทธิ์เขียนกว้างกว่างาน · ไม่มี log ว่า agent ทำอะไรกับข้อมูลชุดไหน

## มุมวิพากษ์
- **ภาพ 2 คือแคตตาล็อกเครื่องมือ** — ราว 100 ชื่อ บางตัวเปลี่ยนสถานะแล้ว และมีชื่อหนึ่ง (PurpleCube) ถูกเน้นสีสองครั้ง ขณะที่ชื่ออื่นไม่เน้น อาจเป็นการวางสินค้า (อนุมาน)
- **ภาพ 2 มีข้อความเพี้ยน** ("R..l-time", "Scala..le", "ManuReservices", "RAG (Retrieval Augmentation)") — ลักษณะของภาพที่สร้างด้วย AI (อนุมาน) จึงไม่ควรอ้างเป็นแหล่งเทคนิค
- **Data mesh ไม่เหมาะทุกองค์กร** — องค์กรขนาดกลางที่มีทีม data 3–5 คนอาจยังไม่ควรแยก domain team เต็มรูปแบบ เริ่มจาก data product ไม่กี่ชุดที่มีเจ้าของก็พอ (ความเห็น)
- **Agent 6 ตัวแปลว่าจุดเสี่ยง 6 จุด** — ภาพไม่บอกว่า agent ไหนอ่านอย่างเดียว ไหนแก้ได้ และใครอนุมัติ; ใช้หลักใน [[2026-11-16-ai-agent-reference-architecture]] เติม
- **ทั้งสองภาพไม่มีต้นทุน** — ภาพ 2 มีแค่ "cost optimization" ในชั้นฐาน ไม่มีต้นทุนต่อ data product
- **ความเห็นกับหลักฐาน:** ทั้งสองภาพเป็นความเห็นเชิงออกแบบ ไม่มีกรณีจริงหรือตัวเลข

## นำไปใช้
**คำถามสำหรับประชุมพรุ่งนี้**
1. dataset 10 ชุดที่ถูกใช้มากที่สุด มีเจ้าของที่เป็นชื่อคนกี่ชุด
2. ถ้าคนในฝ่ายขายอยากได้ข้อมูลใหม่ ตอนนี้ใช้เวลากี่วันกว่าจะได้ใช้
3. governance ของเราอยู่ "บนสุด" หรือ "ท้ายสุด" ของกระบวนการ
4. ถ้าให้ agent ช่วย งานไหนอ่านอย่างเดียวได้ทันที และงานไหนต้องมีคนอนุมัติ
5. เครื่องมือในแผนของเรามีตัวไหนอยู่ในโหมดดูแลอย่างเดียวหรือถูกซื้อกิจการแล้ว

### จากหลักการสู่การปฏิบัติ
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง (รวมถึงไม่ทำอะไร) | ตัวชี้วัด |
|---|---|---|---|
| เลือก 3 data product แรกและตั้งเจ้าของจาก domain | CDO + หัวหน้า domain | ไม่ทำ: ทีมกลางเป็นคอขวดต่อ / ทำ: domain ไม่มีคนพอ | % data product ที่มีเจ้าของ (ต้องวัด baseline ก่อน) |
| เขียน data contract ให้ทุก data product (schema, ความสด, กฎคุณภาพ) | data product owner | contract ไม่มีใครบังคับใช้ | % ชุดที่ผ่าน contract test ใน CI |
| เปิด catalog + ขั้นขอสิทธิ์แบบ self-service | platform lead | เปิดสิทธิ์กว้างเกินจนผิด PDPA | เวลาจากขอถึงได้สิทธิ์ (ต้องวัด baseline ก่อน) |
| เริ่ม agent ตัวแรกแบบอ่านอย่างเดียว (data quality) | data engineering lead | agent แจ้งผิดจนคนเลิกเชื่อ | % แจ้งเตือนที่ถูกต้อง · เวลาเจอปัญหาก่อนผู้ใช้ |
| ตั้ง AI governance สำหรับ agent (สิทธิ์, log, ผู้อนุมัติ) | AI risk owner + CISO | ไม่ทำ: agent มีสิทธิ์เกินงาน | % การกระทำของ agent ที่มี audit trail |

**ตัวอย่างในบริบทไทย (สมมติ):** บริษัท FMCG ไทยขายผ่านร้านค้าปลีกและออนไลน์ — domain การขายเป็นเจ้าของ data product "ยอดขายรายวันรายช่องทาง" (Gold + metric ใน semantic layer), domain ซัพพลายเชนเป็นเจ้าของ "สต็อกรายคลัง" ที่รับผ่าน CDC จาก ERP · ทั้งสองชุดอยู่ใน catalog มี contract ว่าสดภายใน 06:00 · agent ตรวจคุณภาพรันทุกเช้า เห็นว่าข้อมูลจากช่องทางออนไลน์หาย 1 วัน แจ้งเจ้าของพร้อมผลกระทบจาก lineage (dashboard 3 ตัว, โมเดลพยากรณ์ 1 ตัว) และเสนอให้ rerun · เจ้าของกดอนุมัติ ระบบบันทึก ดูตัวอย่างที่รันได้ใน [[2026-11-12-sales-e2e-readiness-example]]

## เล่าต่อ
**ปรับตามคนฟัง**
- **คนที่บ้าน:** ตลาดที่แต่ละแผงมีเจ้าของ มีกติกาตลาดเดียว และเริ่มมีผู้ช่วยตรวจตาชั่งให้ทุกเช้า
- **ทีม:** ก่อนให้ agent ช่วย ต้องรู้ก่อนว่าข้อมูลชุดไหนเป็นของใคร และ agent ทำอะไรได้แค่ไหน
- **ผู้บริหาร:** ลงทุน platform แล้วต้องได้สองอย่าง — คนธุรกิจใช้ข้อมูลได้เองเร็วขึ้น และทุกตัวเลขมีเจ้าของที่ตอบได้ AI agent เป็นตัวเร่ง ไม่ใช่ตัวแทนของสองข้อนี้

**คำถามที่คนฟังอาจถาม + แนวตอบ**
1. *Data mesh ต่างจาก data lake ยังไง* — lake คือที่เก็บ mesh คือวิธีแบ่งความเป็นเจ้าของ จะใช้ lakehouse เดียวแต่บริหารแบบ mesh ก็ได้
2. *องค์กรเล็กต้องทำ mesh ไหม* — ไม่จำเป็นเต็มรูป เริ่มจาก data product ไม่กี่ชุดที่มีเจ้าของและ contract ก็ได้ประโยชน์หลักแล้ว
3. *ให้ agent แก้ข้อมูลเองได้ไหม* — เริ่มจากอ่านและเสนอ การแก้ต้องย้อนได้และมีคนอนุมัติจนกว่าจะมีสถิติว่าแม่นพอ
4. *ควรเลือกเครื่องมือตามภาพที่สองไหม* — ใช้เป็นหมวดหมู่ ตรวจสถานะเครื่องมือก่อน และเลือกให้น้อยที่สุดที่ครอบหมวดที่จำเป็น

## ทบทวนความจำ
1. หลัก data mesh สี่ข้อ → domain ownership · data as a product · self-serve platform · federated governance
2. ขั้นของ marketplace ในภาพ 1 → ค้น → เข้าใจ → ขอสิทธิ์ → ใช้ → แชร์/ใช้ซ้ำ
3. agent 6 ตัวในภาพ 2 → ingestion · data quality · integration · metadata & lineage · analytics & insight · governance & compliance
4. ภาพไหนขาดอะไร → ภาพ 1 ขาดชั้น agent; ภาพ 2 ขาดเจ้าของและ governance วางท้าย
5. เครื่องมือในภาพ 2 ที่เปลี่ยนสถานะแล้ว → AutoGen และ Semantic Kernel → Microsoft Agent Framework · Talend Open Studio ยกเลิก 2024 · SageMaker → SageMaker AI · Vertex AI → Gemini Enterprise Agent Platform

## เชื่อมโยง
- [[2026-11-11-onelake-five-architecture-patterns]] — pattern "แบ่ง" (data mesh) ในภาพ 1 กลายเป็นชั้นหลัก
- [[2026-11-12-modern-data-platform-meaning-layers]] — ห้าคำถาม (กลั่น · วางรูป · นับ · เกี่ยวกัน · หมายถึง) ตรงกับ Land & store, Modeling & semantic, Metadata ของภาพ 1
- [[2026-11-12-databricks-medallion-architecture-guide]] — Bronze/Silver/Gold ทั้งสองภาพ
- [[2026-11-16-ai-agent-reference-architecture]] — เติมสิ่งที่ภาพ 2 ขาด: autonomy ตามความเสี่ยง, policy นอกโมเดล, ย้อนได้
- [[2026-11-16-claude-code-data-engineer]] — ตัวอย่างจริงของ "data quality agent" และ "metadata agent" ในมือ data engineer
- [[2026-11-12-ai-governance-raci-who-owns-ai]] — ใครเป็นเจ้าของ agent และข้อมูลที่ agent ใช้
- [[2026-11-17-medallion-architecture-three-infographics]] — medallion เป็นชั้น Land & store ภายใน self-service platform
- [[2026-11-17-enterprise-context-fabric]] — agent บน data platform ต้องได้บริบทผ่านด่านแบบนี้ ไม่ต่อระบบตรง
- [[2026-11-17-event-driven-architecture-tech-lead]] — streaming และ CDC ป้อน data platform ด้วย event ชุดเดียวกัน
- [[2026-11-17-gcp-lakehouse-reference-architecture]] — consumption ชั้นสุดท้ายคือจุดที่ data product และ agent มาใช้ข้อมูล
- [[2026-11-17-data-fabric-mesh-knowledge-graph]] — data mesh + marketplace ในภาพนั้นคือฝั่ง "เจ้าของ" ของภาพนี้
- [[2026-11-18-enterprise-ai-platform-before-use-cases]] — ชั้น 1 ในมุม data platform ที่ผู้ใช้ต่อยอดเองได้
- [[2026-11-18-six-layers-ai-governance]] — ชั้น 2 Data Foundation ในรูปเครื่องมือ
- [[2026-11-19-strategic-information-architecture]] — platform ที่รองรับ curation และ semantic layer
- [[2026-12-01-data-engineering-vs-ai-engineering]] — แพลตฟอร์มข้อมูลที่ป้อน AI agent
- [[2026-12-02-end-to-end-data-mesh-architecture]] — ภาพแรกของโน้ตนั้นคือ mesh + marketplace ภาพนี้ขยายเป็น 4 โดเมนพร้อมการใช้ซ้ำข้ามโดเมน
- [[2026-12-03-etl-elt-dbt-what-changed]] — self-service ต้องมีเจ้าของการแปลงที่ชัด
- [[2026-12-04-anatomy-of-a-data-product]] — แพลตฟอร์มข้อมูลที่ agent ใช้เอง

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->
## ภาคผนวก
### ข้อความจากภาพ 1 — "Modern Self-Service Data Platform Architecture (AI-Ready)"
**แถบใต้หัวเรื่อง:** Domain-driven · Federated governance · Self-service · Trusted · Scalable · AI-first

**Data sources (ซ้าย)**
- Operational systems: ERP · CRM · HRIS · Finance · Supply Chain · …
- Applications & logs: Web / Mobile apps · Logs · Events · IoT telemetry
- External data: Partners · Market data · Open data · Third-party

**1. Federated governance & data management (platform owned):** Policies & standards · Data quality & observability · Metadata catalog · Lineage & impact analysis · Master & reference data management · Privacy & security
**Data culture & enablement:** Training & enablement · Community & best practices · Support & CoE

**2. Domain-oriented data ownership (data mesh principle):** Sales · Finance · HR · Supply chain · More domains — แต่ละกล่องมี "domain team" และ "data products"

**3. Data products & marketplace (discoverable · trustworthy · usable):** Discover → Understand → Request / Access → Use → Share / Reuse
- domain-owned data products · data contracts (schema, SLA, terms) · ratings, reviews & usage insights · versioning & deprecation

**4. Self-service data platform**
- Ingest & integrate: batch · streaming · CDC · API / file · event streaming
- Land & store — data lakehouse (medallion): Bronze (raw) → Silver (cleansed & conformed) → Gold (trusted & business ready) · open format · scalable storage · cost efficient · Delta Lake · Apache Iceberg · Parquet
- Prepare & transform (processing & orchestration): ETL/ELT · data modeling (dbt) · data quality rules · orchestration & scheduling
- Data modeling & semantic layer: business modeling · semantic layer (metrics & definitions) · canonical models · hierarchies & dimensions · calculation groups
- Serve & access (unified data access layer): semantic layer · data marts · feature store (ML / AI ready) · SQL / API access
- Metadata & discoverability layer: business glossary · data catalog · data lineage · impact analysis · search & discovery

**5. Cloud-native foundation:** Cloud (AWS / Azure / GCP) · Compute (serverless / containers) · Storage (object / distributed) · Network (VPC / PrivateLink) · Security (IAM / KMS / secrets) · Backup & DR (HA / multi-region) · Monitoring & observability

**6. Business outcomes:** trusted single source of truth · faster insights & decisions · scalable across domains · self-service empowerment · AI-ready data foundation · lower cost & higher efficiency · governed & compliant

**Data consumption (ขวา):** BI & dashboards · self-service analytics · data science & ML · AI applications (GenAI / LLM) · operational apps & APIs · data products (marketplace)
**AI / ML enablement:** feature engineering · model training · model serving · vector store · LLM / GenAI integration

**คำอธิบายสี:** governance & enablement (น้ำเงิน) · domain ownership & products (ส้ม/เหลือง) · platform core (เขียว) · modeling & semantic (เขียวอมฟ้า) · consumption & AI (ม่วง) · foundation (เทา)
**ท้ายภาพ:** ปรับใช้ได้กับทุกองค์กร เริ่มเล็ก แล้วขยายอย่างตั้งใจ (เรียบเรียง)

**โครงสร้างภาพ:** แบบชั้นซ้อน (layers) มีลูกศรจากซ้าย (sources) ไปขวา (consumption) · governance วางบนสุดเพื่อสื่อว่าครอบทุกชั้น · ชั้น 2–3 คือมุมธุรกิจ ชั้น 4–5 คือมุมเทคนิค · ข้อความหลักอยู่ที่ชั้น 3 (data product ที่ค้นและขอใช้ได้เอง)

### ข้อความจากภาพ 2 — "End-to-End Enterprise Data Architecture with AI Agents"
**แถบใต้หัวเรื่อง:** Intelligent · Governed · R[อ่านไม่ออก]l-time · Scala[อ่านไม่ออก]le · Secure (น่าจะเป็น Real-time และ Scalable (อนุมาน))

**AI agent layer — intelligent automation across the data lifecycle**
| Agent | หน้าที่ (เรียบเรียง) |
|---|---|
| Ingestion agent | ต่อแหล่งข้อมูล ดึงและตรวจข้อมูล |
| Data quality agent | ตรวจคุณภาพ เจอปัญหา เสนอ/แก้ |
| Integration agent | ออกแบบและจัดการ ETL/ELT อัตโนมัติ |
| Metadata & lineage agent | เก็บ metadata, lineage, ผลกระทบ |
| Analytics & insight agent | สร้าง insight, dashboard และตอบคำถามภาษาธรรมดา |
| Governance & compliance agent | ตรวจ policy, สิทธิ์, ความเป็นส่วนตัว, กฎระเบียบ |

**Common capabilities:** Memory · Tools / Skills · RAG ("Retrieval Augmentation" — ชื่อเต็มที่ถูกคือ Retrieval-Augmented Generation) · MCP · Multi-agent orchestration

**Agent runtime & orchestration (enterprise grade):** agent orchestration (Kubernetes, Docker, Ray, serverless, VM, bare metal) · memory & vector stores (Pinecone, Milvus, Weaviate, Chroma, pgvector, Qdrant) · tool connectivity (APIs, databases, files, search, ERP, CRM, SaaS, legacy) · event & message bus (Kafka, RabbitMQ, Pulsar, Event Hubs, Pub/Sub, SNS) · observability for agents (OpenTelemetry, Langfuse, LangSmith, Prometheus, Grafana) · MCP server (แชร์ context อย่างปลอดภัยระหว่าง agent, tools และระบบองค์กร)

**AI agent creation & enablement:** frameworks (LangGraph, CrewAI, AutoGen, Semantic Kernel, LlamaIndex) · LLM providers (OpenAI, Azure OpenAI, Anthropic, Google Gemini, Meta Llama, Mistral, others) · tools & skills (APIs, SQL, functions, code exec, search, calculators, connectors) · knowledge & context (enterprise data, documents, APIs, vector stores, graph DB, web)

**Agent communication & protocols:** communication (REST/HTTPS, gRPC, WebSockets, Kafka, RabbitMQ, service bus) · protocols (MCP, A2A, OpenAPI, GraphQL, JSON-RPC) · data & context exchange (JSON, Avro, Protobuf, Parquet) · security (OAuth2/OIDC, mTLS, API keys, RBAC/ABAC, secrets management)

**Sources:** structured (ERP, CRM, HR/Finance, applications, databases) · semi-structured (JSON/XML, logs, files) · unstructured (documents, emails, images/videos) · streaming/IoT (IoT devices, sensors, clickstream, social media)

**1. Data integration & ingestion:** batch (Informatica, Talend, AWS Glue, PurpleCube) · real-time (Kafka, AWS Kinesis, Event Hubs) · CDC / replication (Debezium, Striim, AWS DMS)
**2. Real-time processing:** stream processing (Apache Flink, Spark Structured Streaming, Apache Storm) · complex event processing (real-time rules, pattern detection, alerts & actions) · operational data store (ODS)
**3. Data platform (lakehouse):** data lake raw zone (Amazon S3 / ADLS / GCS) → curated / conformed zone (Delta Lake / Apache Iceberg / Hudi) → data warehouse serving zone (Snowflake / BigQuery / Redshift / Synapse) · data products: Customer 360 · sales analytics · financial reporting · supply chain insights · risk & compliance · operational metrics · data APIs / sharing
**4. Consumption & analytics:** BI (Power BI, Tableau, Qlik, Looker) · data science / ML (Databricks, Azure ML, SageMaker, Vertex AI) · GenAI / NLP apps (chatbots, document Q&A, summarization, co-pilot apps)
**5. Data governance & intelligence:** metadata management (Alation / Collibra / AWS Glue Data Catalog) · lineage & impact (Collibra / OpenLineage / DataHub) · data quality (Informatica DQ / Great Expectations / Deequ / PurpleCube — เน้นสี) · MDM (Semarchy / Informatica MDM) · business glossary & catalog (Collibra / Alation) · classification & tagging · lifecycle & retention
**6. AI governance & trust:** AI risk & compliance (Credo AI / IBM watsonx.governance) · model inventory & monitoring (Fiddler AI / Arize / MLflow) · bias, fairness & explainability (Holistic AI / Fiddler / IBM) · AI policy & guardrails · audit trails & reporting
**7. Foundation & operations (cross-cutting):** security (IAM/RBAC/ABAC, encryption, secrets, DLP & masking, network) · administration & monitoring (workflow, pipeline, alerting, SLA, cost) · scalability & performance (auto scaling, elastic compute, partitioning, caching, HA & DR) · DevOps (CI/CD for pipelines, IaC, automated testing, Git, observability) · cost optimization (right-sizing, tiered storage, query optimization, lifecycle policy, usage analytics)
**Cloud / platform foundation (any hybrid environment):** cloud agnostic · scalable storage · high availability · disaster recovery · elastic services · global scale · "ManuReservices" [อ่านไม่ออก — ข้อความเพี้ยน] · pay-as-you-go
**Outcomes:** trusted data for decisions · real-time insights · operational excellence · risk & compliance assurance · scalable for future growth
**แถบล่าง:** "One integrated architecture. Trusted data. Intelligent agents. Real business impact." · ลายเซ็น "CJ Gill"

**โครงสร้างภาพ:** สามชั้นซ้อน — ชั้น agent (ม่วง) ด้านบนมีลูกศรลงไปยัง runtime และชั้นข้อมูล · ชั้นข้อมูลไหลซ้ายไปขวาเป็นกล่องลำดับ 1–6 · ชั้นฐานด้านล่างครอบทั้งหมด · ข้อความหลักอยู่ที่แถบม่วงบนสุด (agent ทำงานทั่ววงจรข้อมูล)

**ภาพเพิ่มอะไรที่ข้อความไม่มี:** ภาพ 1 ทำให้เห็นว่า ownership และ marketplace เป็นชั้นของตัวเองได้ · ภาพ 2 ทำให้เห็นว่า agent ต้องมีชั้น runtime, โปรโตคอล และ governance ของตัวเอง

### ตรวจข้อเท็จจริง
| ข้อความ | ผล | แหล่ง (ประเภท) |
|---|---|---|
| ภาพ 1: domain ownership, data product, self-service, federated governance เป็น "data mesh principle" | ✅ ยืนยัน — Zhamak Dehghani เสนอปี 2019 ที่ Thoughtworks ชื่อเต็มข้อสุดท้ายคือ federated *computational* governance | [dbt Labs](https://www.getdbt.com/blog/the-four-principles-of-data-mesh), [IBM](https://www.ibm.com/topics/data-mesh) (สื่อ/ผู้ขายที่น่าเชื่อถือ) |
| Medallion: Bronze ดิบ → Silver สะอาด → Gold พร้อมใช้ | ✅ ยืนยัน — Databricks ระบุว่าเป็น best practice ไม่ใช่ข้อบังคับ | [Databricks docs](https://docs.databricks.com/aws/lakehouse/medallion) (ต้นทาง) |
| ภาพ 2: AutoGen และ Semantic Kernel เป็น agent framework | ❌ ขัดกับแหล่ง — ทั้งสองตัวถูกแทนที่ด้วย Microsoft Agent Framework (README ของทั้งสอง repo, ตรวจ 2026-11-17) | [microsoft/autogen](https://github.com/microsoft/autogen), [microsoft/semantic-kernel](https://github.com/microsoft/semantic-kernel) (ต้นทาง) |
| ภาพ 2: Talend เป็นเครื่องมือ batch ingestion | ✅ ยังมีอยู่ แต่เป็นของ Qlik ตั้งแต่ พ.ค. 2023 | [Qlik press release](https://www.qlik.com/us/news/company/press-room/press-releases/qlik-acquires-talend) (ต้นทาง) |
| ภาพ 2: MCP และ A2A เป็นโปรโตคอลของ agent | ✅ ยืนยัน — MCP ถูกมอบให้ Agentic AI Foundation (Linux Foundation) ธ.ค. 2025; A2A มอบให้ Linux Foundation มิ.ย. 2025 (ว่าอยู่ภายใต้ AAIF แล้วหรือยัง แหล่งไม่ตรงกัน) | [InfoQ](https://www.infoq.com/news/2025/12/agentic-ai-foundation), [RCP Mag](https://rcpmag.com/Articles/2025/12/09/Linux-Foundation-Unites-Major-Tech-Firms.aspx) (สื่อ) |
| ภาพ 2: PurpleCube อยู่ทั้ง batch ingestion และ data quality (เน้นสี) | ✅ มีบริษัทจริง (PurpleCube AI, บริษัทแม่ Edgematics) เป็น data orchestration platform ขนาดเล็ก · การเน้นสีอาจเป็นการวางสินค้า (อนุมาน) | [Business Wire](https://www.businesswire.com/news/home/20230719848559/en/PurpleCube-Unified-Data-Orchestration-Platform-to-Replace-All-Legacy-Data-Integration) (ข่าวประชาสัมพันธ์) |
| ภาพ 2: Apache Storm, Azure Synapse | Storm ✅ ยัง active (v3.2.0, 2026-11-11) · Synapse ⚠️ ยังไม่ยืนยันจากต้นทาง (ดูหัวข้อตรวจความสดด้านล่าง) | [apache/storm](https://github.com/apache/storm) (ต้นทาง) |

### ตรวจความสดของเครื่องมือ (ตรวจ 2026-11-17 · ภาพไม่ระบุวันที่)
สถานะเปลี่ยนได้หลังวันตรวจ ผลตรวจบอกว่าเครื่องมือยังอยู่และชื่อถูกไหม ไม่ได้บอกว่าเหมาะกับองค์กร

**ใช้ไม่ได้แล้ว / ถูกแทนที่**
| ชื่อในภาพ | สถานะ | หลักฐาน | ผลต่อการใช้ |
|---|---|---|---|
| AutoGen (ภาพ 2) | ถูกแทนที่ กำลัง archive | README [microsoft/autogen](https://github.com/microsoft/autogen): ผู้ใช้ใหม่ให้ใช้ Microsoft Agent Framework, ไม่แนะนำ production · Agent Framework python-1.26.0 (2026-11-13) | ไม่เริ่มโปรเจกต์ใหม่ |
| Semantic Kernel (ภาพ 2) | ถูกแทนที่ | README [microsoft/semantic-kernel](https://github.com/microsoft/semantic-kernel): "Semantic Kernel is now Microsoft Agent Framework" (repo ยังมี commit 2026-11-13) | ของเดิมรันได้ ของใหม่ใช้ Agent Framework |
| Talend (ภาพ 2) | เปลี่ยนเจ้าของ + ตัวฟรีถูกยกเลิก | [Qlik ซื้อเสร็จ](https://www.qlik.com/us/news/company/press-room/press-releases/qlik-acquires-talend) (พ.ค. 2023) · [Talend Open Studio ยกเลิก 31 ม.ค. 2024](https://www.qlik.com/us/products/talend-open-studio) | ตัวฟรีใช้ไม่ได้ ตัวเสียเงินเป็น Qlik Talend |
| Great Expectations (ภาพ 2) | บางส่วนปิด | [GX Cloud ปิดสาธารณะ 1 มิ.ย. 2026 (FICO ซื้อ)](https://greatexpectations.io/blog/an-update-from-great-expectations/) · GX Core ยังพัฒนา มี Fivetran ดูแล (1.25.0, 2026-11-12) | ใช้ได้เฉพาะ GX Core |

**เปลี่ยนชื่อ**
| ชื่อในภาพ | ชื่อ / สถานะปัจจุบัน | หลักฐาน |
|---|---|---|
| SageMaker | Amazon SageMaker AI (3 ธ.ค. 2024) · "SageMaker" กลายเป็นแพลตฟอร์มรวม · ชื่อ API เดิม | [AWS docs](https://docs.aws.amazon.com/sagemaker/latest/dg/whatis.html) |
| Vertex AI | Gemini Enterprise Agent Platform ("evolution of Vertex AI") · วันเปิดตัว เม.ย. 2026 มาจากสื่อ | [Google docs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/overview) |
| Azure OpenAI | resource แบบ classic → อัปเกรดเป็น Foundry resource · แพลตฟอร์มชื่อ Microsoft Foundry · Assistants API ปิด 26 ส.ค. 2026 | [Microsoft Learn](https://learn.microsoft.com/en-us/azure/foundry/how-to/navigate-from-classic) |

**เปลี่ยนเจ้าของ**
| ชื่อในภาพ | เกิดอะไรขึ้น | หลักฐาน |
|---|---|---|
| Informatica | Salesforce ซื้อเสร็จ 18 พ.ย. 2025 | [Salesforce IR](https://investor.salesforce.com/news/news-details/2025/Salesforce-Completes-Acquisition-of-Informatica/default.aspx) |
| dbt (ภาพ 1) | Fivetran + dbt Labs ควบรวมเสร็จ 1 มิ.ย. 2026 · dbt Core ยัง open source | [dbt blog](https://www.getdbt.com/blog/fivetran-dbt-labs-complete-merger-to-create-the-data-infrastructure-for-trusted-ai-agents) |
| Langfuse | ClickHouse ซื้อ 16 ม.ค. 2026 · ยัง open source | [Langfuse blog](https://langfuse.com/blog/announcing-acquisition) |
| MCP | ย้ายไป Agentic AI Foundation (Linux Foundation) ธ.ค. 2025 | [InfoQ](https://www.infoq.com/news/2025/12/agentic-ai-foundation) (สื่อ) |

**เขียนผิด / อ่านไม่ออก:** "RAG (Retrieval Augmentation)" → Retrieval-Augmented Generation · "R..l-time", "Scala..le", "ManuReservices"

**ยังไม่ยืนยัน:** Azure Synapse — แหล่งรองว่ายังไม่ประกาศเลิกทั้งบริการ แต่ส่วนย่อยบางตัวเลิกแล้ว และการลงทุนใหม่อยู่ที่ Fabric (บล็อก Microsoft เปิดไม่ได้ 403) · PurpleCube — หาหลักฐานกิจกรรมปี 2026 ไม่เจอ

**ยังใช้ได้ (มี commit/release ใน GitHub เดือน พ.ย. 2026):** Apache Storm (v3.2.0, 2026-11-11) · Hudi · Debezium · Deequ · OpenLineage · DataHub · LangGraph · CrewAI · LlamaIndex · Chroma · pgvector · Qdrant · Milvus · Weaviate · Ray · MLflow · Delta Lake · Iceberg · Flink · Pulsar · MCP spec · A2A (Microsoft Foundry ระบุ A2A v1.0 GA)

**ยังไม่ได้ตรวจ (~50 ชื่อ):** บริการ cloud และเครื่องมือเชิงพาณิชย์รายใหญ่ เช่น Snowflake, BigQuery, Redshift, Databricks, Power BI, Tableau, Qlik, Looker, Kafka, Kinesis, Event Hubs, Glue, DMS, Striim, Collibra, Alation, Semarchy, Credo AI, watsonx.governance, Fiddler, Arize, Holistic AI, Pinecone, LangSmith, ผู้ให้บริการ LLM

**ใช้ต่ออย่างไร (ความเห็น):** เรียนรู้ — ใช้ได้ทั้งสองภาพ · ต้นแบบ — เลี่ยง AutoGen/Semantic Kernel และค้นเอกสารด้วยชื่อใหม่ · ใช้จริง — เลือกจากหมวด แล้วตรวจสถานะและเจ้าของปัจจุบันก่อน

### แหล่งอ้างอิง
- ภาพ 1: "Modern Self-Service Data Platform Architecture (AI-Ready)" — ผู้เขียนไม่ระบุ (ผู้ใช้แนบมา 2026-11-17)
- ภาพ 2: "End-to-End Enterprise Data Architecture with AI Agents" — ลายเซ็น CJ Gill (ผู้ใช้แนบมา 2026-11-17)
- ลิงก์ในตารางตรวจข้อเท็จจริงด้านบน (ค้นเมื่อ 2026-11-17)
