-- Gold: customers with lifetime paid revenue.
select
    c.customer_id,
    c.name,
    c.province,
    c.segment,
    coalesce(sum(o.amount) filter (where o.status = 'paid'), 0) as lifetime_revenue,
    count(o.order_id) filter (where o.status = 'paid')          as paid_orders,
    max(o.order_date)                                          as last_order_date
from {{ ref('stg_customers') }} c
left join {{ ref('stg_orders') }} o using (customer_id)
group by 1, 2, 3, 4
