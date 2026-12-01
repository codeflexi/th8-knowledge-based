-- ผูกทุกออร์เดอร์กับลูกค้า: สมาชิก (จับคู่ hash ของเบอร์หรืออีเมล) หรือ guest
with order_identity as (
    select distinct receipt_no as order_id,
           {{ hash_pii('member_phone') }} as phone_hash,
           cast(null as {{ dbt.type_string() }}) as email_hash,
           cast(null as {{ dbt.type_string() }}) as buyer_ref
    from {{ ref('int_pos_lines') }}
    union all
    select distinct order_id, null, {{ hash_pii('email') }}, null
    from {{ bronze('ecom_orders') }}
    union all
    select distinct mkt_order_id, null, null, buyer_ref
    from {{ bronze('marketplace_orders') }}
)
select
    o.order_id,
    coalesce(
        mp.member_id,
        me.member_id,
        case
            when o.email_hash is not null then {{ dbt.concat(["'G-'", "o.email_hash"]) }}
            when o.buyer_ref  is not null then {{ dbt.concat(["'G-MKT-'", "o.buyer_ref"]) }}
            else 'G-WALKIN'
        end
    ) as customer_key
from order_identity o
left join {{ ref('int_member_ids') }} mp on o.phone_hash = mp.phone_hash
left join {{ ref('int_member_ids') }} me on o.email_hash = me.email_hash
