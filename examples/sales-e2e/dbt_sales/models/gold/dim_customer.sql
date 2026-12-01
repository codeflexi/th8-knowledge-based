-- SCD Type 2: หนึ่งแถวต่อช่วงเวลาของระดับสมาชิก, guest มีแถวเดียว
with c as (
    select
        c.customer_key,
        c.is_member,
        c.identity_source,
        coalesce(h.tier, 'Non-member') as tier,
        coalesce(h.valid_from, cast('1900-01-01' as date)) as valid_from,
        coalesce(h.valid_to,   cast('9999-12-31' as date)) as valid_to
    from {{ ref('customer') }} c
    left join {{ ref('customer_tier_history') }} h on h.member_id = c.customer_key
)
select
    row_number() over (order by customer_key, valid_from) as customer_sk,
    customer_key, is_member, identity_source, tier, valid_from, valid_to
from c
