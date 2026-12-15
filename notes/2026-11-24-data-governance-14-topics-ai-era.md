---
title: Data governance 14 เรื่อง — ฐานเดิม 8 เรื่อง กับชั้นใหม่ยุค AI 6 เรื่อง
date: 2026-11-24
source: คำขอผู้ใช้ (รายการหัวข้อ 14 เรื่อง) + โน้ตในคลัง + แหล่งอ้างอิงที่ตรวจในวันนี้
type: concept-map
tags: [#data-governance, #AI-ready-data, #data-mesh, #semantic-layer, #AI-governance, #operating-model]
---

# Data governance 14 เรื่อง — ฐานเดิม 8 เรื่อง กับชั้นใหม่ยุค AI 6 เรื่อง

**Infographic:** [data-governance-14-infographic.html](../assets/data-governance-14-infographic.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

## สรุปหน้าเดียว

**แก่นในประโยคเดียว:** 6 เรื่องใหม่ของยุค AI ไม่ได้มาแทน 8 เรื่องเดิม แต่วางอยู่บนฐานนั้น เช่น certified core layer ทำไม่ได้ถ้ายังไม่มี catalog, quality และเจ้าของข้อมูล และ AI governance ก็ทำงานไม่ได้ถ้า operating model ยังไม่ชัดว่าใครตัดสิน

**ภาพเปรียบ:** เหมือนสร้างตึก ชั้นใหม่ของยุค AI (semantic layer, knowledge base, context) คือชั้นบนที่คนเห็น ส่วน 8 เรื่องเดิมคือเสาเข็มและโครง ถ้าเทชั้นบนก่อน ตึกก็จะร้าวตั้งแต่ชั้นแรกที่ใช้งาน

**จำ 3 ข้อ**
1. **ฐานก่อน ชั้นบนทีหลัง:** ชั้น AI แต่ละเรื่องพึ่งฐานเดิมอย่างน้อย 2 เรื่อง ถ้าไล่ดูว่าพึ่งอะไรบ้าง ก็จะรู้ว่าต้องทำอะไรก่อน
2. **มีเจ้าของ มีเกณฑ์ มีตัววัด:** ทุกเรื่องต้องตอบได้ 3 อย่าง คือใครตัดสิน ผ่านเมื่อไร และวัดด้วยตัวเลขอะไร ถ้าตอบไม่ได้ เรื่องนั้นยังเป็นแค่เอกสาร
3. **ทีละ domain ทีละ use case:** เริ่มจาก domain เดียว (เช่น การขาย) ทำให้ครบทั้ง 14 เรื่องแบบบาง ๆ ดีกว่าทำเรื่องเดียวให้ครบทั้งองค์กร

**คำช่วยจำ:** "ฐาน · เกณฑ์ · ทีละโดเมน"

**ภาพรวมเป็นขั้นตอน:** Framework เลือกภาษา → Operating model กำหนดคนตัดสิน → Catalog + Quality + Domain ทำให้ข้อมูลมีที่มาและมีเจ้าของ → Certified core → Semantic layer + Knowledge base → Context governance → AI readiness ต่อ use case → AI governance คุมการใช้งาน (Literacy กับ Maturity & metrics ใช้ตลอดทุกขั้น)

**Think on Your Feet (60–90 วินาที)**
> ทุกวันนี้เวลาคุยเรื่อง data governance จะมีคำใหม่เพิ่มขึ้นมาเรื่อย ๆ เช่น semantic layer, context governance, LLM knowledge base ผมขอเสนอว่าคำใหม่เหล่านี้ไม่ได้มาแทนของเดิม แต่วางต่อจากของเดิม ผมจะเล่าเป็นสามช่วงคือ อดีต ปัจจุบัน และสิ่งที่ควรทำต่อ **ช่วงแรก**คือของเดิม 8 เรื่อง ตั้งแต่ framework, roadmap, คนและบทบาท, catalog, quality, maturity, domain ไปจนถึง literacy ทั้งหมดนี้ทำเพื่อให้ "คน" เชื่อตัวเลขได้ **ช่วงที่สอง**คือตอนนี้ ผู้ใช้ข้อมูลมีทั้งคนและ AI agent จึงต้องมีชั้นใหม่ ได้แก่ชุดข้อมูลกลางที่รับรองแล้ว สูตรที่นิยามไว้ที่เดียว คลังเอกสารที่ AI อ่าน และกติกาว่าใครส่งบริบทอะไรให้ agent ได้ **ช่วงที่สาม**คือลำดับการทำ ให้เลือก domain เดียวแล้วทำให้ครบแบบบาง ๆ เช่น ยอดขายที่ certified แล้ว 10 ตัว มีเจ้าของ และ AI ตอบได้พร้อมบอกว่ามาจากตารางไหน ถ้าจะจำแค่ประโยคเดียว ให้จำว่าชั้นใหม่ของยุค AI ไม่เคยแข็งแรงกว่าฐานที่มันวางอยู่

**ทำพรุ่งนี้ได้เลย 1 อย่าง:** เลือกตัวเลข 10 ตัวที่ผู้บริหารถามบ่อยที่สุด แล้วเขียนเจ้าของ สูตร ตารางต้นทาง และวันที่ตรวจล่าสุดของแต่ละตัวลงตารางเดียว ตารางนี้จะเป็นจุดเริ่มของ catalog, quality, certified core และ semantic layer ไปพร้อมกัน

**⚠️ ข้อควรระวัง**
- DAMA-DMBOK 3.0 ยังไม่ออก ฉบับที่ใช้อยู่คือ DMBOK 2 Revised (2024) ส่วนข่าวที่บอกว่าจะออกปี 2027 มาจากแหล่งภายนอก ซึ่ง DAMA เองยังไม่ได้ประกาศ
- คำว่า "certified core layer", "context governance" และ "LLM knowledge base" ยังไม่มีนิยามมาตรฐานกลาง ความหมายในโน้ตนี้เป็นการเรียบเรียงจากคลังของเรา (อนุมาน) ก่อนคุยกับลูกค้าจึงควรตกลงนิยามให้ตรงกันก่อน

---

## ศึกษาให้เข้าใจ

### คำถามที่โน้ตนี้ตอบ
หัวข้อ data governance ที่เคยมี 8 เรื่อง แต่ละเรื่องคืออะไร และพอเข้ายุค AI ได้เพิ่มมาอีก 6 เรื่อง เรื่องใหม่เหล่านี้ต่อกับเรื่องเดิมอย่างไร องค์กรไทยขนาดกลางถึงใหญ่ควรเริ่มเรื่องไหนก่อน

### ต้นฉบับพูดว่า vs ตีความ
| ต้นทาง (คำขอ / แหล่งที่ตรวจ) | ตีความ |
|---|---|
| ผู้ใช้แยกเป็น 8 เรื่องเดิมกับ 6 เรื่องใหม่ | การแยกเป็นสองกลุ่มบอกเราว่าผู้ใช้ข้อมูลเปลี่ยนไป จากคนอย่างเดียวเป็นคนกับ agent (อนุมาน) |
| Data Mesh มี 4 หลักการที่ "ต้องมีครบและพอเพียงเมื่อรวมกัน" (Dehghani) | domain ที่ไม่มี self-serve platform และ federated governance จะกลายเป็นต่างคนต่างทำ |
| Gartner (ก.พ. 2025): จนถึงปี 2026 องค์กรจะทิ้งโครงการ AI 60% ที่ไม่มีข้อมูลพร้อมใช้กับ AI รองรับ | AI readiness ควรวัดเป็นราย use case ไม่ใช่วัดคะแนนรวมขององค์กร |
| Gartner (ก.ย. 2026): องค์กรที่มองข้ามปัญหาวัฒนธรรมด้าน data governance 60% จะคุม AI ไม่สำเร็จภายในปี 2027 | Literacy และ operating model เป็นเงื่อนไขของ AI governance ไม่ใช่หัวข้อเสริม |
| DAMA UK (2013) กำหนดมิติคุณภาพข้อมูลไว้ 6 มิติ | ใช้ 6 มิตินี้เป็นภาษากลางของ quality rule ได้ ส่วน AI เพิ่มอีก 2 มิติ คือความสดของเอกสาร และสิทธิ์ใช้ (ความเห็น) |

### หลักการ (6 ข้อ)
1. **ชั้นบนพึ่งชั้นล่าง:** ไล่ดูว่าแต่ละเรื่องพึ่งอะไร ก่อนจัดลำดับ roadmap เพราะถ้าทำชั้นบนก่อน ก็ต้องย้อนกลับมาทำชั้นล่างอยู่ดี
2. **ตัดสินโดยคน บังคับใช้ด้วยระบบ:** governance ที่ไม่มีระบบช่วยตรวจทุกวันจะหยุดทำงานภายในไม่กี่เดือน
3. **ข้อมูลสำคัญก่อน (critical data elements):** เริ่มจากข้อมูล 10–30 ตัวที่ใช้ตัดสินใจจริง ไม่ใช่ทั้งคลัง
4. **เจ้าของอยู่ฝั่งธุรกิจ:** IT ดูแลระบบ แต่ธุรกิจตัดสินว่าความหมายและเกณฑ์คุณภาพคืออะไร
5. **AI ใช้ได้เฉพาะของที่รับรอง:** ข้อมูลหรือเอกสารที่ยังไม่ certified ให้ agent ใช้ได้แค่ในโหมดทดลอง
6. **วัดผลที่ธุรกิจเห็น:** นับว่าได้ประโยชน์อะไร เช่นคำถามที่ตอบได้ หรือเวลาที่ลดลง ไม่ใช่นับจำนวนนโยบายที่เขียน

---

### กลุ่ม A — ฐานเดิม 8 เรื่อง

#### A1. Frameworks — เลือกภาษากลาง
- **คืออะไร:** แบบแผนที่บอกว่า data governance ประกอบด้วยงานอะไรบ้าง ที่ใช้กันมากมีดังนี้
  - **DAMA-DMBOK:** 11 knowledge areas มี governance อยู่ตรงกลาง ฉบับที่ใช้คือ 2 Revised (2024) ส่วน 3.0 ยังอยู่ระหว่างพัฒนา
  - **EDM Council DCAM:** เน้นการประเมิน capability ฉบับ v3 มี 8 component เปิดให้เฉพาะสมาชิก
  - **CMMI-style maturity:** ใช้สำหรับให้คะแนนระดับ
  - **Data Mesh:** เป็นแนวทางการจัดองค์กรและเจ้าของ ไม่ใช่ framework ครบชุด
- **ทำไม:** ให้ทุกคนเรียกงานเดียวกันด้วยชื่อเดียวกัน และรู้ว่ายังขาดส่วนไหน
- **ของที่ต้องได้:** หน้าเดียวที่แมปงานขององค์กรเข้ากับ framework ที่เลือก บอกว่าทำอะไรอยู่ อะไรยังไม่ทำ และทำไม
- **วัด:** จำนวน knowledge area ที่มีเจ้าของและมีแผน
- **กับดัก:** เอา DMBOK ทั้งเล่มมาทำเป็นโปรแกรม ทำให้ได้ 11 โครงการพร้อมกันแต่ไม่มีเรื่องไหนเสร็จ ควรใช้ framework เป็นแผนที่ ไม่ใช่รายการงานที่ต้องทำให้ครบ
- **ลิงก์:** [[2026-11-11-eea-part20-capability-maturity-coherence]] · [[glossary#DAMA-DMBOK]] · [[glossary#DCAM]]

#### A2. Roadmap — ลำดับงานที่พึ่งกัน
- **คืออะไร:** ลำดับการทำตาม dependency ผูกกับ use case ทางธุรกิจ
- **ทำไม:** งบและคนมีจำกัด roadmap จึงต้องตอบให้ได้ว่าไตรมาสนี้ปลดล็อกการตัดสินใจเรื่องอะไร
- **ของที่ต้องได้:** แผน 3 ระยะ ตัวอย่างข้างล่างเป็นตัวอย่างสมมติ
  - **0–90 วัน:** เลือก 1 domain และ 10 ตัวเลขสำคัญ ตั้งเจ้าของ เขียน DQ rule และวัด maturity baseline
  - **3–6 เดือน:** ทำ certified core และ semantic metric ของ domain นั้น จากนั้นทำ AI use case แรกบนข้อมูลที่ certified แล้ว
  - **6–12 เดือน:** ขยายไป domain ที่สอง ทำ data contract, context policy และ AI gate แล้วเริ่มโปรแกรม literacy
- **วัด:** จำนวน use case ที่ใช้ข้อมูลที่ certified แล้ว และเวลาตั้งแต่ขอข้อมูลจนได้ใช้
- **กับดัก:** roadmap ที่เรียงตามระบบ (ติดตั้ง catalog ก่อน แล้วค่อยหา use case) ทำให้ได้เครื่องมือที่ไม่มีคนใช้
- **ลิงก์:** [[2026-11-13-thai-5b-enterprise-ops-systems-ai-readiness]] · [[2026-11-12-sales-e2e-readiness-example]]

#### A3. Operating model and roles — ใครตัดสิน ใครทำ
- **คืออะไร:** โครงคนและเส้นการตัดสินใจ แบ่งเป็น 3 แบบ
  - **รวมศูนย์:** มี data office กลางเป็นผู้ตัดสิน
  - **กระจาย:** แต่ละ domain ตัดสินเอง
  - **Federated:** ส่วนกลางวางมาตรฐาน แล้วให้ domain เป็นเจ้าของข้อมูล
- **บทบาทหลัก**
  | บทบาท | อยู่ฝั่ง | รับผิดชอบ |
  |---|---|---|
  | Data owner | ผู้บริหารธุรกิจ | อนุมัติความหมาย เกณฑ์คุณภาพ และสิทธิ์ใช้ (A ใน RACI) |
  | Data steward | ธุรกิจ (คนทำงานจริง) | ดูแลนิยาม ตรวจ DQ issue และตอบคำถามประจำวัน |
  | Data custodian / platform | IT | ดูแลระบบ backup สิทธิ์ทางเทคนิค และ pipeline |
  | Data product owner | domain | ดูแล data product ให้มี SLA และสัญญา (contract) |
  | Governance council | ข้ามหน่วย | ตัดสินเรื่องที่ข้าม domain และอนุมัติมาตรฐาน |
  | AI/model owner + risk (เส้นที่ 2) | ธุรกิจ + ความเสี่ยง | อนุมัติ use case AI และติดตามผล |
- **ของที่ต้องได้:** RACI ของข้อมูลสำคัญ 10 ตัวแรก และปฏิทินประชุม council (ตัวอย่าง: เดือนละครั้ง 60 นาที)
- **วัด:** % ของ critical data element ที่มี owner และ steward ระบุชื่อ และเวลาปิด issue
- **กับดัก:** ตั้งให้ IT เป็นเจ้าของข้อมูล ทำให้นิยามผิดตั้งแต่ต้น และ steward ที่ไม่มีเวลาให้จริง (ถ้าไม่ได้ตัดภาระงานอื่นออก ก็มีแค่ชื่อ)
- **ลิงก์:** [[2026-11-12-ai-governance-raci-who-owns-ai]] · [[2026-11-23-ai-governance-target-operating-model]] · [[glossary#Data owner / Data steward]] · [[glossary#Federated governance]]

#### A4. Data catalog — หาเจอ รู้ที่มา รู้ว่าเชื่อได้แค่ไหน
- **คืออะไร:** ทะเบียนของข้อมูล เก็บสิ่งเหล่านี้
  - ชื่อ ความหมาย และเจ้าของ
  - ที่มา (lineage)
  - ความสด
  - ระดับความลับ
  - สถานะ certified
- **ทำไม:** คนและ AI ใช้ข้อมูลผิดตัวเพราะหาตัวที่ถูกไม่เจอ หรือไม่รู้ว่าตัวไหนยังใช้อยู่
- **ของที่ต้องได้:** business glossary ที่ผูกกับตารางจริง มี lineage จาก source ไปถึง dashboard ของ 10 ตัวเลขแรก
- **วัด:** % ตารางที่ใช้จริงที่มีเจ้าของและคำอธิบาย และเวลาเฉลี่ยในการหาข้อมูล (ต้องวัด baseline ก่อน)
- **กับดัก:** catalog ที่เติมด้วยมือ ซึ่งจะเก่าภายใน 3 เดือน ควรดึง metadata อัตโนมัติจาก pipeline และ CI
- **ลิงก์:** [[2026-11-23-ai-data-lineage-provenance-trust]] · [[glossary#Data catalog / Lineage]] · [[glossary#Unity Catalog]]

#### A5. Data quality — ผ่านเกณฑ์เมื่อไร ใครแก้
- **คืออะไร:** เกณฑ์และการตรวจตาม 6 มิติของ DAMA UK
  - accuracy: ตรงกับความจริง
  - completeness: ครบ
  - consistency: ตรงกันข้ามระบบ
  - timeliness: ทันเวลา
  - uniqueness: ไม่ซ้ำ
  - validity: อยู่ในรูปแบบที่กำหนด
- **ทำไม:** ถ้าคุณภาพไม่มีเกณฑ์ ก็จะเถียงกันว่าข้อมูลดีหรือไม่ดีไปเรื่อย ๆ
- **ของที่ต้องได้:**
  - DQ rule ต่อ critical data element พร้อม threshold
  - quarantine สำหรับแถวที่ไม่ผ่าน
  - เส้นทาง issue ไปหา steward
- **วัด:** DQ score ต่อมิติ จำนวน incident และเวลาแก้
- **กับดัก:** ตรวจที่ dashboard ปลายทางแทนที่จะตรวจตอนข้อมูลเข้า และลบแถวเสียทิ้งเงียบ ๆ โดยไม่เก็บไว้ตรวจ
- **ลิงก์:** [[2026-11-12-databricks-medallion-architecture-guide]] · [[glossary#Quality gate]] · [[glossary#Data quality dimensions]]

#### A6. Maturity and metrics — วัดว่าอยู่ตรงไหน และดีขึ้นไหม
- **คืออะไร:** ระดับ maturity 1–5 แบบ CMMI
  1. เริ่มต้น
  2. ทำซ้ำได้
  3. มีมาตรฐาน
  4. วัดผลได้
  5. ปรับต่อเนื่อง
  - ใช้คู่กับตัวชี้วัดผลลัพธ์
  - DCAM ให้คะแนนตาม component ส่วน DMBOK ให้ตาม knowledge area
- **ตัวชี้วัด 3 ชั้น**
  | ชั้น | ตัวอย่าง |
  |---|---|
  | กิจกรรม | จำนวน CDE ที่มีเจ้าของ จำนวน DQ rule |
  | ผลลัพธ์ข้อมูล | DQ score, % ตารางที่ certified, % dashboard ที่ใช้ semantic metric |
  | ผลธุรกิจ | เวลาปิดงบ เวลาตอบคำถามผู้บริหาร % คำตอบ AI ที่อ้างแหล่ง certified |
- **ของที่ต้องได้:** baseline ปีแรกและประเมินซ้ำทุก 6 เดือน
- **วัด:** การเปลี่ยนของตัวชี้วัดผลลัพธ์ ไม่ใช่การเปลี่ยนของคะแนนระดับอย่างเดียว
- **กับดัก:** ทำ maturity assessment ใหญ่แล้วจบที่รายงาน และไล่ให้ทุกเรื่องถึงระดับ 5 ซึ่งไม่จำเป็น ระดับเป้าหมายควรตั้งตามความสำคัญของแต่ละเรื่อง
- **ลิงก์:** [[2026-11-11-eea-part20-capability-maturity-coherence]] · [[glossary#Capability maturity model (CMMI)]]

#### A7. Domains and Data Mesh — เจ้าของอยู่ใกล้ข้อมูล
- **คืออะไร:** 4 หลักการของ Dehghani
  1. domain เป็นเจ้าของข้อมูลของตัวเอง
  2. data as a product
  3. self-serve data platform
  4. federated computational governance
- **ทำไม:** ส่วนกลางทีมเดียวรับคำขอจากทุกหน่วยไม่ไหว และไม่เข้าใจความหมายเท่าคนในงานนั้น
- **ของที่ต้องได้:** แผนที่ domain (เช่น ขาย คลัง การเงิน) และ data product ตัวแรกที่มีสิ่งเหล่านี้
  - เจ้าของ
  - สัญญา (schema, SLA, DQ)
  - หน้าใน catalog
- **วัด:** จำนวน data product ที่มีคนใช้นอก domain และ % ที่ผ่าน contract test
- **กับดัก:** เปลี่ยนชื่อทีมเป็น domain แต่ไม่มี platform กลางและไม่มีมาตรฐานร่วม ทำให้ได้ silo ใหม่ องค์กรขนาดกลางมักยังไม่ต้องใช้ mesh เต็มรูป แค่เริ่มจาก "เจ้าของเป็นราย domain" ก็พอ (ความเห็น)
- **ลิงก์:** [[2026-11-17-data-fabric-mesh-knowledge-graph]] · [[2026-11-11-onelake-five-architecture-patterns]] · [[glossary#Data mesh]] · [[glossary#Data product]] · [[glossary#Data contract]]

#### A8. Data literacy — อ่านเป็น ถามเป็น ใช้เป็น
- **คืออะไร:** ความสามารถของคนในการอ่าน ตั้งคำถาม และใช้ข้อมูลตัดสินใจ ยุค AI เพิ่มเรื่องเหล่านี้เข้ามา
  - การรู้ว่า AI ตอบจากอะไร
  - การตรวจคำตอบ
  - การรู้ว่าเมื่อไรไม่ควรใช้ AI
- **ทำไม:** governance ล้มเพราะคนไม่เข้าใจว่าทำไปเพื่ออะไร ซึ่ง Gartner ก.ย. 2026 ชี้เรื่องวัฒนธรรมไว้ ส่วน EU AI Act มาตรา 4 กำหนดให้องค์กรดูแล AI literacy ของคนที่ใช้งาน AI (ใช้กับองค์กรไทยที่ทำธุรกิจใน EU)
- **ของที่ต้องได้:** หลักสูตรสั้นตามบทบาท
  - ผู้บริหาร: อ่าน metric และถามที่มา
  - steward: เขียนนิยามและ DQ rule
  - ผู้ใช้ทั่วไป: ใช้ semantic layer และตรวจคำตอบ AI
- **วัด:** % คนที่ใช้ self-service จริงหลังอบรม 30 วัน และจำนวนคำถามซ้ำที่ส่งมาให้ทีม data
- **กับดัก:** อบรมครั้งเดียวทั้งองค์กรแล้วไม่ผูกกับงานจริง ควรสอนบนตัวเลขของหน่วยนั้นเอง
- **ลิงก์:** [[2026-11-16-claude-code-data-engineer]] · [[glossary#Data literacy]]

---

### กลุ่ม B — ชั้นใหม่ยุค AI 6 เรื่อง (เรียงจากล่างขึ้นบน)

#### B1. Certified core layer — ชุดข้อมูลกลางที่รับรองแล้ว
- **คืออะไร:** ตาราง Gold ชุดเล็กที่ผ่านเกณฑ์ครบ ได้แก่
  - มีเจ้าของ
  - ผ่าน DQ rule
  - มี lineage
  - กระทบยอดกับบัญชีได้
  - ติดป้าย `certified`
  - คนและ AI ใช้ชุดเดียวกัน (อนุมาน: เป็นการรวมแนวคิด certified dataset, Gold layer และ data product)
- **พึ่งฐาน:** A4 catalog · A5 quality · A3 owner · A7 domain
- **ทำไม:** AI จะตอบตัวเลขได้ตรงเท่ากับตารางที่มันอ่านเท่านั้น ถ้ามีตารางยอดขาย 5 ตัวที่ค่าไม่ตรงกัน agent ก็จะเลือกตัวใดตัวหนึ่งแบบสุ่ม
- **ของที่ต้องได้:** รายการตาราง certified ของ domain แรก พร้อมเกณฑ์ "ผ่านเมื่อ…" ที่เขียนไว้ และเส้นทางขอ certify หรือถอนสถานะ
- **วัด:** % คำถามผู้บริหารที่ตอบจากตาราง certified และจำนวนตารางซ้ำที่ปลดระวางได้
- **กับดัก:** certify ทีเดียวแล้วไม่ตรวจซ้ำ สถานะควรหมดอายุเองถ้า DQ ไม่ผ่าน
- **ลิงก์:** [[2026-11-11-medallion-gold-layer-use-case]] · [[2026-11-12-sales-e2e-readiness-example]] · [[glossary#Certified dataset]] · [[glossary#Gold layer]] · [[glossary#Certified core layer]]

#### B2. Semantic layer — นิยามสูตรไว้ที่เดียว
- **คืออะไร:** ชั้นเหนือ Gold ที่เก็บสิ่งเหล่านี้ไว้เป็นโค้ด
  - สูตร metric เช่น net_sales, AOV
  - มิติที่ใช้ตัดดูข้อมูล
  - ความสัมพันธ์ระหว่างข้อมูล
  - dashboard, Excel และ AI เรียกใช้สูตรเดียวกัน
- **พึ่งฐาน:** B1 certified core · A4 glossary · A3 owner ของแต่ละ metric
- **ทำไม:** text-to-SQL ที่เขียนสูตรเองทุกครั้งให้คำตอบไม่คงที่ ถ้าให้ AI เรียก metric ที่นิยามไว้แล้ว คำตอบจะตรงกับ dashboard
- **ของที่ต้องได้:** metric 10 ตัวแรกในรูปแบบโค้ด (dbt semantic model, Power BI semantic model หรือ OSI) โดยทุกตัวมีเจ้าของ และ CI จะล้มถ้า metric ไม่มีเจ้าของ
- **วัด:** % dashboard ที่ใช้ semantic metric และจำนวนสูตรซ้ำที่ตรวจพบ
- **กับดัก:** มี semantic layer หลายชั้นในหลายเครื่องมือ ซึ่งก็คือปัญหาเดิมในชื่อใหม่
- **ลิงก์:** [[2026-11-12-context-ontology-semantic-layer]] · [[2026-11-12-modern-data-platform-meaning-layers]] · [[glossary#Semantic layer]] · [[glossary#Open Semantic Interchange (OSI)]]

#### B3. LLM knowledge base — คลังเอกสารที่ AI อ่าน
- **คืออะไร:** คลังเอกสารที่ไม่มีโครงสร้าง เช่น นโยบาย คู่มือ สัญญา และ FAQ ที่ทำ index ไว้ให้ RAG หรือ agent ใช้ เก็บสิ่งเหล่านี้ด้วย
  - เจ้าของ
  - เวอร์ชัน
  - วันหมดอายุ
  - ระดับสิทธิ์
- **พึ่งฐาน:** A4 catalog (ทะเบียนแหล่ง) · A5 quality (ความสดและเอกสารซ้ำ) · A3 owner
- **ทำไม:** AI ที่อ่านคู่มือฉบับเก่าจะตอบผิดอย่างมั่นใจ และเอกสารที่ไม่มีระดับสิทธิ์อาจทำให้ข้อมูลลับรั่วผ่านคำตอบ
- **ของที่ต้องได้:**
  - RAG source inventory (แหล่ง · เจ้าของ · เวอร์ชัน · วันตรวจ · สิทธิ์)
  - กติกาว่าเอกสารเก่ากว่า N เดือนต้องตรวจซ้ำ
  - index ที่ระบุเวอร์ชัน
- **วัด:** % คำตอบที่อ้างเอกสารปัจจุบัน และจำนวนเอกสารที่เลยวันตรวจ
- **กับดัก:** โยนทั้ง SharePoint เข้า vector store เพราะสิทธิ์และเวอร์ชันหายไปตั้งแต่วันแรก
- **ลิงก์:** [[2026-11-23-ai-data-lineage-provenance-trust]] · [[glossary#RAG source inventory]] · [[glossary#Dataset / index versioning]] · [[glossary#LLM knowledge base]]

#### B4. Context governance — ใครส่งบริบทอะไรให้ agent ได้
- **คืออะไร:** กติกาว่า agent แต่ละตัวได้บริบทอะไรบ้าง มีอะไรบ้างดังนี้
  - ข้อมูล
  - metric
  - เอกสาร
  - ความจำ
  - เครื่องมือ
  - เกณฑ์รับบริบทเข้า (context admission)
  - ขนาดบริบทที่พอดี (minimum sufficient context)
  - อายุของความจำ
  - การบันทึกว่าตอบจากบริบทไหน
- **พึ่งฐาน:** B1–B3 (ของที่จะส่ง) · A3 roles (ใครอนุมัติ) · A4 catalog (ระดับความลับ)
- **ทำไม:** agent ที่ได้บริบทมากเกินจะตอบหลุดประเด็นและเสี่ยงรั่ว ส่วน agent ที่ได้บริบทน้อยเกินจะเดา
- **ของที่ต้องได้:** context policy ต่อ agent มีสิ่งเหล่านี้ และ log ที่ย้อนดูได้ว่าแต่ละคำตอบใช้บริบทใด
  - แหล่งที่อนุญาต (เฉพาะ certified)
  - ระดับข้อมูลที่ห้าม
  - อายุความจำ
  - ใครอนุมัติเมื่อมีการเพิ่มแหล่ง
- **วัด:** % คำตอบที่ trace ได้ถึงแหล่ง และจำนวนครั้งที่ agent พยายามเข้าแหล่งที่ไม่อนุญาต
- **กับดัก:** คิดว่า prompt คือ governance เพราะกติกาที่อยู่ใน prompt อย่างเดียวบังคับใช้ไม่ได้ ต้องบังคับที่ชั้นข้อมูลและสิทธิ์
- **ลิงก์:** [[2026-11-12-ai-agent-context-types]] · [[2026-11-17-enterprise-context-fabric]] · [[2026-11-23-zero-trust-ai-agents-reference]] · [[glossary#Context admission]] · [[glossary#Minimum sufficient context]] · [[glossary#Context governance]]

#### B5. AI readiness — พร้อมสำหรับ use case นี้หรือยัง
- **คืออะไร:** การประเมินว่าข้อมูล คน กระบวนการ และระบบพร้อมสำหรับ AI use case ที่ระบุหรือยัง ไม่ใช่การให้คะแนนรวมทั้งองค์กร ตามแนวของ Gartner ที่มองว่า AI-ready data ขึ้นกับ use case
- **พึ่งฐาน:** A6 maturity (วิธีให้คะแนน) · B1–B4 (ของที่ต้องพร้อม) · A2 roadmap
- **ทำไม:** Gartner (ก.พ. 2025) คาดว่าองค์กรจะทิ้งโครงการ AI 60% ที่ไม่มีข้อมูลพร้อมรองรับ จนถึงปี 2026 การรู้ก่อนว่าข้อมูลยังไม่พร้อมจึงถูกกว่าทิ้งโครงการทีหลัง
- **ของที่ต้องได้:** checklist ต่อ use case 6 ข้อ ผลเป็น ผ่าน / ผ่านแบบมีเงื่อนไข / ยังไม่พร้อม
  1. ข้อมูล certified ครอบคลุมคำถามไหม
  2. มี metric นิยามไว้ไหม
  3. เอกสารสดและมีสิทธิ์ไหม
  4. มีเจ้าของ use case ไหม
  5. มี baseline ไหม
  6. มีคนตรวจคำตอบไหม
- **วัด:** % use case ที่ผ่าน readiness ก่อนเริ่ม pilot และ % pilot ที่ไปถึง production
- **กับดัก:** ใช้ readiness เป็นเหตุผลไม่เริ่มอะไรเลย ควรเริ่มจาก use case ที่ "ผ่านแบบมีเงื่อนไข" แล้วปิดช่องว่างระหว่างทาง
- **ลิงก์:** [[2026-11-13-thai-5b-enterprise-ops-systems-ai-readiness]] · [[2026-11-11-ai-enterprise-pilot-to-value-gap]] · [[glossary#AI-ready data]]

#### B6. AI governance — คุมการใช้ AI ตลอดอายุ
- **คืออะไร:** กติกา บทบาท และจุดอนุมัติของ AI ตั้งแต่ขอ use case จนปลดระวาง ใช้ three lines model เป็นโครง มีสิ่งเหล่านี้
  - ทะเบียน AI
  - การจัดระดับความเสี่ยง
  - gate ก่อนขึ้น production
  - การเฝ้าดูผล
  - การปลดระวาง
- **พึ่งฐาน:** A3 operating model (ใครตัดสิน) · A1 framework (NIST AI RMF, ISO/IEC 42001) · B4 context governance · B5 readiness
- **ทำไม:** AI ตัดสินใจหรือเสนอการตัดสินใจแทนคน จึงต้องรู้ว่าใครรับผิดชอบเมื่อมันผิด
- **ของที่ต้องได้:**
  - AI register
  - ระดับความเสี่ยง 3 ระดับ
  - gate G1–G5
  - decision rights (Autonomous / Recommend-Only / Human-Approval-Required)
  - รายงานรายไตรมาส
- **วัด:** % AI ในทะเบียนที่มีเจ้าของและผ่าน gate จำนวน incident และเวลาตอบสนอง
- **กับดัก:** ทำ AI governance แยกจาก data governance จนมี 2 council 2 ทะเบียน 2 ชุดบทบาท ควรใช้ council และ owner ชุดเดียวกัน แล้วเพิ่มวาระ AI เข้าไป (ความเห็น)
- **ลิงก์:** [[2026-11-23-ai-governance-target-operating-model]] · [[2026-11-18-six-layers-ai-governance]] · [[2026-11-19-ai-governance-map-6-layers]] · [[glossary#Three lines model]] · [[glossary#Governance gate]] · [[glossary#Decision rights]]

---

### แผนที่การพึ่งพา (ชั้นบนพึ่งชั้นล่าง)
| ชั้นใหม่ | พึ่งฐานเดิม | ถ้าฐานยังไม่มี จะเห็นอาการ |
|---|---|---|
| B1 Certified core | A3 · A4 · A5 · A7 | มีตารางยอดขายหลายตัว ไม่มีใครกล้ารับรอง |
| B2 Semantic layer | B1 · A3 · A4 | AI กับ dashboard ตอบ AOV ไม่ตรงกัน |
| B3 LLM knowledge base | A3 · A4 · A5 | AI อ้างคู่มือฉบับเก่า หรืออ้างเอกสารที่ผู้ถามไม่มีสิทธิ์ |
| B4 Context governance | B1–B3 · A3 · A4 | agent ได้ข้อมูลเกินงาน ตรวจย้อนไม่ได้ว่าตอบจากอะไร |
| B5 AI readiness | A6 · A2 · B1–B4 | pilot ผ่าน demo แต่ไม่ถึง production |
| B6 AI governance | A1 · A3 · B4 · B5 | มี AI ใช้งานอยู่แต่ไม่มีใครรู้ว่ามีกี่ตัว ใครรับผิดชอบ |
| ใช้ตลอด | A8 literacy · A6 metrics | ทำครบแต่ไม่มีคนใช้ หรือรู้ไม่ได้ว่าดีขึ้นไหม |

### ตัวอย่างในองค์กรไทย (ตัวอย่างสมมติ)
บริษัทค้าปลีกขนาดกลางมีสาขา 120 แห่ง ผู้บริหารอยากให้ AI ตอบว่า "ยอดขายสุทธิเดือนนี้ของภาคเหนือเทียบเป้าเป็นอย่างไร"
- **A3:** ผู้อำนวยการฝ่ายขายเป็น owner ของ net_sales และนักวิเคราะห์ฝ่ายขายเป็น steward
- **A4 + A5:** ตาราง sales_daily มีหน้าใน catalog และ DQ rule 4 ข้อ ได้แก่ ไม่ซ้ำ ครบทุกสาขา ทันภายใน 06:00 และกระทบยอดกับ GL
- **B1:** sales_daily ได้ป้าย certified หลังกระทบยอดผ่าน 3 เดือนติด
- **B2:** net_sales และ target_attainment นิยามใน semantic model ที่เดียว
- **B3:** นโยบายการนับยอดคืนสินค้าเข้า knowledge base พร้อมเวอร์ชันและวันตรวจ
- **B4:** agent ฝ่ายขายอ่านได้เฉพาะ semantic metric กับเอกสารนโยบาย ห้ามอ่านตารางเงินเดือน
- **B5:** use case นี้ผ่านแบบมีเงื่อนไข เพราะยังขาด baseline เวลาตอบคำถาม
- **B6:** ลงทะเบียนเป็นความเสี่ยงต่ำ อยู่ในระดับ Recommend-Only และทบทวนทุกไตรมาส

### ห้าเลนส์
- **Business:** governance ที่ผูกกับคำถามของผู้บริหาร 10 ข้อแรกจะได้งบต่อ ส่วนที่ผูกกับเอกสารนโยบายมักโดนตัดงบ ถ้าทำได้จะเห็นการประชุมเถียงเรื่องตัวเลขน้อยลง
- **Process:** ทุกการเปลี่ยน metric หรือแหล่ง AI ต้องผ่าน change request เดียวกัน ถ้าทำได้จะเห็น lead time ตั้งแต่ขอจนได้ใช้ที่ทำนายได้
- **People:** steward ต้องมีเวลาจริง (ตัวอย่าง: 10–20% ของงาน) และได้รับการยอมรับในการประเมินผลงาน ถ้าทำได้จะเห็นคนรู้ว่าต้องถามใคร
- **Technology:** catalog, DQ, semantic layer และ index ควรอยู่ใน pipeline และ CI ไม่ใช่เอกสาร ถ้าทำได้จะเห็นกติกาที่ล้ม build ได้จริง
- **Life:** คล้ายกับจัดบ้านก่อนจ้างแม่บ้าน ถ้ายังไม่บอกว่าของอยู่ตรงไหนและอะไรห้ามแตะ คนช่วยที่เก่งแค่ไหนก็หยิบผิด

### ข้อโต้แย้งและจุดที่ใช้ไม่ได้
- **ข้อโต้แย้งที่แรงที่สุด:** "รอฐานพร้อมก่อนแล้วค่อยทำ AI จะช้าจนคู่แข่งแซง" ข้อนี้มีส่วนจริง ทางออกคือทำ use case แรกไปพร้อมกับฐานของ domain นั้น ไม่ใช่รอให้ฐานพร้อมทั้งองค์กร
- **บริษัทเล็ก (ต่ำกว่า 50 คน):** ไม่ต้องมี council หรือ mesh แค่ owner, glossary หน้าเดียว และ DQ check ใน pipeline ก็พอ
- **ความเสี่ยงต่อการตีความ:** ผู้ขายเครื่องมือแต่ละรายใช้คำว่า semantic layer และ context ต่างกัน ก่อนซื้อเครื่องมือจึงต้องถามว่าเครื่องมือเก็บสูตรไว้ที่ไหน และบังคับใช้ได้กับทุกช่องทางหรือไม่

### AI ช่วยได้ไหม (ความเห็น)
**ช่วยได้ในงานประจำ แต่ต้องให้คนตัดสินเรื่องความหมาย**
| งาน | AI ช่วย | คนตัดสิน |
|---|---|---|
| ร่างคำอธิบายตารางและ glossary | ✅ ร่างจาก schema และ query log | steward อนุมัติ |
| เสนอ DQ rule จาก data profile | ✅ | steward ตั้ง threshold |
| ตรวจหาสูตรซ้ำ | ✅ | owner เลือกสูตรที่ถูก |
| จัดระดับความลับของเอกสาร | ⚠️ ช่วยคัดกรอง | owner ยืนยัน |
| certify ตาราง หรืออนุมัติ use case AI | ❌ | owner + council |

### จากหลักการสู่การปฏิบัติ
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง (รวมการไม่ทำ) | ตัวชี้วัด |
|---|---|---|---|
| เลือก domain และ 10 ตัวเลขแรก | CDO หรือผู้บริหารที่เป็นสปอนเซอร์ | ถ้าไม่ทำ จะได้ governance ที่กระจายไปทุกเรื่องแต่ไม่มีเรื่องไหนเสร็จ | 10 CDE มี owner ภายใน 30 วัน |
| ตั้ง owner และ steward | ผู้บริหารแต่ละ domain | ถ้าไม่ทำ IT จะต้องตัดสินความหมายเอง | % CDE ที่มีชื่อ owner (ต้องวัด baseline ก่อน) |
| เกณฑ์ certify และวันหมดอายุของสถานะ | Governance council | ถ้าไม่ทำ AI จะอ่านตารางใดก็ได้ | % คำตอบ AI ที่อ้างตาราง certified |
| context policy ต่อ agent | AI owner + security | ถ้าไม่ทำ ข้อมูลอาจรั่วผ่านคำตอบ | จำนวนคำตอบที่ trace ได้ / ทั้งหมด |
| รวม AI governance เข้ากับ council เดิม | CDO + CRO | ถ้าไม่ทำ จะมีสองทะเบียนที่ไม่ตรงกัน | AI register = 100% ของ AI ที่ใช้งานจริง |

### คำถามสำหรับประชุมพรุ่งนี้
1. ตัวเลข 10 ตัวที่ผู้บริหารถามบ่อยที่สุดคืออะไร และแต่ละตัวมีเจ้าของที่ระบุชื่อแล้วหรือยัง
2. ถ้า AI ตอบยอดขายไม่ตรงกับ dashboard ใครเป็นคนตัดสินว่าตัวไหนถูก
3. วันนี้มี AI กี่ตัวที่อ่านข้อมูลหรือเอกสารของบริษัท และอยู่ในทะเบียนไหนบ้าง
4. เอกสารที่ AI อ่าน ใครเป็นคนบอกว่าฉบับไหนยังใช้ได้
5. ถ้าต้องเลือก domain เดียวทำให้ครบใน 90 วัน จะเลือก domain ไหน เพราะอะไร

### เล่าต่อ
- **คนในบ้าน:** เหมือนจัดตู้เย็นให้ติดป้ายและวันหมดอายุ ก่อนให้คนอื่นมาช่วยทำกับข้าว
- **ทีม:** ของใหม่ 6 เรื่องวางอยู่บนของเดิม 8 เรื่อง เริ่มจาก domain เดียวให้ครบแบบบาง ๆ
- **ผู้บริหาร:** โครงการ AI ส่วนใหญ่ล้มที่ข้อมูล ไม่ใช่ที่โมเดล งบก้อนแรกจึงควรไปที่ตัวเลข 10 ตัวที่ท่านใช้ตัดสินใจ

### คำถามที่คนฟังอาจถาม + แนวตอบ
1. **"ต้องเลือก DMBOK หรือ DCAM?"** ใช้ DMBOK เป็นแผนที่ของงาน และถ้าต้องให้คะแนนเทียบกับองค์กรอื่นค่อยใช้ DCAM (ต้องเป็นสมาชิก EDM Council) องค์กรส่วนใหญ่ไม่ต้องใช้ทั้งสองแบบครบ
2. **"Data Mesh จำเป็นไหม?"** ไม่จำเป็นในองค์กรที่มีทีมข้อมูลไม่กี่คน เอาแค่หลักให้ domain เป็นเจ้าของก็พอ ส่วน self-serve platform และ federated governance ค่อยเพิ่มเมื่อมีหลาย domain ที่ขอข้อมูลพร้อมกัน
3. **"Semantic layer ต่างจาก certified core ยังไง?"** certified core คือตารางที่เชื่อได้ ส่วน semantic layer คือสูตรที่ใช้นับบนตารางนั้น ต้องมีตารางที่เชื่อได้ก่อน สูตรจึงมีความหมาย
4. **"เริ่มวันนี้ไม่มีงบจะทำอะไรได้?"** ทำตาราง 10 ตัวเลข โดยใส่เจ้าของ สูตร แหล่ง และวันตรวจ ใช้แค่ spreadsheet กับการประชุมหนึ่งครั้ง

## ทบทวนความจำ
1. ชั้นใหม่ยุค AI 6 เรื่องคืออะไร → certified core · semantic layer · LLM knowledge base · context governance · AI readiness · AI governance
2. Certified core พึ่งฐานเดิมเรื่องไหน → catalog · quality · owner · domain
3. 4 หลักการ Data Mesh → domain ownership · data as a product · self-serve platform · federated computational governance
4. 6 มิติคุณภาพของ DAMA UK → accuracy · completeness · consistency · timeliness · uniqueness · validity
5. AI readiness ควรวัดระดับไหน → ราย use case ไม่ใช่คะแนนรวมขององค์กร

## เชื่อมโยง
- [[2026-11-12-modern-data-platform-meaning-layers]] — 5 คำถามของ data platform ตรงกับ B1–B2 และ A4
- [[2026-11-23-ai-governance-target-operating-model]] — ต่อ B6 ด้วย three lines และ G1–G5
- [[2026-11-23-ai-data-lineage-provenance-trust]] — ต่อ A4 และ B3 ด้วย provenance
- [[2026-11-17-enterprise-context-fabric]] — ต่อ B4
- [[2026-11-13-thai-5b-enterprise-ops-systems-ai-readiness]] — ต่อ B5 ในบริบทองค์กรไทยขนาดกลาง
- [[2026-11-24-ai-build-order-pilot-production-scale]] — ลำดับสร้าง AI 3 stage: semantic layer และ DQ ถูกเลื่อนไป stage scale เพราะต้องรอ owner (A3)

---
- [[2026-12-02-end-to-end-data-mesh-architecture]] — federated computational governance คือ governance ที่บังคับด้วยระบบ
- [[2026-12-02-judgement-work-agent-governance-controls]] — หัวข้อ data governance ที่ business case ต้องเลือก
- [[2026-12-02-reference-master-data-ai-standards-guardrails-privacy]] — data governance ยุค AI ที่ master data เป็นหนึ่งหัวข้อ
- [[2026-12-03-data-governance-to-ai-governance]] — data governance ฐานเดิมรองรับชั้น AI แนวคิดเดียวกัน
- [[2026-12-03-five-pillars-modern-data-career]] — เสา Governance ละเอียดขึ้น
- [[2026-12-04-anatomy-of-a-data-product]] — governance ยุค AI
- [[2026-12-07-ai-first-architecture-five-layers]] — ขยายชั้น 04 ว่า governance ฐานเดิมรองรับชั้น AI อย่างไร
- [[2026-12-08-data-governance-14-capabilities-connected]] — 14 หัวข้อเหมือนกันแต่จัดกลุ่มต่าง ใช้เทียบกัน
- [[2026-12-13-data-governance-whole-framework-rings]] — governance 14 เรื่องในยุค AI

## ภาคผนวก

### ตรวจข้อเท็จจริง (ตรวจ 24 พ.ย. 2026)
| ข้อความ | ผล | แหล่ง |
|---|---|---|
| DMBOK 2 Revised (2024) เป็นฉบับปัจจุบัน 3.0 อยู่ระหว่างพัฒนา | ✅ ยืนยัน (DAMA เป็นแหล่งหลัก) · กำหนดออกปี 2027 มาจากแหล่งภายนอก ⚠️ | [DAMA-DMBOK 3.0 project](https://dama.org/dama-dmbok-3-0-project/) · [DAMA revised 2nd edition](https://dama.org/articles/introducing-the-revised-dama-data-management-body-of-knowledge-2nd-edition) |
| DCAM v3 มี 8 component เปิดให้เฉพาะสมาชิก | ✅ ยืนยันจำนวน 8 (EDM Council) · ส่วน v3.1 ที่เป็นฉบับปัจจุบันมาจากหน้าของ Snowflake ⚠️ | [EDM Council](https://edmcouncil.org/?p=5791) · [Snowflake DCAM](https://snowflake.com/en/data-governance/frameworks/dcam/) |
| Data Mesh มี 4 หลักการ | ✅ แหล่งหลัก | [Dehghani, martinfowler.com](https://martinfowler.com/articles/data-mesh-principles.html) |
| 6 มิติคุณภาพข้อมูล (DAMA UK 2013) | ✅ ผ่าน UK Government Data Quality Framework · บางแหล่งระบุว่าเป็นของ DAMA International | [UK Gov DQ Framework](https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework) |
| Gartner: ทิ้งโครงการ AI 60% ที่ไม่มี AI-ready data จนถึงปี 2026 | ✅ แหล่งหลัก (ก.พ. 2025) ใช้คำว่า "abandon" ไม่ใช่ "fail" | [Gartner press release](https://www.gartner.com/en/newsroom/press-releases/2025-02-26-lack-of-ai-ready-data-puts-ai-projects-at-risk) |
| Gartner: 60% ขององค์กรที่มองข้ามปัญหาวัฒนธรรมด้าน data governance จะคุม AI ไม่สำเร็จภายในปี 2027 | ✅ ชื่อข่าวจากแหล่งหลัก (ก.ย. 2026) ยังไม่ได้อ่านเนื้อข่าวเต็ม | [Gartner press release](https://www.gartner.com/en/newsroom/press-releases/2026-09-21-gartner-predicts-60-percent-of-organizations-that-ignore-data-governance-culture-challenges-will-fail-to-govern-ai-successfully-by-2027) |
| EU AI Act มาตรา 4 (AI literacy) | ⚠️ ยังไม่ได้ตรวจในรอบนี้ ใช้จากโน้ตเดิม | — |

### ที่มาของนิยามชั้นใหม่
"Certified core layer", "context governance" และ "LLM knowledge base" เป็นคำที่ใช้กันในวงการ แต่ยังไม่มีมาตรฐานกลาง นิยามในโน้ตนี้เรียบเรียงจากโน้ตในคลัง ได้แก่ certified dataset, Gold layer, context admission และ RAG source inventory **(อนุมาน)**
