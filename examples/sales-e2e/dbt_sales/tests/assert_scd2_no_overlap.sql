-- ช่วงเวลาของลูกค้าคนเดียวกันใน dim_customer ต้องไม่ซ้อนกัน
select a.customer_key
from {{ ref('dim_customer') }} a
join {{ ref('dim_customer') }} b
  on a.customer_key = b.customer_key
 and a.customer_sk < b.customer_sk
 and a.valid_from <= b.valid_to
 and b.valid_from <= a.valid_to
