---
title: Fractal Business Ontology — กราฟความรู้เล็กที่สุดที่ผูกเป้าหมาย งาน และตัวชี้วัดให้ตรงกันตลอดเวลา ใช้ซ้ำได้ทุกระดับ
source: ภาพ "Fractal Business Ontology" + โพสต์ (ต่อจากโพสต์ Semantic-driven Architecture ของผู้เขียน) — ผู้เขียนไม่ระบุในที่แนบ — แนบโดยผู้ใช้
source_date: unknown
captured: 2026-12-16
type: infographic
tags: [#ontology, #knowledge-graph, #okr, #kpi, #semantic-architecture, #operating-model]
related: [[2026-12-14-enterprise-semantic-architecture]], [[2026-11-24-ontology-taxonomy-knowledge-graph-semantic-layer]], [[2026-12-03-shared-enterprise-ontology-agents]], [[2026-12-16-ai-value-operating-scorecard]], [[2026-12-16-grc-seven-layer-model]]
---

# Fractal Business Ontology — กราฟความรู้เล็กที่สุดที่ผูกเป้าหมาย งาน และตัวชี้วัดให้ตรงกันตลอดเวลา ใช้ซ้ำได้ทุกระดับ

**Infographic:** [2026-12-16-fractal-business-ontology-infographic.html](../assets/2026-12-16-fractal-business-ontology-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-16-fractal-business-ontology-infographic.html)

**Replica TH8 theme:** [2026-12-16-fractal-business-ontology-th8.html](../assets/2026-12-16-fractal-business-ontology-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-16-fractal-business-ontology-th8.html)

> **คำถามที่เรื่องนี้ตอบ:** จะรู้ได้อย่างไรว่างานที่ทีมทำทุกวัน ส่งผลต่อ OKR จริงหรือเปล่า และใช้ต้นทุนเท่าไร

## เข้าใจใน 2 นาที
ศูนย์บริการลูกค้าสาขาหนึ่งได้ OKR ว่า "ลดเวลาปิดเรื่องร้องเรียนจาก 5 วันเหลือ 2 วัน" ทีมรับไป วางวิธีทำ เขียนขั้นตอน แบ่งบทบาท แล้วทำงานทุกวัน แต่ตอนรีวิวรายไตรมาส ไม่มีใครบอกได้ว่าขั้นตอนไหนทำให้ช้า เรื่องไหนทำผิดขั้นตอน และต้องใช้ชั่วโมงคนไปเท่าไร เพราะข้อมูลแต่ละส่วนอยู่คนละที่ (ตัวอย่างสมมติ)

แก่นคือ **วาดเป้าหมาย ทีม กลยุทธ์ กติกา ขั้นตอน บทบาท งาน ทรัพยากร ผลลัพธ์ และตัวชี้วัด เป็นกราฟเดียวที่มีความสัมพันธ์ชัดเจน แล้วบันทึกทุกงานเป็น event ให้ข้อมูลไหลกลับไปที่ตัวชี้วัดและ OKR** ผู้เขียนเรียกว่า fractal เพราะโครงเดียวกันใช้ได้ทั้งระดับบริษัทจนถึงทีมสาขาเดียว

### 3 เรื่องที่ต้องจำ
1. **เป้าหมาย ความรับผิดชอบ และ KPI** — เป้าหมายและ OKR ถูกมอบให้ทีมที่รับผิดชอบ (หรือทีมยอมรับ) และกำหนด KPI วัดว่าบรรลุแค่ไหนและใช้ต้นทุนเท่าไร · *ในฉากของเรา:* KPI คือเวลาปิดเรื่องเฉลี่ยและชั่วโมงคนต่อเรื่อง
2. **กลยุทธ์การทำงานและ operation model** — ทีมวางกลยุทธ์การทำงานภายใต้เครื่องมือที่มี และกติกาของบริษัท แล้วแตกเป็นขั้นตอนและ protocol · บทบาทกำหนดโดยคู่ค้าและเครื่องมือ · *ในฉากของเรา:* เส้นทางหลักคือ รับเรื่อง → คัดแยก → ส่งต่อ → ตอบลูกค้า ภายใต้กติกาว่าเรื่องการเงินต้องให้หัวหน้าอนุมัติ
3. **วงป้อนกลับจาก event** — ทุกงานบันทึกเป็น event ข้อมูลบอกได้ว่าทำตามกติกาไหม คุณภาพดีไหม และสูญเสียต้นทุนตรงไหน สัญญาณนี้ไปที่ KPI แล้ว KPI บอกว่า OKR ไปถึงไหน · *ในฉากของเรา:* event ชี้ว่าเรื่องที่ต้องรอหัวหน้าอนุมัติใช้เวลาเพิ่มเฉลี่ยสองวัน

**คำช่วยจำ:** เป้า → ทีม → กลยุทธ์ → ขั้นตอน → งาน → event → KPI → เป้า

### ระวัง
- เป็นโมเดลแนวคิดของผู้เขียน ยังไม่ได้บอกว่า implement บนเครื่องมืออะไร
- การบันทึกทุกงานเป็น event ต้องมีระบบที่เก็บได้จริง งานที่ทำนอกระบบ (โทร คุยหน้างาน) จะหายไปจากกราฟ (ความเห็น)

### เล่าต่อใน 1 นาที
> ทีมสาขาได้ OKR ลดเวลาปิดเรื่องร้องเรียน แต่รีวิวแล้วไม่รู้ว่าช้าที่ขั้นไหน Fractal Business Ontology วาดทุกอย่างเป็นกราฟเดียว เป้าหมายมอบให้ทีม ทีมวางกลยุทธ์ภายใต้เครื่องมือและกติกา กลยุทธ์แตกเป็นขั้นตอน บทบาททำงาน งานใช้ทรัพยากรและสร้างผลลัพธ์ KPI ประเมินทั้งผลลัพธ์และการใช้ทรัพยากร ทุกงานบันทึกเป็น event จึงรู้ได้ว่าทำตามกติกาไหม คุณภาพเป็นอย่างไร และเสียต้นทุนตรงไหน โครงเดียวกันใช้ได้ทุกระดับ ตั้งแต่บริษัทจนถึงทีมเดียว

### ทำพรุ่งนี้
หัวหน้าทีมหยิบ OKR หนึ่งข้อ แล้ววาดสิบโหนดในภาพบนกระดาษ ใส่ชื่อจริงของทีม ขั้นตอน และ KPI ลงไป ดูว่าเส้นไหนยังไม่มีข้อมูล

---

## เจาะลึก
### โครงของต้นฉบับ (โหนดและความสัมพันธ์)
| จาก | ความสัมพันธ์ | ไปยัง |
|---|---|---|
| Goals & OKRs | are commissioned to | Accountable Team |
| Goals & OKRs | achievement is determined by | Performance Indicators |
| Accountable Team | define | Execution Strategy (โหนดกลาง สีแดง) |
| Parties & Tools | determine | Execution Strategy |
| Parties & Tools | determine | Team Roles |
| Parties & Tools | are engaged in compliance with | Policies & Rules |
| Policies & Rules | determine | Execution Strategy |
| Execution Strategy | produce | Outcomes & Results |
| Execution Strategy | determine | Procedures & Protocols |
| Procedures & Protocols | comply with | Policies & Rules |
| Procedures & Protocols | involve | Tasks & Operations |
| Team Roles | perform | Tasks & Operations |
| Tasks & Operations | consume | Resources |
| Performance Indicators | assess quality of | Outcomes & Results |
| Performance Indicators | assess usage of | Resources |

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับพูด | เราตีความ |
|---|---|
| fractal: โครงเดียวใช้ทุกระดับ | ทำให้ roll-up จากทีมขึ้นบริษัทได้ ถ้าใช้ ID ร่วม (อนุมาน) |
| ทุกงานเป็น event ใน semantic-driven architecture | ใกล้กับ process mining ที่ใช้ event log วัดการทำตามขั้นตอน (อนุมาน) |
| KPI วัดทั้งผลและต้นทุน | ตรงกับการวัดต้นทุนต่องานที่สำเร็จใน [[2026-12-16-ai-value-operating-scorecard]] |
| Policies & Rules กำกับขั้นตอน | เชื่อมกับชั้น policies & controls ใน [[2026-12-16-grc-seven-layer-model]] |

### มุมวิพากษ์
- กราฟมีแค่สิบโหนด จงใจให้เล็ก แต่ไม่มีโหนดลูกค้าหรือความเสี่ยง
- คำกริยา "determine" ใช้ซ้ำห้าเส้น ความหมายต่างกัน ถ้าจะทำเป็น ontology จริงควรแยกชื่อความสัมพันธ์ (ความเห็น)
- ไม่ได้บอกว่าใครเป็นเจ้าของกราฟและปรับปรุงเมื่อไร

### นำไปใช้
- **หัวหน้าทีม** · ตัดสินว่าขั้นตอนไหนต้องบันทึกเป็น event · วัดสัดส่วนงานที่มี event (ต้องวัดก่อน)
- **PMO / ฝ่ายกลยุทธ์** · ตัดสินโครง OKR ที่ทุกทีมใช้ร่วม · วัดจำนวน OKR ที่เชื่อมกับ KPI ที่มีข้อมูลจริง (ต้องวัดก่อน)
- **สถาปนิกข้อมูล** · ตัดสิน ID ร่วมของทีม บทบาท และงาน · วัดจำนวนโหนดที่ map กับระบบจริงได้ (ต้องวัดก่อน)

### คนฟังอาจถาม
- **ต่างจาก OKR ธรรมดาอย่างไร** → OKR บอกเป้า กราฟนี้ผูกเป้าเข้ากับงานจริงและต้นทุน
- **ต้องมี graph database ไหม** → เริ่มจากตารางความสัมพันธ์ก็ได้ สำคัญที่ชื่อโหนดและ ID ตรงกัน
- **fractal หมายถึงอะไร** → โครงเดียวซ้ำทุกระดับ บริษัท ฝ่าย ทีม

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Fractal Business Ontology | กราฟความรู้ขนาดเล็กที่ผูกเป้าหมาย งาน และ KPI ใช้โครงเดียวกันทุกระดับองค์กร | แผนผังเดียวใช้ได้ทุกชั้น | ดูว่างานส่งผลต่อเป้าแค่ไหน | ทีมสาขาใช้โครงเดียวกับบริษัท | วาดแล้วไม่มีข้อมูลเติม |
| Execution strategy | วิธีที่ทีมเลือกทำให้ถึงเป้า ในรูป value chain หรือเส้นทางหลักของงาน | แผนเดินงาน | จุดเชื่อมระหว่างเป้ากับขั้นตอน | รับเรื่อง → คัดแยก → ตอบ | เป็นแค่สไลด์ |
| Operational event | บันทึกของงานแต่ละครั้งพร้อมข้อมูลและ metadata | ร่องรอยของงาน | วัดการทำตามกติกาและต้นทุน | log การส่งต่อเรื่อง | งานนอกระบบไม่มี event |

**คำที่มีอยู่แล้ว:** [[glossary#OKR (Objectives and Key Results)]] · [[glossary#Knowledge graph]] · [[glossary#Ontology]] · [[glossary#Leading vs lagging KPI]]

## ทบทวนความจำ
1. โหนดกลางของกราฟ → Execution Strategy
2. KPI ประเมินอะไรสองอย่าง → คุณภาพของผลลัพธ์ · การใช้ทรัพยากร
3. ทำไมเรียกว่า fractal → โครงเดียวใช้ซ้ำทุกระดับ ตั้งแต่บริษัทถึงทีมเดียว
4. event บอกอะไรสามอย่าง → การทำตามกติกา · คุณภาพ · ต้นทุนและความสูญเสีย
5. อะไรกำหนด Execution Strategy → ทีมที่รับผิดชอบ · คู่ค้าและเครื่องมือ · นโยบายและกติกา

## เชื่อมโยง
- [[2026-12-14-enterprise-semantic-architecture]] — สถาปัตยกรรมความหมายขององค์กร
- [[2026-11-24-ontology-taxonomy-knowledge-graph-semantic-layer]] — ontology, KG, semantic layer
- [[2026-12-03-shared-enterprise-ontology-agents]] — ontology ร่วมของ agent
- [[2026-12-16-ai-value-operating-scorecard]] — วัดคุณค่าและต้นทุนต่องาน
- [[2026-12-16-grc-seven-layer-model]] — GRC เจ็ดชั้น

## ภาคผนวก
### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| โมเดลกราฟและวงป้อนกลับ | ⚠️ กรอบแนวคิดของผู้เขียน ไม่มีข้อเท็จจริงให้ตรวจ | — |

### แหล่งอ้างอิง
- "Fractal Business Ontology" (ภาพ) และโพสต์ที่แนบ — ไม่ปรากฏชื่อผู้เขียนในที่แนบ (ผู้เขียนอ้างถึงโพสต์ก่อนหน้าเรื่อง Semantic-driven Architecture)

## คำแปลโพสต์ (อังกฤษคู่ไทย)
> แปลจากโพสต์ที่แนบ · แต่ละบรรทัดอังกฤษตามด้วยคำแปลไทย · ตัด hashtag ออก

A recurring question from my last post on Semantic-driven Architecture was how a Results Assessment ontology can actually track business results in practice.
คำถามที่มาซ้ำ ๆ จากโพสต์ก่อนของผมเรื่อง Semantic-driven Architecture คือ ontology สำหรับประเมินผลลัพธ์ จะติดตามผลธุรกิจในทางปฏิบัติได้อย่างไร

Here is my answer: what I call the Fractal Business Ontology—a minimal knowledge graph designed to keep Business Goals, Tasks & Operations, and Performance Indicators continuously in sync.
นี่คือคำตอบของผม: สิ่งที่ผมเรียกว่า Fractal Business Ontology — กราฟความรู้ขนาดเล็กที่สุด ที่ออกแบบให้เป้าหมายธุรกิจ งานและการดำเนินงาน และตัวชี้วัดผลงาน ตรงกันอย่างต่อเนื่อง

I call it fractal because the same structure applies recursively at any level of the organization: from shaping company-wide execution (the Business Model) down to a single local office team.
ผมเรียกว่า fractal เพราะโครงสร้างเดียวกันใช้ซ้ำได้ทุกระดับขององค์กร ตั้งแต่การวางการดำเนินงานทั้งบริษัท (โมเดลธุรกิจ) ลงไปจนถึงทีมสำนักงานท้องถิ่นทีมเดียว

Here is how the pieces connect:
ชิ้นส่วนต่าง ๆ เชื่อมกันอย่างนี้:

1️⃣ Goals, Accountability & KPIs
1️⃣ เป้าหมาย ความรับผิดชอบ และ KPI

It starts with a Business Goal and one or more Key Results (OKRs). Two things follow:
เริ่มจากเป้าหมายธุรกิจ และผลลัพธ์หลักหนึ่งข้อหรือมากกว่า (OKR) แล้วตามด้วยสองอย่าง:

- An Accountable Team is commissioned—or, from the team's perspective, acknowledges and accepts those OKRs.
- มีการมอบหมายทีมที่รับผิดชอบ หรือในมุมของทีม คือรับรู้และยอมรับ OKR เหล่านั้น

- Key Performance Indicators (KPIs) are defined to measure how well the desired results are achieved—and at what cost.
- กำหนดตัวชี้วัดผลงานหลัก (KPI) เพื่อวัดว่าบรรลุผลที่ต้องการได้ดีแค่ไหน และด้วยต้นทุนเท่าไร

2️⃣ Execution Strategy & Operation Model
2️⃣ กลยุทธ์การทำงานและโมเดลการดำเนินงาน

Working within accessible/affordable Tools & Services and bounded by Company Policies, the Accountable Team shapes an Execution Strategy.
ทีมที่รับผิดชอบวางกลยุทธ์การทำงาน โดยทำงานภายใต้เครื่องมือและบริการที่เข้าถึงได้และจ่ายไหว และอยู่ในกรอบนโยบายของบริษัท

In the knowledge graph, this takes the form of a value chain or the happy path of an operation journey, which is later decomposed into detailed Procedures & Protocols that make up the business operation model.
ในกราฟความรู้ สิ่งนี้อยู่ในรูปของ value chain หรือเส้นทางปกติ (happy path) ของการดำเนินงาน ซึ่งต่อมาจะถูกแตกเป็นขั้นตอนและ protocol อย่างละเอียด ที่ประกอบเป็นโมเดลการดำเนินงานของธุรกิจ

3️⃣ Roles, Execution & Cost
3️⃣ บทบาท การทำงาน และต้นทุน

Team members—adopting one or more Team Roles—execute the Tasks & Operations defined in the operation manual.
สมาชิกทีม ซึ่งรับบทบาทหนึ่งบทบาทหรือมากกว่า ทำงานและการดำเนินงานตามที่กำหนดในคู่มือปฏิบัติงาน

That execution produces Business Outcomes & Results, while consuming role time alongside financial costs tied to associated materials, tools, and services.
การทำงานนั้นสร้างผลลัพธ์ทางธุรกิจ พร้อมกับใช้เวลาของแต่ละบทบาท และต้นทุนทางการเงินที่ผูกกับวัสดุ เครื่องมือ และบริการที่เกี่ยวข้อง

The Feedback Loop
วงป้อนกลับ

Every Task & Operation is logged as an Event inside the Semantic-driven Architecture. Their data and metadata let us track:
ทุกงานและการดำเนินงานถูกบันทึกเป็น event ใน Semantic-driven Architecture ข้อมูลและ metadata ของมันทำให้เราติดตามได้:

- Compliance with policies and protocols
- การปฏิบัติตามนโยบายและ protocol
- Execution quality and effectiveness
- คุณภาพและประสิทธิผลของการทำงาน
- Operational costs and waste
- ต้นทุนการดำเนินงานและความสูญเปล่า

Those signals feed directly into Performance Indicators, which in turn reveal how well OKRs are actually being achieved.
สัญญาณเหล่านี้ป้อนเข้าตัวชี้วัดผลงานโดยตรง และตัวชี้วัดก็เผยว่า OKR บรรลุได้จริงแค่ไหน

How are you connecting day-to-day operational events to strategic outcomes and cost visibility in your architectures? What would you change or add to this KG?
คุณเชื่อม event การดำเนินงานประจำวันเข้ากับผลลัพธ์เชิงกลยุทธ์และการมองเห็นต้นทุนในสถาปัตยกรรมของคุณอย่างไร คุณจะเปลี่ยนหรือเพิ่มอะไรในกราฟความรู้นี้

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว:**
- หัว (แถบแดง): Fractal Business Ontology
- โหนด: Goals & OKRs · Accountable Team · Parties & Tools · Team Roles · Execution Strategy (แดง กลาง) · Policies & Rules · Performance Indicators · Outcomes & Results · Procedures & Protocols · Tasks & Operations · Resources
- เส้น: are commissioned to · achievement is determined by · define · determine (×5) · are engaged in compliance with · produce · comply with · involve · perform · assess quality of · assess usage of · consume

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `a minimal knowledge graph` — แปล: กราฟความรู้ขนาดเล็กที่สุด
2. `the same structure applies recursively at any level` — แปล: โครงเดียวใช้ซ้ำทุกระดับ
3. `Every Task & Operation is logged as an Event` — แปล: ทุกงานบันทึกเป็น event

**อ้างตรง:** "a minimal knowledge graph designed to keep Business Goals, Tasks & Operations, and Performance Indicators continuously in sync"

**อ้างอิง:** ไม่ระบุผู้เขียน · Fractal Business Ontology · โพสต์ (ไม่มีลิงก์ในที่แนบ) · ไม่ระบุวันที่
