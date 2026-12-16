---
title: Analytics engineering 11 คำ — ข้อมูลอยู่ไหน ไหลอย่างไร ทำให้เชื่อได้ และอะไรพังเมื่อรันทุกวัน
source: Give Me 17 Minutes and I'll Teach You Analytics Engineering — Lorenzo (ช่อง Lore So What) — YouTube https://www.youtube.com/watch?v=Rh3874xhWpk
source_date: 2026-12-02
captured: 2026-12-08
type: youtube
tags: [#analytics-engineering, #dbt, #data-modelling, #data-quality, #semantic-layer]
related: [[2026-12-08-analytics-engineering-six-skills]], [[2026-12-08-how-data-lineage-works-net-revenue]], [[2026-12-03-etl-elt-dbt-what-changed]], [[2026-12-04-data-stack-one-order-journey]], [[2026-12-08-data-modelling-18-patterns-six-families]], [[2026-12-13-nvidia-auto-ontology-hands-on]]
---

# Analytics engineering 11 คำ — ข้อมูลอยู่ไหน ไหลอย่างไร ทำให้เชื่อได้ และอะไรพังเมื่อรันทุกวัน

**Infographic:** [2026-12-08-analytics-engineering-eleven-concepts-infographic.html](../assets/2026-12-08-analytics-engineering-eleven-concepts-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-08-analytics-engineering-eleven-concepts-infographic.html)

**Replica รวม Lineage + Cleaning + Medallion:** [2026-12-08-lineage-cleaning-medallion-th8.html](../assets/2026-12-08-lineage-cleaning-medallion-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-08-lineage-cleaning-medallion-th8.html)

> **คำถามที่เรื่องนี้ตอบ:** ประกาศรับสมัครงานข้อมูลเขียนว่า dbt, data modeling, orchestration, testing แต่ละคำหมายถึงอะไร และต่อกันเป็นงานเดียวได้อย่างไร

## เข้าใจใน 2 นาที
ผู้บริหารฝ่ายขายของบริษัทค้าปลีกแห่งหนึ่งถามในที่ประชุมว่า "เดือนที่แล้วได้ลูกค้าใหม่กี่ราย" แดชบอร์ดฝ่ายขายบอก 320 ฝ่ายการเงินบอก 270 ฝ่ายการตลาดบอก 410 ไม่มีใครคำนวณผิด แต่ละฝ่ายนับคนละแบบ การตลาดนับทุกคนที่สมัคร ฝ่ายขายนับสัญญาที่เซ็น การเงินนับเมื่อจ่ายบิลแรกแล้ว ประชุมที่ควรคุยเรื่องลูกค้าเลยกลายเป็นเถียงกันว่าเลขไหนถูก (ตัวเลขจากตัวอย่างในคลิป)

แก่นของคลิปคือ analytics engineering เป็นงานทำให้ตัวเลขเดินทางจากระบบต้นทางถึงแดชบอร์ดแบบ **ทุกคนเชื่อได้และไม่ต้องมีคนกดเอง** ผู้พูดเรียงไว้ 11 คำ สามกลุ่ม พื้นฐานสี่คำบอกว่าข้อมูลอยู่ไหนและไหลอย่างไร: data warehouse (ที่เดียวที่ทุกคนมาถาม) · ELT (ดึง โหลดดิบเข้าก่อน แล้วค่อยแปลงในคลัง) · dbt model (หนึ่ง query บันทึกเป็นไฟล์ แล้ว dbt สร้างตารางให้) · ชั้น bronze ดิบ silver สะอาด gold ตอบหนึ่งคำถาม กรอบคิดสองชุดทำให้ใช้ได้และเชื่อได้: star schema (fact ตรงกลาง dimension รอบ ๆ และพูด grain ให้ได้ว่าหนึ่งแถวคืออะไร) กับความเชื่อถือ (test ตรวจทุกครั้งที่สร้างตารางใหม่ และ lineage แผนที่ว่าตารางไหนป้อนตารางไหน) สุดท้ายคือความผิดพลาดสามแบบเมื่อระบบรันทุกวัน แต่ละแบบมีคำแก้หนึ่งคำ

### 3 เรื่องที่ต้องจำ
1. **ที่เดียว โหลดดิบก่อน แล้วกลั่นเป็นชั้น** — เก็บข้อมูลดิบไว้ ล้างใหม่ได้เสมอ และเมื่อเลขผิดก็ไล่ตรวจได้ทีละชั้น · *ในฉากของเรา:* ข้อมูลสมัครสมาชิก สัญญา และบิล โหลดเข้าคลังเดียวแบบดิบ แล้วค่อยทำตารางลูกค้าสะอาดใน silver
2. **บอกให้ได้ว่าหนึ่งแถวคืออะไร แล้วตรวจก่อนใครเห็น** — join ตารางที่ grain ไม่เท่ากัน แถวจะคูณกันและยอดเพิ่มเป็นสองเท่าโดยไม่มี error · *ในฉากของเรา:* ตารางลูกค้าหนึ่งแถวต่อหนึ่งลูกค้า มี test ว่ารหัสลูกค้าไม่ซ้ำและไม่ว่าง
3. **สามความผิดพลาด สามคำแก้** — สร้างใหม่ทั้งหมดทุกเช้า → incremental · ให้คนกดรันเอง → orchestration · แต่ละแดชบอร์ดนิยามเลขเอง → metrics (semantic) layer · *ในฉากของเรา:* "ลูกค้าใหม่" นิยามครั้งเดียวในชั้นกลาง ทั้งสามแดชบอร์ดดึงนิยามเดียวกัน

**คำช่วยจำ:** ที่เดียว-ดิบก่อน-เป็นชั้น · หนึ่งแถวคืออะไร-ตรวจก่อนเห็น · ทำแค่ของใหม่-ไม่ต้องมีคนกด-นิยามครั้งเดียว

### ระวัง
- ชื่อเครื่องมือในคลิป (Snowflake, BigQuery, Databricks, dbt, Airflow) เป็นตัวอย่าง ผู้พูดเองบอกว่าเครื่องมือจะเปลี่ยน แต่แนวคิดอยู่
- คลิปมีช่วงโฆษณาโปรแกรมโค้ชของผู้พูดหลายช่วง เรื่องนักเรียนได้งานเป็นคำเล่าของผู้พูด ตรวจสอบไม่ได้

### เล่าต่อใน 1 นาที
> งาน analytics engineering คือทำให้ตัวเลขเดินจากระบบต้นทางถึงแดชบอร์ด แบบที่ทุกคนเชื่อและไม่มีใครต้องกดเองครับ เริ่มจากเก็บทุกอย่างไว้ที่เดียว โหลดแบบดิบก่อนแล้วค่อยล้างในคลัง เขียนการแปลงเป็นไฟล์ query ที่รันซ้ำได้ แล้วกลั่นเป็นสามชั้น ดิบ สะอาด และตารางเล็กที่ตอบคำถามเดียว ก่อนสร้างตารางต้องพูดได้ว่าหนึ่งแถวคืออะไร มี test ตรวจทุกรอบ และมีแผนที่ว่าตารางไหนป้อนตารางไหน แล้วระวังสามเรื่องเมื่อรันทุกวัน ประมวลผลแค่ของใหม่ ให้เครื่องมือรันตามเวลา และนิยามตัวเลขสำคัญไว้ที่เดียว

### ทำพรุ่งนี้
หยิบแดชบอร์ดที่ผู้บริหารดูบ่อยที่สุดหนึ่งตัว แล้วตอบสามข้อ: ตาราง gold ที่มันอ่าน หนึ่งแถวคืออะไร · มี test อะไรบ้าง · ตัวเลขหลักนิยามไว้ที่แดชบอร์ดหรือที่ชั้นกลาง

---

## เจาะลึก
### โครงของต้นฉบับ
- **เปิด:** ทำไมคำเหล่านี้สำคัญ (สัมภาษณ์งาน และการคุยในที่ทำงาน) · ตัวอย่างเดียวทั้งคลิป: pipeline ข้อมูลเที่ยวบินสดจากหกสนามบินใหญ่ (เช่น Heathrow, Tokyo, Dubai, Sydney) ผ่าน OpenSky Network API · ภาพเปรียบเดียวทั้งคลิป: โรงงานรถยนต์
- **พื้นฐาน 4:** (1) Data warehouse = ตัวอาคารโรงงาน (2) ELT vs ETL = ไม่ประกอบรถบนรถส่งของ (3) dbt + model = คู่มือการประกอบ (4) Bronze / Silver / Gold = ชิ้นส่วนที่มาส่ง · ชิ้นส่วนที่ตรวจและประกอบ · รถในโชว์รูม
- **กรอบ 1 Star schema:** (5) Fact / Dimension (6) Grain
- **กรอบ 2 Trust:** (7) Test สี่แบบ not null · unique · accepted values · relationships = ตรวจคุณภาพก่อนรถออกจากโรงงาน (8) Lineage / DAG = รู้ว่าเบรกล็อตไหนไปอยู่ในรถคันไหน
- **ความผิดพลาด 3:** (9) สร้างใหม่ทั้งหมดทุกวัน → incremental model + backfill (10) รันด้วยมือ → orchestration (Airflow) (11) หนึ่งคำถามสามคำตอบ → metrics / semantic layer
- **ปิด:** เรียนแนวคิดก่อน เครื่องมือจะง่ายขึ้น

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| Load first, clean after | ข้อมูลดิบคือหลักฐาน เก็บไว้เพื่อย้อนแก้และตรวจย้อนหลัง (เรียบเรียง) |
| If you can't say it in one sentence, the table is not designed yet | grain เป็นคำถามแรกในการรีวิวตาราง ก่อนดูโค้ด (ความเห็น) |
| If a person has to remember to run it, it's not really a pipeline | งานที่พึ่งความจำคน คือความเสี่ยงการปฏิบัติงาน ควรอยู่ในทะเบียนความเสี่ยง (ความเห็น) |
| Define each number once in one place | ชั้นนิยามกลางคือฐานของ AI ที่ตอบคำถามธุรกิจ เพราะ agent ต้องได้นิยามเดียวกับคน (อนุมาน เชื่อมกับโน้ต semantic layer เดิม) |

### มุมวิพากษ์
- incremental ไม่ได้ฟรี: ข้อมูลที่แก้ย้อนหลัง (บิลยกเลิก เที่ยวบินล่าช้าแก้เวลา) ต้องมีวิธีจับ ไม่งั้นตารางเพี้ยนเงียบ ๆ คลิปไม่ได้พูดถึง
- semantic layer แก้ได้แค่เทคนิค ส่วนที่ยากคือให้สามฝ่ายตกลงนิยามและมีเจ้าของตัวเลข
- ตัวอย่างโปรเจกต์ใช้ API สาธารณะ ซึ่งใช้ได้เฉพาะงานไม่เชิงพาณิชย์

### นำไปใช้
- **หัวหน้าทีมข้อมูล** · ตัดสินตัวเลขสำคัญ 5 ตัวที่ต้องย้ายไปนิยามในชั้นกลาง · วัดจำนวนแดชบอร์ดที่ยังนิยามเอง (ต้องวัดก่อน)
- **Analytics engineer** · ตัดสิน grain และ test ของทุกตาราง gold · วัดสัดส่วนตาราง gold ที่มี test ครบสี่แบบ
- **เจ้าของงบคลาวด์** · ตัดสินตารางใหญ่ที่ควรเปลี่ยนเป็น incremental · วัดค่าประมวลผลต่อวันก่อนและหลัง

### คนฟังอาจถาม
- *ELT ต่างจาก ETL ตรงไหน* — ลำดับเดียวกันแค่สลับ: ELT โหลดดิบเข้าคลังก่อนแล้วแปลงข้างใน เพราะคลังบนคลาวด์จ่ายตามใช้ ไม่ต้องทิ้งข้อมูลดิบ
- *view กับ table ต่างกันยังไง* — view คือ query ที่รันใหม่ทุกครั้งที่เปิด table คือผลที่เก็บไว้แล้ว
- *ต้องใช้ dbt ไหม* — ไม่จำเป็น แนวคิดคือการแปลงเป็นไฟล์ที่รันซ้ำได้ มี test และ lineage เครื่องมืออื่นก็ทำได้

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Materialization (view / table / incremental) | วิธีที่ dbt สร้างผลของ model ในคลัง: เป็น view ที่รันใหม่ทุกครั้ง เป็นตารางที่สร้างใหม่ทั้งหมด หรือเพิ่มเฉพาะแถวใหม่ | เลือกว่าจะเก็บผลไว้ หรือคำนวณใหม่ทุกครั้ง | กำหนดทั้งความเร็วและค่าคลาวด์ | ตารางเที่ยวบินสองปี เพิ่มเฉพาะเมื่อวาน | ใช้ table สร้างใหม่ทุกเช้ากับข้อมูลที่โตทุกวัน |
| DAG (Directed Acyclic Graph) | แผนภาพลำดับขั้นที่ชี้ทางเดียวและไม่วนกลับ ใช้แสดงว่าตารางไหนต้องสร้างก่อน | แผนที่ลำดับงาน | รู้ว่าแก้ตารางหนึ่งแล้วอะไรพัง | API → bronze → silver → gold → แดชบอร์ด | แก้ตารางโดยไม่ดูว่าใครใช้ต่อ |

**คำที่มีอยู่แล้ว:** [[glossary#Analytics engineering]] · [[glossary#Data warehouse]] · [[glossary#ELT]] · [[glossary#ETL]] · [[glossary#dbt]] · [[glossary#Medallion architecture]] · [[glossary#Star schema (Fact / Dimension)]] · [[glossary#Grain]] · [[glossary#Data test (dbt)]] · [[glossary#Data catalog / Lineage]] · [[glossary#Incremental load]] · [[glossary#Backfill]] · [[glossary#Data orchestration]] · [[glossary#Semantic layer]]

## ทบทวนความจำ
1. ELT ต่างจาก ETL อย่างไร และทำไมเปลี่ยน → โหลดดิบเข้าคลังก่อนแล้วค่อยแปลง เพราะคลังบนคลาวด์เช่าจ่ายตามใช้ ไม่ต้องทิ้งข้อมูลดิบ
2. bronze · silver · gold คืออะไร → ดิบตามที่มาถึง · ล้างแล้ว · ตารางเล็กตอบหนึ่งคำถามธุรกิจ
3. ทำไมต้องบอก grain ก่อนเขียน query → join ตาราง grain ต่างกัน แถวคูณกันและยอดผิดโดยไม่มี error
4. dbt มี test ในตัวสี่แบบอะไร → not null · unique · accepted values · relationships
5. สามความผิดพลาดกับคำแก้ → สร้างใหม่ทั้งหมดทุกวัน → incremental · รันด้วยมือ → orchestration · นิยามเลขในแต่ละแดชบอร์ด → metrics / semantic layer

## เชื่อมโยง
- [[2026-12-08-analytics-engineering-six-skills]] — คลิปก่อนหน้าของช่องเดียวกัน หกทักษะ เน้นนิยามที่ตกลงร่วม
- [[2026-12-08-how-data-lineage-works-net-revenue]] — ขยายคำที่ 8 lineage ด้วยตัวอย่าง Net Revenue
- [[2026-12-03-etl-elt-dbt-what-changed]] — ขยายคำที่ 2–3 ETL vs ELT และ dbt
- [[2026-12-04-data-stack-one-order-journey]] — data stack ทั้งสายผ่านหนึ่งออร์เดอร์ รวม orchestration
- [[2026-12-08-data-modelling-18-patterns-six-families]] — star schema เป็นหนึ่งในหกตระกูล data modelling
- [[2026-12-13-nvidia-auto-ontology-hands-on]] — semantic layer ใน analytics engineering

## ภาคผนวก
### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| dbt มี generic data test ในตัวสี่แบบ: not_null, unique, accepted_values, relationships | ✅ ยืนยัน | dbt docs (ทางการ) https://docs.getdbt.com/docs/build/data-tests |
| OpenSky Network มี REST API ให้ดึงเที่ยวบินขาเข้าตามสนามบิน | ✅ ยืนยัน (ใช้ได้เฉพาะงานวิจัย/การศึกษาที่ไม่เชิงพาณิชย์) | OpenSky REST API docs (ทางการ) https://openskynetwork.github.io/opensky-api/rest.html |
| นักเรียนในโปรแกรมได้สัมภาษณ์/ได้งาน และประกาศงานหกตำแหน่งบน LinkedIn | ⚠️ ผู้พูดเล่า ตรวจไม่ได้ | — |

### แหล่งอ้างอิง
- Lorenzo (Lore So What) — Give Me 17 Minutes and I'll Teach You Analytics Engineering, YouTube, 2 ธ.ค. 2026
- dbt Labs — Add data tests to your DAG (เอกสารทางการ)
- OpenSky Network — REST API documentation

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว:** 11 concepts · 4 core beginner concepts · 2 frameworks (star schema · trust) · 3 mistakes · six major airports · Snowflake · BigQuery · Databricks · dbt (data build tool) · bronze / silver / gold · not null · unique · accepted value · relationships · DAG · incremental model · backfill (past seven days) · Airflow · sales 320 · finance 270 · marketing 410 · ผู้พูด: data analytics lead ประสบการณ์ 9 ปี (Deloitte, Amazon AWS, AI startup)

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `Load first, clean after. If you keep the raw data, you can always clean it again.`
2. `Bronze is raw, silver is clean, and gold answers one question.`
3. `Decide what one row is before you write the query.`
4. `Check the data before anybody sees the number.`
5. `If a person has to remember to run it, it's not really a pipeline.`
6. `Learn the concepts first, and then the tools get much easier.`

**อ้างตรง:** "If a person has to remember to run it, it's not really a pipeline."
**อ้างอิง:** Lorenzo · Give Me 17 Minutes and I'll Teach You Analytics Engineering · YouTube (Lore So What) · 2026-12-02
