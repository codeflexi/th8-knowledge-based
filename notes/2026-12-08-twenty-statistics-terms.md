---
title: ศัพท์สถิติ 20 คำที่คนทำงานข้อมูลควรรู้ — จากค่ากลาง ถึงการตัดสินว่าผลจริงไหม
source: 20 Statistics Terms Every Data Professional Should Know — LinkedIn post + infographic (ผู้เขียนไม่ระบุในภาพ)
source_date: unknown
captured: 2026-12-08
type: infographic
tags: [#statistics, #data-analytics, #data-literacy]
related: [[2026-12-08-statistics-number-pipeline-seven-ideas]], [[2026-12-08-four-types-of-data-analytics]], [[2026-12-08-data-cleaning-eight-steps]]
---

# ศัพท์สถิติ 20 คำที่คนทำงานข้อมูลควรรู้ — จากค่ากลาง ถึงการตัดสินว่าผลจริงไหม

**Replica TH8 theme:** [2026-12-08-twenty-statistics-terms-th8.html](../assets/2026-12-08-twenty-statistics-terms-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-08-twenty-statistics-terms-th8.html)

> **คำถามที่เรื่องนี้ตอบ:** ศัพท์สถิติพื้นฐานที่โผล่ในทุก dashboard และทุกโมเดลมีอะไรบ้าง แต่ละคำใช้ตอบคำถามอะไร

## เข้าใจใน 2 นาที
แอปส่งอาหารแห่งหนึ่งรายงานว่าเวลาส่งเฉลี่ย 30 นาที ลูกค้ากลับบ่นว่ารอนาน เมื่อนักวิเคราะห์ดูละเอียด พบว่าค่ามัธยฐานคือ 25 นาที แต่มีบางออเดอร์ใช้ 90 นาที และ 10% ที่ช้าที่สุดเกิน 60 นาที (ตัวอย่างสมมติ) ค่าเฉลี่ยตัวเดียวจึงเล่าไม่หมด

แก่นคือ ภาพนี้รวมศัพท์ 20 คำที่ใช้ในทุกงานวิเคราะห์ จัดได้เป็นสี่กลุ่มตามคำถาม: ค่ากลางอยู่ตรงไหน · ข้อมูลกระจายแค่ไหน · เราดูทั้งหมดหรือแค่บางส่วน · ผลที่เห็นจริงไหม โพสต์บอกว่าพื้นฐานสถิติช่วยให้ตั้งคำถามกับข้อมูล ไม่สรุปผิด และอธิบายผลได้มั่นใจ

### 3 เรื่องที่ต้องจำ
1. **ค่ากลางกับการกระจายต้องดูคู่กัน** — ค่ากลางมีสามแบบ: mean (ค่าเฉลี่ย) · median (ค่ากลางเมื่อเรียงแล้ว) · mode (ค่าที่พบบ่อยสุด) การกระจายดูจาก range · variance · standard deviation · percentile · quartile · skewness และ outlier · *ในฉากของเรา:* ออเดอร์ 90 นาทีไม่กี่ใบดึงค่าเฉลี่ยขึ้น median กับ percentile ที่ 90 จึงเล่าความจริงได้ดีกว่า
2. **ส่วนใหญ่เราเห็นแค่ตัวอย่าง** — population คือทั้งหมดที่อยากรู้ sample คือส่วนที่เก็บมาได้จริง probability และ distribution (รวมถึง normal distribution ทรงระฆัง) บอกว่าค่าต่าง ๆ มีโอกาสเกิดแค่ไหน · *ในฉากของเรา:* แบบสอบถามความพอใจที่ได้คืนมา 500 ใบ เป็นตัวอย่าง ไม่ใช่ลูกค้าทั้งหมด
3. **ก่อนเชื่อว่าผลจริง ต้องมีเครื่องมือตัดสิน** — hypothesis (สมมติฐานที่ทดสอบได้) · p-value · confidence interval (ช่วงความเชื่อมั่น) · correlation (สองตัวแปรขยับด้วยกัน) · regression (ประมาณว่าตัวหนึ่งเปลี่ยนเท่าไรเมื่ออีกตัวเปลี่ยน) · *ในฉากของเรา:* ทดลองเพิ่มไรเดอร์ช่วงเที่ยง เวลาส่งลด 3 นาที ต้องดูช่วงความเชื่อมั่นก่อนว่าลดจริง หรือแค่บังเอิญ

**คำช่วยจำ:** กลาง · กระจาย · ตัวอย่าง · ตัดสิน

### ระวัง
- นิยามในภาพสั้นจนคลาดเคลื่อนสองคำ: p-value ไม่ใช่ "โอกาสที่ผลเกิดจากความบังเอิญ" แต่คือโอกาสที่จะเห็นผลอย่างน้อยเท่านี้ ถ้าสมมติฐานว่าง (H₀) เป็นจริง ส่วน confidence interval 95% หมายถึงวิธีสร้างช่วงนี้ครอบค่าจริง 95% ของการทำซ้ำ ไม่ใช่โอกาส 95% ที่ค่าจริงอยู่ในช่วงนี้ช่วงเดียว
- correlation ไม่ใช่ causation และ regression ที่ลากเส้นได้ไม่ได้แปลว่าตัวหนึ่งเป็นสาเหตุของอีกตัว

### เล่าต่อใน 1 นาที
> แอปส่งอาหารบอกว่าส่งเฉลี่ย 30 นาที แต่ลูกค้าบ่น เพราะค่าเฉลี่ยถูกดึงด้วยออเดอร์ไม่กี่ใบที่ช้ามาก ศัพท์สถิติ 20 คำที่ควรรู้แบ่งได้สี่กลุ่ม กลุ่มแรกคือค่ากลาง ค่าเฉลี่ย มัธยฐาน ฐานนิยม กลุ่มที่สองคือการกระจาย ช่วง ความแปรปรวน ส่วนเบี่ยงเบน เปอร์เซ็นไทล์ ความเบ้ และค่าผิดปกติ กลุ่มที่สามคือเราดูตัวอย่าง ไม่ใช่ทั้งหมด และกลุ่มสุดท้ายคือเครื่องมือตัดสินว่าผลจริงไหม สมมติฐาน p-value ช่วงความเชื่อมั่น ความสัมพันธ์ และการถดถอย ตัวเลขที่คุณรายงานบ่อยที่สุด มีแค่ค่าเฉลี่ยหรือมีการกระจายด้วย

### ทำพรุ่งนี้
นักวิเคราะห์เลือกตัวชี้วัดหนึ่งตัวที่รายงานเป็นค่าเฉลี่ย แล้วเพิ่ม median และ percentile ที่ 90 ไว้ข้าง ๆ ในรายงานฉบับหน้า

---

## เจาะลึก
### โครงของต้นฉบับ
หัว "20 Statistics Terms / Every Data Professional Should Know" → ตาราง 4×5 การ์ด แต่ละการ์ดมีเลข ชื่อคำ ภาพตัวอย่าง และนิยามหนึ่งประโยค เรียง 01 Mean ถึง 20 Regression

### ยี่สิบคำ สี่กลุ่ม
| กลุ่ม | คำ (เลขในภาพ) | ตอบคำถาม |
|---|---|---|
| ค่ากลาง | Mean (01) · Median (02) · Mode (03) | ค่าทั่วไปอยู่ตรงไหน |
| การกระจายและรูปทรง | Range (04) · Variance (05) · Standard Deviation (06) · Distribution (11) · Normal Distribution (12) · Outlier (13) · Percentile (14) · Quartile (15) · Skewness (16) | ข้อมูลกระจายแค่ไหน เบ้ไปทางไหน มีค่าแปลกไหม |
| ตัวอย่างและโอกาส | Probability (07) · Population (08) · Sample (09) | เราดูข้อมูลส่วนไหน และมีโอกาสเกิดแค่ไหน |
| การตัดสินและความสัมพันธ์ | Correlation (10) · Confidence Interval (17) · Hypothesis (18) · p-value (19) · Regression (20) | ผลจริงไหม สองตัวแปรเกี่ยวกันแค่ไหน |

### ตัวอย่างในภาพที่ตรวจได้
- Mean ของ 2, 4, 6, 8, 10 = 30 ÷ 5 = 6 ✅
- Median ของ 1, 3, 5, 7, 9 = 5 ✅
- Standard deviation: แกน −2σ, −1σ, μ, +1σ, +2σ บนทรงระฆัง

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| Variance: วัดว่าค่ากระจายห่างค่าเฉลี่ยแค่ไหน | variance คือค่าเฉลี่ยของระยะห่างยกกำลังสอง หน่วยจึงเป็นหน่วยยกกำลังสอง ใช้รายงานจริงยาก ส่วน standard deviation ถอดรากแล้ว หน่วยเดียวกับข้อมูล (อนุมาน) |
| Outlier: ค่าที่สูงหรือต่ำกว่าที่เหลือมาก | ต้องดูก่อนว่าผิดหรือเป็นเหตุการณ์จริง ตรงกับขั้น 06 ในโน้ตล้างข้อมูล (อนุมาน) |
| p-value: ช่วยตัดสินว่าผลน่าจะเกิดจากความบังเอิญไหม | นิยามนี้หลวมเกินไป ดูหัวข้อ "ระวัง" (ความเห็น) |

### มุมวิพากษ์
- ไม่ได้บอกว่าแต่ละคำใช้เมื่อไร หรือผิดพลาดบ่อยตรงไหน ภาพจึงเป็นบัตรคำศัพท์มากกว่าวิธีคิด
- ไม่มี sample size และ statistical significance ซึ่งเป็นจุดที่ทำให้สรุปผิดบ่อยที่สุดในงานธุรกิจ (ดูโน้ตสถิติเจ็ดแนวคิด)
- ผู้เขียนไม่ระบุในภาพ

### นำไปใช้
- **หัวหน้าทีมวิเคราะห์** · ตัดสินว่ารายงานมาตรฐานต้องมีค่ากลางคู่การกระจายเสมอ · วัดสัดส่วนรายงานที่มี median หรือ percentile คู่ค่าเฉลี่ย (ต้องวัดก่อน)
- **ผู้จัดการที่อ่านผล A/B test** · ตัดสินว่าจะยอมรับผลเมื่อเห็นช่วงความเชื่อมั่นแล้วเท่านั้น · วัดจำนวนการตัดสินใจที่กลับคำภายหลัง (ต้องวัดก่อน)

### คนฟังอาจถาม
- **"ใช้ mean หรือ median ดี"** — ข้อมูลเบ้หรือมี outlier เช่น รายได้ เวลารอ ราคาบ้าน ใช้ median หรือรายงานคู่กัน
- **"p-value ต่ำกว่า 0.05 แปลว่าผลสำคัญไหม"** — แปลว่าผลไม่น่าเกิดถ้า H₀ จริง แต่ไม่ได้บอกว่าผลใหญ่พอจะคุ้มทางธุรกิจ ต้องดูขนาดผลและช่วงความเชื่อมั่นด้วย

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Standard deviation | ระยะห่างโดยทั่วไปของค่าจากค่าเฉลี่ย (รากที่สองของ variance) | ค่าส่วนใหญ่ห่างค่าเฉลี่ยประมาณเท่าไร | บอกความสม่ำเสมอของบริการ | เวลาส่งเฉลี่ย 30 ± 12 นาที | ใช้กับข้อมูลเบ้มาก แล้วตีความเหมือนทรงระฆัง |
| Percentile / Quartile | percentile: % ของค่าที่อยู่ต่ำกว่าจุดหนึ่ง · quartile: แบ่งข้อมูลที่เรียงแล้วเป็นสี่ส่วน (Q1, median, Q3) | ตำแหน่งในแถวที่เรียงแล้ว | ตั้งเป้าบริการแบบ "90% ของออเดอร์ต่ำกว่า X นาที" | P90 เวลาส่ง = 60 นาที | ดูแค่ค่าเฉลี่ยของกลุ่ม |
| Skewness | ความเบ้ของการกระจาย: หางยาวไปทางซ้าย (ลบ) หรือขวา (บวก) | ข้อมูลเอียงไปข้างไหน | ค่าเฉลี่ยถูกหางยาวดึง | รายได้ เวลารอ มักเบ้ขวา | ใช้ค่าเฉลี่ยกับข้อมูลเบ้ขวา |
| Confidence interval | ช่วงค่าที่สร้างด้วยวิธีที่ครอบค่าจริงตามระดับที่กำหนด เช่น 95% ของการทำซ้ำ | ช่วงที่น่าจะมีค่าจริงอยู่ | บอกความไม่แน่นอนของผลทดลอง | เวลาส่งลด 3 นาที (CI 95%: 0.5–5.5) | ตีความว่ามีโอกาส 95% ที่ค่าจริงอยู่ในช่วงนี้ช่วงเดียว |
| p-value | โอกาสที่จะเห็นผลอย่างน้อยเท่านี้ ถ้าสมมติฐานว่างเป็นจริง | ผลนี้แปลกแค่ไหนถ้าไม่มีอะไรเปลี่ยน | ใช้ร่วมกับขนาดผลก่อนตัดสินใจ | p = 0.01 จากการทดลองเพิ่มไรเดอร์ | อ่านว่า "โอกาสที่ผลเป็นความบังเอิญ" |

**คำที่มีอยู่แล้ว:** [[glossary#Median]] · [[glossary#Correlation vs causation]] · [[glossary#Regression to the mean]] · [[glossary#Survivorship bias]] — ทั้งหมดจากโน้ตสถิติเจ็ดแนวคิด

## ทบทวนความจำ
1. ค่ากลางสามแบบคืออะไร → mean · median · mode
2. ทำไม standard deviation ใช้รายงานง่ายกว่า variance → หน่วยเดียวกับข้อมูล
3. population กับ sample ต่างกันอย่างไร → ทั้งหมดที่อยากรู้ กับส่วนที่เก็บมาได้จริง
4. p-value หมายถึงอะไรที่ถูกต้อง → โอกาสเห็นผลอย่างน้อยเท่านี้ถ้า H₀ จริง
5. ข้อมูลเบ้ขวาควรรายงานค่ากลางแบบไหน → median หรือรายงานคู่กับ mean

## เชื่อมโยง
- [[2026-12-08-statistics-number-pipeline-seven-ideas]] — เจ็ดแนวคิดที่ใช้ศัพท์เหล่านี้ตัดสินว่าตัวเลขเชื่อได้ไหม
- [[2026-12-08-four-types-of-data-analytics]] — hypothesis และ correlation อยู่ใน diagnostic ส่วน regression อยู่ใน predictive
- [[2026-12-08-data-cleaning-eight-steps]] — outlier, IQR และ z-score ในขั้น 06 ใช้ quartile และ standard deviation

## ภาคผนวก
### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| Mean ของ 2, 4, 6, 8, 10 = 6 · Median ของ 1, 3, 5, 7, 9 = 5 | ✅ คำนวณซ้ำเองแล้วถูก | ภาพต้นฉบับ |
| นิยาม p-value "likely due to chance" | ⚠️ หลวมกว่านิยามมาตรฐาน (ความเห็นจากหลักสถิติทั่วไป ไม่ได้ค้นในรอบนี้) | — |
| นิยาม confidence interval "Range likely containing the true value" | ⚠️ เป็นการอธิบายแบบง่าย ตีความผิดได้ (ไม่ได้ค้นในรอบนี้) | — |
| ผู้เขียนภาพ | ⚠️ ไม่ระบุ | — |

### แหล่งอ้างอิง
- ภาพและข้อความโพสต์ที่ผู้ใช้แนบ

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว:**
- หัว: 20 Statistics Terms · Every Data Professional Should Know
- 01 Mean: 2 4 6 8 10 = 6 · Average value found by adding numbers and dividing by count.
- 02 Median: 1 3 5 7 9 · Middle value after sorting all numbers from lowest to highest.
- 03 Mode: A B C D · Most frequently occurring value in a dataset or number list.
- 04 Range: 0 10 20 30 40 50 · Difference between the largest and smallest values in a data set.
- 05 Variance: Measures how far values spread out from the mean overall.
- 06 Standard Deviation: −2σ −1σ μ +1σ +2σ · Typical distance that values vary away from the mean overall.
- 07 Probability: 25% · Chance that a specific event will happen in a situation.
- 08 Population: Entire group of people or units you want to study.
- 09 Sample: Smaller subset taken from a population for analysis or testing.
- 10 Correlation: Shows whether two variables move together in a related pattern.
- 11 Distribution: How data values are spread across possible outcomes or ranges.
- 12 Normal Distribution: Bell-shaped pattern where most values cluster around the average center.
- 13 Outlier: A value much higher or lower than the rest of data.
- 14 Percentile: 0% 50% 100% · 75th · Shows the percentage of values below a given point in data.
- 15 Quartile: Min Q1 Median Q3 Max · Divides sorted data into four equal parts for easy comparision.
- 16 Skewness: Left Skewed (Negative) · Right Skewed (Positive) · Describes whether data leans more to the left or right.
- 17 Confidence Interval: Lower Limit · Estimate · Upper Limit · Range likely containing the true value with stated certainty level.
- 18 Hypothesis: H0 (Null Hypothesis) · Test · H1 (Alternative) · A testable idea or claim about data or relationship between variables.
- 19 p-value: Helps judge whether a result is likely due to chance.
- 20 Regression: Y X · Estimates how one variable changes as another variable changes overall.

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `these fundamentals show up in almost every analysis, dashboard, and model` — แปล: พื้นฐานเหล่านี้โผล่ในเกือบทุกการวิเคราะห์ dashboard และโมเดล
2. `question your data` — แปล: ตั้งคำถามกับข้อมูล
3. `avoid misleading conclusions` — แปล: เลี่ยงข้อสรุปที่ชวนเข้าใจผิด
4. `explain your results with confidence` — แปล: อธิบายผลได้อย่างมั่นใจ
5. `Which of these did you find hardest when you first learned it?` — แปล: คำไหนยากที่สุดตอนเรียนครั้งแรก

**อ้างตรง:** "strong statistics basics help you question your data"
**อ้างอิง:** 20 Statistics Terms Every Data Professional Should Know · ผู้เขียนไม่ระบุในภาพ · LinkedIn post (ภาพและข้อความที่ผู้ใช้แนบ) · บันทึก 2026-12-08
