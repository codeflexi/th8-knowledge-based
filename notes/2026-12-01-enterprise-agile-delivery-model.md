---
title: Enterprise Agile Delivery Model — ใครทำอะไร เชื่อมกันอย่างไร จากไอเดียถึง production
date: 2026-12-01
captured: 2026-12-01
source: ภาพ "Enterprise Agile Delivery Model" และข้อความประกอบ (ผู้เขียนไม่ระบุในภาพ)
type: framework
tags: [#agile, #operating-model, #delivery, #governance, #banking]
related: [[2026-11-12-ai-governance-raci-who-owns-ai]], [[2026-11-12-architecture-lifecycle-management]], [[2026-11-11-how-a-bank-works-interview]], [[2026-11-13-app-modernization-executive-operating-model]], [[2026-11-17-ea-operating-model-transformation]], [[2026-12-02-agile-bpm-framework]], [[2026-12-08-agile-or-a-jail-ai]]
---

# Enterprise Agile Delivery Model — ใครทำอะไร เชื่อมกันอย่างไร จากไอเดียถึง production

**Infographic:** [enterprise-agile-delivery-infographic.html](../assets/enterprise-agile-delivery-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/enterprise-agile-delivery-infographic.html)

**Replica:** [enterprise-agile-delivery-replica.html](../assets/enterprise-agile-delivery-replica.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/enterprise-agile-delivery-replica.html)

## สรุปหน้าเดียว

**แก่นในประโยคเดียว:** Agile ในองค์กรใหญ่มีมากกว่า PO, SM และ Developers ต้องเห็นทุกบทบาทตั้งแต่ผู้สนับสนุนถึงทีมปฏิบัติการ และรู้ว่าเชื่อมกันด้วยเส้นแบบไหน (สั่งทิศ ร่วมมือ ปรึกษา อนุมัติ รายงาน ส่งมอบ) โดยมีขอบเขตชัด เจ้าของการตัดสินใจคนเดียว และการตรวจที่เป็นอิสระ จึงส่งมอบได้เร็วและยังคุมได้

**ภาพเปรียบ:** โรงพยาบาล ทีมผ่าตัด (หมอ พยาบาล วิสัญญี) คือแกนกลาง แต่การผ่าตัดสำเร็จได้ต้องมีผู้อำนวยการอนุมัติงบ ห้องแล็บ ฝ่ายเภสัช ฝ่ายความเสี่ยง และหอผู้ป่วยรับช่วงดูแลหลังผ่าตัด

**จำ 3 ข้อ**
1. **แกนกลางเล็ก รอบนอกกว้าง:** Delivery Core คือ Product Owner (สร้างอะไรก่อน) + Project Manager (ขอบเขต เวลา ต้นทุน ความเสี่ยง) + Scrum Master (วิธีทำงาน ปลดสิ่งกีดขวาง) อยู่กับ Development Team ส่วนรอบนอกคือ 10 กลุ่ม: ผู้บริหารธุรกิจ, governance, product & analysis, solution architecture, QA, DevOps, security/risk/compliance, finance, operations และบทบาทอื่น
2. **เส้นเชื่อมมีความหมาย:** แยกให้ชัดว่าเส้นไหนคือ "สั่งทิศ" (ธุรกิจ → ทีม) "ร่วมมือ" (ข้างกัน) "ปรึกษา" "อนุมัติ" (ทุก gate) "รายงาน/ยกระดับ" และ "ส่งมอบ" (ทีมพัฒนา → operations)
3. **คุมได้โดยไม่ช้า:** ขอบเขตชัด เจ้าของการตัดสินใจคนเดียวต่อเรื่อง การตรวจที่เป็นอิสระ (security, audit, regulator) และวงจร 8 ขั้น Initiate → Plan → Design → Build → Test → Release → Operate → Close โดยเก็บ feedback ทุก sprint

**คำช่วยจำ:** "แกน · เส้น · เจ้าของ" (แกนกลางเล็ก · เส้นเชื่อมชัด · เจ้าของเดียวต่อการตัดสินใจ)

**ภาพรวมเป็นขั้นตอน:** ธุรกิจกำหนดทิศ → Delivery Core จัดลำดับและอำนวยความสะดวก → Development Team สร้าง (ร่วมกับ QA, Architecture, DevOps) → อนุมัติทุก gate โดย security/risk → ส่งมอบให้ operations → คุณค่าถึงผู้ใช้ ธุรกิจ และองค์กร

**Think on Your Feet (60–90 วินาที)**
- **ประเด็น:** องค์กรที่ทำ Agile แล้วยังช้า มักไม่ใช่เพราะทีม Scrum แต่เพราะไม่ชัดว่าใครนอกทีมต้องทำอะไรเมื่อไร
- **ปัญหา:** ทีมพัฒนาเร็ว แต่ติดรอ security review, รอ CAB, รองบ, รอ operations รับงาน
- **สาเหตุ:** บทบาทรอบนอกไม่ถูกวาดไว้ เส้นอนุมัติกับเส้นร่วมมือปนกัน และหลายเรื่องมีเจ้าของหลายคน
- **ทางแก้:** วาดทุกบทบาทและชนิดเส้นเชื่อม ให้แต่ละการตัดสินใจมีเจ้าของคนเดียว และวาง gate อนุมัติไว้ล่วงหน้าในวงจร
- **ตัวอย่าง:** ภาพนี้ระบุว่า "อนุมัติทุก gate" มาจาก security/risk และ "ส่งมอบ" ไป operations อย่างชัดเจน จึงรู้ว่าต้องเชิญใครเข้าแต่ละขั้น
- **ปิด:** ถามทีมว่า ถ้าวาดภาพนี้ขององค์กรเรา เส้นไหนยังไม่มีเจ้าของ

**ทำพรุ่งนี้ได้เลย 1 อย่าง:** เลือกโครงการหนึ่ง ใส่ชื่อคนจริงลงในบทบาทของภาพ แล้วดูว่าบทบาทไหนว่าง หรือมีคนเดียวถือหลายบทบาทที่ควรแยกกัน

**⚠️ ข้อควรระวัง**
- Scrum Guide 2020 กำหนดแค่สามความรับผิดชอบ (PO, SM, Developers) และไม่มี Project Manager ภาพนี้เพิ่ม PM เข้าแกนกลาง ซึ่งเป็นการปรับแบบองค์กร ไม่ใช่ Scrum ตามตำรา ต้องแบ่งงาน PO กับ PM ให้ชัด ไม่งั้นจะมีเจ้าของสองคน
- "Change Mgr / CAB" ใน ITIL 4 เปลี่ยนเป็น change enablement และไม่ต้องผ่าน CAB ทุกการเปลี่ยนแปลง ถ้าทุก release ต้องรอ CAB จะขัดกับความเร็วที่ภาพต้องการ

---

## ศึกษาให้เข้าใจ

### คำถามที่ต้นฉบับตอบ
ในองค์กรใหญ่ (ภาพระบุ "เป้าหมายเชิงกลยุทธ์ของธนาคาร") Agile ต้องมีบทบาทใดบ้างนอกทีม Scrum และบทบาทเหล่านั้นเชื่อมกันอย่างไรจากไอเดียถึง production เรื่องนี้สำคัญเพราะองค์กรที่มีกฎเกณฑ์เข้ม เช่น ธนาคาร ต้องทั้งเร็วและคุมได้

### ต้นฉบับพูดว่า vs ตีความ
| ต้นฉบับพูดว่า (เรียบเรียง) | ตีความ |
|---|---|
| Agile ในองค์กรมีมากกว่า PO, SM, Developers | ทีม Scrum เป็นแค่แกนกลาง ความเร็วจริงถูกกำหนดโดยบทบาทรอบนอก |
| แสดงการเชื่อมด้วยเส้นหกแบบ | ความสัมพันธ์แต่ละแบบมีความหมายต่างกัน: ใครสั่ง ใครช่วย ใครอนุมัติ ใครรับช่วง |
| ขอบเขตชัด เจ้าของเดียวต่อการตัดสินใจ | ตรงกับหลัก DRI และ RACI ที่มี A คนเดียว |
| การตรวจที่เป็นอิสระ | ตรงกับ three lines model: ทีมทำ (1) · risk/compliance ดูแล (2) · internal audit ตรวจอิสระ (3) |
| Delivery Core มี PO + PM + SM | เป็นการปรับแบบองค์กร Scrum ตามตำราไม่มี PM |

### บทบาททั้งหมด (จากภาพ)
| กลุ่ม | บทบาท | หน้าที่หลัก |
|---|---|---|
| Business & Executive Stakeholders | Executive Sponsor · Steering Committee · Business Owner · Process Owner · Business Stakeholder · End User / User Rep. | ให้วิสัยทัศน์ งบ และทิศ ตัดสินขอบเขต เป็นเจ้าของผลลัพธ์ ยืนยันว่าตรงความต้องการ |
| Governance & Support | PMO · Program Manager | มาตรฐาน ติดตาม รายงาน ประสานหลายโครงการ |
| Product & Analysis | Product Manager · Business Analyst · System Analyst · UX Researcher · UI/UX Designer | วิสัยทัศน์สินค้า วิเคราะห์ความต้องการ ออกแบบประสบการณ์ |
| Delivery Core | Product Owner · Project Manager · Scrum Master | สร้างอะไรก่อน · ขอบเขต เวลา ต้นทุน ความเสี่ยง · วิธีทำงานแบบ Agile |
| Solution Architecture | Solution Architect · Enterprise · Application · Integration · Data · Security · Infra/Cloud Architect | ออกแบบโซลูชันตั้งแต่ต้นจนจบ |
| Development Team | Technical Lead · Backend · Frontend · Mobile · Full-stack · Integration Dev · Data Engineer · DBA | สร้างโซลูชัน |
| Quality Assurance | QA/Test Lead · QA Engineer · Test Automation · Performance Engineer · UAT Tester | รับประกันคุณภาพ |
| DevOps & Infrastructure | DevOps Engineer · SRE · Network Engineer · Change Mgr/CAB · Platform Engineer · Infrastructure Eng. · Release Manager | deploy และรันระบบ |
| Security, Risk & Compliance | Security Engineer · InfoSec Reviewer · Operational Risk · Legal/Privacy · Penetration Tester · IT Risk · Compliance | ปลอดภัยและเป็นไปตามกฎ |
| Finance & Resourcing | Finance/Controller · Engineering Manager · Procurement · Technology Principal | งบและกำลังคนภายใน |
| Operations & Support | Application Owner · App Support L2/L3 · Incident Manager · NOC/SOC · Service Owner · Service Desk L1 · Problem Manager | ดูแลระบบให้ทำงานต่อเนื่อง |
| Other Key Roles | HR · Communications · Arch. Review Board · Regulator · Training & Change · Quality Mgmt · Internal Audit | สนับสนุนให้ส่งมอบสำเร็จ |

### เส้นเชื่อมหกแบบ
| เส้น | ความหมาย | ตัวอย่างในภาพ |
|---|---|---|
| Direction (แดง) | สั่งทิศ ลำดับความสำคัญ ความต้องการธุรกิจ | ธุรกิจ → Delivery Core · Solution Architecture → Development Team |
| Collaboration (น้ำเงิน) | ทำงานร่วมกันข้างกัน | PO ↔ PM ↔ SM · QA ↔ Dev · Dev ↔ DevOps |
| Consultation (เทาประ) | ปรึกษา | Governance → Solution Architecture (มาตรฐานและการติดตาม) |
| Approval (เขียวมีเครื่องหมายถูก) | อนุมัติ | Security/Risk → QA "อนุมัติทุก gate" |
| Escalation / reporting (เข้ม) | รายงานความคืบหน้าและยกระดับ | Delivery Core → ผู้บริหาร · Other Key Roles → DevOps (audit & oversight) |
| Handover (ฟ้าประ) | ส่งมอบ | Development Team → Operations |

### ห้าเลนส์
**Business**
- ผู้บริหารเห็นว่าต้องจ่ายให้บทบาทไหนบ้าง ไม่ใช่แค่ทีมพัฒนา
- เจ้าของผลลัพธ์ (Business Owner) แยกจากเจ้าของ backlog (PO) ชัด
- คุณค่าสามชั้น: ผู้ใช้ · ธุรกิจ · องค์กร
ถ้าทำได้ จะเห็นอะไรเปลี่ยน: ตัดสินใจเรื่องงบและขอบเขตได้เร็วเพราะรู้ว่าใครตัดสิน

**Process**
- วงจร 8 ขั้นพร้อม feedback ทุก sprint
- gate อนุมัติวางไว้ล่วงหน้า ไม่ใช่เจอตอนจะ release
- ส่งมอบให้ operations มีเส้นชัด รวม hypercare
ถ้าทำได้ จะเห็นอะไรเปลี่ยน: เวลารออนุมัติลดลง

**People**
- ลดการพึ่งคนสำคัญคนเดียว ด้วย pairing เอกสาร และฝึกข้ามสาย (In-house tip ในภาพ)
- PO กับ PM ต้องแบ่งงานชัด ไม่แย่งกันเป็นเจ้าของ
- Training & Change ช่วยให้ผู้ใช้รับระบบใหม่
ถ้าทำได้ จะเห็นอะไรเปลี่ยน: ทีมไม่ล่มเมื่อคนหนึ่งลาออก

**Technology**
- Solution Architecture แยกเชี่ยวชาญ 6 ด้าน
- DevOps, SRE, Platform Engineer ทำให้ส่งมอบบ่อยได้
- Change enablement แบบ ITIL 4 ช่วยให้ release เล็กไม่ต้องรอ CAB (อนุมาน)
ถ้าทำได้ จะเห็นอะไรเปลี่ยน: deploy บ่อยขึ้นโดยความเสี่ยงไม่เพิ่ม

**Life**
- งานใหญ่ทุกงานมี "แกนกลางเล็ก รอบนอกกว้าง" รู้ว่าใครคือรอบนอกที่ต้องดึงเข้ามาตั้งแต่ต้น
ถ้าทำได้ จะเห็นอะไรเปลี่ยน: ไม่เจอเซอร์ไพรส์ตอนท้าย

### อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | เชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Delivery Core | แกนกลางที่กำหนดทิศการส่งมอบรายวัน: Product Owner + Project Manager + Scrum Master | กัปตัน ต้นหน และหัวหน้าช่างของเรือ | รู้ว่าใครตัดสินเรื่องอะไรในแต่ละวัน | PO เลือก backlog · PM ดูงบและความเสี่ยง · SM ปลดสิ่งกีดขวาง | PO กับ PM เป็นเจ้าของเรื่องเดียวกัน |
| Scrum accountabilities | สามความรับผิดชอบใน Scrum Guide 2020: Product Owner · Scrum Master · Developers ไม่มีทีมย่อยหรือลำดับชั้น | ทีมฟุตบอลที่มีโค้ช กัปตัน และผู้เล่น | ไม่ต้องสร้างตำแหน่งใหม่ แต่ต้องมีคนรับผิดชอบสามด้านนี้ | Business Analyst ทำหน้าที่ PO ได้ | เอาชื่อตำแหน่งมาแทนความรับผิดชอบ |
| Change enablement | แนวปฏิบัติ ITIL 4 (แทน change management เดิม) ที่ให้ change authority ตามความเสี่ยง ไม่ต้องผ่าน CAB ทุกเรื่อง | เปลี่ยนหลอดไฟไม่ต้องขออนุญาต แต่ต่อเติมบ้านต้องขอ | release เล็กและเสี่ยงต่ำเร็วขึ้น | standard change อนุมัติอัตโนมัติผ่าน pipeline | เก็บ CAB ไว้กับทุก release |
| Hypercare | ช่วงดูแลเข้มหลังขึ้นระบบจริง ทีมสร้างยังอยู่ช่วย operations | หมอนัดตรวจถี่หลังผ่าตัด | ลดเหตุขัดข้องช่วงแรก | ทีมพัฒนาเฝ้าระบบ 2–4 สัปดาห์หลัง go-live | ไม่กำหนดวันจบ ทีมสร้างติดอยู่ตลอด |
| PIR (Post-Implementation Review) | ทบทวนหลังขึ้นระบบว่าได้ผลตามเป้าไหม เรียนรู้อะไร | ประชุมสรุปหลังจัดงาน | ปิดโครงการพร้อมบทเรียนและผลจริง | เทียบตัวชี้วัดก่อน–หลัง 3 เดือน | ทำเป็นพิธี ไม่มีตัวเลข |
| Key-person dependency | ความเสี่ยงที่งานพึ่งคนสำคัญคนเดียว | ร้านที่มีพ่อครัวทำสูตรลับได้คนเดียว | หยุดชะงักเมื่อคนนั้นไม่อยู่ | DBA คนเดียวที่รู้ระบบเก่า | ไม่วัด ไม่มีแผนสำรอง |

ศัพท์ที่มีอยู่แล้ว: [[glossary#RACI]] (เพิ่ม: ภาพนี้ใช้หลัก "เจ้าของเดียวต่อการตัดสินใจ") · [[glossary#DRI]] · [[glossary#Three lines model]] (เพิ่ม: "independent assurance" คือ internal audit และ regulator ในภาพ)

### ตรวจข้อเท็จจริง
สรุป (รายละเอียดในภาคผนวก): ตรวจ 2 ข้อ ✅ 2 พร้อมข้อสังเกต: Scrum Guide 2020 มีสามความรับผิดชอบจริงและไม่มี Project Manager ส่วน ITIL 4 เปลี่ยนเป็น change enablement และไม่บังคับ CAB ทุกเรื่อง ภาพไม่มีตัวเลขหรือการอ้างงานวิจัยให้ตรวจเพิ่ม

### มุมวิพากษ์
- **เมื่อไม่ใช้:** ทีมเล็กหรือสตาร์ทอัพ ภาพนี้หนักเกินไป บทบาทหลายอย่างรวมอยู่ในคนเดียวได้
- **ข้อโต้แย้งที่แรงที่สุด:** วาดทุกบทบาทแบบนี้อาจกลายเป็น waterfall ใส่ชื่อ Agile ถ้าทุกกลุ่มต้องอนุมัติ ทีมจะช้ากว่าเดิม คำตอบคือแยกชัดว่าใคร "อนุมัติ" กับใครแค่ "ปรึกษา" (ความเห็น)
- **ความเห็น vs หลักฐาน:** ภาพเป็นแบบจำลองเชิงออกแบบ ไม่มีข้อมูลว่าโครงสร้างนี้เร็วกว่าแบบอื่น
- **ข้อสังเกต:** PM ในแกนกลางเป็นทางเลือกที่ธนาคารหลายแห่งใช้ แต่ต้องตกลงขอบเขตกับ PO ชัด

### AI fit
**คำตอบสั้น:** ช่วยได้บางส่วน AI ช่วยร่าง RACI จากภาพ ตรวจบทบาทที่ว่างหรือซ้ำ และสรุปรายงานความคืบหน้าได้ แต่การตกลงเจ้าของการตัดสินใจต้องเป็นคน (ความเห็น)

| คำถาม | ถ้าใช่ |
|---|---|
| มีแผนผังบทบาทแต่ไม่มี RACI? | ให้ AI ร่าง RACI จากแผนผัง แล้วให้เจ้าของแต่ละกลุ่มยืนยัน |
| gate อนุมัติกินเวลานาน? | ใช้ข้อมูลจากเครื่องมือ (Jira, ServiceNow) วิเคราะห์เวลารอแต่ละ gate |
| มีบทบาท AI agent ในทีมพัฒนา? | เพิ่มบทบาทเจ้าของ agent และกำหนดสิทธิ์ (ดู agent-control-design) |

**สัญญาณเตือน:** ใช้ AI ร่างแล้วประกาศใช้โดยไม่มีใครยืนยัน · ใส่ agent เป็นสมาชิกทีมโดยไม่มีเจ้าของ

### จากหลักการสู่การปฏิบัติ
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง (รวมการไม่ทำ) | ตัวชี้วัด |
|---|---|---|---|
| แบ่งเขตงาน PO กับ PM เป็นลายลักษณ์อักษร | Business Owner + PMO | ไม่ทำ: สองเจ้าของ ทีมสับสนว่าทำอะไรก่อน | จำนวนเรื่องที่ต้องยกระดับเพราะเจ้าของไม่ชัด (ต้องวัด baseline ก่อน) |
| กำหนด gate อนุมัติและเกณฑ์ล่วงหน้า | Security/Risk + Delivery Core | ไม่ทำ: ติดรออนุมัติตอนท้าย | เวลารอเฉลี่ยต่อ gate (ต้องวัด baseline ก่อน) |
| ปรับ change process ให้ standard change ผ่าน pipeline | Change Manager + DevOps | ไม่ทำ: ทุก release รอ CAB · ทำ: ต้องมีหลักฐานควบคุมพอให้ audit | สัดส่วน change ที่ไม่ต้องผ่าน CAB, change failure rate |
| แผนลดการพึ่งคนสำคัญ | Engineering Manager | ไม่ทำ: งานหยุดเมื่อคนลาออก | จำนวนระบบที่มีคนรู้ลึกแค่คนเดียว |

### คำถามสำหรับประชุมพรุ่งนี้
1. ในโครงการนี้ PO กับ PM ใครตัดสินเรื่องขอบเขต
2. gate อนุมัติมีกี่จุด และใครอนุมัติแต่ละจุด
3. ทุก release ต้องผ่าน CAB หรือไม่
4. operations เข้ามาเกี่ยวตั้งแต่ขั้นไหน
5. ระบบไหนที่มีคนรู้ลึกแค่คนเดียว

### ตัวอย่างในองค์กรไทย (ตัวอย่างสมมติ)
ธนาคารทำแอปขอสินเชื่อบุคคลบนมือถือ
- **ปัญหาเดิม:** ทีม Scrum ส่งงานทุกสองสัปดาห์ แต่ขึ้นจริงได้ทุกสามเดือน เพราะรอ security review, CAB รายเดือน และทีม operations ไม่รู้จักระบบ
- **ใช้ภาพนี้:** ใส่ชื่อคนจริงทุกบทบาท พบว่า Application Owner ว่างและ Business Owner กับ PO เป็นคนเดียวกัน ตั้ง Application Owner ตั้งแต่ขั้น Design ให้ InfoSec Reviewer อยู่ใน sprint review ทุกรอบ และย้ายการเปลี่ยนแปลงเสี่ยงต่ำไปเป็น standard change
- **สิ่งที่วัด:** เวลาจาก code เสร็จถึง production จำนวนครั้งที่ต้องรอ CAB เหตุขัดข้องหลัง go-live (ต้องวัด baseline ก่อน)

### เล่าต่อ
- **คนที่รัก:** งานแต่งไม่ได้มีแค่บ่าวสาว ต้องรู้ว่าใครดูแลอาหาร ใครอนุมัติงบ ใครรับแขก ถึงจะไม่วุ่น
- **ทีม:** วาดภาพนี้ของโครงการเรา แล้วหาเส้นที่ยังไม่มีเจ้าของ
- **ผู้บริหาร:** Agile เร็วได้เมื่อรอบนอกพร้อม โดยเฉพาะ gate อนุมัติและการส่งมอบให้ operations

### คำถามที่คนฟังอาจถาม + แนวตอบ
1. **มี PM แล้วยังเป็น Agile ไหม?** → ได้ถ้า PM ดูงบ ความเสี่ยง และผู้มีส่วนได้เสีย ส่วน PO ตัดสินว่าสร้างอะไรก่อน แต่ไม่ใช่ Scrum ตามตำรา
2. **บทบาทเยอะขนาดนี้ไม่ช้าเหรอ?** → ช้าถ้าทุกคนต้องอนุมัติ ภาพแยกเส้นปรึกษากับอนุมัติไว้ ต้องใช้ให้ถูก
3. **CAB ยังจำเป็นไหม?** → สำหรับการเปลี่ยนแปลงเสี่ยงสูงใช่ แต่ ITIL 4 ให้ standard change อนุมัติล่วงหน้าได้
4. **เริ่มจากตรงไหน?** → ใส่ชื่อคนจริงลงในภาพ หาบทบาทที่ว่างและเรื่องที่มีเจ้าของสองคน (ความเห็น)

## ทบทวนความจำ
1. Delivery Core มีใครบ้าง → Product Owner · Project Manager · Scrum Master
2. เส้นเชื่อมหกแบบคือ → Direction · Collaboration · Consultation · Approval · Escalation/reporting · Handover
3. สามหลักที่ทำให้เร็วและคุมได้ → ขอบเขตชัด · เจ้าของเดียวต่อการตัดสินใจ · การตรวจที่เป็นอิสระ
4. วงจร 8 ขั้นคือ → Initiate · Plan · Design · Build · Test · Release · Operate · Close
5. Scrum Guide 2020 มีความรับผิดชอบอะไรบ้าง → Product Owner · Scrum Master · Developers (ไม่มี Project Manager)

## เชื่อมโยง
- [[2026-11-12-ai-governance-raci-who-owns-ai]] — RACI และเจ้าของเดียวต่อการตัดสินใจ ใช้หลักเดียวกัน
- [[2026-11-12-architecture-lifecycle-management]] — Arch. Review Board และ Solution Architecture อยู่ในวงจรเดียวกัน
- [[2026-11-11-how-a-bank-works-interview]] — บริบทธนาคารที่ต้องเร็วและคุมได้
- [[2026-11-13-app-modernization-executive-operating-model]] — operating model ระดับผู้บริหารที่ครอบภาพนี้
- [[2026-11-17-ea-operating-model-transformation]] — บทบาทของทีม EA ใน operating model การส่งมอบ

---
- [[2026-12-02-agile-bpm-framework]] — backlog และ sprint ฝั่งการส่งมอบระบบ ภาพนี้ใช้กับการเปลี่ยนกระบวนการ
- [[2026-12-08-agile-or-a-jail-ai]] — เกี่ยวข้องกัน

## ภาคผนวก

### ข้อความจากภาพ
**หัว:** Enterprise Agile Delivery Model · คำอธิบายเส้น: Direction · Collaboration · Consultation · Approval · Escalation / reporting · Handover

**แถวบน:** Business & Executive Stakeholders (Why we run this project): Executive Sponsor (Vision, funding & strategic direction. Removes blockers.) · Steering Committee (Decides strategy, approves scope, budget & changes.) · Business Owner (Owns business outcome & value. Ensures needs are met.) · Process Owner (Owns the business process being changed.) · Business Stakeholder (Represents business interests & gives feedback.) · End User / User Rep. (Real input, joins UAT & confirms needs are met.) | Governance & Support (Keep the project aligned & in control): PMO (Standards, monitoring & project reporting) · Program Manager (Coordinates projects, multi-project only)

**เส้นระหว่างแถว:** Progress reports & escalation (ขึ้น) · Direction, priorities & business needs (ลง) · Standards & monitoring (ปรึกษา) · Formal Scrum Team: PO + SM + Developers (กรอบประครอบ Delivery Core และ Development Team)

**แถวกลาง:** Product & Analysis (Understand & design requirements): Product Manager (Vision & roadmap) · Business Analyst (Requirements analysis) · System Analyst (System specification) · UX Researcher (User research) · UI/UX Designer (UI & UX design) | Delivery Core (The three roles steering delivery every day): Product Owner (What to build first: backlog & priorities) ↔ Collaborate ↔ Project Manager (Scope, schedule, cost, risk & stakeholders) ↔ Collaborate ↔ Scrum Master (Effective Agile ways of working, removes blockers) | Solution Architecture (Design the solution): Solution Architect (End-to-end design) · Enterprise · Application · Integration · Data · Security · Infra / Cloud Architect
- Priorities & sprint facilitation (Delivery Core → Development Team)

**แถวที่สาม:** Quality Assurance (Ensure quality): QA / Test Lead · QA Engineer · Test Automation · Performance Engineer · UAT Tester | Development Team (Build the solution): Technical Lead · Backend Dev · Frontend Dev · Mobile Dev · Full-stack Dev · Integration Dev · Data Engineer · DBA | DevOps & Infrastructure (Deploy & run the solution): DevOps Engineer · SRE · Network Engineer · Change Mgr / CAB · Platform Engineer · Infrastructure Eng. · Release Manager
- Approval at every gate (Security → QA) · Capacity & budget (Finance ↔ Dev) · Handover to operations (Dev → Operations) · Audit & oversight (Other Key Roles → DevOps)

**แถวล่าง:** Security, Risk & Compliance (Safe & compliant): Security Engineer · InfoSec Reviewer · Operational Risk · Legal / Privacy · Penetration Tester · IT Risk · Compliance | Finance & Resourcing (Manage budget & internal capacity): Finance / Controller · Engineering Manager · Procurement · Technology Principal · In-house tip: Reduce key-person dependency with pairing, documentation & cross-skilling. | Operations & Support (Keep the system running): Application Owner · App Support L2/L3 · Incident Manager · NOC / SOC · Service Owner · Service Desk L1 · Problem Manager | Other Key Roles (Enable successful delivery): HR · Communications · Arch. Review Board · Regulator (if applicable) · Training & Change · Quality Mgmt · Internal Audit

**Project Lifecycle (Agile SDLC):** 1 Initiate (Idea & business case) → 2 Plan (Planning & backlog) → 3 Design (Architecture & design) → 4 Build (Development, sprints) → 5 Test (SIT, UAT, perf, security) → 6 Release (Deploy to production) → 7 Operate (Hypercare & support) → 8 Close (PIR, handover, benefit) · Continuous feedback & improvement every sprint

**Deliver value to:** Business Users (Use the solution in their daily work) · Business Value (Better processes, revenue, efficiency & customer satisfaction) · Organization (Achieve the bank's strategic goals)

### โครงสร้างภาพ
- ประเภท: แผนผังองค์กรแบบตาราง 3 คอลัมน์ × 4 แถว รอบแกนกลาง มีเส้นเชื่อมหกแบบ แล้วตามด้วยวงจร 8 ขั้นและแถบคุณค่าด้านล่าง
- แกนกลาง (Delivery Core + Development Team) อยู่กลางภาพ ล้อมด้วยกรอบประ "Formal Scrum Team"
- สีของแต่ละกลุ่มต่างกัน (แดงอ่อน ธุรกิจ · ฟ้า governance · ม่วง product · เขียวฟ้า DevOps · ม่วงเข้ม security · ส้ม finance · เขียว operations · เทา อื่น ๆ)
- ข้อความหลัก: ทีม Scrum คือแกน แต่การส่งมอบในองค์กรต้องเห็นทั้งระบบ
- ภาพเพิ่มจากข้อความ: รายชื่อบทบาทครบ ชนิดเส้นเชื่อม และวงจร 8 ขั้นที่ข้อความไม่ได้แจก

### ตรวจข้อเท็จจริง (ตาราง)
| ข้ออ้าง | ผล | แหล่ง (ประเภท) |
|---|---|---|
| Formal Scrum Team = PO + SM + Developers | ✅ ยืนยัน — Scrum Guide 2020 กำหนดสามความรับผิดชอบ ไม่มีทีมย่อยหรือลำดับชั้น และไม่มี Project Manager ภาพเพิ่ม PM ใน Delivery Core เป็นการปรับแบบองค์กร | [Scrum Guide 2020](https://scrumguides.org/scrum-guide.html) · [Scrum.org: accountabilities](https://www.scrum.org/resources/blog/accountabilities-scrum) (มาตรฐาน) |
| Change Mgr / CAB ในทีม DevOps | ✅ บทบาทมีอยู่จริง แต่ ITIL 4 เปลี่ยนเป็น change enablement ใช้ change authority ตามความเสี่ยง CAB ไม่จำเป็นสำหรับทุกการเปลี่ยนแปลง | [AWS: Change enablement in ITIL 4](https://docs.aws.amazon.com/wellarchitected/latest/change-enablement-in-the-cloud/change-enablement-in-itil4.html) (ผู้ให้บริการ) · [ITSM.tools](https://itsm.tools/change-enablement/) (สื่อเฉพาะทาง) |

ภาพไม่มีตัวเลขหรือการอ้างงานวิจัยอื่นให้ตรวจ

### ข้อความประกอบ (เรียบเรียง)
Agile ในองค์กรมีมากกว่า PO, SM และ Developers แบบจำลองนี้แสดงทุกบทบาทสำคัญตั้งแต่ผู้สนับสนุนธุรกิจถึงทีมปฏิบัติการ และแสดงว่าเชื่อมกันผ่านการสั่งทิศ การร่วมมือ การอนุมัติ และการส่งมอบ ตั้งแต่ไอเดียถึง production ปิดว่าขอบเขตชัด เจ้าของคนเดียวต่อการตัดสินใจ และการตรวจที่เป็นอิสระ คือวิธีที่ทีมองค์กรส่งมอบเร็วและยังคุมได้
