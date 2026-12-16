---
title: Hub — Data Platform
type: hub
updated: 2026-12-16
tags: [#hub, #data-architecture, #AI-ready-data]
---

# Hub — Data Platform

**หัวข้อนี้คืออะไร:** ทำให้ข้อมูลองค์กรมีที่มา มีความหมายเดียว และมีเจ้าของ จนทั้งคนและ AI ใช้ตัวเลขชุดเดียวกันได้ ตั้งแต่หลักการ (medallion, star schema, semantic layer, ontology, context) ไปจนถึงตัวอย่างที่รันได้และเครื่องมือ

**ประโยคปิดของทั้งหัวข้อ:** ข้อมูลที่ AI ใช้ได้ไม่ได้เกิดจากเครื่องมือ แต่เกิดจากการทำให้ทุกตัวเลขมีที่มา มีความหมายเดียว และมีเจ้าของ เครื่องมือแค่ทำให้ตรวจสอบได้ทุกวัน

**ตัวอย่างที่ใช้ตลอดเรื่อง:** ลูกค้า M001 ซื้อหน้าร้านและบนเว็บ — ตามใบเสร็จชิ้นเดียวผ่านทุกชั้น

**Infographic:** [data-platform-infographic.html](../assets/data-platform-infographic.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่)

## ภาพรวม — 5 คำถาม 5 แนวคิด
| คำถาม | แนวคิด | อยู่ตรงไหน |
|---|---|---|
| ข้อมูลกลั่นมาแค่ไหน | Medallion (Bronze → Silver → Gold) | แกนตั้ง: คุณภาพ |
| วางรูปยังไง | Star schema | รูปร่างของ Gold |
| ตัวเลขนับยังไง | Semantic layer | ชั้นสูตรเหนือ Gold |
| สิ่งต่าง ๆ เกี่ยวกันยังไง | Ontology | แกนข้าง: ความหมาย |
| หมายถึงอะไร เชื่อได้แค่ไหน | Context (catalog) | แกนข้าง: ความหมาย |

**คำช่วยจำ:** "กลั่นแค่ไหน · วางรูปยังไง · นับยังไง · เกี่ยวกันยังไง · หมายถึงอะไร"

## ลำดับการอ่านที่แนะนำ (เส้นเรื่อง 7 ขั้น)
1. **ปัญหา — ทำไมสำคัญ:** [[2026-11-11-ai-enterprise-pilot-to-value-gap]] (AI ติด pilot เพราะข้อมูลไม่พร้อม ไม่มีเจ้าของ) · AOV สองค่าใน dashboard ตัวอย่างของ [[2026-11-11-medallion-gold-layer-use-case]] — "ปัญหาไม่ได้อยู่ที่ AI หรือ dashboard แต่อยู่ที่ข้อมูลยังไม่มีความหมายร่วมกัน"
2. **แผนที่ภาพรวม:** [[2026-11-12-modern-data-platform-meaning-layers]] — 5 คำถาม และคำถามเดียวผ่านทุกชั้น
3. **แกนตั้ง — คุณภาพและรูปร่าง:**
   - [[2026-11-12-databricks-medallion-architecture-guide]] — Bronze เก็บครบ · Silver ทำให้ถูก (ห้ามดึงตรง, quarantine) · Gold ทำให้ใช้ · ความสดคือต้นทุน
   - [[2026-11-11-medallion-gold-layer-use-case]] — Gold นิยามด้วย use case, ออกแบบตาม business process
   - [[2026-11-17-medallion-architecture-three-infographics]] — สามภาพ infographic: กติกาแต่ละชั้น ความผิดพลาดที่พบบ่อย คำถามสัมภาษณ์ และวิวัฒนาการ data architecture
4. **แกนข้าง — ความหมายร่วม:**
   - [[2026-11-12-context-ontology-semantic-layer]] — หมายถึงอะไร · เกี่ยวกันยังไง · นับยังไง
   - [[2026-11-12-ai-agent-context-types]] — agent รู้เท่าที่จำเป็น ใช้เฉพาะของที่ certified
   - [[2026-11-17-enterprise-context-fabric]] — Context fabric: ใช้ AI เฉพาะงานที่ต้องคิด ส่งบริบทเท่าที่จำเป็น เปลี่ยนโมเดลได้
5. **ขยายระดับองค์กร:**
   - [[2026-11-11-onelake-five-architecture-patterns]] — ต่อ · กลั่น · แบ่ง · รวม · แชร์ (data mesh ให้ domain เป็นเจ้าของ)
   - [[2026-11-17-self-service-data-platform-ai-agents]] — สองภาพ reference: self-service + data mesh (เจ้าของ, marketplace) และ AI agents บน data platform (agent 6 ตัว, runtime, AI governance)
   - [[2026-11-11-integration-architecture-design-for-failure]] — ข้อมูลที่วิ่งเพื่อทำธุรกรรม ต่างจากข้อมูลเพื่อวิเคราะห์ แต่ใช้หลักเดียวกัน: ไม่ทิ้งของเสียเงียบ (quarantine ≈ DLQ)
6. **พิสูจน์ด้วยของจริง:** [[2026-11-12-sales-e2e-readiness-example]] — ตาม M001 ผ่านทุกชั้น, ตัวตรวจ 88 → 99/99, dbt project ที่ CI ล้มเมื่อ metric ไม่มีเจ้าของ — "ส่วนที่ขาดคือการตัดสินใจของคน ไม่ใช่โค้ด"
7. **ทำให้อยู่ได้จริง:**
   - เครื่องมือ: Fabric + dbt + Git + Power BI semantic model (ทางเลือก: Databricks) — ระบบน้อยที่สุด ทุกอย่างเป็นโค้ด (รายละเอียดใน README ของ [dbt_sales](../examples/sales-e2e/dbt_sales/README.md))
   - [[2026-11-12-ai-governance-raci-who-owns-ai]] — ทุก metric และตาราง Gold มีเจ้าของ
   - [[2026-11-12-architecture-lifecycle-management]] — data product มีวงจร: อนุมัติ → ใช้ → เฝ้าดู → ปลดระวาง
   - [[2026-11-11-how-a-bank-works-interview]] — บริบทกำกับดูแล: PDPA, แนวทาง AI ของ ธปท., Your Data → ต้องมี lineage, masking, audit
   - [[2026-11-13-thai-5b-enterprise-ops-systems-ai-readiness]] — ระบบขั้นต่ำ (ERP · data platform · workflow) และ 6 จุดเตรียมพร้อม AI สำหรับองค์กรขนาดกลาง
   - แผน 90 วัน: เลือก process เดียว (การขาย) ทำครบห้าชั้น ให้ตัวตรวจผ่านใน CI แล้วค่อยขยาย
8. **ทีม data ใช้ AI ทำงานประจำ:** [[2026-11-16-claude-code-data-engineer]] — profile source ก่อนสร้าง · incident log เป็นความจำร่วม · metadata จากหลักฐาน · เก็บวิธีทำเป็น skill
- [[2026-11-17-gcp-lakehouse-reference-architecture]] — Enterprise lakehouse บน Google Cloud — Bronze / Silver (Iceberg + Data Vault) / Gold (BigQuery)
- [[2026-11-17-data-fabric-mesh-knowledge-graph]] — Data fabric vs data mesh vs knowledge graph — ทางไหล เจ้าของ ความหมาย
- [[2026-11-23-data-modelling-architecture-wheel]] — Data modelling & architecture wheel — 10 วิธีไม่ได้แข่งกัน แยกเป็นหน้าตา · ที่เก็บ · ขั้นกลั่น · เจ้าของ แล้วใช้ร่วมกันในระบบเดียว
- [[2026-11-24-data-governance-14-topics-ai-era]] — - [[2026-11-24-data-governance-14-topics-ai-era]] — Data governance 14 เรื่อง: ฐานเดิม 8 เรื่อง กับชั้นใหม่ยุค AI 6 เรื่อง — ชั้นบนพึ่งชั้นล่าง เริ่มทีละ domain
- [[2026-11-24-ai-build-order-pilot-production-scale]] — ลำดับสร้าง AI: semantic layer และ DQ อยู่ใน stage scale เพราะต้องรอเจ้าของ domain
- [[2026-11-24-ontology-taxonomy-knowledge-graph-semantic-layer]] — - [[2026-11-24-ontology-taxonomy-knowledge-graph-semantic-layer]] — Ontology vs taxonomy vs knowledge graph vs semantic layer: กติกา · ต้นไม้ · กระดานคะแนน · สูตร
- [[2026-11-30-ontology-driven-ai-reference-architecture]] — สถาปัตยกรรม AI ที่ขับเคลื่อนด้วย Enterprise Ontology — จากข้อมูล สู่ความหมาย สู่ผลทางธุรกิจ
- [[2026-12-01-semantic-model-ontology-knowledge-graph]] — เลข · หมาย · โยง: semantic model ดูแลตัวเลข ontology ให้ความหมาย knowledge graph โยงของจริง
- [[2026-12-01-data-engineering-vs-ai-engineering]] — Data vs AI engineering: วงเดียวกัน สร้าง · พัง · คุม · ดู · ตอบ · ปรับ — AI ดีไม่ได้ถ้าข้อมูลไม่ดี
- [[2026-12-02-end-to-end-data-mesh-architecture]] — End-to-End Data Mesh: 4 โดเมน, data product, reuse ข้ามโดเมน, catalog, self-serve platform
- [[2026-12-02-data-analyst-portfolio-retail-data-science]] — พอร์ตนักวิเคราะห์ 5 โปรเจกต์ + data science เบื้องหลัง Black Friday
- [[2026-12-02-reference-master-data-ai-standards-guardrails-privacy]] — ข้อมูลสะอาด กติกาชัด ด่านต่อกัน: reference vs master data · มาตรฐาน AI หกตัว · guardrails แปดด่าน · privacy 50 ข้อ (ตัวอย่างแชตบอทสินเชื่อ)
- [[2026-12-03-kafka-consumption-patterns]] — Kafka consumption patterns หกแบบ: ขยาย ลำดับ กู้คืน commit
- [[2026-12-03-etl-elt-dbt-what-changed]] — ETL → ELT → dbt: แปลงที่ไหน ใครเป็นเจ้าของ
- [[2026-12-03-descriptive-predictive-prescriptive]] — วิเคราะห์สามแบบจากข้อมูลชุดเดียว: hindsight · foresight · decision
- [[2026-12-03-data-ai-roles-2027]] — ห้าบทบาทข้อมูลและ AI ปี 2027: ทักษะและเครื่องมือ
- [[2026-12-03-five-pillars-modern-data-career]] — ห้าเสาของอาชีพข้อมูลและตำแหน่งในแต่ละเสา
- [[2026-12-04-anatomy-of-a-data-product]] — Anatomy of a data product — เจ้าของ คนใช้ สัญญา สถานะคุณภาพ
- [[2026-12-04-genai-databases-nine-types]] — GenAI Databases — ฐานข้อมูล 9 แบบ เลือกตามงาน
- [[2026-12-04-data-stack-one-order-journey]] — Modern data stack ผ่านออร์เดอร์เดียว — หกขั้นจาก app DB ถึง dashboard และโมเดล AI
- [[2026-12-07-ai-first-architecture-five-layers]] — AI-First Architecture ห้าชั้น (LuMay AI): วางชั้นความหมาย data product และฐานรากกำกับไว้ใต้ AI
- [[2026-12-07-data-models-to-knowledge-graphs-agentic-ai]] — จาก data model สู่ knowledge graph: ห้าชั้นที่ทำให้ agent เข้าใจความสัมพันธ์ของธุรกิจ (เคลมประกัน)
- [[2026-12-08-six-data-pipeline-types]] — Data pipeline หกแบบ: เลือกตามว่าข้อมูลต้องสดแค่ไหน และผสมหลายแบบในแพลตฟอร์มเดียว
- [[2026-12-08-ingestion-full-incremental-cdc-streaming]] — ต้นไม้ตัดสินใจ Full load / Incremental / CDC / Streaming: ถามเรื่องการลบก่อนความเร็ว
- [[2026-12-08-data-governance-14-capabilities-connected]] — Data governance หนึ่งกรอบ: 14 ความสามารถใน 5 ขั้น และบทบาท AI ทุกขั้น
- [[2026-12-08-data-to-ai-governance-five-upgrades]] — ต่อยอด data governance เป็น AI governance ห้าข้อ ไม่ต้องตั้งหน่วยงานใหม่
- [[2026-12-08-data-modelling-18-patterns-six-families]] — Data modelling techniques: 18 แบบใน 6 ตระกูล เลือกตามคำถามที่ข้อมูลต้องตอบ
- [[2026-12-08-data-cleaning-eight-steps]] — ล้างข้อมูลทีละขั้น: แปดขั้นก่อนทำ dashboard
- [[2026-12-08-ontology-modeling-anti-patterns]] — ontology พลาดตรงไหนบ่อย: โลกเปิด · แยกให้ชัด · หยุดแล้วให้ reasoner ตรวจ
- [[2026-12-08-statistics-number-pipeline-seven-ideas]] — ตัวเลขเชื่อได้แค่ไหน: สี่ขั้น เจ็ดความคิด สองคำถาม
- [[2026-12-08-future-of-data-analytics]] — อนาคตงานนักวิเคราะห์: รู้เครื่องมือ ขายด้วยความรู้ธุรกิจ
- [[2026-12-08-analytics-engineering-six-skills]] — Analytics engineering หกทักษะ: ตกลงนิยาม → model เดียว → ตรวจสี่ข้อ → ร่องรอย → pipeline รันเอง → ออกแบบจากการตัดสินใจ
- [[2026-12-08-how-data-lineage-works-net-revenue]] — Data lineage ทำงานอย่างไร: ตาม KPI หนึ่งตัวห้าชั้น upstream/downstream ถึงระดับคอลัมน์
  - แผนภาพกดดูได้ รวม lineage + cleaning: [Lineage + Cleaning Map](../assets/2026-12-08-lineage-cleaning-step-map.html) · [ลิงก์ artifact](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-08-lineage-cleaning-step-map.html) — ไล่ Net Revenue 95,000 บาท ผ่าน 8 ชั้น 8 ขั้น
- [[2026-12-08-data-engineering-architecture-aws-azure-gcp]] — Data engineering บนสามคลาวด์: ห้าชั้นเหมือนกัน ชื่อบริการต่างกัน
- [[2026-12-08-four-types-of-data-analytics]] — สี่แบบของการวิเคราะห์: เลือกจากคำถาม แต่ละแบบสิบขั้น
- [[2026-12-08-twenty-statistics-terms]] — ศัพท์สถิติ 20 คำ จัดเป็นสี่กลุ่มตามคำถาม
- [[2026-12-08-data-warehouse-vs-lakehouse]] — Warehouse vs Lakehouse: ล้างก่อนเก็บ หรือเก็บก่อนแล้วค่อยล้าง · เลือกตามงาน ไม่ใช่ตามชื่อ
- [[2026-12-08-analytics-engineering-eleven-concepts]] — Analytics engineering 11 คำ — ที่เดียว-ดิบก่อน-เป็นชั้น · grain + test + lineage · incremental · orchestration · นิยามเลขครั้งเดียว
- [[2026-12-09-nine-concepts-ai-ready-data]] — 9 แนวคิดข้อมูลพร้อมใช้กับ AI — ค้นได้ · ค้นถูกและสด · ตรวจได้และปลอดภัย (Abhisek Sahu)
- [[2026-12-13-life-sciences-reference-architecture-climb]] — **Life Sciences Reference Architecture (Climb):** หกชั้นที่ทุกโครงการ AI ต่อยอดฐานเดียวกัน
- [[2026-12-13-ai-driven-adaptive-backfill]] — Adaptive backfill — agent เลือกวิธีกู้ ด่าน policy คุม Dagster เฝ้าดู
- [[2026-12-13-lakehouse-delta-lake-transaction-layer]] — Lakehouse + Delta Lake — ชั้น transaction ไม่ได้ทำให้ข้อมูลถูก
- [[2026-12-13-active-metadata-control-plane]] — Active metadata — metadata ที่คุม production ไม่ใช่แค่จดบันทึก
- [[2026-12-13-medallion-sales-pipeline]] — Medallion ใน pipeline ข้อมูลขาย — ทำไมต้องครบสามชั้น
- [[2026-12-13-data-engineering-on-aws-core-services]] — Data Engineering บน AWS: 8 บริการหลักต่อกันเป็นห้างาน + ตัวเทียบ Azure/GCP
- [[2026-12-13-gold-is-not-the-finish-line]] — Gold ไม่ใช่เส้นชัย: หกรูปแบบการใช้ข้อมูลหลัง Gold
- [[2026-12-13-data-governance-whole-framework-rings]] — Data governance ห้าวง: decision authority คือแกน
- [[2026-12-13-azure-aws-open-source-de-toolkit]] — Azure vs AWS vs Open Source — แปดงานเดียวกัน ต่างที่ชื่อและคนดูแล
- [[2026-12-13-end-to-end-data-engineering-18-lessons]] — End-to-end data engineering 18 บท — วงจรห้าขั้นกับ undercurrents ตัวอย่าง FoodCo
- [[2026-12-15-ontology-evolution-meaning-to-action]] — วิวัฒนาการ ontology: ความหมาย → เดินกราฟ → ตัดสิน → ลงมือ และคำถามว่าสร้างอะไรก่อน
- [[2026-12-16-ontology-agentic-rag-vs-agentic-rag]] — Ontology agentic RAG: ผูกความหมายก่อนค้น ตรวจ query ก่อนรัน
- [[2026-12-16-ontology-grows-from-data-model-narrow-waist]] — Ontology งอกจากเอวคอดของ data model: grain · keys · cardinality · lineage ก่อนชั้นความหมาย
- [[2026-12-16-testing-data-pipelines-seven-layers]] — ทดสอบ data pipeline 7 ชั้น: รันได้ · เชื่อได้ · กู้ได้
- [[2026-12-16-twelve-data-architectures-where-context-lives]] — 12 สถาปัตยกรรมข้อมูลสำหรับ AI: แต่ละแบบทำให้ context บางชนิดหยิบง่าย
- [[2026-12-16-fractal-business-ontology-okr-to-operations]] — Fractal Business Ontology: event จากงานประจำวันไหลกลับไปที่ OKR

## หลักการ ↔ ของจริง
| หลักการ | เห็นตรงไหนในตัวอย่าง |
|---|---|
| Bronze เก็บครบ ย้อนตรวจได้ | seed `bronze/` (ยังขาด metadata ที่มา) |
| Silver ทำให้ถูก ไม่ทิ้งเงียบ | ตัดใบเสร็จซ้ำ R1002, เวลาไทย W2002, hash PII (ยังขาด quarantine) |
| Gold ตาม business process | sales star + conformed dimension |
| SCD2 | M001 เปลี่ยนจาก Silver เป็น Gold วันที่ 15 ต.ค. |
| Metric ที่เดียว | AOV เก่า 550.91 vs ใหม่ 459.35 + ตัวตรวจจับสูตรซ้ำ |
| Context ตามคนถาม | glossary: "ยอดขาย" ของผู้บริหาร = net_sales |
| มีเจ้าของ | CI ล้มเมื่อ metric ไม่มีเจ้าของ |
| เชื่อได้ทางบัญชี | test กระทบยอด net_sales กับ SAP GL |
| AI ใช้เฉพาะของที่ certified | `ai_usage_policy` + meta `certified` |

## เล่าให้ใครฟัง เริ่มตรงไหน
| คนฟัง | ลำดับ | ข้าม / ย่อ | เวลา |
|---|---|---|---|
| ผู้บริหาร | 1 → 2 → ผลตัวตรวจ (88 → 99) → 7 แผน 90 วัน | star schema, dbt | 10–15 นาที |
| Architect / ลูกค้าที่จะทำ | 1–7 ครบ | — | 45–60 นาที |
| วิศวกรข้อมูล | 6 → 3–4 → 7 เครื่องมือ | ข้อ 1 เหลือหนึ่งประโยค | workshop ครึ่งวัน |
| สัมภาษณ์งาน | 2 → 6 (ตาม M001) → ช่องว่างที่เหลือ | OneLake | 3–5 นาที |

## ศัพท์หลักของหัวข้อนี้
[[glossary#Medallion architecture]] · [[glossary#Gold layer]] · [[glossary#Grain]] · [[glossary#Star schema (Fact / Dimension)]] · [[glossary#Conformed dimension]] · [[glossary#Slowly Changing Dimension (SCD)]] · [[glossary#Semantic layer]] · [[glossary#Ontology]] · [[glossary#Context engineering]] · [[glossary#Data catalog / Lineage]] · [[glossary#Certified dataset]] · [[glossary#Quarantine table]] · [[glossary#Ingestion metadata / Provenance]] · [[glossary#Data mesh]] · [[glossary#Self-serve data platform]] · [[glossary#Data marketplace]] · [[glossary#Change Data Capture (CDC)]] · [[glossary#Feature store]]

## งานที่ยังค้าง
- ตัวอย่าง dbt ยังขาด 3 จุดตามคู่มือ Databricks: metadata ที่มาใน Bronze, quarantine แทน inner join ใน `return_line`, การรับข้อมูลที่มาช้า
- macro ฝั่ง Fabric (T-SQL) และ adapter `dbt-fabric` ยังไม่ได้ทดสอบกับ Fabric จริง
- ยังไม่ได้สร้าง Power BI semantic model (TMDL) จากสเปก `semantic/sales_metrics.yaml`

## คำถามที่ยังค้าง
- materialized view ใน Gold กับ semantic layer จะใช้สูตรจากที่เดียวกันได้ยังไงในทางปฏิบัติ
- ใครจ่ายและใครเป็นเจ้าของฐานกลาง เมื่อหลาย domain ใช้ร่วมกัน

## หัวข้อที่เกี่ยวข้อง
[[hub-enterprise-architecture]] · [[hub-ai-adoption]] · [[hub-system-design]] · [[hub-banking]] · [[hub-my-positioning]]
