---
title: Business Capability & Value Stream Architecture — modernize จาก capability ไม่ใช่จากแอป
source: Business Capability & Value Stream Architecture (infographic #2 + LinkedIn post) — ผู้เขียนไม่ระบุในภาพ (ซีรีส์เดียวกับ modernization blueprint) — ไม่มีลิงก์
source_date: unknown
captured: 2026-11-13
type: infographic
tags: [#enterprise-architecture, #business-architecture, #capability-map, #value-stream, #modernization]
related: [[2026-11-13-strategy-to-capability-map]], [[2026-11-13-enterprise-app-modernization-blueprint]], [[2026-11-13-application-portfolio-assessment-7r]], [[2026-11-13-target-enterprise-architecture-layers]], [[2026-11-11-retail-business-capability-architecture-pl]], [[2026-11-11-eea-part20-capability-maturity-coherence]], [[2026-11-13-cio-10-questions-before-transformation]], [[2026-11-13-app-modernization-executive-operating-model]], [[2026-11-16-value-stream-mapping-thai-organizations]], [[2026-11-17-ea-investments-to-ebitda]], [[2026-11-17-ea-operating-model-transformation]], [[2026-11-18-bpmn-2-cheat-sheet-for-ba]], [[2026-11-19-value-stream-in-enterprise-architecture]], [[2026-11-19-capability-centric-enterprise]], [[2026-11-20-capability-based-initiative-roadmap]], [[2026-12-04-capability-based-budgeting]], [[2026-12-13-bizbok-vs-togaf-for-business-analyst]], [[2026-12-16-21-end-to-end-business-processes]]
---

# Business Capability & Value Stream Architecture — modernize จาก capability ไม่ใช่จากแอป

**Infographic:** [capability-value-stream-infographic.html](../assets/capability-value-stream-infographic.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

**Replica:** [capability-value-stream-replica.html](../assets/capability-value-stream-replica.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

<!-- ═══ ชั้น 1: สรุปหน้าเดียว (~40 บรรทัด) ═══ -->
## สรุปหน้าเดียว

**แก่นในประโยคเดียว:** ก่อนประเมินแอปหรือ cloud ให้หาว่า capability ไหนสร้างความได้เปรียบและคุณค่าให้ลูกค้า แล้วค่อย modernize เทคโนโลยีเพื่อเสริม capability นั้น — วัดความสำเร็จด้วยผลธุรกิจ ไม่ใช่จำนวนแอปที่ย้าย

**ภาพเปรียบ:** เหมือนร้านอาหารที่จะปรับปรุง: เริ่มจากถามว่าลูกค้ามาเพราะอะไร (รสชาติ ความเร็ว บริการ) แล้วดูเส้นทางลูกค้าตั้งแต่จองโต๊ะจนจ่ายเงิน ค่อยตัดสินว่าจะซื้อเตาใหม่หรือเปลี่ยนระบบสั่งอาหาร ไม่ใช่เปลี่ยนอุปกรณ์ทุกชิ้นเพราะเก่า (อนุมาน)

**จำ 3 ข้อ**
1. **ลำดับ: กลยุทธ์ → capability → value stream → process → แอป → KPI** — แอปอยู่เกือบท้าย
2. **สองมุมคู่กัน** — capability = "ทำอะไรได้" (นิ่ง) · value stream / customer journey = "ส่งคุณค่ายังไง" (เส้นทาง) · โยงกันแบบหลายต่อหลาย
3. **heat map ความสำคัญ × maturity บอกว่าลงทุนตรงไหน** — แต่ maturity 5 ระดับในภาพ **ไม่ตรงกับ CMMI**

**คำช่วยจำ:** "กลยุทธ์นำ · สองมุม · ร้อนตรงไหนลงตรงนั้น"

**ภาพรวมเป็นขั้นตอน:** strategic context (vision, mission, objectives) → customer journey + หลักประสบการณ์ → capability L1 (10) → L2 → L3 → value stream 7 เส้น → process / operating model / business rules / information flow → KPI 5 กลุ่ม → value realization

**Think on Your Feet (60–90 วินาที)** — โครง: PREP
> **Point:** modernization ต้องเริ่มที่ capability ไม่ใช่แอป **Reason:** ถ้าเริ่มจากแอป เราจะย้ายของเก่าไปที่ใหม่โดยไม่รู้ว่าช่วยธุรกิจตรงไหน แต่ถ้าเริ่มจาก capability เราจะรู้ว่าความสามารถไหนสร้างความได้เปรียบ แล้วลงเงินกับแอปที่เสริมความสามารถนั้น **Example:** บริษัทที่อยากให้ลูกค้าพอใจขึ้น ดู customer journey แล้วพบว่าติดที่ขั้น "ซื้อ" เพราะคำสั่งซื้อผิดบ่อย capability ที่ต้องแก้คือ order management ไม่ใช่การย้ายเว็บขึ้น cloud **Point:** วัด modernization ด้วย capability ที่ดีขึ้น ไม่ใช่จำนวนแอปที่ย้าย — capability ไหนของคุณที่ทำให้ลูกค้าเลือกคุณ?

**ทำพรุ่งนี้ได้เลย:** วาด customer journey 8 ขั้น (discover → advocate) ของลูกค้ากลุ่มหลัก แล้วใส่ว่าแต่ละขั้นพึ่ง capability ไหน และขั้นไหนที่ลูกค้าบ่นบ่อยที่สุด

**⚠️ ข้อควรระวัง:** maturity ในภาพ (Initial → Developing → Defined → Managed → Optimized) **ไม่ใช่ CMMI** (Initial → Managed → Defined → Quantitatively Managed → Optimizing) อย่าอ้างว่าเป็นมาตรฐาน · value stream 7 เส้นในภาพนี้ **ไม่ตรงกับ** 7 เส้นในภาพ #4 ของซีรีส์เดียวกัน · ตัวเลขผลลัพธ์ไม่มีแหล่ง

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## คำถามที่เรื่องนี้ตอบ และทำไมสำคัญตอนนี้
- modernization ควรเริ่มจากตรงไหน
- capability, value stream, customer journey, process, แอป และ KPI โยงกันอย่างไร

**ทำไมตอนนี้:** หลายองค์กรเริ่ม modernize จากการประเมินระบบเก่าและ cloud readiness ([[2026-11-13-application-portfolio-assessment-7r]]) ภาพนี้ (#2 ในซีรีส์) บอกว่าต้องมีขั้นก่อนหน้า — โดเมน 1 ของ blueprint ([[2026-11-13-enterprise-app-modernization-blueprint]]) · วิธีทำทีละขั้นอยู่ใน [[2026-11-13-strategy-to-capability-map]]

## ต้นฉบับพูดว่า vs ตีความ
| ต้นฉบับพูดว่า | เราตีความว่า |
|---|---|
| modernization เริ่มที่ business capability ไม่ใช่แอป (เรียบเรียง) | ลำดับเอกสาร: capability map ก่อน portfolio assessment ก่อน target architecture |
| องค์กรนำหา capability ที่สร้างความได้เปรียบ คุณค่าลูกค้า และการเติบโตก่อน แล้ว modernize เทคโนโลยีเพื่อเสริม (เรียบเรียง) | แยก capability จุดแข่ง (ลงทุนให้ต่าง) กับงานพื้นฐาน (ทำตามมาตรฐาน) |
| เชื่อม strategy → customer journey → value stream → process → แอป → ข้อมูล AI platform governance | ภาพนี้คือชั้นบนสองชั้นของ target architecture ([[2026-11-13-target-enterprise-architecture-layers]]) ขยายเต็มหน้า |
| ไม่ควรวัดด้วยจำนวนแอปที่ย้าย ควรวัดด้วย capability ที่ดีขึ้น (เรียบเรียง) | KPI ต่อ capability ต้องกำหนดก่อนเริ่มโครงการ พร้อม baseline |

## หลักการสำคัญ
1. **กลยุทธ์นำ** — vision, objectives, business model ต้องชัดก่อน ไม่งั้นไม่มีเกณฑ์เลือก capability
2. **มองจากลูกค้าด้วย** — customer journey บอกว่าลูกค้ารู้สึกตรงไหน capability map บอกว่าองค์กรต้องทำอะไรได้
3. **capability นิ่ง process เปลี่ยน** — แยกกันเพื่อให้แผนลงทุนไม่พังเมื่อปรับองค์กร
4. **value stream ผ่านหลาย capability** — ใช้หาว่า capability ไหนเป็นคอขวดของผลลัพธ์
5. **ประเมินสองแกน** — ความสำคัญ (impact) × maturity → ลงทุนที่สำคัญมากแต่ maturity ต่ำ
6. **วัดด้วย KPI ห้ากลุ่ม** — การเงิน ลูกค้า process คน นวัตกรรม

## เฟรมเวิร์ก

### โครงของภาพ (บนลงล่าง)
```
Strategic context (vision · mission · objectives · business model · market position · values)
   + Customer journey (discover → evaluate → onboard → purchase → use → support → retain → advocate)
   + Business outcomes (รายได้ NPS ส่วนแบ่ง cost-to-serve ประสิทธิภาพ productivity นวัตกรรม compliance)
        ↓
Business capability framework: L1 (10 กลุ่ม) → L2 (sub-capabilities) → L3 (detailed)
   + capability heat map (impact × maturity) + maturity model 1–5
        ↓
Value streams (end-to-end) 7 เส้น
        ↓
Process layers · operating model · business rules · information flows · KPI 5 กลุ่ม → Value realization
```

### Capability L1 10 กลุ่มในภาพ เทียบกับการจัดของเรา
| ภาพ (L1) | ใน [[2026-11-13-strategy-to-capability-map]] |
|---|---|
| Customer management | บริหารลูกค้า |
| Product & service management | พัฒนาสินค้าและบริการ |
| Marketing & sales | การตลาดและการขาย |
| Order & customer fulfillment | กระจายสินค้าและส่งมอบ (+ order ในการขาย) |
| Operations & service delivery | ผลิตหรือให้บริการ |
| Supply chain management | วางแผนและซัพพลายเชน + จัดหาและจัดซื้อ |
| Financial management | การเงินและบัญชี |
| People & workforce management | บุคลากร |
| Technology management | เทคโนโลยีและความปลอดภัย + ข้อมูลและ AI |
| Enterprise management | กลยุทธ์และการกำกับ + ความเสี่ยงและกฎระเบียบ |
→ ใกล้กันมาก ต่างกันที่ภาพรวม "ข้อมูลและ AI" ไว้ใต้ technology management ส่วนเราแยกออกมาเพราะเป็นจุดที่องค์กรขนาดกลางมักขาด (ความเห็น)

### Maturity model: ภาพ vs CMMI
| ระดับ | ภาพ | CMMI (staged) |
|---|---|---|
| 1 | Initial — ad-hoc ไม่มีเอกสาร | Initial |
| 2 | Developing — ทำซ้ำได้ process พื้นฐาน | Managed |
| 3 | Defined — มาตรฐาน มีเอกสาร | Defined |
| 4 | Managed — วัดผลและควบคุม | Quantitatively Managed |
| 5 | Optimized — ปรับปรุงต่อเนื่อง นวัตกรรม | Optimizing |
→ แนวคิดใกล้กัน แต่ชื่อระดับ 2 และ 4 ต่างกัน ถ้าใช้ในองค์กรให้บอกว่าเป็นสเกลของเราเอง

### Value stream: ภาพ #2 vs ภาพ #4 (ซีรีส์เดียวกัน)
| ภาพ #2 (ภาพนี้) | ภาพ #4 (target architecture) |
|---|---|
| Lead to Cash | Lead to Cash |
| Serve to Satisfy | Request to Service |
| Source to Pay | Source to Pay |
| Plan to Produce / Deliver | Order to Fulfill |
| Recruit to Retire | Hire to Retire |
| Record to Report | Record to Report |
| Idea to Innovation | Idea to Market |
→ ชื่อไม่คงที่แม้ในผู้เขียนเดียวกัน — ในองค์กรควรมีรายชื่อ value stream ชุดเดียวที่ตกลงกัน

### KPI 5 กลุ่ม (จากภาพ)
| การเงิน | ลูกค้า | Process | คน | นวัตกรรม |
|---|---|---|---|---|
| revenue growth · EBITDA margin · cost to serve · cash conversion | NPS · customer retention · customer effort score · share of wallet | cycle time · first time right · SLA achievement · process cost | engagement · productivity · turnover · training hours | new revenue % · time to market · idea conversion · pipeline health |

## วิเคราะห์ 5 มุม
### Business
- งบ modernization ถูกจัดตาม capability ที่สร้างความได้เปรียบ
- customer journey ทำให้เห็นผลกระทบต่อลูกค้าเป็นรูปธรรม
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: business case ทุกโครงการชี้ capability และ KPI ที่จะดีขึ้น

### Process
- process แบ่งเป็น strategic / core / supporting ช่วยแยกงานที่สร้างคุณค่าให้ลูกค้าโดยตรง
- business rules (policy-driven, consistent, compliant, automated) เป็นสิ่งที่ AI และ workflow ใช้ได้
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: value stream มีเจ้าของและวัด cycle time ข้ามฝ่าย

### People
- operating model: customer-centric, cross-functional, empowered teams, clear roles & accountability
- capability owner ข้ามฝ่ายได้
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: ทีมจัดตาม value stream แทนตามแผนก (เมื่อเหมาะสม)

### Technology
- แอปถูกโยงกับ capability L2/L3 → เห็นแอปซ้ำซ้อนที่รองรับ capability เดียวกัน
- information flows: data-driven decisions, trusted data, real-time, master data alignment
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: portfolio assessment ใช้คะแนน "business" จาก capability map

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Customer journey | ลำดับขั้นที่ลูกค้าผ่านตั้งแต่รู้จักจนแนะนำต่อ มองจากมุมลูกค้า | เส้นทางลูกค้าร้านกาแฟ: เห็นร้าน → สั่ง → รอ → ดื่ม → กลับมาอีก | หาจุดที่ลูกค้าเจ็บและผลต่อรายได้ | discover → evaluate → onboard → purchase → use → support → retain → advocate | วาดจากมุมองค์กร ไม่ได้ถามลูกค้าจริง |
| Capability maturity model | สเกลวัดความพร้อมของ capability หรือ process เป็นระดับ เช่น CMMI 5 ระดับ | ระดับสายคาดเทควันโด ต้องผ่านทีละขั้น | ตั้งเป้า maturity ต่อ capability ที่สำคัญ | CMMI: Initial → Managed → Defined → Quantitatively Managed → Optimizing | ใช้สเกลของตัวเองแต่เรียกว่ามาตรฐาน / ตั้งเป้าระดับ 5 ทุกตัว |
| Strategic / Core / Supporting processes | strategic = กำหนดทิศทาง; core = ส่งคุณค่าให้ลูกค้าโดยตรง; supporting = ทำให้สองอย่างแรกทำงานได้ | ร้านอาหาร: วางเมนู (strategic) · ทำอาหารเสิร์ฟ (core) · บัญชีและจัดซื้อ (supporting) | ลงทุนให้ต่างที่ core ทำตามมาตรฐานที่ supporting | การขาย = core, เงินเดือน = supporting | จัดทุกอย่างเป็น core เพราะทุกฝ่ายอยากสำคัญ |
| Cross-mapping (value stream × capability) | ตารางโยงว่าแต่ละขั้นของ value stream ใช้ capability ไหน (หลายต่อหลาย) | ตารางว่าแต่ละขั้นทำอาหารใช้อุปกรณ์อะไรบ้าง | หา capability ที่เป็นคอขวดของหลายเส้นทาง | ขั้น "จัดส่ง" ใช้ order mgmt + inventory + logistics | วาดเป็นชั้นซ้อนแล้วคิดว่าเป็นหนึ่งต่อหนึ่ง |

ศัพท์ที่มีแล้ว: [[glossary#Business capability]] · [[glossary#Business capability architecture]] · [[glossary#Capability heatmap]] · [[glossary#Value stream]] · [[glossary#Process mining / BPMN]] · [[glossary#Leading vs lagging KPI]] · [[glossary#Value realization]]

## ต้องใช้ AI ร่วมด้วยไหม
**คำตอบสั้น:** ช่วยร่างและวิเคราะห์ได้ การเลือก capability จุดแข่งเป็นของผู้บริหาร (ความเห็น)
| งาน | AI ช่วยได้ | คนต้องทำ |
|---|---|---|
| ร่าง capability map L1–L3 ตามอุตสาหกรรม | ✓ | ตัดและตั้งชื่อตามองค์กร |
| วิเคราะห์ข้อร้องเรียนลูกค้าเพื่อหาจุดเจ็บใน journey | ✓ | ยืนยันกับลูกค้าจริง |
| ทำ cross-mapping value stream × capability | ✓ ร่าง | เจ้าของ value stream ยืนยัน |
| ให้คะแนน maturity | ✓ รวบรวมหลักฐาน | ตกลงคะแนน |

**สัญญาณว่าใช้ผิดทาง:** ให้ AI สร้าง map 3 ระดับ 200 กล่องแล้วไม่มีใครใช้

## มุมวิพากษ์
- **ซ้ำกับสิ่งที่มีแล้ว:** แนวคิดตรงกับ BIZBOK/TOGAF และ [[2026-11-13-strategy-to-capability-map]] — คุณค่าของภาพคือรวมทุกชิ้นในหน้าเดียว ไม่ใช่ความคิดใหม่
- **maturity ไม่ใช่ CMMI:** ระดับ 2 "Developing" และ 4 "Managed" ต่างจาก CMMI
- **value stream ไม่คงที่ในซีรีส์:** ภาพ #2 กับ #4 ใช้ชื่อต่างกัน 4 จาก 7 เส้น
- **value stream แบบ "X to Y":** ภาพใช้ชื่อแบบ end-to-end process (Lead to Cash) ขณะที่ BIZBOK เน้นตั้งชื่อตามคุณค่าที่ stakeholder ได้รับและแบ่งเป็น stage ที่โยงกับ capability — ทั้งสองแบบใช้ได้ แต่ต่างกัน (ความเห็น, ตามแหล่งรอง)
- **ภาพเป็นชั้นซ้อน แต่ความจริงเป็นตาราง:** value stream กับ capability โยงกันหลายต่อหลาย ต้องมี cross-mapping ซึ่งภาพไม่ได้แสดง
- **ตัวเลขไม่มีแหล่ง:** รายได้ +10–20%, NPS +20–40 จุด, cost-to-serve −15–30%, O2C เร็วขึ้น 20–35%, นวัตกรรม 2–3x

## นำไปใช้
### จากหลักการสู่การปฏิบัติ
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง | ตัวชี้วัด (baseline) |
|---|---|---|---|
| วาด customer journey ของลูกค้ากลุ่มหลัก | ผอ. การตลาด/ลูกค้า | วาดจากมุมองค์กร · ไม่ทำ = ไม่รู้ว่าลูกค้าเจ็บตรงไหน | NPS / customer effort ต่อขั้น (ต้องวัด baseline ก่อน) |
| ตกลงรายชื่อ value stream ชุดเดียว | EA + ผู้บริหาร | ทุกฝ่ายตั้งชื่อเอง | — |
| ทำ cross-mapping value stream × capability | EA + เจ้าของ value stream | ละเอียดเกิน | capability ที่เป็นคอขวด ≥ 2 เส้น |
| เลือกสเกล maturity (CMMI หรือของเราเอง) และเขียนนิยาม | EA | อ้างผิดว่าเป็นมาตรฐาน | — |
| ผูก KPI 5 กลุ่มกับ capability ที่เลือก | CFO + เจ้าของ capability | KPI เยอะเกิน | 1–2 KPI ต่อ capability |

**ตัวอย่างในบริบทของเรา (ตัวอย่างประกอบ):** สยามฟู้ดส์ ([[2026-11-13-strategy-to-capability-map]]) วาด journey ลูกค้าร้านค้าส่ง: ขั้น "purchase" และ "support" ถูกบ่นมากสุดเพราะสั่งของแล้วไม่ครบ → cross-mapping ชี้ว่า value stream Lead to Cash และ Order to Fulfill ติดที่ capability พยากรณ์และข้อมูลหลักสินค้า → ลงทุนตรงนั้นก่อนย้ายเว็บสั่งซื้อขึ้น cloud (ตัวอย่างประกอบ)

**คำถามสำหรับที่ประชุม**
1. capability ไหนที่ทำให้ลูกค้าเลือกเรา
2. ขั้นไหนใน customer journey ที่ลูกค้าบ่นบ่อยที่สุด และพึ่ง capability ไหน
3. เรามีรายชื่อ value stream ที่ทุกฝ่ายใช้ร่วมกันหรือยัง
4. โครงการ modernization ที่กำลังทำ ชี้ไปที่ capability และ KPI ไหน

## เล่าต่อ
**ปรับตามคนฟัง**
- คนที่รัก: ก่อนรีโนเวตร้าน ถามก่อนว่าลูกค้ามาเพราะอะไร แล้วปรับสิ่งนั้น ไม่ใช่เปลี่ยนทุกอย่างที่เก่า
- ทีม: ทุกโครงการต้องบอกว่าเสริม capability ไหน และ KPI ไหนจะดีขึ้น
- ผู้บริหาร: วัด modernization ด้วย capability ที่ดีขึ้นและผลต่อลูกค้า ไม่ใช่จำนวนแอปที่ย้าย

**คำถามที่คนฟังอาจถาม + แนวตอบ**
- ถาม (เข้าใจ): customer journey กับ value stream ต่างกันยังไง → ตอบ: journey มองจากลูกค้า (เขารู้สึกยังไงแต่ละขั้น) value stream มองจากองค์กร (ส่งคุณค่าผ่านขั้นไหนบ้าง) ใช้คู่กัน
- ถาม (ท้าทาย): ทำ capability map แล้ว ต้องมี value stream อีกทำไม → ตอบ: capability บอกว่าทำอะไรได้ แต่ไม่บอกว่าตัวไหนเป็นคอขวดของผลลัพธ์ value stream ทำให้เห็นลำดับและจุดติด
- ถาม (ท้าทาย): maturity ในภาพใช้แทน CMMI ได้ไหม → ตอบ: ใช้ได้ถ้าบอกว่าเป็นสเกลขององค์กรเอง แต่ไม่ใช่ CMMI (ระดับ 2 และ 4 ต่างกัน)
- ถาม (เริ่มยังไง): → ตอบ: เริ่มจาก customer journey เดียว + capability L1 ทั้งองค์กร แล้วแตก L2 เฉพาะส่วนที่ journey ติด (ทำตาม 8 ขั้นใน [[2026-11-13-strategy-to-capability-map]])

## ทบทวนความจำ
ทบทวนวันที่ 1, 3, 7, 30 — ปิดคำตอบแล้วลองตอบเอง (คำถามชุดนี้ถูกคัดลอกไปที่ review.md ด้วย)
1. ถาม: ลำดับในภาพจากกลยุทธ์ถึง KPI → ตอบ: กลยุทธ์ → capability → value stream → process → แอป → KPI
2. ถาม: customer journey 8 ขั้นในภาพ → ตอบ: discover → evaluate → onboard → purchase → use → support → retain → advocate
3. ถาม: CMMI 5 ระดับคืออะไร → ตอบ: Initial → Managed → Defined → Quantitatively Managed → Optimizing
4. ถาม: maturity ในภาพต่างจาก CMMI ตรงไหน → ตอบ: ระดับ 2 "Developing" (CMMI = Managed) และระดับ 4 "Managed" (CMMI = Quantitatively Managed)
5. ถาม: value stream กับ capability โยงกันแบบไหน → ตอบ: หลายต่อหลาย ต้องทำ cross-mapping

## เชื่อมโยง
- [[2026-12-01-strategy-to-pilots-capabilities-value-streams]] — 6 ขั้นใช้ capability และ value stream จากกลยุทธ์ถึง pilot
- [[2026-11-13-strategy-to-capability-map]] — วิธีทำทีละ 8 ขั้นของสิ่งที่ภาพนี้แสดงในหน้าเดียว
- [[2026-11-13-enterprise-app-modernization-blueprint]] — ภาพนี้ขยายโดเมน 1 (capabilities & value streams); แก้ ⚠️ เรื่อง maturity ในโน้ตนั้นด้วย CMMI ที่ตรวจในรอบนี้
- [[2026-11-13-application-portfolio-assessment-7r]] — ภาพถัดไปในซีรีส์ (#3); คะแนนมิติ business มาจาก capability map
- [[2026-11-13-target-enterprise-architecture-layers]] — ภาพนี้คือชั้น capability + value stream ของ target (#4) ขยายเต็มหน้า และชื่อ value stream ไม่ตรงกัน
- [[2026-11-11-retail-business-capability-architecture-pl]] — capability map ค้าปลีกที่ผูกกับ P&L
- [[2026-11-11-eea-part20-capability-maturity-coherence]] — maturity ราย capability และฐานกลาง
- [[2026-11-13-cio-10-questions-before-transformation]] — คำถามข้อ 1 "ปรับ capability อะไร"
- **[[2026-11-13-app-modernization-executive-operating-model]]:** ภาพก่อนหน้า (#1): operating model และคำถาม "สร้างมูลค่าไปเท่าไร"
- [[2026-11-16-value-stream-mapping-thai-organizations]] — lean VSM ที่จับเวลา flow จริง คือชั้นถัดลงมาจาก value stream ในสาย EA
- [[2026-11-17-ea-investments-to-ebitda]] — ตัวเลข business outcomes ในภาพนี้ (+10–20% รายได้, NPS +20–40) ต้องผ่านโซ่คุณค่าห้าข้อและให้ Finance ยืนยันก่อนใช้
- [[2026-11-17-ea-operating-model-transformation]] — capability และ value stream เป็นสองช่องแรกของ operating model
- [[2026-11-18-bpmn-2-cheat-sheet-for-ba]] — BPMN อยู่ชั้น business process ใต้ capability และ value stream
- [[2026-11-19-value-stream-in-enterprise-architecture]] — capability และ value stream ในหน้าเดียว พร้อม maturity
- [[2026-11-19-capability-centric-enterprise]] — capability คู่กับ value stream และ maturity
- [[2026-11-20-capability-based-initiative-roadmap]] — capability คู่กับ value stream และ maturity
- [[2026-12-04-capability-based-budgeting]] — capability คู่กับ value stream
- [[2026-12-13-bizbok-vs-togaf-for-business-analyst]] — capability และ value stream ที่เป็นแกนของ BIZBOK
- [[2026-12-16-21-end-to-end-business-processes]] — heat map ของ capability ใช้คู่กับคะแนน 5 มิติของกระบวนการ

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->
## ภาคผนวก
### ข้อความจากภาพ
**แหล่งภาพ:** infographic แนวนอน หมายเลข "2" มุมซ้ายบน พื้นครีม แถบหัวน้ำเงินเข้ม L1 capability เป็นแถบสีหลากสี ไม่มีชื่อผู้เขียน (ความละเอียดต่ำ ตัวเล็กบางส่วนอ่านไม่ชัด)

**หัวเรื่อง:** BUSINESS CAPABILITY & VALUE STREAM ARCHITECTURE
**หัวรอง:** From Strategy to Capabilities. From Capabilities to Value. From Value to Business Outcomes.

#### Strategic context
Vision (our long-term aspiration) · Mission (why we exist) · Strategic Objectives (what we will achieve) · Business Model (how we create, deliver and capture value) · Market Position (where we compete) · Core Values (what we stand for)

#### Customer journeys (examples)
Discover (find needs & explore) → Evaluate (compare & assess) → Onboard (register & setup) → Purchase (buy & transact) → Use/Consume (use products or services) → Support (get help & resolve) → Retain/Grow (stay loyal & grow value) → Advocate (recommend & refer)
Customer experience principles: Simple · Seamless · Personalized · Consistent · Proactive · Reliable · Trustworthy

#### Business outcomes (examples)
Revenue Growth ↑10–20% · Customer Satisfaction (NPS) ↑20–40 pts · Market Share ↑5–15% · Cost to Serve ↓15–30% · Operational Efficiency ↑20–40% · Employee Productivity ↑20–40% · Innovation Rate ↑2–3x · Compliance & Risk: Improve & Sustain

#### Business capability framework
- **Level 1 (10 capability areas):** 1 Customer Management · 2 Product & Service Management · 3 Marketing & Sales · 4 Order & Customer Fulfillment · 5 Operations & Service Delivery · 6 Supply Chain Management · 7 Financial Management · 8 People & Workforce Management · 9 Technology Management · 10 Enterprise Management
- **Level 2 (example sub-capabilities):** customer insight, segmentation, lifecycle management, loyalty & retention, customer support · product strategy, portfolio, pricing management, product development, service management · market strategy, campaign management, lead management, sales management, channel management · order management, credit management, pricing & discounting, returns management, customer delivery management · service design, service delivery, quality management, asset management, continuous improvement · demand planning, procurement, inventory management, logistics management, supplier management · financial planning, accounting & reporting, revenue management, treasury management, tax management · workforce planning, talent acquisition, learning & development, performance management, compensation & benefits · application management, data management, infrastructure management, IT service management, cybersecurity · strategy management, governance & risk management, compliance management, performance management, enterprise architecture
- **Level 3 (example detailed capabilities):** customer 360, onboarding, profiling, feedback management, complaint handling · product research, roadmap, packaging management, launch, service catalog · market research, campaign execution, lead qualification, opportunity management, sales forecasting · order capture, orchestration, invoice management, returns processing, delivery tracking · capacity planning, resource scheduling, service monitoring, SLA management, process optimization · forecasting, purchase management, warehouse management, transportation management, supplier performance · budgeting, general ledger, accounts payable, accounts receivable, financial close · succession planning, learning programs, performance review, rewards & recognition, workforce analytics · application delivery, data governance, cloud management, network management, identity management · enterprise planning, policy management, risk assessment, audit management, business continuity

#### Capability heat map (by maturity & impact)
ตาราง 4×4 สีแดง–เหลือง–เขียว · แกนตั้ง Impact (Low–Med–High) · แกนนอน Maturity (Low–Med–High)

#### Capability maturity model
1 Initial (ad-hoc, undocumented, reactive) · 2 Developing (repeatable, basic process) · 3 Defined (standardized, documented) · 4 Managed (measured, controlled) · 5 Optimized (continuous improvement, innovative)

#### Value streams (end-to-end)
- Lead to Cash — convert leads to revenue · order accuracy > 98% · revenue growth · cash collection efficiency
- Serve to Satisfy — deliver & support customers · NPS improvement · first contact resolution · customer retention
- Source to Pay — procure goods & services · spend under management · supplier performance · cost savings
- Plan to Produce/Deliver — plan & deliver products/services · plan accuracy · on-time delivery · quality performance
- Recruit to Retire — manage employee lifecycle · time to hire · employee engagement · retention rate
- Record to Report — financial close & reporting · close cycle time · report accuracy · compliance
- Idea to Innovation — innovate & commercialize · time to market · innovation pipeline · product success rate

#### Value realization
Grow Revenue · Delight Customers · Optimize Costs · Increase Agility · Manage Risk · Drive Innovation

#### Business process layers
Strategic processes (direction, governance, planning) · Core processes (deliver value to customers) · Supporting processes (enable & support the business) — วาดเป็นพีระมิด

#### Organization & operating model
Customer-centric structure · Cross-functional collaboration · Empowered teams · Agile operating model · Clear roles & accountability · Performance driven culture

#### Business rules
Policy driven · Consistent · Compliant · Transparent · Automated · Governed

#### Information flows
Data driven decisions · Trusted & accessible data · Real-time information · Integrated systems · Master data alignment

#### Key performance indicators (examples)
ดูตาราง KPI 5 กลุ่มในส่วนเฟรมเวิร์ก

**การจัดกลุ่มในภาพ**
| ตำแหน่ง | กลุ่ม | ความหมาย |
|---|---|---|
| บน | strategic context · customer journey · outcomes | ทิศทาง มุมลูกค้า และผลที่หวัง |
| กลาง | capability L1–L3 + heat map + maturity | สิ่งที่องค์กรต้องทำได้ และความพร้อม |
| กลางล่าง | value streams 7 เส้น + value realization | เส้นทางส่งคุณค่า |
| ล่าง | process, operating model, rules, information, KPI | สิ่งที่ทำให้ capability ทำงานและวัดได้ |

### โครงสร้างภาพ
- **ประเภทโครง:** ชั้นซ้อนบนลงล่าง (strategy → capability → value stream → enablers) + แผงข้างขวา
- **ความสัมพันธ์:** ทิศทางนำ capability; capability ถูกใช้โดย value stream; enablers ทำให้ทำงาน; KPI วัดผล
- **ลำดับการอ่าน:** หัวเรื่อง → strategic context → journey → outcomes → capability L1–L3 → heat map → value streams → แถวล่าง
- **ข้อความสำคัญ:** หัวรอง "From Strategy to Capabilities. From Capabilities to Value. From Value to Business Outcomes."

**สิ่งที่ภาพเพิ่มจากข้อความ:** รายการ capability 3 ระดับ, customer journey 8 ขั้น, maturity 5 ระดับ, value stream 7 เส้นพร้อม KPI, KPI 5 กลุ่ม

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| Maturity 5 ระดับในภาพ (Initial, Developing, Defined, Managed, Optimized) | ❌ ไม่ตรงกับ CMMI: Initial → Managed → Defined → Quantitatively Managed → Optimizing | [CMMI Institute — levels](https://cmmiinstitute.com/learning/Appraisals/levels) · [Wikipedia — CMMI](https://www.wikipedia.org/wiki/CMMI) |
| Value stream แบ่งเป็น stage แต่ละ stage ใช้ capability (หลายต่อหลาย) | ✅ ผ่านแหล่งรอง | [TOGAF — Value Streams](https://pubs.opengroup.org/togaf-standard/business-architecture/value-streams.html) · [Business Architecture Guild paper](https://cdn.ymaws.com/www.businessarchitectureguild.org/resource/resmgr/public_resources/bpm_paper_final_dec2019.pdf) |
| ชื่อ value stream 7 เส้นในภาพ #2 vs #4 | ⚠️ ไม่ตรงกันภายในซีรีส์ (4 จาก 7 เส้นชื่อต่าง) | เทียบภาพเอง |
| ตัวเลขผลลัพธ์ (รายได้ +10–20%, NPS +20–40, cost-to-serve −15–30%, O2C เร็วขึ้น 20–35%, ฯลฯ) | ⚠️ ไม่มีแหล่ง | — |
| Capability = สิ่งที่องค์กรทำได้ (BIZBOK) | ✅ ตรวจแล้วใน [[2026-11-13-strategy-to-capability-map]] | ผ่านแหล่งรอง |

### แหล่งอ้างอิง
- Infographic #2 + โพสต์ LinkedIn ที่ผู้ใช้ส่ง (ไม่ทราบผู้เขียน)
- CMMI Institute — maturity levels
- The Open Group — TOGAF Value Streams
- Business Architecture Guild — BPM paper (2019)
