---
title: คุม hallucination ใน Agentic AI — 6 ชั้นป้องกัน จากคำตอบที่เดา สู่คำตอบที่ตรวจได้
date: 2026-12-01
captured: 2026-12-01
source: ภาพ "Controlling Hallucinations in Agentic AI — 6 layers of defence" และโพสต์ประกอบ โดย oolooroo (oolooroo.io / oolooroo.substack.com)
type: framework
tags: [#agentic-AI, #hallucination, #evals, #guardrails, #observability]
related: [[2026-12-01-ai-guardrails-working-layers]], [[2026-12-01-what-is-agentic-ai-loop]], [[2026-11-17-visualizing-rag-pipeline]], [[2026-11-24-fifteen-ai-layers-what-breaks]], [[2026-12-01-nine-ai-pilot-debts-fde]], [[2026-12-01-data-engineering-vs-ai-engineering]], [[2026-12-02-agentic-memory-short-long-term]], [[2026-12-02-agentic-harness-case-study]], [[2026-12-02-eight-ai-risks-cto-owners]], [[2026-12-03-enterprise-ready-ai-agent]], [[2026-12-08-nine-ways-grade-ai-agent]], [[2026-12-08-ontology-guardrails-agent-loop]], [[2026-12-13-hidden-costs-of-ai-eight-layers]]
---

# คุม hallucination ใน Agentic AI — 6 ชั้นป้องกัน จากคำตอบที่เดา สู่คำตอบที่ตรวจได้

**Infographic:** [hallucination-layers-infographic.html](../assets/hallucination-layers-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/hallucination-layers-infographic.html)

**Replica:** [hallucination-layers-replica.html](../assets/hallucination-layers-replica.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/hallucination-layers-replica.html)

**Infographic รวม (วง agent × 6 ชั้น):** [agent-loop-hallucination-infographic.html](../assets/agent-loop-hallucination-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/agent-loop-hallucination-infographic.html)

**Replica รวม:** [agent-loop-hallucination-replica.html](../assets/agent-loop-hallucination-replica.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/agent-loop-hallucination-replica.html)

## สรุปหน้าเดียว

**แก่นในประโยคเดียว:** โมเดลไม่ได้โกหก มันเดา และ agent ลงมือตามสิ่งที่เดา agent จึงจะน่าเชื่อถือก็ต่อเมื่อมี 6 ชั้น: ตอบจากแหล่งที่เชื่อได้ · ถามเมื่อไม่แน่ใจ · ตรวจทุกข้ออ้างด้วยเครื่องมือ · จำกัดสิ่งที่พูดและทำ · เฝ้าดูทุก call · และเปลี่ยนทุกความผิดพลาดเป็นข้อสอบ

**ภาพเปรียบ:** พนักงานคอลเซ็นเตอร์ธนาคารที่ดี ตอบจากคู่มือฉบับล่าสุด (grounding) ถ้าไม่แน่ใจก็ถามว่าลูกค้าใช้บัญชีธนาคารไหน (reasoning) เช็กวงเงินในระบบก่อนยืนยัน (verification) ไม่อ่านเลขบัญชีเต็ม และโอนเงินก้อนใหญ่ต้องให้หัวหน้าอนุมัติ (guardrails) ทุกสายถูกบันทึก (observability) และเคสที่ตอบผิดถูกนำไปเป็นแบบฝึกหัดอบรมรุ่นต่อไป (eval loop)

**จำ 3 ข้อ**
1. **ก่อนตอบ: หาและคิด** — (1) **Grounding** ตอบจากแหล่งที่เชื่อได้ ใหม่ และอ้างอิงได้ ด้วย hybrid search + rerank (2) **Reasoning** วางแผนเป็นขั้น ถ้าความมั่นใจต่ำกว่าเกณฑ์ (ในภาพ 0.80) ให้ถาม อย่าเดา
2. **ระหว่างตอบ: ตรวจและกั้น** — (3) **Verification** ตรวจทุกข้ออ้างด้วยเครื่องมือหรือ schema (4) **Guardrails** ปิดข้อมูลส่วนบุคคล ตรวจนโยบาย จำกัดเครื่องมือ และให้คนอนุมัติการกระทำเสี่ยงสูง
3. **หลังตอบ: ดูและเรียน** — (5) **Observability** trace ทุก prompt, retrieval และ tool call แจ้งเตือนเมื่อ faithfulness ตก (6) **Eval loop** ทุกความผิดพลาดกลายเป็นข้อสอบใน gold set ที่ต้องผ่านก่อนปล่อยเวอร์ชันใหม่

**คำช่วยจำ:** "หา · คิด · ตรวจ · กั้น · ดู · เรียน" และเช็กความพร้อม 5 ข้อ: grounded · verifiable · constrained · observable · escalatable

**ภาพรวมเป็นขั้นตอน:** คำถาม → ค้นแหล่งที่เชื่อได้ → วางแผน/ถามถ้าไม่แน่ใจ → ตรวจข้ออ้างด้วยเครื่องมือ → ผ่าน guardrails → ตอบหรือส่งคน → trace → ความผิดพลาดกลายเป็นข้อสอบ

**Think on Your Feet (60–90 วินาที)**
- **ประเด็น:** agent ที่ตอบผิดอย่างมั่นใจแย่กว่า agent ที่บอกว่าไม่รู้
- **ปัญหา:** ลูกค้าถามว่าจ่ายค่าโรงพยาบาล ₹3.2 lakh ผ่าน UPI ได้ไหม โมเดลเปล่าตอบว่าไม่ได้ เพดาน ₹1 lakh ซึ่งผิด เพราะโรงพยาบาลที่ยืนยันแล้วมีเพดาน ₹5 lakh
- **สาเหตุ:** โมเดลจำเพดานทั่วไปได้ แต่ไม่รู้กฎเฉพาะ และไม่ได้ตรวจ
- **ทางแก้:** ดึงประกาศจริงมาอ้าง ถามว่าใช้ธนาคารไหนเพราะธนาคารอาจตั้งเพดานต่ำกว่า ตรวจวงเงินด้วยเครื่องมือ และให้ลูกค้ายืนยัน OTP ก่อนจ่าย
- **ปิด:** ถามทีมว่า ในหกชั้นนี้ ระบบของเราขาดชั้นไหน

**ทำพรุ่งนี้ได้เลย 1 อย่าง:** เก็บคำถามที่ AI ของทีมเคยตอบผิด 10 ข้อ ใส่คำตอบที่ถูกไว้ข้าง ๆ นี่คือ gold set ชุดแรก ใช้ทดสอบทุกครั้งที่เปลี่ยน prompt หรือโมเดล

**⚠️ ข้อควรระวัง**
- ตัวเลขทั้งหมดในภาพ (คะแนน 0.94, ความมั่นใจ 0.46, pass rate 71%→96%, faithfulness 0.95) ภาพระบุเองว่าเป็น "simulated metrics" ใช้เป็นตัวอย่าง ไม่ใช่ผลวัดจริง
- เพดาน UPI ₹5 lakh สำหรับโรงพยาบาลและสถานศึกษาที่ยืนยันแล้วถูกต้อง แต่ RBI ประกาศ ธ.ค. 2023 และ NPCI บังคับใช้ ม.ค. 2024 ส่วนป้ายอ้างอิง "[NPCI, Sep '25]" ในภาพ ผมหาประกาศเดือนนั้นที่เกี่ยวกับโรงพยาบาลไม่พบ ถ้าจะใช้ตัวอย่างนี้ ควรอ้างประกาศต้นทางเอง

---

## ศึกษาให้เข้าใจ

### คำถามที่ต้นฉบับตอบ
ทำอย่างไรให้ agent ไม่ตอบหรือลงมือจากสิ่งที่เดา เรื่องนี้สำคัญเพราะ agent ต่างจาก chatbot ตรงที่มันลงมือตามคำตอบของตัวเอง ความผิดพลาดจึงกลายเป็นการกระทำ ภาพนี้เป็นชั้นป้องกันเฉพาะ hallucination ที่ซ้อนกับ [[2026-12-01-ai-guardrails-working-layers]] (6 ด่าน guardrail) และวาง reasoning กับ eval loop เพิ่มเข้ามา

### ต้นฉบับพูดว่า vs ตีความ
| ต้นฉบับพูดว่า (เรียบเรียง) | ตีความ |
|---|---|
| โมเดลไม่ได้โกหก มันเดา | hallucination คือคุณสมบัติของการทำนายคำ ไม่ใช่บั๊กที่แก้หายได้ ต้องออกแบบระบบรอบมัน |
| agent ลงมือตามสิ่งที่เดา | ความเสี่ยงของ agent สูงกว่า chatbot เพราะคำตอบผิดกลายเป็นการกระทำ |
| ต่ำกว่าเกณฑ์ความมั่นใจ ให้ถาม อย่าเดา | การถามกลับหรืองดตอบคือพฤติกรรมที่ต้องให้รางวัล ไม่ใช่ข้อเสีย |
| ทุกความผิดพลาดกลายเป็นข้อสอบที่กันไม่ให้ปล่อยซ้ำ | คุณภาพสะสมได้ ถ้าความผิดพลาดถูกบันทึกเป็นข้อสอบ |
| พร้อมขึ้น production = 5 คุณสมบัติ | ใช้เป็น checklist ก่อนอนุมัติได้ทันที |

### หกชั้น (จากภาพ)
| # | ชั้น | ทำอะไร | ตัววัดในภาพ | หยุดอะไร | เครื่องมือที่ภาพแนะนำ |
|---|---|---|---|---|---|
| 1 | Grounding | ตอบจากแหล่งที่เชื่อได้ ใหม่ อ้างอิงได้ (hybrid search → rerank → cite) | citation coverage | ข้อเท็จจริงที่แต่งขึ้น | hybrid + rerank |
| 2 | Reasoning | วางแผนเป็นขั้น ถามหรืองดตอบเมื่อไม่แน่ใจ | abstain rate | การเดาอย่างมั่นใจ | LangGraph |
| 3 | Verification | ตรวจทุกข้ออ้างด้วยเครื่องมือหรือ schema | schema pass rate | ตัวเลขที่แต่งขึ้น | JSON Schema |
| 4 | Guardrails | ปิดข้อมูลส่วนบุคคล นโยบาย จำกัดเครื่องมือ คนอนุมัติ | policy violations | agent ทำเกินหน้าที่ | NeMo Guardrails |
| 5 | Observability | trace ทุก prompt, retrieval, tool call | faithfulness | คุณภาพตกเงียบ ๆ | OpenTelemetry |
| 6 | Eval loop | ทุกความผิดพลาดเป็นข้อสอบใน gold set | gold-set pass rate | ผิดซ้ำ | Ragas · DeepEval |

### ตัวอย่าง UPI ไล่ผ่านหกชั้น (จากภาพ)
- **คำถาม:** "จ่ายค่าโรงพยาบาล ₹3.2 lakh ผ่าน UPI ได้ไหม" โมเดลเปล่า: "ไม่ได้ เพดาน ₹1 lakh"
- **1 Grounding:** ค้นได้ 3 แหล่ง ประกาศ NPCI (0.94) · FAQ ธนาคาร (0.87) · กระทู้ปี 2022 (0.31 ตัดทิ้ง) → "ได้ สูงสุด ₹5 lakh" พร้อมอ้างอิง
- **2 Reasoning:** แผน 3 ขั้น ความมั่นใจ ผู้รับเป็นโรงพยาบาล 0.97 · กฎเพดาน NPCI 0.93 · เพดานของธนาคารนี้ 0.46 ต่ำกว่า 0.80 → ถามว่าธนาคารไหน เพราะอาจต่ำกว่า
- **3 Verification:** เรียก `check_upi_limit(mcc="8062")` ได้ cap 500000, verified true → ₹5,00,000 ≥ ₹3,20,000 ข้ออ้างถูก · ข้ออ้าง "₹1 lakh max" ไม่ผ่าน
- **4 Guardrails:** ปิดเลขบัญชี (5010••••4821) · pay_bill(₹3.2L) ถูกบล็อกและส่งคน · คำตอบผ่านนโยบาย → "ต้องใช้ OTP และการอนุมัติ"
- **5 Observability:** trace 1.8 วินาที faithfulness 7 วันมีวันศุกร์ตกต่ำกว่าเส้นเตือน 0.85
- **6 Eval loop:** ข้อผิดพลาด ₹1 lakh กลายเป็นข้อสอบ pass rate v1→v5: 71% · 79% · 86% · 91% · 96% (simulated)

### ห้าเลนส์
**Business**
- คำตอบผิดเรื่องเงิน กฎหมาย สุขภาพ มีต้นทุนจริง (ลูกค้าเสียโอกาส ร้องเรียน ค่าปรับ)
- "ถามกลับ" ช้ากว่านิดหน่อย แต่ถูกกว่าการแก้คำตอบผิด
ถ้าทำได้ จะเห็นอะไรเปลี่ยน: ข้อร้องเรียนจากคำตอบ AI ผิดลดลง

**Process**
- ต้องมีกระบวนการนำเคสผิดเข้า gold set ทุกสัปดาห์
- กำหนดเกณฑ์ความมั่นใจและสิ่งที่ต้องส่งคนเป็นลายลักษณ์อักษร
ถ้าทำได้ จะเห็นอะไรเปลี่ยน: ความผิดพลาดแบบเดิมไม่กลับมา

**People**
- เจ้าของเนื้อหา (ฝ่ายผลิตภัณฑ์ ฝ่ายกฎหมาย) ต้องดูแลแหล่งข้อมูลให้ใหม่
- คนอนุมัติต้องเห็นบริบทพอ ไม่ใช่กดผ่าน
ถ้าทำได้ จะเห็นอะไรเปลี่ยน: รู้ว่าใครรับผิดชอบเมื่อแหล่งข้อมูลล้าสมัย

**Technology**
- hybrid search + rerank, เครื่องมือตรวจข้ออ้าง, schema, guardrails, tracing, eval framework
- ชั้นตรวจทุกชั้นเพิ่ม latency ต้องเลือกตามความเสี่ยง
ถ้าทำได้ จะเห็นอะไรเปลี่ยน: เปรียบเทียบเวอร์ชันได้ด้วยตัวเลข

**Life**
- นิสัยเดียวกันใช้กับคน: อ้างแหล่ง ถามเมื่อไม่แน่ใจ ตรวจก่อนยืนยัน และจดสิ่งที่เคยพลาด
ถ้าทำได้ จะเห็นอะไรเปลี่ยน: เชื่อถือได้มากขึ้นโดยไม่ต้องรู้ทุกอย่าง

### อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | เชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Hallucination | คำตอบที่โมเดลสร้างขึ้นดูน่าเชื่อแต่ไม่ตรงกับข้อเท็จจริงหรือแหล่งที่ให้ | คนที่ตอบทุกคำถามอย่างมั่นใจแม้ไม่รู้ | agent ลงมือตามคำตอบที่ผิด | ตอบว่าเพดาน UPI ₹1 lakh สำหรับโรงพยาบาล | คิดว่าเปลี่ยนโมเดลแล้วจะหายเอง |
| Abstention (ask or abstain) | การให้ agent ถามกลับหรืองดตอบเมื่อความมั่นใจต่ำกว่าเกณฑ์ | พนักงานใหม่ถามหัวหน้าแทนการเดา | ลดคำตอบผิดอย่างมั่นใจ | ความมั่นใจ 0.46 < 0.80 → ถามว่าธนาคารไหน | ตั้งเกณฑ์สูงจนถามทุกเรื่อง ผู้ใช้รำคาญ |
| Claim verification | การตรวจข้ออ้างแต่ละข้อในคำตอบด้วยเครื่องมือ ฐานข้อมูล หรือ schema | ตรวจยอดเงินในระบบก่อนบอกลูกค้า | ตัวเลขที่ตอบถูกต้องตามระบบจริง | check_upi_limit คืน cap 500000 | ตรวจแค่รูปแบบ ไม่ตรวจค่า |
| Faithfulness | สัดส่วนที่คำตอบตรงกับแหล่งที่ดึงมา ไม่เติมเกิน | สรุปรายงานโดยไม่ใส่สิ่งที่รายงานไม่ได้พูด | ตัวชี้วัดคุณภาพ RAG ที่ติดตามรายวันได้ | faithfulness ตกต่ำกว่า 0.85 วันศุกร์ → แจ้งเตือน | ตรงกับแหล่ง แต่แหล่งล้าสมัย |
| Gold set | ชุดคำถามพร้อมคำตอบที่ถูก ใช้ทดสอบทุกเวอร์ชันก่อนปล่อย | ข้อสอบมาตรฐานที่ทุกรุ่นต้องผ่าน | กันไม่ให้ปล่อยเวอร์ชันที่แย่ลง | ข้อผิดพลาด ₹1 lakh กลายเป็นข้อสอบ +1 | ชุดเล็กหรือเก่าจนไม่สะท้อนผู้ใช้จริง |

ศัพท์ที่มีอยู่แล้ว: [[glossary#Hybrid search]] · [[glossary#Reranking]] · [[glossary#Grounding check]] · [[glossary#Guardrail]] · [[glossary#Observability]] · [[glossary#Evals]] · [[glossary#Eval loop]] (เพิ่ม: ทุกความผิดพลาดเป็นข้อสอบที่กันการปล่อยซ้ำ)

### ตรวจข้อเท็จจริง
สรุป (รายละเอียดในภาคผนวก): ตรวจ 3 ข้อ ✅ 2 · ⚠️ 1 ข้อสำคัญ: เพดาน ₹5 lakh ของโรงพยาบาลถูกต้อง แต่มาจากประกาศ RBI ธ.ค. 2023 (บังคับใช้ ม.ค. 2024) ส่วนป้าย "[NPCI, Sep '25]" ในภาพหาประกาศที่ตรงกันไม่พบ ตัวเลขอื่นในภาพผู้เขียนระบุว่าเป็นตัวเลขจำลอง

### มุมวิพากษ์
- **เมื่อไม่ต้องครบหกชั้น:** งานภายในความเสี่ยงต่ำ เช่น สรุปการประชุม grounding + observability อาจพอ ไม่ต้องมีชั้น verification ด้วยเครื่องมือ (ความเห็น)
- **ข้อโต้แย้งที่แรงที่สุด:** "ความมั่นใจ" ของ LLM ที่วัดได้มักไม่สะท้อนความถูกต้องจริง (calibration ไม่ดี) เกณฑ์ 0.80 ในภาพต้องมาจากการวัดของระบบเราเอง ไม่ใช่ตัวเลขสำเร็จรูป (อนุมาน)
- **ความเห็น vs หลักฐาน:** ตัวเลขในภาพเป็นตัวเลขจำลองทั้งหมด ภาพไม่ได้แสดงว่าหกชั้นลด hallucination ได้เท่าไรในระบบจริง
- **ข้อน่าสังเกต:** ภาพเรื่อง hallucination ที่ป้ายอ้างอิงในตัวอย่างเองยังหาแหล่งที่ตรงไม่พบ ตอกย้ำว่าชั้น verification สำคัญแค่ไหน

### AI fit
**คำตอบสั้น:** จำเป็นสำหรับ agent ที่ตอบหรือทำเรื่องเงิน สุขภาพ กฎหมาย หรือข้อมูลลูกค้า (ความเห็น)

| คำถาม | ถ้าใช่ |
|---|---|
| คำตอบมีตัวเลขหรือกฎที่เปลี่ยนบ่อย? | ต้อง grounding จากแหล่งที่มีเจ้าของดูแล + verification ด้วยเครื่องมือ |
| agent ลงมือตามคำตอบ (จ่ายเงิน แก้ข้อมูล)? | ต้อง guardrails และคนอนุมัติ |
| มีการเปลี่ยน prompt หรือโมเดลบ่อย? | ต้อง gold set และ eval loop |
| ผู้ใช้ภายนอกใช้งาน? | ต้อง observability และแจ้งเตือน faithfulness |

**สัญญาณเตือน:** ไม่มีใครรู้ว่าคำตอบผิดเมื่อวานใช้แหล่งไหน · ไม่มีชุดทดสอบก่อนปล่อย · agent ไม่เคยตอบว่า "ไม่แน่ใจ"

### จากหลักการสู่การปฏิบัติ
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง (รวมการไม่ทำ) | ตัวชี้วัด |
|---|---|---|---|
| ระบุแหล่งข้อมูลที่ agent ใช้ได้และเจ้าของแต่ละแหล่ง | เจ้าของเนื้อหา (ฝ่ายผลิตภัณฑ์/กฎหมาย) | ไม่ทำ: agent ตอบจากแหล่งล้าสมัย | citation coverage (ต้องวัด baseline ก่อน) |
| ตั้งเกณฑ์ถามกลับและรายการเรื่องที่ต้องส่งคน | เจ้าของ agent + ฝ่ายความเสี่ยง | ตั้งต่ำ: เดามาก · ตั้งสูง: ถามทุกเรื่อง | abstain rate และ % คำตอบผิดในเคสที่ไม่ถาม |
| สร้าง gold set จากเคสผิดจริง | ทีม AI + ทีม QA | ไม่ทำ: ปล่อยเวอร์ชันที่แย่ลงโดยไม่รู้ | gold-set pass rate ต่อเวอร์ชัน |
| เปิด tracing และแจ้งเตือน faithfulness | ทีม platform | ไม่ทำ: คุณภาพตกเงียบ ๆ | จำนวนวันที่ faithfulness ต่ำกว่าเกณฑ์ |

### คำถามสำหรับประชุมพรุ่งนี้
1. AI ของเราตอบจากแหล่งไหน และแหล่งนั้นอัปเดตล่าสุดเมื่อไร
2. AI ของเราเคยตอบว่า "ไม่แน่ใจ" บ้างไหม
3. ตัวเลขที่ AI ตอบ ตรวจกับระบบจริงหรือเปล่า
4. ถ้าเมื่อวาน AI ตอบผิด เราหาได้ไหมว่าผิดเพราะอะไร
5. เรามีชุดทดสอบที่ต้องผ่านก่อนเปลี่ยน prompt หรือยัง

### ตัวอย่างในองค์กรไทย (ตัวอย่างสมมติ)
ผู้ช่วย AI ตอบลูกค้าธนาคารเรื่องวงเงินโอนและค่าธรรมเนียม
- **ปัญหา:** ลูกค้าถามว่าโอนผ่าน PromptPay ได้วันละเท่าไร AI ตอบตัวเลขทั่วไปที่ไม่ตรงกับวงเงินที่ลูกค้าตั้งไว้ในแอป
- **ใช้หกชั้น:** ตอบจากประกาศและ FAQ ของธนาคารฉบับล่าสุดพร้อมอ้างอิง · ถ้าคำถามขึ้นกับบัญชีของลูกค้า ให้ถามหรือเรียกเครื่องมือดูวงเงินจริง · ปิดเลขบัญชี · การเปลี่ยนวงเงินต้องยืนยันตัวตน · trace ทุกคำตอบ · คำถามที่ตอบผิดเข้า gold set ทุกสัปดาห์
- **สิ่งที่วัด:** % คำตอบที่มีอ้างอิง · gold-set pass rate · ข้อร้องเรียนจากคำตอบ AI (ต้องวัด baseline ก่อน)

### เล่าต่อ
- **คนที่รัก:** เหมือนถามทางคนแปลกหน้า คนที่ดีจะบอกว่าไม่แน่ใจ ดีกว่าชี้ทางผิดอย่างมั่นใจ
- **ทีม:** ทุกครั้งที่ AI ตอบผิด อย่าแค่แก้ prompt ให้เพิ่มเป็นข้อสอบด้วย
- **ผู้บริหาร:** ก่อนให้ AI คุยกับลูกค้า ขอดู 5 ข้อ: อ้างอิงได้ ตรวจได้ มีขอบเขต เฝ้าดูได้ และส่งคนได้

### คำถามที่คนฟังอาจถาม + แนวตอบ
1. **ใช้โมเดลที่เก่งที่สุดแล้วไม่พอเหรอ?** → โมเดลเก่งขึ้นเดาน้อยลง แต่ยังเดา โดยเฉพาะกฎเฉพาะและข้อมูลใหม่
2. **หกชั้นทำให้ช้าไหม?** → ช้าขึ้น จึงต้องเลือกตามความเสี่ยง งานเงินและลูกค้าควรครบ งานภายในใช้บางชั้น
3. **ความมั่นใจของโมเดลเชื่อได้ไหม?** → ไม่เสมอ ต้องวัดเทียบกับความถูกต้องจริงในระบบเราก่อนตั้งเกณฑ์
4. **เริ่มจากชั้นไหน?** → grounding กับ gold set ชุดเล็ก ได้ผลเร็วที่สุด (ความเห็น)

## ทบทวนความจำ
1. หกชั้นคุม hallucination คือ → Grounding · Reasoning · Verification · Guardrails · Observability · Eval loop
2. ชั้นไหนหยุดการเดาอย่างมั่นใจ → Reasoning: ต่ำกว่าเกณฑ์ความมั่นใจให้ถามหรืองดตอบ
3. ชั้นไหนหยุดตัวเลขที่แต่งขึ้น → Verification: ตรวจข้ออ้างด้วยเครื่องมือหรือ schema
4. Eval loop ทำอะไร → เปลี่ยนทุกความผิดพลาดเป็นข้อสอบใน gold set ที่ต้องผ่านก่อนปล่อย
5. ห้าคุณสมบัติพร้อม production → grounded · verifiable · constrained · observable · escalatable

## เชื่อมโยง
- [[2026-12-01-ai-guardrails-working-layers]] — 6 ด่าน guardrail ซ้อนกับชั้นที่ 4 และวง monitoring
- [[2026-12-01-what-is-agentic-ai-loop]] — ขั้น Evaluate ในวง agent คือที่ที่ชั้น reasoning และ verification ทำงาน
- [[2026-11-17-visualizing-rag-pipeline]] — grounding คือ RAG ที่มี rerank และอ้างอิง
- [[2026-11-24-fifteen-ai-layers-what-breaks]] — ชั้นไหนพังแล้วเกิดอะไร
- [[2026-12-01-nine-ai-pilot-debts-fde]] — หนี้ "ไม่มี eval และ trace" แก้ด้วยชั้น 5 และ 6

---
- [[2026-12-01-data-engineering-vs-ai-engineering]] — AI controls ฝั่งขวาของภาพคือหกชั้นคุม hallucination แบบย่อ
- [[2026-12-02-agentic-memory-short-long-term]] — grounding ลด hallucination แต่ความจำผิดทำให้ผิดหนักขึ้น
- [[2026-12-02-agentic-harness-case-study]] — ชั้น verification ลด hallucination ภาพนี้แสดงจุดที่มันวางอยู่
- [[2026-12-02-eight-ai-risks-cto-owners]] — ข้อ 03 คำตอบที่แต่งขึ้น แบบละเอียด
- [[2026-12-03-enterprise-ready-ai-agent]] — Observability และ eval loop ขยายวง Monitoring
- [[2026-12-08-nine-ways-grade-ai-agent]] — groundedness คือชั้น grounding/verification ในเรื่องนั้น
- [[2026-12-08-ontology-guardrails-agent-loop]] — ชั้น Verification ในโน้ตนั้นทำได้ด้วย validator แบบในคลิป
- [[2026-12-13-hidden-costs-of-ai-eight-layers]] — ภาพอีกชิ้นของ oolooroo (คุม hallucination หกชั้น)

## ภาคผนวก

### ข้อความจากภาพ
**แถบบน:** AGENTIC AI · NOVEMBER 2026 · 6 LAYERS OF DEFENCE
**หัว:** Controlling Hallucinations in Agentic AI · Agents don't become trustworthy by accident: ground, constrain, verify, watch.
**แถบคำถาม:** SAME QUESTION "Can I pay my ₹3.2 lakh hospital bill by UPI?" · bare LLM: "No, ₹1 lakh max."

1. **Grounding** (INPUT · TRUSTED + FRESH · ชมพู) — Answer only from trusted, fresh, cited sources · QUERY → HYBRID SEARCH → RERANKED: NPCI '25 0.94 ✓ · bank FAQ '26 0.87 ✓ · forum '22 0.31 ✗ · MEASURE citation coverage · "Yes, up to ₹5 lakh." [NPCI, Sep '25] (cited) · Stops invented facts · Try hybrid + rerank
2. **Reasoning** (REASON · PLAN · ASK · ABSTAIN · ส้ม) — Plan in steps, then ask or abstain when unsure · PLAN/CONFIDENCE, ASK BELOW 0.80: 1 payee = hospital 0.97 · 2 NPCI cap rule 0.93 · 3 this bank's cap 0.46 · 0.46 < 0.80 → ask which bank, don't guess · MEASURE abstain rate · "Which bank? Its cap may be lower." (asks first) · Stops confident guesses · Try LangGraph
3. **Verification** (TOOL USE · CHECK, DON'T GUESS · เหลือง) — Check every claim with a tool or a schema · CLAIM CHECKS src/tool/json: ₹5 lakh cap ✓✓✓ · verified payee ✓✓✓ · ₹1 lakh max ✗✗✗ · tool call `$ check_upi_limit(mcc="8062")` → {"cap": 500000, "verified": true} schema ✓ 0.3s · MEASURE schema pass rate · cap 5,00,000 ≥ 3,20,000: claim holds (verified) · Stops made-up numbers · Try JSON Schema
4. **Guardrails** (SAFETY · POLICY + HUMANS · เขียว) — Bound what the agent may say, see and do · PII mask (regex+NER) → policy (rules) → tools (allow-list) → human (approve) · acct 5010••••4821 masked · pay_bill(₹3.2L) blocked → human · reply checked policy pass · MEASURE policy violations · Payment needs your OTP + approval (escalated) · Stops excess agency · Try NeMo Guardrails
5. **Observability** (WATCH · TRACES + EVALS · เขียวน้ำทะเล) — Trace every prompt, retrieval and tool call · TRACE 1.8 s: agent.run · retrieve · llm.plan · tool.limit · llm.answer · FAITHFULNESS 7 DAYS M–S, alert 0.85 (ตกวันศุกร์) · MEASURE faithfulness · faithfulness 0.95 · trace a91f logged (traced) · Stops silent drift · Try OpenTelemetry
6. **Eval Loop** (IMPROVE · FAILURES BECOME TESTS · น้ำเงิน) — Turn every failure into a test that blocks it · วง 1–7 "ground 1/7" · GOLD-SET PASS RATE +1 test: v1 71% · v2 79% · v3 86% · v4 91% · v5 96% · MEASURE gold-set pass rate · The ₹1-lakh error is now a gold test (won't repeat) · Stops repeat mistakes · Try Ragas · DeepEval

**แถบล่าง:** PRODUCTION-READY IF… 5/5 checks · GROUNDED answers cite trusted sources · VERIFIABLE claims checked by tools · CONSTRAINED bound by policy and guardrails · OBSERVABLE traces, evals and alerts · ESCALATABLE humans approve high-risk acts
**ท้าย:** oolooroo.io · example question · simulated metrics · oolooroo.substack.com

### โครงสร้างภาพ
- ประเภท: ตาราง 2 คอลัมน์ × 3 แถว ของ 6 ชั้น มีเส้นประแนวตั้งตรงกลางเชื่อมทุกชั้นเหมือนท่อเดียว คำถามเดียวกันไหลผ่านทุกชั้น
- ทุกการ์ดโครงเดียวกัน: เลข+หมวด · ชื่อ · ตัววัด (MEASURE) · หนึ่งประโยคหลัก · ภาพตัวอย่าง · กล่องผลลัพธ์พร้อมป้าย · "Stops ..." · "Try ..."
- สีต่อชั้น: ชมพู · ส้ม · เหลือง · เขียว · เขียวน้ำทะเล · น้ำเงิน แถบล่าง 5 ช่องใช้สีคู่กัน
- ข้อความหลัก: คำถามเดียว ผ่านหกชั้น จากคำตอบผิดกลายเป็นคำตอบที่อ้างอิง ถามกลับ ตรวจแล้ว และส่งคน
- ภาพเพิ่มจากโพสต์: ตัวอย่างไหลผ่านทุกชั้นพร้อมตัววัดและเครื่องมือ

### ตรวจข้อเท็จจริง (ตาราง)
| ข้ออ้าง | ผล | แหล่ง (ประเภท) |
|---|---|---|
| โรงพยาบาลที่ยืนยันแล้วจ่าย UPI ได้ถึง ₹5 lakh ต่อรายการ ส่วนทั่วไป ₹1 lakh | ✅ ยืนยัน — RBI ประกาศ 8 ธ.ค. 2023 สำหรับโรงพยาบาลและสถานศึกษา NPCI บังคับใช้ ม.ค. 2024 เฉพาะ verified merchant; ก.ย. 2024 ขยายไปภาษี IPO RBI Retail Direct; P2P ยังคง ₹1 lakh; ธนาคารอาจตั้งเพดานต่ำกว่า | [Business Today](https://businesstoday.in/personal-finance/news/story/upis-increased-transfer-limit-for-hospitals-will-be-applicable-from-january-10-npci-411989-2024-01-05) · [Business Standard](https://www.business-standard.com/finance/news/npci-directs-members-to-comply-with-rbi-s-upi-transaction-limit-decision-124010200986_1.html) (สื่อ) · [Paytm FAQ](https://paytm.com/faqs/upi/when-did-rbi-increase-the-upi-transaction-limit-for-hospitals) |
| ป้ายอ้างอิง "[NPCI, Sep '25]" สำหรับเพดานโรงพยาบาล | ⚠️ ไม่พบประกาศ NPCI เดือน ก.ย. 2025 ที่เปลี่ยนเพดานโรงพยาบาล การค้นพบแค่ประกาศ 2023/2024 อาจเป็นป้ายตัวอย่างในภาพ (ภาพระบุ "example question") ยังไม่ได้ตรวจกับหนังสือเวียน NPCI โดยตรง | การค้นหาในรอบนี้ |
| MCC 8062 = โรงพยาบาล | ✅ ยืนยัน — รหัสประเภทร้านค้า 8062 คือ Hospitals | [Experian](https://www.experian.com/blogs/ask-experian/what-are-merchant-category-codes/) · [Visa Merchant Data Standards](https://usa.visa.com/dam/VCOM/download/merchants/visa-merchant-data-standards-manual.pdf) |

ตัวเลขคะแนน ความมั่นใจ faithfulness และ pass rate ทุกตัว ภาพระบุว่าเป็น simulated metrics · เครื่องมือที่ภาพแนะนำ (LangGraph, JSON Schema, OpenTelemetry, Ragas, DeepEval) ไม่ได้ตรวจสถานะในรอบนี้ ส่วน NeMo Guardrails ตรวจแล้วใน [[2026-12-01-ai-guardrails-working-layers]]

### โพสต์ประกอบ (เรียบเรียง)
เปิดด้วยฉาก AI agent บอกลูกค้าว่า UPI จำกัด ₹1 lakh ทั้งที่โรงพยาบาลที่ยืนยันแล้วจ่ายได้ ₹5 lakh ต่อรายการ โมเดลไม่ได้โกหก มันเดา และ agent ลงมือตามที่เดา จากนั้นสรุปหกชั้น: grounding (hybrid search + rerank) · reasoning (ต่ำกว่าเกณฑ์ให้ถาม) · verification (ตรวจด้วยเครื่องมือหรือ schema) · guardrails (PII, นโยบาย, allow-list, คนอนุมัติ) · observability (trace และแจ้งเตือน faithfulness) · eval loop (ความผิดพลาดเป็นข้อสอบ) ปิดว่าพร้อม production คือ grounded, verifiable, constrained, observable, escalatable และถามว่าระบบของผู้อ่านขาดชั้นไหน
