{{ config(tags=['sample_data']) }}
-- เฉพาะข้อมูลตัวอย่าง: W2002 เวลา UTC เป็น 31 ต.ค. แต่เวลาไทยเป็น 1 พ.ย. — บน Fabric ให้ exclude tag:sample_data
select order_id, order_date
from {{ ref('orders') }}
where order_id = 'W2002' and order_date <> cast('2026-11-01' as date)
