-- บรรทัดสินค้า: ราคาใน Bronze รวม VAT 7% → เก็บทั้งแบบรวมและไม่รวม VAT
with raw as (
    select receipt_no as order_id,
           row_number() over (partition by receipt_no order by sku) as line_no,
           sku, qty, unit_price, discount
    from {{ ref('int_pos_lines') }}
    union all
    select order_id, 1, sku, cast(qty as int), cast(unit_price as decimal(12,2)), cast(discount as decimal(12,2))
    from {{ bronze('ecom_orders') }}
    union all
    select mkt_order_id, 1, sku, cast(qty as int), cast(unit_price as decimal(12,2)), cast(platform_discount as decimal(12,2))
    from {{ bronze('marketplace_orders') }}
)
select
    order_id,
    cast(line_no as int) as line_no,
    sku as product_key,
    qty,
    cast(qty * unit_price as decimal(12,2))                     as gross_incl_vat,
    cast(discount as decimal(12,2))                             as discount_incl_vat,
    cast(round(qty * unit_price / 1.07, 2) as decimal(12,2))    as gross_ex_vat,
    cast(round(discount / 1.07, 2) as decimal(12,2))            as discount_ex_vat,
    cast(round((qty * unit_price - discount) / 1.07, 2) as decimal(12,2)) as net_ex_vat
from raw
