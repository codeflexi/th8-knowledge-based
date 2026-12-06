---
title: BPMN 2.0 สำหรับ BA — ภาษาภาพกลางที่ธุรกิจกับ IT อ่านกระบวนการเดียวกันได้
source: infographic "BPMN 2.0 – Business Process Modeling for BAs: Cheat Sheet" + โพสต์ LinkedIn ของ Venkat Kolluri (ผู้สอน BA)
source_date: unknown
captured: 2026-11-18
type: infographic
tags: [#BPMN, #business-analysis, #process-modeling, #requirements, #banking]
related: [[2026-11-16-value-stream-mapping-thai-organizations]], [[2026-11-13-business-capability-value-stream-architecture]], [[2026-11-18-retail-decision-authority-engineering]], [[2026-11-17-decision-models-plus-llms]], [[2026-11-11-how-a-bank-works-interview]], [[2026-11-13-strategy-to-capability-map]], [[2026-11-19-value-stream-in-enterprise-architecture]], [[2026-11-23-gartner-boat-orchestration]], [[2026-12-02-agile-bpm-framework]], [[2026-12-02-as-is-to-be-ai-harness-secure-rag]]
---

# BPMN 2.0 สำหรับ BA — ภาษาภาพกลางที่ธุรกิจกับ IT อ่านกระบวนการเดียวกันได้

**Infographic:** [bpmn-2-cheat-sheet.html](../assets/bpmn-2-cheat-sheet.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

**Replica:** [bpmn-2-cheat-sheet-replica.html](../assets/bpmn-2-cheat-sheet-replica.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

<!-- ═══ ชั้น 1: สรุปหน้าเดียว ═══ -->
## สรุปหน้าเดียว
**แก่นในประโยคเดียว:** BPMN 2.0 เป็นมาตรฐานสัญลักษณ์ของ OMG สำหรับวาดกระบวนการธุรกิจ ใช้สัญลักษณ์ 5 กลุ่ม (event, activity, gateway, flow, swimlane) และ artifact ให้ธุรกิจ IT และทีมทดสอบอ่านแผนภาพเดียวกันได้ BA ใช้วาด AS-IS หาคอขวด ออกแบบ TO-BE แล้วผูกกับ requirement
**ภาพเปรียบ:** แบบสถาปัตย์ของบ้าน ช่างไฟ ช่างประปา และเจ้าของบ้านอ่านแบบเดียวกันได้ เพราะใช้สัญลักษณ์มาตรฐาน ถ้าแต่ละคนวาดด้วยสัญลักษณ์ของตัวเอง แบบก็กลายเป็นภาพที่ต้องมีคนอธิบายทุกครั้ง
**จำ 3 ข้อ**
1. **รูปทรงบอกชนิด** — วงกลม = เหตุการณ์ สี่เหลี่ยมมุมมน = งาน ข้าวหลามตัด = ทางแยก ไม่ต้องเดาจากข้อความ
2. **ใครทำ แยกด้วย pool และ lane** — คนละองค์กร = คนละ pool คุยกันด้วย message flow · คนละหน้าที่ในองค์กรเดียว = lane ต่อกันด้วย sequence flow
3. **วาดเพื่อตัดสินใจ ไม่ใช่เพื่อสวย** — AS-IS → ตั้งคำถามด้วย 4 เลนส์ (จุดตัดสินใจ · การส่งต่อ · ทางยกเว้น · ความติดขัด) → TO-BE → ให้เจ้าของกระบวนการรับรอง → ผูกกับ requirement และ test case
**คำช่วยจำ:** "รูปบอกชนิด · pool บอกองค์กร · วาดเพื่อตัดสินใจ"
**ภาพรวมเป็นขั้นตอน:** เข้าใจ AS-IS → หาผู้เกี่ยวข้อง (pool/lane) → หางานและจุดตัดสินใจ → วาดด้วย BPMN → ตรวจกับผู้เกี่ยวข้อง → ออกแบบ TO-BE
**Think on Your Feet (60–90 วินาที)** — โครง: Problem → Cause → Solution
> เคยไหม ประชุมเรื่องกระบวนการสินเชื่อชั่วโมงหนึ่ง ฝ่ายขายเข้าใจแบบหนึ่ง IT เข้าใจอีกแบบ… ปัญหา requirement ถูกเขียนเป็นข้อความยาว แต่ไม่มีใครเห็นว่างานไหนรองานไหน ใครถืออยู่ ตัดสินใจตรงไหน… สาเหตุ แต่ละคนวาดภาพด้วยสัญลักษณ์ของตัวเอง เหมือนแบบบ้านที่ช่างแต่ละคนอ่านไม่เหมือนกัน… ทางแก้ ใช้ BPMN 2.0 ซึ่งเป็นสัญลักษณ์มาตรฐาน วงกลมคือเหตุการณ์ สี่เหลี่ยมคืองาน ข้าวหลามตัดคือจุดตัดสินใจ แยกองค์กรด้วย pool แยกหน้าที่ด้วย lane แล้วให้เจ้าของกระบวนการเซ็นรับ… กระบวนการที่ทีมคุณเถียงกันบ่อยที่สุด มีแผนภาพที่ทุกคนยอมรับอยู่หรือยัง
**ทำพรุ่งนี้ได้เลย:** เลือกกระบวนการเดียวที่มีปัญหา วาด AS-IS ด้วยสัญลักษณ์ไม่เกิน 10 แบบ (start, end, task, exclusive gateway, sequence flow, message flow, pool, lane) แล้วนัดเจ้าของกระบวนการตรวจ 30 นาที
**⚠️ ข้อควรระวัง:** ตัวอย่างสินเชื่อในภาพวาด ลูกค้ากับธนาคารเป็น lane ในแผนภาพเดียวและต่อด้วย sequence flow ซึ่งผิดหลัก BPMN ควรเป็น 2 pool ที่คุยกันด้วย message flow · สัญลักษณ์ call activity ในภาพ (ไอคอนเฟือง) ผิด สเปกใช้ขอบหนา

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## ต้นฉบับพูดว่า vs ตีความ
**ตอบคำถาม:** BA ต้องรู้อะไรเรื่อง BPMN 2.0 เพื่ออธิบายกระบวนการซับซ้อนเป็นภาพ · **ทำไมตอนนี้:** งาน automation, workflow และ AI agent ต้องการกระบวนการที่เขียนชัดพอให้เครื่องอ่านได้ BPMN เป็นทั้งภาพสำหรับคนและรูปแบบไฟล์ที่ระบบ workflow รันได้
| ต้นฉบับพูดว่า | เราตีความว่า |
|---|---|
| BPMN คือภาษาภาพกลางที่ธุรกิจและ IT เข้าใจ | คุณค่าอยู่ที่ "มาตรฐาน" ถ้าวาดแบบไม่ตามสเปก ก็กลับไปเป็นภาพที่ต้องอธิบาย |
| องค์ประกอบหลัก: events, activities, gateways, flows, swimlanes | 80% ของงาน BA ใช้สัญลักษณ์ราว 10 ตัว ไม่ต้องจำทั้งสเปก |
| ขั้นตอน: AS-IS → ผู้เกี่ยวข้อง → งานและการตัดสินใจ → วาด → ตรวจ → TO-BE | ขั้น "ตรวจกับผู้เกี่ยวข้อง" สำคัญที่สุด แผนภาพที่ไม่มีใครรับรองคือความเห็นของ BA |
| ตัวอย่างสินเชื่อดิจิทัล | ตัวอย่างในภาพมีจุดผิดตามสเปก (ดูมุมวิพากษ์) |
| เครื่องมือ: Visio, Lucidchart, Bizagi, Camunda, draw.io, ARIS, BPMN.io | ต่างกันมาก บางตัววาดอย่างเดียว บางตัวรันกระบวนการได้ บางตัวคุม governance ทั้งองค์กร |

## หลักการสำคัญ
1. **ใช้สัญลักษณ์ให้ตรงสเปก** — เพราะคนอ่านอ่านจากรูปทรง ไม่ได้อ่านจากคำอธิบายของ BA
2. **pool คือองค์กร lane คือหน้าที่** — sequence flow ข้าม pool ไม่ได้ ต้องใช้ message flow
3. **ทุกทางแยกต้องมีเงื่อนไข** — ใส่ชื่อบนเส้นออกจาก gateway ทุกเส้น
4. **มีทางจบชัด** — ทุกเส้นทางต้องไปถึง end event รวมทางปฏิเสธ ยกเลิก และหมดเวลา
5. **แยกระดับรายละเอียด** — ภาพรวมสำหรับผู้บริหาร ใช้ sub-process ซ่อนรายละเอียด ภาพละเอียดสำหรับทีมพัฒนาและทดสอบ
6. **ผูกกับ requirement และ test** — งานแต่ละกล่องควรโยงไป user story และ test case ได้

## เฟรมเวิร์ก
**สัญลักษณ์ 5 กลุ่ม (ตามภาพ):**
| กลุ่ม | สัญลักษณ์ | ความหมาย |
|---|---|---|
| Events | วงกลมเส้นบาง = start · วงกลมเส้นคู่ = intermediate (เช่น timer, message) · วงกลมเส้นหนา = end | สิ่งที่เกิดขึ้น |
| Activities | task · sub-process (มีเครื่องหมาย +) · call activity (ขอบหนา เรียกกระบวนการอื่น) | งานที่ทำ |
| Gateways | ข้าวหลามตัด: × exclusive (เลือกทางเดียว) · + parallel (ทุกทางพร้อมกัน) · ○ inclusive (หนึ่งทางขึ้นไป) | ควบคุมทางไหล |
| Flows | sequence flow (เส้นทึบ ลำดับงาน) · message flow (เส้นประ ระหว่าง pool) · association (เส้นจุด โยง artifact) | การเชื่อม |
| Swimlanes | pool (ผู้มีส่วนร่วม เช่น ลูกค้า ธนาคาร) · lane (บทบาทใน pool เช่น เจ้าหน้าที่สินเชื่อ ระบบ) | ใครรับผิดชอบ |
**Artifacts:** data object (ข้อมูลในกระบวนการ เช่น ใบสมัคร) · data store (ข้อมูลถาวร เช่น ฐานข้อมูลสินเชื่อ) · annotation (หมายเหตุ ข้อสมมติ) · message (ข้อมูลที่ส่งระหว่างผู้มีส่วนร่วม)
**ขั้นตอนของ BA (ภาพ 5 ขั้น โพสต์ 6 ขั้น):** เข้าใจ AS-IS → หา pool/lane → ลิสต์งานและจุดตัดสินใจ → วาดด้วย BPMN → ตรวจกับผู้เกี่ยวข้องและขอ sign-off → (โพสต์เพิ่ม) ออกแบบ TO-BE
**ตัวอย่างสินเชื่อดิจิทัล (โพสต์):** ลูกค้ายื่นใบสมัคร → KYC → ตรวจคุณสมบัติ → ประเมินเครดิต → อนุมัติหรือปฏิเสธ → เบิกจ่าย

## จากแผนภาพสู่การวิเคราะห์ (ส่วนขยายจากความเห็นในโพสต์)
**ที่มา:** ความเห็นใต้โพสต์ (ผู้ใช้แนบมา) สรุปได้ว่า การวาดแผนภาพเป็นแค่จุดเริ่ม คุณค่าจริงอยู่ที่การตั้งคำถามกับทุกจุดตัดสินใจ หาการส่งต่องานที่ไม่จำเป็น เข้าใจทางยกเว้น และหาจุดที่กระบวนการสร้างความติดขัด · แผนภาพที่ดีอธิบายว่างานเกิดขึ้นอย่างไร BA ที่เก่งใช้ความเข้าใจนั้นตั้งคำถามว่างาน "ควร" เกิดอย่างไร · ในงานธนาคารอย่างสินเชื่อ ช่องโหว่เล็ก ๆ ในตรรกะของกระบวนการทำให้ล่าช้า ตรวจไม่ครบ หรือตัดสินไม่สม่ำเสมอ · ผู้เขียนตอบว่า BPMN ใช้หาความไม่มีประสิทธิภาพ ขจัดคอขวด และปรับปรุงต่อเนื่อง (เรียบเรียง)

**4 เลนส์ที่ใช้มองแผนภาพ AS-IS ทุกภาพ:**
| เลนส์ | มองหาอะไรในแผนภาพ | คำถาม 3 ข้อ | ตัวอย่างที่พบในสินเชื่อ (สมมติ) |
|---|---|---|---|
| จุดตัดสินใจ | gateway ทุกตัว | ใครตัดสิน · ใช้กฎอะไร เขียนไว้ที่ไหน · สองคนเจอกรณีเดียวกันได้ผลเดียวกันไหม | เจ้าหน้าที่แต่ละสาขาใช้เกณฑ์ DSR ไม่เท่ากัน (60% กับ 70%) และ override ได้โดยไม่ต้องบอกเหตุผล |
| การส่งต่องาน | เส้นที่ข้าม lane | ทำไมต้องส่งต่อ คนเดียวทำจบได้ไหม · ส่งแล้วรอนานเท่าไร · ข้อมูลถูกพิมพ์ซ้ำไหม | ใบสมัครเดินทางสาขา → ตรวจเอกสาร → credit → สาขา → operations = ส่งต่อ 6 ครั้ง พิมพ์ข้อมูลซ้ำ 34 ช่อง |
| ทางยกเว้น | ทุกงานที่ "อาจไม่สำเร็จ" | ถ้าข้อมูลไม่ครบ · ถ้าระบบภายนอกล่มหรือช้า · ถ้าลูกค้ายกเลิกหรือหายไป | แผนภาพ AS-IS ไม่มีทางสำหรับ e-KYC ไม่ผ่าน, ระบบเครดิตบูโรไม่ตอบ, ใบสมัครซ้ำ, สงสัยทุจริต และลูกค้ายกเลิก (ขาด 5 จาก 7 กรณี) |
| ความติดขัด | ลูปย้อนกลับ จุดรอ งานตรวจซ้ำ | งานไหนวนกลับ · จุดไหนลูกค้ารอโดยไม่รู้สถานะ · ตรวจสองชั้นเพื่ออะไร | ขอเอกสารเพิ่มเฉลี่ย 1.6 รอบต่อใบสมัคร · ลูกค้าโทรถามสถานะเฉลี่ย 2 ครั้ง |
**เพิ่มสำหรับงานธนาคาร:** ตรวจครบก่อนเงินออกไหม (เช่น คำนวณ DSR หลังยืนยันรายได้แล้วเท่านั้น) · คนอนุมัติกับคนเบิกจ่ายเป็นคนละคนไหม · การ override มี reason code และถูกทบทวนไหม
**ผลกระทบของช่องโหว่ในกระบวนการธนาคาร:** ล่าช้า (ลูปเอกสารไม่มีกำหนด) · ตรวจไม่ครบ (เบิกจ่ายก่อนตรวจเอกสารครบ) · ตัดสินไม่สม่ำเสมอ (กฎอยู่ในหัวคน ไม่อยู่ใน DMN)
**AS-IS เทียบ TO-BE ของตัวอย่าง (ตัวเลขสมมติ):**
| ตัวชี้วัด | AS-IS | TO-BE | ทำอย่างไร |
|---|---|---|---|
| เวลาตั้งแต่ยื่นถึงเบิกจ่าย | 6.5 วัน | 1.5 วัน | e-KYC และเครดิตบูโรอัตโนมัติ · ขอเอกสารครั้งเดียวด้วย checklist |
| จำนวนการส่งต่องาน | 6 | 2 | อนุมัติอัตโนมัติเมื่อผ่านเกณฑ์ ส่งคนเฉพาะกรณีไม่ชัด |
| ผ่านในรอบแรก (ไม่ต้องขอเอกสารเพิ่ม) | 58% | 85% | บอกเอกสารที่ต้องใช้ตั้งแต่ตอนสมัคร ตามประเภทรายได้ |
| override ที่ไม่มีเหตุผล | 22% | 0% | กฎอนุมัติเป็น DMN · override ต้องเลือก reason code |
| ช่องที่พิมพ์ซ้ำระหว่างระบบ | 34 | 0 | ส่งข้อมูลจาก LOS ไป core banking ผ่าน API |
**วงจรปรับปรุงต่อเนื่อง:** วาด AS-IS → วัดจริง (timestamp หรือ process mining) → ตั้งคำถามด้วย 4 เลนส์ → ออกแบบ TO-BE → ทดลองกับสาขาหรือผลิตภัณฑ์เดียว → วัดซ้ำ → ปรับแผนภาพ
**สรุปเป็นประโยคเดียว:** แผนภาพตอบว่า "งานเกิดอย่างไร" BA ที่เก่งใช้มันตอบว่า "งานควรเกิดอย่างไร และพิสูจน์ด้วยตัวเลข"

## วิเคราะห์ 5 มุม
- **Business:** กระบวนการที่วาดชัดทำให้เห็นงานซ้ำ จุดรอ และการส่งต่อที่ไม่จำเป็น ซึ่งเป็นต้นทุนและเวลาที่ลดได้
- **Process:** BPMN เหมาะกับลำดับงานและการตัดสินใจ ส่วนกฎการตัดสินใจซับซ้อนควรแยกเป็น DMN decision table
- **People:** BA ต้องรู้ทั้งสัญลักษณ์และวิธีพาเจ้าของกระบวนการให้ตกลงร่วมกัน
- **Technology:** BPMN 2.0 มีรูปแบบไฟล์ XML ที่ workflow engine (เช่น Camunda) รันได้ ภาพเดียวกันจึงใช้ได้ทั้งคุยและสร้างระบบ
- **Life:** ลดการประชุมที่เถียงกันเพราะเข้าใจไม่ตรงกัน
**ถ้าทำได้ จะเห็นอะไรเปลี่ยน:** requirement และ test case อ้างกล่องในแผนภาพได้ และคนใหม่เข้าใจกระบวนการจากภาพโดยไม่ต้องให้ใครเล่า

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| BPMN 2.0 | มาตรฐานของ OMG สำหรับวาดและเก็บกระบวนการธุรกิจ ฉบับปัจจุบัน 2.0.2 (2014) และเป็น ISO/IEC 19510 | สัญลักษณ์ในแบบบ้านที่ช่างทุกคนอ่านตรงกัน | ธุรกิจ IT และทีมทดสอบเข้าใจกระบวนการเดียวกัน | แผนภาพสินเชื่อที่ทั้งฝ่ายสินเชื่อและทีมพัฒนาใช้ | วาดตามใจโดยอ้างว่าเป็น BPMN |
| Gateway | ข้าวหลามตัดที่ควบคุมทางไหล: exclusive (×) เลือกทางเดียว, parallel (+) ทุกทาง, inclusive (○) หนึ่งทางขึ้นไป | ทางแยกบนถนนที่บอกว่าเลี้ยวได้กี่ทาง | เห็นจุดตัดสินใจและกฎที่ต้องเขียนเป็น requirement | อนุมัติ / ไม่อนุมัติ / ขอเอกสารเพิ่ม | ใช้ exclusive แต่เงื่อนไขทับกัน หรือไม่ใส่เงื่อนไขบนเส้น |
| Pool และ lane | pool = ผู้มีส่วนร่วมหนึ่งราย (องค์กรหรือระบบภายนอก) · lane = บทบาทภายใน pool นั้น | pool คืออาคารแต่ละหลัง lane คือห้องในอาคาร | เห็นว่าใครรับผิดชอบอะไร และงานข้ามองค์กรตรงไหน | pool ลูกค้า · pool ธนาคาร มี lane สาขา, credit risk, ระบบ | ใส่ลูกค้ากับธนาคารเป็น lane ใน pool เดียว |
| Sequence flow vs message flow | sequence flow = ลำดับงานภายใน pool (เส้นทึบ) · message flow = การสื่อสารระหว่าง pool (เส้นประ) | เดินในบ้านตัวเอง vs ส่งจดหมายไปบ้านอื่น | แยกได้ว่าอะไรคุมได้เอง อะไรต้องรออีกฝ่าย | ธนาคารส่งข้อเสนอสินเชื่อให้ลูกค้า = message flow | ลากเส้นทึบข้าม pool |
| Call activity | งานที่เรียกกระบวนการหรือ task ที่นิยามไว้ที่อื่นมาใช้ซ้ำ สัญลักษณ์คือขอบหนา | เรียกใช้สูตรมาตรฐานที่เขียนไว้แล้ว | ใช้กระบวนการเดียวกันซ้ำ เช่น KYC ในหลายผลิตภัณฑ์ | "ตรวจ KYC" ที่ใช้ทั้งสินเชื่อและเปิดบัญชี | สับสนกับ sub-process ที่ฝังอยู่ในกระบวนการ |
**คำที่มีอยู่แล้ว:** [[glossary#Process mining / BPMN]] — process mining สร้าง BPMN จาก log จริง ใช้ตรวจว่า AS-IS ที่วาดตรงกับที่เกิดจริงไหม

## ต้องใช้ AI ร่วมด้วยไหม
**ช่วยได้ แต่ต้องตรวจ** (ความเห็น): AI ร่างแผนภาพจากบันทึกสัมภาษณ์หรือเอกสารขั้นตอนได้เร็ว และแปลงเป็น BPMN XML ได้ · แต่ AI มักทำผิดแบบเดียวกับภาพนี้ (ลูกค้าเป็น lane, ไม่มีทางจบ) จึงต้องมีคนตรวจกับสเปกและกับเจ้าของกระบวนการ · process mining จาก log ของระบบช่วยยืนยัน AS-IS ได้ดีกว่าสัมภาษณ์อย่างเดียว

## มุมวิพากษ์
- **ตัวอย่างสินเชื่อผิดหลัก pool/lane:** ลูกค้าและธนาคาร (ทีมสินเชื่อ) เป็นผู้มีส่วนร่วมคนละราย ควรเป็น 2 pool และสื่อสารด้วย message flow ไม่ใช่ lane ที่ต่อกันด้วย sequence flow
- **ตัวอย่างมีลูปที่ไม่มีเงื่อนไข:** "Provide additional documents" ย้อนกลับโดยไม่มี gateway หรือ event บอกว่าเมื่อไรต้องขอเอกสาร และไม่มีทางออกถ้าลูกค้าไม่ส่ง (ควรมี timer เช่น 7 วันแล้วยกเลิก)
- **สัญลักษณ์ผิด:** call activity ในภาพใช้ไอคอนเฟือง ซึ่งเป็นสัญลักษณ์ของ service task ตามสเปก call activity คือขอบหนา · association ในภาพมีวงกลมที่ปลาย ซึ่งไม่ใช่รูปแบบมาตรฐาน (อนุมาน จากความรู้ทั่วไปเรื่องสเปก ยังไม่ได้ตรวจหน้าสเปกในรอบนี้)
- **ขั้นตอน 5 vs 6:** ภาพมี 5 ขั้น แต่โพสต์มี 6 ขั้น (เพิ่มออกแบบ TO-BE) ภาพจึงจบที่ sign-off โดยไม่มีการปรับปรุง
- **เครื่องมือ:** Camunda 7 Community Edition หมดอายุเดือน ต.ค. 2025 (รุ่นสุดท้าย 7.24) ถ้าจะใช้ Camunda ต้องดู Camunda 8 หรือ fork อย่าง Operaton · BPMN.io ใช้ license ของ bpmn.io เอง ไม่ใช่ open source แบบ Apache/MIT ทั่วไป · ARIS ยังอยู่ภายใต้ Software AG/Silver Lake และแยกเป็นธุรกิจอิสระ
- BPMN ไม่ได้บอกว่าทำไมกระบวนการช้า ต้องคู่กับข้อมูลเวลา (value stream map หรือ process mining)
- โพสต์มาจากผู้สอนหลักสูตร BA และปิดด้วยเบอร์ติดต่อ เนื้อหาเป็นระดับเริ่มต้น

## นำไปใช้
**คำถามสำหรับประชุมพรุ่งนี้:** กระบวนการไหนที่ไม่มีแผนภาพที่ทุกฝ่ายยอมรับ · ใครเป็นเจ้าของกระบวนการ · เรามีมาตรฐานว่าใช้สัญลักษณ์ชุดไหน · แผนภาพโยงกับ requirement และ test case ได้ไหม
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง (รวมการไม่ทำ) | ตัวชี้วัด (baseline) |
|---|---|---|---|
| กำหนดชุดสัญลักษณ์มาตรฐาน 10–15 ตัวสำหรับทั้งทีม | หัวหน้า BA | วาดไม่เหมือนกัน · ไม่ทำ = ทุกคนวาดตามใจ | % แผนภาพที่ผ่านการตรวจสัญลักษณ์ |
| วาด AS-IS ของกระบวนการหลัก 3 ตัวและให้เจ้าของเซ็นรับ | BA + process owner | เจ้าของไม่ว่าง | จำนวนกระบวนการที่มี sign-off |
| ผูกงานในแผนภาพกับ user story และ test case | BA + QA lead | ดูแลไม่ต่อเนื่อง | % story ที่อ้างกล่องในแผนภาพ |
| ใช้ process mining ตรวจ AS-IS กับ log จริงสำหรับกระบวนการที่มีระบบรองรับ | BA + ทีม data | log ไม่ครบ | ส่วนต่างระหว่างภาพกับ log (ต้องวัด baseline ก่อน) |
**ตัวอย่างในบริบทไทย (สมมติ):** ธนาคารทำสินเชื่อบุคคลดิจิทัล BA วาด 2 pool คือ "ลูกค้า (แอป)" และ "ธนาคาร" ใน pool ธนาคารมี lane ระบบ LOS, credit risk และเจ้าหน้าที่สินเชื่อ ลูกค้ายื่นใบสมัคร (message flow) → ระบบยืนยันตัวตน (e-KYC) → ตรวจข้อมูลเครดิตบูโร → คำนวณความสามารถชำระหนี้ → exclusive gateway: อนุมัติอัตโนมัติ / ส่งเจ้าหน้าที่พิจารณา / ขอเอกสารเพิ่ม ทางขอเอกสารมี timer 7 วัน ถ้าไม่ได้รับให้ยกเลิกและแจ้งลูกค้า ส่วนกฎอนุมัติแยกเป็น DMN decision table ให้ฝ่ายความเสี่ยงดูแลเอง

## เล่าต่อ
- **ถาม (เข้าใจ):** pool กับ lane ต่างกันยังไง → **ตอบ:** pool คือผู้มีส่วนร่วมคนละราย เช่น ลูกค้ากับธนาคาร lane คือหน้าที่ภายในผู้มีส่วนร่วมรายเดียว เส้นลำดับงานข้าม pool ไม่ได้ ต้องใช้ message flow
- **ถาม (ท้าทาย):** วาด flowchart ธรรมดาก็พอ ทำไมต้อง BPMN → **ตอบ:** ถ้าคนอ่านมีแค่ทีมเดียว flowchart อาจพอ แต่ถ้าต้องส่งต่อให้ IT ทดสอบ หรือให้ workflow engine รัน สัญลักษณ์มาตรฐานลดการตีความผิด และไฟล์ BPMN รันได้จริง
- **ถาม (เริ่มยังไง):** เริ่มจากตรงไหน → **ตอบ:** กระบวนการเดียว สัญลักษณ์ 10 ตัว วาด AS-IS แล้วให้เจ้าของกระบวนการตรวจ ค่อยเพิ่มรายละเอียดเมื่อต้องใช้ทำระบบ

## ทบทวนความจำ
1. สัญลักษณ์ 5 กลุ่มของ BPMN คืออะไร → events, activities, gateways, flows, swimlanes
2. exclusive, parallel, inclusive gateway ต่างกันอย่างไร → × เลือกทางเดียว · + ทุกทางพร้อมกัน · ○ หนึ่งทางขึ้นไป
3. ตัวอย่างสินเชื่อในภาพผิดตรงไหน → ลูกค้ากับธนาคารควรเป็น 2 pool คุยด้วย message flow · ลูปขอเอกสารไม่มีเงื่อนไขและไม่มีทางออก
4. call activity สัญลักษณ์ที่ถูกคืออะไร → กล่องงานขอบหนา (ไอคอนเฟืองคือ service task)
5. Camunda 7 Community Edition สถานะเป็นอย่างไร → หมดอายุ ต.ค. 2025 รุ่นสุดท้าย 7.24

## เชื่อมโยง
- [[2026-11-16-value-stream-mapping-thai-organizations]] — VSM บอกว่าเสียเวลาตรงไหน BPMN บอกว่างานไหลอย่างไร ใช้คู่กัน
- [[2026-11-13-business-capability-value-stream-architecture]] — BPMN อยู่ชั้น business process ใต้ capability และ value stream
- [[2026-11-18-retail-decision-authority-engineering]] — ใช้ BPMN ในการออกแบบกระบวนการใหม่ (เฟส design)
- [[2026-11-17-decision-models-plus-llms]] — กฎการตัดสินใจควรแยกเป็น DMN ไม่ใช่ซ่อนใน gateway
- [[2026-11-11-how-a-bank-works-interview]] — บริบทกระบวนการธนาคารที่ตัวอย่างสินเชื่ออ้างถึง
- [[2026-11-13-strategy-to-capability-map]] — ลำดับจากกลยุทธ์ลงไปถึงกระบวนการ
- [[2026-11-19-value-stream-in-enterprise-architecture]] — ลงรายละเอียด process ใต้แต่ละ stage
- [[2026-11-23-gartner-boat-orchestration]] — สัญลักษณ์ BPMN ที่ใช้วาด BOAT Core และจุดผิดที่พบบ่อย
- [[2026-12-02-agile-bpm-framework]] — ขั้น Model ใช้ BPMN วาดเท่าที่รอบนี้ต้องใช้
- [[2026-12-02-as-is-to-be-ai-harness-secure-rag]] — วาด AS-IS/TO-BE และวงปรับปรุงที่ไม่เป็นน้ำตก

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->
## ภาคผนวก
### ข้อความจากภาพ
**แหล่งภาพ:** infographic แนวนอน หัวน้ำเงินเข้ม มีโลโก้เครื่องมือแถวล่าง ไม่มีชื่อผู้เขียนในภาพ · โพสต์ประกอบของ Venkat Kolluri (ผู้สอน BA)
**หัวเรื่อง:** BPMN 2.0 – Business Process Modeling for BAs · Cheat Sheet
**กล่องซ้ายบน:** BPMN 2.0 — ภาษาภาพมาตรฐานสำหรับจำลอง วิเคราะห์ และปรับปรุงกระบวนการธุรกิจ ด้วยสัญลักษณ์ที่ทีมธุรกิจและ IT เข้าใจร่วมกัน (เรียบเรียง)
**Value for business analysts:** capture AS-IS & TO-BE processes · improve business efficiency · bridge business and technology · identify bottlenecks and risks · support requirements and solution design
**Core BPMN elements & notation:** Events (start / intermediate / end): start event (begins the process) · intermediate event (an event during the process e.g., timer, message) · end event (completes the process) — Activities (work to be performed): task (a single unit of work) · sub-process (a group of tasks) · call activity (calls another process) [ภาพใช้ไอคอนเฟือง] — Gateways (decision / flow control): parallel gateway (do multiple paths in parallel) · exclusive gateway (choose one path based on a condition) · inclusive gateway (one or more paths can be taken) — Flow objects: sequence flow (shows the order of activities) · message flow (communication between processes / participants) · association (links artifacts like data, notes to process elements) — Swimlane elements (responsibility & collaboration): pool (a participant e.g., customer, bank, partner) · lane (a role within a pool e.g., loan officer, system)
**Key BPMN artifacts:** data object (business data e.g., application) · data store (persistent data e.g., loan DB) · annotation (additional information / assumptions) · message (information exchange e.g., approval)
**BPMN modeling steps for BAs:** 1 understand the business process (AS-IS) · 2 identify participants (pools & lanes) · 3 list key activities & decisions · 4 model using BPMN 2.0 notation · 5 validate with stakeholders & get sign-off
**Common use cases for BAs:** digital loan origination (LOS) · customer onboarding & KYC · card issuance & card activation · payment processing & settlement · claims processing (healthcare) · order-to-cash / procure-to-pay
**Example: loan application – BPMN (high-level):** lane Customer: start → submit loan application · provide additional documents · lane Bank (loan team): verify application & KYC → exclusive gateway → approved: generate loan offer → disburse loan → end · rejected: notify rejection → end · (เส้นจาก provide additional documents ย้อนไป verify application โดยไม่มีเงื่อนไขกำกับ)
**Benefits of BPMN 2.0:** clear and standardized process view · improves stakeholder communication · identifies bottlenecks and process gaps · supports AS-IS, TO-BE and future state design · useful for requirements, UAT and change impact
**Key takeaways for BAs:** use simple and standard BPMN 2.0 notation · always model both AS-IS and TO-BE · involve business stakeholders for validation · focus on business value and process improvement · link the process model to requirements & user stories
**Tools for BPMN modeling:** Camunda (model, automate & execute processes) · Bizagi (process modeling & simulation) · Lucidchart (easy BPMN diagrams & collaboration) · Microsoft Visio (corporate standard for process diagrams) · draw.io (diagrams.net, free & easy to use) · ARIS (enterprise process modeling & governance) · BPMN.io (lightweight & open-source BPMN modeler)
**โครงสร้างภาพ:** หัวกลางพร้อมกล่องซ้าย (นิยาม) และขวา (คุณค่าต่อ BA) → แถบสัญลักษณ์ 5 กลุ่ม → แถว artifacts · ขั้นตอน 5 ขั้น · use cases → แถวตัวอย่างสินเชื่อ · benefits · takeaways → แถบเครื่องมือ 7 ตัว
**สิ่งที่ภาพเพิ่มจากข้อความ:** สัญลักษณ์ที่วาดจริงและตัวอย่างแผนภาพ ซึ่งมีจุดผิดตามสเปก

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| BPMN 2.0 เป็นมาตรฐาน | ✅ OMG BPMN 2.0.2 (ม.ค. 2014) · ISO/IEC 19510:2013 ตรงกับ OMG BPMN 2.0.1 | ทางการ: https://www.omg.org/spec/BPMN/ · ISO: https://standards.iteh.ai/catalog/standards/iso/15f86c9e-4fe8-4fcf-9ab1-e571cef96d80/iso-iec-19510-2013 |
| Call activity (ภาพใช้ไอคอนเฟือง) | ❌ สเปกใช้กล่องขอบหนา ไอคอนเฟืองคือ service task | เอกสารผู้ขายที่อ้างสเปก 10.3.6: https://documentation.flowable.com/latest/reactmodel/bpmn/reference/call-activity · https://docs.nomagic.com/display/CBMP2022x/Call+Activity |
| Camunda (model, automate, execute) | ⚠️ ใช้ได้ แต่ Camunda 7 Community Edition หมดอายุ ต.ค. 2025 (รุ่นสุดท้าย 7.24 วันที่ 14 ต.ค. 2025) ต้องดู Camunda 8 หรือ fork | ทางการ: https://camunda.com/blog/2025/02/migrating-solutions-camunda-7-camunda-8-strategy-update/ · ฟอรัม: https://forum.camunda.io/t/important-update-camunda-7-community-edition-end-of-life-announced/50921 |
| BPMN.io "open-source" | ⚠️ เปิดซอร์สภายใต้ license ของ bpmn.io เอง ไม่ใช่ Apache/MIT · ทำโดยผู้สร้าง Camunda | ทางการ: https://bpmn.io/toolkit/bpmn-js/ |
| ARIS | ✅ ยังเป็นผลิตภัณฑ์ที่ใช้งานอยู่ ภายใต้ Software AG ที่ Silver Lake ถือ หลังขาย Alfabet และ Cumulocity ในปี 2025 ARIS แยกเป็นธุรกิจอิสระ | สื่อ: https://diginomica.com/software-ag-retrenches-aris-adabas-natural · https://dbta.com/Editorial/News-Flashes/Database-and-SaaS-Software-Providers-Split-into-Standalone-Businesses-Following-Software-GmbHs-Closing-Sales-167469.aspx |
| ลูกค้ากับธนาคารเป็น lane ในตัวอย่าง | ❌ ผิดหลักการแยก pool/lane ตามสเปก (ผู้มีส่วนร่วมคนละรายต้องเป็นคนละ pool และใช้ message flow) | ความรู้จากสเปก BPMN 2.0 (ยังไม่ได้เปิดหน้าสเปกในรอบนี้) |

### แหล่งอ้างอิง
- infographic และโพสต์ LinkedIn ของ Venkat Kolluri
- OMG BPMN specification page, ISO/IEC 19510:2013
- Camunda blog และฟอรัม (Camunda 7 CE EOL), bpmn.io
- Diginomica, DBTA (สถานะ ARIS)
