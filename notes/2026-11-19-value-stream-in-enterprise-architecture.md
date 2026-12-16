---
title: Value stream ใน EA — จากความต้องการของลูกค้าถึงมูลค่าทางธุรกิจ
source: infographic "Value Stream in Enterprise Architecture — From Customer Need to Business Value" (ไม่ระบุผู้เขียน) + บทความภาษาไทยที่ผู้ใช้แปะมา (อธิบายภาพ มีร่องรอยจากเครื่องมือ AI เช่น [cite: 7] และ JPEG)
source_date: unknown
captured: 2026-11-19
type: infographic
tags: [#value-stream, #enterprise-architecture, #business-architecture, #capability, #banking]
related: [[2026-11-13-business-capability-value-stream-architecture]], [[2026-11-13-strategy-to-capability-map]], [[2026-11-16-value-stream-mapping-thai-organizations]], [[2026-11-13-target-enterprise-architecture-layers]], [[2026-11-19-decision-architecture-strategic-capability]], [[2026-11-18-bpmn-2-cheat-sheet-for-ba]], [[2026-11-19-capability-centric-enterprise]], [[2026-11-20-capability-based-initiative-roadmap]], [[2026-11-20-making-ea-happen-political-architecture]], [[2026-11-23-adding-ai-vs-redesigning-workflow]], [[2026-12-03-who-defines-value-stakeholders]], [[2026-12-13-bizbok-vs-togaf-for-business-analyst]], [[2026-12-16-21-end-to-end-business-processes]]
---

# Value stream ใน EA — จากความต้องการของลูกค้าถึงมูลค่าทางธุรกิจ

**บทความเรียบเรียงใหม่:** [value-stream-in-ea-article.md](../assets/value-stream-in-ea-article.md)

**Infographic:** [value-stream-in-enterprise-architecture.html](../assets/value-stream-in-enterprise-architecture.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

**Replica:** [value-stream-in-enterprise-architecture-replica.html](../assets/value-stream-in-enterprise-architecture-replica.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

<!-- ═══ ชั้น 1: สรุปหน้าเดียว ═══ -->
## สรุปหน้าเดียว
**แก่นในประโยคเดียว:** value stream คือเส้นทางที่คุณค่าไหลจากความต้องการของผู้มีส่วนได้เสีย ไปจนถึงผลลัพธ์ที่มีค่า โดยไม่ยึดผังองค์กร และเป็นแกนให้ EA โยงกลยุทธ์ → capability → บริการ → ระบบ → ข้อมูล → เทคโนโลยี เพื่อหาว่าควรลงทุนตรงไหนก่อน
**ภาพเปรียบ:** เส้นทางพัสดุตั้งแต่กดสั่งในแอปจนกล่องถึงหน้าบ้าน ลูกค้าไม่สนว่าผ่านกี่แผนก สนแค่ว่าของมาถึง ถ้าช่วงคัดแยกช้า ซื้อรถเพิ่มก็ไม่ช่วย ต้องรู้ก่อนว่าคอขวดอยู่ช่วงไหน
**จำ 3 ข้อ**
1. **Value stream ≠ process ≠ capability** — value stream ตอบ "คุณค่าไหลอย่างไร" (มุมลูกค้า) · process ตอบ "งานทำอย่างไร" (มุมภายใน) · capability ตอบ "ต้องทำอะไรได้" (มุมองค์กร)
2. **แตก stage แล้วแมปลงไป** — แต่ละ stage โยงกับ capability → business service → application ตัวอย่างเปิดบัญชี: Discover → Apply → Verify → Open → Activate → Value
3. **ใช้หาจุดลงทุน** — ประเมิน maturity ของ capability ตาม stage แล้วแก้จุดที่ขวางการไหล (ในตัวอย่างคือ KYC)
**คำช่วยจำ:** "ไหลอย่างไร · ทำอะไรได้ · ทำอย่างไร" (stream · capability · process)
**ภาพรวมเป็นขั้นตอน:** Strategy → Value Streams → Capabilities → Business Services → Applications → Data → Technology
**Think on Your Feet (60–90 วินาที)** — โครง: Problem → Cause → Solution
> หลายครั้งที่ทีม EA ถูกถามว่าโครงการ core banking ร้อยล้าน จะช่วยลูกค้าได้อย่างไร แล้วตอบไม่ได้… เพราะเราเก็บข้อมูลแยกเป็นไซโล ระบบอยู่ทะเบียนหนึ่ง capability อยู่อีกแผ่น กระบวนการอยู่อีกแฟ้ม ไม่มีเส้นไหนโยงไปถึงสิ่งที่ลูกค้าได้… ทางแก้คือใช้ value stream เป็นแกน เช่น การเปิดบัญชี แบ่งเป็น 6 ช่วงตั้งแต่ลูกค้าหาข้อมูลจนบัญชีพร้อมใช้ แล้วแมปว่าแต่ละช่วงใช้ capability อะไร ระบบอะไร พอประเมินจะเห็นทันทีว่า KYC คือคอขวด ลงทุนตรงนั้นก่อน… ทีม EA ของคุณตอบได้ไหมว่าการลงทุนก้อนล่าสุด ช่วยให้คุณค่าไหลเร็วขึ้นตรงช่วงไหน
**ทำพรุ่งนี้ได้เลย:** เลือก value stream ลูกค้าหนึ่งเรื่อง เขียน 5–6 stage เป็นภาษาลูกค้า แล้วใส่ระบบหลักใต้แต่ละ stage ช่วงที่ไม่มีใครตอบได้ว่าใช้ระบบอะไร คือจุดที่ต้องไปคุยต่อ
**⚠️ ข้อควรระวัง:** value stream แบบ EA (BIZBOK/TOGAF) ไม่ใช่ value stream mapping แบบ Lean ที่วัดเวลาและของเสีย · ตาราง gap ในภาพให้ระดับไม่สม่ำเสมอ: Product (3→4) ได้ Medium แต่ Customer (4→5) ได้ Low ทั้งที่ห่าง 1 เท่ากัน

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## ต้นฉบับพูดว่า vs ตีความ
**ตอบคำถาม:** EA จะเชื่อมกลยุทธ์กับระบบและแสดงคุณค่าทางธุรกิจได้อย่างไร · **ทำไมตอนนี้:** การลงทุน IT/AI ถูกถามหาผลตอบแทนมากขึ้น EA ต้องตอบเป็นภาษาธุรกิจ
| ต้นฉบับพูดว่า | เราตีความว่า |
|---|---|
| value stream อธิบายการไหลของคุณค่าจากความต้องการถึงผลลัพธ์ | เริ่มและจบที่ผู้มีส่วนได้เสีย ไม่ใช่ที่แผนก |
| ไม่ยึดโครงสร้างองค์กร | ปรับองค์กรใหม่ value stream ยังเหมือนเดิม จึงใช้เป็นแกนอ้างอิงที่นิ่ง |
| มี 3 ประเภท: ลูกค้า · ภายใน · กำกับดูแล | ธนาคารต้องวาดทั้งสามแบบ เพราะ KYC และรายงานต่อ regulator กินทรัพยากรไม่น้อยกว่างานลูกค้า |
| แมป stage → capability → service → application | เป็นวิธีโยงระบบกับคุณค่าที่ลูกค้าเห็น |
| ประเมิน maturity แล้วหา gap | ตัวเลขในภาพเป็นตัวอย่าง และเกณฑ์ gap ไม่สม่ำเสมอ |
| ประโยชน์: จัดลำดับการลงทุน เห็น gap วางแผน transformation | คุณค่าจริงอยู่ที่ตอบผู้บริหารได้ว่าเงินก้อนนี้ไปช่วยช่วงไหนของการไหล |

## หลักการสำคัญ
1. **มองจากผู้รับคุณค่า** — ตั้งชื่อ value stream เป็นกริยา + สิ่งที่ได้ในมุมลูกค้า เช่น Open Bank Account
2. **ไม่ยึดผังองค์กร** — stage ข้ามฝ่ายได้ เพราะลูกค้าไม่เห็นผังองค์กร
3. **stage คือช่วงที่เกิดคุณค่า ไม่ใช่ขั้นตอนงาน** — รายละเอียดงานไปอยู่ใน process (BPMN)
4. **ทุก stage ต้องโยงลงได้** — capability, service, application, data, technology
5. **ใช้ประเมินเพื่อจัดลำดับ** — gap ที่ขวางการไหลแก้ก่อน
6. **ผูกกับ roadmap** — value stream ที่ไม่นำไปสู่โครงการคือภาพสวย

## เฟรมเวิร์ก
**Value stream vs Process vs Capability**
| มิติ | Value Stream | Business Process | Business Capability |
|---|---|---|---|
| โฟกัส | คุณค่าของลูกค้าแบบ end-to-end | งานทำอย่างไร | องค์กรต้องทำอะไรได้ |
| มุมมอง | ภายนอก (ผู้มีส่วนได้เสีย) | ภายใน (ปฏิบัติการ) | องค์กร (กลยุทธ์) |
| ขอบเขต | เส้นทาง end-to-end | ชุดกิจกรรม | ความสามารถ/ศักยภาพ |
| คำถาม | คุณค่าอะไรไหล | งานทำอย่างไร | ต้องทำอะไรได้ |
| ตัวอย่างธนาคาร | Open Bank Account | Validate application, Approve account | Customer Management |

**ตัวอย่าง: เปิดบัญชีธนาคาร (6 stage + การแมป)**
| Stage | ความหมาย | Capability | Business service | Application |
|---|---|---|---|---|
| 1 Discover | ลูกค้าดูตัวเลือกบัญชี | Product Management | Account Information | Website/App |
| 2 Apply | ลูกค้ายื่นคำขอ | Customer Management | Application Submission | Mobile App |
| 3 Verify | ตรวจตัวตนและเอกสาร (KYC) | KYC Management | Identity Verification | KYC Platform |
| 4 Open | สร้างและอนุมัติบัญชี | Account Management | Account Creation | Core Banking |
| 5 Activate | เปิดใช้และตั้งค่าการเข้าถึง | Digital Banking | Account Activation | Digital Channels |
| 6 Value | บัญชีพร้อมใช้ | (ไม่ได้แมปในภาพ) | | |

**ประเมิน capability (ตัวอย่างในภาพ)**
| Capability | สนับสนุน value stream | ปัจจุบัน | เป้า | ส่วนต่าง | ระดับ gap ในภาพ |
|---|---|---|---|---|---|
| Product Management | เขียว | 3 | 4 | 1 | Medium |
| Customer Management | เขียว | 4 | 5 | 1 | Low |
| KYC Management | แดง | 2 | 5 | 3 | High |
| Account Management | เขียว | 3 | 5 | 2 | Medium |
| Digital Banking | เหลือง | 3 | 5 | 2 | Medium |

**สร้าง value stream 8 ขั้น:** กำหนดขอบเขตและผู้มีส่วนได้เสีย → ระบุ value stream หลัก → กำหนด stage จากความต้องการถึงผลลัพธ์ → แมป capability → ยืนยันกับฝ่ายธุรกิจ → ประเมิน as-is และ target → หา gap และโอกาส → ผูกกับโครงการและ roadmap
**ห่วงโซ่สืบย้อนใน EA:** Strategy (เป้าหมาย) → Value Streams (คุณค่าเกิดที่ไหน) → Capabilities (ต้องทำอะไรได้) → Business Services (ให้บริการอะไร) → Applications (ระบบไหนรองรับ) → Data (ใช้ข้อมูลอะไร) → Technology (รันบนอะไร)

## วิเคราะห์ 5 มุม
- **Business:** เชื่อมงบลงทุนกับช่วงที่ลูกค้ารู้สึก เช่น ลดเวลาเปิดบัญชี
- **Process:** stage เป็นกรอบให้ BPMN ลงรายละเอียดต่อ โดยไม่หลงไปวาดทั้งองค์กร
- **People:** ต้องมีเจ้าของ value stream ข้ามฝ่าย ไม่งั้นแต่ละฝ่ายดูแค่ช่วงของตัวเอง
- **Technology:** เห็นระบบที่รองรับหลาย stage (เช่น core banking) และระบบที่ซ้ำกัน
- **Life:** ลูกค้าได้ประสบการณ์ต่อเนื่อง ไม่ต้องกรอกข้อมูลซ้ำเมื่อข้ามช่วง
**ถ้าทำได้ จะเห็นอะไรเปลี่ยน:** ข้อเสนอโครงการ IT ทุกโครงการระบุว่าช่วยช่วงไหนของ value stream และวัดผลด้วยตัวชี้วัดของช่วงนั้น

## อภิธานศัพท์
**คำใหม่**
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Value stream stage | ช่วงหนึ่งของ value stream ที่ผู้มีส่วนได้เสียได้คุณค่าเพิ่ม | ป้ายสถานะพัสดุ: รับคำสั่ง → แพ็ก → จัดส่ง → ถึงแล้ว | เป็นหน่วยที่ใช้แมปและวัดผล | Verify ในการเปิดบัญชี | แตกละเอียดเป็นขั้นตอนงานจนกลายเป็น process |
| Business service | บริการที่องค์กรเสนอให้ผู้ใช้ภายในหรือภายนอก อยู่ระหว่าง capability กับ application | เคาน์เตอร์บริการที่ลูกค้าเห็น | ใช้คุยกับธุรกิจโดยไม่ต้องพูดถึงระบบ | Identity Verification | สับสนกับ IT service หรือ API |
| Regulatory value stream | value stream ที่ผู้รับคุณค่าคือหน่วยงานกำกับ | การส่งรายงานให้ ธปท. ตรงเวลาและถูกต้อง | ต้นทุนสูงแต่หลีกเลี่ยงไม่ได้ ควรออกแบบเหมือนงานลูกค้า | Perform KYC, Investigate Fraud | มองเป็นงานเอกสาร ไม่วาดเป็น value stream |

**คำที่มีแล้ว**
- [[glossary#Value stream]] — ภาพนี้เพิ่ม 3 ประเภทและตัวอย่างธนาคาร
- [[glossary#Cross-mapping (value stream × capability)]] — section 6 ในภาพคือการ cross-mapping แต่วาดเป็นหนึ่งต่อหนึ่ง ซึ่งในงานจริงมักเป็นหลายต่อหลาย
- [[glossary#Value stream mapping (VSM)]] — คนละความหมายกับ value stream แบบ EA
- [[glossary#Business capability]] · [[glossary#Capability maturity model (CMMI)]] · [[glossary#Capability heatmap]]

## ต้องใช้ AI ร่วมด้วยไหม
**คำตอบสั้น:** ช่วยได้ (ความเห็น) — AI ช่วยร่าง stage จาก journey และ SOP ช่วยจับคู่ระบบในทะเบียน application กับ stage และร่าง heat map แต่ความถูกต้องของ stage และระดับ maturity ต้องยืนยันกับฝ่ายธุรกิจ (ขั้นที่ 5 ใน 8 ขั้น)
| งาน | AI ช่วยได้ไหม | หมายเหตุ |
|---|---|---|
| ร่าง stage และ capability | ได้ | ต้องยืนยันกับเจ้าของธุรกิจ |
| จับคู่ application กับ stage | ได้ | ใช้ทะเบียน application ที่มี |
| ให้คะแนน maturity | ช่วยร่าง | คนต้องเห็นหลักฐาน |
| จัดลำดับการลงทุน | ไม่ควรตัดสินเอง | ขึ้นกับกลยุทธ์และงบ |

## มุมวิพากษ์
- **ไม่เหมาะเมื่อ:** ต้องการลดเวลารอในงานปฏิบัติการ ควรใช้ Lean VSM ที่วัดเวลาจริง value stream แบบ EA ไม่มีเวลาและของเสีย
- **ข้อโต้แย้งที่แรงที่สุด:** การแมปแบบหนึ่ง stage ต่อหนึ่ง capability ต่อหนึ่งระบบ (section 6) ง่ายเกินจริง ในธนาคาร core banking และ KYC platform มักรองรับหลาย stage และหนึ่ง stage ใช้หลาย capability
- **ความไม่สอดคล้องในภาพ:** เกณฑ์ gap ไม่สม่ำเสมอ (ห่าง 1 ได้ทั้ง Medium และ Low) อาจรวมความสำคัญของ capability ด้วยแต่ภาพไม่ได้บอก · stage 6 "Value" ไม่ได้แมป · คำว่า "Wow is the work done?" ในตารางเป็นคำพิมพ์ผิดของ "How"
- **เรื่องบทความที่แปะมา:** มีร่องรอยจากเครื่องมือ AI ([cite: 7], "JPEG", code fence ที่ไม่ปิด) และแปลว่า "Verify: KYC/AML" ซึ่งภาพเขียนแค่ KYC
- **ความเห็น vs หลักฐาน:** ประโยชน์ 7 ข้อเป็นข้อกล่าวอ้างทั่วไป ไม่มีกรณีศึกษา

## นำไปใช้
**คำถามสำหรับประชุมพรุ่งนี้**
1. value stream ลูกค้า 5 เรื่องที่สำคัญที่สุดของเราคืออะไร มีเจ้าของไหม
2. stage ไหนที่ลูกค้าบ่นมากที่สุด และใช้ capability กับระบบอะไร
3. โครงการ IT ปีนี้แต่ละโครงการช่วย stage ไหน
4. เรามี value stream ด้าน regulatory ที่วาดไว้ไหม หรือมองเป็นแค่งานเอกสาร

**จากหลักการสู่การปฏิบัติ**
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง (รวมถ้าไม่ทำ) | ตัวชี้วัด |
|---|---|---|---|
| วาด value stream ลูกค้าหลัก 3–5 เรื่องพร้อม stage | หัวหน้า business architecture | ถ้าไม่ทำ ระบบถูกประเมินแยกจากคุณค่า | % value stream ที่มีเจ้าของและ stage ที่ยืนยันแล้ว |
| cross-map stage × capability × application | ทีม EA | ถ้าไม่ทำ ตอบไม่ได้ว่าระบบไหนกระทบลูกค้า | % application ที่โยงกับอย่างน้อยหนึ่ง stage |
| ประเมิน maturity พร้อมเกณฑ์ gap ที่ชัด | EA + เจ้าของ capability | เกณฑ์ไม่ชัด = จัดลำดับตามเสียงดัง | gap score = (target − current) × ความสำคัญ (ต้องวัด baseline ก่อน) |
| ผูก gap กับ roadmap และงบ | PMO / CFO office | ถ้าไม่ทำ เป็นภาพสวยไม่มีผล | % งบ IT ที่อ้างถึง stage และ gap |

**ตัวอย่างในบริบทผู้ใช้ (สมมติ):** ธนาคารไทยวาด value stream "เปิดบัญชีออนไลน์" พบว่า stage Verify ใช้เวลานานสุดเพราะ NDID/e-KYC ล้มเหลวแล้วต้องไปสาขา จึงจัด KYC Management เป็น gap สูงสุด ผูกกับโครงการปรับ KYC platform และตั้งตัวชี้วัด "% เปิดบัญชีสำเร็จโดยไม่ต้องไปสาขา" ก่อนและหลัง (ตัวเลขสมมติ)

## เล่าต่อ
- **คนในบ้าน:** เหมือนดูเส้นทางพัสดุ ถ้าของช้า ต้องรู้ก่อนว่าติดช่วงคัดแยกหรือช่วงส่ง ไม่ใช่ซื้อรถเพิ่มทันที
- **ทีมงาน:** ก่อนเสนอระบบใหม่ ให้บอกว่าช่วย stage ไหนของลูกค้า และวัดผลอย่างไร
- **ผู้บริหาร:** value stream ทำให้ตอบได้ว่าเงินลงทุน IT ก้อนนี้ไปลดแรงเสียดทานช่วงไหนของการเปิดบัญชีหรือสินเชื่อ

**คำถามที่คนฟังอาจถาม + แนวตอบ**
1. *ต่างจาก customer journey ยังไง* — journey เน้นประสบการณ์และอารมณ์ของลูกค้า value stream เน้นคุณค่าและโยงลงไปที่ capability กับระบบ ใช้ร่วมกันได้
2. *ต่างจาก Lean VSM ยังไง* — VSM วัดเวลาและของเสียระดับปฏิบัติการ value stream แบบ EA ใช้เชื่อมกลยุทธ์กับสถาปัตยกรรม
3. *ควรมีกี่ stage* — ราว 5–8 ช่วงที่ลูกค้ารู้สึกว่าได้คุณค่าเพิ่ม ถ้าเกินนั้นมักกลายเป็น process
4. *เริ่มที่ไหน* — value stream ลูกค้าที่ถูกร้องเรียนมากที่สุดหนึ่งเรื่อง

## ทบทวนความจำ
1. value stream คืออะไร → การไหลของคุณค่าจากความต้องการของผู้มีส่วนได้เสียถึงผลลัพธ์ที่มีค่า
2. value stream, process, capability ถามอะไร → คุณค่าอะไรไหล / งานทำอย่างไร / ต้องทำอะไรได้
3. 3 ประเภท → ลูกค้า · ภายใน/ปฏิบัติการ · กำกับดูแล/compliance
4. 6 stage เปิดบัญชี → Discover, Apply, Verify, Open, Activate, Value
5. ห่วงโซ่สืบย้อน 7 ชั้น → Strategy, Value Streams, Capabilities, Business Services, Applications, Data, Technology

## เชื่อมโยง
- [[2026-11-13-business-capability-value-stream-architecture]] — capability และ value stream ในหน้าเดียว พร้อม maturity
- [[2026-11-13-strategy-to-capability-map]] — จากกลยุทธ์ลง capability map ซึ่งเป็นชั้นถัดจาก value stream
- [[2026-11-16-value-stream-mapping-thai-organizations]] — Lean VSM ในองค์กรไทย (คนละความหมาย ใช้เสริมกัน)
- [[2026-11-13-target-enterprise-architecture-layers]] — ชั้นสถาปัตยกรรมที่ห่วงโซ่สืบย้อนไล่ลงไป
- [[2026-11-19-decision-architecture-strategic-capability]] — อีกแกนหนึ่งของ EA: การตัดสินใจใน value stream
- [[2026-11-18-bpmn-2-cheat-sheet-for-ba]] — ลงรายละเอียด process ใต้แต่ละ stage
- [[2026-11-19-capability-centric-enterprise]] — ใช้ value stream หาว่า capability ไหนขวางการไหลของคุณค่า
- [[2026-11-20-capability-based-initiative-roadmap]] — ขั้นถัดไปหลัง roadmap: ส่งมอบผ่าน value stream
- [[2026-11-20-making-ea-happen-political-architecture]] — ชั้น value stream ในห่วงโซ่ business architecture
- [[2026-11-23-adding-ai-vs-redesigning-workflow]] — เครื่องมือดูงานทั้งสายก่อนตัดสินใจว่าจะใส่ AI ตรงไหน
- [[2026-12-03-who-defines-value-stakeholders]] — value stream เชิง EA เริ่มจาก stakeholder ที่รับคุณค่า แนวคิดเดียวกัน
- [[2026-12-13-bizbok-vs-togaf-for-business-analyst]] — แมป stage → capability → service → app
- [[2026-12-16-21-end-to-end-business-processes]] — value stream มองคุณค่าจากสายตาลูกค้า กระบวนการ end-to-end คือวิธีทำให้คุณค่านั้นเกิด

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->
## ภาคผนวก
### ข้อความจากภาพ
**ชื่อ:** Value Stream in Enterprise Architecture · **รอง:** From Customer Need to Business Value · **กล่องหัว:** value stream อธิบายการไหลของคุณค่าจากความต้องการเริ่มแรกถึงผลลัพธ์ เชื่อมกลยุทธ์ capability process service application data และเทคโนโลยี (เรียบเรียง)
#### 1 What is a Value Stream?
นิยาม (ดูกล่องหัว) · แผนภาพ: Stakeholder Need → [Value Stream] → Valuable Outcome
#### 2 Key Characteristics
End-to-end view · Focused on stakeholder value · Cross-functional · Shows value creation stages · Independent of organizational structure · Used to identify improvement opportunities · Links strategy to execution
#### 3 Types of Value Streams
Customer-facing: Open Bank Account · Make Payment · Obtain Loan · Manage Credit Card · Resolve Customer Issue
Internal / Operational: Manage Supplier · Manage Employee · Manage Financial Reporting · Manage Technology Service
Regulatory / Compliance: Perform KYC · Manage Regulatory Reporting · Respond to Regulatory Request · Investigate Fraud
#### 4 Value Stream vs. Process vs. Capability
ตารางในเฟรมเวิร์ก (แถว Question ของ Business Process ในภาพพิมพ์ว่า "Wow is the work done?")
#### 5 Example: Open Bank Account Value Stream
1 Discover · 2 Apply · 3 Verify · 4 Open · 5 Activate · 6 Value (คำอธิบายในเฟรมเวิร์ก) — วาดเป็น chevron 6 ช่อง
#### 6 Mapping to Capabilities, Applications and Technology
แถว Value Stream Stage (Discover → Apply → Verify → Open → Activate) × Key Capabilities × Business Services × Applications (ตารางในเฟรมเวิร์ก) · หมายเหตุ: หัวข้อบอก "Technology" แต่ไม่มีแถวเทคโนโลยี
#### 7 How to Build a Value Stream
8 ขั้น (ดูเฟรมเวิร์ก)
#### 8 Using Value Streams in Enterprise Architecture
value stream เชื่อมกลยุทธ์กับการนำไปทำ และช่วยสร้าง ปรับปรุง รักษาคุณค่า (เรียบเรียง) · Strategy — Strategic goals and objectives · Value Streams — Where value is created · Capabilities — What must we be able to do · Business Services — What services do we provide · Applications — Which systems support it · Data — What data is used · Technology — On what technology does it run
#### 9 Capability Assessment (Example)
ตารางในเฟรมเวิร์ก (จุดสี: เขียว/แดง/เหลือง)
#### 10 Benefits
Aligns business and IT with strategy · Focuses on customer and stakeholder value · Identifies end-to-end value creation · Helps prioritize investments · Reveals capability and technology gaps · Improves business transformation planning · Supports resilience and continuous value delivery

**โครงสร้างภาพ:** กริด 10 ช่องหมายเลข โทนฟ้า-ขาว แถวบน 4 ช่อง (นิยาม · คุณลักษณะ · ประเภท · ตารางเทียบ) · แถวกลาง 2 ช่องกว้าง (ตัวอย่าง chevron 6 ขั้น · ตารางแมป) · แถวล่าง 4 ช่อง (วิธีสร้าง · ห่วงโซ่ EA · ประเมิน · ประโยชน์) · อ่านซ้าย → ขวา บน → ล่าง จุดเน้นอยู่แถวกลางที่ตัวอย่างธนาคาร
**สิ่งที่ภาพเพิ่มจากข้อความ:** ตัวอย่างธนาคารที่แมปครบสามชั้น และตาราง maturity พร้อมสีบอกระดับการสนับสนุน

### ตรวจข้อเท็จจริง
| ข้อความ | ผล | แหล่ง |
|---|---|---|
| value stream แบบ EA ต่างจาก Lean | ✅ ยืนยัน — Lean นิยาม value stream ว่ารวมทุกขั้นทั้งที่เพิ่มและไม่เพิ่มคุณค่า จากแนวคิดถึงเปิดตัว หรือจากคำสั่งซื้อถึงส่งมอบ ส่วน EA เน้น stage ที่ผู้มีส่วนได้เสียได้คุณค่า | [Lean Enterprise Institute (ต้นทาง)](https://www.lean.org/lexicon-terms/value-stream/) |
| BIZBOK นิยาม value stream ของตัวเองให้ยึดคุณค่าของผู้มีส่วนได้เสียพร้อม stage | ⚠️ จากผลค้นหาที่สรุปเอกสารของ Business Architecture Guild ยังอ่านต้นฉบับไม่ได้ (PDF ถูกบีบอัด) | [Business Architecture Guild paper](https://cdn.ymaws.com/www.businessarchitectureguild.org/resource/resmgr/public_resources/bpm_paper_final_dec2019.pdf) |
| TOGAF มีแนวทาง value stream | ⚠️ หน้า TOGAF ต้องล็อกอิน ยังไม่ได้อ่าน | [The Open Group (ต้องล็อกอิน)](https://pubs.opengroup.org/togaf-standard/business-architecture/value-streams.html) |
| ตาราง gap | ❌ ไม่สม่ำเสมอ: ส่วนต่าง 1 ได้ Medium (Product) และ Low (Customer) | คำนวณจากภาพ |

### แหล่งที่มา
- ภาพและบทความที่ผู้ใช้แปะมา
- ตรวจ ณ 19 พ.ย. 2569
