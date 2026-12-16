---
title: Ontology Agentic RAG vs Agentic RAG — ตรวจว่าเข้าใจคำถามถูก ก่อนไปค้น
source: Infographic "Ontology Agentic RAG vs Agentic RAG" + โพสต์ประกอบ — ผู้เขียนไม่ระบุ — แนบโดยผู้ใช้
source_date: unknown
captured: 2026-12-16
type: infographic
tags: [#ontology, #agentic-RAG, #knowledge-graph, #semantic-layer, #AI-governance]
related: [[2026-12-08-ontology-guardrails-agent-loop]], [[2026-12-04-agent-wrong-answers-three-context-gaps]], [[2026-12-03-ontology-knowledge-layer-answer-path]], [[2026-11-24-ontology-taxonomy-knowledge-graph-semantic-layer]], [[2026-12-16-agentic-ai-workflow-verified-result]], [[2026-12-08-own-your-ontology]], [[2026-12-16-ontology-grows-from-data-model-narrow-waist]]
---

# Ontology Agentic RAG vs Agentic RAG — ตรวจว่าเข้าใจคำถามถูก ก่อนไปค้น

**Infographic:** [2026-12-16-ontology-agentic-rag-infographic.html](../assets/2026-12-16-ontology-agentic-rag-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-16-ontology-agentic-rag-infographic.html)

**Replica TH8 theme:** [2026-12-16-ontology-agentic-rag-th8.html](../assets/2026-12-16-ontology-agentic-rag-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-16-ontology-agentic-rag-th8.html)

> **คำถามที่เรื่องนี้ตอบ:** ทำไม AI สองตัวตอบคำถามเดียวกันได้ตัวเลขไม่ตรงกัน ทั้งที่ดูถูกทั้งคู่

## เข้าใจใน 2 นาที
ผู้บริหารบริษัทอินเทอร์เน็ตบ้านถาม AI ว่า "churn ไตรมาส 3 ของเราเทียบคู่แข่งเป็นอย่างไร และเพราะอะไร" ตัวหนึ่งตอบ 2.1% อีกตัวตอบ 3.4% ทั้งสองค้นถูกที่ คำนวณไม่ผิด แต่ตัวแรกนับเฉพาะลูกค้าที่ขอยกเลิกเอง และใช้ไตรมาส 3 ตามปีปฏิทิน ตัวที่สองรวมลูกค้าที่ถูกตัดเพราะค้างชำระ และใช้ไตรมาส 3 ตามปีบัญชีของบริษัท (ตัวอย่างสมมติ)

แก่นคือ **agentic RAG ตรวจงานตัวเองได้ แต่ไม่ได้ตรวจว่าเข้าใจคำถามตรงกับองค์กรหรือเปล่า** ontology (แผนที่ความหมายที่บอกว่าแต่ละคำคืออะไร เชื่อมกับอะไร และมีกฎอะไร) เข้ามาผูกคำอย่าง "churn" กับ "Q3" กับนิยามที่อนุมัติแล้ว ตั้งแต่ก่อนเริ่มค้น เหมือนพนักงานใหม่ที่เปิดคู่มือคำศัพท์ของบริษัทก่อนดึงรายงาน แทนที่จะเดาจากความหมายทั่วไป

### 3 เรื่องที่ต้องจำ
1. **ผูกความหมายก่อนค้น (Ground)** — ก่อนให้ agent วางแผน แปลงคำในคำถามเป็นแนวคิดที่องค์กรตกลงไว้: churn → Metric, Q3 → Period, คู่แข่ง → Competitor · *ในฉากของเรา:* ทั้งสองตัวจะใช้นิยาม churn เดียวกัน ตัวเลขจึงตรงกัน
2. **ตรวจคำสั่งค้นก่อนรัน (Query gate)** — ทุก query ต้องผ่านการตรวจกับ schema ว่าความสัมพันธ์และทิศทางถูก เช่น Competitor "ขาย" Product ไม่ใช่กลับด้าน และแต่ละแหล่งถูกจำกัดตามชนิด: กราฟใช้ query แบบมีชนิด SQL ใช้ตารางที่ผูกไว้ เอกสารค้นตามแนวคิด เว็บค้นตามคลาส · *ในฉากของเรา:* agent จะไม่ไปดึงตารางลูกค้าที่ค้างชำระมานับเป็น churn ถ้านิยามไม่รวม
3. **ตรวจความหมายก่อนตอบ (Verify)** — agentic RAG ทั่วไปถามว่า "context พอไหม" ส่วนแบบ ontology ถามเพิ่มว่า ครอบคลุมแนวคิดครบไหม ผ่านกฎไหม และอ้างแหล่งได้ไหม · *ในฉากของเรา:* คำตอบระบุว่าใช้นิยาม churn ฉบับไหนและตัวเลขมาจากตารางไหน ทีมตรวจสอบย้อนได้

**คำช่วยจำ:** ผูกคำก่อน · ตรวจ query ก่อนรัน · ตรวจความหมายก่อนตอบ

### ระวัง
- ต้องสร้างและดูแล ontology ก่อน ใช้แรงจากคนรู้ธุรกิจจริง และขั้นที่เพิ่มขึ้นทำให้ตอบช้าลง ผู้เขียนก็บอกข้อเสียนี้เอง
- ไม่ต้องใช้กับทุกคำถาม ผู้เขียนแนะนำให้ใช้เมื่อความถูกต้องขึ้นกับนิยามที่ต้องตรงกัน เช่น การเงิน สุขภาพ ประกัน หรือตัวชี้วัดที่คนในองค์กรเถียงกันบ่อย

### เล่าต่อใน 1 นาที
> ถามคำถามเดียวกันกับ AI สองตัว ได้ churn 2.1% กับ 3.4% ทั้งคู่ค้นถูกและคิดเลขถูก แต่ใช้นิยาม churn และไตรมาส 3 คนละแบบ agentic RAG ตรวจว่าข้อมูลพอไหม แต่ไม่ตรวจว่าเข้าใจคำถามตรงกับองค์กรไหม ภาพนี้เสนอให้เพิ่ม ontology คือแผนที่ความหมายของบริษัท แล้วทำสามอย่าง ผูกคำในคำถามกับนิยามที่อนุมัติก่อนค้น ตรวจคำสั่งค้นกับ schema ก่อนรัน และตรวจว่าคำตอบครอบคลุมแนวคิด ผ่านกฎ และอ้างแหล่งได้ ข้อเสียคือต้องลงแรงสร้าง ontology และตอบช้าลง จึงคุ้มกับเรื่องที่นิยามต้องตรงกัน เช่น ตัวเลขการเงินหรือ KPI ที่ผู้บริหารเถียงกัน

### ทำพรุ่งนี้
เจ้าของ dashboard หลักเลือก KPI หนึ่งตัวที่ฝ่ายต่าง ๆ นิยามไม่ตรงกัน เช่น churn แล้วเขียนนิยามที่อนุมัติหนึ่งบรรทัด พร้อมตารางต้นทางที่ใช้

---

## เจาะลึก
### โครงของต้นฉบับ
**บน (Ontology Agentic RAG):** Question → Ground (terms → concepts) → Agent → query gate → Graph · SQL · Docs · Web/API → Verify (meaning + rules ok?) → Answer · Ontology คลุมด้านบนเป็น "shared meaning for every step" · วนกลับ "not enough? repeat"
**ล่าง (Agentic RAG):** Question → Agent → Vector DB · Graph (จาง) · Web/API · SQL → Verify (enough context?) → Answer · มีเส้น "verify" บนและ "not enough? repeat" ล่าง (ป้ายครบอยู่ใน "ถ้อยคำจากต้นฉบับ")

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับพูด | เราตีความ |
|---|---|
| คำอย่าง churn หรือ Q3 ถูกผูกกับนิยามที่อนุมัติก่อนค้น (เรียบเรียง) | นิยามต้องมีเจ้าของและเวอร์ชัน ไม่งั้นผูกกับนิยามเก่า ([[2026-12-08-own-your-ontology]]) |
| query ถูกตรวจกับ schema ก่อนรัน (เรียบเรียง) | เป็น guardrail ที่อยู่นอกโมเดล ตรงกับหลัก "LLM เสนอ กฎตัดสิน" ([[2026-12-08-ontology-guardrails-agent-loop]]) |
| คำตอบอ้างแนวคิดและแหล่ง ตรวจย้อนได้ง่ายกว่า (เรียบเรียง) | สำคัญกับงานที่ต้องผ่าน audit หรือ regulator (อนุมาน) |
| agentic RAG เดาคำจากข้อความอิสระ คำตอบที่ "ดูถูก" สองแบบอาจใช้นิยามต่างกัน (เรียบเรียง) | ปัญหานี้เกิดในองค์กรอยู่แล้วแม้ไม่มี AI แค่ AI ทำให้เห็นเร็วขึ้น (ความเห็น) |

### มุมวิพากษ์
- ไม่มีตัวเลขว่าช้าลงเท่าไร หรือแม่นขึ้นเท่าไร เป็นการเปรียบเทียบเชิงแนวคิด
- ถ้าองค์กรยังไม่มีนิยาม KPI ที่ตกลงกัน ontology ก็จะเก็บแค่ความไม่ตกลงไว้ในรูปแบบใหม่ ต้องตกลงนิยามก่อน (ความเห็น)
- semantic layer (ที่เก็บสูตร KPI กลาง) ก็แก้ปัญหานิยามตัวเลขได้ส่วนหนึ่ง ภาพไม่ได้เทียบ ([[2026-11-24-ontology-taxonomy-knowledge-graph-semantic-layer]])
- ภาพล่างวาด Graph จางไว้ แปลว่า agentic RAG แบบทั่วไปมักไม่ใช้กราฟ แต่ก็ใช้ได้ ไม่ได้ผูกกับ ontology เสมอไป (อนุมาน)

### นำไปใช้
- **เจ้าของ KPI (การเงินหรือฝ่ายวางแผน)** · ตัดสินนิยามที่อนุมัติของ KPI ที่เถียงกันบ่อย · วัดจำนวนคำถามที่ AI ตอบด้วยนิยามที่อนุมัติ (ต้องวัดก่อน)
- **ทีม data/AI** · ตัดสินว่าคำถามแบบไหนต้องผ่าน ground + query gate · วัดเวลาตอบที่เพิ่มขึ้นและสัดส่วน query ที่ถูกกันไว้ (ต้องวัดก่อน)
- **ฝ่ายตรวจสอบหรือความเสี่ยง** · ตัดสินว่าคำตอบต้องอ้างอะไรบ้าง · วัดสัดส่วนคำตอบที่ตรวจย้อนถึงตารางต้นทางได้ (ต้องวัดก่อน)

### คนฟังอาจถาม
- **ต้องสร้าง ontology ทั้งองค์กรก่อนไหม** → ไม่ต้อง เริ่มจาก KPI และคำที่เถียงกันบ่อยไม่กี่ตัว
- **query gate ต่างจาก guardrail ทั่วไปอย่างไร** → ตรวจความถูกต้องของความหมาย (ความสัมพันธ์ ทิศทาง ชนิดข้อมูล) ก่อน query รัน ส่วน guardrail ทั่วไปมักกรองเนื้อหาหรือสิทธิ์
- **เมื่อไรไม่ต้องใช้** → คำถามเปิดบนเอกสาร เช่น สรุปงานวิจัย ที่ไม่มีตัวเลขต้องตรงนิยามบริษัท

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Grounding (terms → concepts) | แปลงคำในคำถามเป็นแนวคิดที่นิยามไว้ใน ontology | เปิดคู่มือคำศัพท์ก่อนเริ่มงาน | ทุกคำตอบใช้นิยามเดียวกับองค์กร | churn → Metric "ยกเลิกเอง" | ผูกกับนิยามที่หมดอายุ |
| Query gate | จุดตรวจ query กับ schema ก่อนรัน | ด่านตรวจคำสั่งค้น | กันตัวเลขผิดจากความสัมพันธ์ผิด | Competitor sells Product (ทิศถูก) | ทำแค่เช็ก syntax ไม่เช็กความหมาย |
| Ontology agentic RAG | agentic RAG ที่มี ontology คุมทุกขั้น ตั้งแต่ตีความคำถามถึงตรวจคำตอบ | AI ที่ถามคู่มือบริษัทก่อนตอบ | ตอบตรงนิยามและตรวจย้อนได้ | เทียบ churn Q3 กับคู่แข่ง | ใช้กับทุกคำถาม จนช้าเกินจำเป็น |
| Meaning check (verify) | ตรวจว่าแนวคิดครบ ผ่านกฎ และอ้างแหล่ง | เช็กว่าตอบตรงความหมาย | ลดคำตอบที่ดูถูกแต่ผิดนิยาม | Concepts covered · Rules satisfied · Sources cited | ให้โมเดลเดิมตรวจเองโดยไม่มีกฎภายนอก |

**คำที่มีอยู่แล้ว:** [[glossary#Ontology]] · [[glossary#Agentic RAG]] — ภาพนี้เทียบกับแบบที่มี ontology · [[glossary#Semantic layer]] — อีกทางในการล็อกนิยาม KPI

## ทบทวนความจำ
1. agentic RAG ทั่วไปตรวจอะไร และพลาดอะไร → ตรวจว่า context พอไหม แต่ไม่ตรวจว่าเข้าใจคำตรงกับนิยามองค์กร
2. Ground ทำอะไร → แปลงคำในคำถามเป็นแนวคิดที่อนุมัติ เช่น churn → Metric, Q3 → Period
3. query gate ตรวจอะไร → ความสัมพันธ์และทิศทางของ query เทียบกับ schema ก่อนรัน
4. Verify แบบ ontology ถามอะไรสามข้อ → แนวคิดครบไหม · ผ่านกฎไหม · อ้างแหล่งได้ไหม
5. ข้อเสียของ ontology agentic RAG คือ → ต้องลงแรงสร้างและดูแล ontology และตอบช้าลง

## เชื่อมโยง
- [[2026-12-08-ontology-guardrails-agent-loop]] — กฎต้องอยู่นอกโมเดล query gate คือกฎแบบนั้น
- [[2026-12-04-agent-wrong-answers-three-context-gaps]] — ช่องว่าง meaning คือสิ่งที่ Ground ปิด
- [[2026-12-03-ontology-knowledge-layer-answer-path]] — router แยกทางตอบระหว่างกราฟกับเอกสาร คล้ายแหล่งสี่แบบในภาพ
- [[2026-11-24-ontology-taxonomy-knowledge-graph-semantic-layer]] — ontology กับ semantic layer ต่างกันอย่างไร
- [[2026-12-16-agentic-ai-workflow-verified-result]] — วง agent และ verified result ที่ภาพนี้เติมชั้นความหมาย
- [[2026-12-08-own-your-ontology]] — นิยามต้องเป็นของเราและมีเจ้าของ
- [[2026-12-16-ontology-grows-from-data-model-narrow-waist]] — ขั้นผูกความหมายของ agent จะได้ผลเมื่อ binding ลงถึงแถวข้อมูลจริง

## ภาคผนวก
### โครงสร้างภาพ
สองแผงบน-ล่าง คั่นด้วยวง "VS" · บน: แถบ Ontology สีม่วงพร้อมกราฟคำ ด้านล่างเป็นแถวกล่องส้ม (Question · Agent · แหล่ง) ม่วง (Ground) เขียว (Verify) และแถบ query gate เส้นประม่วง ป้ายเขียว "Meaning-checked before answering" · ล่าง: ไม่มี Ground ไม่มี gate ป้ายแดง "Terms guessed, never grounded"

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| ตรวจกราฟ (RDF) กับ schema ได้ด้วยมาตรฐาน W3C เช่น SHACL ซึ่งต่อกับ SPARQL ได้ | ✅ ยืนยัน (เป็นตัวอย่างวิธีทำ ภาพไม่ได้ระบุ SHACL) | W3C: [w3.org](https://www.w3.org/TR/2025/WD-shacl12-sparql-20251125/) · งานวิจัยทบทวน: [arxiv.org](https://arxiv.org/pdf/2112.01441) |
| ontology ทำให้ช้าลงแต่ตรวจย้อนได้ง่ายกว่า | ⚠️ ความเห็นผู้เขียน ไม่มีตัวเลข | — |
| agentic RAG อาจได้คำตอบที่ดูถูกสองแบบด้วยนิยามต่างกัน | ⚠️ ความเห็นผู้เขียน ไม่มีกรณีศึกษา | — |

### แหล่งอ้างอิง
- Infographic "Ontology Agentic RAG vs Agentic RAG" + โพสต์ LinkedIn (ผู้เขียนไม่ระบุในที่แนบ)

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว:**
- บน: Ontology Agentic RAG — Ground meaning, plan, validate, verify — ✅ Meaning-checked before answering
- Ontology: classes · relations · rules — shared meaning for every step — Customer –of→ Churn –in→ Q3 · Churn –drivenBy→ Reason · Churn vs Competitor · Competitor –sells→ Product
- Question (user query: How did our Q3 churn compare to competitors, and why?) → Ground (terms → concepts; grounded terms: churn → Metric · Q3 → Period · rivals → Competitor) → Agent (plans · routes · retries: Churn numbers · Why it changed · Competitor data) → query gate → Graph (SPARQL · typed) · SQL (mapped tables) · Docs (by concept) · Web / API (scoped by class) → Verify (meaning + rules ok?: Concepts covered · Rules satisfied · Sources cited) → Answer (grounded answer) · not enough? repeat
- ล่าง: Agentic RAG — Think, search, check, repeat — ❌ Terms guessed, never grounded
- Question → Agent (plans · routes · retries) → Vector DB · Graph (faded) · Web / API · SQL → Verify (enough context?: Churn numbers · Why it changed · Competitor data) → Answer · verify · not enough? repeat

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `also checks that it understood the question` — แปล: ตรวจด้วยว่าเข้าใจคำถามถูก
2. `grounded to approved definitions before any search` — แปล: ผูกกับนิยามที่อนุมัติก่อนค้น
3. `checked against the schema ... before it runs` — แปล: ตรวจกับ schema ก่อนรัน
4. `when correctness depends on shared definitions, relationships and rules` — แปล: ใช้เมื่อความถูกต้องขึ้นกับนิยาม ความสัมพันธ์ และกฎที่ใช้ร่วมกัน

**อ้างตรง:** "Agentic RAG checks its own work."

**อ้างอิง:** ผู้เขียนไม่ระบุ · Ontology Agentic RAG vs Agentic RAG · โพสต์ LinkedIn (ไม่มีลิงก์ในที่แนบ) · ไม่ระบุวันที่
