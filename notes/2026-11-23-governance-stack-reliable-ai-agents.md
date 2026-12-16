---
title: Governance stack ของ AI agent — คุมขาเข้า คุมขาออก และคุมตอนกำลังทำงาน
source: "The Governance Stack Behind Reliable AI Agents" (infographic, LuMay AI) และโพสต์ LinkedIn ที่โปรโมต LuMay AI (ผู้โพสต์ไม่ระบุในข้อความที่วางมา)
source_date: unknown
captured: 2026-11-23
type: infographic
tags: [#AI-governance, #AI-agent, #data-governance]
related: [[2026-11-23-ai-governance-vs-ai-security-agents]], [[2026-11-23-ai-red-teaming-quick-guide]], [[2026-11-18-ai-agent-operating-foundation]], [[2026-11-18-six-layers-ai-governance]], [[2026-11-23-ai-quality-engineering-lifecycle]], [[2026-11-23-nine-ai-concepts-before-buying]], [[2026-11-23-zero-trust-ai-agents-reference]], [[2026-11-23-ai-governance-target-operating-model]], [[2026-12-07-ai-first-architecture-five-layers]], [[2026-12-08-ai-security-eight-checkpoints]], [[2026-12-13-data-governance-evolves-into-ai-governance-lumay]]
---

# Governance stack ของ AI agent — คุมขาเข้า คุมขาออก และคุมตอนกำลังทำงาน

**Infographic (เวอร์ชันเก่า 2026-11-23):** [governance-stack-ai-agents.html](../assets/governance-stack-ai-agents.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

**Replica (เวอร์ชันเก่า สีต้นฉบับ):** [governance-stack-ai-agents-replica.html](../assets/governance-stack-ai-agents-replica.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

**Replica TH8 theme:** [2026-12-13-governance-stack-th8.html](../assets/2026-12-13-governance-stack-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-governance-stack-th8.html)

**Infographic:** [2026-12-13-governance-stack-infographic.html](../assets/2026-12-13-governance-stack-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-governance-stack-infographic.html)

<!-- ═══ ชั้น 1: สรุปหน้าเดียว ═══ -->
## สรุปหน้าเดียว
**แก่นในประโยคเดียว:** agent ที่ตอบถูกแต่ใช้ข้อมูลที่ไม่ได้รับอนุญาตก็ยังเป็นเหตุละเมิด องค์กรจึงต้องคุม 3 ช่วง: ข้อมูลขาเข้า (data governance), ผลลัพธ์ขาออก (AI governance) และระหว่างที่ agent กำลังทำงาน (runtime governance)

**ภาพเปรียบ:** ครัวร้านอาหารมีการคุม 3 จุด
- **ขาเข้า:** ตรวจวัตถุดิบที่รับเข้า ว่ามาจากไหน สด ไม่หมดอายุ
- **ขาออก:** ชิมและตรวจจานก่อนเสิร์ฟ ว่าไม่มีของที่ลูกค้าแพ้
- **ระหว่างทำ:** หัวหน้าเชฟยืนคุมหน้าเตาตลอดเวลา จานไหนผิดก็สั่งหยุดและทำใหม่ได้ทันที

agent ต้องมีครบทั้งสามจุด ไม่ใช่มีแค่การตรวจก่อนเปิดร้าน

**จำ 3 ข้อ**
1. **ขาเข้า:** ข้อมูลต้องแม่นยำ ปลอดภัย ตามรอยได้ และผ่านการรับรอง (ดิบ → ตรวจแล้ว → เชื่อถือได้ → เข้าถึงได้ → รับรองแล้ว) ข้อมูลแย่ไม่ได้ดีขึ้นเพราะผ่าน LLM
2. **ขาออก:** ทุกผลลัพธ์ต้องผ่านการตรวจนโยบาย ให้คะแนนความมั่นใจ มีคำอธิบาย แล้วจึงตัดสินว่าจะทำต่อ ปฏิเสธ หรือย้อนกลับ และต้องบันทึกไว้ทั้งหมด
3. **ระหว่างทำงาน:** การผ่านทุกการทดสอบไม่ได้แปลว่าจะทำตัวดีใน production ต้องมีกลไกเหล่านี้ทำงานขณะ agent กำลังรัน:
   - ตรวจนโยบาย
   - จัดการข้อยกเว้น
   - ส่งให้คนตัดสิน (escalation)
   - ย้อนกลับ (rollback)

**5 control ที่ภาพเสนอ:**
1. ท่อข้อมูลที่เชื่อถือได้
2. สิทธิ์น้อยที่สุด
3. guardrail ของโมเดล
4. คนอนุมัติงานผลกระทบสูง
5. เฝ้าระวังต่อเนื่อง

**คำช่วยจำ:** "เข้าสะอาด · ออกมีเหตุผล · รันมีเบรก"

**ภาพรวมเป็นขั้นตอน:** แหล่งข้อมูล → ตรวจคุณภาพและสิทธิ์ → agent (policy, runtime, guardrail) → ตรวจนโยบายของผลลัพธ์ → ทำ / ปฏิเสธ / ย้อนกลับ → audit log → ปรับปรุง

**Think on Your Feet (60–90 วินาที)** — โครง: Problem → Cause → Solution
> ลองนึกภาพ agent ที่ตอบคำถามลูกค้าได้ถูกต้องทุกคำ แต่ไปดึงข้อมูลจากแฟ้มที่มันไม่ควรเห็น คำตอบถูก แต่นี่คือเหตุละเมิดครับ
>
> ที่เกิดแบบนี้เพราะหลายทีมวัดแค่ความแม่นของคำตอบ ไม่ได้ถามว่าคำตอบมาจากข้อมูลอะไร และได้รับอนุญาตไหม
>
> ทางแก้คือคุม 3 ช่วง ขาเข้าต้องรู้ว่าข้อมูลมาจากไหนและใครมีสิทธิ์ ขาออกต้องตรวจนโยบายและบันทึกเหตุผล และระหว่างที่ agent ทำงานต้องมีเบรก คือส่งให้คนตัดสินหรือย้อนกลับได้ทันที
>
> ถ้าพรุ่งนี้ agent ของคุณตัดสินใจเรื่องที่ไม่ได้รับอนุญาต ทีมคุณอธิบายได้ไหมครับว่าเกิดอะไร ทำไม และจะกันไม่ให้เกิดอีกอย่างไร

**ทำพรุ่งนี้ได้เลย:** เลือก agent หนึ่งตัว แล้วลองตอบ 3 ข้อ:
1. ข้อมูลที่มันอ่านมีป้ายระดับความเชื่อถือไหม
2. ผลลัพธ์ผ่านการตรวจนโยบายนอกโมเดลไหม
3. ถ้ามันทำพลาดขณะรัน ใครกดหยุดได้ และย้อนกลับได้อย่างไร

**⚠️ ข้อควรระวัง**
- นี่คือโพสต์โฆษณาของ LuMay AI ให้รับแนวคิดไว้ แต่อย่าถือว่าเป็นมาตรฐาน
- "confidence score" ที่ LLM ให้ตัวเองมักไม่สะท้อนความถูกต้องจริง ถ้าจะใช้ตัดสินว่าทำต่อหรือไม่ ต้องวัด calibration ก่อน (ความเห็น)

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## ต้นฉบับพูดว่า vs ตีความ
**ตอบคำถาม:** agent ที่องค์กรไว้ใจได้ต้องมี governance อะไรบ้าง และวางไว้ตรงไหน
**ทำไมตอนนี้:** ทีมส่วนใหญ่ยังวัดความแม่นและความเร็ว แต่ agent เริ่มเข้าถึงข้อมูลและลงมือจริงแล้ว

| ต้นฉบับพูดว่า | เราตีความว่า |
|---|---|
| คำตอบที่ถูกแต่สร้างจากข้อมูลที่ไม่ได้รับอนุญาต ยังถือว่าล้มเหลว | ตัวชี้วัดคุณภาพต้องรวม "ใช้ข้อมูลที่มีสิทธิ์" ไม่ใช่วัดแค่ความแม่น |
| data governance คุมขาเข้า ส่วน AI governance คุมขาออก | เป็นมุมมองแบบท่อน้ำ ช่วยให้แบ่งเจ้าของงานได้ง่าย |
| ตรงกลางมี shared control คือ data privacy และความเสี่ยงจากบุคคลที่สาม | ผู้ให้บริการโมเดลและ API ภายนอกเป็นทั้งขาเข้าและขาออก จึงต้องคุมร่วมกัน (อนุมาน) |
| สถาปัตยกรรม 5 ชั้น: policy → runtime → AI governance → data governance → infrastructure | ชั้น runtime คือสิ่งที่ภาพบอกว่าคนมักลืม |
| agent ผ่านการทดสอบแล้วก็ยังทำตัวผิดปกติใน production ได้ | การทดสอบก่อนปล่อย (red teaming) กับการคุมตอนรันต้องมีทั้งคู่ |
| คำสั่งใน prompt ให้ "ทำตามกฎ" ไม่ใช่ security boundary | ตรงกับ OWASP ที่ระบุว่า system prompt ไม่ควรใช้เป็น security control |
| governance เป็นส่วนหนึ่งของสถาปัตยกรรม agent ไม่ใช่ checklist หลัง deploy | (โพสต์ใช้ประโยคนี้นำไปสู่การขายผลิตภัณฑ์) |

## หลักการสำคัญ
1. **วัดที่วิธีได้คำตอบ ไม่ใช่แค่คำตอบ:** ต้องถามว่าข้อมูลมาจากไหน ได้รับอนุญาตไหม และทำตามนโยบายไหม
2. **ข้อมูลมีระดับความเชื่อถือ:** agent ควรอ่านได้เฉพาะชั้นที่รับรองแล้ว สำหรับงานที่มีผลกระทบ
3. **ทุกผลลัพธ์มีทางออก 3 ทาง:** ทำต่อ ปฏิเสธ หรือย้อนกลับ ต้องออกแบบทั้งสามทางตั้งแต่แรก
4. **คนตัดสินงานผลกระทบสูง:** การจ่ายเงิน การเปลี่ยนสัญญา การแตะเอกสารลับ และคำมั่นต่อลูกค้า
5. **หลักฐาน ไม่ใช่การเดา:** ต้องบันทึกว่า agent เข้าถึงอะไร ใช้เครื่องมือไหน ตัดสินใจอะไร และเพราะอะไร

## เฟรมเวิร์ก
**ซีกบน: สองฝั่งกับแกนกลาง**

| | Data governance: คุมขาเข้า | แกนกลาง | AI governance: คุมขาออก |
|---|---|---|---|
| เป้าหมาย | ขาเข้าแม่นยำ ปลอดภัย ตามรอยได้ ถูกกำกับ | Shared controls · Data privacy &amp; third-party risk | ขาออกอธิบายได้ ตรวจสอบได้ เป็นไปตามข้อกำหนด และมีคนรับผิด |
| สิ่งที่ดู | ความแม่นยำและคุณภาพ · การเข้าถึงที่ปลอดภัย · lineage · การทำตามนโยบายและมาตรฐาน | | ความโปร่งใสและการอธิบาย · ความเป็นธรรม อคติ และความปลอดภัย · การรับผิดและการตรวจสอบ · การทำตามนโยบาย |
| ลำดับ | Raw → Validated → Trusted → Accessible → Certified data | | Audit log · Policy check · Confidence score · Explanation · Execute or reject / rollback (ตามลำดับในภาพ) |
| กันอะไร | ข้อมูลคุณภาพต่ำหรือไม่ได้รับอนุญาตเข้าสู่ระบบ | | การตัดสินใจที่มองไม่เห็น อคติ และ automation ที่ไม่มีใครคุม |

**ซีกกลาง: 5 ชั้นของสถาปัตยกรรม**
```
Input side (data sources, ingestion, quality checks, metadata & lineage, access, policies)
   → [ Policy & standard layer       นโยบาย มาตรฐานกำกับ ระดับความเสี่ยงที่รับได้
     Runtime governance layer       บังคับใช้แบบ real-time · escalation · audit · คุมการกระทำ
     AI governance layer            guardrail · fairness · explainability · safety
     Data governance layer          คุณภาพ · lineage · จัดชั้นความลับ · การเข้าถึง
     Infrastructure & security      identity · network · encryption · secrets · compliance ]
   → Output side (model output, explanation, confidence, policy & safety check, reject/rollback, audit, feedback)
```

**ซีกล่าง: 5 control**

| Control | ในภาพ | ในโพสต์ |
|---|---|---|
| Trusted data pipelines | lineage, เจ้าของ, lifecycle จากต้นทางถึงจุดใช้ | ข้อมูลแย่ไม่กลายเป็นของน่าเชื่อเพราะ LLM ประมวลผล |
| Access controls | least privilege ตามนโยบายธุรกิจและข้อกำหนด | คำตอบถูกจากข้อมูลที่ไม่มีสิทธิ์ ก็ยังล้มเหลว |
| Model guardrails | ความโปร่งใส ลดอคติ กรองบริบท คุมการตัดสินใจทุกขั้น | prompt ไม่ใช่ security boundary |
| Human escalation | human-in-the-loop สำหรับงานผลกระทบสูง ข้อมูลอ่อนไหว หรือกรณียกเว้น | จ่ายเงิน เปลี่ยนสัญญา เอกสารลับ คำมั่นต่อลูกค้า |
| Continuous monitoring | ดูพฤติกรรมขาเข้าและผลลัพธ์ขาออกแบบ real-time | หลักฐานแทนการเดา |

## มองผ่าน 5 เลนส์
**Business**
- ความเสี่ยงใหญ่ไม่ได้อยู่ที่ "ตอบผิด" แต่อยู่ที่ "ตอบถูกจากที่ที่ไม่ควร"
- ตัวชี้วัด agent ต้องมีด้านการกำกับดูแลด้วย

ถ้าทำได้ จะเห็นว่าผู้บริหารกล้าขยาย agent ไปงานที่มีมูลค่าสูงขึ้น

**Process**
- กำหนดชั้นของข้อมูลที่ agent อ่านได้
- กำหนดเพดานงานที่ต้องให้คนอนุมัติ
- กำหนดขั้นตอนย้อนกลับ

ถ้าทำได้ จะเห็นว่าเหตุผิดปกติถูกหยุดได้ภายในไม่กี่นาที

**People**
- data governance (CDO, data owner) กับ AI governance (Risk, AI lead) ต้องมีจุดเชื่อมกันที่ privacy และ third-party risk

ถ้าทำได้ จะเห็นว่าไม่มีช่องว่างระหว่าง "ข้อมูลของใคร" กับ "AI ของใคร"

**Technology**
- ใส่ป้ายความเชื่อถือ (certified) ใน catalog
- ตรวจสิทธิ์ตามผู้ขอ ตอนดึงข้อมูล (permission-aware retrieval)
- ทำ policy check นอกโมเดล
- เก็บ trace ครบ

ถ้าทำได้ จะเห็นว่าตอบคำถาม audit ได้จาก log ไม่ต้องสัมภาษณ์คน

**Life**
- ตัดสินใจจากข้อมูลที่รู้ที่มาเท่านั้น

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Runtime governance | การบังคับใช้นโยบายขณะ agent กำลังทำงาน ได้แก่ ตรวจนโยบาย จัดการข้อยกเว้น ส่งให้คนตัดสิน และย้อนกลับ | หัวหน้าเชฟยืนคุมหน้าเตาตลอดเวลา | จับปัญหาที่การทดสอบก่อนปล่อยมองไม่เห็น | agent จะโอนเงินเกินเพดาน ระบบหยุดแล้วส่งให้คนอนุมัติ | มีแต่ dashboard ย้อนหลัง ไม่มีอะไรหยุดได้ทันที |
| Excessive agency | ความเสี่ยงที่ agent มีฟังก์ชัน สิทธิ์ หรืออิสระมากเกินจำเป็น (OWASP LLM06:2025) | ให้กุญแจทุกห้องกับคนที่มาซ่อมแค่ก๊อกน้ำ | ความเสียหายลามไปทุกระบบที่ agent แตะได้ | agent ตอบอีเมลแต่มีสิทธิ์ลบอีเมลด้วย | ให้ agent ใช้ service account กลางที่สิทธิ์กว้าง |
| Third-party AI risk | ความเสี่ยงจากผู้ให้บริการโมเดล API หรือเครื่องมือภายนอกที่ agent ใช้ | จ้างร้านข้างนอกทำอาหารบางจานให้ร้านเรา | ข้อมูลออกนอกองค์กร และพฤติกรรมเปลี่ยนตามผู้ขาย | ผู้ให้บริการเปลี่ยนรุ่นโมเดลใต้ชื่อเดิม | ประเมินผู้ขายครั้งเดียวตอนเซ็นสัญญา |
| Confidence calibration | ความสอดคล้องระหว่างคะแนนความมั่นใจกับความถูกต้องจริง | หมอดูที่บอกว่ามั่นใจ 90% ต้องทายถูก 9 ใน 10 ครั้ง | ทำให้ใช้คะแนนตัดสินได้ว่าจะส่งให้คนตรวจไหม | ตั้งกฎให้คนตรวจทุกเคสที่คะแนนต่ำกว่า 0.8 (ตัวอย่าง) | เชื่อคะแนนที่ LLM ประเมินตัวเองโดยไม่วัดเทียบกับผลจริง |

**คำที่มีอยู่แล้ว:**
- [[glossary#Certified dataset]]: ขั้นสุดท้ายของบันไดข้อมูลขาเข้า
- [[glossary#Data catalog / Lineage]]
- [[glossary#Human-in-the-loop / Approval gate]]: control ที่ 4
- [[glossary#Kill switch]]: ส่วนหนึ่งของ runtime governance
- [[glossary#Confidence-based routing]]: ใช้คะแนนความมั่นใจส่งงาน
- [[glossary#Least privilege (สำหรับ agent)]]
- [[glossary#Guardrail]]
- [[glossary#Permission-aware retrieval]]: วิธีทำ "access controls that actually work" กับ RAG
- [[glossary#Saga / Compensating transaction]]: วิธีทำ rollback ข้ามระบบ

## ต้องใช้ AI ร่วมด้วยไหม
**คำตอบสั้น:** ช่วยได้บางส่วน (ความเห็น)

| ใช้ AI ช่วยได้ | ไม่ควรให้ AI ทำเอง |
|---|---|
| จัดชั้นความลับของข้อมูลและติดป้าย metadata | ตัดสินว่าใครมีสิทธิ์เข้าถึงอะไร |
| ตรวจผลลัพธ์หาข้อมูลอ่อนไหวหรือข้อความที่ไม่มีหลักฐาน (ใช้เป็นชั้นเสริม) | เป็น policy check ชั้นเดียว |
| สรุป trace และหาความผิดปกติ | อนุมัติงานผลกระทบสูง |

## มุมวิพากษ์
- **เป็นโฆษณา:**
  - โพสต์ปิดด้วยลิงก์จองเดโมของ LuMay AI ส่วนเนื้อหาเป็นหลักการทั่วไปที่ตรงกับ OWASP และโน้ตก่อนหน้า ไม่มีอะไรเฉพาะผลิตภัณฑ์
  - ภาพไม่มีหลักฐานว่าใครใช้แล้วได้ผลอย่างไร
- **ลำดับขาออกในภาพไม่ใช่ลำดับทำงานจริง:** ภาพเรียง audit log ไว้บนสุด ทั้งที่ลำดับที่สมเหตุสมผลคือ ตรวจนโยบาย → ให้คะแนน → อธิบาย → ทำ / ปฏิเสธ / ย้อนกลับ → บันทึก (อนุมาน)
- **การแบ่ง "ขาเข้า = data, ขาออก = AI" ง่ายเกินไปสำหรับ agent:**
  - agent อ่านข้อมูลระหว่างทำงานหลายรอบ (tool call, RAG) ขาเข้าจึงไม่ได้เกิดแค่ตอนต้นท่อ
  - prompt injection เข้ามาทางข้อมูลขาเข้าได้ แต่ภาพไม่ได้พูดถึง ([[2026-11-23-ai-red-teaming-quick-guide]])
- **ไม่ได้บอกว่าใครเป็นเจ้าของแต่ละชั้น:** ต่างจากภาพ governance vs security ที่ระบุทีมชัดเจน ([[2026-11-23-ai-governance-vs-ai-security-agents]])
- **"Certified data" ต้องมีเกณฑ์และคนรับรอง:** ถ้าไม่มี บันได 5 ขั้นจะเป็นแค่ป้ายชื่อ
- **บริบทไทย:**
  - data privacy ต้องผูกกับ PDPA ทั้งวัตถุประสงค์การใช้ข้อมูลและการส่งข้อมูลไปผู้ให้บริการโมเดลต่างประเทศ
  - ภาพไม่ได้พูดถึงเรื่องนี้ (ความเห็น)

## นำไปใช้
**คำถามสำหรับประชุมพรุ่งนี้**
1. agent ของเราอ่านข้อมูลชั้นไหนได้บ้าง ชั้นนั้นมีคนรับรองไหม
2. ถ้า agent ให้คำตอบถูกจากข้อมูลที่ไม่มีสิทธิ์ เราจะรู้ได้อย่างไร
3. งานไหนบ้างที่ต้องให้คนอนุมัติ และเพดานอยู่ตรงไหน
4. ถ้าต้องย้อนกลับสิ่งที่ agent ทำเมื่อวาน ทำได้ไหม
5. ผู้ให้บริการโมเดลของเราเปลี่ยนรุ่นแล้วเราจะรู้ได้อย่างไร

| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง (รวมการไม่ทำ) | ตัวชี้วัด (baseline) |
|---|---|---|---|
| กำหนดให้ agent อ่านได้เฉพาะชุดข้อมูลที่ certified สำหรับงานที่ตอบลูกค้า | CDO + data owner | ไม่ทำ: agent ตอบจากข้อมูลร่างหรือข้อมูลเก่า | % ชุดข้อมูลที่ agent ใช้ซึ่งมีป้าย certified (ต้องวัด baseline ก่อน) |
| ใช้ permission-aware retrieval ที่ตรวจสิทธิ์ตามผู้ขอ | Platform lead | ไม่ทำ: ลูกค้าเห็นข้อมูลของลูกค้าอื่น | จำนวนครั้งที่ระบบปฏิเสธเพราะสิทธิ์ไม่พอ ต่อ 1,000 คำขอ |
| ตั้ง policy check และเส้นทางปฏิเสธหรือย้อนกลับก่อนการกระทำทุกครั้ง | AI governance lead | เข้มเกินจนทุกงานถูกส่งให้คน · หลวมเกินจนงานผิดหลุดออกไป | % งานที่ถูกส่งให้คน และ % ที่คนกลับคำตัดสินของ agent |
| วัด calibration ของคะแนนความมั่นใจก่อนใช้ตัดสินว่าจะส่งให้คนหรือไม่ | Data science lead | ใช้คะแนนที่ไม่สะท้อนความจริง แล้วปล่อยงานผิดผ่าน | ความแม่นจริงของงานในแต่ละช่วงคะแนน |

**ตัวอย่างในบริบทไทย (สมมติ):** โรงพยาบาลเอกชนใช้ agent ตอบคำถามเรื่องสิทธิ์ประกันของคนไข้
- **ขาเข้า:** agent อ่านได้เฉพาะตารางความคุ้มครองที่ฝ่ายประกันรับรองแล้ว และเห็นประวัติเฉพาะของคนไข้ที่ล็อกอินอยู่
- **ขาออก:** ทุกคำตอบผ่านการตรวจว่าไม่มีข้อมูลการรักษาของคนอื่น และมีคำอธิบายว่าอ้างข้อไหนในกรมธรรม์
- **ส่งให้คนตัดสิน:** ถ้าคำถามเกี่ยวกับการปฏิเสธเคลมหรือวงเงินเกิน 50,000 บาท (ตัวอย่าง) ส่งให้เจ้าหน้าที่
- **บันทึก:** ทุกการเข้าถึงถูกเก็บไว้ให้ตรวจตาม PDPA

## เล่าต่อ
**ปรับตามคนฟัง**
- **คนใกล้ตัว:** ร้านอาหารต้องตรวจวัตถุดิบ ชิมก่อนเสิร์ฟ และมีหัวหน้าเชฟคุมหน้าเตา agent ก็ต้องมีครบสามอย่างแบบนั้น
- **ทีม:** ทุก agent ต้องตอบได้ว่าอ่านข้อมูลชั้นไหน ผลลัพธ์ผ่านการตรวจอะไร และหยุดหรือย้อนกลับอย่างไร
- **ผู้บริหาร:** คำตอบที่ถูกจากข้อมูลที่ไม่มีสิทธิ์ยังเป็นเหตุละเมิด เราต้องวัดทั้งความแม่นและการได้รับอนุญาต

**คำถามที่คนฟังอาจถาม**
- **ถาม (เข้าใจ):** runtime governance ต่างจากการทดสอบก่อนปล่อยยังไง → **ตอบ:** การทดสอบดูสิ่งที่เราคาดไว้ล่วงหน้า ส่วน runtime governance คุมสิ่งที่เกิดจริงตอนทำงาน คือหยุด ส่งให้คน หรือย้อนกลับได้ทันที ต้องมีทั้งสองอย่าง
- **ถาม (ท้าทาย):** มี data governance อยู่แล้ว ทำไมต้องมี AI governance อีก → **ตอบ:** data governance ดูแลว่าข้อมูลดีและใครเข้าถึงได้ แต่ไม่ได้ตรวจว่า agent เอาข้อมูลนั้นไปตัดสินใจหรือลงมืออะไร
- **ถาม (ท้าทาย):** ซื้อแพลตฟอร์มที่บอกว่ามี governance ครบแล้วพอไหม → **ตอบ:** แพลตฟอร์มให้เครื่องมือ แต่การกำหนดชั้นข้อมูล เพดานอนุมัติ และเจ้าของ ยังเป็นงานขององค์กรเอง
- **ถาม (เริ่มยังไง):** เริ่มจากตรงไหน → **ตอบ:** เลือก agent ที่ตอบลูกค้า กำหนดชุดข้อมูลที่มันอ่านได้ ใส่ policy check ก่อนส่งคำตอบ และเปิด log ทุกการเข้าถึง

## ทบทวนความจำ
1. ทำไมคำตอบถูกยังเป็นเหตุละเมิดได้ → เพราะสร้างจากข้อมูลที่ agent ไม่มีสิทธิ์เข้าถึง
2. data governance กับ AI governance คุมคนละช่วงอย่างไร → data คุมขาเข้า (แม่นยำ ปลอดภัย ตามรอยได้) · AI คุมขาออก (อธิบายได้ ตรวจได้ ตามนโยบาย รับผิดได้)
3. บันไดข้อมูลขาเข้า 5 ขั้น → Raw → Validated → Trusted → Accessible → Certified
4. 5 control ของ agent → trusted data pipelines · access controls · model guardrails · human escalation · continuous monitoring
5. ชั้นที่ภาพบอกว่าคนมักลืม → runtime governance: ตรวจนโยบาย จัดการข้อยกเว้น ส่งให้คนตัดสิน และย้อนกลับ ขณะ agent ทำงาน

## เชื่อมโยง
- [[2026-12-13-defense-in-depth-autonomous-agents]] — อัปเดต 2026-12-13: แปดชั้นป้องกันของ agent ขยาย runtime governance เป็น PE/PEP/sandbox/kill switch
- [[2026-11-23-ai-governance-vs-ai-security-agents]]: แบ่งตามคำถาม (ควรทำ / ถูกทำให้ทำ) ส่วนโน้ตนี้แบ่งตามทิศทาง (ขาเข้า / ขาออก / ตอนรัน) ใช้คู่กันได้
- [[2026-11-23-ai-red-teaming-quick-guide]]: การทดสอบก่อนปล่อย ซึ่งโน้ตนี้บอกว่าไม่พอถ้าไม่มี runtime governance
- [[2026-11-18-ai-agent-operating-foundation]]: สิทธิ์น้อยสุด ด่านนโยบาย คนอนุมัติ และร่องรอยการตัดสินใจ ตรงกับ 5 control
- [[2026-11-18-six-layers-ai-governance]]: ชั้นข้อมูลและการเข้าถึงในระดับองค์กร
- [[2026-11-23-ai-quality-engineering-lifecycle]] — agent ที่สั่ง CI และอ่าน log ได้ ต้องอยู่ใต้ governance เดียวกัน
- [[2026-11-23-nine-ai-concepts-before-buying]] — guardrails และสิทธิ์ของ agent ในกรอบกำกับดูแล
- [[2026-11-23-zero-trust-ai-agents-reference]] — สิทธิ์และ guardrail ของ agent ในกรอบกำกับดูแล
- [[2026-11-23-ai-governance-target-operating-model]] — governance stack ระดับ agent อยู่ใน Operating Layer ของ TOM
- [[2026-12-07-ai-first-architecture-five-layers]] — เติมสิ่งที่ภาพขาด คือคุมขาออกตอน agent ลงมือ (ภาพจาก LuMay AI เหมือนกัน)
- [[2026-12-08-ai-security-eight-checkpoints]] — คุมขาเข้า ขาออก และระหว่างทำงาน มุม governance
- [[2026-12-13-data-governance-evolves-into-ai-governance-lumay]] — governance stack ของ agent (ภาพ LuMay AI อีกชิ้น)

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->
## ภาคผนวก
### ข้อความจากภาพ
**แหล่งภาพ:** LuMay AI ("Everything AI. One Platform." · www.lumay.ai) มุมบนซ้ายและขวา
**หัวเรื่อง:** The Governance Stack · Behind Reliable AI Agents

**แผงซ้าย Data Governance (น้ำเงิน) — Controls the inputs:** ขาเข้าต้องแม่นยำ ปลอดภัย ตามรอยได้ และถูกกำกับอย่างเหมาะสม (เรียบเรียง)
- **4 แถว:**
  - Data accuracy and quality
  - Secure access and usage
  - Data lineage and traceability
  - Policy & standards compliance
- **บันได:** Raw Data → Validated Data → Trusted Data → Accessible Data → Certified Data
- **ท้าย:** ปกป้ององค์กรจากข้อมูลคุณภาพต่ำหรือข้อมูลที่ไม่ได้รับอนุญาตเข้าสู่ระบบ (เรียบเรียง)

**แกนกลาง (ทรงกระบอก):**
- บนสีทอง: Shared Controls
- ล่างสีม่วง: Data Privacy & Third-Party Risk
- มีลูกศรเชื่อมไปทั้งสองแผง

**แผงขวา AI Governance (ม่วง) — Controls the output:** ขาออกต้องอธิบายได้ ตรวจสอบได้ เป็นไปตามข้อกำหนด และมีคนรับผิด (เรียบเรียง)
- **4 แถว:**
  - Explainability and transparency
  - Fairness, bias and safety
  - Accountability and audibility (ภาพสะกดแบบนี้)
  - Compliance and policy alignment
- **ลำดับ:** Audit Log · Policy Check · Confidence Score · Explanation · Execute or Reject / Rollback
- **ท้าย:** ปกป้ององค์กรจากการตัดสินใจที่มองไม่เห็น อคติ และ automation ที่ไม่มีใครคุม (เรียบเรียง)

**The Governance Stack Architecture**
- **Input Side — Data Governance (ส้ม):**
  - Data Sources
  - Ingestion & Integration
  - Data Quality Checks
  - Metadata & Lineage
  - Access & Permissions
  - Policies & Standards
- **กลาง 5 ชั้น:**
  1. Policy & Standard Layer: นโยบายองค์กร มาตรฐานกำกับ ระดับความเสี่ยงที่รับได้
  2. Runtime Governance Layer: บังคับใช้แบบ real-time, escalation, audit, คุมการกระทำ
  3. AI Governance Layer: guardrail, fairness, explainability, safety
  4. Data Governance Layer: คุณภาพ, lineage, จัดชั้น, การเข้าถึง
  5. Infrastructure & Security Layer: identity, network, encryption, secrets, compliance
- **Output Side — AI Governance (เขียวน้ำทะเล):**
  - Model Output
  - Explanation & Rationale
  - Confidence & Scores
  - Policy & Safety Check
  - Rejection / Rollback
  - Audit Logs & Reports
  - Feedback & Improvement

**The 5 Governance Controls Every AI Agents Needs (ภาพเขียนแบบนี้):**
1. Trusted Data Pipelines: lineage, เจ้าของ และ lifecycle จากต้นทางถึงจุดใช้
2. Access Controls: least privilege ตามนโยบายธุรกิจและข้อกำหนด
3. Model Guardrails: ความโปร่งใส ลดอคติ กรองบริบท คุมการตัดสินใจทุกขั้น
4. Human Escalation: human-in-the-loop สำหรับงานผลกระทบสูง ข้อมูลอ่อนไหว หรือกรณียกเว้น
5. Continuous Monitoring: ดูพฤติกรรมขาเข้าและผลลัพธ์ขาออกแบบ real-time

**โครงสร้างภาพ:**
- **รูปแบบ:** 3 ชั้นซ้อนจากบนลงล่าง
  - บน: เปรียบเทียบซ้าย–ขวา มีแกนกลางร่วม
  - กลาง: ท่อ ขาเข้า → กอง 5 ชั้น → ขาออก
  - ล่าง: การ์ด 5 ใบ
- **การอ่าน:** แนวคิด → สถาปัตยกรรม → สิ่งที่ต้องทำ
- **สีบอกฝั่ง:** น้ำเงิน / ส้ม = ข้อมูล · ม่วง / เขียวน้ำทะเล = AI

**สิ่งที่ภาพเพิ่มจากข้อความ:**
- บันไดข้อมูล 5 ขั้น
- ลำดับขาออก
- กอง 5 ชั้น
- แกนกลาง privacy และ third-party

ส่วนโพสต์เพิ่มตัวอย่างงานที่ต้องให้คนอนุมัติ และย้ำเรื่อง runtime governance

### ตรวจข้อเท็จจริง
| ข้อความ | ผล | แหล่ง |
|---|---|---|
| prompt ที่สั่งให้ "ทำตามกฎ" ไม่ใช่ security boundary | ✅ OWASP LLM07:2025 ระบุว่า system prompt ไม่ควรใช้เป็น security control | [OWASP LLM07:2025](https://genai.owasp.org/llmrisk/llm072025-system-prompt-leakage/) (primary ตรวจในโน้ตก่อนหน้าวันนี้) |
| agent ไม่ควรมีสิทธิ์เกินงาน | ✅ OWASP LLM06:2025 Excessive Agency ระบุสาเหตุ 3 อย่าง (ฟังก์ชัน สิทธิ์ อิสระเกิน) | [OWASP LLM06:2025](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/) (primary) |
| คนอนุมัติงานผลกระทบสูง | ✅ OWASP LLM06 แนะนำให้ใช้ human-in-the-loop อนุมัติการกระทำผลกระทบสูง ส่วน EU AI Act Art. 14 กำหนด human oversight สำหรับระบบ high-risk | [OWASP LLM06](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/) · [AI Act Art. 14](https://artificialintelligenceact.eu/article/14/) |
| LuMay AI เป็นบริษัททำ AI agent | ✅ เว็บไซต์ระบุ "The AI Agent Factory for Enterprise Automation" (LuMay Inc) จึงเป็นผู้ขาย | [lumay.ai](https://www.lumay.ai/) (primary) |
| บันได Raw → Certified และกอง 5 ชั้น | ไม่ใช่มาตรฐานสาธารณะ เป็นกรอบของผู้เขียนภาพ | — |

### แหล่งอ้างอิง
- โพสต์ LinkedIn และ infographic ของ LuMay AI (ข้อความที่ผู้ใช้วางมา วันที่ไม่ระบุ)
- OWASP GenAI: LLM06:2025 Excessive Agency · LLM07:2025 System Prompt Leakage
- EU AI Act Article 14 Human oversight
