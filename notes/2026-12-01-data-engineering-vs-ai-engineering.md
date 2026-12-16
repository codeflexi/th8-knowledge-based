---
title: Data Engineering vs AI Engineering — สร้างอะไร อะไรทำให้พัง และดูแลอย่างไร
date: 2026-12-01
captured: 2026-12-01
source: ภาพ "Data Engineering vs AI Engineering — What you build, what breaks it, and how you keep it running" และโพสต์ประกอบ โดย Ahmed Ullah Quadri Syed
type: framework
tags: [#data-engineering, #AI-engineering, #DataOps, #LLMOps, #reliability]
related: [[2026-12-01-controlling-hallucinations-agentic-ai]], [[2026-11-17-self-service-data-platform-ai-agents]], [[2026-11-17-enterprise-ai-data-leak-points]], [[2026-12-01-ai-guardrails-working-layers]], [[2026-11-16-claude-code-data-engineer]], [[2026-12-03-data-ai-roles-2027]], [[2026-12-04-genai-databases-nine-types]], [[2026-12-14-ai-pilot-vs-actual-implementation]]
---

# Data Engineering vs AI Engineering — สร้างอะไร อะไรทำให้พัง และดูแลอย่างไร

**Infographic:** [data-vs-ai-engineering-infographic.html](../assets/data-vs-ai-engineering-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/data-vs-ai-engineering-infographic.html)

**Replica:** [data-vs-ai-engineering-replica.html](../assets/data-vs-ai-engineering-replica.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/data-vs-ai-engineering-replica.html)

## สรุปหน้าเดียว

**แก่นในประโยคเดียว:** สองสายงานใช้วงเดียวกัน สร้าง → พัง → ควบคุม → เฝ้าดู → ตอบสนอง → ปรับปรุง แต่ของที่สร้าง ต้นเหตุที่พัง และวิธีวัดต่างกัน Data engineering พังเพราะ "ข้อมูลต้นทางไม่ดี" จนโหลดผิด ส่วน AI engineering พังเพราะ "บริบทไม่ดี" จนตอบผิดหรือไม่ปลอดภัย และ AI ที่เชื่อถือได้ต้องตั้งอยู่บนข้อมูลที่เชื่อถือได้

**ภาพเปรียบ:** ครัวร้านอาหาร
- **Data engineering** คือฝ่ายรับวัตถุดิบและคลัง ตรวจว่าของมาครบ สด ไม่ซ้ำ ตรงสเปก
- **AI engineering** คือพ่อครัวที่ปรุงอาหารตามออร์เดอร์ ต้องชิมก่อนเสิร์ฟ ไม่ใส่ของที่ลูกค้าแพ้ และไม่ทำตามโน้ตแปลก ๆ ที่แอบแนบมากับออร์เดอร์
- วัตถุดิบเสีย พ่อครัวเก่งแค่ไหนก็แก้ไม่ได้

**จำ 3 ข้อ**
1. **ของที่สร้างและต้นเหตุพังต่างกัน:**
   - Data: tables, pipelines, schemas, warehouses, reports พังเพราะข้อมูลต้นทางมี null, ซ้ำ, ไฟล์มาช้า → โหลดผิด job ล้ม
   - AI: models, prompts, embeddings, agents, AI apps พังเพราะบริบทผิด เอกสารผิด prompt เสี่ยง → ตอบผิดหรือไม่ปลอดภัย
2. **ชุดควบคุมคู่ขนานกัน:**
   - Data controls: data tests · data contracts · lineage · access control · schema validation → DataOps: freshness SLA · volume checks · alerts · backfills
   - AI controls: evals · guardrails · grounding (RAG) · access control · red teaming → LLMOps: drift watch · hallucination checks · cost & latency · user feedback
3. **ความล้มเหลวต่างหน้าตา แต่ "เงียบ" เหมือนกัน:**
   - Data: schema drift · โหลดช้า · ข้อมูลซ้ำ · null พุ่ง · ล้มเงียบ (ไม่มี alert)
   - AI: hallucination · prompt injection · ข้อมูลรั่ว · model drift · agent วนไม่จบ
   - ทั้งคู่ต้องมีตัววัดและ alert ไม่งั้นรู้ตัวเมื่อผู้ใช้บ่น

**คำช่วยจำ:** "สร้าง · พัง · คุม · ดู · ตอบ · ปรับ" (วงเดียวกันทั้งสองฝั่ง)

**ภาพรวมเป็นขั้นตอน:** สร้าง → (1) พัง/หลอก → ควบคุม → (2) เฝ้าดู/ประเมิน → Ops → (3) ตอบสนอง: rerun, backfill, แจ้ง / บล็อก แก้ prompt, re-index → (4) ปรับปรุง: แก้ เพิ่ม test / ประเมินใหม่ ปรับ เทรนใหม่ → กลับไปสร้าง

**Think on Your Feet (60–90 วินาที)**
- **ประเด็น:** ทีม AI กับทีม data ทำงานแบบเดียวกันมากกว่าที่คิด และ AI จะดีไม่ได้ถ้าข้อมูลไม่ดี
- **ด้านที่หนึ่ง สิ่งที่สร้าง:** ทีม data สร้างตารางและ pipeline ทีม AI สร้าง prompt, embedding และ agent บน pipeline เหล่านั้น
- **ด้านที่สอง สิ่งที่พัง:** data พังเพราะ null, ซ้ำ, มาช้า AI พังเพราะเอกสารผิด prompt ถูกแทรก หรือข้อมูลรั่ว
- **ด้านที่สาม การดูแล:** ทั้งคู่ใช้วงเดียวกัน คุม → เฝ้าดู → ตอบ → ปรับ แค่ตัววัดต่างกัน freshness กับ faithfulness
- **ตัวอย่าง:** ถ้าตารางสินค้าในคลังข้อมูลไม่อัปเดต chatbot จะตอบราคาเก่าอย่างมั่นใจ ปัญหาต้นทางคือ data ไม่ใช่โมเดล
- **ปิด:** ถามทีมว่า ระบบ AI ของเรามี data test และ freshness alert ของแหล่งข้อมูลที่มันใช้หรือยัง

**ทำพรุ่งนี้ได้เลย 1 อย่าง:** เลือก AI app หนึ่งตัว ไล่ว่ามันใช้ตารางหรือเอกสารไหน แล้วเช็กว่าแหล่งนั้นมี freshness check และเจ้าของหรือยัง

**⚠️ ข้อควรระวัง**
- "ADW" ในภาพไม่ระบุว่าเป็นตัวไหน อาจเป็น Oracle Autonomous Data Warehouse หรือ Azure SQL Data Warehouse ซึ่ง Microsoft เปลี่ยนเป็น Azure Synapse Analytics ตั้งแต่ปี 2019 และตอนนี้ผลักไปทาง Fabric ถ้าจะอ้างควรระบุชื่อเต็ม
- ภาพเป็นการเปรียบเทียบแบบย่อ ในองค์กรจริงสองสายงานซ้อนกัน เช่น embedding pipeline คืองาน data engineering ที่ป้อน AI (ความเห็น)

---

## ศึกษาให้เข้าใจ

### คำถามที่ต้นฉบับตอบ
Data engineering กับ AI engineering ต่างกันจริงตรงไหน ทั้งสองสร้างระบบ production แต่สิ่งที่สร้าง สิ่งที่ทำให้พัง และวิธีรักษาความน่าเชื่อถือต่างกัน เรื่องนี้สำคัญเพราะองค์กรกำลังตั้งทีม AI แยกจากทีม data และมักลืมว่า AI พึ่งข้อมูลของอีกทีม

### ต้นฉบับพูดว่า vs ตีความ
| ต้นฉบับพูดว่า (เรียบเรียง) | ตีความ |
|---|---|
| ทั้งสองสร้างระบบ production แต่ต่างกันโดยพื้นฐาน | โครงการดูแลเหมือนกัน (คุม เฝ้าดู ตอบ ปรับ) ต่างกันที่ "หน่วย" ที่ผิดพลาด: แถวข้อมูล vs คำตอบ |
| Data พังเพราะข้อมูลต้นทางไม่ดี AI พลาดเพราะบริบทไม่ดี | บริบทไม่ดีของ AI ส่วนหนึ่งคือข้อมูลต้นทางไม่ดีของ data engineering |
| ความสำคัญ: data = accuracy, completeness, freshness, cost · AI = accuracy, safety, grounding, privacy, cost | AI เพิ่มมิติ "ความปลอดภัย" และ "ความเป็นส่วนตัว" เพราะคำตอบไปถึงคนและลงมือได้ |
| AI ที่เชื่อถือได้ขึ้นกับฐานข้อมูลที่เชื่อถือได้ | ลงทุน AI โดยไม่ลงทุน data quality คือสร้างบ้านบนทราย |
| เข้าใจทั้งสองสายคือข้อได้เปรียบ | บทบาทที่ขาดคือคนที่ต่อสองฝั่ง: data test ของแหล่งที่ RAG ใช้ |

### เทียบสองฝั่ง (จากภาพ)
| หัวข้อ | Data Engineering | AI Engineering |
|---|---|---|
| สร้างอะไร | Tables (facts, dimensions) · Pipelines (batch, CDC, streams) · Schemas (types, contracts) · Warehouses (ADW, Snowflake, BigQuery) · Reports (BI, dashboards) | Models (LLMs, fine-tunes) · Prompts (system, templates) · Embeddings (vector stores) · Agents (tools, workflows) · AI Apps (copilots, chat) |
| ต้นเหตุ | Bad Source Data: nulls, duplicates, late files | Bad Context: wrong docs, risky prompts |
| อาการ (1) | Breaks: wrong loads, failed jobs | Misleads: wrong or unsafe answers |
| ควบคุม | Data tests · Data contracts · Lineage · Access control (IAM, roles, masking) · Schema validation | Evals · Guardrails · Grounding (RAG) · Access control (tool scopes, RBAC) · Red teaming |
| (2) | Monitor | Evaluate |
| Ops | DataOps: Freshness SLAs · Volume checks · Alerts · Backfills | AI Ops (LLMOps): Drift watch · Hallucination checks · Cost & latency · User feedback |
| (3) ตอบสนอง | Rerun, backfill, notify | Block, fix prompt, re-index |
| (4) ปรับปรุง | Fix, add tests, harden | Re-eval, tune, retrain |
| ความสำคัญ | Freshness · Accuracy · Completeness · Lineage · Cost | Accuracy · Safety · Grounding · Privacy · Cost |
| ล้มเหลวบ่อย | Schema drift · Late loads · Duplicates · Null spikes · Silent fails | Hallucination · Injection · Data leakage · Model drift · Agent loops |

### คู่ที่เทียบกันได้ (ตีความ)
| Data | AI | ความเหมือน |
|---|---|---|
| Data tests | Evals | ชุดทดสอบที่ต้องผ่านก่อนปล่อย |
| Schema validation | Guardrails (output filter) | บล็อกของรูปแบบผิดก่อนถึงผู้ใช้ |
| Lineage | Grounding (cited sources) | ตามรอยได้ว่าผลมาจากไหน |
| Freshness SLA | Drift watch | รู้ตัวเมื่อคุณภาพเสื่อมตามเวลา |
| Backfill | Re-index | เติมหรือสร้างใหม่หลังแก้ต้นทาง |
| Silent fails | Hallucination | ผิดโดยไม่มีสัญญาณเตือน |

### ห้าเลนส์
**Business**
- ต้นทุนของ AI ผิดไม่ได้อยู่แค่ที่โมเดล แต่อยู่ที่ข้อมูลที่ป้อน
- งบ AI ควรรวมงาน data quality ของแหล่งที่ AI ใช้
ถ้าทำได้ จะเห็นอะไรเปลี่ยน: ปัญหา AI ตอบผิดลดลงจากการแก้ต้นทาง

**Process**
- วงสี่ขั้น (พัง → ตรวจ → ตอบ → ปรับ) ควรเขียนเป็น runbook ของทั้งสองทีม
- การ re-index หลัง backfill ต้องเชื่อมกัน ไม่งั้น AI ใช้ข้อมูลเก่า
ถ้าทำได้ จะเห็นอะไรเปลี่ยน: เหตุขัดข้องข้ามทีมมีเจ้าของชัด

**People**
- ทีม data กับทีม AI ต้องมีข้อตกลงร่วม (data contract สำหรับแหล่งที่ RAG ใช้)
- คนที่เข้าใจทั้งสองฝั่งเป็นจุดเชื่อมที่ขาดบ่อย
ถ้าทำได้ จะเห็นอะไรเปลี่ยน: ไม่โยนกันว่าเป็นปัญหาของใคร

**Technology**
- Data: dbt tests, data contracts, lineage tools, data observability
- AI: eval frameworks, guardrails, tracing, red teaming
- ต่อ alert ของสองฝั่งเข้าที่เดียว
ถ้าทำได้ จะเห็นอะไรเปลี่ยน: เห็นต้นเหตุตั้งแต่ข้อมูลถึงคำตอบ

**Life**
- ผลลัพธ์ที่ดีขึ้นกับวัตถุดิบที่ดี ตรวจต้นทางก่อนโทษปลายทาง
ถ้าทำได้ จะเห็นอะไรเปลี่ยน: แก้ปัญหาตรงจุดเร็วขึ้น

### อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | เชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| DataOps | แนวปฏิบัติดูแล data pipeline ใน production: เฝ้าความสด ปริมาณ แจ้งเตือน และเติมข้อมูลย้อนหลัง | ฝ่ายควบคุมคุณภาพของสายพานวัตถุดิบ | รายงานและ AI ได้ข้อมูลตรงเวลาและครบ | แจ้งเตือนเมื่อไฟล์ยอดขายสาขามาช้ากว่า 7 โมงเช้า | มี alert เยอะจนไม่มีใครดู |
| Freshness SLA | ข้อตกลงว่าข้อมูลต้องอัปเดตภายในเวลาเท่าไร | ขนมปังต้องอบใหม่ทุกเช้า | รู้ว่าตัวเลขที่เห็นเป็นของเมื่อไร | ตารางสต็อกต้องอัปเดตทุก 1 ชั่วโมง | ตั้ง SLA แต่ไม่วัด |
| Backfill | การโหลดหรือคำนวณข้อมูลย้อนหลังหลังแก้ปัญหา | กรอกบัญชีย้อนหลังวันที่ลืมจด | รายงานย้อนหลังกลับมาถูกต้อง | โหลดยอดขาย 3 วันที่ job ล้มใหม่ | backfill แล้วลืม re-index ให้ AI |
| Silent failure | ความผิดพลาดที่ไม่มี error หรือ alert ทำให้ไม่มีใครรู้ | นาฬิกาที่เดินช้าลงโดยไม่หยุด | ตัดสินใจบนข้อมูลผิดโดยไม่รู้ตัว | job สำเร็จแต่โหลดได้ 0 แถว | วัดแค่ว่า job ผ่าน ไม่วัดผลลัพธ์ |
| Agent loop failure | agent วนทำซ้ำไม่จบหรือทำการกระทำผิดซ้ำ | คนกดลิฟต์ซ้ำ ๆ ทั้งที่ลิฟต์เสีย | ต้นทุน token และ API บาน หรือกระทำผิดหลายครั้ง | agent เรียก API เดิม 200 ครั้ง | ไม่มีเพดานรอบหรือเวลา |

ศัพท์ที่มีอยู่แล้ว: [[glossary#Data contract]] · [[glossary#Schema drift]] · [[glossary#Data quality dimensions]] · [[glossary#LLMOps]] (เพิ่ม: drift watch, hallucination checks, cost & latency, user feedback) · [[glossary#Red teaming]] · [[glossary#Model drift]] · [[glossary#Prompt injection]] · [[glossary#Hallucination]]

### ตรวจข้อเท็จจริง
สรุป (รายละเอียดในภาคผนวก): ตรวจ 2 ข้อ ✅ 1 · ⚠️ 1 ภาพเป็นการเปรียบเทียบเชิงแนวคิด ไม่มีตัวเลข ข้อควรรู้คือ "ADW" กำกวม

### มุมวิพากษ์
- **เส้นแบ่งไม่ชัดในชีวิตจริง:** embedding pipeline, feature store และ vector store เป็นงานของทั้งสองทีม ภาพแยกขาดเกินจริง (ความเห็น)
- **ข้อโต้แย้งที่แรงที่สุด:** การแยกเป็นสองสายอาจทำให้ตั้งสองทีมที่ไม่คุยกัน ทั้งที่ความล้มเหลวของ AI หลายเคสเริ่มที่ข้อมูล
- **ความเห็น vs หลักฐาน:** ภาพเป็นกรอบเปรียบเทียบจากประสบการณ์ ไม่ได้อ้างข้อมูลว่าความล้มเหลวแบบไหนพบบ่อยกว่า
- **ขาดอะไร:** ภาพไม่พูดถึงเจ้าของข้อมูล (data owner) และ governance ที่เชื่อมสองฝั่ง

### AI fit
**คำตอบสั้น:** เป็นเรื่องโครงสร้างงาน AI โดยตรง และ AI ช่วยงาน data engineering ได้ด้วย เช่น เขียน data test (ความเห็น)

| คำถาม | ถ้าใช่ |
|---|---|
| AI app ใช้ข้อมูลจาก warehouse หรือเอกสารภายใน? | แหล่งนั้นต้องมี data test, freshness SLA และเจ้าของ |
| แก้ข้อมูลต้นทางแล้ว? | ต้อง re-index หรืออัปเดต vector store ตาม |
| ทีม AI กับทีม data แยกกัน? | ต้องมีข้อตกลงร่วมและ alert ที่เห็นร่วมกัน |

**สัญญาณเตือน:** AI ตอบข้อมูลเก่าแต่ dashboard ถูก · ไม่มีใครรู้ว่า vector store อัปเดตล่าสุดเมื่อไร · ทีมโยนกันว่าเป็นปัญหาของใคร

### จากหลักการสู่การปฏิบัติ
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง (รวมการไม่ทำ) | ตัวชี้วัด |
|---|---|---|---|
| ระบุแหล่งข้อมูลที่ AI ใช้ทั้งหมดและเจ้าของ | หัวหน้าทีม AI + data owner | ไม่ทำ: AI ใช้ข้อมูลที่ไม่มีใครดูแล | % แหล่งที่มีเจ้าของ (ต้องวัด baseline ก่อน) |
| ตั้ง freshness SLA และ data test ให้แหล่งที่ AI ใช้ | ทีม data engineering | ไม่ทำ: AI ตอบข้อมูลเก่า | จำนวนครั้งที่ละเมิด SLA |
| เชื่อม backfill กับ re-index | ทีม data + ทีม AI | ไม่ทำ: แก้ต้นทางแล้ว AI ยังผิด | เวลาจากแก้ข้อมูลถึง AI ใช้ข้อมูลใหม่ |
| รวม alert สองฝั่งไว้ที่เดียว | ทีม platform | ไม่ทำ: ไล่ต้นเหตุช้า | เวลาหาต้นเหตุเฉลี่ย (ต้องวัด baseline ก่อน) |

### คำถามสำหรับประชุมพรุ่งนี้
1. AI app ของเราใช้ข้อมูลจากที่ไหนบ้าง และใครเป็นเจ้าของ
2. ถ้าข้อมูลต้นทางมาช้า AI รู้ไหม
3. หลังแก้ข้อมูลย้อนหลัง เรา re-index ให้ AI ด้วยหรือเปล่า
4. ความล้มเหลวแบบไหนในระบบเราที่ "เงียบ" ที่สุด
5. ทีม data กับทีม AI มีข้อตกลงร่วมกันหรือยัง

### ตัวอย่างในองค์กรไทย (ตัวอย่างสมมติ)
ธุรกิจค้าปลีกที่มีผู้ช่วย AI ตอบพนักงานสาขาเรื่องราคาและโปรโมชัน
- **ปัญหา:** ผู้ช่วยตอบโปรโมชันที่หมดไปแล้ว ทีม AI ปรับ prompt หลายรอบไม่หาย
- **ต้นเหตุ:** ไฟล์โปรโมชันจากฝ่ายการตลาดมาช้าและบางวันมีแถวซ้ำ pipeline ไม่มี freshness check และ vector store ไม่ถูก re-index หลังแก้
- **แก้สองฝั่ง:** ทีม data ตั้ง data contract กับฝ่ายการตลาด เพิ่ม test ตรวจซ้ำและ freshness SLA ทีม AI ตั้ง re-index อัตโนมัติหลัง pipeline สำเร็จ และเพิ่มคำถามโปรโมชันใน eval set
- **สิ่งที่วัด:** % คำตอบโปรโมชันที่ถูกต้อง · จำนวนครั้งที่ไฟล์มาช้า (ต้องวัด baseline ก่อน)

### เล่าต่อ
- **คนที่รัก:** พ่อครัวเก่งแค่ไหน ถ้าวัตถุดิบเสีย อาหารก็ไม่อร่อย
- **ทีม:** ก่อนแก้ prompt ให้เช็กก่อนว่าข้อมูลที่ AI ใช้สดและถูกไหม
- **ผู้บริหาร:** ลงทุน AI ต้องลงทุนคุณภาพข้อมูลของแหล่งที่ AI ใช้ไปพร้อมกัน

### คำถามที่คนฟังอาจถาม + แนวตอบ
1. **ทีม data ต้องเรียน AI ไหม?** → ควรเข้าใจว่าข้อมูลของตัวเองถูก AI ใช้อย่างไร โดยเฉพาะ RAG และ embedding
2. **ทีม AI ต้องรู้ data engineering ไหม?** → ต้องรู้พอจะถามเรื่อง freshness, lineage และ data contract ของแหล่งที่ใช้
3. **เครื่องมือใช้ร่วมกันได้ไหม?** → บางส่วน เช่น observability และ alert แต่ตัววัดต่างกัน
4. **เริ่มตรงไหน?** → ไล่แหล่งข้อมูลของ AI app ที่สำคัญที่สุดหนึ่งตัว แล้วตั้ง freshness check (ความเห็น)

## ทบทวนความจำ
1. ต้นเหตุที่พังของสองฝั่งต่างกันอย่างไร → Data: ข้อมูลต้นทางไม่ดี (null, ซ้ำ, ช้า) · AI: บริบทไม่ดี (เอกสารผิด, prompt เสี่ยง)
2. Data controls มีอะไร → Data tests · Data contracts · Lineage · Access control · Schema validation
3. AI controls มีอะไร → Evals · Guardrails · Grounding (RAG) · Access control · Red teaming
4. ความล้มเหลวที่พบบ่อยของ AI → Hallucination · Prompt injection · Data leakage · Model drift · Agent loops
5. ประโยคปิดของโพสต์คือ → AI ที่เชื่อถือได้ต้องอยู่บนฐานข้อมูลที่เชื่อถือได้

## เชื่อมโยง
- [[2026-12-01-controlling-hallucinations-agentic-ai]] — AI controls ฝั่งขวาของภาพคือหกชั้นคุม hallucination แบบย่อ
- [[2026-11-17-self-service-data-platform-ai-agents]] — แพลตฟอร์มข้อมูลที่ป้อน AI agent
- [[2026-11-17-enterprise-ai-data-leak-points]] — data leakage ในรายละเอียด
- [[2026-12-01-ai-guardrails-working-layers]] — guardrails ฝั่ง AI controls
- [[2026-11-16-claude-code-data-engineer]] — AI ช่วยงาน data engineering

---
- [[2026-12-03-data-ai-roles-2027]] — ความต่างของ data engineer กับ AI engineer ละเอียดขึ้น
- [[2026-12-04-genai-databases-nine-types]] — งานข้อมูลกับงาน AI
- [[2026-12-14-ai-pilot-vs-actual-implementation]] — ฐานข้อมูลที่เชื่อได้ใต้ AI

## ภาคผนวก

### ข้อความจากภาพ
**หัว:** Data Engineering vs AI Engineering · What you build, what breaks it, and how you keep it running · Ahmed Ullah Quadri Syed

**Data Engineering (น้ำเงิน):**
- What You Build: Tables (Facts, dimensions) · Pipelines (Batch, CDC, streams) · Schemas (Types, contracts) · Warehouses (ADW, Snowflake, BigQuery) · Reports (BI, dashboards)
- Bad Source Data (Nulls, duplicates, late files) → (1) Breaks: Wrong loads, failed jobs
- Data Controls: Data Tests (Nulls, ranges, uniques) · Data Contracts (Agreed schemas) · Lineage (Trace source to report) · Access Control (IAM, roles, masking) · Schema Validation (Block bad changes)
- (2) Monitor → DataOps: Freshness SLAs · Volume Checks · Alerts · Backfills
- (3) Respond: Rerun, backfill, notify · (4) Improve: Fix, add tests, harden
- Key Focus Areas: Freshness (On-time data) · Accuracy (Right values) · Completeness (No gaps) · Lineage (Traceable) · Cost (Lean compute)
- Common Failures: Schema Drift (Columns change) · Late Loads (Missed SLAs) · Duplicates (Double counts) · Null Spikes (Broken sources) · Silent Fails (No alerts fired)

**AI Engineering (เขียวน้ำทะเล):**
- What You Build: Models (LLMs, fine-tunes) · Prompts (System, templates) · Embeddings (Vector stores) · Agents (Tools, workflows) · AI Apps (Copilots, chat)
- Bad Context (Wrong docs, risky prompts) → (1) Misleads: Wrong or unsafe answers
- AI Controls: Evals (Test sets, scoring) · Guardrails (Input & output filters) · Grounding (RAG) (Answers from sources) · Access Control (Tool scopes, RBAC) · Red Teaming (Attack before launch)
- (2) Evaluate → AI Ops (LLMOps): Drift Watch · Hallucination Checks · Cost & Latency · User Feedback
- (3) Respond: Block, fix prompt, re-index · (4) Improve: Re-eval, tune, retrain
- Key Focus Areas: Accuracy (Correct answers) · Safety (Safe outputs) · Grounding (Cited sources) · Privacy (No data leaks) · Cost (Tokens & GPUs)
- Common AI Failures: Hallucination (Made-up facts) · Injection (Hijacked prompts) · Data Leakage (PII in outputs) · Model Drift (Quality drops) · Agent Loops (Wrong actions)

### โครงสร้างภาพ
- ประเภท: เปรียบเทียบบน–ล่างสองแผงที่โครงเหมือนกันทุกตำแหน่ง ทำให้เทียบได้ทีละช่อง
- แต่ละแผง: ซ้าย "สร้างอะไร" → กลาง "ควบคุม" → ขวา "Ops" มีลูกศรเลข 1–4 เป็นวง (พัง → ตรวจ → ตอบ → ปรับ) และสองกล่องล่าง (สิ่งที่ให้ความสำคัญ · ความล้มเหลวบ่อย สีแดง)
- สี: น้ำเงิน = data · เขียวน้ำทะเล = AI · แดง = ต้นเหตุและความล้มเหลว
- ข้อความหลักอยู่ในโพสต์: AI ที่เชื่อถือได้ขึ้นกับฐานข้อมูลที่เชื่อถือได้
- ภาพเพิ่มจากโพสต์: วงสี่ขั้นพร้อมการตอบสนองและการปรับปรุงของแต่ละฝั่ง

### ตรวจข้อเท็จจริง (ตาราง)
| ข้ออ้าง | ผล | แหล่ง (ประเภท) |
|---|---|---|
| Warehouses: "ADW, Snowflake, BigQuery" | ⚠️ "ADW" กำกวม: Azure SQL Data Warehouse ถูกเปลี่ยนเป็น Azure Synapse Analytics (ประกาศ พ.ย. 2019 อินสแตนซ์เดิมเรียก "dedicated SQL pool (formerly SQL DW)") และ Microsoft แนะนำ Fabric Data Warehouse ต่อ ส่วน Oracle ก็ใช้ชื่อย่อ ADW (Autonomous Data Warehouse) ซึ่งยังไม่ได้ตรวจในรอบนี้ | [Azure blog](https://azure.microsoft.com/en-us/blog/azure-sql-data-warehouse-is-now-azure-synapse-analytics/) · [Microsoft Learn](https://learn.microsoft.com/en-us/azure/synapse-analytics/sql-data-warehouse/sql-data-warehouse-overview-faq) (ผู้ผลิต) |
| Prompt injection เป็นความล้มเหลวหลักของ AI | ✅ OWASP Top 10 for LLM 2025 จัด prompt injection เป็นอันดับ 1 (ตรวจแล้วใน [[2026-12-01-ai-guardrails-working-layers]]) | [HackerOne: OWASP LLM 2025](https://www.hackerone.com/ai/owasp-top-10-llms-2025) |

ภาพไม่มีตัวเลขสถิติ

### โพสต์ประกอบ (เรียบเรียง)
ผู้เขียนถามว่า data engineering กับ AI engineering ต่างกันจริงตรงไหน ทั้งสองสร้างระบบ production แต่สิ่งที่สร้าง สิ่งที่ทำให้พัง และวิธีรักษาความน่าเชื่อถือต่างกันโดยพื้นฐาน จากนั้นแจกแต่ละฝั่งเป็นห้าหัวข้อ (สร้างอะไร · ควบคุม · Ops · ความล้มเหลว · สิ่งที่ให้ความสำคัญ) ตามตารางด้านบน ปิดว่า AI ที่เชื่อถือได้ต้องอยู่บนฐานข้อมูลที่เชื่อถือได้ และการเข้าใจทั้งสองสายเป็นข้อได้เปรียบเมื่อสร้าง AI สำหรับ production
