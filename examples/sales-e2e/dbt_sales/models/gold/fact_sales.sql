-- grain = หนึ่งบรรทัดสินค้าในออร์เดอร์ที่ชำระแล้ว (ไม่รวมยกเลิก) ไม่รวม VAT
select
    ol.order_id,
    ol.line_no,
    o.order_date as date_key,
    dc.customer_sk,
    ol.product_key,
    o.store_key,
    ol.qty,
    ol.gross_ex_vat    as gross_amount,
    ol.discount_ex_vat as discount_amount,
    ol.net_ex_vat      as net_amount,
    cast(ol.qty * p.unit_cost_ex_vat as decimal(12,2)) as cost_amount
from {{ ref('order_line') }} ol
join {{ ref('orders') }} o   on o.order_id = ol.order_id and o.status = 'paid'
join {{ ref('product') }} p  on p.product_key = ol.product_key
join {{ ref('dim_customer') }} dc
  on dc.customer_key = o.customer_key
 and o.order_date between dc.valid_from and dc.valid_to
