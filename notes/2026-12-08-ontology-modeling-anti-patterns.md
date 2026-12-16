---
title: ออกแบบ ontology ผิดตรงไหนบ่อย — anti-pattern และทางออก
source: Mastering Ontology Development: Common Modeling Mistakes & Design Patterns — Ebrahim Norouzi (YouTube) — https://www.youtube.com/watch?v=A6wlqArGsW8
source_date: 2026-10-16
captured: 2026-12-08
type: video
tags: [#ontology, #knowledge-graph, #data-modelling, #anti-pattern]
related: [[2026-11-24-ontology-taxonomy-knowledge-graph-semantic-layer]], [[2026-12-01-semantic-model-ontology-knowledge-graph]], [[2026-12-03-ontology-knowledge-layer-answer-path]], [[2026-12-07-data-models-to-knowledge-graphs-agentic-ai]], [[2026-12-08-data-modelling-18-patterns-six-families]], [[2026-12-08-ontology-guardrails-agent-loop]], [[2026-12-16-ontology-grows-from-data-model-narrow-waist]]
---

# ออกแบบ ontology ผิดตรงไหนบ่อย — anti-pattern และทางออก

**Infographic:** [2026-12-08-ontology-modeling-anti-patterns-infographic.html](../assets/2026-12-08-ontology-modeling-anti-patterns-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-08-ontology-modeling-anti-patterns-infographic.html)

> **คำถามที่เรื่องนี้ตอบ:** ทำไม knowledge graph ที่ลงแรงทำ ถึงสรุปเรื่องผิดออกมาอย่างมั่นใจ และเราพลาดตรงไหนตอนออกแบบ

## เข้าใจใน 2 นาที
ลองนึกถึงโรงพยาบาลเอกชนที่ทำ knowledge graph (กราฟข้อเท็จจริงที่เชื่อมกัน) ให้ agent ช่วยฝ่ายเคลมประกันตอบคำถาม ทีมไอทีที่เคยเขียนระบบด้วยคลาสแบบ Java มาออกแบบ ontology (กติกาว่ามีของชนิดอะไร และเชื่อมกันอย่างไร) ไปสามเดือน agent ก็เริ่มสรุปแปลก ๆ เช่น "ผู้ไม่สูบบุหรี่" ถูกนับเป็นผลตรวจ ไม่ใช่คน หรือยาบางตัวถูกนับเป็นหมวดยา (ตัวอย่างสมมติ)

แก่นคือ เครื่องไม่มีสามัญสำนึก มันเชื่อโมเดลทุกบรรทัด แล้วอนุมานต่อได้อย่างมีเหตุผล จากฐานที่ผิด ความผิดเล็ก ๆ เช่นกลับทิศความสัมพันธ์ "ผู้แต่ง" กับ "งานเขียน" ทำให้เครื่องสรุปได้ว่าเชกสเปียร์เป็นหนังสือ เหมือนพิมพ์สูตร Excel ผิดหนึ่งช่อง แล้วทุกช่องที่อ้างถึงก็ผิดตามโดยไม่มีใครเห็น

### 3 เรื่องที่ต้องจำ
1. **โลกเปิด ไม่ใช่แม่แบบปิด** — ในโค้ดแบบคลาส อะไรที่ไม่ได้ประกาศไว้ใช้ไม่ได้ แต่ ontology ใช้ open-world assumption (สิ่งที่ยังไม่รู้ ไม่ได้แปลว่าไม่จริง) ใครก็เติมข้อเท็จจริงได้ และคุณสมบัติอยู่แยกจากคลาส · *ในฉากของเรา:* ทีมเขียนว่า "ผู้ป่วยมีได้แค่ประกันสามแบบนี้" พอข้อมูลจากบริษัทประกันรายใหม่เข้ามา โมเดลก็พัง
2. **แยกให้ชัดว่าอะไรเป็นอะไร** — ตัวจริงหนึ่งชิ้น (instance) ไม่ใช่หมวด (class) · "เป็นชนิดย่อยของ" ต่างจาก "เป็นตัวหนึ่งของ" · คนไม่ใช่ผลตรวจ · หนึ่งคำต้องมีหนึ่งความหมาย · อย่านิยามคำด้วยคำตัวเอง · *ในฉากของเรา:* ยา "Paracetamol 500 mg ล็อต 24A" เป็นตัวจริง ไม่ใช่คลาสย่อยของยาแก้ปวด และ "โรค" กับ "การวินิจฉัย" ต้องเป็นสองคำที่ไม่ปนกัน
3. **หยุดเมื่อพอ แล้วให้เครื่องตรวจ** — อย่าสร้างคลาสว่างไว้เผื่ออนาคต (creeping conceptualization) ใช้ของมาตรฐานที่มีอยู่แล้ว และใช้ reasoner (โปรแกรมอนุมานที่จับข้อขัดแย้งได้) แทนการไล่ตรวจด้วยตา · *ในฉากของเรา:* แผนผังมี 400 คลาส แต่มีข้อมูลจริงแค่ 60 คลาส อีก 340 คลาสเป็นเมืองร้าง

**คำช่วยจำ:** โลกเปิด · แยกให้ชัด · หยุดแล้วให้เครื่องตรวจ

### ระวัง
- คลิปนี้เป็นคลิปอธิบายสั้น ตัวอย่างหลายเรื่องยังหาแหล่งต้นทางไม่เจอ (ดูตรวจข้อเท็จจริง) และประโยคเรื่อง "single inheritance" ในคลิปฟังสับสน อย่าอ้างเป็นกฎ
- "โลกเปิด" ไม่ได้แปลว่าห้ามตรวจข้อมูล งานจริงยังต้องมีชั้นตรวจแบบปิด เช่น SHACL (ความเห็น)

### เล่าต่อใน 1 นาที
> knowledge graph ไม่ได้ผิดเพราะเครื่องโง่ แต่ผิดเพราะเครื่องเชื่อเราทุกบรรทัด ลองนึกถึงโรงพยาบาลที่ให้ agent ช่วยตอบเคลม แล้ว agent บอกว่าผู้ไม่สูบบุหรี่เป็นผลตรวจ เรื่องแรก อย่าคิดแบบเขียนคลาสในโค้ด ontology เป็นโลกเปิด ใครก็เติมข้อมูลได้ เรื่องที่สอง แยกให้ชัดว่าอะไรเป็นตัวจริง อะไรเป็นหมวด อะไรเป็นคน อะไรเป็นผลตรวจ และหนึ่งคำต้องมีความหมายเดียว เรื่องสุดท้าย หยุดเมื่อพอ อย่าสร้างคลาสว่างไว้เผื่อ แล้วให้ reasoner ช่วยจับข้อขัดแย้ง ontology ของทีมคุณมีคลาสว่างอยู่กี่คลาส

### ทำพรุ่งนี้
เจ้าของ ontology เขียนคำถาม 10 ข้อที่ agent ต้องตอบได้ (competency questions) แล้วนับว่ามีคลาสไหนที่ไม่มีคำถามข้อใดใช้เลย

---

## เจาะลึก
### โครงของต้นฉบับ
ราคาของโมเดลที่ผิด → กับดักคิดแบบ object → ความผิดด้านโครงสร้างและคลาส → ความผิดด้านคำและชื่อ → หยุด creeping conceptualization → แนวปฏิบัติและเครื่องมือ (ชื่อหัวข้อตรงตัวอยู่ที่หัวข้อ "ถ้อยคำจากต้นฉบับ" ท้ายโน้ต)

| กลุ่ม | anti-pattern | ทางออก |
|---|---|---|
| โครงสร้าง | rampant classism · exclusivity · ใช้ is-a ครอบทุกอย่าง | ตัวจริงเป็น instance · ออกแบบให้มีของใหม่เข้ามาได้ · แยก subclass กับ instance |
| คำและชื่อ | ปนหมวด (คน vs ผลตรวจ) · นิยามวนกลับ · คำเดียวหลายความหมาย | หนึ่งคำหนึ่งความหมาย (univocity) · คำหลักหนึ่งคำ ที่เหลือเป็น synonym |
| ขอบเขต | creeping conceptualization | KISS · competency questions · reuse ของมาตรฐาน · reasoner |

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| คิดแบบ OOP บน semantic web เป็น anti-pattern | ทีมที่มาจาก database หรือ Java จะพลาดข้อนี้ก่อน ควรสอนเรื่องโลกเปิดตั้งแต่วันแรก (อนุมาน) |
| อย่าสร้างคลาสทุกอย่าง | ตัววัดง่าย: สัดส่วนคลาสที่มี instance จริง (ความเห็น) |
| reasoner จำเป็น ไม่ใช่ของฟุ่มเฟือย | ใส่ reasoner และ SHACL ไว้ใน CI เหมือน unit test ของโค้ด (ความเห็น) |
| reuse ontology มาตรฐาน | ในไทยเริ่มจากมาตรฐานที่ใช้อยู่แล้ว เช่น ICD-10, schema.org, FIBO ก่อนคิดเอง (ความเห็น) |

### มุมวิพากษ์
- คลิปเน้นมุม OWL และโลกเปิด แต่งาน enterprise ส่วนใหญ่ (เช่น ontology ใน Palantir หรือ semantic layer) ใช้แบบปิดและต้องตรวจความครบ ข้อแนะนำเรื่องโลกเปิดจึงใช้ได้ไม่เท่ากันทุกที่
- เรื่อง KISS กับการออกแบบให้ใช้ซ้ำขัดกันได้ คลิปไม่บอกว่าจะตัดสินอย่างไร ตอบได้ด้วย competency questions (ความเห็น)
- คลิปไม่มีตัวเลขว่า anti-pattern พวกนี้เกิดบ่อยแค่ไหน หรือเสียหายเท่าไร
- คลิปดูเป็นคลิปสรุปที่เรียบเรียงจากตำรา ไม่ได้อ้างแหล่งในคลิป (อนุมาน)

### นำไปใช้
- **เจ้าของ ontology** · ตัดสินว่าคลาสไหนเก็บหรือตัด · วัดสัดส่วนคลาสที่มี instance และคำถามที่ใช้มัน (ต้องวัดก่อน)
- **data steward** · ตัดสินคำหลักและ synonym ของแต่ละ domain · วัดจำนวนคำที่มีหลายนิยาม (ต้องวัดก่อน)
- **ทีม platform** · ตัดสินให้ reasoner/SHACL ทำงานทุกครั้งที่แก้ ontology · วัดจำนวนข้อขัดแย้งที่จับได้ก่อนขึ้นระบบจริง (ต้องวัดก่อน)

### คนฟังอาจถาม
- **"โลกเปิดต่างจากฐานข้อมูลยังไง"** — ฐานข้อมูลถือว่าอะไรไม่อยู่ในตาราง แปลว่าไม่จริง ส่วน ontology ถือว่าแค่ยังไม่รู้ เหมือนประวัติคนไข้ที่ไม่มีบันทึกแพ้ยา ไม่ได้แปลว่าไม่แพ้
- **"เราใช้ Palantir หรือ semantic layer ไม่ใช่ OWL ต้องสนใจไหม"** — เรื่องแยก instance กับ class, หนึ่งคำหนึ่งความหมาย และอย่าสร้างของเผื่อ ใช้ได้ทุกเครื่องมือ ส่วนเรื่องโลกเปิดใช้เต็ม ๆ กับ OWL/RDF
- **"เริ่มตรงไหน"** — ให้เจ้าของ ontology เขียน competency questions 10 ข้อ แล้วตัดคลาสที่ไม่มีคำถามใช้

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Open-world assumption | สมมติฐานว่าสิ่งที่ยังไม่ได้บันทึกอาจจริงก็ได้ | ไม่รู้ ≠ ไม่จริง | ข้อมูลจากหลายแหล่งรวมกันได้โดยโมเดลไม่พัง | ไม่มีบันทึกแพ้ยา ไม่ได้แปลว่าไม่แพ้ | ใช้ตรวจความครบไม่ได้ ต้องเพิ่ม SHACL |
| Ontology anti-pattern | รูปแบบการออกแบบ ontology ที่ดูดีแต่ทำให้อนุมานผิดหรือพังง่าย | สูตรที่คนพลาดซ้ำ ๆ | ความผิดเล็ก ๆ ลามไปทั้ง knowledge graph | ทำยาทุกล็อตเป็นคลาส | แก้ทีละจุดไม่พอ ต้องแก้วิธีคิด |
| Rampant classism | สร้างทุกอย่างเป็นคลาส แม้ของที่เป็นตัวจริงหนึ่งชิ้น | ทุกอย่างกลายเป็นหมวด | ลำดับชั้นรก ค้นและอนุมานยาก | บทละคร The Tempest เป็น instance ไม่ใช่คลาส | เครื่องมือหลายตัวตั้งต้นที่ "สร้างคลาส" |
| Creeping conceptualization | เพิ่มคลาสและความสัมพันธ์ไปเรื่อย ๆ เผื่ออนาคต | วาดแผนผังไม่รู้จบ | ต้นทุนดูแลสูง ไม่มีคนใช้ | 400 คลาส มีข้อมูล 60 | ดูครบ แต่ใช้ไม่ได้ |
| Univocity | หนึ่งคำมีหนึ่งความหมายตลอดทั้ง ontology | คำเดียว ความหมายเดียว | ทีมต่างฝ่ายพูดตรงกัน agent ไม่สับสน | "โรค" กับ "การวินิจฉัย" แยกคำ | คำพ้องต้องผูกเป็น synonym ของคำหลัก |
| Competency question | คำถามที่ ontology ต้องตอบได้ ใช้กำหนดขอบเขตและทดสอบ | ข้อสอบของโมเดล | บอกว่าคลาสไหนจำเป็น คลาสไหนตัดได้ | "ผู้ป่วยคนนี้เคลมกับประกันไหนได้บ้าง" | เขียนกว้างเกินไปจนทดสอบไม่ได้ |

**คำที่มีอยู่แล้ว:** [[glossary#Ontology]] · [[glossary#Knowledge graph]] · [[glossary#Taxonomy]] · [[glossary#OWL (Web Ontology Language)]] · [[glossary#Reasoner]] — ใช้จับข้อขัดแย้งเป็นงาน QA บังคับ

## ทบทวนความจำ
1. ทำไมเครื่องถึงสรุปผิดอย่างมั่นใจ → ไม่มีสามัญสำนึก เชื่อโมเดลทุกบรรทัดแล้วอนุมานต่ออย่างมีเหตุผลจากฐานที่ผิด
2. คิดแบบคลาสในโค้ดขัดกับ ontology ตรงไหน → โค้ดเป็นแม่แบบปิด ontology เป็นโลกเปิด คุณสมบัติอยู่แยกจากคลาส ใครก็เติมได้
3. ของชิ้นหนึ่งที่มีผู้สร้างและวันที่เฉพาะ ควรเป็นอะไร → instance ไม่ใช่คลาสย่อย
4. ถ้าสองคำมีความหมายเดียวกันทำอย่างไร → เลือกคำหลักหนึ่งคำ อีกคำผูกเป็น synonym
5. รู้ได้อย่างไรว่าออกแบบเกินจำเป็น → มีคลาสว่าง ไม่มี instance ไม่มีคำถามใช้ ให้ตัดตาม competency questions

## เชื่อมโยง
- [[2026-11-24-ontology-taxonomy-knowledge-graph-semantic-layer]] — โน้ตนั้นแยก ontology, taxonomy และ KG โน้ตนี้บอกว่าตอนลงมือออกแบบพลาดตรงไหน
- [[2026-12-01-semantic-model-ontology-knowledge-graph]] — "คำถามหนึ่งข้อต่อความสามารถ" ในโน้ตนั้นคือ competency question ที่ใช้หยุด creeping conceptualization
- [[2026-12-03-ontology-knowledge-layer-answer-path]] — ชั้นความรู้ที่ agent ใช้ตอบ จะตอบผิดถ้า ontology ปนหมวดหรือคำมีหลายความหมาย
- [[2026-12-07-data-models-to-knowledge-graphs-agentic-ai]] — KG ไม่เกิดเองจาก Data Vault ต้อง map และ govern ส่วนโน้ตนี้เป็นรายการสิ่งที่ต้องคุมตอน map
- [[2026-12-08-data-modelling-18-patterns-six-families]] — rampant classism คล้ายการทำ dimension ทุกค่าเป็นตารางใหม่ เป็นกับดักการแยกชนิดกับค่าเหมือนกัน
- [[2026-12-08-ontology-guardrails-agent-loop]] — โลกเปิดในโน้ตนั้นอธิบายว่าทำไมกฎ OWL ในคลิปนี้ห้ามไม่ได้ตรง ๆ และ ontology ที่ออกแบบผิดจะทำให้ตัวตรวจผิดตาม
- [[2026-12-16-ontology-grows-from-data-model-narrow-waist]] — class ที่ไม่มีตัวจริง เป็น anti-pattern แบบหนึ่ง

## ภาคผนวก
### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| SNOMED CT เคยปนหมวด "คน" กับ "ผลตรวจ" | ✅ ยืนยัน (ตัวอย่างในงานวิจัยคือ "smoker" ถูกจัดใต้ finding ไม่ใช่ "non-smoker" ตามคลิป) | งานวิจัย Ceusters, Smith และคณะ — [PhilArchive](https://philarchive.org/archive/CEUOED) · [รวมบทความ SNOMED](https://ontology.buffalo.edu/medo/SNOMED_Smith.html) |
| ชื่อ rampant classism, exclusivity, objectification, creeping conceptualization และสโลแกน AAA มาจากหนังสือ *Semantic Web for the Working Ontologist* (Allemang & Hendler) | ⚠️ ยังไม่ได้ตรวจ (ค้นแล้วไม่พบแหล่งยืนยัน) | — |
| NASA JPL พบคลาส ocean crust layer ถูกนิยามเป็นทั้ง 2D และ 3D | ⚠️ ยังไม่ได้ตรวจ (ยืนยันได้แค่ว่า SWEET ontology เริ่มที่ JPL) | ทะเบียน ontology — [EarthPortal SWEET](https://earthportal.eu/ontologies/SWEET) |
| ตัวอย่างนิยาม poodle ที่วนกลับหาตัวเอง | ⚠️ ยังไม่ได้ตรวจ | — |

### แหล่งอ้างอิง
- คลิปต้นฉบับ (ลิงก์ด้านล่าง) · BFO และ DOLCE เป็น upper ontology ที่คลิปแนะนำให้ใช้ซ้ำ

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว:** The cost of bad models · The objectification trap · Structural and class mistakes · Terminological and naming errors · Stopping creeping conceptualization · Best practices and tools · rampant classism · exclusivity anti-pattern · is-a relation · univocity · KISS · competency questions · unit testing · BFO · DOLCE · SNOMED CT · NASA JPL "ocean crust layer"
**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `William Shakespeare was a publication` — แปล: ตัวอย่างข้อสรุปผิดจากการกลับทิศ author กับงานเขียน
2. `Anybody can say anything about any topic` — แปล: สโลแกน AAA ของ semantic web ที่ทำให้ล็อกคุณสมบัติไว้กับคลาสไม่ได้
3. `it's an instance, not a subclass` — แปล: The Tempest เป็นตัวจริง ไม่ใช่หมวด
4. `a ghost town of empty hierarchical classes` — แปล: สัญญาณว่าออกแบบเกินจำเป็น
5. `a mandatory requirement for quality assurance` — แปล: reasoner เป็นของจำเป็นในการตรวจคุณภาพ
**อ้างตรง:** "sometimes the most elegant, effective solution is simply knowing exactly when to stop."
**อ้างอิง:** Ebrahim Norouzi · Mastering Ontology Development: Common Modeling Mistakes & Design Patterns · https://www.youtube.com/watch?v=A6wlqArGsW8 · 2026-10-16 (YouTube, 8:32)
