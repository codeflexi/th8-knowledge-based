---
title: ทำความสะอาดข้อมูลทีละขั้น — แปดขั้นก่อนทำ dashboard
source: Data Cleaning, Step by Step — Sohan Sethi — Facebook/LinkedIn post + infographic
source_date: unknown
captured: 2026-12-08
type: infographic
tags: [#data-cleaning, #data-quality, #pandas]
related: [[2026-12-02-reference-master-data-ai-standards-guardrails-privacy]], [[2026-12-08-data-governance-14-capabilities-connected]], [[2026-11-12-databricks-medallion-architecture-guide]], [[2026-11-12-context-ontology-semantic-layer]], [[2026-12-03-agent-policy-decision-point]], [[2026-12-08-context-graph-what-how-why]], [[2026-12-08-statistics-number-pipeline-seven-ideas]], [[2026-12-08-analytics-engineering-six-skills]], [[2026-12-08-how-data-lineage-works-net-revenue]], [[2026-12-08-twenty-statistics-terms]], [[2026-12-09-nine-concepts-ai-ready-data]]
---

# ทำความสะอาดข้อมูลทีละขั้น — แปดขั้นก่อนทำ dashboard

**Replica TH8 theme:** [2026-12-08-data-cleaning-eight-steps-th8.html](../assets/2026-12-08-data-cleaning-eight-steps-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-08-data-cleaning-eight-steps-th8.html)

**Lineage + Cleaning + Medallion:** [2026-12-08-lineage-cleaning-medallion-th8.html](../assets/2026-12-08-lineage-cleaning-medallion-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-08-lineage-cleaning-medallion-th8.html)

> **คำถามที่เรื่องนี้ตอบ:** ทำไมยอดขายใน dashboard ไม่ตรงกับยอดในระบบบัญชี ทั้งที่ดึงข้อมูลมาจากที่เดียวกัน

## เข้าใจใน 2 นาที
นักวิเคราะห์ของเครือร้านยาดึงยอดขายจากไฟล์ Excel ของสาขา ระบบ POS และฐานข้อมูลสมาชิก มารวมกันทำ dashboard ผลคือยอดเกินจริงแปดเปอร์เซ็นต์ เพราะ "กรุงเทพฯ" "กทม." และ "Bangkok" ถูกนับเป็นสามจังหวัด ลูกค้าคนเดียวมีสองรหัส ยอดบางแถวเป็นข้อความ "1,200" จึงไม่ถูกบวก และมีบิลหนึ่งใบยอด 9 ล้านบาทที่จริงคือพิมพ์ศูนย์เกิน (ตัวอย่างสมมติ)

แก่นคือ ล้างข้อมูลเป็นลำดับที่ตายตัว และทุกขั้นต้องย้อนทำซ้ำได้ เหมือนครัวที่ล้าง หั่น และชั่งวัตถุดิบก่อนปรุง และจดสูตรไว้ให้เวรเช้าวันพรุ่งนี้ทำซ้ำได้เหมือนเดิม ต้นฉบับมีแปดขั้น: สำรวจ → แก้ชนิดข้อมูล → ทำให้เป็นมาตรฐาน → จัดการค่าว่าง → ลบซ้ำ → จัดการค่าผิดปกติ → ตรวจสอบ → บันทึก

### 3 เรื่องที่ต้องจำ
1. **สำรวจก่อนแตะ** — profiling (สำรวจข้อมูล: จำนวนแถว ชนิด ค่าว่าง ค่าไม่ซ้ำ ช่วงต่ำสุดสูงสุด) บอกว่าต้องล้างตรงไหน · *ในฉากของเรา:* ดูค่าไม่ซ้ำของคอลัมน์จังหวัด จะเห็น "กทม." กับ "Bangkok" ทันที
2. **ทุกการแก้ต้องมีเกณฑ์ ไม่ใช่ความรู้สึก** — ค่าว่างต้องถามก่อนว่าทำไมว่าง แล้วเลือกลบ เติม เติมจากค่าก่อนหน้า หรือติดธง ค่าซ้ำต้องตกลงก่อนว่าอะไรทำให้แถวไม่ซ้ำ ค่าผิดปกติต้องถามว่าผิดจริงหรือเป็นเหตุการณ์จริง · *ในฉากของเรา:* บิล 9 ล้านบาทอาจพิมพ์ผิด หรือเป็นคำสั่งซื้อของโรงพยาบาลจริง ห้ามลบโดยไม่ดู
3. **ตรวจ บันทึก และทำซ้ำได้** — ตรวจจำนวนแถว คีย์ไม่ว่าง ID ไม่ซ้ำ ช่วงค่า และยอดรวมตรงต้นทาง ไม่แตะไฟล์ดิบ เก็บบันทึกการล้าง และเขียนเป็นสคริปต์ · *ในฉากของเรา:* ยอดรวมหลังล้างต้องตรงกับยอดในระบบบัญชี และเดือนหน้ารันสคริปต์เดิมได้ในไม่กี่วินาที

**คำช่วยจำ:** ดูก่อน · แก้ตามเกณฑ์ · ตรวจแล้วจด

### ระวัง
- กฎ IQR และ Z-score หาแค่ค่าที่ "น่าสงสัย" ไม่ได้บอกว่าผิด และ Z-score ใช้ได้ดีเมื่อข้อมูลกระจายแบบระฆังคว่ำ
- เติมค่าเฉลี่ยในค่าว่างทำให้ข้อมูลดูนิ่งกว่าจริง ถ้าค่าว่างไม่ได้เกิดแบบสุ่ม ผลวิเคราะห์จะเอียง

### เล่าต่อใน 1 นาที
> dashboard ร้านยาโชว์ยอดเกินจริง เพราะกรุงเทพฯ ถูกนับสามแบบ ลูกค้าคนเดียวมีสองรหัส และมีบิลพิมพ์ศูนย์เกิน การล้างข้อมูลมีแปดขั้นที่ทำตามลำดับ เริ่มจากสำรวจก่อนแตะ จากนั้นแก้ชนิดข้อมูล ทำชื่อและหน่วยให้เป็นแบบเดียว จัดการค่าว่าง ลบซ้ำ ดูค่าผิดปกติแต่ไม่ลบมั่ว ตรวจว่ายอดรวมตรงต้นทาง และสุดท้ายเขียนเป็นสคริปต์พร้อมบันทึก เดือนหน้าจะได้ไม่ต้องล้างด้วยมืออีก

### ทำพรุ่งนี้
นักวิเคราะห์เลือกตารางหนึ่งที่ใช้ทำ dashboard แล้วรัน profiling ห้าข้อ (แถว×คอลัมน์ ชนิด % ว่าง ค่าไม่ซ้ำ ต่ำสุดสูงสุด) ก่อนแก้อะไร

---

## เจาะลึก
### โครงของต้นฉบับ
CSV · Excel · DB → Raw Data → 01 Profile → 02 Data Types → 03 Standardize → 04 Missing → 05 Duplicates → 06 Outliers → 07 Validate → 08 Document → Clean Data · ขั้นคี่เป็นการ์ดแถวบน ขั้นคู่แถวล่าง · ตัวอย่างในแต่ละการ์ดดูที่หัวข้อ "ถ้อยคำจากต้นฉบับ" ท้ายโน้ต

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| Decide what makes a row unique | ต้องให้เจ้าของข้อมูลตกลงนิยามคีย์ ไม่ใช่นักวิเคราะห์เดาเอง (ความเห็น) |
| Same ID? Keep the latest | ใช้ได้เมื่อมีคอลัมน์เวลาที่เชื่อได้ ไม่งั้น "ล่าสุด" ไม่มีความหมาย (อนุมาน) |
| Pass → Save, Fail → Fix & re-check | การตรวจเป็นประตูผ่าน/ไม่ผ่าน ไม่ใช่รายงานอ่านแล้วผ่านไป (เรียบเรียง) |
| Save it as a script | ขั้นนี้คือจุดเริ่มของ data pipeline ที่ทำงานซ้ำได้ (อนุมาน) |

### มุมวิพากษ์
- เป็นขั้นตอนของนักวิเคราะห์คนเดียวกับไฟล์ ถ้าข้อมูลผิดจากระบบต้นทาง ควรแก้ที่ต้นทาง ไม่ใช่ล้างซ้ำทุกเดือน
- ลำดับไม่ตายตัวเสมอ เช่น ต้อง standardize ก่อนหา near-duplicate ซึ่งภาพก็เรียงไว้แบบนั้น แต่การตรวจมักต้องวนกลับหลายรอบ
- ไม่พูดถึงข้อมูลส่วนบุคคลระหว่างล้าง เช่น ชื่อ เบอร์โทร ที่ควรปิดก่อนแชร์ไฟล์
- แฮชแท็กในโพสต์ (#LLM #RAG) ไม่เกี่ยวกับเนื้อหา

### นำไปใช้
- นักวิเคราะห์ · ล้างข้อมูลก่อนทำ dashboard · วัดส่วนต่างยอดรวมกับระบบต้นทาง (ต้องวัดก่อน)
- เจ้าของข้อมูล (ฝ่ายขาย) · ตัดสินนิยามคีย์ลูกค้าและรายการชื่อมาตรฐาน · วัดจำนวนลูกค้าซ้ำต่อเดือน (ต้องวัดก่อน)
- หัวหน้าทีมข้อมูล · ย้ายสคริปต์ที่ใช้ซ้ำเข้า pipeline · วัดชั่วโมงล้างข้อมูลด้วยมือต่อเดือน (ต้องวัดก่อน)

### คนฟังอาจถาม
- **IQR กับ Z-score ใช้อันไหน?** — IQR ไม่ต้องสมมติว่าข้อมูลเป็นระฆังคว่ำ ใช้กับยอดขายที่เบ้ได้ดีกว่า Z-score เหมาะกับข้อมูลที่กระจายสมมาตร
- **เติมค่าว่างด้วยอะไรดี?** — ถามก่อนว่าทำไมว่าง อนุกรมเวลาใช้ forward-fill ได้ ถ้าไม่แน่ใจให้ติดธงไว้
- **ทำไมห้ามแก้ไฟล์ดิบ?** — ต้องย้อนตรวจและรันใหม่ได้ ถ้าแก้ไฟล์ดิบไปแล้ว จะไม่รู้ว่าต้นทางเดิมเป็นอย่างไร

### ต่อยอด: Medallion และข้อมูลพร้อมสำหรับ AI agent (ความเห็น)
**วางบน Medallion:** Raw และ "ห้ามแก้ไฟล์ดิบ" = Bronze · ขั้น 01–06 = ล้างจาก Bronze ไป Silver · ขั้น 07 = ประตูก่อนเข้า Silver · Clean Data = Silver · Gold (รวมยอดตามคำถามธุรกิจ) ไม่อยู่ในภาพ · ขั้น 08 คลุมทุกชั้น: สคริปต์กลายเป็น pipeline บันทึกการล้างกลายเป็น lineage

**สะอาดแล้ว ยังไม่พร้อมสำหรับ agent** เพราะ agent อ่านชื่อตามตัวอักษรและไม่ถามกลับ ต้องเพิ่ม 11 อย่างในสามกลุ่ม:
| กลุ่ม | สิ่งที่ต้องเพิ่ม (ชั้น) | ถ้าไม่มี agent จะพลาด (ร้านยา, ตัวอย่างสมมติ) |
|---|---|---|
| รู้ความหมาย | 1 นิยามธุรกิจ (Gold) · 2 metadata: grain หน่วย ค่าที่อนุญาต (Gold) · 3 รหัสกลาง master data (Silver) · 9 เอกสารสำหรับ RAG · 10 เหตุผลของข้อยกเว้น | นับคืนสินค้าและ VAT เป็นยอดขาย · นับบิลเกิน · สาขาเดียวนับเป็นสอง · เดานโยบายคืนยา · ไม่รู้ว่าส่วนลด 30% อนุมัติเพราะอะไร |
| เข้าถึงอย่างปลอดภัย | 5 สิทธิ์ระดับแถว/คอลัมน์ + ปิด PII · 6 เครื่องมืออ่านอย่างเดียวผ่าน API/MCP (ระหว่าง Gold กับ agent) | เห็นยอดสาขาอื่นหรือเบอร์ลูกค้า (เสี่ยง PDPA) · ยิง SQL ใส่ตารางดิบ |
| พิสูจน์ได้ | 4 ความสด + SLA · 7 ธงคุณภาพที่มองเห็น · 8 ที่มาของทุกคำตอบ · 11 ชุดคำถามทดสอบ | ตอบจากข้อมูลเก่าโดยไม่บอก · ซ่อนบิลติดธง · ตอบไม่ได้ว่าเลขมาจากไหน · วัดความแม่นไม่ได้ |

**เริ่มสามข้อ:** 1 นิยามธุรกิจ (ตัดคำตอบผิดที่พบบ่อยที่สุด) · 5 สิทธิ์และ PII (ตัดความเสี่ยงที่แพงที่สุด) · 11 ชุดคำถามทดสอบ (วัดได้ว่าดีขึ้นจริง)

**ตัวอย่างบันทึกการล้าง (ข้อ 08, ตัวอย่างสมมติ):** รอบ 2026-11-01 · pos_sales_2026-10.csv → clean_sales.py v1.3 · แถว 120,540 → 120,454 (ลบซ้ำ 86) · แก้ amount 1,248 แถว · รวมชื่อจังหวัด 312 · ติดธง member_id ว่าง 5,402 · ติดธงบิล 9 ล้าน 1 ใบ · ยอดรวม 18,452,300 บาทตรงระบบบัญชี

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Data profiling | สำรวจโครงและคุณภาพข้อมูลก่อนใช้ | ตรวจสุขภาพข้อมูล | รู้ว่าต้องลงแรงล้างตรงไหน | df.info(), df.describe() | ข้ามไปทำ dashboard เลย |
| Standardization | ทำชื่อ หมวด รูปแบบวันที่ และหน่วยให้เป็นแบบเดียว | พูดภาษาเดียวกัน | ยอดรวมตามกลุ่มถูกต้อง | NY, N.Y. → New York | แก้ทีละไฟล์ด้วยมือ |
| Imputation | เติมค่าแทนค่าที่ว่าง | เติมช่องว่าง | วิเคราะห์ต่อได้ | เติมค่ามัธยฐาน | เติมโดยไม่ถามว่าทำไมว่าง |
| Near-duplicate | แถวที่หมายถึงสิ่งเดียวกันแต่เขียนต่างกัน | ซ้ำแบบแฝง | นับลูกค้าเกินจริง | Jon Smith / John Smith | รวมผิดคน |
| IQR rule | ค่าต่ำกว่า Q1 − 1.5×IQR หรือสูงกว่า Q3 + 1.5×IQR เป็นค่าผิดปกติ | รั้วกั้นข้อมูลปกติ | หาค่าน่าสงสัยในข้อมูลเบ้ | บิล 9 ล้านในร้านยา | ลบทิ้งทันที |
| Cleaning log | บันทึกว่าแก้อะไร ทำไม กี่แถว | สมุดจดสูตร | ตรวจย้อนได้ | "รวมชื่อจังหวัด 312 แถว" (ตัวอย่าง) | จดแต่ในหัว |

**คำที่มีอยู่แล้ว:** —

## ทบทวนความจำ
1. แปดขั้นเรียงอย่างไร → Profile → Data Types → Standardize → Missing → Duplicates → Outliers → Validate → Document
2. ก่อนจัดการค่าว่าง ต้องถามอะไร → ทำไมมันว่าง
3. ซ้ำมีสามแบบในภาพอะไรบ้าง → ซ้ำตรงตัว · ซ้ำแบบใกล้เคียง · ID เดียวกันหลายรอบ (เก็บล่าสุด)
4. การตรวจห้าข้อคืออะไร → จำนวนแถวตรงต้นทาง · คีย์ไม่ว่าง · ID ไม่ซ้ำ · ค่าในช่วง · ยอดรวมตรงต้นทาง
5. กับดัก: เจอค่าผิดปกติแล้วลบได้เลยไหม → ไม่ได้ ถามก่อนว่าผิดหรือจริง แล้วแก้ ตัดเพดาน หรือเก็บไว้พร้อมหมายเหตุ

## เชื่อมโยง
- [[2026-12-08-analytics-engineering-six-skills]] — ต่อยอดในส่วนท้ายของ replica: หกทักษะ analytics engineering ทำให้การล้างครั้งเดียวกลายเป็นตัวเลขที่ทุกฝ่ายเชื่อทุกเดือน (ข้อ 03 → agreed definition · 04/05/07 → test before trust · 08 → paper trail และ pipeline)
- [[2026-12-02-reference-master-data-ai-standards-guardrails-privacy]] — รายชื่อมาตรฐาน (reference data) คือคำตอบของขั้น standardize ในระดับองค์กร
- [[2026-12-08-data-governance-14-capabilities-connected]] — การล้างข้อมูลคือส่วน data quality ในกรอบ governance
- [[2026-11-12-databricks-medallion-architecture-guide]] — Raw → Clean ในภาพคือ bronze → silver ใน medallion

- [[2026-11-12-context-ontology-semantic-layer]] — นิยามธุรกิจและ semantic layer คือข้อ 1–2 ของข้อมูลพร้อมสำหรับ agent
- [[2026-12-03-agent-policy-decision-point]] — สิทธิ์ของ agent (ข้อ 5–6) ตัดสินที่ด่านนโยบาย
- [[2026-12-08-context-graph-what-how-why]] — เหตุผลของข้อยกเว้น (ข้อ 10) เก็บใน context graph
- [[2026-12-08-statistics-number-pipeline-seven-ideas]] — ล้างข้อมูลทำให้ตัวเลขถูกต้อง โน้ตนี้ถามต่อว่าตัวเลขที่ถูกแล้วบอกสิ่งที่เราคิดหรือเปล่า ขั้น outliers ในโน้ตนั้นต่อกับเรื่อง median
- [[2026-12-08-how-data-lineage-works-net-revenue]] — บันทึกการล้างข้อมูลคือวัตถุดิบของ lineage ช่วง staging
- [[2026-12-08-twenty-statistics-terms]] — outlier, IQR และ z-score ในขั้น 06 ใช้ quartile และ standard deviation
- [[2026-12-09-nine-concepts-ai-ready-data]] — ล้างข้อมูลมีโครงสร้าง ส่วนข้อ 1 คือการล้างเอกสาร

## ภาคผนวก
### โครงสร้างภาพ
หัวใหญ่ "Data Cleaning," สีน้ำเงินเข้ม + "Step by Step" สีดำ · การ์ดหัวน้ำเงินเข้มแปดใบ: แถวบน 01 03 05 07 แถวล่าง 02 04 06 08 · แถบกลางเป็นเส้นวงกลม 01–08 จาก CSV/Excel/DB → Raw Data ไปถึง Clean Data มีเส้นหักมุมเชื่อมการ์ดกับวงกลม

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| กฎ IQR: ต่ำกว่า Q1 − 1.5×IQR หรือสูงกว่า Q3 + 1.5×IQR | ✅ ยืนยัน (NIST เรียกว่า inner fences, mild outlier) | คู่มือทางการ: [NIST e-Handbook 7.1.6](https://itl.nist.gov/div898/handbook/prc/section1/prc16.htm) |
| Z-score เกิน 3 ถือเป็นค่าผิดปกติ | ✅ เป็นกฎทั่วไป ไม่ใช่มาตรฐาน | สื่อการสอน: [Scribbr](https://www.scribbr.com/statistics/outliers/) |
| 5 lbs = 2.27 kg | ✅ คำนวณ 5 × 0.4536 = 2.268 | เลขคณิต |

### แหล่งอ้างอิง
- Sohan Sethi, "Data Cleaning, Step by Step" (โพสต์ + ภาพ)

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว:**
- Title: Data Cleaning, Step by Step · Sohan Sethi @sohansethi
- 01 Profile the Data — Scan it before you touch it · Rows × Columns · Data type of each column · Missing % per column · Unique values · Min / Max ranges · df.info() · df.describe()
- 02 Fix Data Types — "1,200" → 1200 Text → Number · "2025-03-04" → Date Text → Real date · Full Name → First Last Split one column into two · "Cust ID " → customer_id Clean column names
- 03 Standardize — " new YORK " → New York Trim spaces + fix case · NY / N.Y. / new york → New York One label per category · 4-Mar-25 / March 4 2025 → 2025-03-04 One date format · 5 lbs → 2.27 kg One unit everywhere
- 04 Missing Values — First ask: why is it missing? · Drop the row: Few rows, random gaps · Fill a value: Mean / median / mode · Forward-fill: Time-series gaps · Flag it: Add an is_missing column
- 05 Duplicates — Decide what makes a row unique · 101·Ana·50 ×2 → Exact copies → Keep one · Jon Smith / John Smith → Near-duplicates (fuzzy match) · ID 7·Jan / ID 7·Mar → Same ID? Keep the latest · df.duplicated().sum()
- 06 Outliers — IQR rule: Below Q1 − 1.5 × IQR Or above Q3 + 1.5 × IQR · Z-score: |z|>3 · Error or real? Fix it · Cap it · Keep + note · Never delete blindly.
- 07 Validate — Row count matches source · No nulls in key columns · IDs are unique · Values in a valid range · Totals match the source · Pass → Save clean data · Fail → Fix & re-check
- 08 Document It — Never edit the raw file. · Cleaning log: What changed · Why it changed · Rows affected · Save it as a script: Re-run it on next month's data in seconds, not hours.
- Pipeline: CSV · Excel · DB → Raw Data → Profile · Data Types · Standardize · Missing · Duplicates · Outliers · Validate · Document → Clean Data

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `accurate, consistent and reliable` — แปล: ถูกต้อง สม่ำเสมอ เชื่อถือได้
2. `Drop, impute, forward-fill or flag missing values based on context` — แปล: เลือกวิธีจัดค่าว่างตามบริบท
3. `appropriate uniqueness criteria` — แปล: เกณฑ์ว่าอะไรคือแถวไม่ซ้ำ
4. `Preserve raw data, maintain cleaning logs and build reusable scripts` — แปล: เก็บข้อมูลดิบ จดบันทึก เขียนสคริปต์ใช้ซ้ำ

**อ้างตรง:** "Master data cleaning before mastering data visualization."
**อ้างอิง:** Sohan Sethi · Data Cleaning, Step by Step · โพสต์ Facebook/LinkedIn · วันที่ไม่ระบุ
