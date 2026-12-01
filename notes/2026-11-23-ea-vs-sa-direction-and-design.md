---
title: Enterprise Architecture vs Solution Architecture — EA กำหนดทิศ SA แปลงเป็นแบบที่สร้างได้
source: "Enterprise Architecture vs Solution Architecture: Where Does One End and the Other Begin?" — โพสต์ LinkedIn (ผู้เขียนไม่ระบุในข้อความที่วางมา) พร้อม infographic "Solution Architecture vs Enterprise Architecture"
source_date: unknown
captured: 2026-11-23
type: infographic
tags: [#enterprise-architecture, #solution-architecture, #architecture-governance]
related: [[2026-11-11-ea-15-second-pitch-boardroom]], [[2026-11-11-ea-stop-enforcing-start-influencing]], [[2026-11-12-architecture-lifecycle-management]], [[2026-11-16-transition-to-ea-executive-operating-tools]], [[2026-11-23-ea-transition-domain-to-enterprise-leadership]], [[2026-11-23-ea-function-influences-ceo-cio-cfo]], [[2026-11-23-aws-enterprise-multimodal-ai-architecture]]
---

# Enterprise Architecture vs Solution Architecture — EA กำหนดทิศ SA แปลงเป็นแบบที่สร้างได้

**Infographic:** [ea-vs-sa-direction-and-design.html](../assets/ea-vs-sa-direction-and-design.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

**Replica:** [ea-vs-sa-direction-and-design-replica.html](../assets/ea-vs-sa-direction-and-design-replica.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

<!-- ═══ ชั้น 1: สรุปหน้าเดียว ═══ -->
## สรุปหน้าเดียว
**แก่นในประโยคเดียว:** EA ถามว่า "องค์กรไปถูกทางไหม" ส่วน SA ถามว่า "โซลูชันนี้ออกแบบถูกตัวและถูกวิธีไหม" สองบทบาทต้องคุยกันตลอดการส่งมอบ ไม่ใช่เจอกันแค่ตอนขออนุมัติแบบ

**ภาพเปรียบ:** สำนักผังเมืองกำหนดโซนสี ความสูงอาคาร และแนวถนน ส่วนสถาปนิกบ้านแต่ละหลังออกแบบบ้านให้เจ้าของอยู่ได้จริงภายในกติกานั้น ถ้าผังเมืองไม่ฟังสภาพหน้างานเลย กติกาจะถูกเลี่ยง ถ้าสถาปนิกไม่ดูผังเมือง บ้านสวยแต่ซอยตัน ท่อระบายน้ำไม่ต่อกัน

**จำ 3 ข้อ**
1. **คนละคำถาม** — EA: องค์กรไปถูกทางไหม (ทั้งพอร์ต หลายปี) · SA: โซลูชันนี้ถูกตัวและถูกวิธีไหม (โครงการเดียว ส่งมอบได้)
2. **ข้อมูลไหลสองทาง** — EA ส่งทิศ มาตรฐาน และของกลางที่ใช้ซ้ำได้ลงมา SA ส่งข้อจำกัดหน้างาน ข้อยกเว้น และความเสี่ยงกลับขึ้นไปเพื่อปรับมาตรฐาน
3. **ขาดฝั่งไหนก็พัง** — EA ไม่มี SA = แผนลอยจากการส่งมอบ · SA ไม่มี EA = แต่ละระบบดี แต่ทั้งองค์กรมีระบบซ้ำ ซับซ้อน และ technical debt สะสม

**คำช่วยจำ:** "ทิศ · แบบ · คุยตลอดทาง"

**ภาพรวมเป็นขั้นตอน:** EA วางทิศและ guardrail → SA ออกแบบและส่งมอบในกรอบนั้น → ข้อยกเว้น/ข้อจำกัดย้อนกลับไปปรับมาตรฐาน → โซลูชันที่สอดคล้องกันทั้งองค์กร

**Think on Your Feet (60–90 วินาที)** — โครง: ปัญหา → สาเหตุ → ทางแก้
> หลายองค์กรมีทั้ง EA และ SA แต่สองฝ่ายเจอกันแค่ในห้องอนุมัติแบบ มีสามเรื่องที่อยากชวนดูครับ เรื่องแรก ปัญหา โครงการแต่ละตัวผ่าน แต่สามปีต่อมามีระบบลูกค้าห้าระบบ integration คนละแบบ ค่าดูแลสูงขึ้นทุกปี เรื่องที่สอง สาเหตุ EA เขียนมาตรฐานโดยไม่รู้ว่าหน้างานทำได้แค่ไหน ส่วน SA ตัดสินใจเฉพาะโครงการตัวเองโดยไม่เห็นภาพรวม เหมือนผังเมืองกับสถาปนิกบ้านที่ไม่เคยคุยกัน เรื่องที่สาม ทางแก้ ให้ EA ส่งทิศ มาตรฐาน และของกลางที่ใช้ซ้ำได้ ให้ SA ส่งข้อจำกัดและข้อยกเว้นกลับมา และทุกข้อยกเว้นมีวันหมดอายุ สรุปคือ EA ให้ทิศ SA ทำให้ทิศนั้นสร้างได้จริง ที่องค์กรคุณ สองฝ่ายนี้คุยกันตอนไหนบ้างครับ

**ทำพรุ่งนี้ได้เลย:** เปิดรายการโครงการที่กำลังทำ ถามว่ามีกี่ตัวที่ EA เข้ามาก่อนเลือกเทคโนโลยี ไม่ใช่หลังออกแบบเสร็จ

**⚠️ ข้อควรระวัง:** ชื่อตำแหน่งในไทยไม่ตรงนิยามนี้เสมอ บางที่เรียก presales ว่า SA · การแบ่ง EA/SA ในโพสต์เป็นมุมมองผู้เขียน ไม่ใช่นิยามมาตรฐานคำต่อคำ (TOGAF แบ่งเป็นระดับ architecture ไม่ได้กำหนดตำแหน่งงาน)

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## ต้นฉบับพูดว่า vs ตีความ
**ตอบคำถาม:** EA จบตรงไหน SA เริ่มตรงไหน และควรทำงานร่วมกันอย่างไร · **ทำไมตอนนี้:** องค์กรไทยเร่งทำ cloud, AI และ integration พร้อมกันหลายโครงการ ถ้าไม่มีทิศร่วม ระบบซ้ำจะเกิดเร็วกว่าเดิม

| ต้นฉบับพูดว่า | เราตีความว่า |
|---|---|
| EA ดูภาพใหญ่ ให้การลงทุนเทคโนโลยีรับใช้กลยุทธ์ | EA เป็นเจ้าของพอร์ตและทิศ ไม่ได้ออกแบบระบบเอง |
| SA แปลงความต้องการธุรกิจและทิศองค์กรเป็นโซลูชันที่สร้างได้ | SA เป็นเจ้าของแบบของโครงการ รวม NFR และ trade-off |
| ความสัมพันธ์ไม่ควรจำกัดแค่ design review และ approval | ถ้าเจอกันแค่ที่ gate EA จะกลายเป็นด่านตรวจ ไม่ใช่ผู้ช่วย (อนุมาน) |
| ทั้งสองร่วมกันดูความเสี่ยง ข้อยกเว้น และการปรับมาตรฐาน | ข้อยกเว้นคือข้อมูลป้อนกลับ ไม่ใช่ความผิดของ SA |
| anti-pattern: มาตรฐานไม่ดูหน้างาน + แบบที่ไม่ดูภาพรวม | ผลคือระบบแตกกระจาย ความสามารถซ้ำ และ technical debt |

## เฟรมเวิร์ก
| มิติ | Enterprise Architecture (EA) | Solution Architecture (SA) |
|---|---|---|
| คำถามหลัก | องค์กรไปถูกทางไหม | ออกแบบถูกตัว ถูกวิธีไหม |
| ขอบเขต | ทั้งองค์กร หลายระบบ หลายโดเมน | โซลูชัน โครงการ หรือ capability เดียว |
| ผลงานหลัก | หลักการ มาตรฐาน target/reference architecture roadmap | แบบ end-to-end, ทางเลือกเทคโนโลยี, NFR, แผน integration |
| สิ่งที่ดูแล | พอร์ตเทคโนโลยี การใช้ซ้ำ ความเสี่ยงเชิงกลยุทธ์ | ความเป็นไปได้ การปฏิบัติตามมาตรฐาน การส่งมอบ |
| ส่งให้อีกฝ่าย | ทิศ มาตรฐาน ของกลางที่ใช้ซ้ำได้ | ข้อจำกัดหน้างาน ข้อยกเว้น ข้อเสนอปรับมาตรฐาน |

```
EA (ทิศ + guardrail) → SA (ออกแบบ + ส่งมอบในกรอบ) → Outcome (สอดคล้อง คงเส้นคงวา มีคุณค่า)
        ↑__________ ข้อยกเว้น · ข้อจำกัด · ความเสี่ยง __________|
```
ลูกศรย้อนกลับไม่มีในภาพ แต่มีในข้อความโพสต์ (อนุมาน จากหัวข้อ "Where They Must Collaborate")

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Reference architecture | แบบอ้างอิงมาตรฐานที่โครงการใช้เป็นจุดเริ่ม | แบบบ้านสำเร็จรูปที่ผ่านการอนุมัติแล้ว เลือกแล้วปรับได้ | ลดเวลาออกแบบและลดความแตกต่างที่ไม่จำเป็น | แบบมาตรฐาน "แอปลูกค้าบน LINE OA + API gateway + CRM กลาง" | เขียนละเอียดเกินจนทุกโครงการต้องขอยกเว้น |
| Architecture principle | ข้อตกลงระดับสูงที่ใช้ตัดสินเมื่อมีทางเลือก | กฎบ้านที่ทุกคนรู้ เช่น "ใช้ของกลางก่อนสร้างใหม่" | ทำให้การตัดสินใจหลายโครงการไปทางเดียวกัน | Cloud-first, API-first, ข้อมูลลูกค้ามีเจ้าของเดียว | หลักการกว้างจนไม่ช่วยตัดสินอะไรเลย |
| Fit-for-purpose | ออกแบบให้พอดีกับโจทย์ ไม่เกินไม่ขาด | สั่งชุดให้พอดีตัว ไม่ใช่ชุดใหญ่สุดในร้าน | ไม่จ่ายค่าความซับซ้อนที่ไม่ได้ใช้ | ระบบจองที่จอดรถไม่ต้องใช้ HA ระดับ core banking | ใช้คำนี้เป็นข้ออ้างข้ามมาตรฐาน |
| Architecture exception (dispensation) | การอนุญาตให้เบี่ยงจากมาตรฐานแบบมีเงื่อนไขและมีวันหมดอายุ | ใบผ่อนผันชั่วคราว มีวันต้องกลับมาทำให้ถูก | เปิดทางให้ส่งมอบได้โดยไม่ทิ้งหนี้ถาวร | อนุญาตใช้ SFTP แทน API 6 เดือนจนระบบคู่ค้าพร้อม | อนุมัติแล้วไม่มีใครตามวันหมดอายุ |
| Technology fragmentation | เทคโนโลยีหลายแบบทำงานซ้ำกันกระจายทั่วองค์กร | บ้านที่ทุกห้องใช้ปลั๊กคนละแบบ | ค่า license ค่าคน และ integration เพิ่มโดยไม่เพิ่มคุณค่า | 3 ฝ่ายซื้อเครื่องมือ BI คนละยี่ห้อ | แก้ด้วยการบังคับรวมทันทีโดยไม่ดูต้นทุนย้าย |

**คำที่มีอยู่แล้ว:** [[glossary#Enterprise Architect vs Solution Architect]] — เรื่องนี้เพิ่มทิศทางข้อมูลสองทางและ anti-pattern ทั้งสองฝั่ง · [[glossary#Guardrail]] — ในเรื่องนี้หมายถึงกรอบสถาปัตยกรรม ไม่ใช่ guardrail ของ AI · [[glossary#Target architecture]] · [[glossary#NFR (Non-functional requirement)]] · [[glossary#Technical debt]] · [[glossary#Architecture Review Board (ARB)]] · [[glossary#Conformance / Dispensation]]

## มุมวิพากษ์
- **องค์กรเล็กไม่มีสองตำแหน่ง:** คนเดียวมักทำทั้งสองบทบาท สิ่งที่ต้องแยกคือ "หมวก" ไม่ใช่คน (ความเห็น)
- **โพสต์ไม่พูดเรื่องสิทธิ์ตัดสินใจ:** ถ้า EA กับ SA เห็นไม่ตรงกัน ใครชี้ขาด ต้องมี decision rights หรือ ARB ที่ชัด (ความเห็น)
- **ภาพเรียก Key Responsibilities ของ EA ว่า Govern portfolios:** ถ้าทำแบบควบคุมอย่างเดียว จะซ้ำ anti-pattern ที่โพสต์เตือนเอง
- **ไม่มีหลักฐานเชิงตัวเลข:** เป็นข้อเสนอเชิงหลักคิด ไม่มีกรณีศึกษาหรือข้อมูลรองรับ
- **ขาดบทบาทอื่น:** domain/platform architect และ product owner อยู่ระหว่างสองชั้นนี้ในหลายองค์กร ([[glossary#Domain architect]])

## นำไปใช้
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง (รวมการไม่ทำ) | ตัวชี้วัด (baseline) |
|---|---|---|---|
| ให้ EA เข้าร่วมตั้งแต่ช่วงเลือกเทคโนโลยี ไม่ใช่แค่ gate สุดท้าย | Head of EA | ไม่ทำ: แบบเสร็จแล้วค่อยแก้ แพงและช้า · ทำ: EA กลายเป็นคอขวดถ้าคนน้อย | % โครงการที่ EA เข้าก่อน solution design (ต้องวัด baseline ก่อน) |
| ทำ reference architecture 3–5 แบบที่ใช้บ่อย | EA ร่วมกับ SA อาวุโส | แบบอ้างอิงไม่มีใครใช้เพราะไม่ตรงหน้างาน | % โครงการที่เริ่มจากแบบอ้างอิง |
| ทะเบียนข้อยกเว้นพร้อมวันหมดอายุ และทบทวนทุกไตรมาส | ARB chair | ข้อยกเว้นกลายเป็นถาวร | จำนวนข้อยกเว้นที่เลยวันหมดอายุ |
| นำข้อยกเว้นที่ซ้ำ ≥ 3 ครั้งไปปรับมาตรฐาน | Head of EA | มาตรฐานล้าสมัย ทีมเลี่ยงกฎ | จำนวนมาตรฐานที่ปรับจากข้อมูลหน้างานต่อปี |

**ตัวอย่างในบริบทไทย (สมมติ):** ธนาคารขนาดกลางตั้งหลัก cloud-first และ API-first ตามทิศ EA และเก็บข้อมูลลูกค้าในประเทศตาม PDPA ทีม SA ออกแบบพอร์ทัลลูกค้าบน LINE OA พบว่าระบบ core เก่ายังไม่มี API สำหรับยอดคงเหลือ SA ขอยกเว้นใช้ batch ทุก 15 นาทีเป็นเวลา 6 เดือน EA อนุมัติพร้อมวันหมดอายุ และเพิ่ม "core API layer" เข้า roadmap ไตรมาสถัดไป เพราะมีอีก 2 โครงการขอข้อยกเว้นแบบเดียวกัน

## เล่าต่อ
- **ถาม (เข้าใจ):** EA กับ SA ต่างกันสั้น ๆ ยังไง → **ตอบ:** EA ดูว่าทั้งองค์กรไปถูกทางไหม SA ดูว่าโซลูชันหนึ่งตัวออกแบบถูกและสร้างได้จริงไหม
- **ถาม (ท้าทาย):** มี EA แล้วโครงการจะช้าลงไหม → **ตอบ:** ถ้า EA เจอแค่ตอนอนุมัติ ช้าแน่ ถ้า EA ให้แบบอ้างอิงและของกลางตั้งแต่ต้น โครงการที่สองเป็นต้นไปเร็วขึ้น ยังไม่มีตัวเลขในโพสต์ยืนยัน
- **ถาม (เริ่มยังไง):** องค์กรเล็กไม่มี EA ทำยังไง → **ตอบ:** ให้คนเดียวกันใส่สองหมวก เขียนหลักการ 5 ข้อ และถามทุกโครงการว่าใช้ของที่มีได้ไหม

## ทบทวนความจำ
1. คำถามหลักของ EA และ SA คืออะไร → EA: องค์กรไปถูกทางไหม · SA: ออกแบบถูกตัว ถูกวิธีไหม
2. EA ส่งอะไรให้ SA และ SA ส่งอะไรกลับ → EA ส่งทิศ มาตรฐาน ของกลาง · SA ส่งข้อจำกัด ข้อยกเว้น ข้อเสนอปรับมาตรฐาน
3. anti-pattern สองฝั่งคืออะไร → EA ตั้งมาตรฐานโดยไม่ดูหน้างาน · SA ตัดสินใจโดยไม่ดูผลต่อทั้งองค์กร
4. ผลของ anti-pattern คืออะไร → ระบบแตกกระจาย ความสามารถซ้ำ ซับซ้อน technical debt เพิ่ม
5. ข้อยกเว้นที่ดีต้องมีอะไร → เงื่อนไข วันหมดอายุ และเจ้าของที่ตามกลับมาแก้

## เชื่อมโยง
- [[2026-11-11-ea-15-second-pitch-boardroom]] — โน้ตนั้นแยก EA/SA ด้วยภาพผังเมืองกับบ้านหลังเดียว เรื่องนี้เพิ่มว่าสองบทบาทส่งข้อมูลอะไรให้กัน
- [[2026-11-11-ea-stop-enforcing-start-influencing]] — anti-pattern "EA ตั้งมาตรฐานโดยไม่ดูหน้างาน" คือ EA แบบตำรวจที่โน้ตนั้นเตือน
- [[2026-11-12-architecture-lifecycle-management]] — ข้อยกเว้นพร้อมวันหมดอายุคือ dispensation ในวงจร governance และ RACI ของ EA/SA
- [[2026-11-16-transition-to-ea-executive-operating-tools]] — ก้าวจาก SA ไปเป็น EA ต้องเปลี่ยนคำถามจาก "แบบนี้ดีไหม" เป็น "พอร์ตนี้ไปถูกทางไหม"
- [[2026-11-23-ea-transition-domain-to-enterprise-leadership]] — EA vs SA แบ่งบทบาทที่ทำงานคู่กัน โน้ตนี้คือเส้นทางจาก SA หรือสถาปนิกโดเมนขึ้นไปเป็น EA
- [[2026-11-23-ea-function-influences-ceo-cio-cfo]] — EA ที่ถามว่าองค์กรไปถูกทางไหม
- [[2026-11-23-aws-enterprise-multimodal-ai-architecture]] — ผู้เขียนเป็น Solution Architect ภาพนี้คืองานออกแบบระดับ SA ใต้ทิศทางของ EA

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->
## ภาคผนวก
### ข้อความจากภาพ
**แหล่งภาพ:** infographic ประกอบโพสต์ ไม่มีชื่อผู้ทำหรือลายน้ำที่อ่านได้ พื้นหลังเป็นภาพเมือง
**หัวเรื่อง:** Solution Architecture vs Enterprise Architecture · แถบรอง: Different Focus, Complementary Roles, Greater Business Value
**การ์ดซ้าย (น้ำเงิน) Enterprise Architecture (EA):** The enterprise-wide blueprint for business and technology
- Purpose: กำหนดทิศ หลักการ และ target architecture ขององค์กร (เรียบเรียง)
- Scope: Enterprise-wide (multiple solutions, platforms, domains, and capabilities)
- Key Responsibilities: วาง vision หลักการ มาตรฐาน roadmap · ตั้ง target/reference architecture · ให้สอดคล้องกลยุทธ์ธุรกิจ · กำกับพอร์ตเทคโนโลยีและโซลูชัน (เรียบเรียง)
**การ์ดขวา (ม่วง) Solution Architecture (SA):** The optimal design for a specific business or IT solution
- Purpose: ออกแบบโซลูชัน fit-for-purpose ตามความต้องการธุรกิจและเทคนิค (เรียบเรียง)
- Scope: A specific solution, project, or business capability (e.g., a new system, platform, or integration)
- Key Responsibilities: แปลงความต้องการเป็นแบบ · เลือกแบบและเทคโนโลยีภายใน EA guardrails · ดู NFR (security, performance, availability) · สนับสนุนการส่งมอบ (เรียบเรียง)
**How They Work Together:** EA (Sets the direction and guardrails) → SA (Designs and delivers within that direction) → Outcome (Aligned, consistent, and value-driven solutions across the enterprise)
**In Practice:** EA might define a "Cloud-First" strategy, security standards, and integration principles · SA uses these to design a specific solution (e.g., a customer portal, smart parking system, or asset management platform)
**The Takeaway:** EA ให้ภาพใหญ่และ guardrail SA ทำให้เป็นโซลูชันที่ใช้ได้จริง ไม่ใช่เลือกอย่างใดอย่างหนึ่ง แต่เป็นหุ้นส่วน (เรียบเรียง)

**โครงสร้างภาพ:** เปรียบเทียบสองคอลัมน์ (EA ซ้ายน้ำเงิน, SA ขวาม่วง) แต่ละฝั่งมีแถว Purpose · Scope · Key Responsibilities เรียงตรงกัน → แถบ 3 ขั้นแนวนอน (EA → SA → Outcome) → แถบ In Practice เขียว → แถบ Takeaway น้ำเงินเข้มพร้อมหลอดไฟ อ่านจากบนลงล่าง ข้อความหลักอยู่ที่แถบ How They Work Together และ Takeaway
**สิ่งที่ภาพเพิ่มจากข้อความ:** ตัวอย่างจริง (Cloud-First, customer portal, smart parking) และลำดับ EA → SA → Outcome แต่ภาพไม่มีลูกศรย้อนกลับและไม่มี anti-pattern ที่อยู่ในโพสต์

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| TOGAF: เมื่อพบว่าไม่สอดคล้อง องค์กรต้องเปลี่ยน architecture, ผ่อนผันชั่วคราว หรือบังคับใช้ | ✅ ยืนยัน | ปฐมภูมิ — [The Open Group, TOGAF Architecture Governance](https://pubs.opengroup.org/togaf-standard/adm-practitioners/adm-practitioners_15.html) |
| SA กำหนดเงื่อนไขการ integrate และยอมรับโซลูชัน ผู้ส่งมอบทำตามแบบนี้ | ✅ ยืนยัน | ปฐมภูมิ — [TOGAF, Walk Through Architecture to Support Solution Delivery](https://pubs.opengroup.org/togaf-standard/adm-practitioners/adm-practitioners_10.html) |
| Gartner นิยาม EA ว่าเป็นวินัยที่นำการตอบสนองขององค์กรต่อแรงเปลี่ยนแปลงไปสู่ vision ธุรกิจ | ⚠️ ยังไม่ได้ตรวจกับหน้า Gartner โดยตรง (Gartner มีหลายฉบับ) | รอง — [TOGAF Leaders Guide อ้างนิยาม Gartner 2008](https://pubs.opengroup.org/togaf-standard/togaf-leaders-guide/togaf-leaders-guide_2.html) |
| ตัวอย่าง "Cloud-First" มีจริงในไทย: ครม. อนุมัติคณะกรรมการขับเคลื่อน Cloud First Policy (มิ.ย. 2567) | ✅ ยืนยัน (สื่อ) | สื่อ — [Nation Thailand](https://nationthailand.com/news/policy/40039135) · [Tilleke & Gibbins: ร่างแนวทาง DGA 2568](https://www.tilleke.com/insights/thailand-releases-draft-guidelines-on-government-cloud-adoption-and-data-classification/) |

### แหล่งอ้างอิง
- โพสต์ต้นฉบับ (LinkedIn, ข้อความที่ผู้ใช้วางมา) และ infographic ที่แนบ
- The Open Group, TOGAF Standard — Architecture Governance; Support Solution Delivery (ลิงก์ด้านบน)
