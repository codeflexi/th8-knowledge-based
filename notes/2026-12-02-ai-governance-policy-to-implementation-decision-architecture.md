---
title: จากนโยบายสู่การลงมือ — AI governance หกชั้นที่มีหลักฐาน และสถาปัตยกรรมการตัดสินใจ (ตัวอย่างเคลมประกันรถ)
source: ภาพ "From policy to implementation" (Nina Sagareishvili · IT Audit & AI Governance, as of November 2026) · ภาพ "Your Decision Architecture May Be the Missing Link in Your AI Transformation" (Gaitsewe Lenepa · Enterprise Transformation Leader & Architect) พร้อมโพสต์ LinkedIn สองโพสต์
source_date: 2026-11 (ภาพแรกระบุ As of November 2026) · ภาพสองไม่ระบุวันที่
captured: 2026-12-02
type: infographic
tags: [#AI-governance, #AI-assurance, #EU-AI-Act, #decision-architecture, #human-oversight]
related: [[2026-11-19-ai-governance-map-6-layers]], [[2026-12-02-ai-governance-risk-assurance-compliance-audit]], [[2026-11-19-decision-architecture-strategic-capability]], [[2026-11-19-strategic-information-architecture]], [[2026-11-23-ai-governance-vs-ai-security-agents]], [[2026-11-17-ai-replayability]], [[2026-12-02-as-is-to-be-ai-harness-secure-rag]], [[2026-12-02-reference-master-data-ai-standards-guardrails-privacy]]
---

# จากนโยบายสู่การลงมือ: AI governance หกชั้นที่มีหลักฐาน และสถาปัตยกรรมการตัดสินใจ

**Infographic:** [ai-governance-policy-decision-architecture-infographic.html](../assets/ai-governance-policy-decision-architecture-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/ai-governance-policy-decision-architecture-infographic.html)

**Replica:** [ai-governance-policy-decision-architecture-replica.html](../assets/ai-governance-policy-decision-architecture-replica.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/ai-governance-policy-decision-architecture-replica.html)

> **คำถามที่เรื่องนี้ตอบ:** มีนโยบาย AI แล้ว ทำไมยังตอบผู้ตรวจไม่ได้ว่า AI ตัดสินอะไรไปบ้าง ใครอนุมัติ และพิสูจน์อย่างไร

## เข้าใจใน 2 นาที
ลองนึกถึงบริษัทประกันวินาศภัยไทยขนาดกลางแห่งหนึ่ง บอร์ดอนุมัตินโยบาย AI ไปแล้ว ฝ่ายสินไหมใช้ copilot สรุปเอกสารเคลมรถ และกำลังทดลอง agent ที่เสนอยอดจ่ายแล้วสั่งโอนผ่านระบบ วันหนึ่งผู้ตรวจสอบภายในถามสามข้อ: บริษัทใช้ AI กี่ตัว · ใครอนุมัติยอดจ่ายเคลมรายนี้ · ถ้าลูกค้าโต้แย้ง เล่าย้อนได้ไหมว่าตัดสินจากอะไร ทุกคนชี้ไปที่ไฟล์นโยบาย แต่ไม่มีใครมีหลักฐาน (ตัวอย่างสมมติ)

แก่นของเรื่องคือ **นโยบายไม่ใช่การควบคุม ทุกชั้นต้องมีการควบคุมจริงหนึ่งอย่างและหลักฐานหนึ่งชิ้น และต้องออกแบบ "วิธีตัดสินใจ" ทั้งระบบ ไม่ใช่แค่ใส่ AI เข้าไป** ภาพเปรียบคือครัวร้านอาหาร: ป้าย "อาหารต้องสะอาด" บนผนังคือนโยบาย · สมุดจดอุณหภูมิตู้เย็นที่เซ็นวันละสองรอบคือการควบคุมพร้อมหลักฐาน · หัวหน้าเชฟตรวจจานที่ช่องส่งก่อนออกไปหาลูกค้าคือด่านหยุด · ใบสั่งอาหารกับการคุยกันหลังปิดร้านคือหลักฐานการตัดสินใจและการเรียนรู้ ถ้าหัวหน้าเชฟไม่เคยตีจานกลับเลยสักจาน แปลว่าเขาไม่ได้ดูจริง

### 3 เรื่องที่ต้องจำ
1. **ชั้นละหนึ่งการควบคุม หนึ่งหลักฐาน** — ภาพแรกแบ่งหกชั้น: See (ทะเบียน AI ทุกตัว) → Classify (จัดระดับความเสี่ยงตาม "งานที่ใช้" ไม่ใช่ตามเครื่องมือ) → Secure (agent มีตัวตนของตัวเอง สิทธิ์เท่าที่จำเป็น) → Trace (เก็บ prompt บริบท รุ่นโมเดล และการเรียกเครื่องมือ) → Stop (คนอนุมัติก่อนทำสิ่งที่ย้อนไม่ได้) → Prove (eval, red teaming, ตรวจอิสระ) ผู้เขียนแนะให้เริ่มที่ Classify เพราะระดับความเสี่ยงบอกว่าชั้นอื่นต้องเข้มแค่ไหน · *ในฉากของเรา:* copilot สรุปเอกสารเสี่ยงต่ำ แต่ agent สั่งโอนเงินเสี่ยงสูง จึงต้องมีครบทุกชั้น
2. **หยุดก่อนกดจ่าย แล้ววัดว่าคนกล้าค้านไหม** — ด่านอนุมัติต้องบังคับด้วยระบบ ไม่ใช่ขอความร่วมมือ และคนอนุมัติต้องเห็นแหล่งข้อมูลกับขั้นกลางของ AI ตัวชี้วัดคือ override rate (สัดส่วนที่คนแก้หรือค้านข้อเสนอของ AI) ถ้าใกล้ 0% เป็นสัญญาณของ automation bias คือเชื่อเครื่องจนไม่ตรวจ · *ในฉากของเรา:* แอบใส่เคลมที่ผิดโดยตั้งใจ (seeded errors) เดือนละไม่กี่ราย แล้วดูว่าเจ้าหน้าที่จับได้ไหม
3. **ออกแบบวิธีตัดสินใจ ให้อธิบาย เล่าย้อน แก้ต่าง และเรียนรู้ได้** — ภาพที่สองบอกว่า intelligence อย่างเดียวไม่สร้างมูลค่า ต้องมีแปดองค์ประกอบ: ข้อมูลที่คัดสรรแล้ว · intelligence · อำนาจตัดสิน · การประสาน · คนกับ AI ใครทำอะไร · governance · การลงมือ · การเรียนรู้ และหลักฐานต้องดูแลสามช่วง: ก่อนตัดสิน (ข้อมูลพร้อมใช้) · ระหว่างตัดสิน (บันทึกเหตุผลและผู้อนุมัติ) · หลังตัดสิน (เก็บเป็นความจำองค์กร) · *ในฉากของเรา:* แฟ้มเคลมหนึ่งรายเก็บเอกสารที่ AI อ่าน ข้อเสนอ เหตุผล ผู้อนุมัติ และผลลัพธ์ เมื่อเคลมคล้ายกันเข้ามาจึงเรียนจากรายเก่าได้

**คำช่วยจำ:** ชั้นละหลักฐาน · หยุดก่อนกดจ่าย · ตัดสินแล้วเล่าย้อนได้

### ระวัง
- มาตราของ EU AI Act ในภาพ (12, 14, 15, 26) เป็นหน้าที่ของระบบ high-risk ซึ่งตาม AI Omnibus เริ่มใช้ 2 ธ.ค. 2027 บริษัทไทยต้องทำเมื่อให้บริการในตลาด EU เท่านั้น นอกนั้นเป็นแนวปฏิบัติที่ดี
- ภาพที่สองเป็นกรอบของผู้เขียนเอง (ETA Canon) ยังไม่มีงานวิจัยหรือมาตรฐานรับรอง ใช้เป็นรายการตรวจได้ แต่อย่าอ้างเป็นมาตรฐาน

### เล่าต่อใน 1 นาที
> บริษัทประกันแห่งหนึ่งมีนโยบาย AI ครบ แต่พอผู้ตรวจถามว่าใครอนุมัติยอดจ่ายเคลมที่ AI เสนอ กลับไม่มีใครตอบได้ ปัญหาไม่ได้อยู่ที่นโยบาย แต่อยู่ที่ไม่มีการควบคุมจริงในแต่ละชั้น ให้เริ่มจากจัดระดับความเสี่ยงของแต่ละงาน งานที่แตะเงินต้องมีตัวตนของ agent แยก มี log ที่เล่าย้อนได้ มีคนกดอนุมัติก่อนโอน และต้องวัดว่าคนกล้าค้าน AI บ้างไหม ถ้าไม่เคยค้านเลย แปลว่าเขาไม่ได้ดู ลองถามทีมคุณว่า AI ตัวที่แตะเงินตัวไหน ที่วันนี้มีหลักฐานครบทั้งหกชั้น

### ทำพรุ่งนี้
เลือก AI หนึ่งตัวที่ใช้อยู่ แล้วถามสองข้อ: งานนี้เสี่ยงระดับไหน และถ้ามีคนขอให้พิสูจน์ว่ามันทำถูก เรามีหลักฐานชิ้นไหนให้ดู

## เจาะลึก

### โครงของต้นฉบับ
**ภาพ 1 — Policy → Implementation (หกการ์ด) → AI Assurance:**
| ชั้น | การควบคุม (Solution) | หลักฐาน (Evidence) |
|---|---|---|
| 1 See | ลงทะเบียนก่อนขึ้นระบบ · ไล่เทียบกับ SSO, license, API key, proxy ทุกไตรมาส | log การเทียบ · ทะเบียนที่มีเจ้าของ รุ่นโมเดล connector |
| 2 Classify | แบบฟอร์มจัดระดับต่อ use case พร้อม materiality · compliance เซ็นรับ | ระดับที่มีเหตุผล ไม่มีคำว่า "ไม่แน่ใจ" ใน production |
| 3 Secure | ตัวตนต่อ agent · allowlist เครื่องมือ · เขียนได้เมื่อมีเหตุผล · ทบทวนสิทธิ์ก่อนเปิด copilot | รายการสิทธิ์ต่อ agent · การรับรองสิทธิ์ซ้ำ · วิเคราะห์ SoD |
| 4 Trace | ตรึงรุ่นโมเดล · จัดการ prompt เหมือนโค้ด · log ครบทั้งสาย | change ticket · คลัง prompt · log ตั้งแต่ต้นจนจบ |
| 5 Stop | ด่านอนุมัติที่ระบบบังคับก่อนจ่าย ส่ง หรือแก้ข้อมูล · ใช้ override rate เป็น KRI | สถิติอนุมัติ · ผลทดสอบด้วยข้อผิดพลาดที่แอบใส่ |
| 6 Prove | นิยาม "compliant" · แฟ้มหลักฐานต่อ use case · ตรวจอิสระสม่ำเสมอ | แคตตาล็อกเกณฑ์ · หลักฐานต่อ use case · รายงานตรวจ |

**ภาพ 2 — Enterprise Decision Architecture:** แปดองค์ประกอบล้อมวง EDA · วงจรหลักฐานสามช่วง (Pre · During · Post) · ห่วงโซ่ ETA Canon: Enterprise Intelligence Capital → Data & Digital Curation → Trust Layer → EDA → Coordinated Execution → Enterprise Intelligence Return · ห้าระดับความพร้อม: Fragmented → Developing → Integrated → Intelligent → Adaptive · บทบาทผู้นำ: บอร์ด · CEO · Enterprise Architect

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับพูด (เรียบเรียง) | เราตีความ |
|---|---|
| ปัญหาไม่ใช่ความปลอดภัย แต่คือการลงมือในงานประจำวัน | ทีม security ทำส่วนของตัวเองแล้ว ช่องว่างอยู่ที่เจ้าของกระบวนการ (อนุมาน) |
| system prompt คือ configuration ใหม่ | แก้ prompt ต้องมี change ticket เหมือนแก้ค่าระบบ |
| ผู้นำต้องออกแบบระบบที่ใช้ตัดสินใจ ไม่ใช่แค่ตัดสินใจ | ชั้น Stop และ Trace ของภาพแรกคือ "Authority" และ "Learning" ของภาพที่สองในระดับปฏิบัติ (ความเห็น) |

### มุมวิพากษ์
- หกชั้นครบมาก องค์กรไทยส่วนใหญ่ยังไม่มีแม้แต่ทะเบียน AI เริ่มที่ See กับ Classify ก่อนก็ได้ผลแล้ว (ความเห็น)
- copilot แบบ SaaS มักตรึงรุ่นโมเดลไม่ได้ ผู้เขียนยอมรับเอง จึงต้องชดเชยด้วย eval ที่รันซ้ำเมื่อผู้ให้บริการเปลี่ยน
- ภาพสองใช้คำใหญ่หลายคำ (Intelligence Capital, Intelligence Return) โดยไม่บอกวิธีวัด ต้องแปลงเป็นตัวชี้วัดเองก่อนใช้ (ความเห็น)

### นำไปใช้
- **หัวหน้าฝ่ายสินไหม** ตัดสินว่าเคลมยอดเท่าไรต้องมีคนอนุมัติ · วัด override rate และอัตราจับ seeded errors (ต้องวัด baseline ก่อน)
- **ทีม IAM / ความปลอดภัย** ตัดสินว่า agent แต่ละตัวมีตัวตนแยกและสิทธิ์เขียนเท่าที่จำเป็น · วัดจำนวน agent ที่ใช้ API key ร่วม (ต้องเป็นศูนย์)
- **ผู้ตรวจสอบภายใน** ตัดสินเกณฑ์ "compliant" ต่อ use case · วัดสัดส่วน use case ความเสี่ยงสูงที่มีแฟ้มหลักฐานครบ

### คนฟังอาจถาม
- **"มีนโยบายแล้ว ทำไมต้องทำอีก"** — นโยบายบอกว่าต้องทำอะไร แต่ผู้ตรวจขอดูหลักฐานว่าทำแล้ว
- **"ให้คนอนุมัติทุกเรื่องเลยไม่ปลอดภัยกว่าหรือ"** — คนจะเหนื่อยแล้วกดผ่านโดยไม่ดู จึงควรอนุมัติเฉพาะสิ่งที่ย้อนไม่ได้ แล้ววัด override rate
- **"บริษัทไทยต้องทำตาม EU AI Act ไหม"** — เฉพาะเมื่อใช้หรือให้บริการ AI ในตลาด EU แต่หลักหกชั้นใช้ได้ทั่วไป

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Policy-to-practice gap | ช่องว่างระหว่างนโยบายที่เขียนไว้กับการควบคุมที่ทำงานจริงทุกวัน | ป้ายห้ามสูบบุหรี่ที่ไม่มีใครเดินตรวจ | ผู้ตรวจและหน่วยกำกับขอดูหลักฐาน ไม่ใช่เอกสารนโยบาย | นโยบายห้าม shadow AI แต่ไม่มีใครเทียบ log ของ SSO | เขียนนโยบายฉบับใหม่แทนการสร้างการควบคุม |
| Use-case risk classification | จัดระดับความเสี่ยงตามงานที่ AI ทำ (Prohibited · High · Limited · Minimal ตาม EU AI Act) ไม่ใช่ตามเครื่องมือ | มีดเล่มเดียวกัน ใช้หั่นผักหรือผ่าตัดก็คุมไม่เท่ากัน | บอกว่าการควบคุมชั้นอื่นต้องเข้มแค่ไหน | LLM ตัวเดียวสรุปอีเมล (เสี่ยงน้อย) หรือคัดใบสมัครงาน (มักเป็น high-risk ตาม Annex III) | จัดระดับครั้งเดียวที่ตัวเครื่องมือ |
| Automation bias | แนวโน้มที่คนเชื่อหรือพึ่งผลของระบบอัตโนมัติมากเกินไป EU AI Act มาตรา 14(4)(b) เอ่ยชื่อไว้ | ขับตาม GPS จนลงคูน้ำ | ด่านอนุมัติกลายเป็นตรายาง | เจ้าหน้าที่กดอนุมัติยอดที่ AI เสนอทุกราย | คิดว่ามีคนอนุมัติแล้วคือปลอดภัย |
| Seeded errors | ข้อผิดพลาดที่ตั้งใจใส่ในงานเพื่อทดสอบว่าผู้ตรวจจับได้ไหม | ครูแอบใส่คำผิดในข้อสอบตรวจคำ | วัดว่าด่านมนุษย์ทำงานจริง | ใส่เคลมที่ยอดผิดเดือนละไม่กี่ราย | ใส่บ่อยจนเจ้าหน้าที่จำแบบได้ |
| Decision evidence lifecycle | ดูแลหลักฐานของการตัดสินใจสามช่วง: ก่อน (ข้อมูลพร้อมใช้) · ระหว่าง (เหตุผล ผู้อนุมัติ ที่มาของผลโมเดล) · หลัง (เก็บเป็นความจำองค์กร) | ใบสั่งอาหาร บันทึกของหัวหน้าเชฟ และการคุยหลังปิดร้าน | อธิบาย เล่าย้อน แก้ต่าง และเรียนรู้จากการตัดสินใจได้ | แฟ้มเคลมเก็บเอกสาร ข้อเสนอ AI เหตุผล ผู้อนุมัติ ผลลัพธ์ | เก็บแค่ผลลัพธ์ ไม่เก็บเหตุผล |

**คำที่มีอยู่แล้ว:** [[glossary#EU AI Act]] · [[glossary#ISO/IEC 42001]] · [[glossary#Shadow AI]] · [[glossary#AI inventory]] · [[glossary#Non-human identity (NHI)]] · [[glossary#Least privilege (สำหรับ agent)]] · [[glossary#Segregation of Duties (SoD)]] · [[glossary#Model version pinning]] · [[glossary#Human-in-the-loop / Approval gate]] · [[glossary#Red teaming]] · [[glossary#Evals]] · [[glossary#Decision architecture]] · [[glossary#Decision rights]] · [[glossary#Decision traceability]] · [[glossary#Institutional memory]] · [[glossary#Prompt injection]]

## ทบทวนความจำ
1. หกชั้นของภาพแรก → See · Classify · Secure · Trace · Stop · Prove
2. ทำไมผู้เขียนให้เริ่มที่ Classify → ระดับความเสี่ยงของงานบอกว่าการควบคุมชั้นไหนต้องใช้
3. override rate ใกล้ 0% บอกอะไร → สัญญาณ automation bias: คนอนุมัติโดยไม่ตรวจ
4. วงจรหลักฐานการตัดสินใจสามช่วง → ก่อน: ข้อมูลพร้อม · ระหว่าง: ความถูกต้องของการตัดสิน · หลัง: ความจำองค์กร
5. องค์กรอัจฉริยะต้องทำอะไรกับการตัดสินใจได้สี่อย่าง (ภาพสอง) → อธิบาย · เล่าย้อน · แก้ต่าง · เรียนรู้

## เชื่อมโยง
- [[2026-11-19-ai-governance-map-6-layers]] · [[2026-12-02-ai-governance-risk-assurance-compliance-audit]] · [[2026-11-23-ai-governance-vs-ai-security-agents]] — governance เป็นชั้น และ assurance คือการพิสูจน์
- [[2026-11-19-decision-architecture-strategic-capability]] · [[2026-11-19-strategic-information-architecture]] — ตอนก่อนหน้าของผู้เขียนภาพสองเรื่อง decision architecture และ curation
- [[2026-11-17-ai-replayability]] — เล่าย้อนการตัดสินใจของ AI ได้
- [[2026-12-02-as-is-to-be-ai-harness-secure-rag]] — harness กลางที่ใส่ด่านนโยบายและ log ได้ในที่เดียว
- [[2026-12-02-reference-master-data-ai-standards-guardrails-privacy]] — ชั้นละการควบคุมและหลักฐาน

## ภาคผนวก
### โครงสร้างภาพ
- ภาพ 1: พื้นขาวลายจุด หัวเรื่องไล่สีม่วงชมพู แถบดำ Policy → Implementation → AI Assurance หกการ์ดสองแถว (ม่วง ชมพู ส้ม / เขียว เขียวน้ำทะเล น้ำเงิน) แต่ละการ์ดมีภาพย่อ กล่อง Solution กล่อง Evidence และป้ายมาตรฐาน แถบ Core Message ไล่สีน้ำเงินชมพู
- ภาพ 2: พื้นน้ำเงินเข้มกรอบทอง แถวบน: นิยาม EDA (ภาพหมากรุก) · แปดองค์ประกอบล้อมวงกลาง · วงจรหลักฐานสามช่วง แถวกลาง: ห่วงโซ่ ETA หกกล่อง แถวล่าง: ห้าระดับความพร้อม · บทบาทผู้นำ · Key Takeaway และลายเซ็นผู้เขียน
- สิ่งที่ภาพเพิ่มจากโพสต์: ภาพ 1 ใส่มาตรฐานอ้างอิงต่อชั้น (ISO 42001, NIST, OWASP, AI Act, IDW PS 861) ซึ่งโพสต์ไม่ได้บอก

### ตรวจข้อเท็จจริง
| ข้อความ | ผล | หลักฐาน |
|---|---|---|
| มาตรา 12, 14, 15, 26 เป็นหน้าที่ของระบบ high-risk ตั้งแต่ 2 ธ.ค. 2027 ตาม AI Omnibus (Reg. 2026/1744) | ✅ Reg. 2026/1744 ลงราชกิจจาฯ EU 24 ก.ค. 2026 · ระบบ Annex III เลื่อนเป็น 2 ธ.ค. 2027 | [Cuatrecasas](https://www.cuatrecasas.com/en/portugal/intellectual-property/art/digital-omnibus-ai-has-been-published) · [Orrick](https://www.orrick.com/ja-JP/Insights/2026/07/EU-AI-Act-Update-Digital-Omnibus-Finalizes-8-Compliance-Changes) |
| มาตรา 14 เอ่ยถึง automation bias | ✅ มาตรา 14(4)(b) ระบุชื่อไว้ | [AI Act Service Desk: Article 14](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-14) |
| มาตรา 26(6) ให้ผู้ใช้งานเก็บ log | ✅ เก็บอย่างน้อยหกเดือน เฉพาะ log ที่อยู่ในความควบคุมของตน | [AI Act Service Desk: Article 26](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-26) |
| NIST GV 1.6 = ทะเบียน AI | ✅ GOVERN 1.6: มีกลไกทำทะเบียนระบบ AI ตามลำดับความเสี่ยง | [NIST AI 100-1](https://nvlpubs.nist.gov/nistpubs/ai/nist.ai.100-1.pdf) |
| ISO 42005 ใช้จัดระดับความเสี่ยง | ✅ ISO/IEC 42005:2025 (พ.ค. 2025) เป็นแนวทางประเมินผลกระทบของระบบ AI ไม่ใช่มาตรฐานรับรอง | [ISO](https://www.iso.org/standard/42005) |
| IDW PS 861 ใช้ตรวจระบบ AI | ✅ มาตรฐานตรวจระบบ AI ของ IDW เยอรมนี ประกาศ มี.ค. 2023 อิง ISAE 3000 | [Rödl & Partner](https://www.roedl.com/insights/pruefung-ki-systeme-idw-ps-861/) |
| แปดองค์ประกอบ EDA และ ETA Canon | ℹ️ กรอบของผู้เขียนเอง ไม่มีแหล่งภายนอก | ภาพ 2 |

## ถ้อยคำจากต้นฉบับ
**ภาพ 1 (Nina Sagareishvili · IT Audit & AI Governance · As of November 2026):** AI GOVERNANCE · AI ASSURANCE · From policy to implementation. · 6 layers, each with one concrete solution and one piece of evidence · Policy (Rules, prohibitions) → Implementation (6 concrete controls) → AI Assurance (6 layers · evidence-based) · 1 SEE (AI Inventory · Shadow AI) · 2 CLASSIFY (Risk Tiering · Materiality · ★ Lever #1) · 3 SECURE (Least Privilege · Agentic AI) · 4 TRACE (Audit Trail · Model Change) · 5 STOP (Human Oversight · Automation Bias) · 6 PROVE (Evidence · Assurance) · "compliant" = proven, not felt · Criteria → Evidence → Audit · footnote: AI Act Art. 12, 14, 15, 26: obligations for high-risk systems from 2 Dec 2027 · EU AI Act incl. AI Omnibus (Reg. 2026/1744)

**ภาพ 2 (Gaitsewe Lenepa · Enterprise Transformation Leader & Architect):** YOUR DECISION ARCHITECTURE MAY BE THE MISSING LINK IN YOUR AI TRANSFORMATION · THE EIGHT BUILDING BLOCKS OF EDA: 1 Data & Digital Curation · 2 Intelligence · 3 Authority · 4 Orchestration · 5 Human–AI Collaboration · 6 Governance · 7 Execution · 8 Learning · THE DECISION EVIDENCE LIFECYCLE: Pre-Decision — Evidence Readiness · During Decision — Decision Integrity · Post-Decision — Institutional Memory · EDA IN THE ETA CANON: EIC → Data & Digital Curation → Trust Layer → EDA → Coordinated Execution → EIR · MATURITY: Fragmented → Developing → Integrated → Intelligent → Adaptive · LEADERSHIP: Boards · CEOs · Enterprise Architects

**ข้อความสำคัญจากโพสต์ (ใกล้ต้นฉบับ):**
1. `The policy is in place. The implementation isn't.` — แปล: นโยบายมีแล้ว แต่ยังไม่ได้ลงมือ
2. `rate the use case, not the tool` — แปล: จัดระดับงานที่ใช้ ไม่ใช่เครื่องมือ
3. `The system prompt is the new configuration` — แปล: system prompt คือค่าตั้งระบบแบบใหม่
4. `An override rate near 0 % is a warning sign of automation bias` — แปล: override ใกล้ศูนย์คือสัญญาณเตือน
5. `explain, reconstruct, defend and learn from its decisions` — แปล: อธิบาย เล่าย้อน แก้ต่าง และเรียนรู้จากการตัดสินใจ
- ประโยคปิดภาพ 1: "Start with classification – it decides which controls apply."
