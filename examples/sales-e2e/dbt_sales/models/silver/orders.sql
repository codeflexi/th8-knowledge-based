-- หัวออร์เดอร์ทุกช่องทาง เวลาไทย (UTC+7)
with o as (
    select distinct receipt_no as order_id, 'store' as channel, store_code as store_key,
           cast(ts as {{ dbt.type_timestamp() }}) as order_ts_th, 'paid' as status
    from {{ ref('int_pos_lines') }}
    union all
    select distinct order_id, 'web', 'WEB', {{ utc_iso_to_th('order_ts_utc') }}, status
    from {{ bronze('ecom_orders') }}
    union all
    select distinct mkt_order_id, 'marketplace', 'MKT', cast(order_date as {{ dbt.type_timestamp() }}), 'paid'
    from {{ bronze('marketplace_orders') }}
)
select
    o.order_id,
    o.channel,
    o.store_key,
    o.order_ts_th,
    cast(o.order_ts_th as date) as order_date,
    o.status,
    c.customer_key
from o
left join {{ ref('int_order_customer') }} c on c.order_id = o.order_id
