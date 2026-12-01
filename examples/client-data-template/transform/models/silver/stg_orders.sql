-- Silver: one clean row per order. Types fixed, amount calculated, dlt bookkeeping columns dropped.
select
    order_id,
    cast(order_date as date)          as order_date,
    customer_id,
    channel,
    product,
    cast(qty as integer)              as qty,
    cast(unit_price as decimal(12,2)) as unit_price,
    cast(qty as integer) * cast(unit_price as decimal(12,2)) as amount,
    status
from {{ source('bronze', 'orders') }}
