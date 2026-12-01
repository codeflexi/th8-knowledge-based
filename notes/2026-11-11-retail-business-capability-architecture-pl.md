---
title: Retail Business Capability Architecture — จากปัญหาธุรกิจสู่ผลกำไรที่วัดได้
source: "Retail Business Capability Architecture → From Business Problem to Measurable P&L Impact" — โพสต์ LinkedIn + infographic 10 ช่อง โดย Chalapathi Reddy DS
source_date: unknown
captured: 2026-11-11
type: post + infographic
tags: [#enterprise-architecture, #business-capability, #retail, #P&L, #value-realization]
related: [[2026-11-11-eea-part20-capability-maturity-coherence]], [[2026-11-11-ea-15-second-pitch-boardroom]], [[2026-11-11-ai-enterprise-pilot-to-value-gap]], [[2026-11-11-unbeatable-krathing-mission-to-the-moon]], [[2026-11-11-ea-stop-enforcing-start-influencing]], [[2026-11-11-how-a-bank-works-interview]], [[2026-11-11-medallion-gold-layer-use-case]], [[2026-11-11-integration-architecture-design-for-failure]], [[2026-11-12-context-ontology-semantic-layer]], [[2026-11-13-strategy-to-capability-map]], [[2026-11-16-value-stream-mapping-thai-organizations]], [[2026-11-13-business-capability-value-stream-architecture]], [[2026-11-18-retail-decision-authority-engineering]], [[2026-11-19-capability-centric-enterprise]], [[2026-11-20-capability-based-initiative-roadmap]]
---

# Retail Business Capability Architecture — จากปัญหาธุรกิจสู่ผลกำไรที่วัดได้

<!-- ═══ ชั้น 1: สรุปหน้าเดียว ═══ -->
## สรุปหน้าเดียว

**แก่นในประโยคเดียว:** ร้านค้าปลีกที่รายได้โตแต่กำไรหด ไม่ได้ต้องการเทคโนโลยีเพิ่ม แต่ต้องการเห็นว่า capability ไหนกำลังกินกำไร แล้วแก้ตั้งแต่กระบวนการ ข้อมูล ระบบ จนถึงตัวเลขกำไรที่วัดได้

> ประโยคหลักของโพสต์: "The deliverable is not another technology roadmap."

**ภาพเปรียบ:** ร้านอาหารที่ขายดีขึ้นทุกเดือน แต่เงินเหลือน้อยลง เพราะรับออร์เดอร์ทั้งหน้าร้าน แอปส่งอาหาร และโทรสั่ง แต่ละช่องทางจดสมุดคนละเล่ม ของในตู้เย็นนับไม่ตรง วัตถุดิบเน่าทิ้ง ซื้อเครื่องคิดเงินใหม่ไม่ช่วย ต้องไล่ดูก่อนว่าเงินรั่วตรงไหน

**จำ 3 ข้อ**
1. **รายได้โตแต่กำไรหด → หาว่า capability ไหนกินกำไร** — ไม่ใช่รีบซื้อระบบใหม่
2. **ไล่จากปัญหาลงไปถึงระบบ แล้วไล่กลับขึ้นมาเป็นตัวเลข** — ผ่าน 12 ชั้น และทุก capability ต้องมีเจ้าของตลอดเส้น
3. **ตัวเลขในภาพเป็นตัวอย่าง** — ใช้เป็นแม่แบบวิธีคิด ไม่ใช่หลักฐานผลลัพธ์

**คำช่วยจำ:** "หารูรั่ว · ไล่ลงไล่ขึ้น · ตัวเลขสมมติ"

**ภาพรวมเป็นขั้นตอน:** Situation → Business Impact → Root Causes → Capability Architecture → 12-Layer Blueprint → KPI Dashboard → Roadmap → Value Realization

**Think on Your Feet (60–90 วินาที)** — โครง: ปัญหา → สาเหตุ → ทางแก้
> ค้าปลีกหลายเจ้ารายได้โตทุกปี แต่กำไรกลับหด มีสามเรื่อง เรื่องแรก ปัญหา ผู้บริหารแต่ละคนเห็นปัญหาคนละมุม CFO กระทบยอดกำไรข้ามช่องทางไม่ได้ COO เห็นสาขาทำงานไม่ทัน CIO ดูแลระบบที่ไม่เชื่อมกัน เรื่องที่สอง สาเหตุ capability กระจายอยู่สี่โดเมน และไม่มีใครเป็นเจ้าของทั้งเส้น เช่น ขายออนไลน์แต่ส่งของจากคลังไกล ทั้งที่สาขาใกล้มีของ เรื่องที่สาม ทางแก้ ทำแผนที่ capability หาว่าตรงไหนกินกำไร แล้วแก้ลงไปถึงข้อมูลและระบบ โดยวัดเป็นกำไรตั้งแต่วันแรก เหมือนร้านอาหารที่ขายดีแต่เงินไม่เหลือ ต้องหารูรั่วก่อนซื้อเครื่องคิดเงินใหม่... ถ้าถาม CFO วันนี้ว่าช่องทางไหนได้กำไรจริง บริษัทคุณตอบได้ไหม

**ทำพรุ่งนี้ได้เลย:** ขอข้อมูลกำไรแยกตามช่องทางจาก CFO ถ้ายังทำไม่ได้ นั่นคือ capability แรกที่ต้องแก้

**⚠️ ข้อควรระวัง:** ตัวเลขทั้งหมดในภาพเป็นตัวอย่าง (ผู้เขียนระบุเอง) และ "EBITDA loss −$12.5M" ไม่ตรงกับตัวเลขอื่นในภาพ (คำนวณได้ราว −$11M) · เป็นโพสต์ขายบริการที่ปรึกษา

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## คำถามที่เรื่องนี้ตอบ และทำไมสำคัญตอนนี้
- **คำถาม:** เมื่อรายได้โตแต่ EBITDA หด ปัญหาจริงอยู่ตรงไหน และจะแก้อย่างไรให้วัดเป็นกำไรได้
- **ทำไมสำคัญตอนนี้ (ความเห็น):** ค้าปลีกไทยขายหลายช่องทางพร้อมกัน ทั้งหน้าร้าน แอปของตัวเอง marketplace และ LINE ต้นทุนส่งของต่อออร์เดอร์และสต็อกที่กระจายหลายที่จึงกินกำไรได้ง่าย ขณะที่ระบบแต่ละช่องทางมักแยกกัน

## ต้นฉบับพูดว่า vs ตีความ
| ต้นฉบับพูดว่า | เราตีความว่า |
|---|---|
| ร้านค้าปลีกไม่ได้ต้องการลงทุนเทคโนโลยีเพิ่ม แต่ต้องการเห็นว่า capability ไหนทำลายกำไร | ใช้ capability map เป็นเครื่องมือหาสาเหตุทางการเงิน ไม่ใช่แค่เอกสารสถาปัตยกรรม |
| ผู้บริหารแต่ละคนเห็นปัญหาคนละมุม (CEO, CFO, COO, CIO) | ปัญหาเดียวกันถูกมองเป็นคนละเรื่อง เพราะไม่มีแผนที่ร่วมกัน (อนุมาน) |
| ต้นเหตุอาจเป็น capability ที่กระจัดกระจายใน 4 โดเมน | ปัญหาข้ามโดเมน เช่น ต้นทุน fulfillment ของ Digital เกิดจาก Supply Chain ไม่มีใครเป็นเจ้าของทั้งเส้น (อนุมาน) |
| สิ่งส่งมอบไม่ใช่ technology roadmap แต่คือ capability architecture ที่เชื่อมกลยุทธ์ คน กระบวนการ ระบบ ข้อมูล และผลการเงิน | คุณค่าของงาน EA ต้องวัดเป็น P&L ได้ ตรงกับหลัก "EA ปกป้องความคุ้มค่าของการเปลี่ยนแปลง" |
| ตัวเลขทั้งหมดเป็นตัวอย่าง ไม่ใช่ผลลูกค้าจริง และไม่รับประกันผล | ใช้เป็นแม่แบบวิธีคิด ห้ามใช้เป็นหลักฐานว่าทำแล้วได้ +$33.7M |

## หลักการสำคัญ
1. **เริ่มจากปัญหาการเงิน ไม่ใช่เทคโนโลยี** — ผู้บริหารจ่ายเงินให้กำไรที่กลับมา ไม่ใช่ให้ระบบใหม่
2. **มองผ่าน capability ไม่ใช่ผ่านแผนกหรือระบบ** — ปัญหาข้ามแผนก ถ้ามองแยกแผนกจะไม่เห็นต้นเหตุ
3. **ไล่จากปัญหาลงไปถึงระบบ แล้วไล่กลับขึ้นมาเป็นตัวเลข** — 12 ชั้นของภาพคือเส้นทางทั้งขาลงและขาขึ้น
4. **ทุก capability ต้องมีเจ้าของตลอดเส้น** — สาเหตุข้อสุดท้ายในภาพคือ "Limited end-to-end process ownership"
5. **ของกลางที่ทุกโดเมนใช้ร่วมกัน** — cross-cutting capabilities และชั้น technology & data คือฐานที่ทำให้ไม่ต้องสร้างซ้ำ
6. **ตั้ง KPI การเงินพร้อม baseline ตั้งแต่ต้น** — ชั้นที่ 11 ระบุให้มี baseline, target, ความถี่ และเจ้าของ

## เฟรมเวิร์ก
**1) เส้นเรื่องจากปัญหาถึงคุณค่า**
```
Situation → Business Impact → Root Causes → Capability Architecture → 12-Layer Blueprint → KPI Dashboard → Roadmap → Value Realization
```

**2) 12 ชั้น แบ่งเป็น 4 กลุ่ม (การจัดกลุ่มเป็นการตีความ)**
| กลุ่ม | ชั้น | คำถามที่ตอบ |
|---|---|---|
| ธุรกิจ | 1–3 | เกิดอะไร เสียเท่าไร ทำไม |
| กระบวนการและระบบ | 4–7 | งานไหลยังไง ใช้ระบบและข้อมูลอะไร |
| การตัดสินใจและการควบคุม | 8–10 | ใครหรืออะไรตัดสินใจ ทำงานยังไง คุมความเสี่ยงยังไง |
| คุณค่า | 11–12 | วัดผลยังไง ไปถึงเมื่อไร |

**3) แผนที่ capability 4 ชั้น**
```
4 โดเมน (Corporate | Stores | Digital | Supply Chain)
   ↓
Value chain: Plan → Buy → Merchandise → Move → Sell → Fulfill → Serve → Grow → Measure
   ↓
Cross-cutting capabilities (CX, Master Data, Analytics, AI, Integration, Security, Governance)
   ↓
Technology & Data Architecture (Process, Applications, Integration, Data, Cloud, AI, Quality, Delivery)
```

**4) Roadmap 5 phase**
Discover → Design → Build → Scale → Realize (12–18 เดือน)

## วิเคราะห์ 5 มุม

### Business
- **คุณค่า:** เปลี่ยนคำถามจาก "ควรซื้อระบบอะไร" เป็น "capability ไหนกินกำไร และแก้แล้วได้คืนเท่าไร"
- **KPI ที่ภาพใช้:** revenue, gross margin, EBITDA, inventory days, cost-to-serve, CLV, repeat rate, fulfillment cycle และ OTIF ครอบคลุมทั้งกำไร เงินสด และลูกค้า
- **ตัวเลขในภาพ:** EBITDA margin จาก 2.8% เป็น 8.8% ภายใน 12–18 เดือน ถือว่าทะเยอทะยานมาก (ความเห็น ดูหัวข้อตรวจข้อเท็จจริง)
- **ถ้าทำได้ จะเห็นอะไรเปลี่ยน:** CFO เห็นกำไรแยกตาม SKU ช่องทาง และสาขา และรู้ว่าต้องแก้ capability ไหนก่อน

### Process
- **ใช้ BPMN และ process mining หาคอขวด** จากข้อมูลจริงในระบบ ไม่ใช่จากความเห็นในห้องประชุม
- **ไล่ตาม value chain ทั้งเส้น** Plan → … → Measure เพราะปัญหามักอยู่ที่รอยต่อ เช่น Sell ทางออนไลน์ แต่ Fulfill จากสาขา
- **มี exception queue, escalation และ recovery** (ชั้น 9) แปลว่าออกแบบไว้แล้วว่าเมื่อระบบอัตโนมัติพังจะทำอย่างไร
- **ถ้าทำได้ จะเห็นอะไรเปลี่ยน:** ออร์เดอร์ที่ติดค้างมีคนเห็นและแก้ภายในวัน ไม่ใช่รอลูกค้าโทรตาม

### People
- **ผู้บริหารแต่ละคนเห็นปัญหาคนละมุม:** CEO เห็นผลงานไม่คงที่ CFO กระทบยอดกำไรข้ามช่องทางไม่ได้ COO เห็นผลผลิตต่อสาขาตก และ CIO ดูแลระบบที่ไม่เชื่อมกัน แผนที่ capability ทำให้ทุกคนคุยบนภาพเดียวกัน
- **ต้องมีเจ้าของตลอดเส้น (end-to-end owner)** ของ capability ที่ข้ามโดเมน เช่น omnichannel fulfillment
- **Phase 4 มี change management และ training** แสดงว่าภาพยอมรับว่าการเปลี่ยนคนเป็นส่วนสำคัญ
- **ถ้าทำได้ จะเห็นอะไรเปลี่ยน:** ไม่มีการโยนว่าต้นทุนส่งของเป็นปัญหาของฝ่ายดิจิทัลหรือฝ่ายโลจิสติกส์

### Technology
- **เชื่อม ERP, POS, WMS, CRM และ commerce** ด้วย API และ event streaming (Kafka) แทนการเชื่อมแบบจุดต่อจุด
- **ใช้ data platform กลาง** (lakehouse, MDM, data quality) เป็นฐานของ decision intelligence
- **เทคโนโลยีอยู่ชั้นล่างสุดของแผนที่** ไม่ใช่จุดเริ่ม ตรงกับคำว่า "not another technology roadmap"
- **ข้อสังเกต (ความเห็น):** รายชื่อเครื่องมือยาวมาก องค์กรขนาด $480M อาจไม่ต้องใช้ทั้งหมด ต้องเลือกตาม capability ที่มีปัญหา
- **ถ้าทำได้ จะเห็นอะไรเปลี่ยน:** สต็อกหน้าร้านกับสต็อกออนไลน์เป็นตัวเลขเดียวกันแบบใกล้เคียงเวลาจริง

### Life
- **รายได้โตแต่เงินเหลือน้อยลง** ใช้กับการเงินส่วนตัวได้ตรง เงินเดือนขึ้น แต่ค่าใช้จ่ายหลายช่องทางโตเร็วกว่า เช่น ผ่อนหลายที่ หรือสมัครแอปหลายเจ้า ต้องแยกดูว่า "ช่องทางไหนกินเงิน" ก่อนหาทางหาเงินเพิ่ม
- **ใช้ไม่ได้เมื่อ:** เรื่องที่ไม่มีตัวเลขให้วัด เช่น ความสัมพันธ์ ไม่ควรแปลงทุกอย่างเป็น KPI

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Business capability architecture | แผนที่ capability ของทั้งองค์กร เชื่อมกับกระบวนการ ระบบ ข้อมูล และตัวเลขการเงิน | เหมือนแผนผังบ้านที่บอกด้วยว่าห้องไหนเปลืองค่าไฟ | ใช้หาว่าจุดไหนกินกำไร และควรลงทุนตรงไหน | ภาพ ⑦ ที่แบ่ง 4 โดเมน | วาดแผนที่สวยแต่ไม่ผูกกับตัวเลข |
| Capability heatmap | แผนที่ capability ที่ระบายสีตามความพร้อมหรือปัญหา | เหมือนแผนที่รถติดใน Google Maps ที่บอกว่าเส้นไหนแดง | เลือกแก้ capability ที่แดงและกระทบกำไรมากก่อน | inventory & replenishment เป็นสีแดง | ระบายสีด้วยความรู้สึก ไม่ใช้ข้อมูล |
| Target Operating Model (TOM) | ภาพเป้าหมายว่าองค์กรจะทำงานอย่างไร | เหมือนแบบบ้านหลังรีโนเวต ก่อนลงมือทุบ | ตกลงร่วมกันก่อนลงทุนว่าจะไปทางไหน | ใครเป็นเจ้าของ omnichannel fulfillment | ทำ TOM แล้วไม่มีใครใช้ |
| Value pool / Value case | แหล่งเงินที่หาได้ / เหตุผลทางการเงินของการลงทุน | เหมือนดูว่าบิลค่าอะไรลดได้มากที่สุด ก่อนตัดสินใจประหยัด | จัดลำดับงานตามเงินที่ได้คืน | ลดต้นทุนส่งต่อออร์เดอร์ได้ X บาท | ประเมินตัวเลขสูงเกินจริงเพื่อให้ผ่านอนุมัติ |
| Cost-to-serve | ต้นทุนรวมในการให้บริการลูกค้าหรือออร์เดอร์หนึ่ง | เหมือนค่าส่ง ค่าแพ็ก ค่าคืนของ ที่บวกเข้าไปในของชิ้นหนึ่ง | บอกว่าลูกค้าหรือช่องทางไหนได้กำไรจริง | ออร์เดอร์ออนไลน์ชิ้นเล็กอาจขาดทุน | ดูแค่ยอดขาย ไม่ดูต้นทุนให้บริการ |
| Inventory days / Cash conversion cycle | จำนวนวันที่สต็อกค้าง / จำนวนวันที่เงินจมก่อนกลับมาเป็นเงินสด | เหมือนแม่ค้าที่ซื้อผักมาแล้วขายไม่หมด เงินจมอยู่ในผัก | สต็อกนานทำให้เงินจม และเสี่ยงของหมดอายุ | 76 → 60 วันในภาพ | ลดสต็อกจนของขาด |
| CLV (Customer Lifetime Value) | มูลค่าที่ลูกค้าคนหนึ่งสร้างตลอดเวลาที่เป็นลูกค้า | เหมือนลูกค้าประจำร้านกาแฟที่มาทุกวันมาหลายปี | ลงทุนรักษาลูกค้าเดิมคุ้มกว่าหาใหม่หรือไม่ | $720 → $860 ในภาพ | คำนวณจากสมมติฐานที่มองโลกสวย |
| OTIF (On-Time In-Full) | สัดส่วนออร์เดอร์ที่ส่งตรงเวลาและครบ | เหมือนสั่งข้าวกล่องสิบกล่อง แล้วมาตรงเวลาและครบสิบ | วัดคุณภาพ supply chain ในมุมลูกค้า | 92% → 97% | นับเฉพาะตรงเวลา ไม่นับว่าครบไหม |
| Process mining | วิเคราะห์ log จากระบบเพื่อดูว่างานไหลจริงอย่างไร | เหมือนดูกล้องวงจรปิดเพื่อรู้ว่าคิวติดตรงไหน แทนการถามพนักงาน | เห็นคอขวดจากข้อมูลจริง | ออร์เดอร์รออนุมัติเฉลี่ย 2 วัน | ข้อมูล log ไม่ครบ ผลจึงเพี้ยน |
| BPMN | ภาษามาตรฐานสำหรับวาดขั้นตอนงาน | เหมือนแผนผังขั้นตอนทำบัตรประชาชนที่ติดอยู่ในเขต | ทำให้ทุกฝ่ายเห็นขั้นตอนเดียวกัน | Plan → Buy → Move → Sell | วาดละเอียดเกินจนไม่มีใครอ่าน |
| Decision intelligence / Decision engineering | ออกแบบการตัดสินใจด้วยกฎ ข้อมูล และโมเดล | เหมือนสูตรที่แม่ค้าใช้ตัดสินว่าพรุ่งนี้ซื้อผักเท่าไร แต่ใช้ข้อมูลยอดขายช่วย | ตัดสินใจเรื่องราคา สินค้า และการเติมของได้ดีขึ้นอย่างสม่ำเสมอ | optimization ของ replenishment | ให้โมเดลตัดสินใจแทนคนโดยไม่มีจุดตรวจ |
| EBITDA margin | กำไรก่อนดอกเบี้ย ภาษี และค่าเสื่อม ต่อรายได้ | เหมือนดูว่าขายได้ร้อยบาท เหลือเป็นกำไรจากการทำงานกี่บาท | ตัวชี้วัดที่ผู้บริหารและนักลงทุนดู | 2.8% → 8.8% ในภาพ | เทียบข้ามธุรกิจที่โครงสร้างต้นทุนต่างกัน |

## ต้องใช้ AI ร่วมด้วยไหม

**คำตอบสั้น:** ภาพใส่ AI ไว้หลายจุด (Data, AI & Decision Intelligence, AI & Automation, ML/Forecasting) แต่ AI **ไม่ใช่จุดเริ่ม** และ**ช่วยได้มาก**ในบาง capability เท่านั้น เช่น พยากรณ์ความต้องการ การเติมของ และการตั้งราคา ซึ่งต้องทำหลังจากข้อมูลและการเชื่อมระบบ (ชั้น 5–7) พร้อมแล้ว (ความเห็น)

### หลักพิจารณา
| คำถาม | คำตอบสำหรับเรื่องนี้ |
|---|---|
| มี KPI และ baseline ไหม | ภาพมีครบ เช่น inventory days 76 และ OTIF 92% (ตัวเลขสมมติ) |
| แก้ได้ด้วยกฎหรือระบบเดิมไหม | ปัญหาระบบไม่เชื่อมกัน และไม่มีเจ้าของ แก้ได้ด้วย integration และ governance ไม่ต้องใช้ AI |
| มีการตัดสินใจหลายปัจจัยที่เขียนเป็นกฎไม่ได้ไหม | มี: เติมของ 15,000 SKU × 120 สาขา, ราคา, assortment AI ช่วยได้ |
| ข้อมูลพร้อมไหม | ตามภาพยังไม่พร้อม ("Fragmented systems and data") ต้องทำ MDM และ data platform ก่อน |
| ถ้า AI ผิด ยอมรับได้ไหม | สั่งของผิดทำให้สต็อกบวมหรือของขาด ควรเริ่มแบบ AI แนะนำ แล้วคนอนุมัติ |

### ถ้าใช้ ประยุกต์อย่างไร
| Capability | AI ช่วยไหม | อย่างไร |
|---|---|---|
| Inventory & Replenishment | **ช่วยได้มาก** | พยากรณ์ยอดขายรายสาขาและรายสินค้า แล้วแนะนำปริมาณเติม |
| Merchandise (Pricing, Assortment) | ช่วยได้ | หาราคาที่เหมาะ และเลือกสินค้าให้แต่ละสาขา |
| Order Management / Fulfillment | ช่วยได้ | เลือกว่าจะส่งจาก DC หรือสาขาไหน ให้ต้นทุนต่ำสุด |
| Customer Service | ช่วยได้ | ตอบคำถามสถานะออร์เดอร์ และสรุปเรื่องร้องเรียน |
| Finance & Controlling | บางส่วน | ช่วยกระทบยอดและอธิบายส่วนต่าง แต่ตัวเลขปิดงบต้องมีคนตรวจ |
| Strategy & P&L / Governance | ไม่ | เป็นการตัดสินใจของผู้บริหาร |
- **AI อยู่ในชั้น cross-cutting** (AI & Automation) จึงควรเป็นของกลางที่ทุกโดเมนใช้ ไม่ใช่ให้ Digital กับ Supply Chain ซื้อคนละตัว (ดู [[2026-11-11-eea-part20-capability-maturity-coherence]])
- **ใช้ AI ช่วยงานที่ปรึกษาได้ด้วย** เช่น ร่าง capability map จากเอกสารลูกค้า หรือวิเคราะห์ log สำหรับ process mining

### สัญญาณว่าใช้ผิดทาง
- เริ่มที่ "ทำ AI forecasting" ทั้งที่สต็อกในระบบยังไม่ตรงกับของจริง
- AI ของฝ่ายออนไลน์กับ AI ของฝ่ายสาขาพยากรณ์ยอดสินค้าเดียวกันได้คนละตัวเลข
- วัดผลด้วยความแม่นของโมเดล แทนการวัด inventory days หรือ OTIF

## มุมวิพากษ์
- **ใช้ไม่ได้เมื่อ:** ร้านค้าปลีกขนาดเล็กที่ระบบไม่ซับซ้อน 12 ชั้นและเครื่องมือทั้งหมดในภาพจะเกินจำเป็น หรือถ้าปัญหากำไรมาจากตลาด เช่น สงครามราคา ไม่ใช่จาก capability ภายใน (ความเห็น)
- **ข้อโต้แย้งที่แรงที่สุด:**
  - ตัวเลข +$33.7M เป็นตัวเลขสมมติ และสูงกว่าผลรวมของ gross margin (+$18.8M) กับ cost-to-serve (+$11.8M) ที่คำนวณได้จากภาพ ส่วนต่างต้องมาจากรายได้ที่โตขึ้นด้วย จึงเป็นตัวเลขที่มองบวกมาก
  - เป็นโพสต์ขายบริการ (⑤ และกล่องปิดท้าย) จึงมีแรงจูงใจให้ภาพผลลัพธ์ดูดีเกินจริง
  - ภาพแสดงความสัมพันธ์จากปัญหาไปถึงผลลัพธ์แบบเส้นตรง แต่ในความจริงผลจากหลายโครงการปนกัน แยกได้ยากว่ากำไรที่เพิ่มมาจาก capability ไหน
- **ความเห็นผู้เขียน vs หลักฐาน:** เป็นเฟรมเวิร์กและตัวอย่างสมมติ ไม่มีกรณีศึกษาจริง แต่โครงหลัก ทั้ง capability map, BPMN, process mining และ KPI ที่มี baseline เป็นแนวปฏิบัติที่ใช้กันจริงในวงการ (อนุมาน)
- **⚠️ ไม่ควรอ้าง:** ตัวเลขทุกตัวในภาพในฐานะผลลัพธ์จริง

## นำไปใช้

**คำถามสำหรับที่ประชุม (ใช้กับลูกค้าค้าปลีก)**
1. รายได้โต แต่กำไรต่อช่องทาง ต่อสาขา และต่อสินค้า เราเห็นแยกได้หรือยัง
2. capability ไหนที่ไม่มีเจ้าของตลอดเส้น เช่น ขายออนไลน์แต่ส่งจากสาขา ใครรับผิดชอบต้นทุนส่ง
3. สต็อกในระบบกับของจริงต่างกันกี่เปอร์เซ็นต์
4. ตัวชี้วัดไหนที่เรายังไม่มี baseline เช่น cost-to-serve ต่อออร์เดอร์
5. ถ้าแก้ได้แค่ capability เดียวในปีนี้ อันไหนคืนเงินมากที่สุด

**Checklist ก่อนเสนองาน capability assessment**
- [ ] มีตัวเลขปัญหาการเงินจริงของลูกค้า (ไม่ใช่ตัวเลขสมมติ)
- [ ] แผนที่ capability ครบ 4 โดเมน และระบุเจ้าของ
- [ ] heatmap ใช้ข้อมูล ไม่ใช่ความรู้สึก
- [ ] ทุก capability ที่จะแก้ผูกกับ KPI ที่มี baseline
- [ ] ระบุของกลาง (master data, integration, AI) ที่จะใช้ร่วมกัน
- [ ] ตกลงวิธีวัดผลการเงินกับ CFO ตั้งแต่ต้น

### จากหลักการสู่การปฏิบัติ
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง | ตัวชี้วัด (baseline) |
|---|---|---|---|
| แก้ capability ไหนก่อน | CFO ร่วมกับ COO | เลือกตามเสียงดัง ไม่ใช่ตามเงินที่ได้คืน | value pool ของแต่ละ capability (ต้องประเมินก่อน) |
| ใครเป็นเจ้าของ omnichannel fulfillment | COO | ต้นทุนส่งตกอยู่ระหว่าง Digital กับ Supply Chain ไม่มีใครดูแล | cost-to-serve ต่อออร์เดอร์ และ OTIF |
| ลงทุนเชื่อมระบบหรือเปลี่ยนระบบ | CIO ร่วมกับ EA | เปลี่ยนระบบใหญ่ทั้งที่ปัญหาอยู่ที่ข้อมูลไม่ตรงกัน | ความถูกต้องของสต็อกในระบบเทียบของจริง |
| ใช้ AI กับการเติมของ | หัวหน้าฝ่ายวางแผนสินค้า | ข้อมูลยังไม่พร้อม โมเดลแนะนำผิด สต็อกบวม | inventory days และอัตราของขาด (out-of-stock) |
| วิธีวัดและรับรองผลการเงิน | CFO | อ้างผลที่ไม่ได้มาจากโครงการ หรือวัดไม่ได้เลย | EBITDA margin แยกตามช่องทาง |

**ตัวอย่างในบริบทของเรา: เครือค้าปลีกไทย (ตัวอย่างประกอบ)**
- **สถานการณ์:** เครือร้านค้าปลีกไทย 300 สาขา ขายผ่านหน้าร้าน แอปของตัวเอง Shopee/Lazada และ LINE OA รายได้โต แต่กำไรต่อออร์เดอร์ออนไลน์ติดลบ
- **ใช้ 12 ชั้น:**
  - ชั้น 1–3: พบว่าออร์เดอร์ออนไลน์จำนวนมากส่งจาก DC ไกล ทั้งที่สาขาใกล้ลูกค้ามีของ
  - ชั้น 4–6: สต็อกสาขาอยู่ใน POS ส่วนสต็อกออนไลน์อยู่ในระบบ commerce และไม่ sync กัน
  - ชั้น 8: ตั้งกฎเลือกจุดส่ง แล้วค่อยเพิ่ม AI แนะนำทีหลัง
  - ชั้น 11: วัด cost-to-serve ต่อออร์เดอร์ก่อนและหลัง
- **เชื่อมกับโพสต์ที่เขียน:** นี่คือภาพ "ลูกค้าคนเดียวแต่ข้อมูลอยู่คนละช่องทาง" ในระดับ supply chain

## เล่าต่อ

**ปรับตามคนฟัง**
- **คนที่รัก:** ใช้ภาพร้านอาหารที่ขายดีแต่เงินไม่เหลือ
- **ทีม:** ให้ช่วยกันวาง capability ของงานตัวเองลงใน 4 โดเมน แล้วระบายสีว่าอันไหนมีปัญหา
- **ผู้บริหาร:** "รายได้โต แต่เราไม่รู้ว่ากำไรรั่วที่ capability ไหน ขอเวลา 6 สัปดาห์ทำ baseline และ heatmap แล้วจะเสนอว่าควรแก้อะไรก่อน และคืนเงินได้เท่าไร"

**คำถามที่คนฟังอาจถาม + แนวตอบ**
- **ถาม (เข้าใจ):** capability architecture ต่างจาก IT roadmap ยังไง → **ตอบ:** IT roadmap บอกว่าจะซื้อหรือเปลี่ยนระบบอะไรเมื่อไร ส่วน capability architecture เริ่มจากว่างานไหนกินกำไร แล้วค่อยบอกว่าต้องเปลี่ยนคน กระบวนการ ข้อมูล หรือระบบตรงไหน
- **ถาม (เข้าใจ):** cost-to-serve คืออะไร ทำไมสำคัญ → **ตอบ:** คือต้นทุนทั้งหมดในการส่งของถึงลูกค้าหนึ่งออร์เดอร์ ออร์เดอร์ออนไลน์ชิ้นเล็กอาจขาดทุนทั้งที่ยอดขายดูดี
- **ถาม (ท้าทาย):** ตัวเลข +$33.7M เชื่อได้ไหม → **ตอบ:** เชื่อไม่ได้ในฐานะผลจริง ผู้เขียนระบุเองว่าเป็นตัวอย่าง และบางตัวไม่สอดคล้องกันเอง เช่น EBITDA ที่ลดลงคำนวณได้ราว $11M ไม่ใช่ $12.5M ให้ใช้เป็นแม่แบบวิธีคิด
- **ถาม (ท้าทาย):** 12 ชั้นเยอะไปไหม บริษัทเราไม่มีงบขนาดนั้น → **ตอบ:** ไม่ต้องทำครบทุกชั้นพร้อมกัน เริ่มจากชั้น 1–3 และ 11 คือรู้ปัญหา รู้สาเหตุ และมี baseline ก็เห็นแล้วว่าควรแก้อะไรก่อน
- **ถาม (เริ่มยังไง):** ถ้าจะเริ่มพรุ่งนี้ ทำอะไรก่อน → **ตอบ:** ขอข้อมูลกำไรแยกตามช่องทางจาก CFO ถ้ายังทำไม่ได้ นั่นคือ capability แรกที่ต้องแก้
- **ถาม (เริ่มยังไง):** ใครควรเป็นเจ้าของโครงการนี้ → **ตอบ:** ฝั่งธุรกิจ เช่น COO หรือ CFO โดยมี EA ทำแผนที่และเชื่อมระบบ ถ้าให้ IT เป็นเจ้าของอย่างเดียว จะกลายเป็น technology roadmap อีกฉบับ

## ทบทวนความจำ
ทบทวนวันที่ 1, 3, 7, 30 — ปิดคำตอบแล้วลองตอบเอง (คำถามชุดนี้อยู่ใน [[review]] ด้วย)
1. **ถาม:** 4 โดเมนของ retail capability architecture คืออะไร → **ตอบ:** Corporate · Stores · Digital · Supply Chain
2. **ถาม:** value chain ค้าปลีกในภาพมีขั้นอะไรบ้าง → **ตอบ:** Plan → Buy → Merchandise → Move → Sell → Fulfill → Serve → Grow → Measure
3. **ถาม:** ทำไม cost-to-serve สำคัญกับค้าปลีกหลายช่องทาง → **ตอบ:** บอกว่าออร์เดอร์หรือช่องทางไหนได้กำไรจริง ออร์เดอร์ออนไลน์ชิ้นเล็กอาจขาดทุนทั้งที่ยอดขายดูดี
4. **ถาม:** ถ้าทำไม่ไหวทั้ง 12 ชั้น ควรเริ่มชั้นไหน → **ตอบ:** ชั้น 1–3 (ปัญหา ผลกระทบ สาเหตุ) และชั้น 11 (KPI ที่มี baseline)
5. **ถาม:** ทำไมไม่ควรเริ่มที่ AI forecasting → **ตอบ:** ข้อมูลสต็อกยังไม่ตรงและระบบยังไม่เชื่อม AI จะได้ข้อมูลผิดแล้วแนะนำผิด

## เชื่อมโยง
- **[[2026-11-11-eea-part20-capability-maturity-coherence]]**
  - **ภาพนี้คือ EEA ในอุตสาหกรรมจริง:** cross-cutting capabilities และชั้น technology & data คือ [[glossary#Shared enterprise foundations]]
  - **12 ชั้น ≈ บันได maturity ที่ละเอียดขึ้น:** ทั้งสองเรื่องย้ำให้มีหลักฐานจาก KPI ก่อนยกระดับ ([[glossary#KPI evidence]])
  - **"Limited end-to-end process ownership"** คือ [[glossary#Local vs enterprise optimization]] ในค้าปลีก
- **[[2026-11-11-ea-15-second-pitch-boardroom]]**
  - **ตัวอย่างการพูดภาษา CFO:** ทั้งภาพพูดด้วยภาษา P&L ตรงกับหลัก "EA ปกป้องความคุ้มค่าของการเปลี่ยนแปลง"
  - **"not another technology roadmap"** คือเวอร์ชันค้าปลีกของ "EA ไม่ใช่การวาดแผนภาพ"
- **[[2026-11-11-ai-enterprise-pilot-to-value-gap]]**
  - **ชั้น 11 (KPI & Financial Measurement)** คือการแก้ปัญหาไม่มี [[glossary#Baseline]] ซึ่งเป็นจุดอ่อนหลักของไทย
  - **ภาพวาง AI ไว้หลังข้อมูลและการเชื่อมระบบ** สอดคล้องกับหลักฐานที่ว่า AI ได้ผลเมื่อออกแบบงานใหม่
- **[[2026-11-11-unbeatable-krathing-mission-to-the-moon]]**
  - **End-to-end owner ของแต่ละ capability** คือ [[glossary#DRI]]
- **โพสต์ที่เขียน (ลูกค้าคนเดียวแต่ข้อมูลอยู่คนละช่องทาง, SAP ต่อซ้ำ):** ภาพนี้แสดงทางแก้ในระดับทั้งองค์กรของปัญหาเดียวกัน
- **[[2026-11-11-ea-stop-enforcing-start-influencing]]:** ทำ capability heatmap ร่วมกับเจ้าของ capability (co-creation) เพื่อให้ถูกใช้จริง
- **[[2026-11-11-how-a-bank-works-interview]]:** วิธีไล่ capability → P&L ใช้กับธนาคารได้ โดยใช้ NII ต้นทุน และสำรองหนี้เสีย
- **[[2026-11-11-medallion-gold-layer-use-case]]:** ชั้น KPI ของค้าปลีกต้องการ Gold ที่นิยามยอดขายและต้นทุนตรงกัน
- **[[2026-11-11-integration-architecture-design-for-failure]]:** สต็อกไม่ตรงในค้าปลีกหลายช่องทาง ส่วนหนึ่งมาจาก integration ที่ไม่ได้ออกแบบทางพัง
- **[[2026-11-12-context-ontology-semantic-layer]]:** ชั้น KPI ต้องมีนิยาม metric ร่วมใน semantic layer
- **[[2026-11-13-strategy-to-capability-map]]:** วิธีไล่จากกลยุทธ์ไปเป็น capability map แบบทีละขั้น พร้อม heat map และเจ้าของ
- [[2026-11-16-value-stream-mapping-thai-organizations]] — order-to-shelf value stream และวิธี map ในค้าปลีกไทย
- [[2026-11-13-business-capability-value-stream-architecture]] — capability map ค้าปลีกที่ผูกกับ P&L
- [[2026-11-18-retail-decision-authority-engineering]] — ซีรีส์เดียวกัน ใช้กรอบ 12 ชั้นเดียวกัน ฉบับนั้นเริ่มจาก capability ฉบับนี้เริ่มจากสิทธิ์ตัดสินใจ
- [[2026-11-19-capability-centric-enterprise]] — ผูก capability กับ P&L
- [[2026-11-20-capability-based-initiative-roadmap]] — ผูก capability กับ P&L

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->
## ภาคผนวก

### ข้อความจากภาพ
**แหล่งภาพ:** infographic ที่แนบมากับโพสต์ ไม่มีลายน้ำ ภาพมีตัวอักษรเล็กมาก ข้อความบางส่วนอ่านได้ไม่ชัด จึงกำกับว่า (อนุมาน) ไว้

#### ส่วนหัว
- ชื่อภาพ: **Retail Business Capability Architecture → From Business Problem to Measurable P&L Impact**
- คำโปรย: เป็นเฟรมเวิร์กแบบครบวงจรสำหรับวินิจฉัย เปลี่ยนแปลง และสร้างคุณค่าทางธุรกิจ ครอบคลุม Corporate, Stores, Digital และ Supply Chain (เรียบเรียง)

#### ① Executive Situation — Real Retail Scenario
- $480M annual revenue retailer
- 120 stores | 2 DCs | 15,000 SKUs
- eCommerce + Marketplace + B2B
- 800 suppliers | Multi-category
- Revenue growing (+6.2% YoY)
- EBITDA declining to 2.8% (from 5.4%)
- Fragmented systems and data
- Limited visibility into SKU, channel and store profitability

#### ② Business Impact — Why Act Now?
| ตัวชี้วัด | ผลกระทบ |
|---|---|
| Margin erosion | −2.6 pp (5.4% → 2.8%) |
| EBITDA loss | −$12.5M (YoY impact) |
| Inventory carrying cost | +$7.2M (+18%) |
| Fulfillment cost/order | +$1.80 (+28%) |
| Customer repeat rate | −6 pp (44% → 38%) |
| Cash conversion cycle | +16 days (76 → 92) |

#### ③ Root Causes (Across Business & Technology)
- Category mix shift to lower-margin products
- High operating costs (labor, logistics, rent)
- Inefficient inventory and replenishment
- Increasing eCommerce fulfillment cost
- Disconnected ERP, POS, WMS, CRM, Commerce
- Limited end-to-end process ownership

#### ④ Transformation Business Outcomes
| ตัวชี้วัด | เป้า |
|---|---|
| Revenue growth | +12.1% (to $538M) |
| Gross margin | +3.5 pp (32.0% → 35.5%) |
| EBITDA | +$33.7M (to $47.3M) |
| Inventory days | −16 days (76 → 60) |
| Cost-to-serve | −2.2 pp (12.0% → 9.8%) |
| Customer CLV | +19.4% ($720 → $860) |

#### ⑤ Business Opportunity — Consulting Engagements
- Retail Business Capability Assessment & Heatmap
- Target Operating Model (TOM) & Value Case
- End-to-End Process Engineering & Automation
- Enterprise Applications Modernization (ERP, CRM, WMS, Commerce)
- Data, AI & Decision Intelligence Implementation
- P&L Improvement and Value Realization Program

#### ⑥ 12-Layer Implementation Blueprint (From Problem to Value)
| # | ชั้น | สาระ (เรียบเรียง) |
|---|---|---|
| 1 | Business Trigger | เหตุการณ์เฉพาะ เช่น EBITDA ลด สต็อกสูง มาร์จินต่ำ |
| 2 | Business Impact | ผลต่อรายได้ มาร์จิน EBITDA กระแสเงินสด และลูกค้า |
| 3 | Root-Cause Analysis | ช่องว่างด้านกระบวนการ ข้อมูล ระบบ และความเป็นเจ้าของ |
| 4 | Business Process | BPMN ปัจจุบันและเป้าหมาย เช่น Plan → Buy → Move → Sell → Fulfill → Serve |
| 5 | Source Systems | ERP, POS, WMS, CRM, eCommerce, SCM, Finance |
| 6 | Data Architecture | ingestion, validation, MDM, data lake/lakehouse, data quality |
| 7 | Technology Architecture | applications, integration, cloud, platforms, containers, edge |
| 8 | Decision Engineering | business rules, decision tables, optimization เช่น pricing, assortment, replenishment |
| 9 | Execution Architecture | workflows, system actions, exception queues, escalation และ recovery |
| 10 | Control Architecture | security, compliance, audit trails, monitoring และ accountability |
| 11 | KPI & Financial Measurement | baselines, targets, frequency, owner, ROI impact |
| 12 | Implementation Roadmap | Discover → Pilot → Integrate → Test → Rollout → Stabilize → Value Validation |

#### ⑦ Retail Enterprise Business Capability Architecture (End-to-End)
**4 โดเมน**
| Corporate (Strategy & Control) | Stores (Physical Retail) | Digital (eCommerce & Channels) | Supply Chain (Source to Fulfill) |
|---|---|---|---|
| Strategy & P&L | Store Operations | eCommerce Operations | Sourcing & Procurement |
| Finance & Controlling | Workforce & Scheduling | Marketplace | Inventory & Replenishment |
| Enterprise Planning | Store Inventory | Order Management | Warehousing & Distribution |
| Risk & Compliance | Merchandising Execution | Digital Marketing | Transportation |
| Governance & Reporting | In-Store Experience | Customer Experience & Service | Last-Mile Fulfillment |

**End-to-End Retail Value Chain & Core Capabilities**
Plan (Strategy & Demand) → Buy (Sourcing & Procure) → Merchandise (Assortment & Pricing) → Move (Warehouse & Logistics) → Sell (Store, Digital, Market) → Fulfill (Pick-Pack-Ship) → Serve (Customer Service) → Grow (Loyalty & CLV) → Measure (P&L & Value)

**Cross-Cutting Enterprise Capabilities** (ใช้ร่วมกันทั้ง Corporate | Stores | Digital | Supply Chain)
Customer Experience (CX) · Product & Category Mgmt · Master Data & Data Quality · Analytics & Decision Intelligence · AI & Automation · Integration & APIs · Security & Privacy · Governance & Controls

**Technology & Data Architecture (Enabling Capabilities)** (ตัวอักษรเล็ก บางคำ (อนุมาน))
| กลุ่ม | ตัวอย่างในภาพ |
|---|---|
| Process Engineering | BPMN, Process Mining, Workflow Orchestration, Process Governance |
| Enterprise Applications | SAP, Oracle, Microsoft Dynamics, Salesforce, Manhattan, Blue Yonder |
| Integration | MuleSoft, Boomi, Kafka, APIs, EDI, Event Streaming |
| Data Engineering | Databricks, Snowflake, Data Lakes, Lakehouse, MDM, Data Quality |
| Cloud Infrastructure | AWS, Azure, GCP, Kubernetes, Edge, Scalable & Resilient |
| AI & Analytics | ML, Forecasting, Optimization, Computer Vision, Decision Intelligence |
| Quality Engineering | Test Automation, Performance & Integration, Chaos Engineering |
| Delivery Engineering | Budgeting, Reconciliation, Audit Evidence, Benefit Realization (อนุมาน) |

#### ⑧ KPI Dashboard — Current vs Target
| KPI | Current | Target | Δ (Impact) |
|---|---|---|---|
| Annual Revenue | $480M | $538M | +12.1% |
| Gross Margin | 32.0% | 35.5% | +3.5 pp |
| EBITDA | $13.6M | $47.3M | +33.7M |
| EBITDA Margin | 2.8% | 8.8% | +6.0 pp |
| Inventory Days | 76 | 60 | −16 days |
| Cost-to-Serve % | 12.0% | 9.8% | −2.2 pp |
| Customer CLV | $720 | $860 | +19.4% |
| Repeat Purchase Rate | 38% | 44% | +6 pp |
| Order Fulfillment Cycle | 3.2 days | 1.8 days | −44% |
| On-Time In-Full (OTIF) | 92.0% | 97.0% | +5.0 pp |

#### ⑨ Implementation Roadmap (12–18 Months)
ระยะเวลาของแต่ละ phase เป็นตัวอักษรเล็ก อ่านได้ไม่ชัด (อนุมาน)
| Phase | งาน |
|---|---|
| Phase 1 Discover (~0–6 สัปดาห์) | Business & P&L baseline · Capability assessment · Value pool map |
| Phase 2 Design (~6–12 สัปดาห์) | Target operating model · Process & data design · Business case & ROI |
| Phase 3 Build (~3–9 เดือน) | Configure & integrate (ERP, POS, WMS, CRM) · Build data & AI models · Pilot stores/channels · Test & assurance |
| Phase 4 Scale (~9–15 เดือน) | Rollout to stores, DCs and channels · Change management · Training & adoption · Performance tracking |
| Phase 5 Realize (~12–18 เดือน) | Stabilize operations · Measure & validate benefits · Continuous improvement |

#### ⑩ Business Value Realization — Expected Impact (Illustrative)
+12.1% Revenue ($480M → $538M) · +$33.7M EBITDA ($13.6M → $47.3M) · +3.5 pp Gross Margin (32.0% → 35.5%) · −16 Days Inventory (76 → 60) · −2.2 pp Cost-to-Serve (12.0% → 9.8%) · +19.4% Customer CLV ($720 → $860)

#### กล่องปิดท้าย
- หัวข้อ: Let's Discuss a Practical Retail Transformation Program
- เนื้อหา: ชวนประเมินความพร้อมของ capability หาแหล่งคุณค่า และสร้าง roadmap ปรับปรุงกำไรที่วัดผลได้ (เรียบเรียง)

### โครงสร้างภาพ
- **ประเภทโครง:** เล่าเป็นเรื่องตั้งแต่ปัญหาถึงผลลัพธ์ (problem → solution → value) ผสมกับแผนผังเป็นชั้น (architecture layers) และ dashboard
- **ความสัมพันธ์ระหว่างส่วน:**
  - **แถวบน ①→②→③→④ เป็นเรื่องเดียวกัน:** สถานการณ์ → ผลกระทบ → สาเหตุ → ผลลัพธ์ที่ตั้งเป้า
  - **⑤ เป็นการขายบริการ** ที่ตอบสาเหตุใน ③ ทีละข้อ
  - **⑥ (12 ชั้น) คือวิธีทำ** จากปัญหาไปถึงคุณค่า ชั้น 1–3 ตรงกับ ①–③ ส่วนชั้น 11 ตรงกับ ⑧
  - **⑦ คือแผนที่ capability** ที่เป็นแกนกลางของภาพ แบ่งเป็น 4 ชั้นซ้อนกันจากบนลงล่าง: 4 โดเมน → value chain → cross-cutting → technology & data ยิ่งลงล่างยิ่งเป็นของกลางที่ทุกโดเมนใช้ร่วมกัน
  - **⑧ กับ ⑩ ใช้ตัวเลขชุดเดียวกับ ④** คือผลลัพธ์ที่ตั้งเป้าไว้ ส่วน ⑨ คือเส้นเวลาที่จะไปถึงตรงนั้น
- **ลำดับการอ่าน:** แถวบนซ้ายไปขวา (เรื่องธุรกิจ) → กลาง (วิธีและแผนที่ capability) → ขวา (KPI) → ล่าง (เวลาและผลลัพธ์) → กล่องเชิญคุย
- **ข้อความสำคัญอยู่ที่:** ชื่อภาพ "จากปัญหาธุรกิจสู่ผลกำไรที่วัดได้" และแถบ ⑩ ซึ่งระบุว่าเป็น **Illustrative**

**สิ่งที่ภาพเพิ่มจากข้อความ:** ภาพมีตัวเลขสมมติครบชุดทั้งก่อนและหลัง, 12 ชั้นของการลงมือ, แผน 5 phase และรายชื่อเครื่องมือจริง (SAP, Manhattan, Blue Yonder, Kafka, Databricks ฯลฯ) ซึ่งโพสต์ไม่ได้ลงรายละเอียด

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| ตัวเลขทั้งหมดเป็นตัวอย่าง ไม่ใช่ผลลูกค้าจริง | ✅ ยืนยัน: ผู้เขียนเขียน disclaimer ไว้ท้ายโพสต์ และภาพ ⑩ ระบุว่า Illustrative | ต้นฉบับ — โพสต์ที่ได้รับ |
| ตัวเลขเป้าหมายสอดคล้องกันเอง (+12.1%, EBITDA margin 8.8%, CLV +19.4%, fulfillment −44%) | ✅ ยืนยันด้วยการคำนวณ: 538/480 = +12.1%, 47.3/538 = 8.8%, 860/720 = +19.4%, 1.8/3.2 = −44% | คำนวณเอง |
| EBITDA loss −$12.5M (YoY) | ❌ ขัดกับตัวเลขในภาพเอง: ถ้ารายได้ปีก่อน ≈ $452M (โต 6.2%) และ margin 5.4% → EBITDA ปีก่อน ≈ $24.4M ปีนี้ $13.4–13.6M จึงลดลง **≈ $11M** ไม่ใช่ $12.5M | คำนวณเอง |
| เป้า EBITDA margin 8.8% อยู่ในช่วงที่ค้าปลีกทำได้ | ✅ ยืนยันว่าอยู่ในช่วงอุตสาหกรรม: EBITDA margin ค้าปลีกรวม ~8% (Q3 2025) และค้าปลีกอาหาร ~6–7% แต่การขยับจาก 2.8% เป็น 8.8% ใน 12–18 เดือนเป็นเป้าที่สูงมาก (ความเห็น) | ข้อมูลตลาด — [CSIMarket](https://csimarket.com/Industry/industry_Profitability_Ratios.php?s=1300.), สินเชื่อ/ประกัน — [Coface](https://www.coface.com/news-economy-and-insights/business-risk-dashboard/sector-risk-files/retail) |
| ผู้เขียนคือ Chalapathi Reddy DS ซึ่งเสนอบริการที่ปรึกษาด้านนี้ | ⚠️ ยังไม่ได้ตรวจ: ระบุจากลายเซ็นในโพสต์ | ต้นฉบับ — โพสต์ที่ได้รับ |

### แหล่งอ้างอิง
- [CSIMarket](https://csimarket.com/Industry/industry_Profitability_Ratios.php?s=1300.)
- [Coface](https://www.coface.com/news-economy-and-insights/business-risk-dashboard/sector-risk-files/retail)
