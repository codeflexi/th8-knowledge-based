---
title: AI Governance Target Operating Model — สิทธิ์ตัดสินใจ สามแนว และเจ้าของ control
source: "AI Governance Target Operating Model (TOM): Decision Rights, Three Lines Accountability & Control Ownership" — ซีรีส์ AI Governance in Practice ตอนที่ 30 (infographic + โพสต์ LinkedIn) — ผู้เขียนไม่ระบุในข้อความที่ได้รับ — ไม่มีลิงก์
source_date: unknown
captured: 2026-11-23
type: infographic
tags: [#ai-governance, #operating-model, #three-lines, #raci, #audit]
related: [[2026-11-12-ai-governance-raci-who-owns-ai]], [[2026-11-18-six-layers-ai-governance]], [[2026-11-23-governance-stack-reliable-ai-agents]], [[2026-11-23-zero-trust-ai-agents-reference]], [[2026-11-23-board-questions-architecture-spectrum]], [[2026-11-18-ai-governance-architecture-discipline]], [[2026-11-23-ai-data-lineage-provenance-trust]], [[2026-11-23-adding-ai-vs-redesigning-workflow]], [[2026-11-23-gartner-boat-orchestration]], [[2026-12-02-ai-governance-risk-assurance-compliance-audit]], [[2026-12-08-ai-ethics-responsible-ai-governance]], [[2026-12-08-enterprise-ai-cheat-sheet-six-frameworks]], [[2026-12-13-ai-governance-four-layers]]
---

# AI Governance Target Operating Model — สิทธิ์ตัดสินใจ สามแนว และเจ้าของ control

**Infographic:** [ai-governance-target-operating-model.html](../assets/ai-governance-target-operating-model.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

**Replica:** [ai-governance-target-operating-model-replica.html](../assets/ai-governance-target-operating-model-replica.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

<!-- ═══ ชั้น 1: สรุปหน้าเดียว ═══ -->
## สรุปหน้าเดียว
**แก่นในประโยคเดียว:** นโยบายกับคณะกรรมการยังไม่ใช่ AI governance ต้องมีโมเดลการทำงานที่บอกว่าใครเป็นเจ้าของความเสี่ยง ใครตัดสินใจ ใครท้วงติง และใครตรวจอิสระ แล้วผูกทั้งหมดเข้ากับประตูตลอดวงจรชีวิตของ AI และหลักฐานที่ตรวจสอบได้

**ภาพเปรียบ:** เหมือนร้านอาหารในห้าง เจ้าของร้านรับผิดชอบความสะอาดและรสชาติเอง (แนว 1) ฝ่ายอาคารของห้างตั้งมาตรฐานและสุ่มตรวจ (แนว 2) และกรมอนามัยเข้าตรวจแบบอิสระเป็นรอบ (แนว 3) ถ้าเจ้าของร้านคิดว่าความสะอาดเป็นหน้าที่ของห้าง ร้านก็สกปรก

**จำ 3 ข้อ**
1. **สามแนว สามหน้าที่** — แนว 1 (ธุรกิจและเทคโนโลยี) เป็นเจ้าของและดำเนินการ · แนว 2 (Risk, Compliance, AI Governance) กำกับและท้วงติง · แนว 3 (Internal Audit) ให้ความเชื่อมั่นอย่างอิสระ · ความเป็นเจ้าของความเสี่ยงอยู่ที่แนว 1 เสมอ
2. **สิทธิ์ตัดสินใจตามระดับความเสี่ยง และ 5 ประตู** — เรื่องความเสี่ยงต่ำให้เจ้าของธุรกิจอนุมัติ ความเสี่ยงสูง ข้อยกเว้น และการเปลี่ยนแปลงสำคัญต้องยกระดับ · G1 รับเรื่อง → G2 ออกแบบ → G3 ตรวจรับ → G4 ใช้งาน → G5 ทบทวน
3. **ตรวจสอบได้ด้วยหลักฐาน** — RACI ที่ชัด บันทึกการอนุมัติ การตัดสินใจเรื่องความเสี่ยง เจ้าของ control หลักฐานการทดสอบ บันทึกการยกระดับ และการติดตามแก้ไข

**คำช่วยจำ:** "ใครเป็นเจ้าของ · ใครตัดสิน · ใครพิสูจน์"

**ภาพรวมเป็นขั้นตอน:** G1 รับเรื่องและจัดระดับความเสี่ยง → G2 ออกแบบ control → G3 ทดสอบและอนุมัติ → G4 ปล่อยใช้งานพร้อมเฝ้าดู → G5 ทบทวน ปรับ หรือเลิกใช้ (เหตุผิดปกติระหว่างทาง: Trigger → Assess → Escalate → Decide → Close & Learn)

**Think on Your Feet (60–90 วินาที)** — โครง: ปัญหา → สาเหตุ → ทางแก้
> หลายองค์กรมีนโยบาย AI และมีคณะกรรมการแล้ว แต่พอผู้ช่วย AI ตอบลูกค้าผิด ไม่มีใครตอบได้ว่าใครเป็นเจ้าของ ปัญหาคือนโยบายไม่ได้บอกว่าใครทำอะไร ทางแก้คือโมเดลสามแนว แนวแรกคือฝ่ายธุรกิจและไอทีที่เป็นเจ้าของ use case และดูแล control แนวที่สองคือฝ่ายความเสี่ยงและ AI governance ที่ตั้งมาตรฐานและท้วงติง แนวที่สามคือตรวจสอบภายในที่ตรวจอย่างอิสระ จากนั้นผูกกับ 5 ประตูตั้งแต่รับเรื่องถึงทบทวน และเก็บหลักฐานทุกประตู ถ้าวันนี้ AI ขององค์กรคุณทำผิด คุณรู้ไหมว่าใครเป็นเจ้าของ

**ทำพรุ่งนี้ได้เลย:** เลือก AI use case ที่ใช้งานอยู่หนึ่งตัว แล้วเขียนชื่อคนจริงลงในสามช่อง: เจ้าของความเสี่ยง (แนว 1) ผู้ท้วงติง (แนว 2) และผู้ตรวจอิสระ (แนว 3)

**⚠️ ข้อควรระวัง:** ตาราง RACI ในภาพขัดกับหลักของตัวเองหลายแถว (บางแถวไม่มี A บางแถวมี A สองคน และให้แนว 2 เป็น A ในงานที่ควรเป็นของแนว 1) ใช้เป็นตัวอย่างโครง ไม่ควรลอกไปใช้ตรง ๆ · ภาพอ้าง EU AI Act มาตรา 17 ว่าเรื่อง monitoring แต่มาตรา 17 คือระบบบริหารคุณภาพ ส่วน post-market monitoring คือมาตรา 72

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## ต้นฉบับพูดว่า vs ตีความ
**ตอบคำถาม:** จะเปลี่ยนนโยบาย AI governance เป็นการทำงานจริงที่มีเจ้าของและตรวจสอบได้อย่างไร · **ทำไมตอนนี้:** AI เข้าสู่งานจริงในหลายหน่วยงาน และกฎหมายอย่าง EU AI Act เรียกร้องหลักฐาน ไม่ใช่แค่เอกสารนโยบาย

| ต้นฉบับพูดว่า | เราตีความว่า |
|---|---|
| AI governance ต้องมีมากกว่านโยบายและคณะกรรมการ | ตัววัดคือบอกชื่อเจ้าของได้ทุก use case ไม่ใช่จำนวนนโยบาย |
| คณะกรรมการท้วงหรืออนุมัติได้ตามอำนาจ แต่ความเป็นเจ้าของความเสี่ยงยังอยู่ที่แนว 1 | คณะกรรมการอนุมัติแล้ว ไม่ได้แปลว่าความรับผิดย้ายไปที่คณะกรรมการ |
| อำนาจตัดสินใจต้องสะท้อนระดับความเสี่ยง | ต้องมีเกณฑ์จัดระดับตั้งแต่ G1 ไม่อย่างนั้นทุกเรื่องจะไหลไปคณะกรรมการจนช้า (อนุมาน) |
| ตรวจสอบได้เพราะมี RACI บันทึกอนุมัติ หลักฐานทดสอบ และบันทึกการยกระดับ | หลักฐานต้องเกิดขึ้นเองระหว่างทำงาน ไม่ใช่รวบรวมย้อนหลังตอนถูกตรวจ (ความเห็น) |
| ตัวอย่างผู้ช่วย AI ฝ่ายบริการ: ธุรกิจเป็นเจ้าของ เทคโนโลยีดูแล control GRC กำกับ Internal Audit ตรวจอิสระ | แบ่งแนว 1 เป็นสองฝ่าย: ธุรกิจเป็นเจ้าของผลลัพธ์ เทคโนโลยีเป็นเจ้าของการดำเนินงานของ control |

## หลักการสำคัญ
1. **เจ้าของความเสี่ยงคือคนที่ได้ประโยชน์จาก use case** — เพราะเขาตัดสินใจเรื่อง trade-off ได้จริง
2. **แนว 2 ท้วงได้ แต่ไม่ควรเป็นเจ้าของงาน** — ถ้าแนว 2 เป็นคนทำ ก็ไม่มีใครท้วงงานนั้น
3. **อำนาจตัดสินใจตามความเสี่ยง** — เรื่องเล็กไม่ควรขึ้นคณะกรรมการ เรื่องใหญ่ไม่ควรจบที่เจ้าของธุรกิจ
4. **ทุกประตูต้องทิ้งหลักฐาน** — ประตูที่ไม่มีบันทึก เท่ากับไม่มีประตู

## เฟรมเวิร์ก
**สามชั้นของ TOM (จากภาพ):** Governance Layer (Council, Policies, Risk Appetite, Decision Rights) · Operating Layer (Use Cases, Controls, Monitoring, Change, Incidents) · Assurance Layer (Compliance, Control Testing, Internal Audit)

**สามแนว:**
| แนว | ใคร | หน้าที่หลักเรื่อง AI |
|---|---|---|
| 1 | Business & Technology (เป็นเจ้าของและดำเนินการ) | เป็นเจ้าของ use case และผลลัพธ์ · ทำและดูแล control · เฝ้าดูผล ความเสี่ยง และปัญหา |
| 2 | Risk, Compliance & AI Governance (กำกับและท้วงติง) | ตั้งนโยบาย มาตรฐาน และ risk appetite · ท้วงการประเมินความเสี่ยงและการออกแบบ control · กำกับเรื่องกฎหมายและจริยธรรม |
| 3 | Internal Audit (ให้ความเชื่อมั่นอย่างอิสระ) | ประเมินการออกแบบและประสิทธิผลอย่างอิสระ · ทดสอบ control สำคัญ · รายงานผล ช่องว่าง และข้อเสนอแนะ |

**5 ประตู:** G1 Intake & Assessment (ความต้องการธุรกิจ ระดับความเสี่ยงเบื้องต้น ไป/ไม่ไป) → G2 Design & Readiness (control ข้อกำหนดข้อมูลและโมเดล ตรวจ compliance) → G3 Validation & Approval (ทดสอบ bias ความปลอดภัย ประสิทธิภาพ ยอมรับความเสี่ยง อนุมัติโดยผู้มีอำนาจ) → G4 Deploy & Operate (ปล่อยพร้อม control เฝ้าดู จัดการเหตุ คุมการเปลี่ยนแปลง) → G5 Review & Renew (ทบทวนผลและความเสี่ยง ประสิทธิผลของ control ใช้ต่อ ปรับ หรือเลิก)

**เส้นทางยกระดับ:** Trigger (control พัง ข้อมูลรั่ว ปัญหาสำคัญ ข้อกังวลด้านกฎหมาย) → Assess (ผลกระทบ ความรุนแรง กักไว้ก่อน) → Escalate (ไปผู้มีอำนาจ เช่น AI Council หรือ Risk Committee พร้อมบทวิเคราะห์) → Decide (อนุมัติ ลดความเสี่ยง จำกัด หรือระงับ) → Close & Learn (ปรับ control บันทึก และแบ่งปันบทเรียน)

**ตรวจความสม่ำเสมอของ RACI ในภาพ (ความเห็น — หลัก RACI ทั่วไป: ทุกแถวมี A หนึ่งคน และมี R อย่างน้อยหนึ่งคน):**
| ตาราง · แถว | ในภาพ | ปัญหา |
|---|---|---|
| Decision Rights · Propose new AI use case | R C C I | ไม่มี A |
| Decision Rights · Approve low-risk use case | A C C I | ไม่มี R (A ทำเองก็ได้ แต่ควรเขียนให้ชัด) |
| Decision Rights · Suspend / decommission | R C A A | มี A สองคน (Risk/Compliance และ Council) |
| RACI · AI use-case intake & screening | BIZ R · GRC **A** | แนว 2 เป็น A ขัดกับหลักที่ว่าแนว 1 เป็นเจ้าของ |
| RACI · Deployment approval | BIZ R · GRC **A** | เช่นเดียวกัน และขัดกับตาราง Decision Rights ที่ให้ Business หรือ Council อนุมัติ |
| RACI · Ongoing monitoring & reporting | R R C I | ไม่มี A |

## วิเคราะห์ 5 มุม
- **ธุรกิจ:** เจ้าของธุรกิจต้องยอมรับว่าความเสี่ยงของ AI เป็นของตัวเอง ไม่ใช่ของไอทีหรือคณะกรรมการ
- **กระบวนการ:** 5 ประตูต้องฝังในกระบวนการอนุมัติโครงการและ change management ที่มีอยู่ ไม่ใช่เพิ่มกระบวนการคู่ขนาน
- **คน:** แนว 2 ต้องมีทักษะ AI พอที่จะท้วงได้จริง แนว 3 ต้องรู้วิธีทดสอบ control ของ AI
- **ถ้าทำได้ จะเห็นอะไรเปลี่ยน:** เมื่อเกิดเหตุ AI ตอบผิด ระบุเจ้าของ หลักฐาน และการตัดสินใจได้ภายในชั่วโมง ไม่ใช่สัปดาห์

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Control ownership | การระบุชื่อเจ้าของ control แต่ละตัว พร้อมหลักฐานว่า control ทำงาน | ทุกถังดับเพลิงมีป้ายชื่อคนดูแลและวันที่ตรวจ | ตอบผู้ตรวจได้ทันทีว่า control ไหนใครดูแล | Bias testing เจ้าของคือ AI Governance หลักฐานคือผลทดสอบและบันทึกการแก้ | เจ้าของเป็นชื่อหน่วยงาน ไม่ใช่ชื่อคน |
| Audit evidence (AI) | บันทึกที่พิสูจน์ว่า control ถูกออกแบบและทำงานจริง | ใบเสร็จและสมุดบัญชีที่ใช้ยืนยันรายจ่าย | ลดเวลาและต้นทุนเวลาถูกตรวจ | data lineage, access log, validation report, approval record | สร้างหลักฐานย้อนหลังตอนถูกตรวจ |
| Risk-tiered decision authority | การให้อำนาจอนุมัติต่างกันตามระดับความเสี่ยงของ use case | วงเงินอนุมัติของผู้จัดการแต่ละระดับ | เร็วในเรื่องเล็ก รัดกุมในเรื่องใหญ่ | ความเสี่ยงต่ำ เจ้าของธุรกิจอนุมัติ ความเสี่ยงสูง Council อนุมัติ | ไม่มีเกณฑ์จัดระดับ ทุกเรื่องขึ้น Council |

**คำที่มีอยู่แล้ว:** [[glossary#Target Operating Model (TOM) / Value case]] · [[glossary#Three lines model]] — IIA ปรับจาก Three Lines of Defense เป็น Three Lines Model ปี 2020 · [[glossary#RACI]] · [[glossary#Decision rights]] · [[glossary#Governance gate]] · [[glossary#Escalate (risk response)]] · [[glossary#ISO/IEC 42001]] · [[glossary#NIST AI RMF]] · [[glossary#EU AI Act]]

## มุมวิพากษ์
- ตาราง RACI ในภาพขัดกับข้อความในโพสต์เอง โพสต์บอกว่าแนว 1 เป็นเจ้าของความเสี่ยง แต่ RACI ให้ GRC (แนว 2) เป็น A ในการรับเรื่อง ประเมินความเสี่ยง และอนุมัติการใช้งาน
- ภาพจับคู่ EU AI Act มาตรา 9, 14, 17 กับ "risk management, human oversight, monitoring & governance" มาตรา 17 คือระบบบริหารคุณภาพ ส่วน post-market monitoring อยู่มาตรา 72 และข้อบังคับเหล่านี้ใช้กับผู้ให้บริการระบบ high-risk ไม่ใช่ทุก AI
- ไม่มีขนาดองค์กร องค์กรไทยขนาดกลางอาจไม่มีแนว 3 ที่เข้าใจ AI ต้องใช้ผู้ตรวจภายนอก (อนุมาน)
- 5 ประตูไม่บอกเวลาที่แต่ละประตูควรใช้ ถ้าไม่มีกรอบเวลา governance จะกลายเป็นคอขวด (เหมือนปัญหา ARB ในโน้ต EA)
- ไม่มีส่วนของ AI ที่ซื้อจากภายนอก (vendor AI, copilot ใน SaaS) ซึ่งมักไม่ผ่าน G1

## นำไปใช้
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง (รวมการไม่ทำ) | ตัวชี้วัด (baseline) |
|---|---|---|---|
| ระบุชื่อเจ้าของความเสี่ยง (แนว 1) ทุก AI use case | CEO / COO มอบหมาย | ไม่ทำ: เกิดเหตุแล้วโยนกัน | % use case ที่มีชื่อเจ้าของ (ต้องวัด baseline ก่อน) |
| เกณฑ์จัดระดับความเสี่ยงที่ G1 และอำนาจอนุมัติตามระดับ | Head of AI Governance | ทุกเรื่องขึ้น Council จนช้า | เวลาเฉลี่ยตั้งแต่ G1 ถึง G4 ตามระดับความเสี่ยง |
| แก้ RACI ให้ทุกแถวมี A หนึ่งคนจากแนวที่ถูก | AI Governance + Internal Audit | ความรับผิดไม่ชัดตอนเกิดเหตุ | จำนวนแถวที่ผ่านเช็ก "หนึ่ง A" |
| ให้หลักฐานเกิดจากระบบ (log, approval record) | CTO + AI Governance | หลักฐานสร้างย้อนหลัง ไม่น่าเชื่อถือ | % control ที่มีหลักฐานอัตโนมัติ |

**ตัวอย่างในบริบทไทย (สมมติ):** agent กระทบยอดระหว่างกันในเครือ ERP (จากโน้ตคำถามบอร์ด) · แนว 1: Group Financial Controller เป็นเจ้าของความเสี่ยง ทีมไอทีดูแล AI gateway และสิทธิ์ · แนว 2: AI Governance ท้วงเกณฑ์จับคู่และวงเงินที่ต้องให้คนอนุมัติ · แนว 3: Internal Audit สุ่มรายการที่ agent จับคู่แล้วเทียบกับหลักฐาน · ประตู: G3 คือ shadow 2 รอบปิดงบ G4 คือเปิดให้ช่วยคน G5 คือทบทวนก่อนให้จับคู่เองในเกณฑ์

## เล่าต่อ
- **ถาม (เข้าใจ):** ต่างจากการมี AI Committee อย่างเดียวอย่างไร → **ตอบ:** คณะกรรมการตัดสินบางเรื่อง แต่ TOM บอกว่าใครเป็นเจ้าของทุกเรื่อง ใครท้วง ใครตรวจ และเก็บหลักฐานที่ไหน
- **ถาม (ท้าทาย):** ทำครบทั้งสามแนวกับ 5 ประตู ไม่ช้าเกินไปหรือ → **ตอบ:** ช้าถ้าทุกเรื่องผ่านทุกประตูเท่ากัน จึงต้องจัดระดับความเสี่ยงที่ G1 เรื่องเสี่ยงต่ำใช้ประตูแบบย่อ
- **ถาม (เริ่มยังไง):** องค์กรที่ยังไม่มีอะไรเลย เริ่มตรงไหน → **ตอบ:** ทำทะเบียน AI use case พร้อมชื่อเจ้าของ แล้วใช้ G1 กับทุก use case ใหม่ ที่เหลือค่อยเพิ่มตามความเสี่ยง

## ทบทวนความจำ
1. สามแนวของ AI governance คือใคร ทำอะไร → แนว 1 ธุรกิจและไอที เป็นเจ้าของและดำเนินการ · แนว 2 Risk/Compliance/AI Governance กำกับและท้วงติง · แนว 3 Internal Audit ตรวจอิสระ
2. 5 ประตูตามวงจรชีวิตคืออะไร → G1 รับเรื่อง · G2 ออกแบบ · G3 ตรวจรับและอนุมัติ · G4 ใช้งาน · G5 ทบทวน
3. คณะกรรมการอนุมัติแล้ว ความเป็นเจ้าของความเสี่ยงย้ายไปไหม → ไม่ย้าย ยังอยู่ที่แนว 1
4. RACI ที่ดีต้องมีอะไรทุกแถว → A หนึ่งคน และ R อย่างน้อยหนึ่งคน
5. EU AI Act มาตรา 17 ว่าด้วยอะไร → ระบบบริหารคุณภาพของผู้ให้บริการ high-risk (post-market monitoring คือมาตรา 72)

## เชื่อมโยง
- [[2026-11-12-ai-governance-raci-who-owns-ai]] — RACI ของ AI แบบละเอียด ใช้ตรวจ RACI ในภาพนี้
- [[2026-11-18-six-layers-ai-governance]] — ชั้นของ AI governance เทียบกับ 3 ชั้นของ TOM
- [[2026-11-23-governance-stack-reliable-ai-agents]] — governance stack ระดับ agent อยู่ใน Operating Layer ของ TOM
- [[2026-11-23-zero-trust-ai-agents-reference]] — 6 control ของ Zero Trust คือ control ที่แนว 1 ดำเนินการและแนว 3 ทดสอบ
- [[2026-11-23-board-questions-architecture-spectrum]] — คำถามบอร์ดข้อ 11 ตอบได้ด้วย decision rights และ approval records ของ TOM
- [[2026-11-18-ai-governance-architecture-discipline]] — AI governance เป็นงานออกแบบ ไม่ใช่งานเอกสาร
- [[2026-11-23-ai-data-lineage-provenance-trust]] — ซีรีส์เดียวกัน (ตอน 30) ตาราง Control Ownership ในโน้ตนั้นมี Data Owner และหลักฐาน data lineage ซึ่งโน้ตนี้ขยายความ
- [[2026-11-23-adding-ai-vs-redesigning-workflow]] — decision rights และ oversight by design อยู่ใน TOM
- [[2026-11-23-gartner-boat-orchestration]] — Governance & Observability ของ BOAT คือหลักฐานที่ TOM ต้องการ
- [[2026-12-02-ai-governance-risk-assurance-compliance-audit]] — สามแนวและสิทธิ์ตัดสินใจ ตรงกับ governance และ independent assurance ในโน้ตนี้
- [[2026-12-08-ai-ethics-responsible-ai-governance]] — ขยายฝั่ง governance: สามแนว สิทธิ์ตัดสินใจตามความเสี่ยง และหลักฐาน
- [[2026-12-08-enterprise-ai-cheat-sheet-six-frameworks]] — ขยายขั้น 3 (governance วันแรก) และขั้น 6
- [[2026-12-13-ai-governance-four-layers]] — สามแนวป้องกันและสิทธิ์ตัดสินของ AI governance

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->
## ภาคผนวก
### ข้อความจากภาพ
**แหล่งภาพ:** "AI GOVERNANCE IN PRACTICE – Series 30" ไม่มีชื่อผู้เขียนหรือโลโก้
**หัว:** AI Governance Target Operating Model (TOM) · Decision Rights, Three Lines Accountability & Control Ownership · A practical operating model that turns AI governance policy into clear accountability, decision authority and testable controls.
**Objective:** Establish a structured, scalable and accountable operating model to govern the safe, compliant and value-driven use of AI across the organization.
**Key Terms:** TOM — people, process, governance and control structure to run AI governance in practice · Decision Rights — authority to approve, conditionally approve, reject or suspend AI use · Three Lines Model — operational ownership, independent oversight and independent assurance
**TOM — At a Glance:** Governance (Oversight & Direction) · Management (Design & Execution) · Assurance (Independent Review) · พีระมิด: Governance Layer (Council, Policies, Risk Appetite, Decision Rights) / Operating Layer (Use Cases, Controls, Monitoring, Change, Incidents) / Assurance Layer (Compliance, Control Testing, Internal Audit) · Core Components: Governance structure & forums · Roles, responsibilities & RACI · Decision rights & approval gates · Risk, control & compliance oversight · Escalation & incident management · Measurement, reporting & assurance
**Three Lines Model:** ตารางสามแนว (ดูเฟรมเวิร์ก) · Examples แนว 1: Use-case owner, Product/Platform team, Data & Model operations · แนว 2: AI Governance function, Enterprise Risk / Compliance, Data Privacy / Security · แนว 3: Internal Audit team, External audit (as needed), Regulatory review support
**Decision Rights (Illustrative)** คอลัมน์ Business Owner · AI Gov. Function · Risk/Compliance · Governance Council: Propose new AI use case R C C I · Approve low-risk use case A C C I · Approve high-risk use case R C C A · Material change (model/data) R C A C · Suspend / decommission R C A A
**RACI — Key Activities & Ownership** คอลัมน์ BIZ · TECH · GRC · IA: AI use-case intake & screening R C A I · AI risk & impact assessment C R A I · Control design & implementation C R C I · Deployment approval (governance gate) R C A I · Ongoing monitoring & reporting R R C I · Periodic control testing C C R A
**Governance Gates:** G1 Intake & Assessment (Business need · Initial risk tier · Go / No-Go) · G2 Design & Readiness (Controls & mitigations · Data & model requirements · Compliance check) · G3 Validation & Approval (Testing (bias, security, performance) · Risk acceptance · Approval (by authorized body)) · G4 Deploy & Operate (Release with controls · Monitoring & incident handling · Change control) · G5 Review & Renew (Performance & risk review · Control effectiveness · Continue / Modify / Retire)
**Escalation & Issue Management:** Trigger → Assess → Escalate → Decide → Close & Learn (ดูเฟรมเวิร์ก)
**Control Ownership & Audit Evidence:** Data governance & privacy — Data Owner — Data lineage, access logs, DPIA · Model development & validation — Model Owner — Validation report, test results · Security & access control — IT / Platform Owner — Access reviews, secure config. · Bias, fairness & ethical use — AI Governance — Bias test results, mitigation log · Operational monitoring — Operations Owner — Model performance, drift alerts · Change & release management — Change Owner — Change request, approval record
**Framework Mapping:** ISO/IEC 42001 — Clauses 5, 6, 8 & 9 · NIST AI RMF — Govern · EU AI Act — Articles 9, 14, 17 · IIA Three Lines Model
**Key Takeaways:** Define a fit-for-purpose AI governance operating model (TOM) · Set clear decision rights, RACI and control ownership · Operationalize the Three Lines Model for oversight and assurance · Use governance gates, escalation and credible audit evidence to ensure trust and compliance.
**Glossary:** AI · TOM · RACI · GRC · IA · DPIA · ISO · NIST · EU AI Act · IIA

**โครงสร้างภาพ:** infographic หนาแน่นสีกรมท่า 4 แถว: หัวเรื่อง → Objective + Key Terms → TOM ภาพรวม + Three Lines → Decision Rights + RACI + Gates → Escalation + Control Ownership + Framework Mapping + Takeaways → อภิธานศัพท์ · ข้อความหลักอยู่ที่ตาราง Three Lines และ Gates
**สิ่งที่ภาพเพิ่มจากข้อความ:** ตาราง Decision Rights, RACI, Control Ownership และ Framework Mapping ไม่มีในโพสต์

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| IIA Three Lines Model | ✅ IIA ปรับปรุงจาก Three Lines of Defense เป็น Three Lines Model (position paper 8 ก.ย. 2020) | ต้นทาง [IIA](https://www.theiia.org/en/content/position-papers/2020/the-iias-three-lines-model-an-update-of-the-three-lines-of-defense/) |
| NIST AI RMF ฟังก์ชัน Govern | ✅ AI RMF 1.0 เผยแพร่ 26 ม.ค. 2023 มีฟังก์ชัน Govern, Map, Measure, Manage | ต้นทาง [NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework) |
| EU AI Act มาตรา 9, 14, 17 = risk management, human oversight, monitoring & governance | ⚠️ 9 = ระบบบริหารความเสี่ยง ✅ · 14 = human oversight ✅ · 17 = ระบบบริหารคุณภาพ (ไม่ใช่ monitoring) · post-market monitoring คือมาตรา 72 · ใช้กับผู้ให้บริการระบบ high-risk | ข้อความกฎหมาย [Art. 14](https://artificialintelligenceact.eu/article/14/) · [Art. 17](https://artificialintelligenceact.eu/article/17/) · [Art. 72](https://artificialintelligenceact.eu/article/72/) |
| ISO/IEC 42001 ข้อ 5, 6, 8, 9 = governance, roles, controls, operation, monitoring | ⚠️ สอดคล้องกับโครงสร้าง management system ทั่วไป (5 Leadership, 6 Planning, 8 Operation, 9 Performance evaluation) แต่ยังไม่ได้เปิดตัวมาตรฐานในรอบนี้ | — |
| RACI ในภาพสม่ำเสมอ | ❌ หลายแถวไม่มี A หรือมี A สองคน (ดูตารางตรวจในเฟรมเวิร์ก) | ตรวจจากภาพเอง |

### แหล่งอ้างอิง
- IIA, The Three Lines Model (2020) — https://www.theiia.org/en/content/position-papers/2020/the-iias-three-lines-model-an-update-of-the-three-lines-of-defense/
- NIST AI Risk Management Framework — https://www.nist.gov/itl/ai-risk-management-framework
- EU AI Act Art. 14 / 17 / 72 — https://artificialintelligenceact.eu/article/14/ · https://artificialintelligenceact.eu/article/17/ · https://artificialintelligenceact.eu/article/72/
