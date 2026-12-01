-- GOLD: sales star schema
-- grain ของ fact_sales = หนึ่งบรรทัดสินค้าในออร์เดอร์ที่ชำระแล้ว (ไม่รวมออร์เดอร์ยกเลิก)
CREATE SCHEMA IF NOT EXISTS gold;

CREATE OR REPLACE TABLE gold.dim_date AS
SELECT d::DATE AS date_key, year(d) AS year, month(d) AS month,
       strftime(d, '%Y-%m') AS year_month
FROM range(DATE '2026-10-01', DATE '2026-12-01', INTERVAL 1 DAY) t(d);

CREATE OR REPLACE TABLE gold.dim_store AS
SELECT store_key, store_name, region, channel FROM silver.store;

CREATE OR REPLACE TABLE gold.dim_product AS
SELECT product_key, product_name, category, unit_cost_ex_vat FROM silver.product;

-- dim_customer แบบ SCD Type 2: หนึ่งแถวต่อช่วงเวลาของระดับสมาชิก, guest มีแถวเดียว
CREATE OR REPLACE TABLE gold.dim_customer AS
SELECT row_number() OVER (ORDER BY customer_key, valid_from) AS customer_sk, *
FROM (
  SELECT c.customer_key, c.is_member, c.identity_source,
         COALESCE(h.tier, 'Non-member') AS tier,
         COALESCE(h.valid_from, DATE '1900-01-01') AS valid_from,
         COALESCE(h.valid_to, DATE '9999-12-31') AS valid_to
  FROM silver.customer c
  LEFT JOIN silver.customer_tier_history h ON h.member_id = c.customer_key
);

CREATE OR REPLACE TABLE gold.fact_sales AS
SELECT ol.order_id, ol.line_no,
       o.order_date AS date_key,
       dc.customer_sk,                      -- ระดับสมาชิก ณ วันที่ซื้อ
       ol.product_key, o.store_key,
       ol.qty,
       ol.gross_ex_vat  AS gross_amount,
       ol.discount_ex_vat AS discount_amount,
       ol.net_ex_vat    AS net_amount,
       (ol.qty * p.unit_cost_ex_vat)::DECIMAL(12,2) AS cost_amount
FROM silver.order_line ol
JOIN silver.orders o ON o.order_id = ol.order_id AND o.status = 'paid'
JOIN silver.product p ON p.product_key = ol.product_key
JOIN gold.dim_customer dc ON dc.customer_key = o.customer_key
     AND o.order_date BETWEEN dc.valid_from AND dc.valid_to;

-- fact_returns: ใช้ dimension ชุดเดียวกับ fact_sales (conformed)
CREATE OR REPLACE TABLE gold.fact_returns AS
SELECT r.return_id, r.order_id, r.return_date AS date_key,
       fs.customer_sk, r.product_key, fs.store_key,
       r.qty, r.return_net_ex_vat AS return_amount,
       (r.qty * p.unit_cost_ex_vat)::DECIMAL(12,2) AS return_cost
FROM silver.return_line r
JOIN gold.fact_sales fs ON fs.order_id = r.order_id AND fs.product_key = r.product_key
JOIN silver.product p ON p.product_key = r.product_key;
