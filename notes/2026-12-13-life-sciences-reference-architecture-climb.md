---
title: Life Sciences Reference Architecture (Climb × Databricks) — หยุดสร้างฐานใหม่ทุกโครงการ AI ให้ทุกโครงการต่อยอดฐานเดียวกัน
source: "Life Sciences Reference Architecture" — Climb Group, Inc. — LinkedIn post + ภาพสถาปัตยกรรม (แนบโดยผู้ใช้; ตัวโพสต์บอกว่ามีเวอร์ชัน interactive ในคอมเมนต์)
captured: 2026-12-13
type: infographic
tags: [#reference-architecture, #life-sciences, #semantic-layer, #data-product, #AI-governance, #databricks]
related: [[2026-12-07-ai-first-architecture-five-layers]], [[2026-11-12-context-ontology-semantic-layer]], [[2026-12-04-anatomy-of-a-data-product]], [[2026-12-03-ontology-connective-tissue-agentic-ai]]
---

# Life Sciences Reference Architecture — AI ที่ต่อยอดกันได้ ต้องมีฐานข้อมูล ความหมาย และการกำกับที่ใช้ร่วมกัน

**Replica TH8 theme:** [2026-12-13-life-sciences-ref-arch-th8.html](../assets/2026-12-13-life-sciences-ref-arch-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-life-sciences-ref-arch-th8.html)

**Infographic:** [2026-12-13-life-sciences-ref-arch-infographic.html](../assets/2026-12-13-life-sciences-ref-arch-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-life-sciences-ref-arch-infographic.html)

## คำถาม
องค์กรยาและชีววิทยาศาสตร์ลอง AI มาแทบทุกฝ่ายแล้ว ทำไมผลรวมยังไม่ขยับ และควรวางฐานอย่างไรให้โครงการถัดไปเร็วขึ้นแทนที่จะเริ่มใหม่ทุกครั้ง

## เข้าใจใน 2 นาที
**ฉาก (ตัวอย่างสมมติ):** บริษัทผลิตยาสามัญในไทยแห่งหนึ่งมี AI สามโครงการ ฝ่ายความปลอดภัยใช้ AI สรุปรายงานอาการไม่พึงประสงค์ ฝ่ายคุณภาพใช้ AI ร่างรายงาน deviation ฝ่ายขายใช้ AI สรุปยอดตามโรงพยาบาล แต่ละโครงการดึงข้อมูลเอง ตั้งสิทธิ์เอง และเรียกรหัสยาไม่เหมือนกัน พอมีรายงานอาการไม่พึงประสงค์ที่ต้องโยงกลับไปหา lot การผลิตและวัตถุดิบ ทีมยังต้องไล่สี่ระบบด้วยมือ ใช้เวลาเฉลี่ย **10 วัน** ต่อเรื่อง AI สามตัวช่วยได้ทีละขั้น แต่กระบวนการทั้งเส้นยังเดินเท่าเดิม

**แก่น:** Climb บอกว่าโครงการ AI ส่วนใหญ่แก้ทีละขั้น จึงได้คุณค่าแค่ส่วนเล็ก และแต่ละโครงการสร้าง pipeline กับ governance ใหม่เองจนใช้ซ้ำไม่ได้ ทางแก้คือฐานร่วมสามอย่าง **data product ที่ใช้ร่วมกัน · semantic layer กลาง · governance ศูนย์กลาง** แล้วให้ทุกโครงการต่อบนฐานนั้น

### 3 เรื่องที่ต้องจำ
1. **ฐานข้อมูลสามชั้นทำครั้งเดียว ใช้ทุกโครงการ** — นำเข้าพร้อม lineage (L1) → data product รายโดเมนที่มีเจ้าของ (L2) → master data รหัสกลางของยา lot ไซต์ ผู้ขาย ผู้ป่วย (L3) ในฉาก ถ้ารหัสยาและ lot เป็นชุดเดียว การโยงรายงานอาการไปหา lot ก็ไม่ต้องไล่สี่ระบบ
2. **Semantic layer เป็นของธุรกิจ** (L4) — glossary, ontology, ตัวชี้วัดที่รับรอง, กฎธุรกิจ และ query ที่รับรองแล้ว AI ทุกตัวอ่านความหมายจากที่เดียว คำว่า "อาการไม่พึงประสงค์ร้ายแรง" จึงนับเหมือนกันทั้งฝ่ายความปลอดภัยและฝ่ายแพทย์
3. **AI กับแอปอยู่บนสุด และผลที่อนุมัติแล้วเขียนกลับระบบต้นทาง** (L5–L6) — agent มีคำสั่ง สิทธิ์ใช้เครื่องมือ และผ่านการประเมินก่อนปล่อย ส่วน Trust & governance ครอบทุกชั้น รวม GxP validation ด้วย

### ระวัง
ภาพนี้เป็นของบริษัทที่ทำงานบน Databricks ชั้นล่างสุดจึงเป็นชื่อสินค้า Databricks ทั้งหมด หลักการใช้ได้กับแพลตฟอร์มอื่น แต่ชื่อเครื่องมือเปลี่ยนเร็ว และภาพไม่ได้บอกว่าควรเริ่มชั้นไหนก่อน

### เล่าต่อใน 1 นาที
"บริษัทยาลอง AI แทบทุกฝ่ายแล้ว แต่ส่วนใหญ่แก้ทีละขั้น และแต่ละโครงการสร้างท่อข้อมูลกับระบบกำกับใหม่เอง Climb เสนอแผนผังหกชั้น ล่างสุดคือฐานข้อมูลที่ทำครั้งเดียว ตรงกลางคือชั้นความหมายที่ธุรกิจเป็นเจ้าของ บนสุดคือ AI กับแอปที่เขียนผลกลับระบบเดิม ข้าง ๆ มีชั้นจัดคิวงานกับชั้นกำกับดูแลที่ครอบทุกชั้น ผลคือโครงการ AI ถัดไปขึ้นระบบจริงได้เร็วขึ้น เพราะไม่ต้องเริ่มจากศูนย์"

### ทำพรุ่งนี้
เลือกกระบวนการข้ามฝ่ายหนึ่งเส้น (เช่น รายงานอาการไม่พึงประสงค์ → lot → วัตถุดิบ) แล้วนับว่าโครงการ AI ที่มีอยู่ใช้ข้อมูลชุดไหนซ้ำกัน และเรียกรหัสเดียวกันต่างกันกี่แบบ

## เจาะลึก

### โครงของต้นฉบับ
- **ด้านบน:** Business domains สี่กลุ่ม 12 ฝ่าย — R&D (Research & discovery · Clinical development · CMC & pharmaceutical development · Regulatory affairs) · Operations (Manufacturing & supply · Quality) · Medical & safety (Pharmacovigilance & safety · Medical affairs) · Commercial (Market access & HEOR · Sales & marketing · Patient services)
- **กลาง:** หกชั้นแบ่งสามกลุ่ม Data foundation (L1–L3) · Knowledge (L4) · Intelligence (L5–L6) มีลูกศร "Linked" จาก L3 ขึ้น L4 และ "Business-ready" จาก L4 ขึ้น L5
- **ซ้าย:** Sources ภายใน 7 (R&D/clinical, safety/regulatory, manufacturing/quality, ERP/supply chain, CRM, medical information, documents) ภายนอก 4 (CRO/CMO/partners, real-world data, syndicated/channel, payers/health authorities) · ลูกศร Data in เข้าที่ L1 · Write-back ออกจาก L6
- **ขวา:** Orchestration (processes & agents · events & APIs · data pipelines) และ Trust & governance (data governance · AI & agent governance · GxP & quality · privacy & AI regulation · security & operations)
- **ล่าง:** Databricks Data Intelligence Platform แยกเป็น data & orchestration · governance · knowledge · AI & apps

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| โครงการ AI ส่วนใหญ่แก้ขั้นเดียว คุณค่าส่วนใหญ่ยังอยู่ในกระบวนการทั้งเส้น | ตรงกับแนว value stream: ต้องดูทั้งสาย ไม่ใช่ทีละกล่อง (ความเห็น) |
| แต่ละโครงการสร้าง pipeline และ governance ใหม่ | "ภาษีซ้ำ" ที่ทำให้โครงการที่สามแพงพอ ๆ กับโครงการแรก (ความเห็น) |
| semantic layer "owned by the business" | ต้องมีเจ้าของคำและตัวชี้วัดเป็นคนในฝ่ายธุรกิจ IT ดูแลเครื่องมือ (อนุมาน) |
| Approved outcomes are written back | AI เสนอ คนอนุมัติ แล้วผลกลับไปอยู่ในระบบหลักที่ตรวจสอบได้ — ไม่มีระบบเงาข้างนอก (อนุมาน) |

### เทียบให้เห็นในฉากเดียว (ตัวอย่างสมมติ)
| ชั้น | ก่อนมีฐานร่วม | หลังมีฐานร่วม |
|---|---|---|
| L1 นำเข้า | สามโครงการดึงข้อมูลเองสามท่อ | ท่อเดียวพร้อม lineage |
| L2 data product | ไม่มีเจ้าของชัด | "รายงานอาการ" มีเจ้าของคือฝ่ายความปลอดภัย "lot การผลิต" เจ้าของคือฝ่ายคุณภาพ |
| L3 master data | รหัสยาสี่แบบในสี่ระบบ | รหัสยา lot ผู้ขาย ชุดเดียว |
| L4 semantic | นิยาม "ร้ายแรง" ต่างกันตามฝ่าย | นิยามเดียว มีเจ้าของรับรอง |
| L5 agent | agent อ่านตารางดิบ | agent อ่านความหมายที่รับรอง ร่างรายงานโยงอาการ → lot → วัตถุดิบ |
| L6 workflow | ผลอยู่ในไฟล์ Excel | ผู้รับผิดชอบอนุมัติ แล้วเขียนกลับระบบคุณภาพ |
| ผล | 10 วันต่อเรื่อง | เป้าหมาย 3 วัน (ต้องวัด baseline ก่อน) |

### มุมวิพากษ์
- **ภาพของผู้ขายบริการ** — Climb ทำงานบน Databricks (อนุมานจากภาพ) ชั้นล่างจึงผูกกับชื่อสินค้า หลักการหกชั้นเป็นกลางกว่าชั้นล่าง
- **ไม่มีลำดับเริ่ม** — ภาพบอกว่ามีอะไรบ้าง ไม่บอกว่าเริ่มจากกระบวนการไหน หรือจะทำฐานเท่าไรก่อนได้ผลแรก ถ้าสร้างฐานครบทุกโดเมนก่อน อาจใช้เวลานานจนผู้บริหารหมดความอดทน
- **L3 อยู่เหนือ L2** — ปกติ master data เป็นของที่ data product อ้างถึง การวางไว้ชั้นบนอาจสื่อว่าเป็นชั้นที่ผูกทุกโดเมนเข้าหากันก่อนส่งให้ semantic layer (อนุมาน)
- **GxP กับ AI ยังยาก** — การ validate ระบบที่ผลลัพธ์ไม่แน่นอนตามแนว risk-based ยังเป็นเรื่องที่แต่ละองค์กรต้องตีความ ภาพใส่ไว้ในกล่องเดียว แต่ในงานจริงเป็นงานใหญ่
- **บริบทไทย** — กรอบกำกับในภาพเป็นของสหรัฐฯ และยุโรป องค์กรไทยต้องเทียบกับข้อกำหนดของหน่วยงานกำกับในไทยและคู่ค้าต่างประเทศของตัวเอง

### นำไปใช้
- **หัวหน้าฝ่ายความปลอดภัย / คุณภาพ** · ตัดสินว่า data product ไหนเป็นของฝ่าย · วัดเวลาสืบสวนต่อเรื่อง (ต้องวัดก่อน)
- **ทีม data platform** · ตัดสินว่าโครงการ AI ใหม่ต้องใช้ท่อและ master data กลาง · วัดสัดส่วนงานที่ใช้ซ้ำในโครงการถัดไป
- **ผู้บริหาร AI / CDO** · ตัดสินว่าใครเป็นเจ้าของ semantic layer และนโยบาย agent · วัดเวลาจาก pilot ถึง production ของโครงการที่สองเทียบโครงการแรก

### คนฟังอาจถาม
1. ต้องใช้ Databricks ไหม → ไม่จำเป็น หลักหกชั้นใช้ได้กับแพลตฟอร์มอื่น แต่ชื่อเครื่องมือในชั้นล่างต้องเปลี่ยน
2. ต้องสร้างฐานครบก่อนค่อยทำ AI หรือ → เริ่มจากกระบวนการเดียวที่ข้ามฝ่าย สร้างฐานเท่าที่เส้นนั้นใช้ แล้วโครงการถัดไปต่อยอด (ความเห็น)
3. Semantic layer ต่างจาก data catalog อย่างไร → catalog บอกว่ามีข้อมูลอะไรอยู่ไหน semantic layer บอกว่าคำและตัวชี้วัดหมายถึงอะไร คำนวณอย่างไร ใครรับรอง

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| GxP | กลุ่มแนวปฏิบัติที่ดีในงานยาและชีววิทยาศาสตร์ เช่น GMP, GCP, GLP, GVP | มาตรฐานที่หน่วยงานกำกับตรวจ | ระบบที่แตะงานเหล่านี้ต้องพิสูจน์ได้ว่าทำงานถูกต้อง | ระบบบันทึก batch ต้อง validate | คิดว่า GxP เป็นกฎหมายฉบับเดียว |
| Write-back | การเขียนผลที่อนุมัติแล้วกลับไปยังระบบต้นทาง | ผลจาก AI ไม่ค้างอยู่ข้างนอก | ระบบหลักยังเป็นแหล่งความจริงเดียว ตรวจสอบย้อนหลังได้ | รายงาน deviation ที่อนุมัติแล้วบันทึกในระบบคุณภาพ | ให้ AI เขียนกลับเองโดยไม่มีคนอนุมัติ |
| Computer Software Assurance (CSA) | แนวทางของ FDA ที่ให้ตรวจซอฟต์แวร์ตามระดับความเสี่ยง แทนการทำเอกสารทุกอย่างเท่ากัน | ตรวจหนักเฉพาะจุดเสี่ยง | ลดภาระ validation โดยยังคุมความเสี่ยง | ทดสอบลึกเฉพาะฟังก์ชันที่กระทบคุณภาพยา | คิดว่าเลิก validate ได้ |
| Pharmacovigilance | งานเฝ้าระวังความปลอดภัยของยาหลังออกสู่ตลาด | ติดตามอาการไม่พึงประสงค์ | ปกป้องผู้ป่วยและรักษาใบอนุญาตยา | รวบรวมรายงานอาการ ประเมิน ส่งหน่วยงานกำกับ | มองเป็นงานเอกสารล้วน |
| Controlled terminology | ชุดคำและรหัสมาตรฐานที่บังคับใช้ | พจนานุกรมรหัสกลาง | ทำให้ข้อมูลข้ามระบบและข้ามประเทศเทียบกันได้ | MedDRA สำหรับอาการไม่พึงประสงค์ | แต่ละฝ่ายตั้งรหัสเอง |

[[glossary#Data product]] · [[glossary#Semantic layer]] · [[glossary#Reference architecture]] · [[glossary#Unity Catalog]] · [[glossary#Genie Ontology]] · [[glossary#Lakehouse]]

## ทบทวนความจำ
1. ปัญหาที่ Climb ชี้ในโครงการ AI ของ life sciences มีสองข้ออะไร → แก้ทีละขั้นจนกระบวนการทั้งเส้นไม่เปลี่ยน · แต่ละโครงการสร้าง pipeline และ governance ใหม่เอง
2. ฐานร่วมสามอย่างที่ reference architecture เสนอคืออะไร → data product ที่ใช้ร่วมกัน · semantic layer กลาง · governance ศูนย์กลาง
3. หกชั้นแบ่งเป็นสามกลุ่มอะไร → Data foundation (L1–L3) · Knowledge (L4) · Intelligence (L5–L6)
4. Semantic layer ในภาพมีอะไรบ้าง และใครเป็นเจ้าของ → glossary · ontology · governed metrics · business rules · certified queries เจ้าของคือธุรกิจ
5. Trust & governance ในภาพมีห้าหมวดอะไร → data governance · AI & agent governance · GxP & quality · privacy & AI regulation · security & operations

## เชื่อมโยง
- [[2026-12-07-ai-first-architecture-five-layers]] — ห้าชั้น AI-first ที่โครงคล้ายกัน แต่ภาพนี้เพิ่ม orchestration, write-back และ GxP
- [[2026-11-12-context-ontology-semantic-layer]] — สามชั้นความหมายที่ L4 รวมไว้
- [[2026-12-04-anatomy-of-a-data-product]] — data product มีเจ้าของและสัญญา (L2)
- [[2026-12-03-ontology-connective-tissue-agentic-ai]] — Genie Ontology ในชั้น knowledge

## ภาคผนวก
### โครงสร้างภาพ
หัว "Life Sciences Reference Architecture" พร้อมโลโก้ Climb · แถบ business domains ด้านบน · กล่อง Sources ซ้าย · หกชั้นตรงกลาง (L6–L5 สีเข้ม, L4 ฟ้าอมเทา, L3–L1 ขาว) · Orchestration (พื้นฟ้าอ่อน) และ Trust & governance (พื้นส้มอ่อน) ขวา · แถบ Databricks สีเข้มด้านล่าง · "CLIMB GROUP, INC." มุมขวาล่าง

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง |
|---|---|---|
| Climb เผยแพร่ reference architecture นี้ | ⚠️ ยังไม่ได้ตรวจ — ค้นไม่พบหน้าเผยแพร่ ใช้ตามโพสต์ที่ผู้ใช้แนบ | — |
| Genie Ontology เป็นสินค้าของ Databricks ใช้ความหมายที่กำหนดผ่าน Unity Catalog | ✅ ยืนยัน (เอกสารผู้ผลิต) | [Databricks docs — Genie Ontology](https://docs.databricks.com/gcp/en/genie/genie-ontology) · [Databricks blog](https://databricks.com/blog/announcing-ga-genie-ontology) |
| OntoBricks เป็นโครงการ Databricks Labs (ไม่มี SLA) | ✅ ยืนยัน (บทวิเคราะห์ภายนอก) | [Atlan — Genie Ontology](https://atlan.com/know/ai-agent/databricks/genie-ontology/) |
| ICH E6(R3) มีผลใน EU 23 ก.ค. 2025 · FDA เผยแพร่ฉบับสุดท้าย ก.ย. 2025 | ✅ ยืนยัน | [HPRA](https://www.hpra.ie/news-events/news/article/revised-good-clinical-practice-guideline-ich-e6-(r3)) · [FDA](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/e6r3-good-clinical-practice-gcp) |
| CSA ของ FDA เป็นแนวทางฉบับสุดท้าย (ก.ย. 2025) สำหรับซอฟต์แวร์การผลิตและระบบคุณภาพเครื่องมือแพทย์ | ✅ ยืนยัน | [Hogan Lovells](https://www.hoganlovells.com/en/publications/fda-finalizes-computer-software-assurance-guidance-for-production-and-quality-system-software) · [NSF](https://www.nsf.org/life-science-regulatory-news/fda-final-guidance-computer-software-assurance-csa) |
| GAMP 5 เป็นคู่มือของ ISPE (ฉบับที่ 2) ไม่ใช่กฎหมาย | ✅ ยืนยัน | [ISPE](https://ispe.org/pharmaceutical-engineering/january-february-2026/gampr-and-ich-gcp-e6-standards-keep-clinical) |

### แหล่งอ้างอิง
- Climb Group — Life Sciences Reference Architecture (ภาพ + โพสต์ LinkedIn ที่ผู้ใช้แนบ)
- Databricks — Genie Ontology docs; Thoughtworks — "Agents on Databricks: the platform is ready, your business context is not"

## ถ้อยคำจากต้นฉบับ
- หัวเรื่อง: "Life Sciences Reference Architecture" · โลโก้ CLIMB · ปุ่ม SHOW COMPONENTS / EXPLORE USE CASES
- Business domains: RESEARCH & DEVELOPMENT (Research & discovery · Clinical development · CMC & pharmaceutical development · Regulatory affairs) · OPERATIONS (Manufacturing & supply · Quality) · MEDICAL & SAFETY (Pharmacovigilance & safety · Medical affairs) · COMMERCIAL (Market access & HEOR · Sales & marketing · Patient services)
- L6 Applications & workflows — "Workflows, copilots, and review applications used by staff. Approved outcomes are written back to source systems."
- L5 AI & agents — agents with defined instructions, governed model and tool access, retrieval, and pre-release evaluation
- L4 Semantic layer — business glossary, ontology, governed metrics, business rules, certified queries, owned by the business
- L3 Master & reference data — shared identifiers for products, studies, sites, materials, suppliers, customers, patients + controlled terminologies
- L2 Domain data products — curated, quality-checked datasets by business domain, each with a named owner
- L1 Ingest & integrate — batch, streaming, document, standards-based, partner data into the lakehouse with lineage
- กลุ่มชั้น: INTELLIGENCE · KNOWLEDGE · DATA FOUNDATION · ลูกศร LINKED · BUSINESS-READY · DATA IN · WRITE-BACK
- Sources: INTERNAL (R&D and clinical systems · Safety & regulatory · Manufacturing & quality · ERP & supply chain · Commercial CRM · Medical information · Documents & content) · EXTERNAL (CROs, CMOs & partners · Real-world data · Syndicated & channel data · Payers & health authorities)
- Orchestration: Processes & agents (business workflows · task routing & approvals · multi-agent coordination) · Events & APIs (event triggers · system integration read and write-back · alerts & notifications) · Data pipelines (jobs & schedules · dependencies · data refresh)
- Trust & governance: Data governance (stewardship · data quality · lineage · classification) · AI & agent governance (agent identity · guardrails · risk-tiered oversight policy · audit trail) · GxP & quality (risk-based validation · CSA · GAMP 5 · 21 CFR Part 11 · EU Annex 11 · ICH E6(R3)) · Privacy & AI regulation (GDPR · HIPAA · EU AI Act) · Security & operations (role- & purpose-based access · monitoring · FinOps)
- Databricks Data Intelligence Platform: DATA & ORCHESTRATION (Lakeflow · Delta Lake · Delta Sharing) · GOVERNANCE (Unity Catalog · ABAC · Lineage · Unity Gateway) · KNOWLEDGE (Genie Ontology · OntoBricks (Labs) · Metric Views · Unity Catalog Pages) · AI & APPS (Genie Agents · Agent Bricks · Databricks Apps)
- คำพูดเด่นจากโพสต์: "every project adding to a foundation for broader transformation" — Climb
