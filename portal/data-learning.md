---
title: Data — ดัชนีและเส้นทางเรียนรู้
description: จัดกลุ่มไฟล์ความรู้ด้าน data ตามลำดับเรียน ตั้งแต่ analytics, data platform, engineering, modeling, governance ไปจนถึง data สำหรับ AI
tags:
  - data
  - learning-path
---

# Data — ดัชนีและเส้นทางเรียนรู้

หน้านี้รวบรวมเอกสารที่เกี่ยวกับ data โดยตรงและเรื่องที่ต่อเนื่องไปถึง AI/data platform เรียงจากการตั้งคำถามทางธุรกิจ → อ่านและเตรียมข้อมูล → ออกแบบ platform/model → ทำให้เชื่อถือได้ → นำไปใช้กับ AI และตัวอย่างจริง

**วิธีใช้:** อ่านตาม Module 0–7 หากเริ่มจากศูนย์; หากมีพื้นฐานแล้ว ข้ามไปยังหมวดที่ตรงกับงานได้ ลิงก์ไปยังโน้ตหลักใช้ชื่อหน้า ส่วนสื่อภาพอยู่ท้ายหมวด

## เส้นทางเรียนที่แนะนำ

### Module 0 — เริ่มจากแผนที่และคำถาม

เข้าใจก่อนว่าข้อมูลจะช่วยให้ใครตัดสินใจอะไร

1. [Hub: Data Platform — แผนที่ภาพรวมของคลัง](../hubs/hub-data-platform.md)
2. [การวิเคราะห์ข้อมูล 4 แบบ: เกิดอะไร / ทำไม / จะเกิดอะไร / ควรทำอะไร](../notes/2026-12-08-four-types-of-data-analytics.md)
3. [Decision architecture — ข้อมูลจะมีค่าต่อเมื่อเปลี่ยนการตัดสินใจ](../notes/2026-11-19-decision-architecture-strategic-capability.md)

**อ่านต่อ:** [ศัพท์สถิติ 20 คำ](../notes/2026-12-08-twenty-statistics-terms.md) → [ตัวเลขเชื่อถือได้แค่ไหน](../notes/2026-12-08-statistics-number-pipeline-seven-ideas.md) → [ตัวอย่างงานนักวิเคราะห์ข้อมูล](../notes/2026-12-02-data-analyst-portfolio-retail-data-science.md)

### Module 1 — เข้าใจวงจรข้อมูลและ pipeline

ตามข้อมูลจากระบบต้นทาง ผ่านการรับเข้าและทำความสะอาด ไปจนถึงข้อมูลที่พร้อมใช้

1. [Modern data stack ผ่านออร์เดอร์เดียว](../notes/2026-12-04-data-stack-one-order-journey.md)
2. [เลือก data pipeline จากความสดของข้อมูล](../notes/2026-12-08-six-data-pipeline-types.md)
3. [Full load, Incremental, CDC หรือ Streaming](../notes/2026-12-08-ingestion-full-incremental-cdc-streaming.md)
4. [ทำความสะอาดข้อมูล 8 ขั้น](../notes/2026-12-08-data-cleaning-eight-steps.md)
5. [ETL vs ELT vs dbt](../notes/2026-12-03-etl-elt-dbt-what-changed.md)

**เป้าหมาย:** อธิบายได้ว่าข้อมูลมาจากไหน อัปเดตถี่แค่ไหน แก้ข้อมูลผิดอย่างไร และติดตามปัญหากลับไปถึงต้นทางได้อย่างไร

### Module 2 — ออกแบบ data platform และชั้นข้อมูล

เรียนรู้ว่าแต่ละชั้นทำหน้าที่อะไร และเลือกสถาปัตยกรรมให้ตรงกับข้อจำกัดจริง

1. [Modern data platform: Medallion, star schema และ semantic layer](../notes/2026-11-12-modern-data-platform-meaning-layers.md)
2. [Medallion architecture: Bronze → Silver → Gold](../notes/2026-11-12-databricks-medallion-architecture-guide.md)
3. [Gold layer ต้องเริ่มจาก use case](../notes/2026-11-11-medallion-gold-layer-use-case.md)
4. [ตัวอย่าง enterprise lakehouse บน Google Cloud](../notes/2026-11-17-gcp-lakehouse-reference-architecture.md)
5. [เปรียบเทียบชั้น data engineering บน AWS, Azure และ GCP](../notes/2026-12-08-data-engineering-architecture-aws-azure-gcp.md)
6. [รูปแบบ OneLake และการแบ่งปันข้อมูล](../notes/2026-11-11-onelake-five-architecture-patterns.md)

**อ่านต่อ:** [Medallion: กติกา ข้อผิดพลาด และวิวัฒนาการ](../notes/2026-11-17-medallion-architecture-three-infographics.md)

### Module 3 — สร้าง model และความหมายร่วม

จัดโครงสร้างข้อมูลให้ตอบคำถามธุรกิจได้ และให้คนต่างทีมเข้าใจ metric ตรงกัน

1. [Data modelling & architecture wheel](../notes/2026-11-23-data-modelling-architecture-wheel.md)
2. [Data modelling 18 แบบใน 6 ตระกูล](../notes/2026-12-08-data-modelling-18-patterns-six-families.md)
3. [Anatomy of a data product](../notes/2026-12-04-anatomy-of-a-data-product.md)
4. [Context, ontology และ semantic layer](../notes/2026-11-12-context-ontology-semantic-layer.md)
5. [Ontology vs taxonomy vs knowledge graph vs semantic layer](../notes/2026-11-24-ontology-taxonomy-knowledge-graph-semantic-layer.md)
6. [Semantic model · ontology · knowledge graph](../notes/2026-12-01-semantic-model-ontology-knowledge-graph.md)
7. [จาก data model สู่ knowledge graph](../notes/2026-12-07-data-models-to-knowledge-graphs-agentic-ai.md)
8. [ฐานข้อมูล 9 แบบที่อยู่ใต้ระบบ GenAI](../notes/2026-12-04-genai-databases-nine-types.md)
9. [ข้อผิดพลาดที่พบบ่อยในการออกแบบ ontology](../notes/2026-12-08-ontology-modeling-anti-patterns.md)

### Module 4 — วาง ownership และขยายการใช้ข้อมูล

เข้าใจว่าใครเป็นเจ้าของข้อมูลและแพลตฟอร์มกลางช่วยหลาย domain อย่างไร

1. [Data fabric vs data mesh vs knowledge graph](../notes/2026-11-17-data-fabric-mesh-knowledge-graph.md)
2. [End-to-end data mesh](../notes/2026-12-02-end-to-end-data-mesh-architecture.md)
3. [Self-service data platform และ AI agents](../notes/2026-11-17-self-service-data-platform-ai-agents.md)
4. [Data product: เจ้าของ ผู้ใช้ สัญญา และคุณภาพ](../notes/2026-12-04-anatomy-of-a-data-product.md)

### Module 5 — ทำให้ข้อมูลตรวจสอบและเชื่อถือได้

กำหนดเจ้าของ กติกาคุณภาพ ที่มา และหลักฐานก่อนใช้ข้อมูลตัดสินใจ

1. [Data governance: 14 หัวข้อ](../notes/2026-11-24-data-governance-14-topics-ai-era.md)
2. [Data governance: 14 capabilities ที่เชื่อมกัน](../notes/2026-12-08-data-governance-14-capabilities-connected.md)
3. [Reference data vs master data และมาตรฐานข้อมูล](../notes/2026-12-02-reference-master-data-ai-standards-guardrails-privacy.md)
4. [Lineage, provenance และ trust controls](../notes/2026-11-23-ai-data-lineage-provenance-trust.md)
5. [ตาม KPI ผ่าน data lineage](../notes/2026-12-08-how-data-lineage-works-net-revenue.md)
6. [ใครเป็นเจ้าของข้อมูลและ AI governance](../notes/2026-11-12-ai-governance-raci-who-owns-ai.md)
7. [ต่อยอด data governance ไปสู่ AI governance](../notes/2026-12-03-data-governance-to-ai-governance.md)
8. [Data governance ไปสู่ AI governance: 5 upgrades](../notes/2026-12-08-data-to-ai-governance-five-upgrades.md)

### Module 6 — เชื่อม data เข้ากับ AI

ทำความเข้าใจว่าข้อมูล บริบท และความหมายส่งผลต่อคุณภาพของ AI อย่างไร

1. [Data engineering vs AI engineering](../notes/2026-12-01-data-engineering-vs-ai-engineering.md)
2. [ทักษะ · context · data architecture](../notes/2026-12-02-ai-skills-context-engineering-data-architecture.md)
3. [ชนิดของ context ที่ AI agent ใช้](../notes/2026-11-12-ai-agent-context-types.md)
4. [RAG pipeline 8 ขั้น](../notes/2026-11-17-visualizing-rag-pipeline.md)
5. [จุดที่ข้อมูลอาจรั่วใน AI องค์กร](../notes/2026-11-17-enterprise-ai-data-leak-points.md)
6. [Context graph: เชื่อม data stack กับ work stack](../notes/2026-12-08-context-graph-what-how-why.md)
7. [ทำไม AI agents ต้องใช้ enterprise ontology ร่วมกัน](../notes/2026-12-03-shared-enterprise-ontology-agents.md)
8. [เตรียมข้อมูลให้ Enterprise AI: readiness และช่องว่างก่อน production](../notes/2026-12-08-enterprise-ai-data-readiness-lineage-medallion.md)

### Module 7 — ฝึกกับตัวอย่างและชิ้นงาน

ใช้ตัวอย่างสาธิตเพื่อเห็นการเชื่อมข้อมูลตั้งแต่ต้นทางถึงการตัดสินใจ

1. [Sales data readiness demo](../notes/2026-11-12-sales-e2e-readiness-example.md) — ข้อมูลสมมติ
2. [Retail sales case study](../notes/2026-12-01-case-study-retail-sales-ai-value-realization.md) — กรณีศึกษาจากข้อมูลสมมติ
3. [Sales end-to-end example](../examples/sales-e2e/README.md)
4. [Sales demo report](../examples/sales-e2e/report.md)
5. [dbt Sales project](../examples/sales-e2e/dbt_sales/README.md)
6. [Client data template](../examples/client-data-template/README.md)
7. [AP Invoice Matching Pilot Pack](../examples/th8-ap-invoice-reconciliation/TH8-AP-Pilot-Pack.md)

**หมายเหตุ:** ตัวอย่างและ metric ใน demo เป็นข้อมูลสาธิต ไม่ใช่ผลลัพธ์จากลูกค้าจริง

## สื่อภาพและไฟล์ประกอบ

### Analytics และสถิติ
- [การวิเคราะห์ข้อมูล 4 แบบ](../assets/2026-12-08-four-types-of-data-analytics-th8.html)
- [ศัพท์สถิติ 20 คำ](../assets/2026-12-08-twenty-statistics-terms-th8.html)
- [ตัวเลขเชื่อถือได้แค่ไหน](../assets/2026-12-08-statistics-number-pipeline-seven-ideas-infographic.html)
- [Data analyst portfolio](../assets/analyst-portfolio-infographic.html)

### Pipeline, platform และ data engineering
- [Data stack ผ่านออร์เดอร์เดียว](../assets/2026-12-04-data-stack-order-infographic.html)
- [Data pipeline 6 แบบ](../assets/2026-12-08-six-data-pipeline-types-infographic.html)
- [เลือกวิธี ingestion](../assets/2026-12-08-ingestion-full-incremental-cdc-streaming-th8.html)
- [Data cleaning 8 ขั้น](../assets/2026-12-08-data-cleaning-eight-steps-th8.html)
- [ETL, ELT และ dbt](../assets/etl-elt-dbt-infographic.html)
- [Data platform](../assets/data-platform-infographic.html)
- [Medallion architecture](../assets/medallion-rules-infographic.html)
- [Data engineering บนสาม cloud](../assets/2026-12-08-data-engineering-architecture-aws-azure-gcp-th8.html)
- [GCP lakehouse](../assets/gcp-lakehouse-infographic.html)

### Modeling, semantics และ governance
- [Data modelling 18 แบบ](../assets/2026-12-08-data-modelling-18-patterns-six-families-th8.html)
- [Data modelling architecture wheel](../assets/data-modelling-architecture-wheel.html)
- [Anatomy of a data product](../assets/anatomy-of-a-data-product-infographic.html)
- [Semantic · ontology · knowledge graph](../assets/semantic-ontology-kg-infographic.html)
- [Data mesh](../assets/data-mesh-infographic.html)
- [Data governance 14 capabilities](../assets/2026-12-08-data-governance-14-capabilities-connected-th8.html)
- [Data governance to AI governance](../assets/2026-12-08-data-to-ai-governance-five-upgrades-th8.html)
- [Data lineage for net revenue](../assets/2026-12-08-how-data-lineage-works-net-revenue-th8.html)

## เอกสารอ้างอิงเสริม

- [Self-service data platform และ agents](../notes/2026-11-17-self-service-data-platform-ai-agents.md)
- [Enterprise context fabric](../notes/2026-11-17-enterprise-context-fabric.md)
- [ใช้ Claude Code ช่วยงาน data engineering](../notes/2026-11-16-claude-code-data-engineer.md)
- [บทบาท data และ AI](../notes/2026-12-03-data-ai-roles-2027.md)
- [เส้นทางอาชีพด้าน data](../notes/2026-12-03-five-pillars-modern-data-career.md)
- [Glossary](../glossary.md) — ค้นคำว่า Data product, Data lineage, Medallion, Semantic layer, Data mesh, CDC และคำอื่น

## ขอบเขตของรายการ

รายการนี้รวมโน้ตหลักใน `notes/`, แผนที่ใน `hubs/`, ตัวอย่างใน `examples/` และสื่อที่เกี่ยวข้องโดยตรงใน `assets/` ไม่รวมไฟล์ vendor/runtime เช่น `.venv/`, `target/`, cache หรือไฟล์ build เพื่อให้เส้นทางเรียนไม่ปนกับ dependency ของเครื่องมือ

