---
title: AI Data Lineage, Provenance และ Trust Controls — รู้ว่าข้อมูลมาจากไหน ผ่านอะไร และเชื่อได้ไหม
source: "AI Data Lineage, Provenance & Trust Controls" — ซีรีส์ AI Governance in Practice ตอนที่ 28 (infographic + โพสต์ LinkedIn) — ผู้เขียนไม่ระบุในข้อความที่ได้รับ (ซีรีส์เดียวกับโน้ต AI Governance TOM) — ไม่มีลิงก์
source_date: unknown
captured: 2026-11-23
type: infographic
tags: [#ai-governance, #data-lineage, #provenance, #rag, #audit]
related: [[2026-11-23-ai-governance-target-operating-model]], [[2026-11-23-zero-trust-ai-agents-reference]], [[2026-11-17-enterprise-ai-data-leak-points]], [[2026-11-12-context-ontology-semantic-layer]], [[2026-11-23-board-questions-architecture-spectrum]], [[2026-11-18-six-layers-ai-governance]], [[2026-11-23-kafka-llm-event-driven-backbone]], [[2026-12-08-data-governance-14-capabilities-connected]], [[2026-12-08-data-to-ai-governance-five-upgrades]], [[2026-12-08-how-data-lineage-works-net-revenue]], [[2026-12-13-active-metadata-control-plane]]
---

# AI Data Lineage, Provenance และ Trust Controls — รู้ว่าข้อมูลมาจากไหน ผ่านอะไร และเชื่อได้ไหม

**Infographic:** [ai-data-lineage-provenance-trust.html](../assets/ai-data-lineage-provenance-trust.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

**Replica:** [ai-data-lineage-provenance-trust-replica.html](../assets/ai-data-lineage-provenance-trust-replica.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

<!-- ═══ ชั้น 1: สรุปหน้าเดียว ═══ -->
## สรุปหน้าเดียว
**แก่นในประโยคเดียว:** AI ที่ผ่านการทดสอบและไม่เคยมีเหตุ ก็ยังตอบไม่ได้ว่าพฤติกรรมของมันมาจากข้อมูลไหน ถ้าไม่ได้ติดตามว่าข้อมูลมาจากไหน ผ่านการแปลงอะไร และถูกแก้โดยไม่มีใครรู้หรือเปล่า

**ภาพเปรียบ:** เหมือนฉลากย้อนกลับของผักปลอดสารในห้าง สแกนแล้วรู้ว่ามาจากฟาร์มไหน ใครปลูก ผ่านโรงคัดแยกไหน และวันไหน ถ้าลูกค้าท้องเสีย ห้างเรียกคืนได้เฉพาะล็อตนั้น ไม่ต้องทิ้งผักทั้งหมด

**จำ 3 ข้อ**
1. **สามคำที่ต่างกัน** — Lineage: ข้อมูลไหลและถูกแปลงอย่างไร · Provenance: มาจากไหน ใครเป็นเจ้าของ ผ่านการประมวลผลอะไร · Integrity: ถ้ามีการแก้ที่ไม่ได้รับอนุญาต ตรวจเจอได้
2. **คุมข้อมูลตลอด 6 ช่วง** — ต้นทาง → เตรียมและติดป้าย → ฝึกและ fine-tune → retrieval/RAG → ผลลัพธ์และการใช้งาน → เก็บรักษาและทำลาย · ยุค GenAI ต้องคุม version ของ prompt, embedding และแหล่งความรู้ RAG ด้วย ไม่ใช่แค่ dataset
3. **เอกสารอย่างเดียวไม่พอ ต้องมีหลักฐาน** — แผนภาพ lineage, log version ของ dataset และ index, ผลตรวจคุณภาพและ bias, log การเข้าถึง, ค่าตั้งการฝึก, ทะเบียนแหล่ง RAG และบันทึกการทำลายข้อมูล

**คำช่วยจำ:** "มาจากไหน · ผ่านอะไร · ถูกแก้ไหม · พิสูจน์ได้ไหม"

**ภาพรวมเป็นขั้นตอน:** Source Data → Ingest & Prepare → Train / Fine-tune → Deploy (model + prompt + RAG index) → Operate & Monitor → Retain & Audit

**Think on Your Feet (60–90 วินาที)** — โครง: PREP
> ประเด็นคือ AI จะน่าเชื่อถือได้ ไม่ได้ขึ้นกับโมเดลอย่างเดียว แต่ขึ้นกับว่าเรารู้ไหมว่าข้อมูลข้างหลังมาจากไหน เหตุผลคือเวลาเกิดปัญหา ผู้กำกับและผู้ตรวจจะถามว่าคำตอบนี้มาจากข้อมูลชุดไหน ข้อมูลนั้นได้รับความยินยอมไหม และถูกแก้หรือเปล่า ตัวอย่างเช่น โรงพยาบาลที่ซื้อกิจการแล้วนำประวัติผู้ป่วยของอีกที่เข้าคลังความรู้ของ AI ถ้าไม่มี provenance และ version control จะตอบไม่ได้เลยว่าข้อมูลไหนได้รับอนุญาตหรือถูกดึงไปใช้ สรุปคือต้องติดป้ายข้อมูลตั้งแต่ต้นทาง และเก็บหลักฐานทุกช่วง องค์กรคุณตอบได้ไหมว่าคำตอบของ AI เมื่อวานมาจากเอกสารฉบับไหน

**ทำพรุ่งนี้ได้เลย:** เลือก AI ที่ใช้ RAG อยู่หนึ่งตัว แล้วทำทะเบียนแหล่งความรู้: เอกสารชุดไหน ใครเป็นเจ้าของ อัปเดตล่าสุดเมื่อไร ใครเข้าถึงได้

**⚠️ ข้อควรระวัง:** framework mapping ในภาพมีจุดคลาดเคลื่อน: ISO/IEC 42001 ข้อ 8 มีถึง 8.4 (ไม่พบ 8.5) และ control เรื่องข้อมูลอยู่ใน Annex A.7 · ISO/IEC 27001 "A.8, A.9" ผสมฉบับ 2022 กับ 2013 · ตัวอย่างในภาพเป็นข้อมูลสุขภาพ ซึ่งในไทยเป็นข้อมูลอ่อนไหวตาม PDPA ต้องระวังเป็นพิเศษ

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## ต้นฉบับพูดว่า vs ตีความ
**ตอบคำถาม:** จะพิสูจน์ได้อย่างไรว่าข้อมูลที่ AI ใช้ได้รับอนุญาต เหมาะกับงาน ได้รับการปกป้อง และตามรอยได้ · **ทำไมตอนนี้:** RAG และ fine-tuning ทำให้ข้อมูลองค์กรเข้าไปอยู่ในพฤติกรรมของ AI โดยตรง และกฎหมายอย่าง EU AI Act มาตรา 10 และ 12 เรียกร้องการกำกับข้อมูลและ log

| ต้นฉบับพูดว่า | เราตีความว่า |
|---|---|
| AI อาจผ่าน validation และไม่มีเหตุ แต่ยังตอบไม่ได้ว่าข้อมูลไหนทำให้มันทำแบบนั้น | ผลทดสอบดีไม่ได้พิสูจน์ว่าข้อมูลถูกกฎหมายและเหมาะกับงาน |
| Version control ต้องครอบ dataset, transformation, model, prompt, embedding และแหล่งความรู้ RAG | ใน GenAI "เวอร์ชันของระบบ" คือชุดของทั้งหกอย่างนี้ เปลี่ยนตัวเดียวพฤติกรรมก็เปลี่ยน (อนุมาน) |
| Change management: ประเมินผลกระทบปลายน้ำเมื่อแหล่งข้อมูล pipeline หรือ index เปลี่ยน | การ re-index RAG เป็นการเปลี่ยนแปลงที่ต้องผ่าน change control เหมือนปล่อยโค้ด (ความเห็น) |
| ในมุม GRC เอกสารอย่างเดียวไม่พอ | หลักฐานต้องเกิดจากระบบอัตโนมัติ (log, version history) ไม่ใช่เขียนย้อนหลัง |
| ตัวอย่าง M&A: นำประวัติผู้ป่วยของบริษัทที่ซื้อมาเข้าโมเดลและคลังความรู้ | ช่วงรวมกิจการคือช่วงที่ provenance เสี่ยงหายที่สุด เพราะเจ้าของข้อมูลและความยินยอมเปลี่ยนมือ |

## หลักการสำคัญ
1. **ติดป้ายตั้งแต่ต้นทาง** — ข้อมูลที่เข้าระบบโดยไม่มีที่มา จะย้อนหาภายหลังได้ยากมาก
2. **ทุกการเปลี่ยนแปลงมี version** — dataset, prompt, embedding และ index ต้องย้อนกลับไปดูได้ว่าใช้ชุดไหนในวันไหน
3. **วัตถุประสงค์ผูกกับข้อมูล** — ข้อมูลที่ได้รับความยินยอมเพื่องานหนึ่ง ไม่ควรถูกนำไปฝึกโมเดลเพื่องานอื่นโดยไม่ตรวจ
4. **หลักฐานเกิดเอง** — lineage และ log ควรถูกสร้างโดย pipeline ไม่ใช่โดยคนเขียนรายงาน

## เฟรมเวิร์ก
**Lineage ตลอดสาย (จากภาพ):** Source Data (ภายใน/ภายนอก) → Ingest & Prepare (ล้าง แปลง ติดป้าย เพิ่มข้อมูล) → Train / Fine-tune (model + dataset version) → Deploy (model, prompt, RAG index) → Operate & Monitor (การใช้งาน drift feedback) → Retain & Audit (log, lineage, version, หลักฐาน)

**Control ตลอดวงจรข้อมูล:**
| ช่วง | Control |
|---|---|
| ต้นทางและรับเข้า | แหล่งที่อนุมัติ license คุณภาพข้อมูล ข้อกำหนดกฎหมาย |
| เตรียมและติดป้าย | กฎคุณภาพ ตรวจ bias การแปลงที่ตามรอยได้ |
| ฝึกและ fine-tune | version ของ dataset ติดตามการทดลอง จัดการค่าตั้ง |
| Retrieval / RAG | แหล่งความรู้ที่ควบคุม ติดตามการเปลี่ยน สิทธิ์เข้าถึง |
| ผลลัพธ์และการใช้งาน | ตามรอยผลลัพธ์ ความปลอดภัยของเนื้อหา จำกัดการใช้ |
| เก็บรักษาและทำลาย | ระยะเวลาเก็บ log การตรวจ การลบที่ถูกต้องตามกฎ |

**5 ข้อกำหนดด้าน governance:** Traceability · Quality & Fitness · Privacy & Compliance · Change & Version Control · Auditability
**6 พื้นที่ control (จากโพสต์):** Source Governance · Data Quality · Version Control · Access & Privacy · Change Management · Auditability (ภาพกับโพสต์จัดกลุ่มต่างกันเล็กน้อย เนื้อหาเดียวกัน)
**7 หลักฐาน:** แผนภาพ lineage (source → model → output) · log version ของ dataset และ index · ผลตรวจคุณภาพและ bias · log การเข้าถึงและใช้งาน (ใคร อะไร เมื่อไร) · ค่าตั้งการฝึก/fine-tune · ทะเบียนแหล่ง RAG และบันทึกการอัปเดต · บันทึกการเก็บรักษาและทำลาย

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Data integrity | ความมั่นใจว่าข้อมูลไม่ถูกแก้โดยไม่ได้รับอนุญาต และถ้าถูกแก้จะตรวจเจอ | ซองเอกสารที่มีตราประทับ ถ้าถูกเปิดจะเห็นรอย | ป้องกันการแก้ข้อมูลฝึกหรือเอกสาร RAG เพื่อบิดคำตอบ | hash ของไฟล์ในคลังความรู้ เทียบทุกครั้งที่ index | เข้าใจว่า backup คือ integrity |
| Data trust | ความมั่นใจว่าข้อมูลถูกต้อง ครบ และเหมาะกับวัตถุประสงค์ | ร้านที่ลูกค้าเชื่อเพราะเห็นที่มาของวัตถุดิบ | ผลรวมของ lineage, provenance, integrity และคุณภาพ | ทีมกล้าใช้คำตอบ AI ในงานจริงเพราะตรวจที่มาได้ | ใช้คำนี้เป็นสโลแกน โดยไม่มีตัวชี้วัด |
| RAG source inventory | ทะเบียนแหล่งความรู้ที่ AI ดึงมาตอบ พร้อมเจ้าของ version และสิทธิ์ | สารบัญห้องสมุดที่บอกว่าหนังสือเล่มไหน ฉบับพิมพ์ไหน ใครยืมได้ | ตอบได้ว่าคำตอบมาจากเอกสารฉบับไหน และถอดเอกสารที่ผิดได้ | นโยบายคืนสินค้าฉบับ ก.ย. 2026 เจ้าของคือฝ่ายบริการ | อัปโหลดเอกสารเข้า RAG โดยไม่มีเจ้าของ |
| Dataset / index versioning | การเก็บ version ของชุดข้อมูลฝึก และ index ของ RAG ทุกครั้งที่เปลี่ยน | สูตรอาหารที่ระบุว่าฉบับที่เท่าไร ใช้ตั้งแต่วันไหน | ย้อนดูได้ว่าพฤติกรรมของ AI เปลี่ยนเพราะข้อมูลชุดไหน | re-index คลังความรู้แล้วคำตอบเปลี่ยน ย้อนกลับได้ | ทับ index เดิมโดยไม่เก็บฉบับเก่า |

**คำที่มีอยู่แล้ว:** [[glossary#Data catalog / Lineage]] · [[glossary#Data provenance]] · [[glossary#Ingestion metadata / Provenance]] · [[glossary#RAG (retrieval-augmented generation)]] · [[glossary#Model version pinning]] — ใช้คู่กับ dataset/index versioning

## มุมวิพากษ์
- framework mapping คลาดเคลื่อนบางจุด (ISO 42001 ข้อ 8.5 ไม่มีในโครงที่ตรวจพบ · ISO 27001 ใช้เลข A.9 ของฉบับ 2013) จึงไม่ควรนำตารางนี้ไปอ้างในเอกสาร compliance โดยตรง
- ภาพยกตัวอย่าง GDPR และ DPDP (อินเดีย) แต่องค์กรไทยต้องดู PDPA ด้วย ข้อมูลสุขภาพเป็นข้อมูลอ่อนไหว (ความเห็น)
- ไม่พูดถึงต้นทุน: lineage อัตโนมัติต้องมีเครื่องมือ catalog และ pipeline ที่บันทึก metadata ได้ ซึ่งหลายองค์กรยังไม่มี
- ไม่พูดถึงข้อมูลที่อยู่ในโมเดลของผู้ให้บริการภายนอก ซึ่งองค์กรตรวจ provenance เองไม่ได้ ต้องอาศัยสัญญาและเอกสารของผู้ให้บริการ

## นำไปใช้
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง (รวมการไม่ทำ) | ตัวชี้วัด (baseline) |
|---|---|---|---|
| ทะเบียนแหล่ง RAG ทุกระบบพร้อมเจ้าของ | Data Owner + ทีม AI | ไม่ทำ: AI ตอบจากเอกสารเก่าหรือไม่ได้รับอนุญาต | % แหล่ง RAG ที่มีเจ้าของและวันอัปเดต (ต้องวัด baseline ก่อน) |
| re-index และเปลี่ยน prompt ต้องผ่าน change control | Change Owner | พฤติกรรม AI เปลี่ยนโดยไม่มีใครรู้ | % การเปลี่ยนที่มี change record |
| ตรวจความยินยอมและวัตถุประสงค์ก่อนนำข้อมูลเข้าโมเดล | DPO | ผิด PDPA ข้อมูลอ่อนไหว | % dataset ที่มีบันทึกฐานทางกฎหมาย |
| lineage อัตโนมัติจาก pipeline | Data Platform Lead | ตามรอยไม่ได้ตอนถูกตรวจ | % pipeline ที่ส่ง metadata เข้า catalog |

**ตัวอย่างในบริบทไทย (สมมติ):** เครือโรงพยาบาลไทยซื้อคลินิกเฉพาะทาง แล้วอยากนำประวัติการรักษาเข้าคลังความรู้ของผู้ช่วย AI แพทย์ ทีมทำ 4 อย่างก่อน: ตรวจว่าความยินยอมเดิมครอบคลุมการใช้แบบนี้ไหม ติดป้ายแหล่งที่มาว่า "คลินิก X ก่อนรวมกิจการ" แยก index ไว้ต่างหาก และเก็บ version ของ index ทุกครั้ง เมื่อพบว่าบางเคสไม่มีความยินยอม จึงถอดออกจาก index ได้เฉพาะชุดนั้น

**เชื่อมกับเครือ ERP (โน้ตคำถามบอร์ด):** ข้อมูลบริษัทเวียดนามที่ agent กระทบยอดอ่าน ต้องมีป้าย provenance (ประเทศ เจ้าของ ฐานทางกฎหมาย) เพื่อให้ด่าน Data security ของ Zero Trust ตัดสินได้ว่าส่งข้ามประเทศได้หรือไม่

## เล่าต่อ
- **ถาม (เข้าใจ):** lineage กับ provenance ต่างกันอย่างไร → **ตอบ:** lineage คือเส้นทางที่ข้อมูลไหลและถูกแปลง provenance คือต้นกำเนิด เจ้าของ และประวัติการประมวลผล คิดว่า lineage เป็นแผนที่ ส่วน provenance เป็นสูติบัตร
- **ถาม (ท้าทาย):** ถ้าใช้โมเดลของผู้ให้บริการ ต้องทำ lineage ไหม → **ตอบ:** ข้อมูลฝึกของเขาตรวจเองไม่ได้ แต่ข้อมูลของเราที่ส่งเข้า RAG prompt และ fine-tune ยังเป็นความรับผิดชอบของเรา
- **ถาม (เริ่มยังไง):** เริ่มจากตรงไหน → **ตอบ:** ทะเบียนแหล่ง RAG และ version ของ index สองเรื่องนี้ทำได้เร็ว และตอบคำถามที่ถูกถามบ่อยที่สุดว่า "คำตอบนี้มาจากไหน"

## ทบทวนความจำ
1. Lineage, Provenance, Integrity ต่างกันอย่างไร → เส้นทางและการแปลง · ต้นกำเนิด เจ้าของ ประวัติ · ตรวจเจอการแก้ที่ไม่ได้รับอนุญาต
2. 6 ช่วงของ control ตลอดวงจรข้อมูลคืออะไร → ต้นทาง · เตรียมและติดป้าย · ฝึก · retrieval/RAG · ผลลัพธ์ · เก็บรักษาและทำลาย
3. ใน GenAI ต้องคุม version ของอะไรบ้าง → dataset, transformation, model, prompt, embedding, แหล่งความรู้ RAG
4. EU AI Act มาตราไหนว่าด้วยข้อมูลและ log → มาตรา 10 การกำกับข้อมูล · มาตรา 12 การบันทึก log อัตโนมัติ (สำหรับระบบ high-risk)
5. คำช่วยจำของเรื่องนี้คืออะไร → มาจากไหน · ผ่านอะไร · ถูกแก้ไหม · พิสูจน์ได้ไหม

## เชื่อมโยง
- [[2026-11-23-ai-governance-target-operating-model]] — ซีรีส์เดียวกัน (ตอน 30) ตาราง Control Ownership ในโน้ตนั้นมี Data Owner และหลักฐาน data lineage ซึ่งโน้ตนี้ขยายความ
- [[2026-11-23-zero-trust-ai-agents-reference]] — provenance ในชั้นฐานของ Zero Trust และด่าน Data security ใช้ป้ายจากโน้ตนี้
- [[2026-11-17-enterprise-ai-data-leak-points]] — จุดรั่วของข้อมูลที่ access & privacy control ต้องปิด
- [[2026-11-12-context-ontology-semantic-layer]] — ความหมายของข้อมูล ต้องมาคู่กับที่มาของข้อมูล
- [[2026-11-23-board-questions-architecture-spectrum]] — คำถามบอร์ดข้อ 8 (audit trail จากข้อมูลลูกค้าถึงงบการเงิน) คือเรื่อง lineage โดยตรง
- [[2026-11-18-six-layers-ai-governance]] — ชั้นข้อมูลในกรอบ AI governance
- [[2026-11-23-kafka-llm-event-driven-backbone]] — event sourcing และ topic doc.ingest คือแหล่ง lineage ของข้อมูล AI
- [[2026-12-08-data-governance-14-capabilities-connected]] — ช่อง 4 lineage ขยายไปถึงข้อมูลของโมเดล
- [[2026-12-08-data-to-ai-governance-five-upgrades]] — provenance ละเอียดกว่า
- [[2026-12-08-how-data-lineage-works-net-revenue]] — ภาพนี้คือ lineage พื้นฐานของ KPI โน้ตนั้นขยายไปถึงหลักฐานความน่าเชื่อถือสำหรับ AI
- [[2026-12-13-active-metadata-control-plane]] — lineage และ provenance สำหรับ AI

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->
## ภาคผนวก
### ข้อความจากภาพ
**แหล่งภาพ:** "AI GOVERNANCE IN PRACTICE – Series 28" ไม่มีชื่อผู้เขียน
**หัว:** AI Data Lineage, Provenance & Trust Controls · Ensuring Traceable, Reliable and Compliant AI Outcomes · ขวาบน: Build trust in AI by knowing where the data came from, how it was used, what changed and whether it can be relied on.
**Objective:** Establish end-to-end traceability and assurance over the data used to build, run and continuously improve AI systems.
**Key Terms:** Data Lineage — End-to-end flow of data (source to AI output) · Data Provenance — Origin, ownership and trusted history of the data · Data Trust — Confidence that data is accurate, complete and fit for use · Data Integrity — Data is not altered without detection
**AI Data Lineage — End-to-End View:** Source Data (Internal / External) → Ingest & Prepare (Clean, transform, label, enrich) → Train / Fine-tune (Model + Dataset version) → Deploy (Model, prompts, RAG index) → Operate & Monitor (Usage, drift, feedback) → Retain & Audit (Logs, lineage, versions, evidence)
**Controls Across the AI Data Lifecycle:** Source & Intake — Approved sources, licensing, data quality and regulatory checks · Preparation & Labeling — Data quality rules, bias checks and traceable transformation · Training & Fine-tuning — Dataset versioning, experiment tracking and configuration control · Retrieval / RAG Data — Controlled knowledge sources, change tracking and access controls · Outputs & Usage — Output traceability, content safety and restricted use · Retention & Disposal — Retention period, audit logs and compliant deletion
**Governance & Control Requirements:** Traceability — Track data from source to output with version history · Quality & Fitness — Ensure accuracy, completeness and intended use of data · Privacy & Compliance — Protect personal and sensitive data (GDPR, DPDP, etc.) · Change & Version Control — Record and approve changes to data, datasets and indices · Auditability — Maintain evidence for reviews, audits and regulatory inquiries
**Evidence & Artefacts for Assurance:** Data lineage diagram (source → model → output) · Dataset and index version log (with change history) · Data quality and bias assessment results · Access and usage logs (who, what, when) · Model training / fine-tuning configuration · RAG source inventory and update log · Retention and data disposal records
**Framework Mapping:** ISO/IEC 42001 — Data governance, traceability and lifecycle control (Cl. 8.4, 8.5) · NIST AI RMF — Map, Measure, Manage – data quality, provenance and continuous monitoring · EU AI Act — Data governance and record-keeping for high-risk systems (Arts. 10, 12) · ISO/IEC 27001 — Information security controls for data protection (A.8, A.9) · COBIT 2019 — Data governance, change control and assurance (APO14, BAI06)
**Practical Scenario — M&A Integration (Healthcare):** (เรียบเรียง) ระหว่างรวมกิจการ ประวัติผู้ป่วยของบริษัทที่ซื้อมาถูกเพิ่มเข้าโมเดลและคลังความรู้ RAG ด้วย lineage และ provenance ทีมตามรอยแหล่งข้อมูล ตรวจความยินยอมและคุณภาพ ยืนยัน version ที่ใช้ฝึกและฝึกซ้ำ และให้หลักฐานการตรวจแก่ผู้กำกับได้
**Key Takeaways:** Maintain end-to-end data lineage and provenance for every AI use case · Use versioning and change control for datasets, models and RAG sources · Validate data quality, privacy and regulatory requirements before use · Keep auditable records to demonstrate trust and compliance.

**โครงสร้างภาพ:** รูปแบบเดียวกับตอน 30: แถบหัวกรมท่า → Objective + Key Terms → lineage 6 กล่องมีลูกศร + ตาราง control ตามวงจร → ข้อกำหนด หลักฐาน framework mapping → ตัวอย่าง M&A + Key Takeaways · ข้อความหลักอยู่ที่แถบ lineage
**สิ่งที่ภาพเพิ่มจากข้อความ:** รายการหลักฐาน 7 อย่าง และ framework mapping ซึ่งโพสต์ไม่ได้ระบุละเอียด

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| EU AI Act มาตรา 10 (การกำกับข้อมูล) และ 12 (การบันทึก) สำหรับระบบ high-risk | ✅ มาตรา 10 กำหนดชุดข้อมูลฝึก ตรวจสอบ และทดสอบ · มาตรา 12 กำหนดให้ระบบ high-risk บันทึกเหตุการณ์ (log) อัตโนมัติตลอดอายุ | ข้อความกฎหมาย [Art. 10](https://artificialintelligenceact.eu/article/10/) · [Art. 12](https://artificialintelligenceact.eu/article/12/) |
| ISO/IEC 42001 ข้อ 8.4, 8.5 | ⚠️ สารบัญที่พบ ข้อ 8 มี 8.1 การวางแผน 8.2 ประเมินความเสี่ยง 8.3 จัดการความเสี่ยง 8.4 ประเมินผลกระทบ ไม่พบ 8.5 · control เรื่องข้อมูลอยู่ Annex A.7 (Data for AI systems) จากบทความอธิบาย ยังไม่ได้เปิดตัวมาตรฐาน | สารบัญ [IEC preview](https://www.vde-verlag.de/iec-normen/preview-pdf/info_isoiec42001{ed1.0}en.pdf) · บทความ [ISMS.online A.7](https://www.isms.online/iso-42001/annex-a-controls/a-7-data-for-ai-systems/) |
| ISO/IEC 27001 A.8, A.9 | ⚠️ ฉบับ 2022 Annex A มี 4 หมวด (A.5–A.8, 93 control) · A.9 Access control เป็นเลขของฉบับ 2013 ภาพผสมสองฉบับ | บทความ [ANSI: 2013 vs 2022](https://blog.ansi.org/anab/iso-iec-27001-2013-2022-comparison/) |
| COBIT 2019 APO14, BAI06 | ⚠️ APO14 Managed Data และ BAI06 Managed IT Changes ตามความรู้เดิม ยังไม่ได้ตรวจแหล่งในรอบนี้ | — |

### แหล่งอ้างอิง
- EU AI Act Art. 10 / Art. 12 — https://artificialintelligenceact.eu/article/10/ · https://artificialintelligenceact.eu/article/12/
- ISO/IEC 42001 preview (IEC) — https://www.vde-verlag.de/iec-normen/preview-pdf/info_isoiec42001{ed1.0}en.pdf
- ISMS.online, ISO 42001 Annex A.7 — https://www.isms.online/iso-42001/annex-a-controls/a-7-data-for-ai-systems/
- ANSI, ISO/IEC 27001:2013 vs 2022 — https://blog.ansi.org/anab/iso-iec-27001-2013-2022-comparison/
