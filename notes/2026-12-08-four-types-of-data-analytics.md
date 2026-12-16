---
title: สี่แบบของการวิเคราะห์ข้อมูล — เกิดอะไร · ทำไม · จะเกิดอะไร · ควรทำอะไร
source: 4 Types of Data Analytics — Sonia Sangwan — LinkedIn post + infographic
source_date: unknown
captured: 2026-12-08
type: infographic
tags: [#data-analytics, #predictive, #prescriptive, #decision-making]
related: [[2026-12-08-statistics-number-pipeline-seven-ideas]], [[2026-12-08-twenty-statistics-terms]], [[2026-12-08-future-of-data-analytics]], [[2026-12-08-how-data-lineage-works-net-revenue]]
---

# สี่แบบของการวิเคราะห์ข้อมูล — เกิดอะไร · ทำไม · จะเกิดอะไร · ควรทำอะไร

**Replica TH8 theme:** [2026-12-08-four-types-of-data-analytics-th8.html](../assets/2026-12-08-four-types-of-data-analytics-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-08-four-types-of-data-analytics-th8.html)

> **คำถามที่เรื่องนี้ตอบ:** เมื่อผู้บริหารถามเรื่องข้อมูล เราจะรู้ได้อย่างไรว่าต้องใช้การวิเคราะห์แบบไหน และแต่ละแบบมีขั้นทำงานอย่างไร

## เข้าใจใน 2 นาที
บริษัทประกันรถยนต์แห่งหนึ่งเห็นยอดเคลมไตรมาสนี้สูงขึ้น ผู้บริหารถามสี่คำถามต่อกัน: เคลมเพิ่มตรงไหน ทำไมเพิ่ม ไตรมาสหน้าจะเพิ่มอีกไหม และควรปรับเบี้ยหรือเงื่อนไขอย่างไร (ตัวอย่างสมมติ) แต่ละคำถามต้องใช้การวิเคราะห์คนละแบบ

แก่นคือ การวิเคราะห์ข้อมูลมีสี่แบบตามคำถาม: descriptive (เกิดอะไรขึ้น) · diagnostic (ทำไมถึงเกิด) · predictive (จะเกิดอะไรต่อ) · prescriptive (ควรทำอะไร) ภาพต้นฉบับให้แต่ละแบบมีสิบขั้นทำงานแบบงูเลื้อย และโพสต์สรุปว่า คำถามต่างกันต้องใช้เครื่องมือต่างกัน

### 3 เรื่องที่ต้องจำ
1. **เริ่มจากคำถาม แล้วจึงเลือกแบบ** — "เกิดอะไร" ใช้ dashboard รายงาน KPI · "ทำไม" ใช้ drill-down ความสัมพันธ์ และทดสอบสมมติฐาน · "จะเกิดอะไร" ใช้โมเดลพยากรณ์ · "ควรทำอะไร" ใช้การจำลองและหาค่าที่ดีที่สุดภายใต้ข้อจำกัด · *ในฉากของเรา:* "เคลมเพิ่มที่จังหวัดไหน" เป็น descriptive ส่วน "เพิ่มเพราะฝนหรือเพราะอู่คู่สัญญา" เป็น diagnostic
2. **แต่ละแบบมีขั้นทำงานของตัวเอง** — descriptive: เก็บ ล้าง รวม กรอง แบ่ง แสดงแนวโน้ม เทียบช่วงเวลา ออกรายงาน หารูปแบบ แบ่งปัน · diagnostic: หาจุดผิดปกติ เก็บ log แบ่งกลุ่ม ดูตัวชี้วัด หาความสัมพันธ์ เจาะลึก เทียบกลุ่ม ทดสอบสมมติฐาน ยืนยันสาเหตุ บันทึก · predictive: ตั้งโจทย์ เก็บ ล้าง เลือก feature เลือกโมเดล ฝึก ทดสอบ ปรับ พยากรณ์ เฝ้าดู · prescriptive: ตั้งเป้า เก็บ สร้างโมเดล ใส่ข้อจำกัด จำลอง วิเคราะห์ฉากทัศน์ หาค่าที่ดีที่สุด แนะนำ ยืนยัน ลงมือ · *ในฉากของเรา:* โมเดลพยากรณ์เคลมต้องมีขั้น "เฝ้าดูโมเดล" เพราะพฤติกรรมผู้ขับขี่เปลี่ยนทุกปี
3. **ยิ่งไปทางขวา ยิ่งต้องพึ่งข้อมูลและวินัยมากขึ้น** — prescriptive ต้องการโมเดลที่เชื่อได้ ข้อจำกัดที่ถูกต้อง และคนตัดสินใจที่ยอมรับคำแนะนำ ข้อมูลที่ไม่สะอาดในขั้นแรกจะพาทุกแบบหลง · *ในฉากของเรา:* แนะนำให้ขึ้นเบี้ยกลุ่มหนึ่ง ต้องใส่ข้อจำกัดเรื่องกติกาการกำหนดเบี้ยและการแข่งขันก่อน

**คำช่วยจำ:** อะไร → ทำไม → แล้วไง → ทำอะไร

### ระวัง
- ใน predictive ภาพวาง "ทดสอบความแม่น" ก่อน "ปรับพารามิเตอร์" ถ้าปรับพารามิเตอร์ด้วยชุดทดสอบเดิม ผลความแม่นจะดีเกินจริง ต้องแยกชุดตรวจ (validation) กับชุดทดสอบสุดท้าย (test) (อนุมาน)
- สี่แบบนี้ไม่ใช่บันไดที่ต้องไต่ตามลำดับเสมอ หลายองค์กรทำ diagnostic ไม่ดีแต่ข้ามไปทำ predictive จนเชื่อโมเดลที่ไม่เข้าใจสาเหตุ (ความเห็น)

### เล่าต่อใน 1 นาที
> เวลาผู้บริหารถามเรื่องข้อมูล ให้ฟังก่อนว่าเป็นคำถามแบบไหน เคลมเพิ่มตรงไหนคือเกิดอะไรขึ้น ต้องใช้ dashboard เพิ่มเพราะอะไรคือทำไม ต้องเจาะลึกและทดสอบสมมติฐาน ไตรมาสหน้าจะเพิ่มอีกไหมคือการพยากรณ์ ต้องมีโมเดลที่ทดสอบและเฝ้าดู และควรปรับเบี้ยอย่างไรคือคำแนะนำ ต้องจำลองหลายฉากทัศน์ภายใต้ข้อจำกัดจริง ยิ่งไปทางคำแนะนำ ยิ่งต้องพึ่งข้อมูลสะอาดและสาเหตุที่เข้าใจจริง คำถามล่าสุดที่หัวหน้าคุณถาม เป็นแบบไหนในสี่แบบนี้

### ทำพรุ่งนี้
นักวิเคราะห์เอาคำขอห้าเรื่องล่าสุดจากผู้บริหาร มาติดป้ายว่าเป็นแบบไหนในสี่แบบ แล้วดูว่ารายงานที่ส่งไปตอบตรงแบบหรือไม่

---

## เจาะลึก
### โครงของต้นฉบับ
หัว "4 Types of Data Analytics" + ชื่อผู้เขียน → ตาราง 2×2: แต่ละช่องมีคำถาม · คำอธิบายหนึ่งประโยค · "10 - Step Workflow" แบบงูเลื้อย (แถวบนซ้ายไปขวา แถวสองขวาไปซ้าย แถวสามซ้ายไปขวา ขั้นสิบอยู่ล่างขวา)

### เทียบสี่แบบ
| แบบ | คำถาม | ผลลัพธ์ตามโพสต์ | ขั้นแรก → ขั้นสุดท้าย |
|---|---|---|---|
| Descriptive | What happened? | dashboard รายงาน KPI | Collect Data → Share Insights |
| Diagnostic | Why did it happen? | drill-down ความสัมพันธ์ ทดสอบสมมติฐาน | Identify Anomaly → Document Findings |
| Predictive | What will happen? | ฝึกโมเดล ตรวจ วิเคราะห์ฉากทัศน์ | Define Problem → Monitor Model |
| Prescriptive | What should we do? | optimization การจำลอง decision modeling | Define Goal → Implement Plan |

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| Descriptive เริ่มที่ Collect Data | เริ่มที่คำถามธุรกิจจะดีกว่า เหมือน predictive และ prescriptive ที่เริ่มด้วย Define Problem / Define Goal (ความเห็น) |
| Diagnostic: Correlate Events ก่อน Drill Down แล้วค่อยทดสอบสมมติฐาน | ความสัมพันธ์ยังไม่ใช่สาเหตุ ขั้น Test Hypotheses และ Validate Causes จึงสำคัญที่สุด (อนุมาน) |
| Prescriptive: Add Constraints | ข้อจำกัดคือจุดที่ความรู้ธุรกิจเข้ามา เช่น งบ กติกา กำลังคน ถ้าใส่ผิด คำแนะนำจะดีบนกระดาษแต่ทำไม่ได้ (ความเห็น) |

### มุมวิพากษ์
- ขั้นทำงานเป็นภาพรวมที่ผู้เขียนเรียบเรียงเอง ไม่ใช่มาตรฐาน และไม่ได้บอกว่าใครทำขั้นไหน
- สี่แบบนี้มักอ้างถึง Gartner แต่ต้นกำเนิดชัดเจนยังหาแหล่งปฐมภูมิไม่ได้ในรอบนี้
- ไม่ได้พูดถึงขั้นตัดสินใจจริงและการวัดผลหลังลงมือ ซึ่งเป็นจุดที่ prescriptive มักล้ม

### นำไปใช้
- **หัวหน้าทีมวิเคราะห์** · ตัดสินว่าคำขอแต่ละเรื่องเป็นแบบไหนก่อนรับงาน · วัดสัดส่วนงานแต่ละแบบต่อไตรมาส (ต้องวัดก่อน)
- **ผู้บริหารฝ่ายธุรกิจ** · ตัดสินว่าจะลงทุน predictive / prescriptive เมื่อ descriptive และ diagnostic เชื่อถือได้แล้ว · วัดจำนวนการตัดสินใจที่ใช้ผลวิเคราะห์จริง (ต้องวัดก่อน)

### คนฟังอาจถาม
- **"ต้องทำครบสี่แบบไหม"** — ไม่ต้อง เลือกตามคำถาม แต่ predictive และ prescriptive ต้องอาศัยข้อมูลที่ descriptive ทำไว้ดีแล้ว
- **"AI ทำ prescriptive แทนได้ไหม"** — AI ช่วยจำลองและเสนอได้ แต่ข้อจำกัดและการรับผิดชอบการตัดสินใจยังเป็นของคน

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Diagnostic analytics | การวิเคราะห์ว่าทำไมผลลัพธ์จึงเกิด ด้วยการเจาะลึก หาความสัมพันธ์ และทดสอบสมมติฐาน | หาสาเหตุ | แก้ที่ต้นเหตุ ไม่ใช่อาการ | เคลมเพิ่มเพราะอู่คู่สัญญาบางแห่ง | เจอความสัมพันธ์แล้วสรุปเป็นสาเหตุ |
| Ten-step analytics workflow | ลำดับสิบขั้นของการวิเคราะห์แต่ละแบบตามภาพต้นฉบับ | ขั้นทำงานจากเริ่มถึงส่งผล | ใช้เป็นเช็กลิสต์ไม่ให้ข้ามขั้น | predictive: Define Problem → Monitor Model | ทำตามลำดับตายตัวโดยไม่ย้อนกลับเมื่อพบปัญหา |

**คำที่มีอยู่แล้ว:** [[glossary#Descriptive analytics]] · [[glossary#Predictive analytics]] · [[glossary#Prescriptive analytics]] · [[glossary#Correlation vs causation]] — หัวใจของ diagnostic

## ทบทวนความจำ
1. สี่แบบกับสี่คำถาม → descriptive: เกิดอะไร · diagnostic: ทำไม · predictive: จะเกิดอะไร · prescriptive: ควรทำอะไร
2. diagnostic จบด้วยขั้นอะไร → Validate Causes แล้ว Document Findings
3. predictive จบด้วยขั้นอะไร และทำไม → Monitor Model เพราะพฤติกรรมจริงเปลี่ยน โมเดลเสื่อมได้
4. ขั้นไหนของ prescriptive ที่ความรู้ธุรกิจเข้ามามากที่สุด → Add Constraints
5. ความเสี่ยงของ "Test Accuracy ก่อน Tune Parameters" → ปรับด้วยชุดทดสอบเดิม ทำให้ความแม่นดีเกินจริง

## เชื่อมโยง
- [[2026-12-08-statistics-number-pipeline-seven-ideas]] — คำถาม "ความต่างนี้จริงไหม อะไรเป็นสาเหตุ" คือแกนของ diagnostic
- [[2026-12-08-twenty-statistics-terms]] — ศัพท์สถิติที่ใช้ในทุกขั้นของสี่แบบ
- [[2026-12-08-future-of-data-analytics]] — งาน descriptive ล้วนลดลง งานที่ต้องรู้ธุรกิจมีค่าขึ้น
- [[2026-12-08-how-data-lineage-works-net-revenue]] — diagnostic ของตัวเลขผิดใช้ upstream lineage

## ภาคผนวก
### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| สี่แบบ descriptive → prescriptive มักอ้างว่ามาจาก Gartner | ⚠️ พบแค่แหล่งรอง: ลำดับนี้ปรากฏในรายงาน Magic Quadrant ของ Gartner ราวปี 2013 ยังไม่พบแหล่งปฐมภูมิ | ข่าว — [InformationWeek](https://www.informationweek.com/data-management/gartner-magic-quadrant-looks-beyond-business-intelligence) |
| ลำดับสิบขั้นของแต่ละแบบ | ⚠️ เป็นการเรียบเรียงของผู้เขียน ไม่ใช่มาตรฐาน | — |

### แหล่งอ้างอิง
- InformationWeek on Gartner MQ: https://www.informationweek.com/data-management/gartner-magic-quadrant-looks-beyond-business-intelligence

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว:**
- หัว: 4 TYPES OF DATA ANALYTICS · Sonia Sangwan @-sonia-sangwan
- Descriptive Analytics · What happened? · Summarizes historical data to identify patterns and trends. · 10 - Step Workflow: Collect Data → Clean Data → Aggregate Metrics → Filter Noise → Segment Data → Visualize Trends → Compare Periods → Generate Reports → Identify Patterns → Share Insights
- Diagnostic Analytics · Why did it happen? · Examines data to discover the root cause of issues. · Identify Anomaly → Gather logs → Segment Data → Analyze Metrics → Correlate Events → Drill Down → Compare Segments → Test Hypotheses → Validate Causes → Document Findings
- Predictive Analytics · What will happen? · Uses historical data to forecast future outcomes. · Define Problem → Collect Data → Clean Data → Select Features → Choose Model → Train Model → Test Accuracy → Tune Parameters → Make Forecasts → Monitor Model
- Prescriptive Analytics · What should we do? · Recommends actions using data-driven insights and simulations. · Define Goal → Collect Data → Build Models → Add Constraints → Run Simulations → Analyze Scenarios → Optimize Output → Recommend Actions → Validate Strategy → Implement Plan

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `Not all analytics are created equal.` — แปล: การวิเคราะห์ไม่ได้เหมือนกันทุกแบบ
2. `Digs into root causes behind results.` — แปล: เจาะหาสาเหตุเบื้องหลังผลลัพธ์
3. `Uses ML + past data to forecast outcomes.` — แปล: ใช้ ML กับข้อมูลในอดีตพยากรณ์ผล
4. `Recommends actions based on predictions.` — แปล: แนะนำการกระทำจากผลพยากรณ์
5. `Different questions need different tools.` — แปล: คำถามต่างกันต้องใช้เครื่องมือต่างกัน

**อ้างตรง:** "Different questions need different tools."
**อ้างอิง:** Sonia Sangwan · 4 Types of Data Analytics · LinkedIn post (ภาพและข้อความที่ผู้ใช้แนบ) · บันทึก 2026-12-08
