-- fact_sales ต้องมีเฉพาะออร์เดอร์ที่ชำระแล้ว
select fs.order_id
from {{ ref('fact_sales') }} fs
join {{ ref('orders') }} o on o.order_id = fs.order_id
where o.status <> 'paid'
