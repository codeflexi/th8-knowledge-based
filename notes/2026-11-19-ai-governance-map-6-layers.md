---
title: AI governance map 6 ชั้น — PDF นโยบายไม่ใช่ governance ต้องมี control ที่ทำงานทุกวัน
source: infographic "AI Governance Map: 6 Layers Enterprises Need" + โพสต์ LinkedIn จาก QuantumEdgeX LLC (บริษัทที่ปรึกษา ชวนติดตามเพจ)
source_date: unknown
captured: 2026-11-19
type: infographic
tags: [#AI-governance, #GenAI, #guardrails, #audit-trail, #compliance]
related: [[2026-11-18-six-layers-ai-governance]], [[2026-11-18-ai-agent-operating-foundation]], [[2026-11-17-enterprise-ai-data-leak-points]], [[2026-11-17-ai-replayability]], [[2026-11-18-ai-governance-architecture-discipline]], [[2026-11-17-eaga-constitutional-governance-architecture]], [[2026-11-20-enterprise-ai-gateway-architecture]], [[2026-11-20-enterprise-agentops-security-observability-governance]], [[2026-11-23-ai-red-teaming-quick-guide]], [[2026-12-02-ai-governance-risk-assurance-compliance-audit]], [[2026-12-02-ai-governance-policy-to-implementation-decision-architecture]], [[2026-12-13-defense-in-depth-autonomous-agents]]
---

# AI governance map 6 ชั้น — PDF นโยบายไม่ใช่ governance ต้องมี control ที่ทำงานทุกวัน

**Infographic:** [ai-governance-map-6-layers.html](../assets/ai-governance-map-6-layers.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

**Replica:** [ai-governance-map-6-layers-replica.html](../assets/ai-governance-map-6-layers-replica.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

<!-- ═══ ชั้น 1: สรุปหน้าเดียว ═══ -->
## สรุปหน้าเดียว
**แก่นในประโยคเดียว:** AI governance สำหรับ GenAI ต้องเป็นระบบที่ทำงานทุกวัน 6 ชั้นที่ปิดช่องโหว่ให้กัน ชั้นบนกำหนดกติกา (กฎหมายและมาตรฐานที่ใช้กับแต่ละ use case) ชั้นกลางคือ control (คัดกรอง prompt สิทธิ์ของคนและ agent ปกป้องข้อมูล) ชั้นล่างคือหลักฐาน (log ที่แก้ไม่ได้ ประเมินความเสี่ยง เฝ้าดู และโจมตีทดสอบ)
**ภาพเปรียบ:** ระบบความปลอดภัยของธนาคารสาขา กฎของ ธปท. คือชั้นกติกา เครื่องตรวจโลหะที่ประตูคือ guardrail บัตรพนักงานและกุญแจห้องมั่นคงคือสิทธิ์ ตู้เซฟแยกตามลูกค้าคือการปกป้องข้อมูล กล้องวงจรปิดที่ลบไม่ได้คือ audit trail และการซ้อมปล้นคือ red team คู่มือความปลอดภัยเล่มหนาอย่างเดียวไม่ทำให้สาขาปลอดภัย
**จำ 3 ข้อ**
1. **แมป use case ก่อนเลือกกรอบ** — EU AI Act, NIST AI RMF, ISO/IEC 42001, OECD, GDPR (ไทย: PDPA) ใช้ไม่เท่ากันในแต่ละ use case
2. **กรองทั้งขาเข้าและขาออก + ให้ agent มีตัวตนของตัวเอง** — ขาเข้ากัน injection และ jailbreak ขาออกกัน toxicity, ข้อมูลส่วนบุคคล และคำตอบที่ไม่มีหลักฐาน · agent ห้ามยืมล็อกอินของคน
3. **หลักฐานต้องแก้ไม่ได้ และต้องทดสอบก่อนคนอื่น** — log ทุก prompt, เวอร์ชันโมเดล, การอนุมัติ · ประเมินความเสี่ยง เฝ้า drift มี kill switch และ red team
**คำช่วยจำ:** "กติกา · กรอง · สิทธิ์ · ซ่อน · จด · ทดสอบ"
**ภาพรวมเป็นขั้นตอน:** Rules & Standards → Prompt Guardrails → Human & Agent Access → Data Protection → Traceability & Audit → Risk Control & Testing
**Think on Your Feet (60–90 วินาที)** — โครง: Problem → Cause → Solution
> หลายองค์กรตอบเรื่อง AI governance ด้วย PDF นโยบายหนึ่งฉบับ แล้วปล่อยให้พนักงานใช้ chatbot กับเอกสารลูกค้า… ปัญหาคือ PDF ไม่ได้กันใครแปะคำสั่งลับในไฟล์ ไม่ได้กันคำตอบที่หลุดเลขบัตรประชาชน และไม่ได้บอกว่าเมื่อเดือนก่อน AI ตอบอะไรไป… เหมือนสาขาธนาคารที่มีคู่มือความปลอดภัยแต่ไม่มีเครื่องตรวจที่ประตูและไม่มีกล้อง… ทางแก้คือทำ 6 ชั้นที่ทำงานทุกวัน แมปกฎกับ use case กรอง prompt ทั้งเข้าและออก ให้ agent มีตัวตนเอง ปิดบังข้อมูลก่อนส่งออก เก็บ log ที่แก้ไม่ได้ และให้ทีมโจมตีทดสอบก่อนเปิดใช้… ถ้าพรุ่งนี้ regulator ขอดูว่า chatbot ของคุณตอบลูกค้ารายหนึ่งว่าอะไรเมื่อเดือนที่แล้ว คุณหาได้ภายในกี่ชั่วโมง
**ทำพรุ่งนี้ได้เลย:** เลือก GenAI use case หนึ่งตัวที่ใช้กับลูกค้า แล้วเช็ก 6 ข้อว่ามีหรือยัง: กรอบที่ใช้ · guardrail เข้า/ออก · agent มี identity แยก · mask ข้อมูล · log ที่แก้ไม่ได้ · ผลทดสอบ red team
**⚠️ ข้อควรระวัง:** GDPR ในภาพใช้กับข้อมูลคนใน EU องค์กรไทยต้องยึด PDPA · กฎ high-risk ของ EU AI Act มีข้อตกลงเลื่อนไป ธ.ค. 2027 / ส.ค. 2028 · โพสต์จากบริษัทที่ปรึกษาที่ขายบริการนี้

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## ต้นฉบับพูดว่า vs ตีความ
**ตอบคำถาม:** องค์กรต้องมี control อะไรบ้างให้ GenAI ปลอดภัย เป็นส่วนตัว และพร้อมตรวจสอบ · **ทำไมตอนนี้:** GenAI และ agent ถูกใช้กับข้อมูลจริงแล้ว และกฎหมายหลายประเทศเริ่มบังคับ
| ต้นฉบับพูดว่า | เราตีความว่า |
|---|---|
| PDF นโยบายไม่ใช่ AI governance | governance วัดจาก control ที่ทำงานจริง ไม่ใช่เอกสาร |
| แมป use case ก่อน แล้วค่อยเลือกกรอบ | กรอบคนละตัวใช้กับคนละ use case (high-risk vs ใช้ภายใน) |
| คัดกรองทั้งสองฝั่ง ขาออกก็หลุดข้อมูลส่วนบุคคลได้ | output guardrail สำคัญเท่า input |
| อย่าให้ agent ยืมล็อกอินของคน | ไม่งั้นแยกไม่ออกว่าใครทำ และตรวจย้อนไม่ได้ |
| ข้อมูลที่ส่งไป API ภายนอกยังเป็นความรับผิดชอบของเรา | ผู้ให้บริการโมเดลไม่ได้รับผิดแทน |
| ถ้าใครก็แก้ log ได้ มันไม่ใช่หลักฐาน | ต้อง tamper-proof (เช่น append-only, hash chain) |
| เก็บ kill switch และ human in the loop สำหรับ use case เสี่ยงสูง | กำกับตามระดับความเสี่ยง |
| ชั้นบนตั้งกติกา ชั้นล่างพิสูจน์ว่าทำตาม | สองครึ่ง: rules vs evidence |

## หลักการสำคัญ
1. **use case ก่อน กรอบทีหลัง** — กำหนดระดับความเสี่ยงต่อ use case
2. **ป้องกันสองทาง** — ขาเข้าและขาออกของโมเดล
3. **ทุก actor มีตัวตน** — คน (SSO, MFA, role) และ agent (scoped keys, tool limits)
4. **ข้อมูลอยู่ในเขตของมัน** — label, mask, retention, residency, tenant isolation
5. **หลักฐานแก้ไม่ได้** — prompt/response, model version, data lineage, sign-off
6. **ทดสอบแบบผู้โจมตี** — assess, watch, attack

## เฟรมเวิร์ก
| ชั้น | ทำอะไร (ภาพ) | ในภาพมี | ตัวอย่างจากโพสต์ |
|---|---|---|---|
| 01 Rules & Standards | แมปทุก use case กับกรอบที่ใช้ | EU AI Act · NIST AI RMF · ISO/IEC 42001 · OECD AI Principles · GDPR | แมป use case ก่อน แล้วค่อยเลือกกรอบ |
| 02 Prompt Guardrails | คัดกรองสิ่งที่เข้าและออกจากโมเดล | In: injection, jailbreak, topics · Out: toxicity, grounding, PII | คำสั่งลับในไฟล์ที่แปะมาถูกกรองทิ้ง |
| 03 Human & Agent Access | ให้สิทธิ์เท่าที่งานต้องใช้ | People: SSO, MFA, role-based · Agents: scoped keys, tool limits | อย่าให้ agent ยืมล็อกอินของคน |
| 04 Data Protection | จำแนก ปิดบัง และเก็บข้อมูลอ่อนไหวไว้ในเขต | Labels, masking, retention · Residency, tenant isolation (Tenant A / B) | mask ชื่อลูกค้าก่อนเอา chat log ไปปรับโมเดล |
| 05 Traceability & Audit | บันทึกทุก prompt การเปลี่ยนโมเดล และการตัดสินใจ | Prompt & response log · Model version change · Data lineage · Sign-off record → Tamper-proof trail | ถ้าใครก็แก้ log ได้ ก็ไม่ใช่หลักฐาน |
| 06 Risk Control & Testing | จัดระดับความเสี่ยง เฝ้าโมเดล โจมตีก่อนคนอื่น | Assess: risk tiering, bias checks, impact review · Watch: drift alerts, human in loop, kill switch · Attack: red-teaming, third-party audit, incident response | red team ยิง jailbreak ใส่ chatbot ก่อนเปิดตัว |

**เทียบกับ "AI governance 6 ชั้น" ที่ถอดไว้ก่อน ([[2026-11-18-six-layers-ai-governance]])**
| ชุดก่อน (ระดับองค์กร) | ชุดนี้ (ระดับ GenAI control) |
|---|---|
| AI Inventory | — (ไม่มี ต้องรู้ use case ก่อนแมปกรอบ) |
| Data Foundation | Data Protection (เน้นความเป็นส่วนตัว ไม่ใช่คุณภาพ) |
| Data Security & Access | Human & Agent Access + Data Protection |
| Model Assurance | Risk Control & Testing |
| Human Oversight | อยู่ใน Watch (human in loop, kill switch) |
| Compliance & Audit | Rules & Standards + Traceability & Audit |
| — | **Prompt Guardrails** (ชุดก่อนไม่มี) |
สองชุดเสริมกัน: ชุดก่อนบอกว่าองค์กรต้องมีอะไร ชุดนี้บอกว่าระบบ GenAI ต้องมี control อะไร

## วิเคราะห์ 5 มุม
- **Business:** ลดความเสี่ยงข้อมูลรั่วและค่าปรับ ทำให้ขยาย GenAI ไปงานลูกค้าได้
- **Process:** ทุก use case ใหม่ผ่านการแมปกรอบ จัดระดับความเสี่ยง และ red team ก่อนเปิด
- **People:** ต้องมีเจ้าของ use case และทีม red team (ภายในหรือภายนอก)
- **Technology:** AI gateway ที่มี guardrail, IAM สำหรับ agent, DLP/masking, log แบบ append-only, monitoring
- **Life:** ลูกค้ามั่นใจว่าข้อมูลไม่หลุดผ่าน chatbot
**ถ้าทำได้ จะเห็นอะไรเปลี่ยน:** ตอบ auditor ได้ภายในชั่วโมง ว่า AI ตอบอะไร ใช้โมเดลเวอร์ชันไหน ใครอนุมัติ

## อภิธานศัพท์
**คำใหม่**
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Prompt guardrail | ตัวกรองข้อความเข้าและออกจาก LLM: injection, jailbreak, หัวข้อต้องห้าม, toxicity, PII, grounding | เครื่องตรวจโลหะทั้งขาเข้าและขาออกของสาขา | กันข้อมูลรั่วและคำตอบเสียหาย | บล็อกคำสั่งที่ซ่อนในไฟล์ PDF | กรองแค่ขาเข้า |
| Prompt injection | คำสั่งแฝงในข้อมูลที่ทำให้โมเดลทำสิ่งที่ผู้ใช้ไม่ได้สั่ง | จดหมายที่ซ่อนคำสั่งให้พนักงานโอนเงิน | ทำให้ agent ทำผิดโดยไม่รู้ตัว | ข้อความขาวบนพื้นขาวในเอกสาร | คิดว่ากรองด้วยคำต้องห้ามพอ |
| Grounding check | ตรวจว่าคำตอบอ้างอิงจากแหล่งที่ให้จริง | ถามว่า "อ้างจากเอกสารหน้าไหน" | ลดคำตอบมั่ว | คำตอบที่ไม่มีใน knowledge base ถูกติดธง | เชื่อว่า RAG ไม่มั่ว |
| Tenant isolation | แยกข้อมูลของลูกค้าหรือหน่วยงานแต่ละรายไม่ให้ปนกัน | ตู้เซฟแยกตามลูกค้า | กันข้อมูลข้ามลูกค้า | vector DB แยก namespace ต่อ tenant | ใช้ index เดียวแล้วกรองด้วย metadata |
| Tamper-proof audit trail | log ที่เพิ่มได้อย่างเดียว แก้หรือลบไม่ได้ ตรวจได้ว่าถูกแก้หรือไม่ | กล้องวงจรปิดที่ลบไม่ได้ | เป็นหลักฐานต่อ regulator | append-only storage + hash chain | log อยู่ในที่ admin แก้ได้ |
| Kill switch | กลไกหยุดระบบ AI ทันทีเมื่อเกิดปัญหา | ปุ่มหยุดฉุกเฉินของเครื่องจักร | จำกัดความเสียหาย | ปิด chatbot และเปลี่ยนเป็นข้อความรอเจ้าหน้าที่ | มีแต่ไม่มีใครรู้ว่าใครกด |

**คำที่มีแล้ว**
- [[glossary#NIST AI RMF]] · [[glossary#Red teaming]] · [[glossary#Model drift]] · [[glossary#Least privilege (สำหรับ agent)]] · [[glossary#Agent identity]] · [[glossary#Human-in-the-loop / Approval gate]] · [[glossary#Excessive agency]] · [[glossary#Guardrail]] · [[glossary#Risk appetite / Risk tier]] · [[glossary#Decision traceability]]

## ต้องใช้ AI ร่วมด้วยไหม
**คำตอบสั้น:** ใช้ได้ในบางชั้น (ความเห็น) — guardrail หลายตัวเป็นโมเดลจำแนกเอง (เช่น ตรวจ toxicity, PII) AI ช่วย red team สร้าง prompt โจมตีและช่วยสรุป log แต่การจัดระดับความเสี่ยง การอนุมัติ และการกด kill switch ต้องเป็นคน
| ชั้น | AI ช่วยได้ไหม | หมายเหตุ |
|---|---|---|
| Guardrails | ได้ | classifier ต้องทดสอบความแม่นและ false positive |
| Data Protection | ได้ | ตรวจจับ PII เพื่อ mask |
| Red-teaming | ได้ | สร้าง jailbreak จำนวนมาก คนตรวจผล |
| Risk tiering / sign-off | ไม่ควร | เป็นการตัดสินใจของคน |

## มุมวิพากษ์
- **ไม่เหมาะเมื่อ:** องค์กรเล็กที่ใช้ GenAI สำเร็จรูปภายในเท่านั้น ทำครบ 6 ชั้นเกินจำเป็น เริ่มจาก inventory, ห้ามใส่ข้อมูลลูกค้า, และ log ก็พอ
- **ข้อโต้แย้งที่แรงที่สุด:** guardrail กันได้ไม่หมด prompt injection ยังไม่มีวิธีป้องกันสมบูรณ์ การจำกัดสิทธิ์ของ agent (ชั้น 3) จึงสำคัญกว่า
- **สิ่งที่ภาพไม่ได้พูด:** AI inventory (ต้องรู้ก่อนว่ามี use case อะไร), ผู้ให้บริการโมเดลภายนอก (third-party risk), ค่าใช้จ่าย, คุณภาพข้อมูล
- **ผลประโยชน์ทับซ้อน:** โพสต์จากบริษัทที่ปรึกษาที่ขายบริการนี้
- **บริบทไทย:** ภาพไม่มี PDPA และร่าง พ.ร.บ. AI ของไทย

## นำไปใช้
**คำถามสำหรับประชุมพรุ่งนี้**
1. GenAI use case ไหนใช้กับลูกค้าหรือข้อมูลส่วนบุคคล และใช้กรอบอะไรกำกับ
2. agent ของเราใช้บัญชีของใครเรียกระบบ
3. log ของ chatbot เก็บที่ไหน ใครแก้ได้ เก็บกี่วัน
4. ก่อนเปิดใช้ มีใครลองโจมตีระบบหรือยัง

**จากหลักการสู่การปฏิบัติ**
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง (รวมถ้าไม่ทำ) | ตัวชี้วัด |
|---|---|---|---|
| แมป GenAI use case กับกรอบ (PDPA, NIST, ISO 42001, EU AI Act ถ้ามีลูกค้า EU) และระดับความเสี่ยง | CAIO / Compliance | ถ้าไม่ทำ ไม่รู้ว่ากฎไหนใช้ | % use case ที่มีกรอบและระดับความเสี่ยง (ต้องวัด baseline ก่อน) |
| AI gateway ที่มี guardrail ขาเข้าและขาออก | ทีม platform + Security | ข้อมูลรั่ว คำตอบเสียหาย | % ทราฟฟิก GenAI ที่ผ่าน gateway |
| agent identity และ scoped keys | IAM | ตรวจย้อนไม่ได้ สิทธิ์เกิน | % agent ที่มี identity แยก |
| log แบบ append-only ครบ prompt/response/version/sign-off | ทีม platform + Audit | ตอบ regulator ไม่ได้ | เวลาที่ใช้ดึง log ของเคสหนึ่ง |
| red team ก่อนเปิดใช้งานเสี่ยงสูง + kill switch | Security | ถูกโจมตีหลังเปิด | % use case เสี่ยงสูงที่ผ่าน red team |

**ตัวอย่างในบริบทผู้ใช้ (สมมติ):** ประกันภัยไทยจะเปิด chatbot ตอบเรื่องเคลม ก่อนเปิดทีมแมปว่าใช้ PDPA และแนวทางของ คปภ. [ยังไม่ได้ตรวจ] จัดเป็นความเสี่ยงสูงเพราะเกี่ยวกับข้อมูลสุขภาพ ใส่ guardrail กรองเลขบัตรประชาชนในคำตอบ ให้ agent ใช้ service identity ที่อ่านสถานะเคลมได้อย่างเดียว เก็บ log แบบ append-only 1 ปี ให้ทีมภายนอก red team 2 สัปดาห์ และตั้งผู้มีสิทธิ์กด kill switch (ตัวเลขสมมติ)

## เล่าต่อ
- **คนในบ้าน:** เหมือนให้ลูกใช้มือถือ ต้องมีทั้งกติกา ตัวกรองเว็บ รหัสผ่านของลูกเอง ไม่ให้ใส่ข้อมูลบัตร ดูประวัติได้ และลองดูว่ามีช่องหลุดไหม
- **ทีมงาน:** ก่อนเปิด chatbot ใหม่ ต้องผ่าน 6 ข้อ ไม่ใช่แค่ผ่าน UAT
- **ผู้บริหาร:** นโยบาย AI ของเรามีแล้ว ต่อไปต้องมี control ที่ทำงานทุกวันและหลักฐานที่ตรวจได้

**คำถามที่คนฟังอาจถาม + แนวตอบ**
1. *guardrail ของผู้ให้บริการโมเดลพอไหม* — ไม่พอ ต้องมีของเราเพิ่มตามนโยบายและข้อมูลของเรา
2. *ต้องทำตาม EU AI Act ไหม* — ถ้ามีลูกค้าหรือระบบที่ใช้ใน EU ใช่ ถ้าไม่มี ใช้เป็นแนวทางได้ และติดตามกฎหมาย AI ของไทย
3. *ISO 42001 จำเป็นไหม* — ไม่บังคับ แต่ขอ certification ได้ ช่วยแสดงความน่าเชื่อถือกับลูกค้า
4. *เริ่มจากชั้นไหน* — ชั้น 3 และ 5 (สิทธิ์ของ agent กับ log) เพราะป้องกันความเสียหายใหญ่และเป็นหลักฐาน

## ทบทวนความจำ
1. 6 ชั้น → Rules & Standards · Prompt Guardrails · Human & Agent Access · Data Protection · Traceability & Audit · Risk Control & Testing
2. guardrail ขาเข้า/ขาออกกันอะไร → เข้า: injection, jailbreak, topics · ออก: toxicity, grounding, PII
3. ทำไมห้าม agent ยืมล็อกอินคน → เสียบันทึกว่าใครทำอะไร
4. Risk control 3 ส่วน → Assess · Watch · Attack
5. log แบบไหนถึงเป็นหลักฐาน → แก้ไม่ได้ (tamper-proof)

## เชื่อมโยง
- [[2026-12-01-ai-guardrails-working-layers]] — guardrail 6 ด่านแบบสายพาน: เข้า · นโยบาย · การกระทำ · ออก · ส่ง · เรียนรู้
- [[2026-11-18-six-layers-ai-governance]] — 6 ชั้นอีกชุดในระดับองค์กร (เทียบในเฟรมเวิร์ก)
- [[2026-11-18-ai-agent-operating-foundation]] — agent identity, ความสามารถ ≠ อำนาจ
- [[2026-11-17-enterprise-ai-data-leak-points]] — จุดที่ข้อมูลรั่วใน GenAI
- [[2026-11-17-ai-replayability]] — log ที่เล่นซ้ำการตัดสินใจได้
- [[2026-11-18-ai-governance-architecture-discipline]] — governance เป็นงานสถาปัตยกรรม
- [[2026-11-17-eaga-constitutional-governance-architecture]] — ด่านที่ agent ต้องผ่านพร้อมหลักฐาน
- [[2026-11-20-enterprise-ai-gateway-architecture]] — control 6 ชั้นที่ gateway เป็นจุดบังคับใช้
- [[2026-11-20-enterprise-agentops-security-observability-governance]] — governance ระดับองค์กร โน้ตนี้คือ governance ระดับ runtime ของ agent แต่ละตัว
- [[2026-11-23-ai-red-teaming-quick-guide]] — red teaming ในฐานะ control ประจำวัน
- [[2026-12-02-ai-governance-risk-assurance-compliance-audit]] — ชั้น assess/watch/attack คือส่วนของ assurance
- [[2026-12-02-ai-governance-policy-to-implementation-decision-architecture]] — governance เป็นชั้น และ assurance คือการพิสูจน์
- [[2026-12-13-defense-in-depth-autonomous-agents]] — AI governance map หกชั้นมุม GenAI control

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->
## ภาคผนวก
### ข้อความจากภาพ
**หัว:** AI Governance Map: 6 Layers Enterprises Need (คำว่า "6 Layers" สีแดง) · รอง: จากกฎระดับโลกถึงการทดสอบแบบ red team คือ control ที่ทำให้ GenAI ปลอดภัย เป็นส่วนตัว และพร้อมตรวจสอบ (เรียบเรียง) · โลโก้ QuantumEdgeX @quantumedgex-llc · ลายน้ำโลโก้กลางภาพ
#### 01 Rules and Standards (กล่องเหลือง ทั้งแถว)
Map every AI use case to the frameworks that apply · EU AI Act · NIST AI RMF · ISO/IEC 42001 · OECD AI Principles · GDPR
#### 02 Prompt Guardrails (เขียว)
คัดกรองสิ่งที่เข้าและออกจากโมเดล (เรียบเรียง) · แผนภาพ: ข้อความ → โล่ → ชิป → โล่ → ข้อความ · In: injection, jailbreak, topics · Out: toxicity, grounding, PII
#### 03 Human and Agent Access (เหลือง)
ให้คนและ agent มีสิทธิ์เท่าที่งานต้องใช้ (เรียบเรียง) · People: SSO, MFA, role-based · Agents: scoped keys, tool limits (ไอคอนกุญแจ, เครื่องมือ, กล่อง, ✕)
#### 04 Data Protection (เขียว)
จำแนก ปิดบัง และเก็บข้อมูลอ่อนไหวไว้ในเขตของมัน (เรียบเรียง) · ภาพเอกสารที่มีแถบปิด · Tenant A / Tenant B · Labels, masking, retention · Residency, tenant isolation
#### 05 Traceability and Audit (เหลือง)
บันทึกทุก prompt การเปลี่ยนโมเดล และการตัดสินใจ (เรียบเรียง) · Prompt and response log · Model version change · Data lineage · Sign-off record → Tamper-proof trail (ไอคอนแม่กุญแจ)
#### 06 Risk Control and Testing (เขียว ทั้งแถว)
จัดระดับความเสี่ยง เฝ้าดูโมเดล และโจมตีก่อนคนอื่น (เรียบเรียง) · Assess (กราฟแท่งเขียว เหลือง แดง): risk tiering, bias checks, impact review · Watch (หน้าปัดและสวิตช์): drift alerts, human in loop, kill switch · Attack (เป้า): red-teaming, third-party audit, incident response

**โครงสร้างภาพ:** กริด 6 กล่องสลับสีเหลือง/เขียวอ่อน ชั้น 01 และ 06 กว้างเต็มแถว ชั้น 02–05 เป็นคู่สองคอลัมน์ · อ่านบน → ล่าง จากกติกาสู่หลักฐาน · แต่ละกล่องมีภาพไอคอนเส้นเรียบง่ายสีเขียวเข้ม/ดำ
**สิ่งที่ภาพเพิ่มจากข้อความ:** รายการย่อยต่อชั้น (เช่น tenant isolation, data lineage, impact review, third-party audit) ส่วนโพสต์เพิ่มตัวอย่างและข้อเตือน (agent ห้ามยืมล็อกอิน, log ที่แก้ได้ไม่ใช่หลักฐาน)

### ตรวจข้อเท็จจริง
| ข้อความ | ผล | แหล่ง |
|---|---|---|
| ISO/IEC 42001 เป็นกรอบสำหรับ AI | ✅ ISO/IEC 42001:2023 ออกเมื่อ ธ.ค. 2023 เป็นมาตรฐานระบบบริหาร AI ตัวแรกที่ขอ certification ได้ (สมัครใจ) โครงสร้างแบบเดียวกับ ISO 27001 · ฉบับ EN 2026 ไม่มีความต่างทางเทคนิค | [DQS](https://www.dqsglobal.com/en/explore/dqs-knowledge-center/iso-42001-explained) · [ANAB](https://blog.ansi.org/anab/iso-iec-42001-ai-management-systems/?amp=1) · [BSI](https://knowledge.bsigroup.com/products/information-technology-artificial-intelligence-management-system) (ผลค้นหา) |
| OECD AI Principles | ✅ รับรองปี 2019 ปรับปรุง พ.ค. 2024 (เน้น GenAI ความเป็นส่วนตัว ทรัพย์สินทางปัญญา ความปลอดภัย) ไม่มีผลบังคับ | [OECD 2024](https://www.oecd.org/en/about/news/press-releases/2024/05/oecd-updates-ai-principles-to-stay-abreast-of-rapid-technological-developments.html) (ผลค้นหา) |
| NIST AI RMF | ✅ ใช้โดยสมัครใจ (ตรวจแล้วใน [[2026-11-18-six-layers-ai-governance]]) | [NIST](https://www.nist.gov/itl/ai-risk-management-framework) |
| EU AI Act | ⚠️ มีข้อตกลงเลื่อนกฎ high-risk (ดูใน [[2026-11-18-six-layers-ai-governance]] และ [[2026-11-18-ai-governance-architecture-discipline]]) | — |
| GDPR | ⚠️ บริบท: องค์กรไทยใช้ PDPA เป็นหลัก | (ความเห็น) |

### แหล่งที่มา
- ภาพและโพสต์ที่ผู้ใช้แปะมา (QuantumEdgeX LLC)
- ตรวจ ณ 19 พ.ย. 2569
