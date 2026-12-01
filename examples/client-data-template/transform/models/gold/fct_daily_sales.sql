-- Gold: daily sales by channel. Paid orders only. This is the table reports and the AI agent read.
select
    order_date,
    channel,
    count(*)            as orders,
    sum(qty)            as units,
    sum(amount)         as revenue
from {{ ref('stg_orders') }}
where status = 'paid'
group by 1, 2
