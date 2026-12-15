---
title: ETL vs ELT vs dbt — What Actually Changed? จากย้ายข้อมูล สู่ขยาย สู่ข้อมูลที่เชื่อได้
source: "ETL vs ELT vs dbt — What Actually Changed?" (ภาพ + โพสต์ LinkedIn) — Sumit Gupta (@sumonigupta) — ลิงก์ไม่ระบุ
source_date: unknown
captured: 2026-12-03
type: infographic
tags: [#ETL, #ELT, #dbt, #analytics-engineering, #modern-data-stack, #data-quality]
related: [[2026-11-12-databricks-medallion-architecture-guide]], [[2026-11-17-medallion-architecture-three-infographics]], [[2026-11-17-self-service-data-platform-ai-agents]], [[2026-12-03-kafka-consumption-patterns]], [[2026-12-01-semantic-model-ontology-knowledge-graph]], [[2026-12-03-descriptive-predictive-prescriptive]], [[2026-12-03-five-pillars-modern-data-career]], [[2026-12-08-analytics-engineering-six-skills]], [[2026-12-08-how-data-lineage-works-net-revenue]], [[2026-12-08-analytics-engineering-eleven-concepts]]
---

# ETL vs ELT vs dbt — What Actually Changed? จากย้ายข้อมูล สู่ขยาย สู่ข้อมูลที่เชื่อได้

**Infographic:** [etl-elt-dbt-infographic.html](../assets/etl-elt-dbt-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://claude.ai/artifact/1u4pTmDnYGArvowCA5biLv) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

**Replica:** [etl-elt-dbt-replica.html](../assets/etl-elt-dbt-replica.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://claude.ai/artifact/GemYGn3Xc3SAKhESLJesZH) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

> **คำถามที่เรื่องนี้ตอบ:** ทีมข้อมูลกำลังจะย้ายขึ้น cloud ควรเลิก ETL ไหม แล้ว dbt ที่ทุกคนพูดถึงมาแทนอะไร

## เข้าใจใน 2 นาที
ค้าปลีก modern trade แห่งหนึ่งทำรายงานยอดขายรายสาขาทุกเช้า เดิมใช้ ETL (ดึงข้อมูล → แปลงในเครื่องมือภายนอก → โหลดเข้าคลังข้อมูล) งานแปลงทั้งหมดอยู่ในเครื่องมือที่ทีม data engineer ดูแลคนเดียว ฝ่ายขายอยากเพิ่มมิติ "ยอดขายต่อโปรโมชัน" ต้องรอคิวสามสัปดาห์ และเมื่อตัวเลขสองรายงานไม่ตรงกัน ไม่มีใครตามได้ว่าคำนวณมาจากไหน (ตัวอย่างสมมติ)

แก่นของภาพคือสามวิธีนี้ไม่ได้ต่างกันแค่ลำดับตัวอักษร มันต่างกันที่ "แปลงข้อมูลที่ไหน" และ "ใครเป็นเจ้าของการแปลง" ETL แปลงก่อนเข้าคลัง ELT (ดึง → โหลดข้อมูลดิบ → แปลงในคลัง) ใช้พลังของ cloud warehouse แปลงหลังโหลด ส่วน dbt คือเครื่องมือทำขั้น T ใน ELT ให้เป็นโมเดล SQL ที่แยกชิ้น ทดสอบได้ และเห็นสายที่มา เหมือนครัวที่เปลี่ยนจากหั่นผักนอกร้านแล้วส่งเข้ามา เป็นรับวัตถุดิบดิบเข้าครัวใหญ่ก่อน แล้วสุดท้ายเขียนสูตรอาหารเป็นมาตรฐานที่ทุกคนตรวจได้

### 3 เรื่องที่ต้องจำ
1. **ETL → ELT คือการย้ายที่แปลง** — เมื่อพื้นที่เก็บถูกและ compute ขยายได้ การโหลดข้อมูลดิบไว้ก่อนแล้วแปลงในคลังทำให้แปลงใหม่ได้โดยไม่ต้องดึงซ้ำ · ในฉากของเรา: ข้อมูลขายดิบทุกบิลอยู่ในคลัง จะเพิ่มมิติโปรโมชันก็เขียน SQL เพิ่มได้เลย
2. **dbt ไม่ได้แทน ELT แต่เปลี่ยนเจ้าของ** — dbt ไม่ดึงและไม่โหลดข้อมูล มันจัดการขั้นแปลงเป็นโมเดล SQL ที่อ้างถึงกัน (DAG หรือแผนผังลำดับการพึ่งพา) มี version control และทดสอบในตัว ทำให้ analytics engineer และนักวิเคราะห์เป็นเจ้าของการแปลงได้ · ในฉากของเรา: นักวิเคราะห์ฝ่ายขายเขียนโมเดล "ยอดขายต่อโปรโมชัน" เอง แล้วให้ data engineer รีวิว
3. **เป้าหมายใหม่คือข้อมูลที่เชื่อได้** — ผู้เขียนสรุปว่างานข้อมูลเปลี่ยนจากย้ายข้อมูล → ขยายข้อมูล → ทำให้ข้อมูลน่าเชื่อถือ ตัววัดจึงไม่ใช่แค่ pipeline รันจบ แต่คือทดสอบผ่าน มีเอกสาร และตามสายที่มาได้ · ในฉากของเรา: ตัวเลขสองรายงานไม่ตรงกัน เปิดแผนผัง lineage ก็เห็นว่าใช้นิยาม "ยอดขายสุทธิ" ต่างกัน

**คำช่วยจำ:** ย้ายที่แปลง · เปลี่ยนเจ้าของ · วัดที่ความเชื่อถือ

### ระวัง
- ETL ยังเหมาะเมื่อข้อมูลต้องถูกปิดบังหรือกรองก่อนเข้าคลัง เช่น ข้อมูลส่วนบุคคลตาม PDPA หรือระบบเก่าที่ต้องเตรียมข้อมูลก่อน ภาพเองก็ให้ ETL เป็น best use case ของระบบเก่า

### เล่าต่อใน 1 นาที
> ETL ELT dbt ไม่ใช่เรื่องสลับตัวอักษรครับ คำถามจริงคือแปลงข้อมูลที่ไหน และใครเป็นเจ้าของ สมมติร้านค้าปลีกทำรายงานยอดขายสาขา แบบ ETL แปลงในเครื่องมือข้างนอกที่วิศวกรดูแลคนเดียว จะเพิ่มอะไรต้องรอคิว พอขึ้น cloud ก็โหลดข้อมูลดิบเข้าคลังก่อนแล้วแปลงข้างใน นั่นคือ ELT แล้ว dbt เข้ามาจัดขั้นแปลงให้เป็นโมเดล SQL ที่ทดสอบได้และเห็นที่มา นักวิเคราะห์จึงเขียนเองได้ เป้าหมายเปลี่ยนจากย้ายข้อมูลให้ถึง เป็นทำให้ตัวเลขเชื่อได้

### ทำพรุ่งนี้
เลือกรายงานที่คนถามบ่อยที่สุดหนึ่งฉบับ ไล่ว่าตัวเลขหลักผ่านการแปลงกี่ขั้น อยู่ในเครื่องมือไหน และมีการทดสอบอัตโนมัติสักขั้นไหม

---

## เจาะลึก
### โครงของต้นฉบับ
บนเป็นสาม workflow ละ 7 ขั้น ล่างเป็นตารางเทียบ 7 ด้าน

| ด้าน | ETL | ELT | dbt |
|---|---|---|---|
| ที่แปลง | เครื่องมือภายนอกก่อนโหลด | ในคลังหลังโหลด | ในคลังด้วยโมเดล dbt |
| โครงงาน | pipeline ของงาน ETL | เก็บข้อมูลดิบก่อน | DAG ของโมเดล มี lineage |
| คุณภาพข้อมูล | script เองหรือเครื่องมือภายนอก | query หรือเครื่องมือเสริม | ทดสอบในตัว |
| เจ้าของ | data engineer | วิศวกร + ทีมวิเคราะห์ | analytics engineer + นักวิเคราะห์ |

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| dbt didn't replace ETL or ELT | dbt คือ T ใน ELT ยังต้องมีเครื่องมือ E กับ L **(เรียบเรียง)** |
| It changed who owns transformations | งานแปลงต้องมีกติการีวิวโค้ดและเจ้าของโมเดล ไม่งั้นโมเดลงอกจนคุมไม่ได้ **(ความเห็น)** |
| moving data → scaling data → making data trustworthy | ตรงกับ medallion: Bronze ดิบ → Silver สะอาด → Gold พร้อมใช้ **(ความเห็น)** |

### มุมวิพากษ์
- ภาพเทียบ dbt กับ ETL/ELT เหมือนเป็นทางเลือกระดับเดียวกัน ทั้งที่ dbt เป็นเครื่องมือ ส่วน ETL/ELT เป็นรูปแบบสถาปัตยกรรม
- ELT ทำให้ข้อมูลดิบรวมข้อมูลส่วนบุคคลไปอยู่ในคลัง ต้องคุมสิทธิ์และการปิดบังในคลังแทน **(ความเห็น)**
- ค่า compute ของคลัง cloud โตตามจำนวนโมเดลที่รันซ้ำ "compute ขยายได้" ไม่ได้แปลว่าถูก **(ความเห็น)**
- dbt Labs รวมกับ Fivetran เสร็จเมื่อ มิ.ย. 2026 ผู้วิเคราะห์ตั้งคำถามเรื่องอนาคตของ dbt Core ที่เป็น open source ควรติดตาม

### นำไปใช้
- **หัวหน้าทีมข้อมูล** · ตัดสินว่าโมเดลไหนย้ายไป ELT + dbt ก่อน · วัดเวลาจากคำขอมิติใหม่ถึงขึ้นรายงาน (ต้องวัดก่อน)
- **Analytics engineer** · ตัดสินชุดทดสอบขั้นต่ำต่อโมเดล (not null, unique, ความสัมพันธ์) · วัดสัดส่วนโมเดลที่มีทดสอบและเอกสาร
- **DPO + ทีม platform** · ตัดสินว่าข้อมูลส่วนบุคคลถูกปิดบังก่อนหรือหลังโหลด · วัดจำนวนคอลัมน์อ่อนไหวที่ยังเปิดในชั้นดิบ

### คนฟังอาจถาม
- **"ต้องใช้ dbt ถึงจะเป็น ELT ไหม"** — ไม่ ELT เขียน SQL หรือใช้เครื่องมืออื่นในคลังก็ได้ dbt ช่วยจัดระเบียบ ทดสอบ และทำเอกสาร
- **"dbt ดึงข้อมูลจากระบบต้นทางได้ไหม"** — ไม่ ต้องใช้เครื่องมือ ingestion อื่น
- **"ETL ตายแล้วหรือ"** — ไม่ ยังเหมาะกับระบบเก่าและข้อมูลที่ต้องกรองก่อนเข้าคลัง

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| ETL | Extract → Transform → Load แปลงก่อนโหลดเข้าคลัง | หั่นผักนอกร้านแล้วส่งเข้าครัว | คลังได้ข้อมูลที่เตรียมแล้ว | กรองข้อมูลลูกค้าก่อนเข้าคลัง | เปลี่ยนตรรกะทีหลังต้องดึงซ้ำ |
| ELT | Extract → Load → Transform โหลดข้อมูลดิบก่อนแปลงในคลัง | รับวัตถุดิบดิบเข้าครัวใหญ่ | แปลงใหม่ได้โดยไม่ดึงซ้ำ | ข้อมูลบิลดิบใน cloud warehouse | ข้อมูลดิบกองจนไม่มีใครรู้ว่าใช้ตัวไหน |
| dbt | เครื่องมือทำขั้นแปลงในคลังด้วยโมเดล SQL ทดสอบ เอกสาร และ lineage | สูตรอาหารมาตรฐานที่ตรวจได้ | คนวิเคราะห์เป็นเจ้าของตรรกะได้ | โมเดลยอดขายต่อโปรโมชัน | คิดว่า dbt ทำ extract/load ได้ |
| Analytics engineering | บทบาทที่ดูแลการแปลงข้อมูลให้พร้อมวิเคราะห์ด้วยแนวปฏิบัติแบบวิศวกรรมซอฟต์แวร์ | นักวิเคราะห์ที่เขียนโค้ดแบบวิศวกร | ลดคิวรอทีมวิศวกร | รีวิวโค้ด SQL ผ่าน Git | ให้ทุกคนเขียนโมเดลโดยไม่มีกติการีวิว |
| Data lineage | การตามสายที่มาของข้อมูลจากต้นทางถึงรายงาน | แผนที่ว่าตัวเลขมาจากไหน | หาสาเหตุตัวเลขไม่ตรงได้เร็ว | DAG ของ dbt | lineage มีแต่ไม่มีใครเปิดดู |

**คำที่มีอยู่แล้ว:** [[glossary#Semantic layer]]

## ทบทวนความจำ
1. ETL กับ ELT ต่างกันที่อะไร → ที่แปลง: ก่อนโหลดด้วยเครื่องมือภายนอก vs หลังโหลดในคลัง
2. dbt ทำขั้นไหน → T (transform) ในคลัง ไม่ทำ extract/load
3. dbt เปลี่ยนอะไรมากที่สุดตามผู้เขียน → ใครเป็นเจ้าของการแปลง และวิธีสร้างงานวิเคราะห์
4. วิวัฒนาการสามขั้นตามผู้เขียน → ย้ายข้อมูล → ขยายข้อมูล → ทำให้ข้อมูลเชื่อได้
5. ภาพให้ ETL เหมาะกับอะไร → ระบบเก่าที่ต้องเตรียมข้อมูลก่อนเก็บ

## เชื่อมโยง
- [[2026-11-12-databricks-medallion-architecture-guide]] — ชั้น Bronze/Silver/Gold คือ ELT ที่จัดเป็นชั้น
- [[2026-11-17-medallion-architecture-three-infographics]] — ภาพ medallion สามแบบ
- [[2026-11-17-self-service-data-platform-ai-agents]] — self-service ต้องมีเจ้าของการแปลงที่ชัด
- [[2026-12-01-semantic-model-ontology-knowledge-graph]] — โมเดลที่เชื่อได้ต่อยอดเป็น semantic model
- [[2026-12-03-kafka-consumption-patterns]] — ผู้เขียนคนเดียวกัน ฝั่ง streaming
- [[2026-12-03-descriptive-predictive-prescriptive]] — ข้อมูลที่เชื่อได้เป็นฐานของทั้งสามแบบ
- [[2026-12-03-five-pillars-modern-data-career]] — ทักษะในเสา Data Engineering และ Analytics
- [[2026-12-08-analytics-engineering-six-skills]] — dbt เปลี่ยนเจ้าของการแปลงข้อมูล และวัดกันที่ความเชื่อถือ ตรงกับทักษะ 2–4
- [[2026-12-08-how-data-lineage-works-net-revenue]] — dbt สร้าง lineage จากโค้ดให้อัตโนมัติ
- [[2026-12-08-analytics-engineering-eleven-concepts]] — ขยายคำที่ 2–3 ETL vs ELT และ dbt

## ภาคผนวก
### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| dbt Labs และ Fivetran ลงนามควบรวม 13 ต.ค. 2025 และควบรวมเสร็จ (ประกาศ 1 มิ.ย. 2026) | ✅ ยืนยัน | องค์กร — [dbt Labs blog](https://getdbt.com/blog/dbt-labs-and-fivetran-sign-definitive-agreement-to-merge) · [Fivetran press](https://www.fivetran.com/press/fivetran-dbt-labs-complete-merger-to-create-the-data-infrastructure-for-trusted-ai-agents) · สื่อ — [TechTarget](https://www.techtarget.com/searchdatamanagement/news/366643590/Fivetran-DBT-Labs-complete-merger-to-form-data-layer-for-AI) |
| dbt ไม่ทำ extract/load (เป็นเครื่องมือขั้น transform) | ✅ ยืนยันจากการอธิบายบทบาทในประกาศควบรวม (Fivetran = ingestion, dbt = transformation) | [dbt Labs merge announcement](https://www.getdbt.com/blog/dbt-labs-and-fivetran-merge-announcement) |
| dbt มีทดสอบ เอกสาร และ lineage ในตัว | ⚠️ ยังไม่ได้ตรวจในรอบนี้ (ผลค้นไม่ครอบ) | — |
| ETL → ELT → dbt เป็นวิวัฒนาการตามความพร้อม | ⚠️ ความเห็นของผู้เขียน | โพสต์ต้นฉบับ |

### แหล่งอ้างอิง
- Sumit Gupta (@sumonigupta) — "ETL vs ELT vs dbt — What Actually Changed?" (ภาพ + โพสต์ LinkedIn)

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว (ภาพ):**
- หัว: ETL vs ELT vs dbt · What Actually Changed? · Sumit Gupta @sumonigupta
- ETL Workflow (Traditional Approach): 1 Extract Data · 2 Temporary Staging · 3 Transform Outside (+ Business rules) · 4 Schema Mapping (+ Data cleaning) · 5 Quality Validation · 6 Load Warehouse · 7 Analytics Consumption
- ELT Workflow (Modern Cloud Approach): 1 Extract Data · 2 Load Raw Data · 3 Central Storage · 4 Transform Inside Warehouse (+ SQL processing, Compute scaling) · 5 Model Creation · 6 Query Optimization · 7 Analytics Delivery
- dbt Workflow (Analytics Engineering Approach): 1 Raw Data Loaded · 2 Create Models · 3 SQL Transformations (+ Modular queries) · 4 Define Dependencies (+ Reusable logic) · 5 Run Tests · 6 Generate Documentation · 7 Trusted Data Models
- ตาราง Aspect: Processing Location · Transformation Approach · Primary Purpose · Workflow Structure · Data Quality Handling · Typical Ownership · Best Use Case (ข้อความแต่ละช่องอยู่ใน replica)

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `Storage became cheap. Compute became scalable.` — แปล: พื้นที่เก็บถูกลง compute ขยายได้
2. `dbt didn't replace ETL or ELT. It changed who owns transformations` — แปล: dbt ไม่ได้แทน แต่เปลี่ยนเจ้าของการแปลง
3. `ETL → Engineering-driven pipelines · ELT → Cloud-optimized data processing · dbt → Analytics-focused data modeling` — แปล: สามขั้นของความพร้อม
4. `Raw data availability · Warehouse-first transformations · Version-controlled SQL models · Built-in data testing · Trusted analytics datasets` — แปล: สิ่งที่ทีมข้อมูลยุคใหม่ให้ความสำคัญ

**อ้างตรง:** "Data engineering moved from moving data, to scaling data, to making data trustworthy."
**อ้างอิง:** Sumit Gupta · ETL vs ELT vs dbt — What Actually Changed? (ภาพ + โพสต์ LinkedIn) · ลิงก์ไม่ระบุ · บันทึก 2026-12-03
