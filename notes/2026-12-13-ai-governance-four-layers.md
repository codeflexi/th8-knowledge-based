---
title: AI governance สี่ชั้น — กฎหมาย คน วงจรชีวิต และเครื่องมือ ต้องทำงานด้วยกัน
source: Infographic "AI Governance Layers Explained" + LinkedIn post — Gautami Nadkarni (แนบโดยผู้ใช้)
source_date: unknown
captured: 2026-12-13
type: infographic
tags: [#AI-governance, #responsible-AI, #AI-risk]
related: [[2026-11-23-ai-governance-target-operating-model]], [[2026-12-08-ai-ethics-responsible-ai-governance]], [[2026-12-03-data-governance-to-ai-governance]], [[2026-12-13-active-metadata-control-plane]], [[2026-12-13-openai-azure-agentic-architecture]], [[2026-12-13-agent-control-plane-seven-capabilities]], [[2026-12-13-it-grc-governance-risk-compliance]], [[2026-12-15-grc-standards-and-controls]], [[2026-12-16-agentic-ai-governance-quick-guide]]
---

# AI governance สี่ชั้น — กฎหมาย คน วงจรชีวิต และเครื่องมือ ต้องทำงานด้วยกัน

**Replica TH8 theme:** [2026-12-13-ai-gov-layers-th8.html](../assets/2026-12-13-ai-gov-layers-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-ai-gov-layers-th8.html)

**Infographic:** [2026-12-13-ai-gov-layers-infographic.html](../assets/2026-12-13-ai-gov-layers-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-ai-gov-layers-infographic.html)

## คำถาม
เมื่อ AI ตัดสินใจลำเอียง ทำข้อมูลรั่ว หรือทำสิ่งที่ไม่ได้รับอนุญาต ใครรับผิดชอบ ใครเข้าไปหยุด และมีอะไรกันไว้ก่อนแล้วบ้าง

## เข้าใจใน 2 นาที
**ฉาก (ตัวอย่างสมมติ):** ธนาคารแห่งหนึ่งใช้ model ช่วยเสนอวงเงินบัตรเครดิต สามเดือนต่อมามีลูกค้าร้องเรียนว่าคนในบางจังหวัดได้วงเงินต่ำกว่าคนรายได้ใกล้เคียงกันในกรุงเทพฯ ผู้บริหารถามสามคำถามพร้อมกัน: ทำผิดเกณฑ์ไหม ใครเป็นเจ้าของ model นี้ และหยุดได้เร็วแค่ไหน ถ้าธนาคารมีแค่ "นโยบาย AI" ในแฟ้ม คำตอบจะช้าและไม่ตรงกัน ถ้ามี governance ครบสี่ชั้น จะรู้ว่าเกณฑ์ที่ใช้อ้างอิงคืออะไร (ชั้นกฎ) ใครเป็นเจ้าของความเสี่ยง (ชั้นองค์กร) ผล bias test ก่อนปล่อยเป็นอย่างไร และ drift monitoring เตือนเมื่อไร (ชั้นวงจรชีวิต) และดึง log ย้อนดูได้ว่าแต่ละคำตัดสินใช้ model เวอร์ชันไหน (ชั้นเครื่องมือ)

**แก่น:** Gautami Nadkarni เสนอว่า AI governance เป็นระบบของคน นโยบาย กระบวนการ และเทคโนโลยีที่ทำงานด้วยกัน มีสี่ชั้น: กฎเกณฑ์ภายนอก · โครงสร้างองค์กร · การควบคุมตลอดวงจรชีวิต · เครื่องมือ องค์กรที่ได้ประโยชน์จาก AI คือองค์กรที่ขยายได้อย่างรับผิดชอบ ไม่ใช่แค่ deploy เร็ว

### 3 เรื่องที่ต้องจำ
1. **ชั้นบนบอกว่า "ต้องทำอะไร" และ "ใครรับผิด"** — ชั้นกฎ: EU AI Act (ระดับความเสี่ยง การใช้ที่ห้าม หน้าที่ของ GPAI กฎ high-risk) · NIST AI RMF (Govern, Map, Measure, Manage) · ISO/IEC 42001 (ระบบบริหาร AI) · กฎเฉพาะอุตสาหกรรมและความเป็นส่วนตัว ชั้นองค์กร: บอร์ด (risk appetite, accountability) · AI council (รับ use case, จัดระดับความเสี่ยง, นโยบาย, ข้อยกเว้น) · risk owners (กฎหมาย ความเป็นส่วนตัว compliance model risk) · builders ในฉาก: model วงเงินเป็น use case ความเสี่ยงสูง มีเจ้าของความเสี่ยงชัด
2. **ชั้นวงจรชีวิตคุมตั้งแต่ข้อมูลถึง runtime** — data (lineage, consent, คุณภาพ, ข้อมูลอ่อนไหว) → model (bias test, validation, explainability) → deployment (approval gate, canary, rollback plan) → runtime (drift monitoring, human oversight, incident response) ในฉาก: bias test แยกตามจังหวัดควรทำก่อนปล่อย และ drift monitoring ควรเตือนก่อนลูกค้าร้องเรียน
3. **ชั้นเครื่องมือทำให้ตรวจย้อนและหยุดได้จริง** — model registry และ version control · guardrails (input/output filter, สิทธิ์ใช้ tool) · red teaming (jailbreak, prompt injection, data leakage) · audit log (ใคร ทำอะไร เมื่อไร, prompt และ response) ในฉาก: log บอกได้ว่าคำตัดสินที่ถูกร้องเรียนใช้ model v2.3 ที่ผ่านการอนุมัติเมื่อไร

### เล่าต่อใน 1 นาที
"AI governance ไม่ใช่เอกสารในแฟ้ม compliance มีสี่ชั้น ชั้นแรกคือกฎ เช่น EU AI Act, NIST AI RMF, ISO 42001 ชั้นสองคือคน บอร์ดกำหนดความเสี่ยงที่รับได้ AI council คัดกรอง use case มีเจ้าของความเสี่ยง และทีมพัฒนา ชั้นสามคือการคุมตลอดวงจร ตั้งแต่ข้อมูล model การปล่อย จนถึงตอนใช้งานจริง ชั้นสี่คือเครื่องมือ registry, guardrails, red teaming และ audit log ตัวอย่างคือ model วงเงินบัตรที่ถูกร้องเรียนว่าลำเอียง ถ้ามีครบสี่ชั้น เราตอบได้ทันทีว่าผิดเกณฑ์ไหม ใครรับผิด และหยุดอย่างไร"

### ทำพรุ่งนี้
เลือก AI หนึ่งตัวที่ใช้อยู่ แล้วตอบสี่คำถาม: อ้างเกณฑ์ไหน · ใครเป็นเจ้าของความเสี่ยง · ปิดหรือย้อนเวอร์ชันได้ภายในกี่นาที · log ย้อนดูได้ไหม

## เจาะลึก

### สี่ชั้นในภาพ
| ชั้น | กลุ่ม | รายการในภาพ |
|---|---|---|
| Regulation | EU AI Act · NIST AI RMF · ISO/IEC 42001 · Sector rules | risk tiers, prohibited uses, GPAI duties, high-risk rules · govern/map/measure/manage · AI management system, impact assessment, risk assessment · การเงิน ภาครัฐ สุขภาพ ความเป็นส่วนตัว (GDPR) |
| Organization | Board · AI council · Risk owners · Builders | risk appetite, strategic oversight, accountability, policy approval · intake, tiering, policies, exceptions · legal & privacy, model risk, compliance · data scientists, ML engineers, product teams, model cards |
| Lifecycle control | Data · Model · Deployment · Runtime | lineage, consent, quality, sensitive data · bias & fairness, explainability, validation, evals · approval gates, canary, rollback, pipelines · drift, human oversight, incident response, monitoring |
| Tooling | Model registry · Guardrails · Red teaming · Audit logs | version control, lineage tracking, approval status · input/output filters, tool permissions · jailbreak, prompt injection, data leakage · who/what/when, prompt & response logs, audit evidence |

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| AI governance isn't a document in a compliance folder | ทดสอบง่าย ๆ คือ มีจุดไหนบ้างที่ governance "หยุด" งานได้จริง (ความเห็น) |
| Win by scaling responsibly, not deploying fastest | governance ที่ดีทำให้ปล่อยได้เร็วขึ้น เพราะเกณฑ์ชัดตั้งแต่ต้น (ความเห็น) |

### มุมวิพากษ์
- ภาพติดป้าย "Google Cloud" กับเครื่องมือหลายจุด (Model Armor, SAIF, Agent Platform, Security Command Center) ชั้นเครื่องมือจึงเอนไปทางผู้ให้บริการรายเดียว แนวคิดใช้ได้กับทุกแพลตฟอร์ม
- กรอบกฎในภาพเป็นของยุโรปและสหรัฐฯ องค์กรไทยต้องดูเกณฑ์ของผู้กำกับในประเทศและอุตสาหกรรมของตัวเองด้วย (ความเห็น)
- EU AI Act เลื่อนกำหนดการของกฎ high-risk ออกไปแล้ว (ดูตรวจข้อเท็จจริง) ภาพไม่ได้บอกเรื่องเวลา
- ข้อดี: แยก "ใครรับผิด" ออกจาก "ควบคุมอย่างไร" และ "ใช้เครื่องมืออะไร" ชัด

### นำไปใช้
- **บอร์ด / คณะกรรมการความเสี่ยง** · ตัดสิน risk appetite ของ AI · วัดจำนวน use case ความเสี่ยงสูงที่มีเจ้าของชัด (ต้องวัดก่อน)
- **AI council** · ตัดสินการจัดระดับความเสี่ยงและข้อยกเว้น · วัดเวลาตั้งแต่รับ use case ถึงตัดสิน
- **ทีม MLOps / platform** · ตัดสิน gate และ log ที่บังคับ · วัดเวลาย้อนเวอร์ชันเมื่อเกิดเหตุ

### คนฟังอาจถาม
1. NIST AI RMF กับ ISO/IEC 42001 ต่างกันอย่างไร → NIST เป็นกรอบสมัครใจสี่ฟังก์ชัน ISO 42001 เป็นมาตรฐานระบบบริหารที่ขอรับรองได้
2. องค์กรเล็กต้องมี AI council ไหม → อาจเป็นกลุ่มเล็กข้ามหน่วยที่ประชุมตามรอบ แต่ต้องมีคนตัดสินและบันทึกเหตุผล (ความเห็น)
3. Red teaming ต่างจาก eval อย่างไร → eval วัดว่าทำงานถูกตามที่ตั้งใจ red teaming จงใจหาทางทำให้ระบบพังหรือรั่ว

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| AI council | คณะทำงานข้ามหน่วยที่รับ use case จัดระดับความเสี่ยง และอนุมัตินโยบายหรือข้อยกเว้น | ด่านคัดกรองก่อนเริ่ม | ตัดสินเร็วและสม่ำเสมอ | จัด model วงเงินเป็นความเสี่ยงสูง | กลายเป็นคอขวดเพราะทุกเรื่องต้องเข้าที่ประชุม |
| Risk appetite (AI) | ระดับความเสี่ยงจาก AI ที่บอร์ดยอมรับได้ | เส้นที่บอกว่ารับได้แค่ไหน | ใช้ตัดสิน use case ได้โดยไม่ต้องถามบอร์ดทุกครั้ง | ห้าม AI ตัดสินปฏิเสธสินเชื่อเองทั้งหมด | เขียนกว้างจนใช้ตัดสินไม่ได้ |
| Approval gate | จุดที่ต้องมีผู้มีอำนาจอนุมัติก่อน model ไปขั้นต่อไป | ประตูที่ต้องมีคนเซ็น | กันของที่ยังไม่พร้อมขึ้น production | ผล bias test ต้องผ่านก่อนปล่อย | อนุมัติตามแบบฟอร์มโดยไม่ดูผลทดสอบ |
| Rollback plan | แผนย้อนกลับไปเวอร์ชันก่อนหน้าเมื่อเกิดปัญหา | ปุ่มถอยกลับ | จำกัดความเสียหายเมื่อ model พัง | กลับไป v2.2 ภายใน 15 นาที | มีแผนแต่ไม่เคยซ้อม |

[[glossary#EU AI Act]] · [[glossary#NIST AI RMF]] · [[glossary#ISO/IEC 42001]] · [[glossary#Red teaming]] · [[glossary#Model registry]]

## ทบทวนความจำ
1. AI governance สี่ชั้นมีอะไร → กฎเกณฑ์ · องค์กร · การควบคุมตลอดวงจรชีวิต · เครื่องมือ
2. NIST AI RMF มีสี่ฟังก์ชันอะไร → Govern · Map · Measure · Manage
3. ชั้นองค์กรมีใครบ้าง → บอร์ด · AI council · risk owners · builders
4. ชั้นวงจรชีวิตแบ่งเป็นช่วงอะไร → data · model · deployment · runtime
5. ชั้นเครื่องมือมีอะไร → model registry · guardrails · red teaming · audit logs

## เชื่อมโยง
- [[2026-11-23-ai-governance-target-operating-model]] — สามแนวป้องกันและสิทธิ์ตัดสินของ AI governance
- [[2026-12-08-ai-ethics-responsible-ai-governance]] — ethics vs responsible AI vs governance
- [[2026-12-03-data-governance-to-ai-governance]] — ต่อยอดจาก data governance
- [[2026-12-13-active-metadata-control-plane]] — governance ที่หยุด pipeline ได้จริง
- [[2026-12-13-openai-azure-agentic-architecture]] — governance สี่ชั้น
- [[2026-12-13-agent-control-plane-seven-capabilities]] — สี่ชั้นของ AI governance
- [[2026-12-13-it-grc-governance-risk-compliance]] — governance ด้าน AI
- [[2026-12-15-grc-standards-and-controls]] — เติมมาตรฐานเฉพาะ AI ที่ภาพนี้ไม่มี
- [[2026-12-16-agentic-ai-governance-quick-guide]] — กฎ มาตรฐาน control แบบสี่ชั้น

## ภาคผนวก
### โครงสร้างภาพ
พื้นขาวอมเขียวอ่อน หัวไล่สีเขียว-ม่วง "AI Governance Layers Explained" · กลางภาพมีรางสองเส้นและวงกลม AI · ซ้ายบน Regulation Layers (กล่องน้ำเงินเข้มสี่กล่อง แต่ละกล่องมีการ์ดขาวสี่ใบ) · ขวาบน Organization Layers · ซ้ายล่าง Lifecycle Control Layers (กล่องม่วงอ่อน) · ขวาล่าง Tooling Layers · การ์ดบางใบมีป้าย Google Cloud · ท้ายภาพมีรูปและชื่อผู้เขียน

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง |
|---|---|---|
| EU AI Act มีกฎ high-risk; กำหนดการถูกเลื่อน: ระบบ high-risk แบบ stand-alone เริ่ม 2 ธ.ค. 2027 และที่ฝังในผลิตภัณฑ์เริ่ม 2 ส.ค. 2028 (ข้อตกลงชั่วคราว 7 พ.ค. 2026) | ✅ ยืนยัน (การประกาศใช้อย่างเป็นทางการยืนยันได้จากแหล่งเดียว) | [European Parliament Legislative Train](https://www.europarl.europa.eu/legislative-train/package-digital-package/file-digital-omnibus-on-ai) · [Gibson Dunn](https://www.gibsondunn.com/eu-ai-act-omnibus-agreement-postponed-high-risk-deadlines-and-other-key-) · [Hogan Lovells](https://www.hoganlovells.com/en/publications/eu-legislators-agree-to-delay-for-highrisk-ai-rules) |
| NIST AI RMF มีสี่ฟังก์ชัน Govern/Map/Measure/Manage | ⚠️ ไม่ได้ตรวจในรอบนี้ (มีในอภิธานศัพท์เดิม) | [[glossary#NIST AI RMF]] |

## ถ้อยคำจากต้นฉบับ
- หัว: "AI Governance Layers Explained" · "How regulation, people, lifecycle controls and tooling work together to keep enterprise AI accountable."
- Regulation Layers: EU AI Act (Risk Tiers · Prohibited Uses · GPAI Model Duties · High-Risk Rules) · NIST AI RMF (Govern · Measure · Map · Manage) · ISO/IEC 42001 (AI Management System · Impact Assessment · Risk Assessment · Google Cloud ISO 42001 Certified) · Sector Rules (Financial Services · Public Sector · Healthcare · Data Privacy (GDPR))
- Organization Layers: Board (Risk Appetite · Strategic Oversight · Accountability · Policy Approval) · AI Council (Use-Case Intake · Risk Tiering · Policies & Standards · Exceptions) · Risk Owners (Legal & Privacy · Model Risk · Compliance · Google Cloud Secure AI Framework (SAIF)) · Builders (Data Scientists · ML Engineers · Product Teams · Model Cards)
- Lifecycle Control Layers: Data (Lineage · Consent & Rights · Quality Checks · Google Cloud Sensitive Data Protection) · Model (Bias & Fairness Tests · Explainability · Model Validation · Google Cloud Agent Platform Evals) · Deployment (Approval Gates · Canary Rollout · Rollback Plan · Google Cloud Agent Platform Pipelines) · Runtime (Drift Monitoring · Human Oversight · Incident Response · Google Cloud Model Monitoring)
- Tooling Layers: Model Registry (Version Control · Lineage Tracking · Approval Status · Google Cloud Agent Platform Model Registry) · Guardrails (Input Filters · Output Filters · Tool Permissions · Google Cloud Model Armor) · Red Teaming (Jailbreak Testing · Prompt Injection · Data Leakage · Google Cloud Security Command Center) · Audit Logs (Who, What, When · Prompt & Response Logs · Audit Evidence · Google Cloud Cloud Audit Logs)
- ท้าย: "Follow For More Insights on Tech and Enterprise AI" · Gautami Nadkarni
- คำพูดเด่นจากโพสต์: "AI governance isn't a document that sits in a compliance folder."
