---
title: Descriptive vs Predictive vs Prescriptive — ข้อมูลชุดเดียว สามคำถาม สามคำตอบ
source: "Descriptive vs Predictive vs Prescriptive" (ภาพ + โพสต์ LinkedIn) — Abhisek Sahu — ลิงก์ไม่ระบุ
source_date: unknown
captured: 2026-12-03
type: infographic
tags: [#analytics, #predictive, #prescriptive, #optimisation, #decision-making]
related: [[2026-12-03-five-pillars-modern-data-career]], [[2026-12-03-data-ai-roles-2027]], [[2026-12-03-etl-elt-dbt-what-changed]]
---

# Descriptive vs Predictive vs Prescriptive — ข้อมูลชุดเดียว สามคำถาม สามคำตอบ

**Infographic:** [descriptive-predictive-prescriptive-infographic.html](../assets/descriptive-predictive-prescriptive-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/descriptive-predictive-prescriptive-infographic.html)

**Replica:** [descriptive-predictive-prescriptive-replica.html](../assets/descriptive-predictive-prescriptive-replica.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/descriptive-predictive-prescriptive-replica.html)

> **คำถามที่เรื่องนี้ตอบ:** มี dashboard ครบแล้ว แต่ผู้บริหารยังถามว่า "แล้วต้องทำอะไร" ขั้นถัดไปของงานวิเคราะห์คืออะไร

## เข้าใจใน 2 นาที
ค้าปลีก modern trade แห่งหนึ่งมีข้อมูลยอดขายและสมาชิกย้อนหลังสองปี ทีมวิเคราะห์ทำรายงานบอกว่ายอดขายไตรมาสสามลดลงเมื่อเทียบไตรมาสสอง ส่วนใหญ่มาจากภาคเหนือ ผู้บริหารพยักหน้า แล้วถามต่อว่า "ไตรมาสหน้าจะเสียลูกค้าใครบ้าง และควรให้ส่วนลดใคร งบมีจำกัด" รายงานตอบสองคำถามหลังไม่ได้ (ตัวอย่างสมมติ)

แก่นของภาพคือข้อมูลชุดเดียวตอบได้สามคำถาม และแต่ละคำถามต้องใช้วิธีต่างกัน Descriptive (วิเคราะห์เชิงพรรณนา) ตอบว่าเกิดอะไรขึ้น Predictive (เชิงทำนาย) ตอบว่าน่าจะเกิดอะไร Prescriptive (เชิงแนะนำ) ตอบว่าควรทำอะไร ภายใต้เป้าหมายและข้อจำกัด เหมือนหมอที่อ่านผลตรวจ ประเมินความเสี่ยง แล้วสั่งยาที่เหมาะกับงบและอาการ

### 3 เรื่องที่ต้องจำ
1. **มองย้อนหลัง: สรุปสิ่งที่เกิดแล้ว** — รวมยอด เฉลี่ย นับ แล้วแตกเป็น KPI แนวโน้ม และกลุ่ม ผลคือรายงานให้คนอ่าน · ในฉากของเรา: ยอดไตรมาสสามลดลง ส่วนใหญ่มาจากภาคเหนือ
2. **มองไปข้างหน้า: ทำนายพร้อมความน่าจะเป็น** — ใช้ข้อมูลอดีตที่รู้ผลแล้ว สร้างตัวแปร ฝึกโมเดล วัดความแม่น แล้วปรับซ้ำ ผลคือความน่าจะเป็น ไม่ใช่ความแน่นอน · ในฉากของเรา: สมาชิกราว 1,240 คนมีโอกาสเลิกซื้อสูงในไตรมาสหน้า
3. **ตัดสินใจ: เลือกทางที่ดีที่สุดภายใต้ข้อจำกัด** — นำผลทำนาย ข้อจำกัด (งบ สต็อก) และเป้าหมาย (รักษาลูกค้าให้มากที่สุด) เข้าเครื่องหาคำตอบที่ดีที่สุด (optimisation) แล้วเทียบทางเลือก ผลคือข้อเสนอการกระทำ และผลจริงต้องวนกลับไปปรับ · ในฉากของเรา: ให้ส่วนลด 10% แก่ 300 คนที่มูลค่าสูงและเสี่ยงเลิกซื้อ ดีกว่าลด 5% ทุกคน หรือส่งฟรีทุกคน

**คำช่วยจำ:** ย้อนหลัง · ข้างหน้า · ตัดสินใจ

### ระวัง
- prescriptive ดีได้แค่เท่าผลทำนายกับข้อจำกัดที่ใส่เข้าไป ถ้าโมเดลทำนายผิด หรือลืมใส่ข้อจำกัดสำคัญ (เช่น กติกาการค้า) เครื่องจะแนะนำผิดอย่างมั่นใจ

### เล่าต่อใน 1 นาที
> ข้อมูลชุดเดียวตอบได้สามคำถามครับ สมมติร้านค้าปลีกมีข้อมูลขายสองปี คำถามแรก เกิดอะไรขึ้น ยอดไตรมาสสามตกที่ภาคเหนือ นี่คือ dashboard คำถามที่สอง จะเกิดอะไร โมเดลบอกว่าลูกค้าราวพันกว่าคนน่าจะเลิกซื้อ คำถามที่สาม ควรทำอะไร เอาผลทำนายมารวมกับงบและเป้า แล้วให้เครื่องเทียบทางเลือก ได้คำตอบว่าให้ส่วนลดสิบเปอร์เซ็นต์กับสามร้อยคนที่มีค่าที่สุด ยิ่งไปขั้นหลัง ยิ่งมีค่า แต่ก็ยิ่งต้องเชื่อขั้นก่อนหน้าได้

### ทำพรุ่งนี้
หยิบ dashboard ที่ผู้บริหารเปิดบ่อยที่สุด แล้วเขียนคำถามข้อถัดไปที่เขาถามหลังดูเสร็จ ดูว่าเป็นคำถามแบบ "จะเกิดอะไร" หรือ "ควรทำอะไร"

---

## เจาะลึก
### โครงของต้นฉบับ
| | Descriptive | Predictive | Prescriptive |
|---|---|---|---|
| คำถาม | What happened? | What will happen? | What should we do? |
| ทางเดิน | Orders/Customers/Products → Aggregate → KPIs/Trends/Segments → Dashboard | Historical data → Feature engineering → Train/Evaluate/Tune → Predictions | Predictions + Constraints + Goals → Optimisation engine → Option A/B/C → Recommended action |
| ผลลัพธ์ | Hindsight | Foresight | Decision |

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| results feed back | prescriptive ต้องวัดผลจริงหลังทำ แล้ววนกลับไปปรับโมเดล **(เรียบเรียง)** |
| Value & complexity: lower → higher | ไม่ต้องข้ามขั้น ถ้า descriptive ยังเถียงกันเรื่องตัวเลข predictive จะไม่มีใครเชื่อ **(ความเห็น)** |

### มุมวิพากษ์
- ทั้งสามแบบไม่ได้ตอบว่าส่วนลดทำให้ลูกค้าอยู่ต่อจริงไหม ต้องทดลอง (A/B test หรือกลุ่มควบคุม) เพิ่ม **(ความเห็น)**
- Prophet ที่ภาพยกเป็นเครื่องมือ อยู่ในโหมดดูแลอย่างเดียว ไม่มีฟีเจอร์ใหม่แล้ว
- ตัวเลขในภาพ (12%, 1,240, 300) เป็นตัวอย่างของผู้เขียน

### นำไปใช้
- **เจ้าของงาน CRM / loyalty** · ตัดสินคำถามที่จะขยับจาก descriptive ไป predictive ก่อน · วัดสัดส่วนลูกค้าที่เลิกซื้อจริงเทียบกับที่โมเดลทำนาย (ต้องวัดก่อน)
- **การตลาด + การเงิน** · ตัดสินข้อจำกัด (งบ ขั้นต่ำกำไร) ที่ใส่ในตัว optimise · วัดผลของข้อเสนอเทียบกลุ่มควบคุม

### คนฟังอาจถาม
- **"prescriptive ต้องใช้ AI ไหม"** — ไม่จำเป็น หลายงานใช้ optimisation หรือกฎตัดสินใจธรรมดา
- **"ทำนายแม่นแค่ไหนถึงพอ"** — ขึ้นกับต้นทุนเมื่อผิด ส่วนลดให้ผิดคนแพงน้อยกว่าอนุมัติสินเชื่อผิดคน

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Descriptive analytics | สรุปข้อมูลอดีตเป็นตัวชี้วัด แนวโน้ม กลุ่ม | ดูกระจกหลัง | รู้ว่าเกิดอะไร | ยอดขายรายภาค | ทำรายงานเพิ่มแต่ไม่ถามคำถามถัดไป |
| Predictive analytics | ใช้ข้อมูลอดีตทำนายผลในอนาคตพร้อมความน่าจะเป็น | พยากรณ์อากาศ | เตรียมตัวก่อนเกิด | โอกาสลูกค้าเลิกซื้อ | อ่านความน่าจะเป็นเป็นความแน่นอน |
| Prescriptive analytics | แนะนำการกระทำจากผลทำนาย เป้าหมาย และข้อจำกัด | หมอสั่งยาตามงบและอาการ | ตัดสินใจคุ้มที่สุด | ส่วนลด 10% ให้ 300 คน | ลืมใส่ข้อจำกัดจริง |
| Optimisation | การหาคำตอบที่ดีที่สุดภายใต้ข้อจำกัด | จัดของลงกระเป๋าให้คุ้มที่สุด | ใช้งบจำกัดให้ได้ผลสูงสุด | Gurobi, OR-Tools | เป้าหมายตั้งผิดจึงได้คำตอบที่ "ดีที่สุด" ผิดเรื่อง |
| Feature engineering | การสร้างตัวแปรที่ช่วยโมเดลทำนาย | เลือกสัญญาณที่บอกอาการ | โมเดลแม่นขึ้น | ความถี่การซื้อ 90 วัน | ใช้ข้อมูลอนาคตรั่วเข้าตัวแปร |

## ทบทวนความจำ
1. สามแบบตอบคำถามอะไร → เกิดอะไร · จะเกิดอะไร · ควรทำอะไร
2. Predictive ให้ผลแบบไหน → ความน่าจะเป็นและการพยากรณ์
3. Prescriptive ต้องมีอะไรสามอย่างเข้าเครื่อง → ผลทำนาย · ข้อจำกัด · เป้าหมาย
4. ผลลัพธ์ของสามแบบในภาพ → hindsight · foresight · decision
5. เครื่องมือ optimise ที่ภาพยก → Gurobi, OR-Tools

## เชื่อมโยง
- [[2026-12-03-five-pillars-modern-data-career]] — ผู้เขียนคนเดียวกัน เสาหลักของอาชีพข้อมูล
- [[2026-12-03-data-ai-roles-2027]] — ใครทำงานแบบไหน: analyst ทำ descriptive, scientist ทำ predictive
- [[2026-12-03-etl-elt-dbt-what-changed]] — ข้อมูลที่เชื่อได้เป็นฐานของทั้งสามแบบ

## ภาคผนวก
### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| Prophet เป็นเครื่องมือพยากรณ์อนุกรมเวลา (Meta) | ✅ ยืนยัน · ปัจจุบันอยู่ในโหมดดูแล (maintenance mode) ตั้งแต่ v1.4.0 ไม่มีฟีเจอร์ใหม่ | โครงการ — [Prophet README](https://raw.githubusercontent.com/meta/prophet/main/README.md) |
| ตัวเลขตัวอย่าง (12%, 1,240, 300) | ⚠️ ตัวอย่างของผู้เขียน ไม่ใช่ข้อมูลจริง | ภาพต้นฉบับ |

### แหล่งอ้างอิง
- Abhisek Sahu — "Descriptive vs Predictive vs Prescriptive" (ภาพ + โพสต์ LinkedIn)

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว (ภาพ):**
- หัว: DESCRIPTIVE VS PREDICTIVE VS PRESCRIPTIVE · One dataset, three kinds of analytics, three very different answers · One dataset: 2 years of sales & customer data · Abhisek Sahu
- Descriptive (What happened?): Orders · Customers · Products → Aggregate & Summarise (SUM · Avg · Count) → KPIs · Trends · Segments → Dashboard / Report (for business users) · Techniques: SQL aggregation · Data visualisation · Reporting · Example answer: Q3 revenue fell 12% vs Q2, mostly in the North region · Value & complexity: lower · Tools: SQL, Excel, Power BI, Tableau, Looker · Output: Hindsight: a summary of the past
- Predictive (What will happen?): Historical Data (labelled past outcomes) → Feature Engineering (signals & variables) → Training Loop: Train Model → Evaluate (accuracy, error) → Tune (features, params) → best model → Predictions (probabilities & forecasts) · Techniques: Regression · Classification · Time-series forecasting · Example: 1,240 customers have a high probability of churning next quarter · Tools: Python, scikit-learn, XGBoost, Prophet, ML platforms · Output: Foresight: a forecast with probabilities
- Prescriptive (What should we do?): Predictions (from model) · Constraints (budget, stock) · Goals (max retention) → Optimisation Engine (solver + what-if simulation) → Option A 5% off · Option B 10% off top 300 · Option C free shipping → best → Recommended Action (best score within constraints) · results feed back · Techniques: Optimisation · Simulation · Decision rules · Example: Offer 10% off to the 300 highest-value at-risk customers · Tools: Optimisation solvers (Gurobi, OR-Tools), simulation, rules engines · Output: Decision: a recommended action

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `Data analytics isn't just about building dashboards` — แปล: งานวิเคราะห์ไม่ใช่แค่ทำ dashboard
2. `Recommends actions based on predictions, goals, and constraints` — แปล: แนะนำการกระทำจากผลทำนาย เป้าหมาย และข้อจำกัด
3. `Descriptive gives you hindsight. Predictive gives you foresight.` — แปล: มองย้อนหลัง · มองไปข้างหน้า

**อ้างตรง:** "Prescriptive guides your decisions."
**อ้างอิง:** Abhisek Sahu · Descriptive vs Predictive vs Prescriptive (ภาพ + โพสต์ LinkedIn) · ลิงก์ไม่ระบุ · บันทึก 2026-12-03
