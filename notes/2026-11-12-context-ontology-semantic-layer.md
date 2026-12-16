---
title: Context + Ontology + Semantic Layer — ให้ AI เข้าใจข้อมูลแบบนักวิเคราะห์
source: "Context + Ontology + Semantic Layer = Trusted AI" (infographic) + post "Harness Engineering & Context #5: Meaning for the agent" — ผู้โพสต์ไม่ระบุ — LinkedIn
source_date: unknown
captured: 2026-11-12
type: infographic
tags: [#semantic-layer, #ontology, #data-governance, #AI-ready-data, #databricks, #context-engineering]
related: [[2026-11-11-medallion-gold-layer-use-case]], [[2026-11-12-ai-agent-context-types]], [[2026-11-11-onelake-five-architecture-patterns]], [[2026-11-11-retail-business-capability-architecture-pl]], [[2026-11-11-eea-part20-capability-maturity-coherence]], [[2026-11-12-modern-data-platform-meaning-layers]], [[2026-11-13-ea-enterprise-operating-system]], [[2026-11-17-self-service-data-platform-ai-agents]], [[2026-11-17-enterprise-context-fabric]], [[2026-11-17-data-fabric-mesh-knowledge-graph]], [[2026-11-23-ai-data-lineage-provenance-trust]], [[2026-12-01-semantic-model-ontology-knowledge-graph]], [[2026-12-03-shared-enterprise-ontology-agents]], [[2026-12-03-ontology-knowledge-layer-answer-path]], [[2026-12-08-data-modelling-18-patterns-six-families]], [[2026-12-08-data-cleaning-eight-steps]], [[2026-12-08-analytics-engineering-six-skills]], [[2026-12-08-how-data-lineage-works-net-revenue]], [[2026-12-08-own-your-ontology]], [[2026-12-13-life-sciences-reference-architecture-climb]], [[2026-12-13-gold-is-not-the-finish-line]], [[2026-12-16-twelve-data-architectures-where-context-lives]]
---

# Context + Ontology + Semantic Layer — ให้ AI เข้าใจข้อมูลแบบนักวิเคราะห์

<!-- ═══ ชั้น 1: สรุปหน้าเดียว (~40 บรรทัด) ═══ -->
## สรุปหน้าเดียว

**แก่นในประโยคเดียว:** AI จะตอบคำถามธุรกิจได้ถูกต้อง เมื่อข้อมูลมีสามชั้นของความหมาย คือ คำนี้หมายถึงอะไรในบริบทนี้ (context), สิ่งต่าง ๆ เกี่ยวกันยังไง (ontology) และตัวเลขนับยังไงให้ตรงกันทุกที่ (semantic layer) ถ้าไม่มี AI จะขยายความสับสนแทนความเข้าใจ

**ภาพเปรียบ:** คำว่า "บาท" ในร้านทองหมายถึงน้ำหนัก แต่ในร้านอื่นหมายถึงเงิน นี่คือ context ส่วน 4 สลึงเท่ากับ 1 บาท คือความสัมพันธ์ของหน่วย (ontology) และตาชั่งที่ผ่านการรับรองจากชั่งตวงวัด ทำให้ทุกร้านชั่งได้เท่ากัน (semantic layer) ถ้าขาดชั้นใดชั้นหนึ่ง คนซื้อกับคนขายจะเข้าใจตัวเลขเดียวกันไม่ตรงกัน (ภาพเปรียบ ใช้อธิบายกลไก)

**จำ 3 ข้อ**
1. **Context = หมายถึงอะไร** — คำเดียวกันมีความหมายต่างกันตามธุรกิจ เช่น "Revenue" ของค้าปลีกกับของ SaaS นับต่างกัน
2. **Ontology = เกี่ยวกันยังไง** — Customer → Order → Product ความสัมพันธ์ที่ทำให้ AI ไล่ข้อมูลข้ามตารางได้ถูกทาง
3. **Semantic layer = นับยังไง** — นิยาม metric ไว้ที่เดียว แล้วให้ dashboard, analytics และ AI ใช้ชุดเดียวกัน ตัวอย่างคือ Databricks Metric Views (ยังเป็น Public Preview)

**คำช่วยจำ:** "หมายถึงอะไร · เกี่ยวกันยังไง · นับยังไง"

**ภาพรวมเป็นขั้นตอน:** ข้อมูลเดียวกัน → ใส่ความหมายตามบริบท → เชื่อมความสัมพันธ์ระหว่างสิ่งต่าง ๆ → นิยาม metric ครั้งเดียว → dashboard / analytics / AI ใช้ความหมายเดียวกัน

**Think on Your Feet (60–90 วินาที)** — โครง: PREP
> **ประเด็น**คือ AI จะเชื่อถือได้ก็ต่อเมื่อเข้าใจความหมายของข้อมูลแบบที่นักวิเคราะห์เข้าใจครับ
> **เหตุผล**คือข้อมูลชุดเดียวกันอ่านได้หลายแบบ คำว่ารายได้ของฝ่ายบัญชีกับฝ่ายขายอาจนับต่างกัน ถ้าไม่บอก AI ว่าคำนี้หมายถึงอะไร เกี่ยวกับอะไร และนับยังไง AI จะเดาเอง แล้วตอบด้วยความมั่นใจ
> **ตัวอย่าง** มี dashboard ตัวอย่างในโพสต์หนึ่ง ที่ยอดขายหารจำนวนออร์เดอร์ได้ 100 ดอลลาร์ แต่การ์ด AOV แสดง 114 นี่คือสิ่งที่เกิดเมื่อ metric ถูกนิยามคนละที่ แนวทางคือนิยามไว้ที่เดียวใน semantic layer เช่น Metric Views ของ Databricks แล้วให้ทุกรายงานและ AI ใช้ร่วมกัน
> **สรุป**คือ ถ้าไม่มีความหมายร่วม AI จะขยายความสับสน ถ้ามี AI จะขยายความเข้าใจ

**ทำพรุ่งนี้ได้เลย:** เลือก metric ที่ผู้บริหารดูบ่อยที่สุด 3 ตัว เช่น รายได้ จำนวนลูกค้า และยอดเฉลี่ยต่อบิล แล้วหาว่าในองค์กรมีกี่สูตร อยู่ที่ไหนบ้าง และใครเป็นเจ้าของนิยาม

**⚠️ ข้อควรระวัง:** Databricks Metric Views ยังเป็น Public Preview ไวยากรณ์อาจเปลี่ยน · ภาพเป็นงานสื่อสารที่โปรโมตเครื่องมือเดียว semantic layer มีหลายค่าย เช่น dbt Semantic Layer และ Power BI semantic model และมีมาตรฐานกลาง Open Semantic Interchange (OSI) ที่ Databricks เข้าร่วมภายหลัง

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## คำถามที่เรื่องนี้ตอบ และทำไมสำคัญตอนนี้
- **คำถาม:** ข้อมูลต้องมีอะไรนอกจากความถูกต้อง เพื่อให้ AI และคนตอบคำถามธุรกิจได้ตรงกัน
- **ทำไมสำคัญตอนนี้:** องค์กรไทยเริ่มให้ AI ตอบคำถามจากข้อมูลด้วยภาษาคน (text-to-SQL, data agent, Copilot) ถ้าไม่มีนิยามร่วม AI จะสร้างตัวเลขที่ต่างจาก dashboard แล้วผู้บริหารจะเลิกเชื่อทั้งสองอย่าง (ความเห็น)

## ต้นฉบับพูดว่า vs ตีความ
| ต้นฉบับพูดว่า | เราตีความว่า |
|---|---|
| agent ต้องเข้าใจธุรกิจและเทคนิคแบบนักวิเคราะห์ | สิ่งที่นักวิเคราะห์รู้แต่ไม่ได้เขียนไว้ ต้องเขียนเป็นข้อมูลให้ AI อ่านได้ |
| Context บอกว่าข้อมูลหมายถึงอะไรในสถานการณ์ธุรกิจ | ความหมายขึ้นกับ domain และต้องมีเจ้าของ domain รับรอง |
| Ontology เชื่อมแนวคิดทางธุรกิจและความสัมพันธ์ | เป็นแผนที่ที่ทำให้ AI รู้ว่าถามเรื่องลูกค้าต้องไปทางไหน |
| Semantic layer ทำให้ทุกคนใช้นิยาม metric เดียวกัน | คือสัญญากลางของตัวเลข แบบเดียวกับ semantic model ใน Power BI |
| Metric Views: นิยามครั้งเดียว ใช้ทุกที่ | ลดการเขียนสูตรซ้ำใน dashboard และ notebook แต่ผูกกับ Databricks |
| ไม่มีความหมายร่วม AI ขยายความสับสน | AI ทำให้ความไม่ตรงกันที่มีอยู่แล้วเห็นชัดและเร็วขึ้น |

## หลักการสำคัญ
1. **ข้อมูลเดียวกัน ความหมายต่างได้** — ต้องระบุบริบทว่าใช้ความหมายไหน
2. **ความสัมพันธ์คือความรู้** — รู้ว่าอะไรเชื่อมกับอะไร จึงตอบคำถามข้ามตารางได้ถูก
3. **นิยาม metric ไว้ที่เดียว** — สูตรที่กระจายหลายที่คือที่มาของตัวเลขไม่ตรงกัน
4. **ความหมายต้องมีเจ้าของ** — ใครตัดสินว่า "รายได้" นับยังไง ต้องมีชื่อคน
5. **AI ใช้ชั้นความหมายเดียวกับคน** — ไม่ให้ AI สร้างสูตรเองจากตารางดิบ
6. **ชั้นความหมายไม่แก้ข้อมูลผิด** — ข้อมูลต้นทางยังต้องถูกและสะอาดก่อน

## เฟรมเวิร์ก
**สามชั้นของความหมาย (จากภาพ)**
| ชั้น | ตอบคำถาม | ตัวอย่างในภาพ | ถ้าไม่มี |
|---|---|---|---|
| Context | คำนี้หมายถึงอะไรในบริบทนี้ | "Revenue" in Retail vs "Revenue" in SaaS | AI ใช้ความหมายผิด domain |
| Ontology | สิ่งต่าง ๆ เกี่ยวกันยังไง | Customer → Order → Product | AI join ผิดหรือหาข้อมูลไม่เจอ |
| Semantic Layer | metric นับยังไง | Revenue = same meaning everywhere | แต่ละรายงานและ AI ได้ตัวเลขไม่ตรงกัน |

**การใช้งานจริง (Databricks Metric Views)**
```
นิยาม metric ครั้งเดียว (Total Revenue · Total Orders · Avg Order Value)
        → Dashboards · Analytics · AI Applications
```
- นิยามด้วย YAML ลงทะเบียนใน Unity Catalog: มี `source`, `dimensions`, `measures` และประกาศ join ไว้ในนิยาม
- เรียก measure ด้วย `MEASURE()` และใช้สิทธิ์แบบเดียวกับ view อื่นใน Unity Catalog

**ในภาพรวมของคลัง (ความเห็น):** Gold layer จัดข้อมูลตามการใช้งาน → semantic layer นิยามตัวเลข → context/ontology ให้ความหมาย → agent ใช้ทั้งหมดนี้เป็น external context

## วิเคราะห์ 5 มุม
### Business
- เลิกเถียงในที่ประชุมว่าตัวเลขของใครถูก
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: ผู้บริหารเชื่อคำตอบจาก AI เท่ากับ dashboard

### Process
- metric ใหม่ต้องผ่านเจ้าของนิยามก่อนใช้ และการเปลี่ยนสูตรต้องมีบันทึก
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: จำนวนสูตรของ metric เดียวกันลดเหลือหนึ่ง

### People
- ต้องมี data owner ฝั่งธุรกิจเป็นเจ้าของความหมาย ส่วนทีมข้อมูลทำให้ได้ตามนั้น
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: นักวิเคราะห์ใหม่และ AI ใช้นิยามเดียวกับคนเก่า

### Technology
- เลือกที่อยู่ของ semantic layer: ใน lakehouse (Metric Views), ในชั้น transform (dbt) หรือใน BI (Power BI) และดูการแลกเปลี่ยนผ่าน OSI
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: เปลี่ยนเครื่องมือ BI ได้โดยไม่ต้องเขียนสูตรใหม่ทั้งหมด

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Ontology | แบบจำลองแนวคิดทางธุรกิจและความสัมพันธ์ระหว่างกัน | 4 สลึง = 1 บาท ในร้านทอง | ให้คนและ AI เข้าใจโครงสร้างธุรกิจตรงกัน | ลูกค้า → สั่งซื้อ → สินค้า → ร้านสาขา | ทำใหญ่เกินจนไม่เสร็จ หรือไม่มีใครดูแล |
| Semantic layer | ชั้นกลางที่นิยาม metric และความสัมพันธ์ไว้ที่เดียว ให้ทุกเครื่องมือใช้ร่วม | ตาชั่งที่ผ่านการรับรองจากชั่งตวงวัด | ตัวเลขตรงกันทุกรายงานและทุก AI | "รายได้" สูตรเดียวใช้ใน dashboard และ AI | สร้างแล้วแต่ละทีมยังเขียนสูตรเองต่อ |
| Metric view (Databricks) | วิธีนิยาม metric ด้วย YAML ใน Unity Catalog แยก measure ออกจาก dimension | สูตรกลางที่เรียกใช้ได้ทุกที่ | นิยามครั้งเดียว ใช้ใน SQL, dashboard และ AI | Total Revenue, Avg Order Value | ยังเป็น Public Preview และผูกกับ Databricks |
| Measure / Dimension | ตัวเลขที่ต้องคำนวณ (ยอดขาย) / มุมที่ใช้แบ่งดู (สาขา, เดือน) | ยอดที่ชั่ง / ชนิดของที่ชั่ง | แยกสูตรออกจากมุมมอง จึงใช้สูตรเดิมกับทุกมุม | AOV แยกตามช่องทางขาย | เขียน measure ใหม่ทุกครั้งที่เปลี่ยนมุม |
| Semantic drift | ความหมายของคำหรือ metric ค่อย ๆ แยกกันไปตามทีมและเครื่องมือ | คำเดียวกันแต่แต่ละร้านชั่งไม่เท่ากัน | ตัวเลขไม่ตรงกันโดยไม่มีใครรู้ตัว | ฝ่ายขายนับรวมออร์เดอร์ที่ยกเลิก ฝ่ายบัญชีไม่นับ | คิดว่าแก้ได้ด้วยเครื่องมืออย่างเดียว |
| Open Semantic Interchange (OSI) | ข้อกำหนดเปิดสำหรับแลกเปลี่ยนนิยาม semantic ระหว่างเครื่องมือ (เริ่ม ก.ย. 2025) | มาตรฐานหน่วยชั่งตวงวัดกลาง | ลด lock-in ของนิยาม metric | Snowflake, Salesforce/Tableau, dbt Labs, Databricks | มาตรฐานยังใหม่ ต้องดูว่าเครื่องมือรองรับจริงแค่ไหน |

คำที่มีแล้ว: [[glossary#Semantics]] — ภาพนี้แยก semantics เป็นสามชั้น · [[glossary#Semantic model]] — semantic layer ในฝั่ง Power BI · [[glossary#Gold layer]] — ฐานข้อมูลที่ semantic layer ยืนอยู่ · [[glossary#Context engineering]] — context ในภาพนี้คือ context ด้านความหมายของข้อมูล · [[glossary#Star schema (Fact / Dimension)]] — measure และ dimension มาจากแนวคิดเดียวกัน

## ต้องใช้ AI ร่วมด้วยไหม
- **คำตอบสั้น:** เรื่องนี้คือการเตรียมข้อมูลให้ AI ใช้ได้ AI ช่วยร่างนิยามและหาความไม่ตรงกันได้ แต่การตัดสินว่านิยามไหนถูกเป็นของเจ้าของธุรกิจ (ความเห็น)

| งาน | AI ช่วยได้ไหม | เงื่อนไข |
|---|---|---|
| หาว่า metric เดียวกันมีกี่สูตรใน dashboard และ SQL | ช่วยได้ | ต้องเข้าถึงโค้ดและนิยามที่มีอยู่ |
| ร่างคำอธิบาย metric, dimension และ ontology | ช่วยได้ | เจ้าของ domain รับรองก่อนใช้ |
| ตอบคำถามธุรกิจด้วยภาษาคน | ได้ผลดีขึ้นเมื่อมี semantic layer | ให้ AI เรียก metric ที่นิยามไว้ ไม่ใช่เขียนสูตรเอง |
| ตัดสินว่า "รายได้" นับยังไง | ไม่ควร | เป็นการตัดสินทางบัญชีและธุรกิจ |

- **สัญญาณว่าใช้ผิดทาง:** ให้ AI เขียน SQL ตรงจากตารางดิบทุกคำถาม, AI ตอบตัวเลขที่ไม่ตรงกับ dashboard แล้วไม่มีใครรู้ว่าอันไหนถูก

## มุมวิพากษ์
- **ภาพทำให้ดูเป็นเส้นตรง:** ลูกศร Context → Ontology → Semantic Layer ทำให้ดูเป็นขั้นตอน แต่จริง ๆ เป็นสามชั้นที่ต้องมีพร้อมกัน
- **"Trusted AI" ต้องการมากกว่าความหมาย:** ยังต้องมีคุณภาพข้อมูล สิทธิ์การเข้าถึง และการตรวจสอบ ภาพไม่ได้พูดถึง
- **ส่วนที่ยากที่สุดคือคน ไม่ใช่เครื่องมือ:** การตกลงว่า "รายได้" นับยังไงเป็นเรื่องการเมืองในองค์กร ภาพไม่ได้บอกว่าใครตัดสิน
- **ผูกกับผู้ขาย:** ภาพโปรโมต Metric Views ตัวเดียว ทั้งที่องค์กรอาจมี semantic model ใน Power BI หรือ dbt อยู่แล้ว ความเสี่ยงคือมีสองชั้นที่นิยามไม่ตรงกัน
- **ข้อดี:** แยกสามคำที่คนมักใช้ปนกันได้ชัด และวางให้เป็นฐานของ AI

## นำไปใช้
### จากหลักการสู่การปฏิบัติ
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง | ตัวชี้วัด (baseline) |
|---|---|---|---|
| ตั้งเจ้าของนิยามของ metric หลัก 10 ตัว | CFO / หัวหน้า domain ฝั่งธุรกิจ | ตกลงกันไม่ได้ · ไม่ทำ = ตัวเลขไม่ตรงกันตลอด | จำนวนสูตรต่อ metric (ต้องนับ baseline ก่อน) |
| เลือกว่า semantic layer อยู่ชั้นไหนเป็นหลัก | Data architect + EA | มีสองชั้นที่ขัดกัน · ไม่ทำ = แต่ละเครื่องมือมีนิยามเอง | % dashboard ที่ใช้นิยามกลาง |
| ให้ AI ตอบคำถามธุรกิจผ่าน metric ที่นิยามไว้เท่านั้น | AI platform lead | ตอบได้น้อยลงช่วงแรก · ไม่ทำ = AI ตอบไม่ตรงกับ dashboard | % คำตอบ AI ที่ตรงกับ dashboard |
| ทำ ontology ขั้นต่ำของ domain หลัก (ลูกค้า สินค้า ออร์เดอร์ สาขา) | Data owner + business analyst | ทำใหญ่เกิน · ไม่ทำ = AI join ผิด | จำนวนคำถามที่ AI ตอบผิดเพราะ join |

- **ตัวอย่างในบริบทของเรา (ตัวอย่างประกอบ):** เชนค้าปลีกไทยมียอดขายจาก POS, เว็บ และ marketplace ฝ่ายบัญชีนับรายได้หลังหักคืนสินค้าและตาม SAP ฝ่ายการตลาดนับยอดสั่งซื้อรวมที่ยังไม่จัดส่ง เมื่อให้ AI ตอบ "ยอดขายเดือนนี้เท่าไหร่" จึงต้องมี context ว่าผู้ถามหมายถึงแบบไหน มี ontology ว่าออร์เดอร์ marketplace โยงกับลูกค้าและสินค้ายังไง และมี semantic layer ที่นิยาม "รายได้สุทธิ" กับ "ยอดสั่งซื้อรวม" แยกกันชัด ไม่ใช่คำเดียวที่เดาเอา

**คำถามสำหรับที่ประชุม (คุยกับลูกค้าเรื่อง AI-ready data)**
1. metric ไหนที่ผู้บริหารเคยได้ตัวเลขไม่ตรงกันจากสองรายงาน
2. ใครเป็นคนตัดสินนิยามของรายได้ และนิยามนั้นเขียนไว้ที่ไหน
3. ถ้า AI ตอบตัวเลขไม่ตรงกับ dashboard จะเชื่ออันไหน
4. ตอนนี้นิยาม metric อยู่ใน BI, SQL หรือ notebook

## เล่าต่อ
**คำถามที่คนฟังอาจถาม + แนวตอบ**
- ถาม (เข้าใจ): context, ontology และ semantic layer ต่างกันยังไง → ตอบ: context บอกว่าคำหมายถึงอะไร ontology บอกว่าสิ่งต่าง ๆ เกี่ยวกันยังไง semantic layer บอกว่าตัวเลขนับยังไง
- ถาม (ท้าทาย): มี Power BI semantic model แล้ว ต้องมี Metric Views อีกไหม → ตอบ: ไม่จำเป็นต้องมีทั้งคู่ ให้เลือกที่อยู่หลักที่เดียว ถ้ามีสองชั้น ต้องมีวิธีทำให้นิยามตรงกัน เช่น มาตรฐาน OSI แต่ต้องดูว่าเครื่องมือรองรับจริงแค่ไหน
- ถาม (ท้าทาย): ontology ฟังดูใหญ่และนาน → ตอบ: เริ่มจาก domain เดียวและแนวคิดไม่กี่ตัวที่ AI ถามบ่อย เช่น ลูกค้า ออร์เดอร์ สินค้า แล้วค่อยขยาย
- ถาม (เริ่มยังไง): เริ่มตรงไหน → ตอบ: metric หลัก 3–10 ตัวที่ผู้บริหารดู ตั้งเจ้าของ เขียนนิยามไว้ที่เดียว แล้วให้ทั้ง dashboard และ AI ใช้

## ทบทวนความจำ
ทบทวนวันที่ 1, 3, 7, 30 — ปิดคำตอบแล้วลองตอบเอง (คำถามชุดนี้ถูกคัดลอกไปที่ [[review]] ด้วย)
1. ถาม: สามชั้นของความหมายคืออะไร และตอบคำถามอะไร → ตอบ: Context = หมายถึงอะไร · Ontology = เกี่ยวกันยังไง · Semantic layer = นับยังไง
2. ถาม: ตัวอย่าง context ในภาพคืออะไร → ตอบ: "Revenue" ของค้าปลีกกับของ SaaS มีความหมายต่างกัน
3. ถาม: Databricks Metric Views ทำอะไร และสถานะคืออะไร → ตอบ: นิยาม metric ด้วย YAML ใน Unity Catalog ครั้งเดียว ใช้ได้ทั้ง dashboard, analytics และ AI ยังเป็น Public Preview
4. ถาม: ส่วนที่ยากที่สุดของ semantic layer คืออะไร → ตอบ: การตกลงและมีเจ้าของนิยาม ไม่ใช่เครื่องมือ
5. ถาม: OSI คืออะไร → ตอบ: ข้อกำหนดเปิดสำหรับแลกเปลี่ยนนิยาม semantic ระหว่างเครื่องมือ เริ่ม ก.ย. 2025 โดย Snowflake, Salesforce, dbt Labs และมี Databricks เข้าร่วมภายหลัง

## เชื่อมโยง
- [[2026-11-11-medallion-gold-layer-use-case]] — dashboard ในโน้ตนั้นมี AOV ไม่ตรงกับยอดขายหารออร์เดอร์ ซึ่งคือปัญหาที่ semantic layer แก้ และ Gold คือฐานที่ semantic layer ยืนอยู่
- [[2026-11-12-ai-agent-context-types]] — ชั้นความหมายในโน้ตนี้คือ external context ที่ agent ควรใช้ แทนการเขียนสูตรเองจากตารางดิบ
- [[2026-11-11-onelake-five-architecture-patterns]] — Data mesh ให้ domain เป็นเจ้าของข้อมูล ส่วน semantic layer คือที่ที่ domain ประกาศความหมายให้คนอื่นใช้
- [[2026-11-11-retail-business-capability-architecture-pl]] — ชั้น KPI & financial measurement ต้องมีนิยาม metric ร่วม ไม่อย่างนั้นตัวเลข P&L ไม่ตรงกันระหว่างฝ่าย
- [[2026-11-11-eea-part20-capability-maturity-coherence]] — semantics เป็นหนึ่งในฐานร่วมขององค์กร โน้ตนี้แยกให้เห็นว่ามีสามชั้น
- **[[2026-11-12-modern-data-platform-meaning-layers]]:** โน้ตสรุปที่ขยายสามชั้นความหมายให้เห็นทั้งแพลตฟอร์ม พร้อมตัวอย่างเดินทีละชั้น
- **[[2026-11-13-ea-enterprise-operating-system]]:** knowledge graph อยู่ในของกลางที่ครอบทุกชั้นของ EA operating system
- [[2026-11-17-self-service-data-platform-ai-agents]] — ภาพ self-service วาง semantic layer และ metadata (catalog, glossary, lineage) เป็นชั้นของ platform
- [[2026-11-17-enterprise-context-fabric]] — สามชั้นความหมาย (context · ontology · semantic layer) คือแกนกลางของ context fabric
- [[2026-11-17-data-fabric-mesh-knowledge-graph]] — ontology และ semantic layer คือฐานของ knowledge graph
- [[2026-11-23-ai-data-lineage-provenance-trust]] — ความหมายของข้อมูล ต้องมาคู่กับที่มาของข้อมูล
- [[2026-12-01-semantic-model-ontology-knowledge-graph]] — context + ontology + semantic layer ให้ AI เข้าใจข้อมูลแบบนักวิเคราะห์
- [[2026-12-03-shared-enterprise-ontology-agents]] — สามชั้นความหมายของ AI ที่เชื่อได้
- [[2026-12-03-ontology-knowledge-layer-answer-path]] — สามชั้นความหมายของ AI ที่เชื่อได้
- [[2026-12-08-data-modelling-18-patterns-six-families]] — semantic layer ละเอียดกว่า
- [[2026-12-08-data-cleaning-eight-steps]] — นิยามธุรกิจและ semantic layer คือข้อ 1–2 ของข้อมูลพร้อมสำหรับ agent
- [[2026-12-08-analytics-engineering-six-skills]] — agreed definition คือชั้น "นับยังไง" ในสามชั้นความหมาย
- [[2026-12-08-how-data-lineage-works-net-revenue]] — ชั้น BI ในภาพคือ semantic layer ที่ประกาศ metric กลาง
- [[2026-12-08-own-your-ontology]] — สามชั้นความหมาย: context · ontology · semantic layer
- [[2026-12-13-life-sciences-reference-architecture-climb]] — สามชั้นความหมายที่ L4 รวมไว้
- [[2026-12-13-gold-is-not-the-finish-line]] — สามชั้นความหมายของ AI
- [[2026-12-16-twelve-data-architectures-where-context-lives]] — context และ semantic layer

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->
## ภาคผนวก
### ข้อความจากภาพ
**แหล่งภาพ:** ไม่มีชื่อผู้สร้าง มีโลโก้ databricks

**ชื่อเรื่อง:** Context + Ontology + Semantic Layer = Trusted AI
**คำโปรย:** SAME DATA. SHARED MEANING. GREATER POSSIBILITIES.
**ข้อความมุมขวาบน (ลายมือ):** Data that speaks your business language.

#### แถวบน: สามชั้น (ลูกศรซ้ายไปขวา)
- **Context** — Business meaning for data. · Example: "Revenue" in Retail (ไอคอนรถเข็น) · "Revenue" in SaaS (ไอคอนเมฆ)
- **Ontology** — Relationships between business concepts. · Customer → Order → Product
- **Semantic Layer** — Single source of metric definitions. · Revenue = same meaning everywhere.

#### แถวล่าง: databricks — Metric Views
- Define metrics once, use everywhere.
- การ์ด metric: Total Revenue · Total Orders · Avg Order Value (ตัวเลขเป็นแถบว่าง ไม่มีค่าจริง)
- เส้นแยกไปที่: Dashboards · Analytics · AI Applications

**การจัดกลุ่มในภาพ:**
| สี | กลุ่ม | ความหมาย |
|---|---|---|
| ฟ้า | Context | ความหมาย |
| เขียว | Ontology | ความสัมพันธ์ |
| ส้ม | Semantic Layer | นิยาม metric |
| ชมพู/แดง | Metric Views | เครื่องมือที่ทำให้เกิดจริง |

### โครงสร้างภาพ
- **ประเภทโครง:** สมการ (A + B + C = ผลลัพธ์) + สามกล่องเรียงพร้อมลูกศร + แถวเครื่องมือด้านล่างที่กระจายออกไปหลายปลายทาง
- **ความสัมพันธ์:** สามชั้นต่อกันเป็นฐาน Metric Views คือตัวอย่างของชั้นที่สาม
- **ลำดับการอ่าน:** ชื่อเรื่อง → Context → Ontology → Semantic Layer → Metric Views → ปลายทาง 3 แบบ
- **ข้อความสำคัญ:** "Revenue = same meaning everywhere" และ "Define metrics once, use everywhere."

**สิ่งที่ภาพเพิ่มจากข้อความ:** ตัวอย่างที่จับต้องได้ของแต่ละชั้น (Revenue สองบริบท, Customer → Order → Product) และปลายทางสามแบบของ metric ส่วนโพสต์เพิ่มประโยค "AI scales confusion vs understanding" และวางเรื่องนี้เป็นตอนที่ 5 ของซีรีส์ Harness Engineering & Context

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| Databricks Metric Views นิยาม metric ครั้งเดียว ใช้ได้หลายที่ | ✅ ยืนยัน — YAML ใน Unity Catalog, แยก measure จาก dimension, เรียกด้วย `MEASURE()`, สถานะ Public Preview | ต้นทาง: [Databricks docs — Metric views](https://docs.databricks.com/aws/en/metric-views), [Azure Databricks — Metric views](https://learn.microsoft.com/azure/databricks/metric-views) |
| semantic layer เป็นมาตรฐานกลางข้ามเครื่องมือได้ (ไม่ได้อยู่ในต้นฉบับ เพิ่มเติม) | ✅ ยืนยัน — OSI เปิดตัว 23 ก.ย. 2025 โดย Snowflake, Salesforce, dbt Labs และอื่น ๆ; Databricks ไม่ได้เป็นผู้ก่อตั้งแต่เข้าร่วมภายหลัง (แหล่งรอง); รายงานว่าย้ายไปอยู่ใต้ Apache ในชื่อ Apache Ossie (Incubating) | สื่อ: [SiliconANGLE](https://siliconangle.com/?p=712261), [Tableau blog](https://www.tableau.com/blog/ending-semantic-drift-unified-business-logic-foundation), [dbt — OSI spec updates](https://www.getdbt.com/blog/the-osi-spec-updates) |
| ไม่มีความหมายร่วม AI ขยายความสับสน | ⚠️ ความเห็นของผู้โพสต์ สอดคล้องกับตัวอย่าง AOV ไม่ตรงกันในโน้ต Gold layer แต่ไม่มีข้อมูลวัดผล | — |

### แหล่งอ้างอิง
- โพสต์ LinkedIn "Harness Engineering & Context #5: Meaning for the agent" + infographic (ผู้โพสต์ไม่ระบุในข้อความที่วาง)
- Databricks documentation — Unity Catalog metric views
- ข่าวและบล็อกเรื่อง Open Semantic Interchange (ลิงก์ในตาราง)
