---
title: End-to-End Data Mesh — ให้แต่ละฝ่ายเป็นเจ้าของข้อมูลเป็น "สินค้า" บนแพลตฟอร์มและกติกากลาง
source: ภาพ "End-to-End Data Mesh Architecture" และโพสต์ LinkedIn เรื่อง Data Mesh Architecture — ผู้เขียนไม่ระบุ
source_date: unknown
captured: 2026-12-02
type: infographic
tags: [#data-mesh, #data-product, #data-contract, #federated-governance, #data-platform]
related: [[2026-11-17-self-service-data-platform-ai-agents]], [[2026-11-17-data-fabric-mesh-knowledge-graph]], [[2026-11-11-onelake-five-architecture-patterns]], [[2026-11-24-data-governance-14-topics-ai-era]], [[2026-11-17-medallion-architecture-three-infographics]], [[2026-11-23-data-modelling-architecture-wheel]], [[2026-12-02-ea-reference-model-smart-manufacturing]], [[2026-12-02-ai-skills-context-engineering-data-architecture]], [[2026-12-04-anatomy-of-a-data-product]]
---

# End-to-End Data Mesh — ให้แต่ละฝ่ายเป็นเจ้าของข้อมูลเป็น "สินค้า" บนแพลตฟอร์มและกติกากลาง

**Infographic:** [data-mesh-infographic.html](../assets/data-mesh-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://claude.ai/artifact/AomR8Bcf1yM2a4kNG5Vz1Y) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

**Replica:** [data-mesh-replica.html](../assets/data-mesh-replica.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://claude.ai/artifact/J8CByedWbA7oDGDoTboMJ1) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

> **คำถามที่เรื่องนี้ตอบ:** ทำไมขอรายงานจากทีม data กลางแล้วต้องรอคิวนาน และทำไมตัวเลขยอดขายของสองฝ่ายในที่ประชุมไม่เคยตรงกัน

## เข้าใจใน 2 นาที
ลองนึกถึงเครือค้าปลีกที่มีฝ่ายขาย ฝ่ายลูกค้าสัมพันธ์ ฝ่ายซัพพลายเชน และฝ่ายการเงิน ทุกคำขอรายงานไปรวมที่ทีม data กลางทีมเดียว ทีมนี้ไม่รู้ว่า "คำสั่งซื้อที่คืนสินค้า" ฝ่ายขายนับยังไง จึงต้องถามกลับไปกลับมา คิวยาวเป็นเดือน พอฝ่ายการเงินรอไม่ไหวก็ดึงข้อมูล POS ไปทำเอง ตัวเลขยอดขายในห้องประชุมจึงมีสองชุด (ตัวอย่างสมมติ)

แก่นของเรื่องคือ ให้ฝ่ายที่รู้ข้อมูลดีที่สุดเป็นเจ้าของ และส่งข้อมูลออกมาเป็น data product (ชุดข้อมูลที่มีเจ้าของ มีสเปกบอกว่ามีอะไร และรับประกันคุณภาพ) โดยทุกฝ่ายใช้แพลตฟอร์มกลางเดียวกันและกติกาที่ระบบบังคับให้อัตโนมัติ เหมือนห้างสรรพสินค้า แต่ละร้านขายและดูแลสินค้าของตัวเอง ห้างให้ไฟ ระบบแคชเชียร์ และ รปภ. ร่วมกัน มีกฎห้างที่ทุกร้านต้องทำตาม และมีป้ายบอกทางให้ลูกค้าหาร้านเจอ

### 3 เรื่องที่ต้องจำ
1. **ฝ่ายที่รู้ข้อมูล เป็นเจ้าของ "สินค้าข้อมูล"** — แต่ละโดเมนดึงข้อมูลจากระบบของตัวเอง แปลง แล้วปล่อยเป็น data product ที่มีเจ้าของ สเปก (data contract = ข้อตกลงว่าข้อมูลมีคอลัมน์อะไร ความหมายอะไร) การตรวจคุณภาพ และ SLO (ระดับบริการที่สัญญา เช่น สดแค่ไหน) · *ในฉากของเรา:* ฝ่ายขายดูแล Orders data product จาก POS, CRM และ eCommerce รวมคำสั่งซื้อ ธุรกรรม และการคืนสินค้าในนิยามเดียว
2. **ใช้ของกันข้ามฝ่าย แทนสร้างท่อซ้ำ** — ฝ่ายอื่นหยิบ data product ไปต่อยอดได้เลย ไม่ต้องดึงข้อมูลดิบเอง จึงไม่มีนิยามซ้อน แต่ต้องตกลงรหัสกลาง (เลขคำสั่งซื้อ รหัสลูกค้า) และออกเวอร์ชันสเปกเมื่อเปลี่ยน · *ในฉากของเรา:* ฝ่ายการเงินใช้ Orders ของฝ่ายขาย รวมกับข้อมูล Billing และ Payments ของตัวเอง ทำเป็น Revenue data product ตัวเลขยอดขายเหลือชุดเดียว
3. **ห้างเดียว กติกาเดียว** — แพลตฟอร์มกลางแบบบริการตัวเอง (self-serve) ให้ทุกฝ่ายมีที่เก็บ ที่ประมวลผล และเครื่องมือเดียวกัน ส่วนกติกาความปลอดภัยและมาตรฐานตกลงร่วมกันแล้วให้ระบบบังคับอัตโนมัติ และมี catalog (สารบัญข้อมูล) ให้คนหาและขอสิทธิ์ใช้ · *ในฉากของเรา:* ฝ่ายซัพพลายเชนเปิด Inventory data product ได้เองโดยไม่ต้องตั้งเซิร์ฟเวอร์ ข้อมูลลูกค้าที่เป็นข้อมูลส่วนบุคคลถูกปิดบังให้อัตโนมัติตามกติกากลาง

**คำช่วยจำ:** เจ้าของขายเอง · ยืมของกันได้ · ห้างเดียวกติกาเดียว

### ระวัง
- Data mesh เปลี่ยนโครงสร้างคนก่อนเปลี่ยนเทคโนโลยี ถ้าฝ่ายธุรกิจไม่มีคนรับผิดชอบข้อมูลจริง มันจะกลายเป็นข้อมูลกระจัดกระจายที่ไม่มีใครดูแล องค์กรเล็กที่มีทีม data ทีมเดียวและไม่ติดคอขวด อาจยังไม่ต้องใช้ (ความเห็น)
- ซื้อ Databricks หรือ Microsoft Fabric ไม่ได้แปลว่ามี data mesh เครื่องมือช่วยจัดโดเมนและกติกา แต่เจ้าของและสเปกยังต้องสร้างเอง

### เล่าต่อใน 1 นาที
> เคยไหมที่ยอดขายของฝ่ายขายกับฝ่ายการเงินในห้องประชุมไม่ตรงกัน สาเหตุมักเป็นเพราะทุกฝ่ายต้องรอทีม data กลางทีมเดียว พอรอไม่ไหวก็ดึงข้อมูลไปทำเอง data mesh แก้แบบนี้ เรื่องแรก ให้ฝ่ายที่รู้ข้อมูลเป็นเจ้าของ และปล่อยข้อมูลเป็นสินค้าที่มีสเปกและรับประกันคุณภาพ เรื่องที่สอง ฝ่ายอื่นหยิบสินค้านั้นไปใช้ต่อได้เลย การเงินเอาคำสั่งซื้อของฝ่ายขายไปรวมกับการชำระเงิน ตัวเลขก็เหลือชุดเดียว เรื่องสุดท้าย ทุกฝ่ายใช้แพลตฟอร์มกลางและกติกากลางที่ระบบบังคับเอง เหมือนร้านในห้างที่ใช้ไฟและ รปภ. ร่วมกัน องค์กรคุณ ข้อมูลชุดไหนที่ถูกทำซ้ำมากที่สุด

### ทำพรุ่งนี้
หัวหน้าทีม data นับว่าตัวเลข "ยอดขาย" ถูกคำนวณในกี่รายงานหรือกี่ท่อข้อมูล แล้วเลือกฝ่ายเจ้าของหนึ่งฝ่ายมาเป็นเจ้าของนิยามนั้น

---

## เจาะลึก

### โครงของต้นฉบับ
หลัก 4 ข้อ (Domain Ownership · Data as a Product · Self-Serve Data Platform · Federated Governance) → ชั้น Federated Computational Governance ครอบด้านบน → 4 โดเมน แต่ละโดเมน: ระบบต้นทาง → Ingest & Transform → Data Product → Cross-Domain Product Reuse → Published Data Products & Catalog → ผู้ใช้ 4 กลุ่ม (BI · SQL · ML & AI · Applications) → Self-Serve Data Platform เป็นฐานล่างสุด

| โดเมน | ระบบต้นทาง | Data product |
|---|---|---|
| Sales | POS · CRM · eCommerce | Orders (Orders · Transactions · Returns) |
| Customer | CRM · Profiles | Customer (Customer Profile · Segments) |
| Supply Chain | ERP · WMS | Inventory (Inventory · Shipments · Stock) |
| Finance | Billing · Payments | Revenue (Revenue · Profitability) |

ป้ายตรงตัวอยู่ใน "ถ้อยคำจากต้นฉบับ"

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับพูด (เรียบเรียง) | เราตีความ |
|---|---|
| ทีม data กลางกลายเป็นคอขวดเมื่อแพลตฟอร์มโต | ปัญหาคือความรู้เรื่องข้อมูลอยู่ที่ฝ่ายธุรกิจ แต่งานอยู่ที่ทีมกลาง |
| การเงินใช้ Orders ของฝ่ายขายทำ Revenue ลดท่อซ้ำและนิยามขัดกัน | ตัวชี้วัดความสำเร็จที่วัดง่ายคือจำนวนท่อซ้ำและจำนวนนิยามที่ลดลง |
| กติกาตกลงร่วมกันและบังคับด้วยระบบอัตโนมัติเท่าที่ทำได้ | "computational" คือเขียนนโยบายเป็นโค้ด ไม่ใช่เอกสารให้คนจำ |
| เริ่มจาก data product ไม่กี่ตัวที่มีมูลค่าสูงและใช้ซ้ำได้ | เลือกตัวที่มีผู้ใช้หลายฝ่ายก่อน เช่น Orders |

### มุมวิพากษ์
- ภาพแสดงทุกโดเมนพร้อมกัน แต่ไม่บอกต้นทุนคน: ทุกโดเมนต้องมี data product owner และวิศวกร ซึ่งองค์กรไทยส่วนใหญ่ยังไม่มี (ความเห็น)
- งานสำรวจเอกสารภาคปฏิบัติพบว่าองค์กรยากที่สุดตรง federated governance โดยเฉพาะความปลอดภัย ความเป็นส่วนตัว และกฎระเบียบ ที่เดิมทีมกลางคุมอยู่
- ภาพวาด Cross-Domain Product Reuse เป็นแถบเดียว แต่ไม่แสดงรหัสกลางและการออกเวอร์ชันสเปก ซึ่งโพสต์บอกว่าจำเป็น
- โพสต์ปิดด้วยการชวนจ้าง จึงเน้นข้อดีมากกว่าเงื่อนไขที่ทำไม่สำเร็จ

### นำไปใช้
- **CDO / หัวหน้า data** เลือก data product แรก 1–2 ตัวที่มีผู้ใช้หลายฝ่าย · วัดจำนวนท่อและนิยามซ้ำก่อนและหลัง (ต้องวัด baseline ก่อน)
- **หัวหน้าฝ่ายธุรกิจ** แต่งตั้ง data product owner และตกลง SLO ความสดและความพร้อมใช้ · วัดอัตราผ่านการตรวจคุณภาพและเวลาที่ข้อมูลล่าช้า
- **ทีมแพลตฟอร์มและ EA** ตั้งรหัสธุรกิจกลาง กติกาเวอร์ชันสเปก และนโยบายที่บังคับอัตโนมัติ · วัดจำนวนครั้งที่การเปลี่ยนสเปกทำให้ผู้ใช้ปลายทางพัง

### คนฟังอาจถาม
- **ถาม (เข้าใจ):** ต่างจาก data warehouse กลางยังไง → **ตอบ:** warehouse กลางรวมทั้งข้อมูลและงานไว้ที่ทีมเดียว mesh ยังใช้ที่เก็บกลางได้ แต่ความเป็นเจ้าของและความรับผิดชอบคุณภาพย้ายไปที่ฝ่ายธุรกิจ
- **ถาม (ท้าทาย):** ให้แต่ละฝ่ายทำเอง ไม่วุ่นกว่าเดิมหรือ → **ตอบ:** ถ้าไม่มีแพลตฟอร์มกลางและกติกาที่ระบบบังคับ วุ่นแน่นอน สามชิ้นนี้ต้องมาด้วยกัน
- **ถาม (เริ่มยังไง):** เริ่มตรงไหน → **ตอบ:** ข้อมูลหนึ่งชุดที่หลายฝ่ายใช้และนิยามขัดกันบ่อย ตั้งเจ้าของ เขียนสเปก วัดคุณภาพ แล้วค่อยขยาย (ความเห็น)

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Federated computational governance | กติกาข้อมูลที่ตัวแทนโดเมนกับทีมกลางตกลงร่วมกัน แล้วเขียนเป็นนโยบายให้แพลตฟอร์มบังคับอัตโนมัติ | กฎห้างที่ประตูหนีไฟล็อกเองตามเวลา ไม่ต้องให้ร้านจำ | คุมความปลอดภัยและมาตรฐานโดยไม่ต้องตั้งด่านอนุมัติด้วยคน | ปิดบังเลขบัตรประชาชนอัตโนมัติเมื่อมีคนดึงข้อมูลลูกค้า | ตั้งชื่อว่า federated แต่ยังอนุมัติด้วยมือทุกเรื่อง |
| Cross-domain product reuse | โดเมนหนึ่งใช้ data product ของอีกโดเมนเป็นวัตถุดิบ แทนการดึงข้อมูลดิบเอง | ร้านกาแฟซื้อขนมจากร้านเบเกอรี่ในห้างมาขายคู่กัน | ลดท่อซ้ำและนิยามขัดกัน | การเงินใช้ Orders ของฝ่ายขายทำ Revenue | ไม่ตกลงรหัสกลาง ทำให้เชื่อมข้อมูลไม่ได้ |
| Data contract versioning | การออกเวอร์ชันสเปกของ data product เมื่อเปลี่ยนโครงหรือความหมาย และแจ้งล่วงหน้า | เปลี่ยนสูตรสินค้าแล้วออกฉลากรุ่นใหม่ ขายรุ่นเก่าคู่ไปช่วงหนึ่ง | ป้องกันรายงานและโมเดลปลายทางพังกะทันหัน | Orders v2 แยกคอลัมน์ส่วนลด v1 ยังเปิดให้ใช้ 3 เดือน | เปลี่ยนชื่อคอลัมน์เงียบ ๆ |
| Common business identifier | รหัสธุรกิจที่ทุกโดเมนใช้ความหมายเดียวกัน เพื่อเชื่อมข้อมูลข้ามโดเมน | เลขที่ใบเสร็จที่ทุกแผนกในห้างอ้างถึงได้ | ทำให้ data product ต่อกันได้จริง | order_id, customer_id ชุดเดียวทั้งองค์กร | แต่ละระบบใช้รหัสลูกค้าคนละชุด |

**คำที่มีอยู่แล้ว:** [[glossary#Data mesh]] · [[glossary#Data product]] · [[glossary#Domain ownership]] · [[glossary#Self-serve data platform]] · [[glossary#Federated governance]] · [[glossary#Data contract]] · [[glossary#Data catalog / Lineage]] · [[glossary#SLO / FinOps]]

## ทบทวนความจำ
1. data mesh แก้ปัญหาอะไร → ทีม data กลางเป็นคอขวด และนิยามข้อมูลขัดกันเพราะแต่ละฝ่ายทำท่อเอง
2. data product ต้องมีอะไร → เจ้าของ สเปก (data contract) การตรวจคุณภาพ และ SLO
3. ฝ่ายการเงินในภาพทำ Revenue จากอะไร → Orders ของฝ่ายขาย + Billing + Payments ของตัวเอง
4. "computational" ใน governance หมายถึงอะไร → กติกาเขียนเป็นนโยบายที่ระบบบังคับอัตโนมัติ
5. กับดักที่พบบ่อยคืออะไร → ซื้อเครื่องมือแล้วคิดว่ามี mesh ทั้งที่ฝ่ายธุรกิจยังไม่มีเจ้าของข้อมูลจริง

## เชื่อมโยง
- [[2026-11-17-self-service-data-platform-ai-agents]] — ภาพแรกของโน้ตนั้นคือ mesh + marketplace ภาพนี้ขยายเป็น 4 โดเมนพร้อมการใช้ซ้ำข้ามโดเมน
- [[2026-11-17-data-fabric-mesh-knowledge-graph]] — mesh เทียบ fabric: mesh เน้นเจ้าของ fabric เน้นชั้นเชื่อมด้วย metadata
- [[2026-11-11-onelake-five-architecture-patterns]] — Fabric domains และ OneLake เป็นทางหนึ่งในการทำ mesh บน Microsoft
- [[2026-11-24-data-governance-14-topics-ai-era]] — federated computational governance คือ governance ที่บังคับด้วยระบบ
- [[2026-11-17-medallion-architecture-three-infographics]] — ภายในแต่ละโดเมน ขั้น Ingest & Transform มักใช้ชั้น medallion
- [[2026-11-23-data-modelling-architecture-wheel]] — รหัสธุรกิจกลางและสเปกข้อมูลคืองาน data modelling ที่ mesh ต้องการ
- [[2026-12-02-ea-reference-model-smart-manufacturing]] — "ข้อมูลเป็นสินทรัพย์องค์กร" และ federated governance
- [[2026-12-02-ai-skills-context-engineering-data-architecture]] — ภูเขา mesh และ lakehouse แบบลงรายละเอียด
- [[2026-12-04-anatomy-of-a-data-product]] — data product ในภาพ data mesh ทั้งระบบ

## ภาคผนวก
### โครงสร้างภาพ
- บนลงล่าง: หลัก 4 ข้อ (สี่สีประจำ) → แถบ governance สีม่วงครอบ → 4 คอลัมน์โดเมนสีน้ำเงิน เขียว ส้ม ม่วง → แถบ reuse เชื่อม Sales กับ Finance → catalog สีเขียว → ผู้ใช้ 4 กลุ่ม → แพลตฟอร์มเป็นฐาน
- ข้อความหลักอยู่ที่แถบ reuse: ฝ่ายหนึ่งใช้สินค้าข้อมูลของอีกฝ่าย · ภาพแสดงชั้นและทางไหล ส่วนโพสต์เพิ่มข้อพิจารณาเชิง EA 5 ข้อ

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| Data mesh มีหลัก 4 ข้อ: domain ownership · data as a product · self-serve platform · federated computational governance | ✅ ตรงกับบทความต้นทางของ Zhamak Dehghani | [martinfowler.com: Data Mesh Principles and Logical Architecture](https://martinfowler.com/articles/data-mesh-principles.html) (ต้นทาง) |
| Microsoft Fabric รองรับ data mesh | ✅ แต่จำกัด: เอกสารบอกว่าตอนนี้หลัก ๆ คือจัดข้อมูลเป็น domain และให้ผู้ใช้กรองหาตาม domain | [Microsoft Learn: Fabric domains](https://learn.microsoft.com/fabric/governance/domains) (ต้นทาง) |
| Databricks รองรับ data mesh | ⚠️ ไม่พบคู่มือ data mesh ทางการ มีบล็อกชุมชนที่จับคู่หลัก mesh กับ Unity Catalog | [Databricks Community blog](https://community.databricks.com/t5/technical-blog/unity-catalog-as-a-foundation-for-governance-that-democratizes/ba-p/126983) (ชุมชน) · [What is Unity Catalog?](https://docs.databricks.com/aws/data-governance/unity-catalog) (ต้นทาง) |
| federated governance ทำยากในทางปฏิบัติ | ✅ งานสำรวจเอกสารภาคปฏิบัติพบปัญหานี้ โดยเฉพาะเรื่องความปลอดภัยและกฎระเบียบ | [arXiv 2304.01062: Data Mesh: A Systematic Gray Literature Review](https://arxiv.org/abs/2304.01062) (งานวิจัย) |

### แหล่งอ้างอิง
- ภาพ "End-to-End Data Mesh Architecture" และโพสต์ LinkedIn ที่ผู้ใช้วางมา ผู้เขียนไม่ระบุ
- ลิงก์ในตารางตรวจข้อเท็จจริง

## ถ้อยคำจากต้นฉบับ
**หัวเรื่องภาพ:** End-to-End Data Mesh Architecture

**ป้ายในภาพ (ตรงตัว ตามลำดับการอ่าน):**
- **Domain Ownership:** Business domains own, develop and operate data products.
- **Data as a Product:** Published with defined interfaces, quality standards and owners.
- **Self-Serve Data Platform:** Shared platform services enable domains to build and maintain products.
- **Federated Governance:** Domain autonomy within common security, compliance and interoperability policies.
- **Federated Computational Governance:** Security | Policies | Contracts | Standards | Compliance
- **Sales Domain:** POS · CRM · eCommerce → Ingest & Transform → Orders Data Product (Orders · Transactions · Returns)
- **Customer Domain:** CRM · Profiles → Ingest & Transform → Customer Data Product (Customer Profile · Segments)
- **Supply Chain Domain:** ERP · WMS → Ingest & Transform → Inventory Data Product (Inventory · Shipments · Stock)
- **Finance Domain:** Billing · Payments → Ingest & Transform → Revenue Data Product (Revenue · Profitability)
- **Cross-Domain Product Reuse** (ลูกศรสองทาง Sales ↔ Finance)
- **Published Data Products & Catalog:** Owners | Quality Checks | SLOs (Freshness, Availability) | Metadata & Lineage | Governed Access
- **ผู้ใช้:** BI & Reporting · SQL Analytics · ML & AI · Applications
- **Self-Serve Data Platform:** Ingestion | Storage | Compute | CI/CD | Orchestration | Data Quality | Observability | Provisioning | FinOps

**ข้อความสำคัญจากโพสต์ (ใกล้ต้นฉบับ):**
1. `centralized data teams can become a bottleneck` — แปล: ทีม data กลางอาจกลายเป็นคอขวด
2. `distributing analytical data ownership to domain teams` — แปล: กระจายความเป็นเจ้าของข้อมูลวิเคราะห์ไปที่ทีมโดเมน
3. `Finance can consume the Orders data product from Sales` — แปล: การเงินใช้ Orders data product ของฝ่ายขายได้
4. `established collectively and enforced through automated controls` — แปล: ตกลงร่วมกันและบังคับด้วยระบบอัตโนมัติ
5. `Version data contracts to protect downstream consumers` — แปล: ออกเวอร์ชันสเปกเพื่อปกป้องผู้ใช้ปลายทาง
6. `Starting with a few high-value, reusable data products` — แปล: เริ่มจาก data product ไม่กี่ตัวที่มีมูลค่าสูงและใช้ซ้ำได้

**อ้างตรง:** "Successful adoption requires organizational maturity, accountable domain teams and sustainable product ownership"

**อ้างอิง:** ผู้เขียนไม่ระบุ · โพสต์ LinkedIn เรื่อง Data Mesh Architecture และภาพ "End-to-End Data Mesh Architecture" · ไม่มีลิงก์ (ผู้ใช้วางมา) · บันทึก 2 ธ.ค. 2026
