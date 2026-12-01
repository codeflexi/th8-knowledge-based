-- grain = หนึ่งรายการคืน ใช้ dimension ชุดเดียวกับ fact_sales (conformed)
select
    r.return_id,
    r.order_id,
    r.return_date as date_key,
    fs.customer_sk,
    r.product_key,
    fs.store_key,
    r.qty,
    r.return_net_ex_vat as return_amount,
    cast(r.qty * p.unit_cost_ex_vat as decimal(12,2)) as return_cost
from {{ ref('return_line') }} r
join {{ ref('fact_sales') }} fs on fs.order_id = r.order_id and fs.product_key = r.product_key
join {{ ref('product') }} p on p.product_key = r.product_key
