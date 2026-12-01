{{ config(severity='warn') }}
-- เตือน (ไม่ล้ม) ถ้าออร์เดอร์ที่ผูกกับสมาชิกได้ต่ำกว่า 50% — ตัวเลขนี้บอกว่า identity resolution ทำงานไหม
select count(*) as paid_orders
from {{ ref('orders') }}
where status = 'paid'
having sum(case when customer_key like 'M%' then 1 else 0 end) * 1.0 / count(*) < 0.5
