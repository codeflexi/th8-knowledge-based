---
title: Gold layer ต้องนิยามด้วย use case ที่มันรับใช้
source: Medallion Architecture Gold Layer (infographic + post "What Exactly Makes a Data Layer Gold?") — Yassine Mahboub (Data Engineer) — LinkedIn
source_date: unknown
captured: 2026-11-11
type: infographic
tags: [#data-architecture, #medallion, #data-modeling, #BI, #enterprise-architecture]
related: [[2026-11-11-eea-part20-capability-maturity-coherence]], [[2026-11-11-retail-business-capability-architecture-pl]], [[2026-11-11-ai-enterprise-pilot-to-value-gap]], [[2026-11-11-ea-stop-enforcing-start-influencing]], [[2026-11-11-onelake-five-architecture-patterns]], [[2026-11-12-ai-agent-context-types]], [[2026-11-12-context-ontology-semantic-layer]], [[2026-11-12-modern-data-platform-meaning-layers]], [[2026-11-12-databricks-medallion-architecture-guide]], [[2026-11-17-medallion-architecture-three-infographics]], [[2026-11-17-gcp-lakehouse-reference-architecture]], [[2026-11-18-finance-systems-modernization]], [[2026-12-08-data-modelling-18-patterns-six-families]], [[2026-12-13-gold-is-not-the-finish-line]]
---

# Gold layer ต้องนิยามด้วย use case ที่มันรับใช้

<!-- ═══ ชั้น 1: สรุปหน้าเดียว (~40 บรรทัด) ═══ -->
## สรุปหน้าเดียว

**แก่นในประโยคเดียว:** คำว่า "Gold = ข้อมูลพร้อมใช้ทางธุรกิจ" ยังไม่พอ ต้องบอกได้ว่าพร้อมใช้ให้ใคร ทำอะไร และคนใช้ยังต้องทำอะไรต่อเอง

**ภาพเปรียบ:** ครัวกลางของเชนร้านอาหาร รับวัตถุดิบเข้ามา (Bronze) ล้าง หั่น ตัดแต่งให้เป็นมาตรฐานเดียว (Silver) แล้วทำของพร้อมส่งสาขา (Gold) แต่ "ของพร้อมส่ง" มีสองแบบ แบบแรกคือ **น้ำซุปและซอสแม่** ที่ทุกเมนูใช้ร่วมกัน แบบที่สองคือ **ชุดวัตถุดิบตามเมนู** ที่สาขาเทลงกระทะได้ทันที ทั้งสองแบบเรียกว่า "พร้อมใช้" ได้ แต่สาขาต้องทำงานต่อไม่เท่ากัน ส่วนสาขาที่ปรุงเพิ่มเองโดยไม่ต้องเคี่ยวน้ำซุปใหม่ คือ self-service (ภาพเปรียบ ใช้อธิบายกลไก)

**จำ 3 ข้อ**
1. **นิยาม Gold ด้วยคำถามที่มันตอบ** — use case กำหนดว่าต้องเก็บเหตุการณ์ไหน ละเอียดแค่ไหน (grain) และดูประวัติลูกค้าแบบไหน
2. **ฐานร่วม + หลาย consumption model** — ใช้นิยามธุรกิจร่วมกันตรงที่ต้องตรงกัน แล้วให้แต่ละทีมมีโครงตามการใช้งานของตัวเอง เริ่มจาก business process ไม่ใช่จากทีละ dashboard
3. **ทุกชั้นต้องมีหน้าที่** — อย่า copy ข้อมูลเพื่อให้ครบ Bronze/Silver/Gold และต้องประกาศว่าคนใช้เชื่ออะไรได้ อะไรยังต้องทำเอง

**คำช่วยจำ:** "ถามก่อนสร้าง · ฐานร่วม · ชั้นมีหน้าที่"

**ภาพรวมเป็นขั้นตอน:** business process / คำถามที่ต้องตอบ → กำหนด grain และกฎประวัติ → ฐาน Gold ร่วม (นิยามเดียวกัน) → consumption model ตาม use case (star schema + semantic model) → self-service

**Think on Your Feet (60–90 วินาที)** — โครง: Problem → Cause → Solution
> หลายองค์กรมี Gold layer แล้ว แต่ทีมรายงานยังต้องต่อตารางเองทุกครั้ง มีสามเรื่องครับ
> **ปัญหา** คือคำว่า Gold แปลว่า "พร้อมใช้" แต่ไม่มีใครบอกว่าพร้อมให้ใคร บางที่ Gold คือตารางลูกค้าและออร์เดอร์ที่สะอาดแล้ว บางที่คือ star schema ที่พร้อมทำรายงานยอดขาย สองอย่างนี้ทำงานให้คนใช้ไม่เท่ากัน
> **สาเหตุ** คือเราออกแบบตามชื่อชั้น ไม่ได้ออกแบบตามคำถามธุรกิจ เลยได้ทั้งการ copy ข้อมูลที่ไม่เพิ่มคุณค่า หรือกลับกัน คือสร้างตารางใหม่ทุก dashboard จนตรรกะซ้ำกันเต็มไปหมด
> **ทางแก้** คือเริ่มจาก business process เช่น การขาย ทำฐานร่วมที่ใช้นิยามเดียวกัน แล้วทำ model ตามการใช้งาน ฝ่ายบัญชีปิดยอดรายเดือนกับฝ่ายการตลาดดูพฤติกรรมลูกค้าใช้ธุรกรรมชุดเดียวกันได้ แต่ต้องการความละเอียดไม่เท่ากัน
> เพราะฉะนั้นเวลารีวิว architecture อย่าถามแค่ว่ามี Gold ไหม ให้ถามว่า use case ไหนกำหนดมัน และคนใช้ยังต้องทำอะไรต่อเอง

**ทำพรุ่งนี้ได้เลย:** เลือกตาราง Gold ที่ใช้บ่อยที่สุดหนึ่งตาราง แล้วเขียนสามบรรทัด: ใครใช้ · grain คืออะไร · คนใช้ยังต้องทำอะไรต่อเอง ถ้าเขียนไม่ได้ แปลว่ายังไม่ได้นิยาม Gold จริง

**⚠️ ข้อควรระวัง:** dashboard Shopify ในภาพเป็นภาพตัวอย่าง ตัวเลขไม่สอดคล้องกันเอง (ยอดขาย $70.11K ÷ 700 ออร์เดอร์ = $100.16 แต่ภาพแสดง AOV $114.16) อย่าเอาตัวเลขไปอ้าง · โพสต์นี้เป็นความเห็นจากประสบการณ์ ไม่ใช่มาตรฐานทางการ

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## คำถามที่เรื่องนี้ตอบ และทำไมสำคัญตอนนี้
- **คำถาม:** อะไรทำให้ข้อมูลชั้นหนึ่ง "เป็น Gold" จริง และควรออกแบบ Gold จากอะไร
- **ทำไมสำคัญตอนนี้:** องค์กรไทยหลายแห่งย้ายไป lakehouse (Databricks, Fabric) และทำตาม medallion กันเยอะ แต่ทีม BI ยังต้องต่อตารางเอง ขณะที่ AI agent หรือ text-to-SQL ต้องการข้อมูลที่นิยามชัดยิ่งกว่าคน (ความเห็น)

## ต้นฉบับพูดว่า vs ตีความ
| ต้นฉบับพูดว่า | เราตีความว่า |
|---|---|
| Gold ที่เป็นตารางสะอาดกับ Gold ที่เป็น dimensional model ต่างกันมาก แต่ถูกเรียกชื่อเดียวกัน | ชื่อชั้นไม่ใช่สัญญา ต้องมี "สัญญาข้อมูล" บอกว่าแต่ละชุดส่งมอบอะไร |
| requirement ของรายงานกำหนด event, ความละเอียด และประวัติลูกค้า | นี่คือการตัดสินใจเรื่อง grain และ SCD ที่ต้องมีคนตัดสิน ไม่ใช่ทิ้งให้ทีมรายงาน |
| บทบาทนี้คือสิ่งที่ data mart ทำมาหลายปี | medallion ไม่ได้มาแทน dimensional modeling แค่ตั้งชื่อชั้นใหม่ |
| finance กับ commercial ใช้ธุรกรรมเดียวกันแต่ต้องการโครงต่างกัน | ฐานร่วมหนึ่ง + consumption model หลายตัว คือหลัก "ฐานเดียว ต่างจังหวะ" ในโลกข้อมูล |
| สร้างตารางต่อ dashboard ทำให้ตรรกะซ้ำและผูก platform กับรายงาน | over-fit ก็พังพอ ๆ กับ generic เกินไป |
| ให้เริ่มจาก business process เช่น sales model เดียวรองรับหลายรายงานใน Power BI | หน่วยการออกแบบที่ดีคือ business process (ตรงกับ Kimball) ไม่ใช่ระบบต้นทาง หรือรายงาน |

## หลักการสำคัญ
1. **Gold ถูกนิยามด้วยคนใช้** — "พร้อมใช้" มีความหมายก็ต่อเมื่อรู้ว่าพร้อมให้ใคร
2. **requirement กำหนด model** — grain, event และกฎประวัติต้องตัดสินจากคำถามธุรกิจ
3. **ใช้ร่วมเฉพาะที่ต้องตรงกัน** — นิยามยอดขาย ลูกค้า สินค้าต้องเหมือนกัน ส่วนโครงตารางต่างกันได้
4. **เริ่มจาก business process** — กว้างพอให้ reuse และแคบพอให้ออกแบบได้
5. **ชั้นต้องมีหน้าที่** — ชั้นที่แค่ copy ข้อมูลคือต้นทุนที่ไม่มีคุณค่า
6. **บอกขอบเขตความรับผิดชอบ** — ประกาศว่าคนใช้เชื่ออะไรได้ และอะไรยังเป็นงานของเขา

## เฟรมเวิร์ก
**3 ขั้นจากภาพ (Start with the scope)**
```
① One Business Initiative  ──  ทำตามรายงานที่นิยามชัด  (Focused scope · Clear ownership)
② Shared Gold Foundation    ──  สร้าง data object ใช้ซ้ำ (Shared definitions · Reusable datasets)
         ↓
③ Self-service on top       ──  ทีมต่อยอดจากข้อมูลร่วม โดยไม่ต้องสร้างฐานใหม่
```

**ตำแหน่งของ Gold สองแบบ** (อนุมาน จากโพสต์)
| | Gold แบบ "ตารางธุรกิจสะอาด" | Gold แบบ "dimensional model ตาม use case" |
|---|---|---|
| ส่งมอบ | entity ที่สะอาดและเชื่อมกันแล้ว | fact + dimension ที่กำหนด grain แล้ว |
| คนใช้ยังต้องทำ | modeling, join, กำหนด grain | เพิ่ม measure และสิทธิ์ใน semantic model |
| เหมาะกับ | ทีมข้อมูลที่ทำ model เองได้ | ทีมรายงานและ self-service |
| เสี่ยง | แต่ละทีมนิยามตัวเลขไม่ตรงกัน | ผูกกับรายงานมากเกินไป |

**คำถามตอนรีวิว architecture** (จากโพสต์): use case ไหนกำหนด Gold นี้ · คนใช้เชื่ออะไรได้ · การตัดสินใจด้าน modeling อะไรยังค้างอยู่ปลายน้ำ

## วิเคราะห์ 5 มุม
### Business
- ตัวเลขเดียวกันต้องตรงกันทุกที่ที่ต้องตรง เช่น รายได้รายเดือนของ finance กับยอดขายของ commercial
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: ประชุมผู้บริหารเลิกเถียงว่าตัวเลขของใครถูก

### Process
- ทุก Gold dataset ต้องมี owner และ "สัญญาข้อมูล" (ใครใช้, grain, ความสด, คนใช้ต้องทำอะไรต่อ)
- เปลี่ยน requirement → ทบทวน model ก่อนสร้างตารางใหม่
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: จำนวนตารางใหม่ต่อ dashboard ลดลง

### People
- ทีมข้อมูลกลางดูแลนิยามร่วม ส่วนทีมธุรกิจต่อยอดเอง
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: ทีม BI ใช้เวลาหาคำตอบมากกว่าเตรียมข้อมูล

### Technology
- star schema + semantic model (measure, สิทธิ์การเข้าถึง) บน Gold ร่วม
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: AI/Copilot ตอบคำถามจากนิยามเดียวกับรายงาน (ความเห็น)

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Medallion architecture | แบ่งข้อมูลเป็น Bronze (ดิบ) → Silver (สะอาด เชื่อมกัน) → Gold (พร้อมใช้) | ครัวกลาง: รับของ → ล้างหั่น → ของพร้อมส่งสาขา | ทำให้รู้ว่าข้อมูลแต่ละจุดเชื่อถือได้แค่ไหน | ข้อมูล SAP + POS → lakehouse | ทำครบ 3 ชั้นไม่ได้แปลว่า architecture ดี |
| Gold layer | ชั้นข้อมูลพร้อมใช้งานทางธุรกิจ จัดตามการใช้งาน | ของที่สาขาหยิบไปใช้ได้ | จุดที่ธุรกิจเริ่มเอาไปใช้ตัดสินใจ | sales star schema, ตาราง KPI รายเดือน | ไม่นิยามว่าพร้อมให้ใคร |
| Grain | ความละเอียดของหนึ่งแถวในตาราง fact | ใบเสร็จหนึ่งใบ หรือสินค้าหนึ่งบรรทัดในใบเสร็จ | กำหนดว่าตอบคำถามระดับไหนได้ | หนึ่งแถว = สินค้าหนึ่งรายการในออร์เดอร์ | grain ไม่ชัด ตัวเลขนับซ้ำ |
| Star schema (Fact / Dimension) | fact เก็บตัวเลข dimension เก็บบริบทที่ใช้กรองและจัดกลุ่ม | ใบเสร็จ (fact) กับสมุดรายชื่อลูกค้า สินค้า สาขา (dimension) | ทำรายงานเร็วและเข้าใจง่าย | fact_sales + dim_customer, dim_product, dim_date, dim_store | snowflake ซ้อนหลายชั้นทำให้ใช้ยาก |
| Data mart | ชุดข้อมูลที่จัดตาม business process หรือฝ่าย | ตู้เครื่องปรุงประจำเมนู | ให้ฝ่ายหนึ่งตอบคำถามของตัวเองได้เร็ว | sales mart, finance mart | mart ต่างคนต่างทำ นิยามไม่ตรงกัน |
| Semantic model | ชั้นที่นิยาม measure ความสัมพันธ์ และสิทธิ์ ให้เครื่องมือ BI ใช้ | พจนานุกรมว่า "ยอดขาย" คำนวณยังไง | ทุกรายงานใช้สูตรเดียวกัน | Power BI semantic model | ใส่ logic หนักไว้ใน report แทน model |
| Slowly Changing Dimension (SCD) | วิธีเก็บประวัติเมื่อข้อมูลลูกค้าเปลี่ยน (Type 1 ทับ, Type 2 เก็บประวัติ) | ลูกค้าย้ายจาก Silver เป็น Gold จะนับยอดเก่าเป็นระดับไหน | เปลี่ยนคำตอบของรายงานย้อนหลัง | ยอดขายตามระดับสมาชิก ณ วันที่ซื้อ | ไม่ตัดสินแต่แรก ตัวเลขย้อนหลังเปลี่ยนเอง |

(SCD คือชื่อเทคนิคของสิ่งที่โพสต์เรียกว่า "historical or current customer classifications" — อนุมาน)

คำที่มีแล้ว: [[glossary#Shared enterprise foundations]] — Gold ร่วมคือฐานกลางในโลกข้อมูล · [[glossary#Semantics]] — shared definitions ในภาพ · [[glossary#Reuse / Compose / Extend]] — ขั้น ③ self-service คือ extend · [[glossary#Local vs enterprise optimization]] — ตารางต่อ dashboard คือ local optimization

## ต้องใช้ AI ร่วมด้วยไหม
- **คำตอบสั้น:** การออกแบบ Gold ไม่ต้องใช้ AI แต่ Gold ที่ดีเป็นเงื่อนไขก่อนใช้ AI กับข้อมูล (ความเห็น)

| งาน | AI ช่วยได้ไหม | หมายเหตุ |
|---|---|---|
| ร่าง data dictionary / คำอธิบายคอลัมน์ | ช่วยได้ | คนเจ้าของข้อมูลต้องตรวจ |
| เสนอ star schema จาก requirement | ช่วยร่างได้ | การตัดสินเรื่อง grain และ SCD ต้องเป็นคน |
| ถามข้อมูลด้วยภาษาคน (Copilot, text-to-SQL) | ได้ผลเมื่อมี semantic model ชัด | ถ้าไม่มี AI จะเดา join และนิยามเอง |

- **สัญญาณว่าใช้ผิดทาง:** ให้ AI ต่อตาราง Silver เองทุกคำถาม, ตัวเลขจาก AI ไม่ตรงกับ dashboard

## มุมวิพากษ์
- ข้อเสนอ "ออกแบบจาก use case" ต้องรู้ requirement ล่วงหน้า แต่งาน data science หรือการสำรวจข้อมูลใหม่มักยังไม่รู้คำถาม ตรงนี้ Gold แบบตารางสะอาดอาจเหมาะกว่า
- ไม่ได้พูดว่าใครจ่ายและใครเป็นเจ้าของฐานร่วม ซึ่งเป็นปัญหาจริงในองค์กร (ความเห็น)
- เป็นความเห็นของ data engineer หนึ่งคน สอดคล้องกับ Kimball และแนวทาง Microsoft แต่ไม่มีข้อมูลวัดผล

## นำไปใช้
### จากหลักการสู่การปฏิบัติ
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง | ตัวชี้วัด (baseline) |
|---|---|---|---|
| เลือก business process แรกที่จะทำ Gold (เช่น การขาย) | หัวหน้า data platform + เจ้าของ process ฝั่งธุรกิจ | เลือกกว้างเกินจนไม่จบ · ไม่ทำ = ทุกทีมต่อตารางเอง | จำนวนรายงานที่ใช้ model นี้ (ต้องวัด baseline ก่อน) |
| ประกาศ "สัญญาข้อมูล" ให้ทุก Gold dataset | data owner แต่ละ domain | เอกสารไม่อัปเดต · ไม่ทำ = คนใช้ไม่รู้ว่าเชื่ออะไรได้ | % dataset ที่มี owner + grain + ความสด |
| ตั้งกฎ "ห้ามสร้างตาราง Gold ต่อ dashboard ถ้า model เดิมรองรับได้" | data architect | ช้าลงตอนแรก · ไม่ทำ = ตรรกะซ้ำ ตัวเลขไม่ตรง | จำนวน measure "ยอดขาย" ที่นิยามต่างกัน |

- **ตัวอย่างในบริบทของเรา (ตัวอย่างประกอบ):** เชนค้าปลีกไทยดึงข้อมูลจาก SAP, POS และ e-commerce เข้า lakehouse ฝ่ายบัญชีต้องปิดยอดรายได้ให้ตรงกับ SAP FI ทุกเดือน ฝ่ายการตลาดอยากดูตะกร้าสินค้าของสมาชิกตามระดับ ณ วันที่ซื้อ ทั้งสองใช้ธุรกรรมชุดเดียวกัน จึงควรมีฐาน sales ร่วม (นิยามรายได้ ลูกค้า สินค้าเดียวกัน) แล้วแยก model ให้ finance (สรุปรายเดือน กระทบยอดได้) กับ marketing (ระดับบรรทัดสินค้า + ประวัติระดับสมาชิกแบบ SCD Type 2)

**คำถามสำหรับที่ประชุม (รีวิว data architecture ลูกค้า)**
1. Gold ชุดนี้สร้างเพื่อ use case ไหน และใครเป็นเจ้าของ
2. ถ้าทีมใหม่จะใช้ เขาเชื่ออะไรได้เลย และต้องทำอะไรเอง
3. มีกี่ที่ที่นิยาม "ยอดขาย" หรือ "ลูกค้า active" ไม่เหมือนกัน
4. ชั้นไหนที่แค่ copy ข้อมูลโดยไม่ได้เพิ่มอะไร

## เล่าต่อ
**คำถามที่คนฟังอาจถาม + แนวตอบ**
- ถาม (เข้าใจ): Gold ต่างจาก Silver ยังไง → ตอบ: Silver คือข้อมูลสะอาดและเชื่อมกันตามความจริงของธุรกิจ Gold คือข้อมูลที่จัดตามการใช้งานแล้ว แต่ต้องบอกให้ชัดว่าจัดให้ใคร
- ถาม (ท้าทาย): ถ้าทำตาม use case ก็เป็น data mart แบบเดิม ทำไมต้องมี lakehouse → ตอบ: ใช่ หลักการไม่ใหม่ medallion ช่วยแบ่งความรับผิดชอบของชั้นข้อมูล แต่ไม่ได้ตัดสินเรื่อง modeling แทนเรา
- ถาม (ท้าทาย): ทำ model ตาม business process จะช้ากว่าทำตาราง dashboard ไหม → ตอบ: ช้ากว่าในรายงานแรก แต่รายงานที่สองเป็นต้นไปเร็วกว่า และตัวเลขตรงกัน ผมยังไม่มีตัวเลขวัดผลจริงมายืนยัน
- ถาม (เริ่มยังไง): เริ่มตรงไหนดี → ตอบ: เลือก business process ที่ผู้บริหารดูบ่อยที่สุดหนึ่งเรื่อง ทำ star schema หนึ่งชุดที่รองรับ 2–3 รายงาน แล้วเขียนสัญญาข้อมูลให้ชัด

## ทบทวนความจำ
ทบทวนวันที่ 1, 3, 7, 30 — ปิดคำตอบแล้วลองตอบเอง (คำถามชุดนี้ถูกคัดลอกไปที่ [[review]] ด้วย)
1. ถาม: ทำไม "Gold = พร้อมใช้ทางธุรกิจ" ยังไม่พอ → ตอบ: ไม่บอกว่าพร้อมให้ใคร ตารางสะอาดกับ star schema ส่งมอบงานไม่เท่ากันแต่เรียก Gold เหมือนกัน
2. ถาม: requirement ของรายงานกำหนดอะไรใน model → ตอบ: event ที่สำคัญ, ความละเอียด (grain) และประวัติลูกค้าแบบปัจจุบันหรือย้อนหลัง
3. ถาม: 3 ขั้นในภาพคืออะไร → ตอบ: One Business Initiative → Shared Gold Foundation → Self-service on top
4. ถาม: กับดักสองด้านของ Gold คืออะไร → ตอบ: copy ข้อมูลให้ครบชั้นโดยไม่เพิ่มคุณค่า และสร้างตารางต่อ dashboard จนตรรกะซ้ำ
5. ถาม: คำถาม 3 ข้อตอนรีวิว architecture → ตอบ: use case ไหนกำหนดมัน · คนใช้เชื่ออะไรได้ · การตัดสินใจ modeling อะไรยังค้างปลายน้ำ

## เชื่อมโยง
- [[2026-11-11-eea-part20-capability-maturity-coherence]] — ฐาน Gold ร่วม + consumption model หลายตัว คือ "ต่างจังหวะได้ แต่ยืนบนฐานเดียว" ในชั้นข้อมูล
- [[2026-11-11-retail-business-capability-architecture-pl]] — ชั้น KPI & Financial Measurement ในค้าปลีกต้องการ Gold ที่นิยามยอดขายและต้นทุนตรงกัน
- [[2026-11-11-ai-enterprise-pilot-to-value-gap]] — AI ติด pilot ส่วนหนึ่งเพราะข้อมูลยังไม่มีนิยามร่วม Gold ที่ชัดคือฐานก่อนขยาย AI
- [[2026-11-11-ea-stop-enforcing-start-influencing]] — self-service บนฐานร่วมคือ Governance as a Service ในงานข้อมูล
- **[[2026-11-11-onelake-five-architecture-patterns]]:** medallion คือ pattern ② ของ OneLake ซึ่งติดป้าย Gold ว่า Certified
- **[[2026-11-12-ai-agent-context-types]]:** external context ของ agent ควรมาจาก Gold ที่รับรองแล้ว
- **[[2026-11-12-context-ontology-semantic-layer]]:** AOV ไม่ตรงใน dashboard ตัวอย่างคือปัญหาที่ semantic layer แก้ โดยยืนบน Gold
- **[[2026-11-12-modern-data-platform-meaning-layers]]:** โน้ตสรุปที่วาง Gold ไว้ในภาพรวมห้าชั้นของ data platform
- **[[2026-11-12-databricks-medallion-architecture-guide]]:** คู่มือ Databricks ยืนยันว่า medallion ไม่ใช่ข้อบังคับ และ Gold ใช้ dimensional model
- [[2026-11-17-medallion-architecture-three-infographics]] — Gold ต้องนิยามด้วย use case ซึ่งภาพทั้งสามพูดแค่ "business-ready"
- [[2026-11-17-gcp-lakehouse-reference-architecture]] — Gold ในภาพนี้ก็นิยามด้วย data product ตาม use case
- [[2026-11-18-finance-systems-modernization]] — finance data hub คือ gold layer ของข้อมูลการเงิน
- [[2026-12-08-data-modelling-18-patterns-six-families]] — Gold ต้องนิยามด้วย use case ซึ่งเป็นที่ของ star/OBT
- [[2026-12-13-gold-is-not-the-finish-line]] — Gold ต้องนิยามด้วย use case

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->
## ภาคผนวก
### ข้อความจากภาพ
**แหล่งภาพ:** Yassine Mahboub (Data Engineer) — LinkedIn · ปุ่ม "Save this for later", "REPOST"

**ชื่อเรื่อง:** Medallion Architecture *Gold Layer*
**คำโปรย:** What makes data **business-ready**? Define **Gold** by the use cases it serves.

#### แผงซ้าย: GOLD (Business-ready for whom?)
- Define it by the **analytical needs** it serves and the **modeling** work it resolves.
- ภาพประกอบ: star schema — fact_sales อยู่กลาง ล้อมด้วย dim_product, dim_customer, dim_store, dim_date (ตัวอักษรในตารางเล็ก [อ่านไม่ออกทั้งหมด])
- **Two Different Deliverables:** (เรียบเรียง) ตาราง enriched อาจยังต้องทำ modeling ส่วน sales star schema กำหนด grain และความสัมพันธ์ไว้แล้ว แต่ทั้งสองแบบถูกเรียกว่า Gold
- **Design From Requirements:** Reuse shared business definitions · Adapt models to different cases · Preserve the detail consumers need
- **Question the Pattern:** (เรียบเรียง) นิยามว่า Gold ส่งมอบอะไร และคนใช้ยังต้องสร้างอะไรเอง

#### แผงขวาบน: START WITH THE SCOPE
- **① One Business Initiative** — Build around a defined reporting need · ภาพ: โฟลเดอร์ eCommerce → ตาราง → รายงาน · ป้าย: Focused scope · Clear ownership
- **② Shared Gold Foundation** — Build reusable data objects · ภาพ: Sales, Inventory, Finance เชื่อมกับตารางกลาง · "Common entities & definitions" · ป้าย: Shared definitions · Reusable datasets
- **③ Self-service on top** — (ลูกศรจาก ②) Teams extend shared data without rebuilding the common foundation

#### แผงขวาล่าง: REPORTING CONSUMPTION
ภาพ dashboard แบรนด์ shopify "Overview — Performance Summary"
- ตัวกรอง: Select a Year (2024, 2025) · Select a Month (January–June, เลือก May) · Shipping State · UTM Source · Sales Channel · Category
- เมนู: Overview · Sales & Profitability · Customers · Marketing Channels · Operations · Product Insights · Helpers: Data Dictionary · Create a Request · Contact Data Team
- KPI: Total Sales $70.11K (▲2.5%) · Gross Profit $41.12K (▲2.2%) · Total Orders 700 (▲3.6%) · Average Order Value $114.16 (▼0.9%) — เทียบเดือนก่อน
- Breakdown by category: Accessories $4,415.00 (70.67%) · Pants $7,490.57 (58.55%) · Shirts $8,993.08 (58.29%) · Knitwear $13,072.36 (57.43%) · Outerwear $7,150.90 (55.52%)
- กราฟ: Evolution over time (ยอดขาย, AOV), Breakdown by collection
- ตาราง Recent Orders: Order ID, Date, Revenue, Units Sold, Status, Payment Method, Fulfillment, Shipping Method, Carrier, City, State, Sales Channel, UTM Source, Device (ตัวอย่างวันที่ 5/31/2024)

**การจัดกลุ่มในภาพ:**
| ตำแหน่ง | กลุ่ม | ความหมาย |
|---|---|---|
| ซ้าย (พื้นสีเขียวอ่อน) | นิยาม Gold | หลักคิด |
| ขวาบน (เลข 1–3) | Start with the scope | ลำดับการสร้าง |
| ขวาล่าง | Reporting consumption | ผลลัพธ์ที่คนใช้เห็น |

### โครงสร้างภาพ
- **ประเภทโครง:** หลักคิด (ซ้าย) + ขั้นตอน (ขวาบน) + ผลลัพธ์ (ขวาล่าง)
- **ความสัมพันธ์:** ① กับ ② เป็นทางเลือกขอบเขตสองแบบ ② ต่อยอดเป็น ③ แล้วจบที่ dashboard ที่คนใช้จริง
- **ลำดับการอ่าน:** หัวเรื่อง → แผงซ้าย → ① ② ③ → dashboard
- **ข้อความสำคัญ:** "Define Gold by the use cases it serves" ในคำโปรย

**สิ่งที่ภาพเพิ่มจากข้อความ:** ภาพเพิ่มขั้น ③ self-service และ dashboard ที่มีเมนู Data Dictionary / Create a Request ซึ่งแสดงว่า Gold ที่ดีมาพร้อมช่องทางให้คนใช้ถามและขอเพิ่ม โพสต์ไม่ได้พูดถึงตรงนี้

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| Gold = ข้อมูลพร้อมใช้ จัดตามโครงการ อ่านเร็ว join น้อย | ✅ ยืนยัน (Databricks ใช้คำว่า "consumption-ready", "project-specific") | ต้นทาง: [Databricks glossary](https://www.databricks.com/glossary/medallion-architecture) |
| การออกแบบควรเริ่มจาก business process (บทบาทของ data mart) | ✅ ยืนยัน (Kimball 4 ขั้น: business process → grain → dimensions → facts) | ต้นทาง: [Kimball Group](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/four-4-step-design-process/) |
| Power BI ควรใช้ dimensional/star model + semantic model | ✅ ยืนยัน | ต้นทาง: [Microsoft Learn — star schema](https://learn.microsoft.com/power-bi/guidance/star-schema) |
| Dashboard: Total Sales $70.11K, 700 orders, AOV $114.16 | ❌ ไม่สอดคล้องกันเอง ($70.11K ÷ 700 = $100.16) | คำนวณจากตัวเลขในภาพ |
| Dashboard: Breakdown by category รวมกัน | ✅ สอดคล้อง — รวม $41,121.91 = Gross Profit $41.12K ตารางนี้จึงน่าจะเป็นกำไรขั้นต้นตามหมวด และ % คือ margin (อนุมาน) | คำนวณจากตัวเลขในภาพ |

### แหล่งอ้างอิง
- Yassine Mahboub, "What Exactly Makes a Data Layer Gold?" + infographic — LinkedIn (ไม่ทราบวันที่)
- Databricks, Medallion Architecture (glossary) — https://www.databricks.com/glossary/medallion-architecture
- Kimball Group, Four-Step Dimensional Design Process — ลิงก์ด้านบน
- Microsoft Learn, Understand star schema and the importance for Power BI — https://learn.microsoft.com/power-bi/guidance/star-schema
