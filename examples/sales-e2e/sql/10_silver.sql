-- SILVER: entity ที่สะอาด เชื่อมกัน และ mask PII แล้ว
-- กติกา: ราคาใน Bronze รวม VAT 7% → Silver เก็บทั้งแบบรวมและไม่รวม VAT, เวลาทั้งหมดเป็นเวลาไทย (UTC+7)
CREATE SCHEMA IF NOT EXISTS silver;

-- store: รหัสสาขาเดียวทุกช่องทาง
CREATE OR REPLACE TABLE silver.store AS
SELECT store_code AS store_key, store_name, region, channel_type AS channel
FROM read_csv('bronze/sap_stores.csv', header=true);

-- product: จาก SAP material master
CREATE OR REPLACE TABLE silver.product AS
SELECT material AS product_key, material_name AS product_name, category,
       unit_cost_ex_vat::DECIMAL(12,2) AS unit_cost_ex_vat,
       list_price_incl_vat::DECIMAL(12,2) AS list_price_incl_vat
FROM read_csv('bronze/sap_products.csv', header=true);

-- ประวัติระดับสมาชิก (ใช้ทำ SCD2 ใน Gold)
CREATE OR REPLACE TABLE silver.customer_tier_history AS
SELECT member_id, tier, valid_from::DATE AS valid_from,
       COALESCE(LEAD(valid_from::DATE) OVER (PARTITION BY member_id ORDER BY valid_from) - INTERVAL 1 DAY, DATE '9999-12-31')::DATE AS valid_to
FROM read_csv('bronze/crm_members.csv', header=true, all_varchar=true);

-- identity map: เบอร์โทร/อีเมล → member (เก็บเป็น hash เท่านั้น)
CREATE OR REPLACE TEMP TABLE member_ids AS
SELECT DISTINCT member_id,
       substr(md5(phone),1,12) AS phone_hash,
       CASE WHEN email IS NULL OR email = '' THEN NULL ELSE substr(md5(lower(email)),1,12) END AS email_hash
FROM read_csv('bronze/crm_members.csv', header=true, all_varchar=true);

-- ---------- ออร์เดอร์จาก 3 ช่องทาง ----------
-- POS: ตัดใบเสร็จซ้ำ (R1002 ถูกส่งมาสองครั้ง)
CREATE OR REPLACE TEMP TABLE pos AS
SELECT DISTINCT receipt_no, store_code, ts, member_phone, to_json(items) AS items_json
FROM read_json('bronze/pos_receipts.jsonl', format='newline_delimited');

CREATE OR REPLACE TEMP TABLE pos_lines AS
SELECT receipt_no, store_code, ts, member_phone, unnest(from_json(items_json, '[{"sku":"VARCHAR","qty":"INTEGER","unit_price":"DOUBLE","discount":"DOUBLE"}]'), recursive := true)
FROM pos;

CREATE OR REPLACE TEMP TABLE ecom AS
SELECT * FROM read_csv('bronze/ecom_orders.csv', header=true, all_varchar=true);

CREATE OR REPLACE TEMP TABLE mkt AS
SELECT * FROM read_csv('bronze/marketplace_orders.csv', header=true, all_varchar=true);

-- customer: สมาชิก + ลูกค้าที่ไม่ใช่สมาชิก (guest) — รวมตัวตนข้ามช่องทางด้วย hash ของเบอร์/อีเมล
CREATE OR REPLACE TEMP TABLE order_identity AS
SELECT DISTINCT receipt_no AS order_id, substr(md5(member_phone),1,12) AS phone_hash, NULL AS email_hash, NULL AS buyer_ref FROM pos
UNION ALL
SELECT DISTINCT order_id, NULL, substr(md5(lower(email)),1,12), NULL FROM ecom
UNION ALL
SELECT DISTINCT mkt_order_id, NULL, NULL, buyer_ref FROM mkt;

CREATE OR REPLACE TEMP TABLE order_customer AS
SELECT o.order_id,
       COALESCE(mp.member_id, me.member_id,
                CASE WHEN o.email_hash IS NOT NULL THEN 'G-' || o.email_hash
                     WHEN o.buyer_ref IS NOT NULL THEN 'G-MKT-' || o.buyer_ref
                     ELSE 'G-WALKIN' END) AS customer_key
FROM order_identity o
LEFT JOIN member_ids mp ON o.phone_hash = mp.phone_hash
LEFT JOIN member_ids me ON o.email_hash = me.email_hash;

CREATE OR REPLACE TABLE silver.customer AS
SELECT DISTINCT oc.customer_key,
       oc.customer_key LIKE 'M%' AS is_member,
       CASE WHEN oc.customer_key LIKE 'G-MKT-%' THEN 'marketplace' WHEN oc.customer_key = 'G-WALKIN' THEN 'walk-in' ELSE 'own-channel' END AS identity_source
FROM order_customer oc
UNION
SELECT DISTINCT member_id, true, 'own-channel' FROM member_ids;

-- orders: หัวออร์เดอร์ทุกช่องทาง เวลาไทย
CREATE OR REPLACE TABLE silver.orders AS
SELECT DISTINCT p.receipt_no AS order_id, 'store' AS channel, p.store_code AS store_key,
       p.ts::TIMESTAMP AS order_ts_th, 'paid' AS status
FROM pos p
UNION ALL
SELECT DISTINCT order_id, 'web', 'WEB', strptime(order_ts_utc, '%Y-%m-%dT%H:%M:%SZ') + INTERVAL 7 HOUR, status FROM ecom
UNION ALL
SELECT DISTINCT mkt_order_id, 'marketplace', 'MKT', strptime(order_date, '%Y-%m-%d'), 'paid' FROM mkt;

ALTER TABLE silver.orders ADD COLUMN customer_key VARCHAR;
UPDATE silver.orders o SET customer_key = oc.customer_key FROM order_customer oc WHERE o.order_id = oc.order_id;
ALTER TABLE silver.orders ADD COLUMN order_date DATE;
UPDATE silver.orders SET order_date = order_ts_th::DATE;

-- order_line: ราคารวม VAT และไม่รวม VAT
CREATE OR REPLACE TABLE silver.order_line AS
WITH raw AS (
  SELECT receipt_no AS order_id, row_number() OVER (PARTITION BY receipt_no ORDER BY sku) AS line_no,
         sku, qty, unit_price, discount FROM pos_lines
  UNION ALL
  SELECT order_id, 1, sku, qty::INT, unit_price::DOUBLE, discount::DOUBLE FROM ecom
  UNION ALL
  SELECT mkt_order_id, 1, sku, qty::INT, unit_price::DOUBLE, platform_discount::DOUBLE FROM mkt
)
SELECT order_id, line_no, sku AS product_key, qty,
       (qty * unit_price)::DECIMAL(12,2)                       AS gross_incl_vat,
       discount::DECIMAL(12,2)                                 AS discount_incl_vat,
       round(qty * unit_price / 1.07, 2)::DECIMAL(12,2)        AS gross_ex_vat,
       round(discount / 1.07, 2)::DECIMAL(12,2)                AS discount_ex_vat,
       round((qty * unit_price - discount) / 1.07, 2)::DECIMAL(12,2) AS net_ex_vat
FROM raw;

-- return_line: มูลค่าคืนคิดตามราคาสุทธิต่อชิ้นของบรรทัดเดิม
CREATE OR REPLACE TABLE silver.return_line AS
SELECT r.return_id, r.source_order AS order_id, r.sku AS product_key, r.qty::INT AS qty,
       r.return_date::DATE AS return_date,
       round(ol.net_ex_vat / ol.qty * r.qty::INT, 2)::DECIMAL(12,2) AS return_net_ex_vat
FROM read_csv('bronze/returns.csv', header=true, all_varchar=true) r
JOIN silver.order_line ol ON ol.order_id = r.source_order AND ol.product_key = r.sku;
