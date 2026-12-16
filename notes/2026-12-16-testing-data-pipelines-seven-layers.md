---
title: ทดสอบ data pipeline 7 ชั้น — รันผ่าน ไม่ได้แปลว่าข้อมูลถูก
source: Infographic "Testing Data Pipelines" + โพสต์ "A practical framework for testing data pipelines" — Pooja Jain (Data Architect) — แนบโดยผู้ใช้
source_date: unknown
captured: 2026-12-16
type: infographic
tags: [#data-pipeline, #testing, #data-quality, #reconciliation, #backfill, #data-contract]
related: [[2026-12-13-medallion-sales-pipeline]], [[2026-12-13-ai-driven-adaptive-backfill]], [[2026-12-08-six-data-pipeline-types]], [[2026-12-08-how-data-lineage-works-net-revenue]], [[2026-12-16-ontology-grows-from-data-model-narrow-waist]]
---

# ทดสอบ data pipeline 7 ชั้น — รันผ่าน ไม่ได้แปลว่าข้อมูลถูก

**Infographic:** [2026-12-16-testing-data-pipelines-infographic.html](../assets/2026-12-16-testing-data-pipelines-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-16-testing-data-pipelines-infographic.html)

**Replica TH8 theme:** [2026-12-16-testing-data-pipelines-th8.html](../assets/2026-12-16-testing-data-pipelines-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-16-testing-data-pipelines-th8.html)

> **คำถามที่เรื่องนี้ตอบ:** job ขึ้นสีเขียวทุกเช้า แต่ทำไมยอดขายบน dashboard ยังไม่ตรงกับยอดจากหน้าร้าน

## เข้าใจใน 2 นาที
ห้างค้าปลีก 120 สาขามี pipeline ดึงยอดขายจากระบบหน้าร้านเข้าคลังข้อมูลทุกคืน ตีห้า job ขึ้นสีเขียว dashboard บอกยอดเมื่อวาน 12.0 ล้านบาท แต่ระบบหน้าร้านรวมได้ 12.4 ล้าน เพราะสามสาขาส่งไฟล์ช้า หายไป 1,300 แถว พอไฟล์มาถึง ทีมกด rerun ทั้งวัน pipeline เขียนต่อท้ายแทนที่จะเขียนทับ ยอดกลายเป็น 24.4 ล้าน (ตัวอย่างสมมติ)

แก่นคือ **pipeline ที่รันจบ ยังไม่ใช่ pipeline ที่ใช้ได้ การทดสอบต้องพิสูจน์ว่าผลลัพธ์เชื่อได้ และกู้คืนได้ถูกเมื่อพัง** Pooja Jain แบ่งเป็น 7 ชั้น เรียงจากเล็กไปใหญ่ ตั้งแต่ตรวจตรรกะทีละฟังก์ชัน จนถึงตรวจว่ารันซ้ำแล้วยังได้ผลเดิม

### 3 เรื่องที่ต้องจำ
1. **ชั้นล่างตรวจโค้ดและข้อตกลง** — unit test ตรวจตรรกะทีละชิ้น (null, ชนิดข้อมูล, วันที่, กติกาธุรกิจ) · schema/contract test ตรวจข้อตกลงระหว่างผู้ส่งกับผู้ใช้ข้อมูล · integration test ตรวจว่าชิ้นส่วนทำงานด้วยกันได้ (อ่านต้นทาง ดึงรหัสผ่าน เขียนปลายทาง สั่งงานต่อ) · *ในฉากของเรา:* ถ้าระบบหน้าร้านเปลี่ยนชื่อคอลัมน์ contract test จับได้ก่อนข้อมูลไหลเข้า
2. **ชั้นกลางตรวจข้อมูล ไม่ใช่สถานะ job** — data quality test ตรวจความครบ ไม่ซ้ำ ถูกรูปแบบ สดทันเวลา แม่นยำ และอ้างอิงถึงกันได้ · reconciliation test เทียบต้นทางกับปลายทาง ทุกแถวที่ขาดหรือเกินต้องอธิบายได้ · *ในฉากของเรา:* เทียบ 48,200 แถวกับ 46,900 แถว จะเห็นทันทีว่าขาด 1,300 แถว และยอดขาด 0.4 ล้าน
3. **ชั้นบนตรวจทั้งเส้นและการกู้คืน** — end-to-end test รันทั้งเส้นด้วยข้อมูลเหมือนจริง รวมถึง alert · recovery test จงใจทำให้พัง แล้วดูว่า retry, rerun, backfill และข้อมูลมาช้า ยังให้ผลถูกเหมือนเดิม · *ในฉากของเรา:* recovery test จะจับได้ว่า rerun แล้วยอดซ้ำเป็น 24.4 ล้าน ก่อนเกิดกับข้อมูลจริง

**คำช่วยจำ:** รันได้ · เชื่อได้ · กู้ได้

### ระวัง
- ทำครบ 7 ชั้นทุก pipeline ต้นทุนสูง เริ่มจาก pipeline ที่ตัวเลขไปถึงผู้บริหารหรือเงินก่อน (ความเห็น)
- ลำดับในภาพเป็นลำดับเชิงตรรกะ ในทางปฏิบัติ data quality และ reconciliation มักให้ผลเร็วที่สุดกับ pipeline ที่มีอยู่แล้ว (ความเห็น)

### เล่าต่อใน 1 นาที
> job ขึ้นเขียวทุกเช้า แต่ยอดบน dashboard 12.0 ล้าน ขณะที่หน้าร้านรวมได้ 12.4 ล้าน เพราะสามสาขาส่งไฟล์ช้า พอ rerun ยอดกลับซ้ำเป็น 24.4 ล้าน Pooja Jain บอกว่า pipeline ที่รันได้ยังไม่ใช่ pipeline ที่ใช้ได้ และเสนอการทดสอบ 7 ชั้น เริ่มจาก unit test, contract test และ integration test เพื่อดูว่าโค้ดและชิ้นส่วนถูก ต่อด้วย data quality กับ reconciliation เพื่อดูว่าข้อมูลเชื่อได้ ทุกแถวที่ขาดต้องอธิบายได้ แล้วจบด้วย end-to-end กับ recovery test ว่ารันทั้งเส้นได้ และพังแล้วกู้คืนได้ถูก คำถามที่ควรถามจึงไม่ใช่แค่ว่า "รันผ่านไหม" แต่คือ "เชื่อผลได้ไหม และพังแล้วกู้ได้ไหม"

### ทำพรุ่งนี้
เจ้าของ pipeline ยอดขายเพิ่ม reconciliation test หนึ่งตัว เทียบจำนวนแถวและยอดรวมต้นทางกับปลายทางทุกวัน แล้วให้ alert เมื่อต่างกัน

---

## เจาะลึก
### 7 ชั้นในภาพ
| # | ชั้น | ตอบคำถาม | ตัวอย่างในฉากของเรา |
|---|---|---|---|
| 1 | Unit tests | ตรรกะแต่ละชิ้นถูกไหม | ฟังก์ชันแปลงวันที่ปีพุทธศักราชเป็นคริสต์ศักราช |
| 2 | Schema & contract | โครงข้อมูลยังตามที่ตกลงไหม | คอลัมน์ branch_code ต้องมี ห้ามว่าง |
| 3 | Integration | ชิ้นส่วนทำงานด้วยกันได้ไหม | อ่านไฟล์จาก SFTP ได้ เขียนลงคลังได้ |
| 4 | Data quality | ผลลัพธ์เชื่อได้ไหม | ข้อมูลเมื่อวานมาครบ 120 สาขาภายใน 06:00 |
| 5 | Reconciliation | ต้นทางกับปลายทางตรงกันไหม | 48,200 vs 46,900 แถว · 12.4 vs 12.0 ล้าน |
| 6 | End-to-end | ทั้งเส้นทำงานไหม | รันทั้งเส้นบนข้อมูลเหมือนจริง alert ส่งถึงคน |
| 7 | Recovery | พังแล้วกู้ได้ถูกไหม | rerun วันเดิมแล้วยอดยังเป็น 12.4 ไม่ใช่ 24.4 |

**ลำดับการทดสอบ:** ความถูกของโค้ด → ความปลอดภัยของ contract → การต่อกันของชิ้นส่วน → คุณภาพข้อมูล → กระทบยอด → ทั้งเส้น → การกู้คืน

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับพูด | เราตีความ |
|---|---|
| สถานะ job สีเขียวไม่ได้บอกว่าข้อมูลถูก (เรียบเรียง) | dashboard ควรแสดงผล reconciliation คู่กับตัวเลข ไม่ใช่แค่เวลาอัปเดตล่าสุด |
| ทุกแถวที่ขาดหรือเกินต้องอธิบายได้ | ต้องเก็บแถวที่ถูกปฏิเสธพร้อมเหตุผล ไม่ใช่ทิ้งเงียบ ๆ |
| ความน่าเชื่อถือรวมถึงการได้ผลถูกเหมือนเดิมหลังพัง | pipeline ต้อง idempotent คือรันซ้ำกี่รอบก็ได้ผลเดียวกัน (อนุมาน) |
| ถามทีมว่าชั้นไหนถูกข้ามบ่อยที่สุด | ในองค์กรไทยที่เราเห็นบ่อยคือ reconciliation และ recovery เพราะไม่มีใครเป็นเจ้าของ (ความเห็น) |

### มุมวิพากษ์
- ไม่พูดถึงต้นทุนและการจัดลำดับว่า pipeline ไหนควรได้ครบ 7 ชั้น
- ไม่พูดถึงเจ้าของ: data quality กับ reconciliation ต้องมีคนธุรกิจร่วมตั้งเกณฑ์ ไม่ใช่ทีมข้อมูลฝ่ายเดียว (ความเห็น)
- ไม่มีตัวเลขว่าแต่ละชั้นจับปัญหาได้มากแค่ไหน เป็นกรอบจากประสบการณ์ผู้เขียน

### นำไปใช้
- **หัวหน้าทีม data engineering** · ตัดสินว่า pipeline ไหนต้องมีชั้น 4–7 · วัดจำนวนเหตุการณ์ข้อมูลผิดที่ผู้ใช้เจอก่อนทีม (ต้องวัดก่อน)
- **เจ้าของรายงาน (เช่น ฝ่ายการเงิน)** · ตัดสินเกณฑ์ยอมรับของ reconciliation (ต่างได้ไม่เกินเท่าไร) · วัดจำนวนวันที่ยอดไม่ตรงกับต้นทาง (ต้องวัดก่อน)
- **ผู้ดูแลระบบ orchestration** · ตัดสินขั้นตอน rerun และ backfill · วัดเวลากู้คืนหลัง job พัง (ต้องวัดก่อน)

### คนฟังอาจถาม
- **ต่างจาก unit test ของซอฟต์แวร์ทั่วไปอย่างไร** → ชั้น 1–3 คล้ายกัน แต่ชั้น 4–5 ตรวจตัวข้อมูลซึ่งเปลี่ยนทุกวัน ต้องรันทุกรอบ ไม่ใช่แค่ตอน deploy
- **reconciliation ต้องตรงร้อยเปอร์เซ็นต์ไหม** → ไม่จำเป็น แต่ส่วนต่างต้องอธิบายได้ เช่น แถวที่ถูกปฏิเสธพร้อมเหตุผล
- **เริ่มชั้นไหนก่อน** → pipeline ที่มีอยู่แล้ว reconciliation ให้ผลเร็ว pipeline ใหม่เริ่มจาก unit และ contract

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Unit test (data) | ทดสอบฟังก์ชันแปลงข้อมูลทีละตัวด้วยข้อมูลเล็กที่คุมได้ | ตรวจตรรกะทีละชิ้น | กันกติกาธุรกิจผิดตั้งแต่โค้ด | แปลง พ.ศ. → ค.ศ. | ทดสอบแต่กรณีปกติ ไม่ทดสอบ null |
| Integration test | ทดสอบว่าชิ้นส่วนของ pipeline ทำงานด้วยกันได้ | ต่อสายแล้วไฟติดไหม | รู้ก่อนว่ารหัสผ่านหมดอายุหรือสิทธิ์ไม่พอ | อ่าน SFTP → เขียนคลัง | ทดสอบบนเครื่องตัวเองแต่ production ต่างกัน |
| End-to-end test | รันทั้งเส้นในสภาพเหมือน production | ซ้อมจริงทั้งเส้น | พิสูจน์เส้นทางข้อมูลทั้งหมด รวม alert | รันข้อมูลหนึ่งวันเต็ม | ใช้ข้อมูลตัวอย่างน้อยเกินจริง |
| Recovery test | จงใจทำให้พังแล้วดูว่ากู้ได้ถูก | ซ้อมดับเพลิง | ลดความเสียหายเมื่อระบบล่ม | rerun วันเดิมยอดไม่ซ้ำ | ไม่เคยซ้อมจนวันที่พังจริง |
| Idempotency | รันซ้ำกี่รอบก็ได้ผลลัพธ์เดียวกัน | กดซ้ำไม่เพิ่มของ | rerun/backfill ได้โดยไม่ต้องกลัวซ้ำ | เขียนทับรายวัน แทนต่อท้าย | ใช้ append ในตารางที่ต้อง rerun |
| Late-arriving data | ข้อมูลที่มาถึงหลังรอบประมวลผลของมันปิดไปแล้ว | ไฟล์มาสาย | ยอดย้อนหลังเปลี่ยน ต้องมีวิธีรับ | 3 สาขาส่งไฟล์ช้า | ทิ้งเงียบ ๆ หรือนับซ้ำ |

**คำที่มีอยู่แล้ว:** [[glossary#Data contract]] · [[glossary#Data quality dimensions]] · [[glossary#Reconciliation (data)]] · [[glossary#Backfill]]

## ทบทวนความจำ
1. 7 ชั้นของการทดสอบ pipeline → unit · schema & contract · integration · data quality · reconciliation · end-to-end · recovery
2. ทำไม job สีเขียวไม่พอ → บอกแค่ว่ารันจบ ไม่ได้บอกว่าข้อมูลครบหรือถูก
3. reconciliation test เทียบอะไร → แถวต้นทาง vs แถวที่โหลด · ยอดรวมเข้า vs ออก · CDC events vs การเปลี่ยนที่ใช้จริง · raw vs rejected
4. recovery test ทดสอบอะไรบ้าง → retry · rerun batch เดิม · backfill · กู้จากการเขียนไม่ครบ · ข้อมูลมาช้า
5. คำถามสองข้อที่การทดสอบที่ดีถาม → เชื่อผลได้ไหม และพังแล้วกู้ได้ไหม

## เชื่อมโยง
- [[2026-12-13-medallion-sales-pipeline]] — pipeline ยอดขายแบบ medallion ที่ชั้นทดสอบเหล่านี้ไปวางได้
- [[2026-12-13-ai-driven-adaptive-backfill]] — กระทบยอดก่อนแล้วกู้เฉพาะที่หาย ตรงกับชั้น 5 และ 7
- [[2026-12-08-six-data-pipeline-types]] — batch, streaming, CDC ทดสอบต่างกันตรง reconciliation
- [[2026-12-08-how-data-lineage-works-net-revenue]] — lineage ช่วยอธิบายแถวที่ขาดหรือเกิน
- [[2026-12-16-ontology-grows-from-data-model-narrow-waist]] — grain และ key ที่ต้องตรวจก่อน data quality

## ภาคผนวก
### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| มิติคุณภาพข้อมูลหลัก (ความครบ ไม่ซ้ำ ถูกรูปแบบ ทันเวลา แม่นยำ สอดคล้อง) ตรงกับชุดที่ DAMA มักถูกอ้าง | ✅ ยืนยัน (ชุดหกมิติเป็นส่วนย่อยของรายการ DAMA ที่ยาวกว่า) | หน่วยงานรัฐ UK: [gov.uk](https://www.gov.uk/government/news/meet-the-data-quality-dimensions) · IBM: [ibm.com](https://www.ibm.com/think/topics/data-quality-dimensions) · งานทบทวน: [arXiv](https://arxiv.org/pdf/2608.22474) |
| 7 ชั้นและลำดับการทดสอบ | ⚠️ กรอบของผู้เขียน ไม่ใช่มาตรฐาน | — |
| ตัวเลขยอดขายในฉาก | ⚠️ ตัวอย่างสมมติ | — |

### แหล่งอ้างอิง
- Pooja Jain (Data Architect) — "Testing Data Pipelines: A practical framework for proving your pipeline actually works" (ภาพ) และโพสต์ที่แนบ

## คำแปลโพสต์ (อังกฤษคู่ไทย)
> แปลจากโพสต์ของ Pooja Jain · แต่ละบรรทัดอังกฤษตามด้วยคำแปลไทย

A pipeline that runs is not necessarily a pipeline that works.
pipeline ที่รันได้ ไม่จำเป็นต้องเป็น pipeline ที่ใช้ได้

It can finish successfully while dropping records, duplicating revenue, or publishing stale data.
มันอาจรันจบสำเร็จ ทั้งที่ทำแถวข้อมูลหาย นับรายได้ซ้ำ หรือเผยแพร่ข้อมูลเก่า

Testing must prove more than code execution.
การทดสอบต้องพิสูจน์ได้มากกว่าแค่ว่าโค้ดรันผ่าน

Here is a practical framework for testing data pipelines 👇
นี่คือกรอบการทดสอบ data pipeline ที่ใช้ได้จริง 👇

### 1. Unit tests · การทดสอบระดับหน่วย
Test individual transformation functions using small, controlled inputs.
ทดสอบฟังก์ชันแปลงข้อมูลทีละตัว ด้วยข้อมูลนำเข้าชุดเล็กที่ควบคุมได้
- Null handling · การจัดการค่าว่าง
- Type conversions · การแปลงชนิดข้อมูล
- Date calculations · การคำนวณวันที่
- Business rules · กติกาธุรกิจ
- Edge cases · กรณีขอบ

↳ Prove that each piece of logic behaves correctly in isolation.
↳ พิสูจน์ว่าตรรกะแต่ละชิ้นทำงานถูกต้องเมื่อแยกออกมาทดสอบเดี่ยว ๆ

### 2. Schema and contract tests · การทดสอบโครงสร้างและข้อตกลงข้อมูล
Validate the agreement between producers and consumers.
ตรวจข้อตกลงระหว่างผู้ผลิตข้อมูลกับผู้ใช้ข้อมูล
- Required columns · คอลัมน์ที่ต้องมี
- Data types · ชนิดข้อมูล
- Nullability · อนุญาตค่าว่างหรือไม่
- Allowed values · ค่าที่อนุญาต
- Backward compatibility · ความเข้ากันได้กับเวอร์ชันเดิม

↳ Catch structural changes before they propagate downstream.
↳ จับการเปลี่ยนโครงสร้างได้ก่อนที่มันจะลามไปถึงปลายทาง

### 3. Integration tests · การทดสอบการทำงานร่วมกัน
Verify that pipeline components work together.
ตรวจว่าชิ้นส่วนของ pipeline ทำงานด้วยกันได้
- Can the source be read? · อ่านข้อมูลต้นทางได้ไหม
- Can credentials be retrieved? · ดึงรหัสผ่านหรือสิทธิ์เข้าถึงได้ไหม
- Can data be written to the destination? · เขียนข้อมูลลงปลายทางได้ไหม
- Can orchestration trigger every dependency? · ระบบจัดลำดับงานสั่งงานที่ขึ้นต่อกันได้ครบไหม

↳ A function can work perfectly while the system around it fails.
↳ ฟังก์ชันหนึ่งอาจทำงานสมบูรณ์แบบ ขณะที่ระบบรอบตัวมันล้มเหลว

### 4. Data quality tests · การทดสอบคุณภาพข้อมูล
Check whether the output is trustworthy.
ตรวจว่าผลลัพธ์เชื่อถือได้หรือไม่
- Completeness · ความครบถ้วน
- Uniqueness · ความไม่ซ้ำ
- Validity · ความถูกต้องตามรูปแบบและกติกา
- Freshness · ความสดใหม่
- Accuracy · ความแม่นยำ
- Referential integrity · ความถูกต้องของการอ้างอิงระหว่างตาราง

↳ A green job status says nothing about the correctness of its data.
↳ สถานะ job สีเขียวไม่ได้บอกอะไรเลยเรื่องความถูกต้องของข้อมูล

### 5. Reconciliation tests · การทดสอบกระทบยอด
Compare data across pipeline boundaries.
เทียบข้อมูลข้ามรอยต่อของ pipeline
- Source rows vs loaded rows · จำนวนแถวต้นทาง เทียบกับแถวที่โหลดเข้า
- Input totals vs output totals · ยอดรวมขาเข้า เทียบกับยอดรวมขาออก
- CDC events vs applied changes · เหตุการณ์ CDC เทียบกับการเปลี่ยนแปลงที่นำไปใช้จริง
- Raw records vs rejected records · แถวดิบ เทียบกับแถวที่ถูกปฏิเสธ

↳ Every missing or additional record should be explainable.
↳ ทุกแถวที่หายไปหรือเกินมา ต้องอธิบายได้

### 6. End-to-end tests · การทดสอบตลอดเส้นทาง
Run the complete pipeline in a production-like environment.
รัน pipeline ทั้งเส้นในสภาพแวดล้อมที่เหมือน production
- Ingest realistic data · นำเข้าข้อมูลที่เหมือนจริง
- Execute every transformation · รันการแปลงข้อมูลทุกขั้น
- Validate the final output · ตรวจผลลัพธ์สุดท้าย
- Confirm alerts and failure handling · ยืนยันว่า alert และการจัดการความล้มเหลวทำงาน

↳ Prove the full data journey, not only isolated stages.
↳ พิสูจน์เส้นทางของข้อมูลทั้งหมด ไม่ใช่แค่ทีละขั้นแยกกัน

### 7. Recovery tests · การทดสอบการกู้คืน
Deliberately test failure scenarios.
จงใจทดสอบสถานการณ์ที่ระบบล้มเหลว
- Retry a failed task · ลองงานที่ล้มเหลวใหม่
- Rerun the same batch · รันชุดข้อมูลเดิมซ้ำ
- Backfill historical periods · เติมข้อมูลย้อนหลังของช่วงเวลาในอดีต
- Recover from partial writes · กู้คืนจากการเขียนข้อมูลไม่ครบ
- Process late-arriving data · ประมวลผลข้อมูลที่มาถึงช้า

↳ Reliability includes producing the same correct result after failure.
↳ ความน่าเชื่อถือรวมถึงการให้ผลลัพธ์ที่ถูกต้องเหมือนเดิมหลังจากเกิดความล้มเหลว

### The testing order · ลำดับการทดสอบ
Code correctness → Contract safety → Component integration → Data quality → Reconciliation → Full pipeline → Recovery
ความถูกต้องของโค้ด → ความปลอดภัยของข้อตกลง → การทำงานร่วมกันของชิ้นส่วน → คุณภาพข้อมูล → การกระทบยอด → ทั้ง pipeline → การกู้คืน

The best pipeline tests do not only ask, "Did it run?"
การทดสอบ pipeline ที่ดีที่สุดไม่ได้ถามแค่ว่า "รันผ่านไหม"

They ask, "Can we trust the result, and can we recover when it breaks?"
แต่ถามว่า "เราเชื่อผลลัพธ์ได้ไหม และกู้คืนได้ไหมเมื่อมันพัง"

Which testing layer is most often skipped on your team?
ทีมของคุณข้ามการทดสอบชั้นไหนบ่อยที่สุด

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว:**
- หัว: Testing Data Pipelines · A practical framework for proving your pipeline actually works
- ศูนย์กลาง: Pipeline Testing Framework · 7 essential test layers (ไอคอนฐานข้อมูล + เฟือง)
- 1 Unit Tests: Test individual transformation logic · Check nulls, types, dates, edge cases · Prove logic works in isolation
- 2 Schema & Contract Tests: Validate columns, types, nullability · Check allowed values and compatibility · Catch upstream structural changes early
- 3 Integration Tests: Verify source, destination, and credentials · Confirm dependencies trigger correctly · Ensure components work together
- 4 Data Quality Tests: Check completeness, uniqueness, validity · Measure freshness, accuracy, integrity · Trust the output, not just the run status
- 5 Reconciliation Tests: Compare source vs loaded records · Validate totals and CDC changes · Explain every missing or extra row
- 6 End-to-End Tests: Run full pipeline with realistic data · Validate final outputs and alerts · Prove the complete data journey
- 7 Recovery Tests: Retry failures and rerun batches safely · Test backfills and late-arriving data · Confirm correct recovery after failure
- ล่าง: Testing Order — Code correctness → Contract safety → Component integration → Data quality → Reconciliation → Full pipeline → Recovery · Pooja Jain · Data Architect

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `A pipeline that runs is not necessarily a pipeline that works` — แปล: pipeline ที่รันได้ ไม่จำเป็นต้องใช้ได้
2. `A green job status says nothing about the correctness of its data` — แปล: job สีเขียวไม่บอกว่าข้อมูลถูก
3. `Every missing or additional record should be explainable` — แปล: ทุกแถวที่ขาดหรือเกินต้องอธิบายได้
4. `Reliability includes producing the same correct result after failure` — แปล: ความน่าเชื่อถือรวมถึงผลถูกเหมือนเดิมหลังพัง

**อ้างตรง:** "Can we trust the result, and can we recover when it breaks?"

**อ้างอิง:** Pooja Jain (Data Architect) · Testing Data Pipelines · โพสต์ (ไม่มีลิงก์ในที่แนบ) · ไม่ระบุวันที่
