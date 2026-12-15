---
title: AI governance vs AI security — สองคำถามที่ต่างกัน แต่มาบรรจบตอน agent ลงมือ
source: "AI Governance vs AI Security — Different mandates. Shared accountability. Continuous assurance." (infographic FIG. 01) และโพสต์ LinkedIn ของ George Karsas เรื่อง security และ governance ของ agentic AI
source_date: unknown
captured: 2026-11-23
type: infographic
tags: [#AI-governance, #AI-security, #AI-agent]
related: [[2026-11-18-ai-agent-operating-foundation]], [[2026-11-20-enterprise-agentops-security-observability-governance]], [[2026-11-18-six-layers-ai-governance]], [[2026-11-16-ai-agent-reference-architecture]], [[2026-11-23-cybersecurity-trends-2026-cheatsheet]], [[2026-11-23-zero-trust-ai-agents-reference]], [[2026-12-02-ai-governance-risk-assurance-compliance-audit]], [[2026-12-02-eight-ai-risks-cto-owners]], [[2026-12-02-ai-governance-policy-to-implementation-decision-architecture]], [[2026-12-03-ai-agent-security-control-map]], [[2026-12-08-ai-security-operating-flow]], [[2026-12-08-ai-ethics-responsible-ai-governance]], [[2026-12-09-agentic-ai-security-enterprise-map]]
---

# AI governance vs AI security — สองคำถามที่ต่างกัน แต่มาบรรจบตอน agent ลงมือ

**Infographic:** [ai-governance-vs-ai-security.html](../assets/ai-governance-vs-ai-security.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

**Replica:** [ai-governance-vs-ai-security-replica.html](../assets/ai-governance-vs-ai-security-replica.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

<!-- ═══ ชั้น 1: สรุปหน้าเดียว ═══ -->
## สรุปหน้าเดียว
**แก่นในประโยคเดียว:** governance ตอบว่า AI *ควร* ทำอะไรและใครรับผิด ส่วน security ตอบว่าคนอื่น *ทำให้* AI ทำอะไรได้บ้าง ทั้งสองต้องถูกบังคับใช้ในจังหวะที่ agent ลงมือจริง และต้องทบทวนต่อไปหลัง deploy

**ภาพเปรียบ:** พนักงานธนาคารสาขามีวงเงินอนุมัติ ถ้าเกินต้องให้หัวหน้าเซ็น นั่นคือ governance ส่วนห้องมั่นคงที่เปิดด้วยกุญแจสองดอก กล้องวงจรปิด และการตรวจลายเซ็นปลอม คือ security ทีนี้ลองนึกถึงพนักงานใหม่ที่ทำงานเร็วมาก แต่เชื่อทุกเอกสารที่มีคนยื่นมา agent ก็เป็นแบบนั้น จึงต้องมีทั้งสองอย่าง

**จำ 3 ข้อ**
1. **สองคำถาม สองเจ้าของ:**
   - governance: ควรทำไหม ภายใต้เงื่อนไขอะไร ใครรับผิด เจ้าของคือ Legal, Risk, Privacy, Compliance และฝั่งธุรกิจ
   - security: ใครหลอกหรือบังคับให้ทำได้ เจ้าของคือ CISO, AppSec, SOC, Red Team และ MLOps
   - อนุมัติแล้วไม่ได้แปลว่าปลอดภัย และปลอดภัยไม่ได้แปลว่าพฤติกรรมยอมรับได้
2. **บรรจบกันตอนลงมือ:** คำขอ → ตรวจนโยบาย → อนุญาตเครื่องมือ → ทำงาน → บันทึก
   - agent ต้องมีตัวตนของตัวเองและได้สิทธิ์เฉพาะงานนั้น
   - system prompt ไม่ใช่รั้ว ต้องบังคับที่ชั้น identity, tool และ data
3. **ไม่จบที่ deploy:** ประเมิน → ออกแบบ → deploy → ดูแล → ทบทวน แล้ววนใหม่ทุกครั้งที่โมเดล เครื่องมือ หรือการเชื่อมต่อเปลี่ยน ทั้งหมดยืนบนฐานร่วม 6 อย่าง:
   - ทะเบียน AI
   - การเฝ้าระวัง
   - การปกป้องข้อมูล
   - การรับมือเหตุ
   - การประเมินผู้ขาย
   - ความเป็นเจ้าของ

**คำช่วยจำ:** "ควรทำ · ถูกทำให้ทำ · ตรวจตอนลงมือ · วนไม่จบ"

**ภาพรวมเป็นขั้นตอน:** กำหนดสิ่งที่อนุญาต (governance) → ให้ agent มีตัวตนและสิทธิ์เฉพาะงาน → ตรวจนโยบายและอนุญาตเครื่องมือตอนลงมือ → บันทึกหลักฐาน → เฝ้าระวังและทบทวนเมื่อมีอะไรเปลี่ยน

**Think on Your Feet (60–90 วินาที)** — โครง: Problem → Cause → Solution
> ทุกวันนี้ AI ไม่ได้แค่ตอบคำถามแล้วครับ มันเรียก API เปิดฐานข้อมูล และทำธุรกรรมแทนเรา ปัญหาคือหลายองค์กรเอา governance กับ security มารวมเป็นเรื่องเดียว หรือคิดว่าเขียนกติกาไว้ใน system prompt ก็พอ
>
> สาเหตุคือสองเรื่องนี้ตอบคนละคำถาม governance ถามว่า AI ควรทำอะไรและใครรับผิด ส่วน security ถามว่าคนอื่นทำให้มันทำอะไรได้บ้าง เหมือนพนักงานธนาคารที่มีวงเงินอนุมัติ แต่ก็ยังต้องมีห้องมั่นคงและการตรวจลายเซ็นปลอม
>
> ทางแก้คือบังคับใช้ทั้งสองอย่างในจังหวะที่ agent ลงมือ ให้ agent มีตัวตนของตัวเองและได้สิทธิ์เฉพาะงาน ตรวจนโยบายก่อนเรียกเครื่องมือ บันทึกทุกการตัดสินใจ และทบทวนใหม่ทุกครั้งที่โมเดลหรือเครื่องมือเปลี่ยน
>
> agent ที่ทำตามที่เราสั่ง ไม่ได้แปลว่าทำในสิ่งที่เราอนุญาต องค์กรคุณแยกสองเรื่องนี้ออกจากกันแล้วหรือยังครับ

**ทำพรุ่งนี้ได้เลย:** เลือก agent หรือ AI automation ตัวที่ลงมือกับระบบจริงมาหนึ่งตัว แล้วตอบ 3 ข้อ:
1. ใช้บัญชีของใครเรียกระบบ
2. ใครอนุมัติขอบเขตงาน
3. ถ้ามันทำผิด 500 รายการ ย้อนกลับได้กี่รายการ

ข้อที่ตอบไม่ได้คือจุดเริ่มต้น

**⚠️ ข้อควรระวัง**
- ภาพแบ่ง governance กับ security เป็นสองซีกชัดเจน แต่ในจังหวะที่ agent ลงมือ นโยบายกับการบังคับใช้คือสิ่งเดียวกัน ถ้าไม่มีคนตัดสินเมื่อสองฝั่งขัดกัน จะเกิดช่องว่าง
- EU AI Act เลื่อนกฎ high-risk ใน Annex III ไปเป็น 2 ธันวาคม 2027 ([AI Omnibus](https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai)) อย่าอ้างวันเดิม

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## ต้นฉบับพูดว่า vs ตีความ
**ตอบคำถาม:** governance กับ security ของ agentic AI ต่างกันอย่างไร และต้องทำงานร่วมกันตรงไหน
**ทำไมตอนนี้:** agent เริ่มเรียกเครื่องมือและแตะข้อมูลจริง ความเสี่ยงจึงไม่ได้อยู่ที่คำตอบผิดอีกต่อไป แต่อยู่ที่การกระทำผิด

| ต้นฉบับพูดว่า | เราตีความว่า |
|---|---|
| หลักวิศวกรรมซอฟต์แวร์เดิมยังใช้ได้ทั้งหมด ได้แก่ identity, least privilege, secrets, secure SDLC และ defence in depth ส่วน control เฉพาะ AI เป็นชั้นที่เพิ่มขึ้น ไม่ได้มาแทน | ถ้าระบบเดิมยังไม่มี IAM ที่ดี อย่าเริ่มจาก AI guardrail |
| governance กำหนดว่า agent ได้รับอนุญาตทำอะไร ภายใต้เงื่อนไขไหน และใครรับผิด ส่วน security ทำให้ขอบเขตนั้นถูกเจาะหรือเลี่ยงไม่ได้ | governance ร่างรั้ว security ทำให้รั้วแข็ง ถ้ามีฝั่งเดียวจะได้รั้วกระดาษ หรือได้รั้วเหล็กที่ล้อมผิดที่ (อนุมาน) |
| ให้ถือว่า agent เป็นตัวตนที่ได้รับมอบอำนาจ (delegated authority) ไม่ใช่รับสิทธิ์ทั้งหมดของแอปมา | หนึ่ง agent ต้องมีหนึ่งตัวตน สิทธิ์ผูกกับงาน และตรวจสิทธิ์ตอนลงมือ |
| system prompt ไม่ใช่ security boundary | กติกาใน prompt เป็นแค่คำขอร้องต่อโมเดล รั้วจริงต้องอยู่นอกโมเดล |
| แค่รู้ว่างานเสร็จไม่พอ ต้องเห็นว่า agent แตะอะไร เรียกเครื่องมือไหน และตัดสินใจอะไร | observability ของ agent คือหลักฐานว่ายังอยู่ในขอบเขต ไม่ใช่แค่ uptime |
| governance ไม่จบที่ deploy เพราะความสามารถ การเชื่อมต่อ โมเดล และสภาพแวดล้อมเปลี่ยนตลอด | การอนุมัติเป็นสถานะที่หมดอายุได้ ไม่ใช่ตราประทับครั้งเดียว |

## หลักการสำคัญ
1. **แยกคำถามก่อนแยกทีม:** "ควรทำไหม" กับ "ถูกทำให้ทำได้ไหม" ต้องมีคนตอบชัดทั้งสองข้อ ถ้าทีมเดียวตอบทั้งคู่ แต่ละฝั่งมักคิดว่าอีกฝั่งดูแลแล้ว
2. **รั้วอยู่นอกโมเดล:** โมเดลถูกหลอกได้ด้วยข้อความ ส่วนสิทธิ์ที่ identity, tool gateway และ data layer ถูกหลอกด้วยข้อความไม่ได้
3. **สิทธิ์ตามงาน ไม่ใช่ตามแอป:** แอปเข้าถึงได้ทุกอย่าง ไม่ได้แปลว่า agent ควรเข้าถึงได้ทุกอย่าง
4. **หลักฐานคือผลผลิตของงาน:** ทุกการกระทำต้องตอบได้ว่าใครขอ นโยบายไหนอนุญาต และแตะข้อมูลอะไร
5. **การอนุมัติมีอายุ:** เมื่อเปลี่ยนโมเดล เพิ่มเครื่องมือ หรือเปลี่ยนข้อมูล ต้องประเมินใหม่

## เฟรมเวิร์ก
**สองซีก (ตามภาพ)**

| มิติ | Governance — AI *ควร* ทำอะไร | Security — คนอื่น *ทำให้* AI ทำอะไรได้ |
|---|---|---|
| เป้าหมาย | การใช้งานที่ยอมรับได้ ระดับความเสี่ยงที่รับได้ ข้อผูกพัน | กันไม่ให้ถูกเจาะหรือถูกใช้ผิด |
| เจ้าของ | Legal, Risk, Privacy, Compliance, Business | CISO, AppSec, SOC, Red Team, MLOps |
| เมื่อไร | ออกแบบ อนุมัติ ทบทวน เปลี่ยนแปลง | build, deploy และทุกการกระทำตอน runtime |
| วิธี / ภัย | impact assessment, risk tier, human oversight | injection, exfiltration, poisoning, model theft |
| Control | policy, risk register, decision rights, audit trail | least privilege, tool isolation, detection, secrets |
| ผลลัพธ์ | AI ที่รับผิดได้และไว้ใจได้ | Confidentiality, Integrity, Availability |
| กรอบอ้างอิง | EU AI Act · ISO/IEC 42001 · NIST AI RMF | OWASP LLM Top 10 · MITRE ATLAS · NIST AI 100-2 |

**6 ชั้นของการทำงานของ agent (กลางภาพ)**

ฝั่งซ้ายเป็น governance rules (approve, restrict, prohibit) ที่ชี้เข้าแต่ละชั้น ฝั่งขวาเป็น security enforcement (detect, prevent, contain)

```
01 Intent & policy          เป้าหมาย · ข้อจำกัด · การใช้งานที่ยอมรับได้
02 Model & reasoning        LLM · วางแผน · เลือกเครื่องมือ
03 Identity & authorisation ผู้ใช้ · agent · บทบาท · สิทธิ์
04 Tools & data access      API · ระบบ · ข้อมูล · การกระทำ
05 Runtime guardrails       บังคับนโยบาย · ตรวจ · บล็อก
06 Traces, audit & evidence log · การตัดสินใจ · data lineage · การทบทวน
ลำดับจริงตอนลงมือ: REQUEST → POLICY CHECK → AUTHORISE TOOL → EXECUTE → LOG
```

**ฐานร่วม (Shared control plane):**
- AI inventory
- Monitoring
- Data protection
- Incident response
- Vendor assurance
- Ownership

**Continuous assurance:** 01 Assess (use case · ความเสี่ยง · ผลกระทบ) → 02 Design (control · guardrail · policy · data) → 03 Deploy (อนุมัติ · สิทธิ์ · config) → 04 Operate (เฝ้า · ตรวจจับ · ตอบสนอง · จำกัดวง) → 05 Review (audit · วัด · ปรับ · อนุมัติใหม่) → กลับไป 01

## มองผ่าน 5 เลนส์
**Business**
- ความเสี่ยงย้ายจาก "ตอบผิด" ไปเป็น "ทำผิด" เช่น โอนเงิน แก้ข้อมูลลูกค้า หรือส่งอีเมลผิดคน
- ต้องตั้งระดับอิสระของ agent ตามความสำคัญของงาน (materiality) ไม่ใช่ตามความสามารถ
- ถ้าไม่มีหลักฐาน ก็ตอบ regulator และลูกค้าไม่ได้

ถ้าทำได้ จะเห็นว่า agent ได้รับงานที่มีมูลค่าสูงขึ้น เพราะพิสูจน์ได้ว่าอยู่ในขอบเขต

**Process**
- ใส่ policy check ไว้ระหว่างคำขอกับการเรียกเครื่องมือ
- ตั้งกระบวนการอนุมัติใหม่เมื่อมีการเพิ่มเครื่องมือหรือเปลี่ยนโมเดล
- นำ maker-checker และ segregation of duties มาใช้กับ agent ด้วย (จากคอมเมนต์)

ถ้าทำได้ จะเห็นว่าการเปลี่ยนแปลงเล็กไม่ต้องรอคณะกรรมการชุดใหญ่ แต่ไม่หลุดการตรวจ

**People**
- ทุก agent ต้องมีเจ้าของที่เป็นคนจริงหนึ่งคน
- ต้องมีคนกดหยุด agent ได้ และมีขั้นตอนเพิกถอนสิทธิ์ที่ซ้อมแล้ว
- ทีม Risk กับทีม Security ต้องลงชื่อแยกกันคนละเรื่อง

ถ้าทำได้ จะเห็นว่าเมื่อเกิดเหตุ รู้ทันทีว่าใครตัดสินใจ

**Technology**
- agent identity แยกต่อตัว ใช้ token อายุสั้นและสิทธิ์ตามงาน
- tool gateway หรือ policy enforcement point อยู่นอกโมเดล
- trace ครบตั้งแต่คำขอ นโยบาย เครื่องมือ ไปจนถึงข้อมูล
- ตรวจข้อมูลที่ไหลเข้าแต่ละ call ด้วย ไม่ใช่ตรวจแค่ว่าใครเรียก (จากคอมเมนต์)

ถ้าทำได้ จะเห็นว่า prompt injection ทำได้แค่ขอ แต่ลงมือเกินสิทธิ์ไม่ได้

**Life**
- มอบงานให้ใคร ต้องบอกขอบเขตและวิธีตรวจผล ไม่ใช่แค่บอกเป้าหมาย

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| EU AI Act | กฎหมาย AI ของสหภาพยุโรป (Regulation (EU) 2024/1689) แบ่งระบบตามระดับความเสี่ยง | กฎจราจรที่แยกรถจักรยาน รถเก๋ง และรถบรรทุกสารเคมีออกจากกัน | บริษัทไทยที่ขายหรือให้บริการ AI ในตลาด EU ต้องปฏิบัติตาม | ระบบคัดกรองผู้สมัครงานเป็น high-risk | อ้างกำหนดการเดิม ทั้งที่ AI Omnibus เลื่อนกฎ high-risk แล้ว |
| ISO/IEC 42001 | มาตรฐานระบบบริหาร AI (AI management system) ที่รับรองได้ | คล้าย ISO 9001 แต่ใช้กับการบริหาร AI | แสดงต่อคู่ค้าว่ามีระบบดูแล AI ที่ตรวจสอบได้ | กำหนดนโยบาย บทบาท และการประเมินความเสี่ยง AI | ได้ใบรับรองแล้วไม่ได้แปลว่า agent ทุกตัวปลอดภัย |
| OWASP Top 10 (LLM / Agentic) | รายการความเสี่ยงหลักของแอป LLM (ฉบับ 2025) และของ agentic application (ฉบับ 2026 ออกธันวาคม 2025) | รายการจุดที่ขโมยชอบงัด | ใช้เป็น checklist ตอนออกแบบและทดสอบ | LLM01 Prompt Injection · LLM07 System Prompt Leakage | ใช้แค่ฉบับ LLM กับ agent ทั้งที่มีฉบับ agentic แยกแล้ว |
| MITRE ATLAS | ฐานความรู้วิธีโจมตีระบบ AI (Adversarial Threat Landscape for AI Systems) แบบเดียวกับ ATT&CK | สมุดรวมกลโกงที่ตำรวจใช้ฝึก | ใช้วางแผน red team และ threat model | ตามรอยการโจมตีแบบ data poisoning | เปิดดูเฉย ๆ ไม่ได้นำไปผูกกับ control |
| Delegated authority (ของ agent) | อำนาจที่คนหรือองค์กรมอบให้ agent ทำแทน มีขอบเขต เงื่อนไข และวันหมดอายุ | หนังสือมอบอำนาจที่ระบุว่าทำอะไรได้ ถึงวงเงินเท่าไร | ทำให้ตอบได้ว่า agent ทำในนามใคร | agent คืนเงินได้ไม่เกิน 5,000 บาทต่อรายการ (ตัวอย่าง) | ให้ agent ใช้บัญชีของแอปทั้งก้อน |

**คำที่มีอยู่แล้ว:**
- [[glossary#Prompt injection]]: ภาพนี้ยืนยันว่ากันที่ prompt ไม่พอ
- [[glossary#Least privilege (สำหรับ agent)]]
- [[glossary#Agent identity]]
- [[glossary#Guardrail]]
- [[glossary#Tool gateway / Policy enforcement point]]: ตรงกับขั้น "AUTHORISE TOOL"
- [[glossary#NIST AI RMF]]
- [[glossary#Red teaming]]
- [[glossary#Observability]]
- [[glossary#Immutable evidence store]]: ตรงกับชั้น 06

## ต้องใช้ AI ร่วมด้วยไหม
**คำตอบสั้น:** ช่วยได้บางส่วน (ความเห็น)

| ใช้ AI ช่วยได้ | ไม่ควรให้ AI ทำเอง |
|---|---|
| สรุป trace ของ agent และหาพฤติกรรมผิดปกติ | ตัดสินว่าเหตุการณ์ไหนยอมรับได้ |
| สร้างชุดทดสอบ red team จาก OWASP และ ATLAS | อนุมัติสิทธิ์ใหม่ให้ agent |
| ตรวจข้อมูลขาเข้าว่ามีคำสั่งแฝงหรือไม่ (เป็นชั้นเสริม) | เป็นรั้วชั้นเดียว |

**สัญญาณเตือน:** ใช้ LLM ตัวหนึ่งเฝ้า LLM อีกตัว แล้วเรียกว่า security control ทั้งที่ตัวเฝ้าก็ถูกหลอกได้เหมือนกัน

## มุมวิพากษ์
- **ภาพแยกสองซีกชัดเกินจริง:** ตอนลงมือ นโยบายกับ control คือสิ่งเดียวกัน ผู้คอมเมนต์รายหนึ่งแย้งว่าถ้าแยกขาด governance อาจเขียนกฎที่ security บังคับไม่ได้ หรือ security อาจบังคับกฎที่ไม่มีใครอนุมัติ ภาพมี shared control plane แต่ไม่ได้บอกว่าใครตัดสินเมื่อสองฝั่งขัดกัน
- **Prompt injection ผ่านการเรียกที่ได้รับอนุญาต:** ถ้า agent ได้สิทธิ์ส่งอีเมลหาลูกค้า เอกสารที่ถูกวางยาก็ยังทำให้ส่งเนื้อหาผิดถึงคนที่ถูกต้องได้ การตรวจ identity จับไม่ได้ ต้องตรวจข้อมูลที่ไหลเข้าแต่ละ call ด้วย (จากคอมเมนต์ ภาพไม่ได้พูดถึง)
- **ขาด segregation of duties และการย้อนกลับ:** agent ที่ได้สิทธิ์หลายระบบทีละข้อ อาจถือทั้งสิทธิ์สร้างผู้ขายและสิทธิ์อนุมัติจ่ายได้ และภาพไม่ได้ถามว่าถ้าทำผิดจะย้อนกลับได้กี่รายการ (จากคอมเมนต์)
- **การเปลี่ยนโมเดลแบบเงียบ:** ผู้ให้บริการอาจเปลี่ยน snapshot ใต้ชื่อโมเดลเดิม ภาพบอกให้ re-approve แต่ไม่ได้บอกว่าอะไรเป็นตัวกระตุ้น (จากคอมเมนต์)
- **กรอบอ้างอิงเลือกแบบสะดวก:**
  - ภาพอ้าง OWASP LLM Top 10 แต่ OWASP มีรายการเฉพาะ agentic application แล้วตั้งแต่ธันวาคม 2025
  - EU AI Act ไม่ได้มีแต่เรื่อง governance เพราะระบบ high-risk ก็มีข้อกำหนดด้าน cybersecurity ด้วย (อนุมาน ยังไม่ได้ตรวจมาตรา)
- **ผลประโยชน์ทับซ้อน:** ตัวโพสต์ไม่ได้ขายของ แต่คอมเมนต์จำนวนมากโปรโมตผลิตภัณฑ์ "governance by software" ของตัวเอง ควรแยกแนวคิดออกจากคำโฆษณา
- **บริบทไทย:**
  - ภาพไม่พูดถึง PDPA หรือแนวปฏิบัติของหน่วยงานกำกับไทย ซึ่งองค์กรไทยต้องเพิ่มเองในซีก governance (ความเห็น)
  - ควรเช็กแนวปฏิบัติล่าสุดของ ธปท. หรือ ETDA ก่อนอ้างอิง

## นำไปใช้
**คำถามสำหรับประชุมพรุ่งนี้**
1. agent ของเราใช้ตัวตนของใครเรียกระบบ และสิทธิ์กว้างกว่างานแค่ไหน
2. กฎข้อไหนที่อยู่แค่ใน system prompt แต่ไม่มีที่บังคับนอกโมเดล
3. ถ้าเปลี่ยนรุ่นโมเดลหรือเพิ่มเครื่องมือพรุ่งนี้ ใครต้องอนุมัติ
4. ถ้า agent ทำผิด 500 รายการ เราหาเจอและย้อนกลับได้ภายในกี่ชั่วโมง
5. ถ้า Risk กับ Security เห็นต่างกันระหว่างงาน ใครเป็นคนตัดสิน

| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง (รวมการไม่ทำ) | ตัวชี้วัด (baseline) |
|---|---|---|---|
| ให้ agent แต่ละตัวมี identity แยก สิทธิ์ผูกกับงาน และ token อายุสั้น | CISO + เจ้าของระบบ | ไม่ทำ: agent ได้สิทธิ์ทั้งหมดของแอป และกลายเป็นคนในที่ไม่มีใครตั้งใจให้มี | % agent ที่มี identity แยก (ต้องวัด baseline ก่อน) |
| ย้ายกฎสำคัญจาก prompt ไปไว้ที่ policy check หรือ tool gateway | Platform / AppSec lead | ไม่ทำ: injection ชิ้นเดียวข้ามรั้วได้ทั้งหมด | จำนวนกฎที่บังคับนอกโมเดล ÷ กฎทั้งหมด |
| ตั้งตัวกระตุ้นการอนุมัติใหม่ ได้แก่ เปลี่ยนโมเดล เพิ่มเครื่องมือ หรือเปลี่ยนแหล่งข้อมูล | AI governance lead | ทำมากเกิน: ทุกการเปลี่ยนแปลงต้องรอคณะกรรมการ · ไม่ทำ: agent เปลี่ยนพฤติกรรมโดยไม่มีใครรู้ | เวลาเฉลี่ยในการอนุมัติใหม่ และ % การเปลี่ยนแปลงที่ผ่านการอนุมัติ |
| กำหนดเพดานอิสระของ agent จากจำนวนรายการที่ย้อนกลับได้ในหนึ่งเหตุการณ์ | เจ้าของกระบวนการธุรกิจ | ตั้งตามความสามารถของ agent แล้วเสียหายเกินกว่าจะย้อนกลับได้ | เวลาย้อนกลับต่อ 100 รายการ (ต้องซ้อมก่อน) |

**ตัวอย่างในบริบทไทย (สมมติ):** บริษัทประกันรถยนต์ให้ agent อนุมัติเคลมเล็กที่มีมูลค่าไม่เกิน 5,000 บาท (ตัวอย่าง)
- **ฝั่ง governance:** ฝ่ายเคลม ฝ่ายกำกับ และฝ่าย Privacy กำหนดเพดาน ประเภทเคลมที่ทำได้ และเงื่อนไขที่ต้องส่งให้คนตรวจ
- **ฝั่ง security:**
  - agent มี identity ของตัวเอง เรียกระบบจ่ายเงินผ่าน gateway ที่ตรวจวงเงินซ้ำนอกโมเดล
  - รูปและเอกสารที่ลูกค้าแนบถูกตรวจหาข้อความแฝงก่อนส่งให้โมเดล
  - ทุกการตัดสินใจถูกบันทึกพร้อมเลขนโยบายที่ใช้
- **เมื่อเปลี่ยนรุ่นโมเดล:** ต้องรันชุดทดสอบเคลมย้อนหลังก่อน แล้วจึงอนุมัติใหม่

## เล่าต่อ
**ปรับตามคนฟัง**
- **คนใกล้ตัว:** เหมือนให้ผู้ช่วยถือบัตร ATM ของเรา ต้องกำหนดทั้งว่าให้กดได้วันละเท่าไร และต้องระวังคนหลอกให้เขากดให้
- **ทีม:** ห้ามเขียนกฎสำคัญไว้แค่ใน prompt ทุกกฎที่ห้ามพลาดต้องมีที่บังคับนอกโมเดล
- **ผู้บริหาร:** การอนุมัติ AI กับความปลอดภัยของ AI ต้องมีคนลงชื่อสองคนสำหรับสองเรื่อง และต้องตอบได้ว่าถ้าทำผิดจะย้อนกลับได้แค่ไหน

**คำถามที่คนฟังอาจถาม**
- **ถาม (เข้าใจ):** governance กับ security ต่างกันยังไง → **ตอบ:** governance ตัดสินว่า AI ควรทำอะไรและใครรับผิด security กันไม่ให้ใครหลอกหรือบังคับให้ AI ทำเกินนั้น อย่างแรกเป็นเรื่องการตัดสินใจ อย่างหลังเป็นเรื่องการป้องกัน
- **ถาม (ท้าทาย):** แยกสองทีมแล้วไม่ช้าไปหรือ → **ตอบ:** ถ้าแยกแล้วไม่มีจุดตัดสินร่วมก็ช้าจริง วิธีแก้คือใช้ฐานร่วม (ทะเบียน AI การเฝ้าระวัง การรับมือเหตุ) และกำหนดล่วงหน้าว่าการเปลี่ยนแปลงแบบไหนต้องอนุมัติใหม่
- **ถาม (ท้าทาย):** มี guardrail ใน prompt แล้วไม่พอหรือ → **ตอบ:** ไม่พอ OWASP เองระบุว่า system prompt ไม่ควรใช้เป็น security control เพราะโมเดลถูกหลอกด้วยข้อความได้
- **ถาม (เริ่มยังไง):** เริ่มตรงไหน → **ตอบ:** ทำทะเบียน agent ที่ลงมือกับระบบจริงก่อน แล้วถามสามข้อ: ใช้ตัวตนของใคร ใครอนุมัติขอบเขต และย้อนกลับได้ไหม

## ทบทวนความจำ
1. governance กับ security ของ AI ถามคำถามอะไรต่างกัน → governance: AI ควรทำอะไร ใครรับผิด · security: คนอื่นทำให้ AI ทำอะไรได้บ้าง
2. ลำดับตอน agent ลงมือในภาพ → REQUEST → POLICY CHECK → AUTHORISE TOOL → EXECUTE → LOG
3. ทำไม system prompt ไม่ใช่รั้ว → โมเดลถูกหลอกด้วยข้อความได้ รั้วต้องอยู่ที่ identity, tool และ data นอกโมเดล (OWASP LLM07)
4. วงจร continuous assurance 5 ขั้น → Assess → Design → Deploy → Operate → Review แล้ววนกลับ
5. คำช่วยจำของเรื่องนี้ → ควรทำ · ถูกทำให้ทำ · ตรวจตอนลงมือ · วนไม่จบ

## เชื่อมโยง
- [[2026-11-30-ai-governance-vs-ai-control-plane]] — แยกชั้นกติกากับชั้นบังคับใช้ตอน runtime
- [[2026-11-18-ai-agent-operating-foundation]]: แก่นเดียวกัน คือ "ทำได้ ไม่ได้แปลว่าได้รับอนุญาต" โน้ตนี้เพิ่มการแยกเจ้าของสองฝั่ง
- [[2026-11-20-enterprise-agentops-security-observability-governance]]: ลงลึกฝั่งปฏิบัติการ (deny by default, trace, release gate) ของซีก security และชั้น 06
- [[2026-11-18-six-layers-ai-governance]]: ขยาย "AI inventory" ในฐานร่วม ซึ่งเป็นสิ่งที่ต้องรู้ก่อนเขียนนโยบาย
- [[2026-11-16-ai-agent-reference-architecture]]: policy นอกโมเดลและ autonomy ตามความเสี่ยง ตรงกับชั้น 03–05
- [[2026-11-17-enterprise-ai-data-leak-points]]: รายละเอียดภัยแบบ exfiltration ในซีก security
- [[2026-11-12-ai-governance-raci-who-owns-ai]]: ใช้กำหนด "หนึ่ง A ต่อบรรทัด" เพื่อแก้ปัญหาที่สองฝั่งขัดกันแล้วไม่มีคนตัดสิน
- [[2026-11-23-ai-red-teaming-quick-guide]] — วิธีทดสอบฝั่ง security แบบเป็นกระบวนการ: ภัย กรอบ เครื่องมือ และวงจรทดสอบซ้ำ
- [[2026-11-23-governance-stack-reliable-ai-agents]] — อีกมุมของ governance: แบ่งตามทิศทาง ขาเข้า / ขาออก / ตอนรัน
- [[2026-11-23-cybersecurity-trends-2026-cheatsheet]] — ภาพนี้มอง AI ในมือผู้โจมตี โน้ตนั้นมอง AI ในองค์กรเองที่ต้องกำกับและป้องกัน
- [[2026-11-23-zero-trust-ai-agents-reference]] — โน้ตนั้นแยก governance กับ security ภาพนี้คือฝั่ง security ของ agent แบบละเอียด
- [[2026-12-02-ai-governance-risk-assurance-compliance-audit]] — แยกคำถาม "ควรทำ" กับ "ถูกทำให้ทำ"
- [[2026-12-02-eight-ai-risks-cto-owners]] — แยกเรื่องที่ governance ดูแลกับที่ security ดูแล
- [[2026-12-02-ai-governance-policy-to-implementation-decision-architecture]] — governance เป็นชั้น และ assurance คือการพิสูจน์
- [[2026-12-03-ai-agent-security-control-map]] — governance ตัดสินว่าควรทำ security ทำให้เป็นจริง
- [[2026-12-08-ai-security-operating-flow]] — แยกบทบาท governance กับ security ที่ภาพนี้รวมไว้ที่ CISO และบอร์ด
- [[2026-12-08-ai-ethics-responsible-ai-governance]] — เติมส่วนที่ภาพนี้ไม่มี: security
- [[2026-12-09-agentic-ai-security-enterprise-map]] — แยกกลุ่ม Governance ออกจาก Security

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->
## ภาคผนวก
### ข้อความจากภาพ
**แหล่งภาพ:** George Karsas (ชื่อมุมขวาล่าง) · FIG. 01
**ส่วนหัว:**
- ซ้ายบน: ENTERPRISE AI
- ขวาบน: พิกัด 27.9649° S 153.4006° E (เป็นการตกแต่ง)
- รูปกล่อง isometric สีเขียว
- **หัวเรื่อง:** AI GOVERNANCE vs AI SECURITY/
- **รอง:** Different mandates. Shared accountability. Continuous assurance.

**ซีกซ้าย GOVERNANCE — What SHOULD AI do?** (ไอคอนอาคารเสา)
- PURPOSE: Acceptable use, risk appetite, obligations.
- OWNERSHIP: Legal, Risk, Privacy, Compliance, Business.
- WHEN: Design, approval, review and change.
- METHODS: Impact assessments, risk tiers, human oversight.
- CONTROLS: Policy, risk register, decision rights, audit trails.
- OUTCOME: Accountable, trustworthy AI.
- ท้าย: EU AI ACT | ISO/IEC 42001 | NIST AI RMF

**ซีกขวา SECURITY — What CAN others make AI do?** (ไอคอนโล่)
- PURPOSE: Prevent compromise and misuse.
- OWNERSHIP: CISO, AppSec, SOC, Red Team, MLOps.
- WHEN: Build, deploy and every runtime action.
- THREATS: Injection, exfiltration, poisoning, model theft.
- CONTROLS: Least privilege, tool isolation, detection, secrets.
- OUTCOME: Confidentiality, integrity, availability.
- ท้าย: OWASP LLM TOP 10 | MITRE ATLAS | NIST AI 100-2

**กลาง AI AGENT EXECUTION (แผ่นซ้อน 6 ชั้น)**
1. INTENT & POLICY: Goals · constraints · acceptable use
2. MODEL & REASONING: LLM · planning · tool selection
3. IDENTITY & AUTHORISATION: User · agent · roles · permissions
4. TOOLS & DATA ACCESS: APIs · systems · data · actions
5. RUNTIME GUARDRAILS: Policy enforcement · validation · blocking
6. TRACES, AUDIT & EVIDENCE: Logs · decisions · data lineage · reviews

- **วงเล็บซ้าย:** GOVERNANCE RULES (approve, restrict, prohibit) มีลูกศรชี้เข้าทุกชั้น
- **วงเล็บขวา:** SECURITY ENFORCEMENT (detect, prevent, contain)
- **เส้นใต้:** REQUEST → POLICY CHECK → AUTHORISE TOOL → EXECUTE → LOG

**แถบ SHARED CONTROL PLANE:**
- AI INVENTORY
- MONITORING
- DATA PROTECTION
- INCIDENT RESPONSE
- VENDOR ASSURANCE
- OWNERSHIP

**แถบ CONTINUOUS ASSURANCE:** มีลูกศรวนกลับจากขั้น 05 ไป 01
1. ASSESS: Use case · risk · impact
2. DESIGN: Controls · guardrails · policy · data
3. DEPLOY: Approval · access · configuration
4. OPERATE: Monitor · detect · respond · contain
5. REVIEW: Audit · measure · improve · re-approve

**ท้าย:** FIG. 01 | Approval does not guarantee security. Security does not guarantee acceptable behaviour. | GEORGE KARSAS

**โครงสร้างภาพ:**
- **รูปแบบ:** เปรียบเทียบซ้าย–ขวา โดยมีแกนกลางเป็นชั้นการทำงาน แล้วมีแถบฐานร่วมและวงจรอยู่ด้านล่าง
- **ความสัมพันธ์:** สองซีกเป็นคู่ตรงข้ามที่ชี้เข้าหาแกนกลางเดียวกัน (กฎ → ชั้น ← การบังคับใช้) ส่วนสองแถบล่างคือสิ่งที่ทั้งคู่ใช้ร่วมกันและการวนซ้ำตลอดอายุ
- **เส้นทางการอ่าน:** หัวเรื่อง → ซ้าย → ขวา → กลาง → ฐานร่วม → วงจร → ประโยคปิด
- **สารหลัก:** อยู่ที่ประโยคปิดด้านล่าง

**สิ่งที่ภาพเพิ่มจากข้อความ:**
- ชื่อเจ้าของแต่ละฝั่ง
- กรอบอ้างอิงของแต่ละฝั่ง
- ลำดับ 5 ขั้นตอนลงมือ
- ฐานร่วม 6 อย่าง

ในโพสต์ไม่มีสิ่งเหล่านี้

**ความเห็นเพิ่มจากคอมเมนต์ (เรียบเรียง ไม่ระบุชื่อ):**
- แยก governance กับ security แล้วจะเกิดช่องว่างตอนลงมือ
- นำ segregation of duties มาใช้กับ agent
- ใช้ maker-checker และให้อิสระของ agent ขึ้นกับความสำคัญของงาน
- ตั้งเพดานอิสระจากจำนวนรายการที่ย้อนกลับได้
- ผู้ให้บริการอาจเปลี่ยน snapshot ใต้ชื่อโมเดลเดิมโดยไม่มีใครอนุมัติ
- injection ผ่าน call ที่ได้รับอนุญาต
- ทุก agent ต้องมีเจ้าของที่กดหยุดได้

### ตรวจข้อเท็จจริง
| ข้อความ | ผล | แหล่ง |
|---|---|---|
| "A system prompt is not a security boundary" | ✅ ยืนยัน: OWASP LLM07:2025 ระบุว่า system prompt ไม่ควรถือเป็นความลับ และไม่ควรใช้เป็น security control | [OWASP GenAI — LLM07:2025](https://genai.owasp.org/llmrisk/llm072025-system-prompt-leakage/) (primary) |
| NIST AI 100-2 อยู่ซีก security | ✅ ยืนยัน: NIST AI 100-2 E2025 "Adversarial Machine Learning" (มีนาคม 2025) เป็น taxonomy ของการโจมตีและการป้องกัน | [NIST CSRC](https://csrc.nist.gov/pubs/ai/100/2/e2025/final) (primary) |
| EU AI Act เป็นกรอบ governance | ✅ มีผลบังคับ 1 ส.ค. 2024 และใช้บังคับ 2 ส.ค. 2026 ยกเว้นบางส่วน AI Omnibus มีผล 27 ก.ค. 2026 เลื่อนกฎ high-risk ใน Annex III ไปเป็น 2 ธ.ค. 2027 | [European Commission](https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai) (primary) |
| OWASP LLM Top 10 | ✅ มีจริง แต่ OWASP ออก "Top 10 for Agentic Applications for 2026" เมื่อ 9–10 ธ.ค. 2025 ซึ่งตรงกับ agent มากกว่า | [OWASP GenAI](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/) (primary) |
| MITRE ATLAS | ✅ Adversarial Threat Landscape for AI Systems เป็นฐานความรู้ TTP ของผู้โจมตีระบบ AI | [mitre-atlas/atlas-data](https://github.com/mitre-atlas/atlas-data) (primary) |
| ISO/IEC 42001 เป็นมาตรฐานระบบบริหาร AI | ⚠️ ยังไม่ได้ตรวจในรอบนี้ เพราะหน้า iso.org บล็อกการดึงอัตโนมัติ | — |
| NIST AI RMF | อยู่ในอภิธานเดิม ไม่ได้ตรวจซ้ำ | [[glossary#NIST AI RMF]] |

### แหล่งอ้างอิง
- โพสต์ LinkedIn และ infographic ของ George Karsas (ข้อความที่ผู้ใช้วางมา วันที่ไม่ระบุ)
- OWASP GenAI Security Project: LLM07:2025 System Prompt Leakage · Top 10 for Agentic Applications for 2026
- NIST AI 100-2 E2025 Adversarial Machine Learning
- European Commission: AI Act regulatory framework (หน้ารวมกำหนดการ ตรวจเมื่อ 2026-11-23)
- MITRE ATLAS data repository
