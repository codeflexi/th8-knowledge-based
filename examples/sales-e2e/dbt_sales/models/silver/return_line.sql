-- การคืน: มูลค่าคิดจากราคาสุทธิต่อชิ้นของบรรทัดเดิม
select
    r.return_id,
    r.source_order as order_id,
    r.sku as product_key,
    cast(r.qty as int) as qty,
    cast(r.return_date as date) as return_date,
    cast(round(ol.net_ex_vat / ol.qty * cast(r.qty as int), 2) as decimal(12,2)) as return_net_ex_vat
from {{ bronze('returns') }} r
join {{ ref('order_line') }} ol
  on ol.order_id = r.source_order
 and ol.product_key = r.sku
