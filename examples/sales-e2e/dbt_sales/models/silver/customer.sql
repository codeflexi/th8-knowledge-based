-- ลูกค้าที่รวมตัวตนข้ามช่องทางแล้ว (ไม่มีเบอร์หรืออีเมลดิบ)
with keys as (
    select customer_key from {{ ref('int_order_customer') }}
    union
    select member_id from {{ ref('int_member_ids') }}
)
select
    customer_key,
    case when customer_key like 'M%' then 1 else 0 end as is_member,
    case
        when customer_key like 'G-MKT-%' then 'marketplace'
        when customer_key = 'G-WALKIN'   then 'walk-in'
        else 'own-channel'
    end as identity_source
from keys
