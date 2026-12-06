---
title: ออกแบบ OneLake ด้วย 5 pattern — เริ่มจากผลลัพธ์ ไม่ใช่แผนภาพเดียว
source: How to Design Your OneLake Architecture (post + Microsoft diagram, credit Ofer Ashkenazi) — ผู้โพสต์ไม่ระบุ — LinkedIn; อ้างอิง Microsoft "OneLake Architectural Guidance"
source_date: unknown
captured: 2026-11-11
type: infographic
tags: [#data-architecture, #microsoft-fabric, #onelake, #data-mesh, #data-governance, #enterprise-architecture]
related: [[2026-11-11-medallion-gold-layer-use-case]], [[2026-11-11-eea-part20-capability-maturity-coherence]], [[2026-11-11-ea-stop-enforcing-start-influencing]], [[2026-11-11-ai-enterprise-pilot-to-value-gap]], [[2026-11-11-integration-architecture-design-for-failure]], [[2026-11-12-context-ontology-semantic-layer]], [[2026-11-12-modern-data-platform-meaning-layers]], [[2026-11-12-databricks-medallion-architecture-guide]], [[2026-11-17-self-service-data-platform-ai-agents]], [[2026-11-17-medallion-architecture-three-infographics]], [[2026-12-02-end-to-end-data-mesh-architecture]]
---

# ออกแบบ OneLake ด้วย 5 pattern — เริ่มจากผลลัพธ์ ไม่ใช่แผนภาพเดียว

<!-- ═══ ชั้น 1: สรุปหน้าเดียว (~40 บรรทัด) ═══ -->
## สรุปหน้าเดียว

**แก่นในประโยคเดียว:** OneLake ไม่ได้แปลว่าต้องย้ายข้อมูลทุกอย่างมาไว้ที่เดียว แต่คือการทำฐานร่วมให้ข้อมูลที่กระจายอยู่หลายที่ถูกเข้าถึง ปรับให้พร้อมใช้ มีเจ้าของ ใช้งาน และแชร์ได้ภายใต้กติกาเดียว โดยเลือกผสม pattern ตามผลลัพธ์ที่องค์กรต้องการ

**ภาพเปรียบ:** ห้องสมุดมหาวิทยาลัยที่มีหลายคณะ หนังสือยังอยู่ห้องสมุดคณะของใครของมัน แต่ค้นได้จากแคตตาล็อกเดียว (เข้าถึงร่วม) ทุกห้องสมุดลงทะเบียนหนังสือด้วยมาตรฐานเดียวกัน (กติกากลาง) แต่ละคณะเลือกและดูแลหนังสือของตัวเอง (เจ้าของตาม domain) และยืมระหว่างห้องสมุดได้ (แชร์ข้ามองค์กร) ไม่มีใครต้องขนหนังสือทั้งหมดมารวมตึกเดียว (ภาพเปรียบ ใช้อธิบายกลไก)

**จำ 3 ข้อ**
1. **เริ่มจากผลลัพธ์** — architecture มาจากการผสม 5 pattern ที่ตอบผลลัพธ์ที่ต้องการ ไม่ใช่ลอก reference diagram ภาพเดียว
2. **เชื่อมก่อนย้าย** — ใช้ virtualization (shortcut) ก่อน แล้ว copy (mirroring/pipeline) เฉพาะเมื่อต้องการ performance, isolation หรือนำไปใช้ต่อ
3. **แบ่งเจ้าของ กติกาเดียว** — ให้ domain เป็นเจ้าของข้อมูล (data mesh) แต่ security, quality, การค้นหา และสิทธิ์ใช้ governance กลาง ส่วน medallion คือเส้นทางมาตรฐานจากข้อมูลดิบไปเป็นข้อมูลที่เชื่อถือได้

**คำช่วยจำ:** "ผลลัพธ์ก่อนแผนภาพ · เชื่อมก่อนย้าย · แบ่งเจ้าของ กติกาเดียว"
**5 pattern ในคำเดียว:** "ต่อ · กลั่น · แบ่ง · รวม · แชร์"

**ภาพรวมเป็นขั้นตอน:** ① ต่อข้อมูลที่กระจาย (Data Access Unification) → ② กลั่น Bronze → Silver → Gold (Medallion) → ③ แบ่งเจ้าของตาม domain + governance กลาง (Data Mesh) → ④ รวมเครื่องมือใช้งานบนฐานเดียว (Platform Simplification) → ⑤ แชร์ออกนอกองค์กรแบบมีกติกา (External Data Sharing)

**Think on Your Feet (60–90 วินาที)** — โครง: Problem → Cause → Solution
> พอพูดถึง OneLake คนมักนึกว่าต้องย้ายข้อมูลทั้งองค์กรมาไว้ที่เดียว ผมว่ามีสามเรื่องที่ควรคิดใหม่ครับ
> **ปัญหา** คือข้อมูลองค์กรอยู่กระจาย ทั้ง SAP, Dynamics, SharePoint, S3, Snowflake, Databricks และพาร์ตเนอร์ภายนอก ที่ผ่านมาเราแก้ด้วยการสร้าง pipeline และ copy เพิ่มไปเรื่อย ๆ
> **สาเหตุ** คือเราเริ่มจากแผนภาพ ไม่ได้เริ่มจากผลลัพธ์ เลยได้ทั้งสำเนาซ้ำ เครื่องมือซ้ำ และทีมกลางที่กลายเป็นคอขวด
> **ทางแก้** ตามแนวทางของ Microsoft มีห้า pattern ให้ผสมกันตามผลลัพธ์ คือ ต่อ กลั่น แบ่ง รวม แชร์ ต่อข้อมูลแบบไม่ copy ก่อน กลั่นด้วย medallion แบ่งให้ domain เป็นเจ้าของแต่ใช้กติกาเดียว รวมเครื่องมือไว้บนฐานเดียว และแชร์ให้พาร์ตเนอร์โดยไม่ต้องส่งไฟล์
> ดังนั้นคำถามแรกไม่ใช่ "ย้ายอะไรเข้า OneLake" แต่คือ "องค์กรอยากได้ผลลัพธ์ข้อไหนก่อน"

**ทำพรุ่งนี้ได้เลย:** เขียนรายการข้อมูลสำคัญ 5 ชุดขององค์กร แล้วระบุแต่ละชุดว่าอยู่ที่ไหน ใครเป็นเจ้าของ ตอนนี้ถูก copy กี่ที่ และควรใช้ shortcut หรือ copy

**⚠️ ข้อควรระวัง:** นี่คือแนวทางของผู้ขาย (Microsoft) ต้องชั่งเรื่อง lock-in และค่า capacity เอง · ยังไม่ได้เปิดเอกสาร guidance ฉบับทางการ ชื่อ pattern 1–3 ยืนยันจากแหล่งรอง ส่วน 4–5 มาจากภาพ · external data sharing ยังมีสถานะ preview ในเอกสาร Microsoft Learn

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## คำถามที่เรื่องนี้ตอบ และทำไมสำคัญตอนนี้
- **คำถาม:** OneLake ช่วยองค์กรจัดระเบียบ กำกับ ประมวลผล และแชร์ข้อมูลที่กระจายอยู่หลายแพลตฟอร์มได้อย่างไร
- **ทำไมสำคัญตอนนี้:** องค์กรไทยที่ใช้ Microsoft 365 และ Power BI อยู่แล้วกำลังถูกเสนอ Fabric ถ้าไม่มีกรอบคิด จะกลายเป็นการย้ายข้อมูลเข้าอีกที่หนึ่งแล้วเพิ่มสำเนาอีกชุด ขณะที่ AI (Copilot, data agent) ต้องการข้อมูลที่หาได้และมีกติกาชัด (ความเห็น)

## ต้นฉบับพูดว่า vs ตีความ
| ต้นฉบับพูดว่า | เราตีความว่า |
|---|---|
| คำถามสำคัญไม่ใช่ "lake เดียว" แต่คือจัดการข้อมูลที่กระจายอย่างไร | OneLake คือชั้นเชื่อม ไม่ใช่โครงการย้ายข้อมูล |
| เป้าหมายไม่ใช่ย้ายทุกอย่าง แต่สร้างฐานร่วมให้เชื่อมและพัฒนาต่อได้ | ตรงกับหลัก "ฐานเดียว ต่างจังหวะ" ของ EA |
| Pattern 1 เน้น virtualization แทน pipeline และ copy | ลดต้นทุนการย้าย แต่ต้องยอมรับเรื่อง latency และค่าใช้จ่ายข้ามคลาวด์ (อนุมาน) |
| ทีมข้อมูลกลางกลายเป็นคอขวด จึงให้ domain เป็นเจ้าของ แต่ governance ใช้ร่วม | ความเป็นอิสระต้องมาพร้อมกติกากลาง ไม่อย่างนั้นจะกลับไปกระจัดกระจายเหมือนเดิม |
| guidance ไม่ลดทุกอย่างเหลือ reference diagram เดียว แต่เริ่มจากผลลัพธ์ | ใช้ 5 ผลลัพธ์นี้เป็น checklist คุยกับลูกค้าได้เลย |
| OneLake ควรเป็นมากกว่า storage ของ Fabric | ข้อความนี้มาจากฝั่งที่ได้ประโยชน์จาก Fabric ต้องอ่านแบบมีวิจารณญาณ (ความเห็น) |

## หลักการสำคัญ
1. **ผลลัพธ์กำหนด pattern** — ไม่มี architecture เดียวที่ใช้ได้กับทุกองค์กร
2. **เชื่อมก่อนย้าย** — copy ทุกชุดคือต้นทุน ความเสี่ยง และตัวเลขที่อาจไม่ตรงกัน
3. **ชั้นประมวลผลต้องเป็นมาตรฐาน** — ทุก domain ใช้เส้นทาง Bronze → Silver → Gold แบบเดียวกัน จึงเทียบและเชื่อถือกันได้
4. **แบ่งเจ้าของแต่ใช้กติกาเดียว** — คนที่รู้ข้อมูลดีที่สุดคือ domain แต่ security และ quality ต้องไม่ขึ้นกับแต่ละทีม
5. **ลดจำนวนแพลตฟอร์ม** — แพลตฟอร์มที่แยกกันเพิ่มการย้ายข้อมูลและงานดูแล
6. **แชร์แบบมีกติกาแทนส่งไฟล์** — ไฟล์ export ที่ส่งออกไปแล้ว ควบคุมหรือเพิกถอนไม่ได้

## เฟรมเวิร์ก
| Pattern | ผลลัพธ์ | วิธีใน Fabric (จากภาพ/เอกสาร) | คำถามที่ต้องตอบ |
|---|---|---|---|
| ① Data Access Unification | เข้าถึงข้อมูลที่กระจายได้จากที่เดียว | shortcut (ADLS, S3, GCS, Dataverse) และ mirroring (เช่น Snowflake, Azure Databricks) | ชุดไหนพอแค่ shortcut ชุดไหนต้อง copy |
| ② Medallion Architecture (operating mode) | ประมวลผลแบบมาตรฐาน | RTI, Data Factory, Analytics → Bronze (Raw) → Silver (Refined) → Gold (Certified) | Gold ของเราพร้อมให้ใคร ([[2026-11-11-medallion-gold-layer-use-case]]) |
| ③ Data Mesh with Governance | domain เป็นเจ้าของ กติกากลาง | Domain A–D เชื่อมกันผ่าน shortcut | domain ไหนพร้อมเป็นเจ้าของ และกติกากลางมีอะไรบ้าง |
| ④ Platform Simplification | ลดแพลตฟอร์มซ้ำ | Power BI, Data Agent, M365, Microsoft Foundry, Applications บนฐานเดียว | เครื่องมือไหนซ้ำซ้อนและเลิกได้ |
| ⑤ External Data Sharing | แชร์ข้ามองค์กรแบบมีกติกา | แชร์ไปยัง Fabric tenant อื่น, Snowflake, Databricks | ใครรับข้อมูล และฝั่งรับใช้กติกาอะไร |

ศูนย์กลางของภาพ: **OneLake + Copilot + Governance** ซึ่งแสดงว่า AI และ governance ถูกวางเป็นความสามารถกลาง ไม่ใช่ส่วนเสริมของแต่ละ pattern

## วิเคราะห์ 5 มุม
### Business
- ลดต้นทุนสำเนาข้อมูลและ pipeline ซ้ำ
- แชร์ข้อมูลกับคู่ค้าได้เร็วขึ้น เช่น ข้อมูลสต็อกให้ supplier
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: โครงการข้อมูลใหม่เริ่มได้ในสัปดาห์ ไม่ใช่รอทำ pipeline หลายเดือน (ความเห็น)

### Process
- ทุก dataset ใหม่ต้องตัดสินว่าจะ shortcut หรือ copy และบันทึกเหตุผลไว้
- domain ปล่อย data product ผ่านขั้นตอนรับรองเดียวกัน
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: จำนวนสำเนาของข้อมูลชุดเดียวกันลดลง

### People
- บทบาทใหม่: data owner และ data product owner ฝั่งธุรกิจ ส่วนทีมกลางเปลี่ยนเป็นทีมดูแลแพลตฟอร์มและกติกา
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: คำขอข้อมูลไม่ไปกองอยู่ที่ทีมกลางทีมเดียว

### Technology
- shortcut และ mirroring ช่วยลดการ copy แต่ต้องดู performance และสิทธิ์ข้ามแหล่ง
- governance ไม่ข้าม tenant ให้เอง ฝั่งรับต้องใช้กติกาของตัวเอง
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: Copilot หรือ data agent ค้นข้อมูลที่รับรองแล้วได้จากที่เดียว

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| OneLake | data lake เชิงตรรกะหนึ่งเดียวของ Microsoft Fabric ต่อหนึ่ง tenant | แคตตาล็อกกลางที่ค้นหนังสือได้ทุกห้องสมุด | ลดการสร้าง lake แยกต่อโครงการ | ทุก workspace ใน Fabric เก็บข้อมูลใน OneLake | คิดว่าต้องย้ายข้อมูลทุกอย่างเข้ามา |
| Shortcut / Data virtualization | ลิงก์ไปยังข้อมูลที่อยู่ที่อื่น โดยไม่ copy | ทางลัดบนเดสก์ท็อปที่ชี้ไปยังไฟล์จริง | เริ่มใช้ข้อมูลได้เร็ว ไม่ต้องทำ pipeline | shortcut ไป S3 หรือ ADLS | ข้ามคลาวด์อาจช้าและมีค่าส่งข้อมูลออก (อนุมาน) |
| Mirroring | ทำสำเนาข้อมูลจากฐานข้อมูลภายนอกเข้า OneLake แบบต่อเนื่อง | ถ่ายเอกสารฉบับที่อัปเดตตามต้นฉบับ | ได้ performance และแยกภาระจากระบบต้นทาง | mirror Snowflake หรือ Azure Databricks | ยังเป็นสำเนา ต้องมีกติกาความสด |
| Data mesh | ให้ domain ธุรกิจเป็นเจ้าของและปล่อยข้อมูลเป็น "ผลิตภัณฑ์" ภายใต้ governance ร่วม | ห้องสมุดแต่ละคณะดูแลหนังสือตัวเอง แต่ลงทะเบียนมาตรฐานเดียว | ลดคอขวดของทีมกลาง | domain ขาย, ซัพพลายเชน, การเงิน | แบ่งเจ้าของโดยไม่มีกติกา = กลับไปเป็น silo |
| Data product | ชุดข้อมูลที่มีเจ้าของ คำอธิบาย คุณภาพ และสิทธิ์ใช้ชัดเจน | หนังสือที่ลงทะเบียนครบ ยืมได้จริง | ทีมอื่นใช้ได้โดยไม่ต้องถามเจ้าของทุกครั้ง | "ยอดขายรายวันที่รับรองแล้ว" ของ domain ขาย | ตั้งชื่อว่า product แต่ไม่มี owner |
| Federated governance | กติกากลางที่ทุก domain ใช้ร่วม แต่บังคับใช้แบบกระจาย | มาตรฐานลงทะเบียนหนังสือของทุกห้องสมุด | ความเป็นอิสระที่ไม่ทำให้ข้อมูลแตกกระจาย | นโยบายสิทธิ์ การจัดชั้นความลับ คุณภาพขั้นต่ำ | ร่างกติกาแต่ไม่มีเครื่องมือบังคับใช้ |
| External data sharing | แชร์ข้อมูลข้าม Fabric tenant โดยฝั่งรับได้ shortcut ไม่ใช่สำเนา | ยืมหนังสือระหว่างห้องสมุด | แทนการส่งไฟล์ export ให้คู่ค้า | แชร์ข้อมูลสต็อกให้ supplier | governance ไม่ตามไปฝั่งรับ (สถานะ preview) |

คำที่มีแล้ว: [[glossary#Medallion architecture]] — ในภาพ Gold มีป้าย "Certified" คือรับรองแล้ว · [[glossary#Gold layer]] · [[glossary#Shared enterprise foundations]] — OneLake คือฐานกลางในชั้นข้อมูล · [[glossary#Governance as a Service / Shift-left]] — federated governance ที่ทำได้ดีคือบริการ ไม่ใช่ด่าน · [[glossary#Shadow IT]] — ถ้าแชร์อย่างเป็นทางการยาก คนจะกลับไปส่งไฟล์ Excel

## ต้องใช้ AI ร่วมด้วยไหม
- **คำตอบสั้น:** ตัว architecture ไม่ต้องใช้ AI แต่ภาพวาง Copilot ไว้ตรงกลาง และ pattern ④ มี Data Agent และ Foundry ข้อมูลที่ต่อ กลั่น และมีเจ้าของแล้ว คือสิ่งที่ทำให้ AI ตอบได้ถูก (ความเห็น)

| งาน | AI ช่วยได้ไหม | เงื่อนไข |
|---|---|---|
| ค้นหาข้อมูลที่มีอยู่ ("มีข้อมูลยอดขายรายสาขาไหม") | ช่วยได้ | ต้องมีคำอธิบายและเจ้าของใน catalog |
| ถามคำถามธุรกิจด้วยภาษาคน (data agent) | ช่วยได้ | ใช้กับ Gold ที่รับรองแล้ว ไม่ใช่ Bronze |
| ตัดสินว่าข้อมูลใครเป็นเจ้าของ หรือแชร์ให้ใคร | ไม่ควร | เป็นการตัดสินใจทางธุรกิจและกฎหมาย (PDPA) |

- **สัญญาณว่าใช้ผิดทาง:** ให้ AI เข้าถึงข้อมูลทั้ง lake โดยไม่มีสิทธิ์ระดับ domain, AI ตอบจากสำเนาที่ไม่อัปเดต

## มุมวิพากษ์
- **ผลประโยชน์ทับซ้อน:** เป็นแนวทางของ Microsoft ซึ่งต้องการให้ Fabric เป็นศูนย์กลาง ทั้งที่องค์กรอาจใช้ Databricks หรือ Snowflake เป็นแกนอยู่แล้ว
- **ต้นทุน:** โพสต์ไม่พูดถึงค่า capacity ของ Fabric และค่าส่งข้อมูลข้ามคลาวด์ (ความเห็น)
- **data mesh ต้องการความพร้อมขององค์กร:** ถ้า domain ยังไม่มีคนดูแลข้อมูล การกระจายความเป็นเจ้าของจะสร้างงานที่ไม่มีใครทำ
- **virtualization ไม่ได้ฟรี:** shortcut ข้ามคลาวด์อาจช้ากว่าข้อมูลใน OneLake และระบบต้นทางต้องรับภาระการอ่าน (แหล่งรอง)
- **ข้อดีที่ควรยอมรับ:** การเริ่มจากผลลัพธ์แทนแผนภาพเดียว ใช้ได้กับทุกแพลตฟอร์ม ไม่ใช่เฉพาะ Fabric

## นำไปใช้
### จากหลักการสู่การปฏิบัติ
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง | ตัวชี้วัด (baseline) |
|---|---|---|---|
| เลือกผลลัพธ์ 1–2 ข้อแรกจาก 5 pattern | CDO / หัวหน้า data platform + EA | เลือกทั้ง 5 พร้อมกันจนไม่จบ · ไม่ทำ = ย้ายข้อมูลโดยไม่มีเป้า | จำนวน use case ที่ใช้ข้อมูลผ่านฐานใหม่ (ต้องวัด baseline ก่อน) |
| กติกา "shortcut ก่อน copy" | data architect | performance ไม่พอ · ไม่ทำ = สำเนาซ้ำเพิ่มทุกโครงการ | จำนวนสำเนาของข้อมูลหลัก (ต้องนับ baseline ก่อน) |
| เลือก domain นำร่องสำหรับ data mesh | ผู้บริหาร domain นั้น (เช่น ซัพพลายเชน) | domain ไม่มีคนดูแล · ไม่ทำ = ทีมกลางเป็นคอขวดต่อไป | เวลาตั้งแต่ขอข้อมูลถึงได้ใช้ |
| เปลี่ยนการส่งไฟล์ให้คู่ค้าเป็นการแชร์แบบมีกติกา | เจ้าของความสัมพันธ์คู่ค้า + security | ข้อมูลรั่ว, ฝั่งรับไม่มี governance · ไม่ทำ = ไฟล์หลุดควบคุมไม่ได้ | จำนวนไฟล์ export ต่อเดือน |

- **ตัวอย่างในบริบทของเรา (ตัวอย่างประกอบ):** ผู้ผลิตเครื่องดื่มรายใหญ่ในไทย ข้อมูลขายและบัญชีอยู่ใน SAP, ข้อมูลเครื่องจักรอยู่ใน data lake บนคลาวด์, รายงานกระจายอยู่ใน SharePoint และ Excel, ทีม data science ใช้ Databricks และส่งไฟล์ยอดขายให้ distributor ทุกสัปดาห์ แนวทางคือ shortcut ข้อมูลเครื่องจักรแทนการ copy (①), ทำ medallion ให้ข้อมูลขาย (②), ให้ domain ซัพพลายเชนเป็นเจ้าของข้อมูลสต็อก (③), ให้ Power BI และ data agent ใช้ Gold ชุดเดียว (④) และเปลี่ยนไฟล์ที่ส่ง distributor เป็นการแชร์แบบมีกติกา (⑤) ทั้งหมดนี้ไม่ต้องเริ่มพร้อมกัน

**คำถามสำหรับที่ประชุม (คุยกับลูกค้าที่กำลังพิจารณา Fabric)**
1. ใน 5 ผลลัพธ์นี้ ข้อไหนเจ็บที่สุดตอนนี้
2. ข้อมูลหลักชุดเดียวกันถูก copy อยู่กี่ที่ และใครเป็นเจ้าของแต่ละสำเนา
3. ทีมข้อมูลกลางใช้เวลาตอบคำขอข้อมูลนานแค่ไหน
4. วันนี้ส่งข้อมูลให้คู่ค้าด้วยวิธีไหน และเพิกถอนสิทธิ์ได้ไหม
5. ถ้าไม่ใช้ Fabric ผลลัพธ์ข้อไหนที่แพลตฟอร์มเดิมทำได้อยู่แล้ว

## เล่าต่อ
**คำถามที่คนฟังอาจถาม + แนวตอบ**
- ถาม (เข้าใจ): OneLake ต่างจาก data lake ทั่วไปยังไง → ตอบ: เป็น lake เชิงตรรกะหนึ่งเดียวต่อ tenant และเชื่อมข้อมูลภายนอกด้วย shortcut ได้ จุดเด่นคือเชื่อมโดยไม่ต้องย้ายทั้งหมด
- ถาม (ท้าทาย): เราใช้ Databricks อยู่แล้ว ต้องย้ายไหม → ตอบ: ไม่จำเป็น ภาพนี้เองก็แสดง Databricks ทั้งเป็นแหล่งข้อมูลและปลายทางการแชร์ คำถามคือผลลัพธ์ข้อไหนที่ยังทำไม่ได้ ผมยังไม่ได้เทียบต้นทุนจริงระหว่างสองแพลตฟอร์ม
- ถาม (ท้าทาย): data mesh เหมาะกับองค์กรไทยไหม → ตอบ: เหมาะกับองค์กรที่ domain มีคนดูแลข้อมูลจริง ถ้ายังไม่มี ให้เริ่มจาก domain นำร่องเดียว และให้ทีมกลางดูแลกติกาไปก่อน
- ถาม (เริ่มยังไง): เริ่มที่ pattern ไหน → ตอบ: ส่วนใหญ่เริ่มที่ ① กับ ② คือต่อข้อมูลสำคัญแล้วกลั่นให้มี Gold หนึ่งชุดที่ธุรกิจใช้จริง ส่วน ③ และ ⑤ ทำเมื่อมีเจ้าของและกติกาพร้อม

## ทบทวนความจำ
ทบทวนวันที่ 1, 3, 7, 30 — ปิดคำตอบแล้วลองตอบเอง (คำถามชุดนี้ถูกคัดลอกไปที่ [[review]] ด้วย)
1. ถาม: 5 pattern ของ OneLake คืออะไร → ตอบ: Data Access Unification · Medallion · Data Mesh with Governance · Platform Simplification · External Data Sharing ("ต่อ กลั่น แบ่ง รวม แชร์")
2. ถาม: ทำไมไม่ควรเริ่มจาก reference diagram → ตอบ: แต่ละองค์กรต้องการผลลัพธ์ต่างกัน architecture ควรมาจากการผสม pattern ที่ตอบผลลัพธ์นั้น
3. ถาม: เมื่อไหร่ใช้ shortcut เมื่อไหร่ copy → ตอบ: shortcut เมื่อการเข้าถึงแบบเสมือนเพียงพอ copy/mirroring เมื่อต้องการ performance, isolation หรือนำไปใช้ต่อ
4. ถาม: data mesh ต่างจากต่างคนต่างทำยังไง → ตอบ: domain เป็นเจ้าของ แต่ security, quality, การค้นหา และสิทธิ์ใช้ governance กลาง
5. ถาม: ข้อควรระวังของ external data sharing → ตอบ: governance ไม่ตามไปฝั่งรับ ฝั่งรับต้องใช้กติกาของตัวเอง และสถานะยังเป็น preview

## เชื่อมโยง
- [[2026-11-11-medallion-gold-layer-use-case]] — pattern ② คือ medallion ภาพนี้ติดป้าย Gold ว่า "Certified" ซึ่งยังต้องตอบคำถามว่ารับรองให้ใครใช้ทำอะไร
- [[2026-11-11-eea-part20-capability-maturity-coherence]] — OneLake คือฐานกลางในชั้นข้อมูล แต่ละ domain โตคนละจังหวะได้ แต่ใช้ฐานและกติกาเดียว
- [[2026-11-11-ea-stop-enforcing-start-influencing]] — federated governance ที่ดีคือ Governance as a Service ไม่ใช่ทีมกลางที่คอยอนุมัติทุกคำขอ
- [[2026-11-11-ai-enterprise-pilot-to-value-gap]] — Copilot และ data agent จะได้ผลเมื่อข้อมูลถูกต่อ กลั่น และมีเจ้าของแล้ว ไม่อย่างนั้นจะติด pilot
- **[[2026-11-11-integration-architecture-design-for-failure]]:** OneLake รวมข้อมูลเพื่อวิเคราะห์ ส่วน integration architecture เชื่อมระบบเพื่อทำธุรกรรม
- **[[2026-11-12-context-ontology-semantic-layer]]:** domain ใน data mesh ประกาศความหมายของข้อมูลผ่าน semantic layer
- **[[2026-11-12-modern-data-platform-meaning-layers]]:** โน้ตสรุปห้าชั้นของ data platform ที่ medallion เป็นแกนตั้ง
- **[[2026-11-12-databricks-medallion-architecture-guide]]:** Lakehouse Federation ของ Databricks ใกล้กับ shortcut ของ OneLake
- [[2026-11-17-self-service-data-platform-ai-agents]] — ภาพ self-service วาด data mesh เป็นชั้นของสถาปัตยกรรม
- [[2026-11-17-medallion-architecture-three-infographics]] — pattern "กลั่น" คือ medallion ส่วน "แบ่ง" คือ mesh ในภาพ 3
- [[2026-12-02-end-to-end-data-mesh-architecture]] — Fabric domains และ OneLake เป็นทางหนึ่งในการทำ mesh บน Microsoft

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->
## ภาคผนวก
### ข้อความจากภาพ
**แหล่งภาพ:** แผนภาพของ Microsoft (โลโก้ Fabric, OneLake) ที่โพสต์ให้เครดิต Ofer Ashkenazi ไม่มีลายน้ำผู้สร้าง

#### ศูนย์กลาง
- **OneLake** · **Copilot** · **Governance**

#### Pattern 1: Data Access Unification (ซ้าย)
- AWS S3 · Microsoft Dynamics 365 (ตัวอักษรถูกตัดเป็น "Dynamics 3I") · SharePoint + ไอคอนเอกสาร · Database · Azure Data Lake Storage · Snowflake · Databricks
- ลูกศรจากทุกแหล่งชี้เข้า OneLake

#### Pattern 2: Medallion Architecture (operating mode) (บนซ้าย)
- เครื่องมือ: RTI · Data Factory · Analytics (ลูกศรเส้นประชี้ลงไปที่แต่ละชั้น)
- **Bronze (Raw) → Silver (Refined) → Gold (Certified)** · โลโก้ Fabric
- ลูกศรชี้ลงไปที่ OneLake

#### Pattern 3: Data mesh Architecture With Governance (บนขวา)
- Domain A · Domain B · Domain C · Domain D เป็นวงรีเส้นประซ้อนเป็นวง เชื่อมกันด้วยไอคอนลิงก์ (อนุมาน: แทน shortcut)
- ลูกศรชี้ลงไปที่ OneLake

#### Pattern 4: Platform simplification (across AI, BI, Analytics and apps) (ขวา)
- Applications · Power BI · Data Agent · M365 · Microsoft Foundry

#### Pattern 5: External data sharing (ขวาล่าง)
- Other customers Fabric tenants · Snowflake · Databricks (แต่ละรายการมีไอคอนอาคารนำหน้า = องค์กรอื่น)

**การจัดกลุ่มในภาพ:**
| ตำแหน่ง | กลุ่ม | ความหมาย |
|---|---|---|
| ซ้าย (ลูกศรเข้า) | Pattern 1 | ข้อมูลเข้ามา |
| บน (ลูกศรลง) | Pattern 2, 3 | วิธีจัดการข้อมูลภายใน |
| ขวา (ลูกศรออก) | Pattern 4, 5 | ข้อมูลออกไปใช้งานและแชร์ |
| กลาง | OneLake + Copilot + Governance | ฐานร่วม |

### โครงสร้างภาพ
- **ประเภทโครง:** hub-and-spoke ซ้ายเข้า ขวาออก บนคือวิธีจัดการ
- **ความสัมพันธ์:** ทุก pattern ผ่านศูนย์กลางเดียว ไม่มีลำดับบังคับระหว่าง pattern
- **ลำดับการอ่าน:** Pattern 1 (ซ้าย) → 2, 3 (บน) → OneLake (กลาง) → 4, 5 (ขวา)
- **ข้อความสำคัญ:** OneLake อยู่ตรงกลางคู่กับ Governance และ Copilot

**สิ่งที่ภาพเพิ่มจากข้อความ:** ภาพแสดงชื่อเครื่องมือจริงในแต่ละ pattern (RTI, Data Factory, Data Agent, Microsoft Foundry) และติดป้าย Gold ว่า "Certified" ซึ่งโพสต์ไม่ได้พูด และแสดงว่า Snowflake กับ Databricks อยู่ได้ทั้งฝั่งแหล่งข้อมูลและฝั่งแชร์

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| Microsoft มี OneLake Architectural Guidance ที่แบ่งเป็น 5 pattern | ⚠️ ยังไม่ได้ตรวจกับเอกสารทางการ — แหล่งรองยืนยันชื่อ pattern 1–3 ส่วน 4–5 มาจากภาพ | แหล่งรอง: [Level Up Coding (member-only)](https://levelup.gitconnected.com/one-lake-five-patterns-rethinking-the-enterprise-data-foundation-fdff863a9436); เปิด [Fabric blog](https://blog.fabric.microsoft.com/blog/building-common-data-architectures-with-onelake-in-microsoft-fabric) ไม่ได้ (403) |
| OneLake เชื่อมข้อมูลด้วย virtualization (shortcut) โดยไม่ copy | ✅ ยืนยัน — รองรับ ADLS Gen2, Amazon S3, S3-compatible, GCS, Dataverse | ต้นทาง: [Microsoft Learn — OneLake shortcuts](https://learn.microsoft.com/fabric/onelake/onelake-shortcuts) |
| Snowflake / Databricks เชื่อมเข้า OneLake | ✅ ยืนยัน แต่ส่วนใหญ่ผ่าน mirroring ไม่ใช่ shortcut ตรง | ต้นทาง: [Microsoft Learn — Unify data](https://learn.microsoft.com/en-us/fabric/onelake/unify-data) |
| ใช้ shortcut เมื่อเข้าถึงเสมือนพอ ใช้ mirroring เมื่อต้องการ performance/isolation | ✅ ยืนยัน | ต้นทาง: [Cloud Adoption Framework — unify data platform](https://learn.microsoft.com/azure/cloud-adoption-framework/data/operational-standards-data-processing-standards-unify-data-platform) |
| Medallion เป็นแนวทางที่แนะนำใน Fabric | ✅ ยืนยัน | ต้นทาง: [Microsoft Learn — medallion lakehouse](https://learn.microsoft.com/fabric/onelake/onelake-medallion-lakehouse-architecture) |
| External data sharing แชร์ข้าม tenant แบบมีกติกา | ✅ ยืนยัน — ฝั่งรับได้ shortcut ไม่ใช่สำเนา, admin ต้องเปิดทั้งสองฝั่ง, governance ไม่ตามไปฝั่งรับ, สถานะ preview | ต้นทาง: [Microsoft Learn — External data sharing](https://learn.microsoft.com/fabric/governance/external-data-sharing-overview) |
| Data mesh กระจายความเป็นเจ้าของ + governance ร่วม | ⚠️ ยังไม่ได้ตรวจในรอบนี้ (เป็นแนวคิดที่แพร่หลาย ไม่ได้ตรวจกับต้นฉบับ) | — |

### แหล่งอ้างอิง
- โพสต์ LinkedIn "How to Design Your OneLake Architecture" (ผู้โพสต์ไม่ระบุในข้อความที่วาง, ให้เครดิต Ofer Ashkenazi)
- Microsoft Learn — OneLake shortcuts; Unify data; Medallion lakehouse architecture; External data sharing (ลิงก์ด้านบน)
- Microsoft Cloud Adoption Framework — Unify data platform (ลิงก์ด้านบน)
