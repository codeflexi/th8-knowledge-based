# รายงานความพร้อม — domain การขาย

สร้างโดย `check_readiness.py` จากข้อมูลตัวอย่างใน `bronze/` · ✅ ผ่าน · ❌ ขาด

## สรุป

| ส่วน | ผ่าน | ทั้งหมด |
|---|---|---|
| 1. Silver entity | 12 | 12 |
| 2. Gold sales star | 17 | 17 |
| 3. Metric + เจ้าของ | 33 | 33 |
| 4. Catalog ที่ AI อ่านได้ | 37 | 37 |

## ช่องที่ขาด — ทำตามลำดับนี้

เรียงจากชั้นล่างขึ้นบน เพราะชั้นบนพึ่งชั้นล่าง (Silver → Gold → metric → catalog)

ไม่มีช่องที่ขาด

## 1. Silver entity

- ✅ มี silver.customer
- ✅ มี silver.customer_tier_history
- ✅ มี silver.order_line
- ✅ มี silver.orders
- ✅ มี silver.product
- ✅ มี silver.return_line
- ✅ มี silver.store
- ✅ order_id ไม่ซ้ำ (ตัดใบเสร็จที่ส่งซ้ำแล้ว)
- ✅ ทุกออร์เดอร์มีสาขาและลูกค้า
- ✅ ไม่มีเบอร์โทร/อีเมลดิบใน Silver
- ✅ ออร์เดอร์ที่ผูกกับสมาชิกได้ ≥ 50% — 60% (marketplace และ walk-in ผูกไม่ได้)
- ✅ เวลาเป็นเวลาไทย (W2002 ต้องเป็น 1 พ.ย.)

## 2. Gold sales star

- ✅ มี gold.dim_customer
- ✅ มี gold.dim_date
- ✅ มี gold.dim_product
- ✅ มี gold.dim_store
- ✅ มี gold.fact_returns
- ✅ มี gold.fact_sales
- ✅ grain ของ fact_sales ไม่ซ้ำ (order_id + line_no)
- ✅ fact_sales → dim_date ไม่มีแถวกำพร้า (conformed) — 0 แถว
- ✅ fact_returns → dim_date ไม่มีแถวกำพร้า (conformed) — 0 แถว
- ✅ fact_sales → dim_product ไม่มีแถวกำพร้า (conformed) — 0 แถว
- ✅ fact_returns → dim_product ไม่มีแถวกำพร้า (conformed) — 0 แถว
- ✅ fact_sales → dim_store ไม่มีแถวกำพร้า (conformed) — 0 แถว
- ✅ fact_returns → dim_store ไม่มีแถวกำพร้า (conformed) — 0 แถว
- ✅ fact_sales → dim_customer ไม่มีแถวกำพร้า (conformed) — 0 แถว
- ✅ fact_returns → dim_customer ไม่มีแถวกำพร้า (conformed) — 0 แถว
- ✅ ไม่มีออร์เดอร์ยกเลิกใน fact_sales
- ✅ SCD2: ช่วงเวลาของลูกค้าไม่ซ้อนกัน

## 3. Metric + เจ้าของ

- ✅ มี metric ครบ 10 ตัว — 10 ตัว
- ✅ gross_sales: มีเจ้าของ — CFO
- ✅ gross_sales: มีคำอธิบาย
- ✅ discount_amount: มีเจ้าของ — Head of Commercial
- ✅ discount_amount: มีคำอธิบาย
- ✅ net_sales: มีเจ้าของ — CFO
- ✅ net_sales: มีคำอธิบาย
- ✅ orders: มีเจ้าของ — Head of Sales Operations
- ✅ orders: มีคำอธิบาย
- ✅ units_sold: มีเจ้าของ — Head of Merchandising
- ✅ units_sold: มีคำอธิบาย
- ✅ aov: มีเจ้าของ — CFO
- ✅ aov: มีคำอธิบาย
- ✅ active_customers: มีเจ้าของ — Head of CRM
- ✅ active_customers: มีคำอธิบาย
- ✅ gross_margin: มีเจ้าของ — CFO
- ✅ gross_margin: มีคำอธิบาย
- ✅ gross_margin_pct: มีเจ้าของ — CFO
- ✅ gross_margin_pct: มีคำอธิบาย
- ✅ return_rate: มีเจ้าของ — Head of Customer Service
- ✅ return_rate: มีคำอธิบาย
- ✅ gross_sales: คำนวณได้จาก Gold
- ✅ discount_amount: คำนวณได้จาก Gold
- ✅ net_sales: คำนวณได้จาก Gold
- ✅ orders: คำนวณได้จาก Gold
- ✅ units_sold: คำนวณได้จาก Gold
- ✅ aov: คำนวณได้จาก Gold
- ✅ active_customers: คำนวณได้จาก Gold
- ✅ gross_margin: คำนวณได้จาก Gold
- ✅ gross_margin_pct: คำนวณได้จาก Gold
- ✅ return_rate: คำนวณได้จาก Gold
- ✅ aov = net_sales / orders (สอดคล้องกันเอง)
- ✅ ไม่มีสูตร metric ซ้ำนอก semantic layer

## 4. Catalog ที่ AI อ่านได้

- ✅ มีนโยบายการใช้ของ AI
- ✅ ระบุปฏิทินและ VAT
- ✅ glossary 'ยอดขาย' มีความหมาย
- ✅ glossary 'ยอดขาย' (executive) ชี้ไป metric ที่มีจริง — net_sales
- ✅ glossary 'ยอดขาย' (marketing) ชี้ไป metric ที่มีจริง — gross_sales
- ✅ glossary 'ออร์เดอร์' มีความหมาย
- ✅ glossary 'ลูกค้า' มีความหมาย
- ✅ ontology ครอบคลุม customer
- ✅ ontology ครอบคลุม order
- ✅ ontology ครอบคลุม order_line
- ✅ ontology ครอบคลุม product
- ✅ ontology ครอบคลุม store
- ✅ ontology ครอบคลุม return
- ✅ gold.dim_customer: มีคำอธิบาย
- ✅ gold.dim_customer: มีเจ้าของ
- ✅ gold.dim_customer: certified ให้ AI ใช้
- ✅ gold.dim_customer: ทุกคอลัมน์มีคำอธิบาย
- ✅ gold.dim_date: มีคำอธิบาย
- ✅ gold.dim_date: มีเจ้าของ
- ✅ gold.dim_date: certified ให้ AI ใช้
- ✅ gold.dim_date: ทุกคอลัมน์มีคำอธิบาย
- ✅ gold.dim_product: มีคำอธิบาย
- ✅ gold.dim_product: มีเจ้าของ
- ✅ gold.dim_product: certified ให้ AI ใช้
- ✅ gold.dim_product: ทุกคอลัมน์มีคำอธิบาย
- ✅ gold.dim_store: มีคำอธิบาย
- ✅ gold.dim_store: มีเจ้าของ
- ✅ gold.dim_store: certified ให้ AI ใช้
- ✅ gold.dim_store: ทุกคอลัมน์มีคำอธิบาย
- ✅ gold.fact_returns: มีคำอธิบาย
- ✅ gold.fact_returns: มีเจ้าของ
- ✅ gold.fact_returns: certified ให้ AI ใช้
- ✅ gold.fact_returns: ทุกคอลัมน์มีคำอธิบาย
- ✅ gold.fact_sales: มีคำอธิบาย
- ✅ gold.fact_sales: มีเจ้าของ
- ✅ gold.fact_sales: certified ให้ AI ใช้
- ✅ gold.fact_sales: ทุกคอลัมน์มีคำอธิบาย

## ผลจาก semantic layer (ไม่รวม VAT)

### ทั้งหมด

| total | gross_sales | discount_amount | net_sales | orders | units_sold | aov | active_customers | gross_margin | gross_margin_pct | return_rate |
|---|---|---|---|---|---|---|---|---|---|---|
| ทั้งหมด | 5,429.90 | 135.51 | 4,593.45 | 10 | 22 | 459.35 | 7 | 2,373.45 | 51.7% | 9.1% |

### ยอดขาย (net_sales) ตามภาค × เดือน

| year_month | region | net_sales | orders | aov |
|---|---|---|---|---|
| 2026-10 | กลาง | 607.48 | 1 | 607.48 |
| 2026-10 | ออนไลน์ | 719.62 | 2 | 359.81 |
| 2026-10 | เหนือ | 883.18 | 2 | 441.59 |
| 2026-11 | กลาง | 420.56 | 1 | 420.56 |
| 2026-11 | ออนไลน์ | 1,261.68 | 3 | 420.56 |
| 2026-11 | เหนือ | 700.93 | 1 | 700.93 |

### ตามระดับสมาชิก ณ วันที่ซื้อ (SCD2)

| tier | net_sales | orders | aov | active_customers |
|---|---|---|---|---|
| Gold | 1,121.49 | 2 | 560.75 | 2 |
| Non-member | 1,654.20 | 4 | 413.55 | 4 |
| Silver | 1,817.76 | 4 | 454.44 | 2 |
