---
title: Data modelling & data architecture wheel — 10 วิธีคิดเรื่องข้อมูล ที่ไม่ได้แข่งกัน แต่อยู่คนละชั้น
source: "Data Modelling and Data Architecture — One Wheel. Multiple Ways to Think About Data." (infographic, Pic credit: Abhishek Sahu) และโพสต์ LinkedIn "From Data Models to Data Platforms" (ผู้โพสต์ไม่ระบุในข้อความที่วางมา)
source_date: unknown
captured: 2026-11-23
type: infographic
tags: [#data-architecture, #data-modelling, #data-platform]
related: [[2026-11-12-modern-data-platform-meaning-layers]], [[2026-11-12-databricks-medallion-architecture-guide]], [[2026-11-17-gcp-lakehouse-reference-architecture]], [[2026-11-17-data-fabric-mesh-knowledge-graph]], [[2026-12-02-end-to-end-data-mesh-architecture]], [[2026-12-02-ai-skills-context-engineering-data-architecture]], [[2026-12-04-data-stack-one-order-journey]], [[2026-12-07-data-models-to-knowledge-graphs-agentic-ai]], [[2026-12-08-data-modelling-18-patterns-six-families]], [[2026-12-08-data-warehouse-vs-lakehouse]], [[2026-12-13-azure-aws-open-source-de-toolkit]]
---

# Data modelling & data architecture wheel — 10 วิธีคิดเรื่องข้อมูล ที่ไม่ได้แข่งกัน แต่อยู่คนละชั้น

**Infographic:** [data-modelling-architecture-wheel.html](../assets/data-modelling-architecture-wheel.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

**Replica:** [data-modelling-architecture-wheel-replica.html](../assets/data-modelling-architecture-wheel-replica.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

<!-- ═══ ชั้น 1: สรุปหน้าเดียว ═══ -->
## สรุปหน้าเดียว
**แก่นในประโยคเดียว:** สิบคำในวงล้อนี้ไม่ใช่ตัวเลือกให้เลือกอันเดียว แต่ตอบคำถามคนละชั้น: แบบข้อมูลหน้าตาอย่างไร (modelling) · เก็บไว้ที่ไหน (platform) · ไหลผ่านขั้นไหน (medallion) · ใครเป็นเจ้าของ (mesh)

**ภาพเปรียบ:** สร้างตลาดสด ต้องตกลงก่อนว่ามีแผงอะไรบ้าง (conceptual) แผงไหนติดแผงไหน ขนาดเท่าไร (logical) ใช้วัสดุอะไร เดินท่อตรงไหน (physical) แล้วเลือกว่าเป็นตลาดในอาคารหรือตลาดเปิด (platform) ของเข้ามาต้องผ่านลานล้าง คัด แล้วจัดแผง (medallion) และแต่ละโซนมีหัวหน้าโซนดูแลเอง (mesh) ไม่มีใครถามว่า "จะเลือกท่อหรือหัวหน้าโซน"

**จำ 3 ข้อ**
1. **4 ชั้น 10 วิธี** — แบบพื้นฐาน (conceptual → logical → physical) · แบบเพื่อวิเคราะห์ (dimensional, data vault) · platform (warehouse → lake → lakehouse) · pattern (medallion, data mesh)
2. **ใช้ร่วมกันได้ในระบบเดียว** — lakehouse เป็นที่เก็บ · medallion เป็นขั้นการกลั่น · data vault เก็บประวัติใน silver · dimensional เป็นหน้าตา gold · mesh บอกว่าใครเป็นเจ้าของแต่ละชุด
3. **เลือกจากคำถาม ไม่ใช่จากกระแส** — ต้องการภาษาร่วมกับธุรกิจ → conceptual · รายงานเร็ว → dimensional · เก็บประวัติจากหลายระบบ → vault · ข้อมูลหลากชนิดราคาถูก → lake · คอขวดอยู่ที่ทีมกลาง → mesh

**คำช่วยจำ:** "หน้าตา · ที่เก็บ · ขั้นกลั่น · เจ้าของ"

**ภาพรวมเป็นขั้นตอน:** Conceptual → Logical → Physical → เลือก platform (warehouse / lake / lakehouse) → กลั่นเป็นชั้น (bronze → silver → gold) → ส่งมอบเป็น data product ที่มีเจ้าของ

**Think on Your Feet (60–90 วินาที)** — โครง: 3 ด้าน
> เวลาคุยเรื่อง data platform เรามักถามกันว่าจะเอา lakehouse หรือ data mesh ดี ผมมองว่าคำถามนี้ผิดตั้งแต่ต้นครับ เพราะสิบคำที่เราได้ยินบ่อยตอบคนละเรื่อง ด้านแรก หน้าตาข้อมูล คือ conceptual, logical, physical, dimensional และ data vault ด้านที่สอง ที่เก็บ คือ warehouse, lake หรือ lakehouse ด้านที่สาม วิธีทำงาน คือ medallion บอกขั้นการกลั่น และ mesh บอกว่าใครเป็นเจ้าของ เหมือนสร้างตลาดสด ไม่มีใครถามว่าจะเลือกท่อน้ำหรือหัวหน้าโซน ทุกอย่างต้องมีครบ สรุปคือทักษะจริงไม่ใช่เลือกวิธีที่ดีที่สุด แต่รู้ว่าแต่ละวิธีตอบคำถามไหน แพลตฟอร์มข้อมูลของคุณตอบครบทั้งสี่เรื่องหรือยังครับ

**ทำพรุ่งนี้ได้เลย:** เอาแผนภาพ data platform ขององค์กรมาเขียนกำกับ 4 คำ: หน้าตาข้อมูลใช้แบบไหน · เก็บที่ไหน · กลั่นกี่ขั้น · ใครเป็นเจ้าของ ช่องที่ว่างคือช่องว่างแรก

**⚠️ ข้อควรระวัง:** ภาพวางทั้ง 10 วิธีเป็นซี่ล้อเท่ากัน ทำให้ดูเหมือนเลือกได้ทีละอัน · data mesh เป็นเรื่องโครงสร้างองค์กรและความเป็นเจ้าของ มากกว่าเทคโนโลยี ถ้าองค์กรยังไม่มีเจ้าของข้อมูลรายโดเมน อย่าเริ่มจาก mesh

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## ต้นฉบับพูดว่า vs ตีความ
**ตอบคำถาม:** แต่ละวิธีออกแบบข้อมูลและสถาปัตยกรรมข้อมูลใช้เมื่อไร และอยู่ร่วมกันอย่างไร · **ทำไมตอนนี้:** องค์กรไทยกำลังย้ายจาก data warehouse เดิมไป lakehouse เพื่อรองรับ AI และมักถูกขายคำใหม่ทีละคำโดยไม่เห็นภาพรวม

| ต้นฉบับพูดว่า | เราตีความว่า |
|---|---|
| 10 วิธีเป็น complementary ไม่ใช่ competing | ส่วนใหญ่อยู่คนละชั้น จึงใช้พร้อมกันได้ ยกเว้นในชั้นเดียวกัน (เช่น warehouse กับ lakehouse) ที่ต้องเลือก (อนุมาน) |
| Conceptual → Logical → Physical: มุมธุรกิจ → โครงสร้าง → แบบที่พร้อมสร้าง | เป็นลำดับความลึกของแบบเดียวกัน ไม่ใช่สามวิธี |
| Dimensional & Data Vault: เพื่อวิเคราะห์ เก็บประวัติ ตามรอยได้ | vault เหมาะเป็นที่รวมประวัติ dimensional เหมาะเป็นหน้าร้านให้คนถาม (อนุมาน) |
| Warehouse → Lake → Lakehouse: เลือกตามความหลากหลายของข้อมูล governance และ workload | ลูกศรไม่ได้แปลว่าใหม่กว่าดีกว่า warehouse ยังเหมาะกับงาน BI ที่ข้อมูลเป็นตาราง |
| Medallion & Mesh: ปรับวิธีกลั่น กำกับ และเป็นเจ้าของข้อมูล | medallion เป็นเรื่องคุณภาพตามขั้น mesh เป็นเรื่องคน |
| ทักษะจริงคือรู้ว่าใช้อะไรเมื่อไร และทำงานร่วมกันอย่างไร | สถาปนิกข้อมูลต้องเขียนเหตุผลการเลือกเป็น ADR ได้ (ความเห็น) |

## หลักการสำคัญ
1. **แยกชั้นก่อนเลือก** — ถ้าเทียบของต่างชั้น (vault กับ lakehouse) จะได้การถกเถียงที่ไม่มีคำตอบ
2. **เริ่มจากคำถามธุรกิจ** — conceptual model ที่ธุรกิจลงนามคือฐานของทุกอย่าง ถ้าไม่มี gold จะนับไม่ตรงกัน
3. **คนมาก่อนเครื่องมือ** — mesh และ governance ต้องมีเจ้าของจริง ซื้อแพลตฟอร์มไม่ได้

## เฟรมเวิร์ก
| ชั้น (ตามแถบสีในภาพ) | วิธี | ตอบคำถาม | 7 ขั้นในภาพ (ย่อ) |
|---|---|---|---|
| Foundational | Conceptual | มีอะไรในธุรกิจ เกี่ยวกันยังไง | scope → ตั้งชื่อ entity → ความสัมพันธ์ → ตกลงศัพท์ → review → วาด → sign off |
| | Logical | โครงสร้างและกฎเป็นอย่างไร (ไม่ผูกผลิตภัณฑ์) | attribute → key → cardinality → rule → normalize → แก้ M:N → validate |
| | Physical | สร้างจริงบนแพลตฟอร์มอย่างไร | platform → table → data type → constraint → index → partition → tune |
| Analytics modelling | Dimensional | ถามธุรกิจได้เร็วไหม | process → grain → fact → dimension → history → hierarchy → validate metrics |
| | Data Vault | เก็บประวัติครบ ตามรอยได้ไหม | key → hub → link → satellite → raw vault → history → publish marts |
| Core architectures | Warehouse | ข้อมูลที่สะอาด มีกำกับ เพื่อรายงาน | needs → profile → schema → ETL → load → test → serve BI |
| | Lake | ข้อมูลดิบทุกชนิด ราคาถูก ใส่โครงตอนอ่าน | ingest → zones → catalog → access → partition → process → monitor cost |
| | Lakehouse | lake + ความสามารถแบบ warehouse | table format → land → schema → ACID → optimize → governance → SQL |
| Modern patterns | Medallion | คุณภาพดีขึ้นทีละขั้น | bronze → history → silver → conform → gold → test → serve |
| | Data Mesh | ใครเป็นเจ้าของ data product | domain → owner → product → contract → platform → federated rules → publish |

ข้อความเต็มของแต่ละขั้นอยู่ในภาคผนวก

**ใช้ร่วมกันในระบบเดียว (ความเห็น):**
```
Lakehouse (ที่เก็บ)
  Bronze: ข้อมูลดิบจาก POS / ERP / แอป
  Silver: Data Vault (hub ลูกค้า สินค้า สาขา + ประวัติ)
  Gold:   Dimensional (fact ยอดขาย × มิติ วัน สาขา สินค้า)
ทุกชุด: ออกแบบ conceptual → logical → physical · มีเจ้าของโดเมนตามหลัก mesh
```

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Conceptual / Logical / Physical data model | สามระดับความลึกของแบบข้อมูล: มุมธุรกิจ · โครงสร้างไม่ผูกผลิตภัณฑ์ · ตารางจริงบนแพลตฟอร์ม | ผังตลาด → แบบแผงพร้อมขนาด → แบบก่อสร้างพร้อมวัสดุ | ธุรกิจลงนามระดับ conceptual ทีม IT รับผิดชอบสองระดับล่าง | "ลูกค้า 1 คนมีได้หลายสัญญา" (conceptual) | ข้าม conceptual ไปสร้างตารางเลย แล้วนับลูกค้าไม่ตรงกัน |
| Data warehouse | ที่เก็บข้อมูลที่ทำความสะอาดแล้ว มีโครงชัด เพื่อรายงาน | โกดังที่ของทุกชิ้นติดป้ายวางบนชั้นแล้ว | ตัวเลขรายงานตรงกันทั้งองค์กร | ระบบรายงานยอดขายรายวันของห้างค้าปลีก | ใส่ข้อมูลไม่เป็นตาราง (รูป เอกสาร) ไม่ได้หรือแพง |
| Data lake | ที่เก็บข้อมูลดิบทุกชนิดราคาถูกบน object storage ใส่โครงตอนอ่าน | ห้องเก็บของที่โยนทุกอย่างเข้าไปก่อน ค่อยจัดตอนใช้ | เก็บได้มาก ถูก รองรับ ML | log แอป รูปสินค้า ไฟล์ CSV จากคู่ค้า | ไม่มี catalog จนกลายเป็น data swamp |
| Schema-on-read | กำหนดโครงสร้างข้อมูลตอนอ่าน ไม่ใช่ตอนเขียน | ทิ้งเอกสารลงกล่อง ค่อยจัดหมวดตอนหยิบมาใช้ | รับข้อมูลใหม่เร็ว แต่ภาระไปตกที่คนใช้ | อ่าน JSON จากแอปแล้วเลือกฟิลด์ทีหลัง | แต่ละทีมตีความโครงคนละแบบ |
| Cardinality | จำนวนความสัมพันธ์ระหว่าง entity (1:1, 1:N, M:N) | ลูกค้าหนึ่งคนมีบัตรได้กี่ใบ | กำหนดกฎธุรกิจที่ระบบต้องบังคับ | นักเรียน–วิชาเป็น M:N ต้องมีตารางลงทะเบียนคั่น | ตั้งผิดแล้วข้อมูลซ้ำหรือหาย |

**คำที่มีอยู่แล้ว:** [[glossary#Star schema (Fact / Dimension)]] · [[glossary#Grain]] — ขั้นที่ 2 ของ dimensional ในภาพ · [[glossary#Slowly Changing Dimension (SCD)]] — "Track History" · [[glossary#Data Vault]] · [[glossary#Lakehouse]] · [[glossary#Open table format (Apache Iceberg)]] — "Pick Table Format" · [[glossary#Medallion architecture]] · [[glossary#Data mesh]] · [[glossary#Data product]] · [[glossary#Data contract]] — "Set Contracts" ใน mesh

## มุมวิพากษ์
- **วงล้อทำให้ดูเท่ากัน:** 10 ซี่ขนาดเท่ากัน แต่ conceptual/logical/physical เป็นระดับความลึกของแบบเดียว ส่วน mesh เป็นโครงสร้างองค์กร ไม่ใช่ทางเลือกระดับเดียวกัน
- **ลูกศร Warehouse → Lake → Lakehouse ชวนเข้าใจผิด:** ฟังเหมือนวิวัฒนาการที่ต้องไปให้ถึงขั้นสุดท้าย ทั้งที่องค์กรขนาดกลางที่ข้อมูลเป็นตารางเกือบทั้งหมดอาจใช้ cloud warehouse อย่างเดียวพอ (ความเห็น)
- **Medallion ไม่ใช่มาตรฐานกลาง:** เป็นคำที่ Databricks ทำให้แพร่หลาย จำนวนชั้นและนิยามต่างกันไปตามองค์กร ([[2026-11-12-databricks-medallion-architecture-guide]])
- **ขาดเรื่อง semantic layer และ metadata:** ภาพไม่พูดถึงชั้นนิยามตัวชี้วัดกลาง ซึ่งเป็นจุดที่ AI ต้องใช้ ([[2026-11-12-modern-data-platform-meaning-layers]])

## นำไปใช้
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง (รวมการไม่ทำ) | ตัวชี้วัด (baseline) |
|---|---|---|---|
| ทำ conceptual model ของ 5–10 entity หลักให้ธุรกิจลงนาม | Data architect + เจ้าของธุรกิจ | ไม่ทำ: แต่ละรายงานนับลูกค้าไม่ตรงกัน | จำนวน KPI ที่นิยามตรงกันทุกรายงาน (ต้องวัด baseline ก่อน) |
| เลือก platform ด้วยเกณฑ์ชนิดข้อมูล ปริมาณ workload และทีมที่มี | Head of Data | เลือก lakehouse เพราะกระแส ทั้งที่ทีมยังดูแลไม่ไหว | ต้นทุนต่อ query และเวลาส่งรายงาน |
| กำหนดว่าชั้น silver ใช้ vault หรือ 3NF และ gold ใช้ star | Data architect | silver ไม่มีกติกา กลายเป็นที่รวมตารางชั่วคราว | % ตาราง gold ที่ trace ย้อนถึง bronze ได้ |
| แต่งตั้งเจ้าของข้อมูลรายโดเมนก่อนเริ่ม mesh | CDO / CIO | ประกาศ mesh โดยไม่มีเจ้าของ = ข้อมูลกระจายไม่มีคนดูแล | จำนวน data product ที่มีเจ้าของและ contract |

**ตัวอย่างในบริบทไทย (สมมติ):** เชนร้านสะดวกซื้อ 2,000 สาขา ตกลง conceptual model กับฝ่ายขายก่อน ("บิล 1 ใบมีหลายรายการสินค้า สินค้าหนึ่งชิ้นอยู่ได้หลายโปรโมชัน") ใช้ lakehouse เก็บข้อมูล POS, รูปชั้นวาง และไฟล์จากซัพพลายเออร์ bronze เก็บดิบ silver ใช้ data vault รวมลูกค้าสมาชิกจากแอปและบัตร gold เป็น star schema ยอดขายรายสาขารายวัน ทีม merchandising เป็นเจ้าของ data product "สินค้าและโปรโมชัน" ทีมสาขาเป็นเจ้าของ "ยอดขายสาขา"

## เล่าต่อ
- **ถาม (เข้าใจ):** data vault กับ dimensional ต่างกันยังไง → **ตอบ:** vault เก็บประวัติครบจากหลายระบบและตามรอยได้ เหมาะเป็นคลังกลาง dimensional จัดให้คนถามคำถามธุรกิจได้เร็ว เหมาะเป็นหน้าร้าน มักใช้คู่กัน
- **ถาม (ท้าทาย):** ทุกองค์กรต้องไป lakehouse ไหม → **ตอบ:** ไม่จำเป็น ถ้าข้อมูลเป็นตารางเกือบหมดและงานหลักคือรายงาน cloud warehouse อาจพอและง่ายกว่า lakehouse คุ้มเมื่อมีข้อมูลหลากชนิดหรืองาน ML มาก
- **ถาม (เริ่มยังไง):** เริ่มจากตรงไหน → **ตอบ:** เริ่มจาก conceptual model ของ entity หลักที่ธุรกิจลงนาม เพราะทุกวิธีที่เหลือยืนบนนิยามนี้

## ทบทวนความจำ
1. 10 วิธีในวงล้อแบ่งเป็น 4 ชั้นอะไร → Foundational (conceptual, logical, physical) · Analytics (dimensional, vault) · Core architectures (warehouse, lake, lakehouse) · Modern patterns (medallion, mesh)
2. คำช่วยจำ 4 คำของเรื่องนี้ → หน้าตา · ที่เก็บ · ขั้นกลั่น · เจ้าของ
3. Data Vault แยกข้อมูลเป็นอะไรบ้าง → hub (business key) · link (ความสัมพันธ์) · satellite (รายละเอียดและประวัติ)
4. 4 ขั้นแรกของ dimensional ตาม Kimball → เลือก business process · ประกาศ grain · ระบุ dimension · ระบุ fact
5. ใช้หลายวิธีร่วมกันอย่างไร → lakehouse เก็บ · medallion กลั่น · vault ใน silver · star ใน gold · mesh กำหนดเจ้าของ

## เชื่อมโยง
- [[2026-11-12-modern-data-platform-meaning-layers]] — data platform ห้าชั้นเติมสิ่งที่วงล้อขาด คือ semantic layer และความหมายของข้อมูล
- [[2026-11-12-databricks-medallion-architecture-guide]] — ลงลึกซี่ Medallion: แต่ละชั้นทำอะไร ห้ามทำอะไร
- [[2026-11-17-gcp-lakehouse-reference-architecture]] — ตัวอย่างจริงของการใช้ร่วมกัน: lakehouse + Data Vault ใน silver + BigQuery ใน gold
- [[2026-11-17-data-fabric-mesh-knowledge-graph]] — ลงลึกซี่ Data Mesh และเทียบกับ data fabric
- [[2026-12-02-end-to-end-data-mesh-architecture]] — รหัสธุรกิจกลางและสเปกข้อมูลคืองาน data modelling ที่ mesh ต้องการ
- [[2026-12-02-ai-skills-context-engineering-data-architecture]] — ภูเขา mesh และ lakehouse แบบลงรายละเอียด
- [[2026-12-04-data-stack-one-order-journey]] — fct_daily_revenue ใน Gold คือ star schema ในวงล้อนั้น
- [[2026-12-07-data-models-to-knowledge-graphs-agentic-ai]] — ที่มาของ Data Vault ในวงล้อการออกแบบข้อมูล
- [[2026-12-08-data-modelling-18-patterns-six-families]] — วงล้อเดียวกันแต่แบ่งตามชั้น: หน้าตา ที่เก็บ ขั้นกลั่น เจ้าของ
- [[2026-12-08-data-warehouse-vs-lakehouse]] — lakehouse + medallion + vault + star ใช้ร่วมกัน
- [[2026-12-13-azure-aws-open-source-de-toolkit]] — วิธีจัดข้อมูลอยู่คนละชั้น

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->
## ภาคผนวก
### ข้อความจากภาพ
**แหล่งภาพ:** Pic credit Abhishek Sahu (ตามโพสต์)
**หัวเรื่อง:** Data Modelling and Data Architecture · One Wheel. Multiple Ways to Think About Data. · มุมขวา: Choose the right approach. Build for scale.
**วงล้อกลาง (ตามเข็มจากบน):** Logical · Physical · Warehouse · Data Lake · Lakehouse · Data Mesh · Medallion · Data Vault · Dimensional · Conceptual (ไอคอนฐานข้อมูลตรงกลาง)
**Conceptual Modelling (ม่วง):** จับ entity หลักของธุรกิจและความสัมพันธ์ด้วยภาษาธรรมดา (เรียบเรียง) · Set Scope · Name Entities · Map Relations · Agree Terms · Review · Draw Diagram · 7 Sign Off
**Logical Modelling (น้ำเงิน):** เพิ่ม attribute, key, rule โดยไม่ผูกผลิตภัณฑ์ฐานข้อมูล (เรียบเรียง) · List Attributes · Choose Keys · Set Cardinality · Apply Rules · Normalize · Resolve M:N · 7 Validate Model
**Physical Modelling (เขียวน้ำทะเล):** แปลงเป็นตาราง data type index storage บนแพลตฟอร์มที่เลือก (เรียบเรียง) · Pick Platform · Create Tables · Set Data Types · Add Constraints · Plan Indexes · Partition Data · 7 Tune Performance
**Dimensional Modelling (ชมพูแดง):** จัดข้อมูลเป็น fact และ dimension ให้ถามตอบเร็ว (เรียบเรียง) · Pick Process · Declare Grain · Define Facts · Define Dimensions · Track History · Build Hierarchies · 7 Validate Metrics
**Data Warehouse (เขียว):** รวมข้อมูลสะอาดจากหลายแหล่งไว้ที่เดียวที่มีกำกับ เพื่อรายงาน (เรียบเรียง) · Gather Needs · Profile Sources · Design Schema · Build ETL · Load Data · Test Quality · 7 Serve BI
**Data Vault Modelling (ชมพูแดง):** แยก business key ความสัมพันธ์ และบริบทเป็น hub link satellite เก็บประวัติเต็ม (เรียบเรียง) · Find Keys · Build Hubs · Build Links · Add Satellites · Load Raw Vault · Track History · 7 Publish Marts
**Data Lake (เขียวน้ำทะเล):** เก็บข้อมูลดิบทุกรูปแบบราคาถูกบน object storage ใส่โครงตอนอ่าน (เรียบเรียง) · Ingest Raw · Organize Zones · Catalog Assets · Set Access · Partition Files · Process Data · 7 Monitor Cost
**Medallion Architecture (น้ำเงิน):** กลั่นข้อมูลผ่าน bronze silver gold คุณภาพดีขึ้นทุกขั้น (เรียบเรียง) · Land Bronze · Keep History · Clean to Silver · Conform Entities · Aggregate Gold · Test Quality · 7 Serve Users
**Data Mesh (น้ำเงิน):** มองข้อมูลเป็น product ที่ทีมโดเมนเป็นเจ้าของ บนแพลตฟอร์ม self-serve กลาง (เรียบเรียง) · Define Domains · Assign Owners · Shape Products · Set Contracts · Build Platform · Federate Rules · 7 Publish Products
**Data Lakehouse (เขียวน้ำทะเล):** รวม lake ราคาถูกกับความสามารถแบบ warehouse เช่น ACID, schema enforcement, SQL (เรียบเรียง) · Pick Table Format · Land Data · Enforce Schema · Enable ACID · Optimize Files · Add Governance · 7 Query with SQL
**Key Takeaway:** วิธีเหล่านี้ไม่ได้แข่งกัน แต่แก้ปัญหาคนละระดับ · ทักษะจริงคือรู้ว่าใช้อะไรเมื่อไรและทำงานร่วมกันอย่างไร (เรียบเรียง)
**Legend:** Foundational Levels: Conceptual, Logical, Physical (ม่วง) · Analytics Modelling: Dimensional, Data Vault (ชมพู) · Core Architectures: Warehouse, Lake, Lakehouse (เขียว) · Modern Patterns: Data Mesh, Medallion (น้ำเงิน)

**โครงสร้างภาพ:** วงล้อ 10 ซี่ตรงกลาง ล้อมด้วยการ์ด 10 ใบ (บน 3 · ซ้าย 3 · ขวา 3 · ล่าง 2 + 1) แต่ละใบมีคำอธิบายหนึ่งประโยคและขั้น 1–7 เส้นจากวงล้อชี้ไปการ์ด สีการ์ดบอกกลุ่มตาม legend แต่สีในวงล้อไม่ตรงกลุ่มเสมอ (อนุมาน) ข้อความหลักอยู่ที่แถบ Key Takeaway ด้านล่าง
**สิ่งที่ภาพเพิ่มจากข้อความ:** ขั้นตอน 7 ขั้นของแต่ละวิธี ซึ่งโพสต์ไม่มี

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| Dimensional เริ่มจาก เลือก process → ประกาศ grain → dimension → fact | ✅ ยืนยัน (ภาพสลับ fact กับ dimension ซึ่งไม่ผิดสาระ) | ปฐมภูมิ — [Kimball Group: 4-step design process](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/four-4-step-design-process/) |
| Lakehouse รวม lake ราคาถูกกับความสามารถแบบ warehouse (ACID, SQL) | ✅ ยืนยัน | ปฐมภูมิ — [Armbrust et al., CIDR 2021](https://vldb.org/cidrdb/2021/lakehouse-a-new-generation-of-open-platforms-that-unify-data-warehousing-and-advanced-analytics.html) |
| Open table format (Delta, Iceberg, Hudi) เป็นชั้น metadata ที่ให้ ACID บน lake | ✅ ยืนยัน (แหล่งผู้ขาย + งานวิจัย) | [Databricks: open table formats](https://www.databricks.com/blog/open-table-formats) · [CIDR 2023 เทียบ Delta/Hudi/Iceberg](https://vldb.org/cidrdb/2023/analyzing-and-comparing-lakehouse-storage-systems.html) |
| Data Vault แยกเป็น hub, link, satellite | ✅ (ตรงกับโน้ตเดิมใน [[glossary#Data Vault]]) ⚠️ ไม่ได้เปิดแหล่งใหม่ในรอบนี้ | — |

### แหล่งอ้างอิง
- Infographic ของ Abhishek Sahu และโพสต์ LinkedIn ที่ผู้ใช้วางมา
- Kimball Group, CIDR 2021/2023 (ลิงก์ด้านบน)
