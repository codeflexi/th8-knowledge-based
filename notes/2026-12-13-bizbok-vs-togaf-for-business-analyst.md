---
title: BIZBOK vs TOGAF — สองกรอบที่ช่วยให้ BA เข้าใจธุรกิจลึก และวางคำตอบไว้ในภาพองค์กรได้ถูกที่
source: "BIZBOK® vs TOGAF® — Differences, Complementarity, and Value for the Business Analyst" — ผู้เขียนไม่ระบุในภาพ — LinkedIn post + infographic (แนบโดยผู้ใช้)
source_date: unknown
captured: 2026-12-13
type: infographic
tags: [#business-architecture, #enterprise-architecture, #business-analysis, #BIZBOK, #TOGAF]
related: [[2026-11-16-evolution-of-enterprise-architecture]], [[2026-11-13-business-capability-value-stream-architecture]], [[2026-11-19-value-stream-in-enterprise-architecture]], [[2026-12-08-architecting-artefact-to-capability]], [[2026-12-13-architecture-governance-folklore-to-living-map]], [[2026-12-13-togaf-adm-cycle]], [[2026-12-13-business-service-design-methodologies]], [[2026-12-13-value-stream-in-enterprise-architecture]], [[2026-12-16-business-technology-integrated-discipline-map]]
---

# BIZBOK vs TOGAF — BA ต้องรู้ทั้ง "ธุรกิจคืออะไร" และ "คำตอบจะไปอยู่ตรงไหนขององค์กร"

**Replica TH8 theme:** [2026-12-13-bizbok-vs-togaf-th8.html](../assets/2026-12-13-bizbok-vs-togaf-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-bizbok-vs-togaf-th8.html)

**Infographic:** [2026-12-13-bizbok-vs-togaf-infographic.html](../assets/2026-12-13-bizbok-vs-togaf-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-bizbok-vs-togaf-infographic.html)

## คำถาม
BA รับ requirement มาเป็นข้อ ๆ แล้วทำไมยังพลาดบ่อย ทั้งที่เขียนครบทุกข้อ กรอบสองตัวนี้ช่วยตรงไหน และต้องใช้ทั้งคู่จริงไหม

## เข้าใจใน 2 นาที
**ฉาก (ตัวอย่างสมมติ):** ฝ่ายขายของบริษัทจัดจำหน่ายแห่งหนึ่งขอ "AI ช่วยอนุมัติวงเงินเครดิตให้เร็วขึ้น" เพราะ 30% ของคำสั่งซื้อรออนุมัติเฉลี่ย 1.5 วัน BA ที่รู้แค่การเก็บ requirement จะเขียนฟีเจอร์ AI ทันที BA ที่รู้สองกรอบนี้จะถามสองชุด

**แก่น:** BIZBOK ให้ "แผนที่ธุรกิจ" ส่วน TOGAF ให้ "แผนที่องค์กรทั้งระบบและวิธีเปลี่ยน" ใช้คู่กัน BA จะตอบได้ทั้งว่าปัญหาอยู่ที่ความสามารถไหนของธุรกิจ และทางแก้จะกระทบข้อมูล ระบบ เทคโนโลยี และการกำกับดูแลตรงไหน

### 3 เรื่องที่ต้องจำ
1. **BIZBOK = เข้าใจธุรกิจ** (ของ Business Architecture Guild) เครื่องมือหลักคือ ความสามารถทางธุรกิจ (capability) · สายคุณค่า (value stream) · แนวคิดข้อมูลธุรกิจ (business information) · สินค้า นโยบาย และหน่วยงาน ในฉาก: ปัญหาอยู่ที่ capability "บริหารเครดิตลูกค้า" ในขั้น "อนุมัติคำสั่งซื้อ" ของสาย Order-to-Cash และติดที่นโยบายเครดิต ไม่ได้ติดที่ AI
2. **TOGAF = วางและกำกับการเปลี่ยนทั้งองค์กร** (ของ The Open Group) เครื่องมือหลักคือ วงจร ADM · สถาปัตยกรรมสี่ชั้น ธุรกิจ ข้อมูล แอป เทคโนโลยี · การกำกับดูแลและ roadmap ในฉาก: ทางแก้ต้องแตะ ERP ข้อมูลประวัติการชำระ และต้องผ่านคณะกรรมการสถาปัตยกรรม
3. **BA ได้ห้าอย่างจากการใช้คู่กัน:** เข้าใจธุรกิจ · จัดโครง requirement ให้โยงกับเป้าหมาย · ออกแบบทางเลือกที่เหมาะ · ช่วยวาง roadmap และการเปลี่ยนแปลง · รักษาความสอดคล้องระหว่างธุรกิจกับ IT ระยะยาว

### ระวัง
ภาพย่อ BIZBOK เหลือหกองค์ประกอบ ฉบับจริง (v15, 2026) มีโดเมนหลักสิบตัว รวม stakeholders, strategies, metrics, initiatives ด้วย และภาพไม่ได้บอกว่า TOGAF เองก็มีส่วน Business Architecture อยู่แล้ว สองกรอบทับกันตรงนั้น

### เล่าต่อใน 1 นาที
"BA ที่เก่งต้องดูสองแผนที่ แผนที่แรกคือ BIZBOK บอกว่าธุรกิจมีความสามารถอะไร คุณค่าไหลผ่านขั้นไหน ข้อมูลและนโยบายไหนเกี่ยว แผนที่ที่สองคือ TOGAF บอกว่าทางแก้จะกระทบข้อมูล แอป เทคโนโลยีตรงไหน เปลี่ยนตามลำดับไหน และใครกำกับ ตัวอย่าง: ฝ่ายขายขอ AI อนุมัติเครดิต BIZBOK บอกว่าติดที่นโยบายเครดิต TOGAF บอกว่าต้องแตะ ERP และต้องผ่านบอร์ดสถาปัตยกรรม คำตอบเลยไม่ใช่แค่ฟีเจอร์ AI"

### ทำพรุ่งนี้
หยิบ requirement หนึ่งข้อที่กำลังทำ แล้วเติมสองบรรทัด: "capability และ value stream stage ที่เกี่ยว คือ…" และ "ชั้นข้อมูล แอป เทคโนโลยี ที่กระทบ คือ…"

## เจาะลึก

### โครงของต้นฉบับ
หัวเรื่อง → สองการ์ดเทียบกัน (BIZBOK ซ้าย · TOGAF ขวา) แต่ละการ์ดมี Focus · Purpose · Key Elements → ตรงกลาง "A Natural Complementarity" → แถบ "How They Help the Business Analyst (BA)" ห้าช่อง → แถบ Key Takeaway

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| BIZBOK: Business capabilities, Value streams, Business information, Products/policies/organization | ใช้ตอบ "ปัญหาอยู่ตรงไหนของธุรกิจ" ก่อนคิดทางแก้ (อนุมาน) |
| TOGAF: ADM, Business/data/application/technology architectures, Governance & roadmap | ใช้ตอบ "ทางแก้กระทบอะไร เปลี่ยนตามลำดับไหน ใครอนุมัติ" (อนุมาน) |
| Understand the business · Structure requirements · Design relevant solutions · Support transformation · Ensure cohesion and governance | ห้าบทบาทนี้ไล่จากซ้ายไปขวาเหมือนวงจรงาน BA ตั้งแต่ต้นจนดูแลหลังขึ้นระบบ (ความเห็น) |
| BA should understand business needs and the architecture where solutions are implemented | ในยุค AI ข้อนี้ยิ่งสำคัญ เพราะ agent ต้องรู้ capability และสิทธิ์ข้อมูลก่อนลงมือ (ความเห็น) |

### เทียบให้เห็นในฉากเดียว (ตัวอย่างสมมติ)
| คำถาม BA | กรอบที่ช่วย | คำตอบในฉาก |
|---|---|---|
| ปัญหาอยู่ที่ความสามารถไหน | BIZBOK · capability | บริหารเครดิตลูกค้า |
| อยู่ขั้นไหนของคุณค่า | BIZBOK · value stream | Order-to-Cash ขั้น "อนุมัติคำสั่งซื้อ" |
| ข้อมูลและนโยบายอะไรเกี่ยว | BIZBOK · information, policy | วงเงินลูกค้า ประวัติชำระ นโยบายเครดิต |
| กระทบระบบอะไร | TOGAF · data/application | ERP โมดูลขาย ฐานข้อมูลลูกหนี้ |
| ทำตามลำดับไหน | TOGAF · ADM, roadmap | แก้นโยบายก่อน แล้วค่อยต่อ AI แนะนำวงเงิน |
| ใครอนุมัติและดูแลต่อ | TOGAF · governance | คณะกรรมการสถาปัตยกรรม + เจ้าของนโยบายเครดิต |

### มุมวิพากษ์
- ภาพเป็นงานสรุปแบบกว้าง ไม่ได้บอกวิธีเชื่อมจริง เช่น BIZBOK capability map ไปใส่ใน TOGAF Phase B อย่างไร
- TOGAF มีคู่มือเรื่อง business capabilities และ value streams ของตัวเอง และอ้าง BIZBOK เป็นเอกสารอ้างอิง สองกรอบจึงซ้อนกันมากกว่าที่ภาพแสดง
- สำหรับองค์กรไทยขนาดกลาง การเริ่มทั้งสองกรอบเต็มรูปแบบหนักเกินไป เริ่มจาก capability map ระดับ 1 กับ value stream หนึ่งสาย แล้วใช้ ADM แบบย่อ (ความเห็น)
- ทั้งสองเป็นเครื่องหมายการค้าและเอกสารหลักต้องเป็นสมาชิกหรือซื้อ BIZBOK ฉบับเต็มเปิดให้สมาชิก Guild

### นำไปใช้
- **BA / Business Architect** · ตัดสินว่า requirement ไหนผูกกับ capability ใด · วัดจากสัดส่วน requirement ที่ระบุ capability และ value stream stage ได้ (ต้องวัดก่อน)
- **Enterprise Architect** · ตัดสินลำดับการเปลี่ยนใน roadmap · วัดจากจำนวน initiative ที่โยงกลับถึง capability ที่ได้คะแนนลงทุนก่อน (ต้องวัดก่อน)
- **TH8** · ใช้ BIZBOK มุม capability/value stream ใน Diagnostic และใช้ governance แบบ TOGAF ย่อใน stage-gate ของ Pilot (ความเห็น)

### คนฟังอาจถาม
- "BA ต้องสอบ TOGAF ไหม" → ไม่จำเป็น แค่รู้สี่ชั้นสถาปัตยกรรมและ ADM พอจะคุยกับ EA ได้
- "BIZBOK ต่างจาก BABOK ยังไง" → BABOK (IIBA) คือวิธีทำงาน BA มีหกหมวดความรู้ BIZBOK คือวิธีมองธุรกิจผ่าน capability และ value stream
- "ใช้ TOGAF อย่างเดียวพอไหม" → TOGAF มีส่วนธุรกิจ แต่ BIZBOK ลงรายละเอียดเรื่อง capability, value stream และ information concept ลึกกว่า

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| BIZBOK | A Guide to the Business Architecture Body of Knowledge ของ Business Architecture Guild | ตำราการวาดแผนที่ธุรกิจ | เห็นว่าธุรกิจทำอะไรได้ คุณค่าไหลยังไง ก่อนลงทุน | capability map + value stream | ทำแผนที่สวยแต่ไม่ผูกกับการตัดสินใจ |
| ADM (Architecture Development Method) | วงจรพัฒนาสถาปัตยกรรมของ TOGAF ตั้งแต่วิสัยทัศน์ถึงการกำกับการเปลี่ยน | ขั้นตอนเปลี่ยนองค์กรเป็นรอบ ๆ | ทำให้การเปลี่ยนมีลำดับและมีคนอนุมัติ | Vision → Business → Data/App → Tech → Roadmap → Governance | ทำครบทุกเฟสแม้โจทย์เล็ก |
| Business information concept | ข้อมูลที่ธุรกิจพูดถึงในภาษาธุรกิจ เช่น ลูกค้า คำสั่งซื้อ วงเงิน | คำนามหลักของธุรกิจ | ให้ทุกฝ่ายใช้คำเดียวกัน | "วงเงินเครดิตลูกค้า" | สับสนกับตารางในฐานข้อมูล |
| Architecture governance | การกำกับให้ทางแก้ตรงกับสถาปัตยกรรมและมาตรฐานที่ตกลง | กรรมการตรวจแบบก่อนสร้าง | ลดระบบซ้ำซ้อน คุมความเสี่ยงระยะยาว | บอร์ดสถาปัตยกรรมอนุมัติการต่อ AI กับ ERP | กลายเป็นด่านที่ทำให้ช้า |
| BABOK | A Guide to the Business Analysis Body of Knowledge ของ IIBA มีหกหมวดความรู้ | ตำราวิธีทำงาน BA | มาตรฐานวิชาชีพ BA | elicitation, requirements lifecycle | คิดว่ารู้ BABOK แล้วเข้าใจธุรกิจครบ |

[[glossary#TOGAF]] · [[glossary#Value stream]] · [[glossary#Value stream stage]]

## ทบทวนความจำ
1. BIZBOK เป็นของใคร และเน้นอะไร → Business Architecture Guild เน้น business architecture
2. TOGAF เป็นของใคร และเน้นอะไร → The Open Group เน้น enterprise architecture
3. สี่ชั้นสถาปัตยกรรมของ TOGAF คืออะไร → ธุรกิจ ข้อมูล แอปพลิเคชัน เทคโนโลยี
4. ห้าสิ่งที่ BA ได้จากการใช้สองกรอบคู่กันคืออะไร → เข้าใจธุรกิจ · จัดโครง requirement · ออกแบบทางเลือก · ช่วยการเปลี่ยนแปลง · รักษาความสอดคล้องและการกำกับดูแล
5. BABOK v3 มีกี่หมวดความรู้ → หกหมวด

## เชื่อมโยง
- [[2026-11-16-evolution-of-enterprise-architecture]] — TOGAF มาจากสาย TAFIM
- [[2026-11-13-business-capability-value-stream-architecture]] — capability และ value stream ที่เป็นแกนของ BIZBOK
- [[2026-11-19-value-stream-in-enterprise-architecture]] — แมป stage → capability → service → app
- [[2026-12-08-architecting-artefact-to-capability]] — จาก artefact ถึง capability
- [[2026-12-13-architecture-governance-folklore-to-living-map]] — BIZBOK กับ TOGAF และเฟสของ ADM
- [[2026-12-13-togaf-adm-cycle]] — BIZBOK กับ TOGAF
- [[2026-12-13-business-service-design-methodologies]] — มุม business architecture
- [[2026-12-13-value-stream-in-enterprise-architecture]] — BIZBOK
- [[2026-12-16-business-technology-integrated-discipline-map]] — BA ใช้ BIZBOK กับ TOGAF คู่กัน

## ภาคผนวก
### โครงสร้างภาพ
หัวข้อ · การ์ด BIZBOK (สีเขียว, โลโก้ Guild) · วงกลางเฟือง "A Natural Complementarity" · การ์ด TOGAF (สีน้ำเงิน, โลโก้ The Open Group) · แถบหัวข้อ BA · ห้าการ์ดไอคอน · แถบ Key Takeaway สีกรมท่า

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| BIZBOK Guide ของ Business Architecture Guild ฉบับล่าสุด v15 (ลิขสิทธิ์ 2026) โดเมนหลักสิบ: stakeholders, capabilities, organization, information, value streams, metrics, policies, strategies, products, initiatives | ✅ ยืนยัน (เอกสารผู้จัดทำ) | https://cdn.ymaws.com/www.businessarchitectureguild.org/resource/resmgr/bizbok15/BIZBOKv15_introduction.pdf |
| BIZBOK ออกฉบับใหม่ทุกปี เปิดให้สมาชิก Guild (v14 ประกาศ มี.ค. 2025) | ✅ ยืนยัน (ข่าวประชาสัมพันธ์) | https://prnewswire.com/news-releases/business-architecture-guild-releases-bizbok-guide-v13-302094893.html |
| TOGAF 10th Edition แบ่ง Fundamental Content (ADM, ADM Techniques, Architecture Content, EA Capability and Governance) กับ Series Guides | ✅ ยืนยัน (The Open Group) | https://help.opengroup.org/hc/en-us/articles/32726995273362-Understanding-the-TOGAF-Standard |
| TOGAF Series Guide อ้าง BIZBOK เป็นเอกสารอ้างอิง และมี guide เรื่อง capabilities/value streams | ✅ ยืนยัน (The Open Group) | https://pubs.opengroup.org/togaf-standard/business-architecture/business-models.html |
| BABOK v3 มีหกหมวดความรู้ | ✅ ยืนยัน (IIBA) | https://www.iiba.org/career-resources/a-business-analysis-professionals-foundation-for-success/babok/ |
| ห้าบทบาทของ BA ในภาพเป็นข้อสรุปของผู้เขียน | ⚠️ ความเห็นผู้เขียน ไม่ใช่เนื้อหาจากเอกสารทางการ | — |

### แหล่งอ้างอิง
- Business Architecture Guild — BIZBOK v15 Introduction (PDF) ลิงก์ด้านบน
- The Open Group — Understanding the TOGAF Standard ลิงก์ด้านบน
- The Open Group — TOGAF Series Guide: Business Models ลิงก์ด้านบน

## ถ้อยคำจากต้นฉบับ
- หัวข้อ: "BIZBOK® vs TOGAF® — Differences, Complementarity, and Value for the Business Analyst"
- BIZBOK: Focus "Business Architecture" · Purpose "Understand, structure, and transform the business to create value" · Key Elements: Business capabilities · Value streams · Business information · Products, policies, and organization
- TOGAF: Focus "Enterprise Architecture" · Purpose "Design, govern, and evolve the overall enterprise and IT landscape" · Key Elements: ADM method (Architecture Development Method) · Business, data, application, and technology architectures · Governance and transformation roadmap
- กลาง: "A Natural Complementarity"
- "How They Help the Business Analyst (BA)": Understand the Business · Structure Requirements · Design Relevant Solutions · Support Transformation · Ensure Cohesion and Governance
- Key Takeaway: "BIZBOK® gives the Business Analyst deep business insight and value context, while TOGAF® provides the enterprise-wide framework, method, and governance to transform."
- ประโยคที่ยกได้ (จากโพสต์): "A Business Analyst should not only understand business needs but also the architecture…"
